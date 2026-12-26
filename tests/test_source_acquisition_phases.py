# Copyright 2026 Ego Hygiene
# SPDX-License-Identifier: MIT
"""Only trusted native bootstrap progress may refine the generic diagnostic."""

from contextlib import redirect_stderr
from hashlib import sha256
import importlib.util
from io import StringIO
import json
import os
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

SCRIPTS = Path(__file__).resolve().parents[1] / "actions/repository-intelligence/scripts"


def load(name):
    spec = importlib.util.spec_from_file_location(name, SCRIPTS / (name + ".py"))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


native = load("prepare_repository_sources_build")
bootstrap = load("prepare_repository_adr_build")
GENERIC = "Source build: acquisition: denied"
PHASES = ["platform", "owner-sources", "python-environment", "wheel-download",
          "wheel-install", "rust-toolchain", "manifest-verification", "cargo-fetch",
          "runtime-preparation"]


class Hostile(str):
    def __hash__(self):
        raise AssertionError("must not hash subclasses")

    def __str__(self):
        raise AssertionError("must not format subclasses")


class PrivateFailure(Exception):
    def __str__(self):
        raise AssertionError("must never print dependency details")


class SourceAcquisition(unittest.TestCase):
    def setUp(self):
        work = tempfile.TemporaryDirectory()
        self.addCleanup(work.cleanup)
        self.root = Path(work.name)

    def invoke(self, function):
        target = self.root / "evidence"
        target.mkdir(exist_ok=True)
        error = StringIO()
        argv = ["build", "--repository-root", str(self.root), "--repository",
                "egohygiene/akashic", "--visibility", "public", "--source-commit",
                "a" * 40, "--observed-at", "2026-12-10T00:00:00Z", "--collect-roadmap"]
        original = native.module

        def module(name, filename):
            return bootstrap if name == "relay_sources_acquisition" else original(name, filename)

        with patch.object(sys, "argv", argv), patch.object(native, "module", module), \
                patch.object(native, "output_paths", return_value=target), \
                patch.object(bootstrap, "acquire", function), \
                patch.object(native.subprocess, "run", side_effect=PrivateFailure()), \
                redirect_stderr(error):
            self.assertEqual(native.main(), 2)
        self.assertEqual(json.loads((target / "failure.json").read_text()), {
            "schema": "egohygiene.relay.source-build-failure/v1", "status": "denied",
            "publication": "denied", "stage": "acquisition", "source": None,
            "code": "SOURCE_BUILD_DENIED"})
        return error.getvalue()

    def test_only_exact_builtin_phase_strings(self):
        self.assertEqual(native.ACQUISITION_PHASES, set(PHASES))
        for label in [*PHASES, "private-url", None, {}, Hostile("platform"), PrivateFailure()]:
            with self.subTest(kind=type(label)):
                def fail(work, report_phase):
                    report_phase("platform")
                    report_phase(label)
                    raise PrivateFailure("private path and subprocess output")
                suffix = f" (phase={label})" if type(label) is str and label in PHASES else ""
                self.assertEqual(self.invoke(fail), GENERIC + suffix + "\n")

    def test_no_label_before_first_phase_or_after_acquire_returns(self):
        def before(work, report_phase):
            raise PrivateFailure()

        def after(work, report_phase):
            report_phase("runtime-preparation")
            return work / "python", work / "runtime"

        self.assertEqual(self.invoke(before), GENERIC + "\n")
        self.assertEqual(self.invoke(after), GENERIC + "\n")

    def test_instrumentation_is_observational(self):
        # Both calls see identical inputs. Record all arguments and environments
        # by value so later PATH changes cannot conceal earlier differences.
        lock = self.root / "fixture.json"
        lock.write_text(json.dumps({"sources": {"egolint": {"repository": "fixture/tool",
            "revision": "a" * 40, "files": {k: sha256(k.encode()).hexdigest()
            for k in ("Cargo.toml", "Cargo.lock")}}}}))
        work = self.root / "work"
        cargo = work / "rustup/bin/cargo"
        cargo.parent.mkdir(parents=True)
        cargo.touch()
        trace = []
        phases = []

        def capture(argv, **kwargs):
            trace.append((list(argv), kwargs.get("cwd"), dict(kwargs["env"]),
                          kwargs.get("timeout"), kwargs.get("stderr")))
            return str(cargo).encode() if argv[0] == "rustup" else argv[-1].split(":")[-1].encode()

        def run(argv, cwd, env, timeout=180):
            capture(argv, cwd=cwd, env=env, timeout=timeout)

        with patch.object(bootstrap, "LOCK", lock), patch.object(bootstrap, "execute", run), \
                patch.object(bootstrap.subprocess, "check_output", capture), \
                patch.object(bootstrap.platform, "machine", return_value="x86_64"), \
                patch.object(sys, "version_info", (3, 12)), patch.object(sys, "platform", "linux"), \
                patch.dict(os.environ, {"PATH": "/bin", "PRIVATE_SENTINEL": "not inherited"}, clear=True):
            expected = bootstrap.acquire(work)
            original = trace.copy()
            trace.clear()
            (work / "manifests/src/main.rs").unlink()
            (work / "manifests/src").rmdir()
            for name in ("Cargo.toml", "Cargo.lock"):
                (work / "manifests" / name).unlink()
            (work / "manifests").rmdir()
            self.assertEqual(bootstrap.acquire(work, report_phase=phases.append), expected)
        self.assertEqual(phases, PHASES)
        self.assertEqual(trace, original)
        self.assertEqual([entry[3] for entry in trace],
                         [180, 180, 180, 180, 180, 180, None, None, None, 180, 360])
        self.assertTrue(all("PRIVATE_SENTINEL" not in entry[2] for entry in trace))
        self.assertEqual(trace[-2][0][1:3], ["fetch", "--locked"])
        self.assertIn("--require-hashes", trace[3][0])
        self.assertIn("--no-index", trace[4][0])
