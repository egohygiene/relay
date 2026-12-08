"""Exact public plan binding, without provider access or synthetic run proof."""

import hashlib
import importlib.util
import json
import os
from pathlib import Path
import stat
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "actions/repository-intelligence/scripts/bind_public_fleet_plan.py"
spec = importlib.util.spec_from_file_location("tested_public_fleet_plan_binding", SCRIPT)
binding = importlib.util.module_from_spec(spec)
spec.loader.exec_module(binding)


class FleetPlanBindingTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name)
        self.runner = self.root / "runner"
        self.consumer = self.root / "consumer"
        self.runner.mkdir()
        self.consumer.mkdir()
        self.plan = {"schema": binding.SCHEMA, "organization": "egohygiene", "visibility": "public",
                     "catalog_revision": "a" * 40, "repositories": []}
        self.content = (json.dumps(self.plan, indent=2) + "\n").encode()
        self.checksum = hashlib.sha256(self.content).hexdigest()
        self.source = self.consumer / "plan.json"
        self.source.write_bytes(self.content)

    def bind(self, file="", inline="", checksum="", **kwargs):
        return binding.bind(file, inline, checksum, kwargs.get("as_of", "2026-12-08T03:00:00Z"),
                            kwargs.get("runner", self.runner), kwargs.get("consumer", self.consumer),
                            kwargs.get("request", ""), kwargs.get("visibility", "public"))

    def test_inline_digest_and_legacy_file_bind_identical_original_bytes(self):
        selected, checksum, clock = self.bind(inline=self.content.decode(), checksum=self.checksum)
        legacy, legacy_checksum, legacy_clock = self.bind(file=str(self.source))
        self.assertEqual(selected.read_bytes(), self.content)
        self.assertEqual(legacy.read_bytes(), self.content)
        self.assertEqual(checksum, legacy_checksum)
        self.assertEqual(checksum, self.checksum)
        self.assertEqual(clock, legacy_clock)
        self.assertFalse(selected.is_relative_to(self.consumer))
        self.assertEqual(stat.S_IMODE(selected.stat().st_mode), 0o600)
        self.assertEqual(stat.S_IMODE(selected.parent.stat().st_mode), 0o700)
        self.source.write_text("changed after binding")
        self.assertEqual(legacy.read_bytes(), self.content)

    def test_exactly_one_input_and_inline_digest_are_required(self):
        for file, inline, checksum in [("", "", ""), (str(self.source), self.content.decode(), self.checksum),
                                      ("", self.content.decode(), ""), ("", self.content.decode(), "b" * 64),
                                      (str(self.source), "", "B" * 64), (str(self.source), "", "b" * 64)]:
            with self.subTest(file=bool(file), inline=bool(inline), checksum=checksum):
                with self.assertRaises(ValueError):
                    self.bind(file, inline, checksum)
        self.assertEqual(list(self.runner.iterdir()), [])

    def test_closed_single_dispatch_envelope_preserves_exact_plan_and_clock(self):
        request = json.dumps({"plan_json": self.content.decode(), "plan_sha256": self.checksum,
                              "as_of": "2026-12-08T03:00:00Z"})
        path, checksum, clock = self.bind(as_of="", request=request)
        self.assertEqual(path.read_bytes(), self.content)
        self.assertEqual(checksum, self.checksum)
        self.assertEqual(clock, "2026-12-08T03:00:00Z")
        for kwargs in [{"as_of": clock}, {"as_of": "", "file": str(self.source)},
                       {"as_of": "", "inline": self.content.decode()}, {"as_of": "", "checksum": self.checksum}]:
            with self.subTest(kwargs=kwargs), self.assertRaises(ValueError):
                self.bind(request=request, **kwargs)

    def test_envelope_extra_fields_nonstring_values_duplicates_and_wrong_hash_are_denied(self):
        original = {"plan_json": self.content.decode(), "plan_sha256": self.checksum, "as_of": "2026-12-08T03:00:00Z"}
        requests = [json.dumps({**original, "extra": True}), json.dumps({**original, "plan_json": self.plan}),
                    json.dumps({**original, "plan_sha256": "a" * 64}), json.dumps({**original, "as_of": "invalid"}),
                    '{"plan_json":"x","plan_json":"duplicate","plan_sha256":"x","as_of":"x"}',
                    " " * 65537]
        for request in requests:
            with self.subTest(request=request[:80]), self.assertRaises(ValueError):
                self.bind(as_of="", request=request)
        self.assertEqual(list(self.runner.iterdir()), [])

    def test_invalid_json_scope_or_clock_fails_without_retaining_any_plan(self):
        values = [b'{"schema":"wrong","schema":"duplicate"}', b"NaN", b"[]", b"{not json}"]
        for field, value in [("visibility", "private"), ("organization", "another-org"),
                             ("schema", "wrong"), ("repositories", {})]:
            values.append(json.dumps({**self.plan, field: value}).encode())
        values.append(json.dumps({**self.plan, "unexpected": True}).encode())
        for content in values:
            with self.subTest(content=content[:80]):
                with self.assertRaises(ValueError):
                    self.bind(inline=content.decode(), checksum=hashlib.sha256(content).hexdigest())
        for clock in ["2026-02-30T03:00:00Z", "2026-12-08T03:00:00+00:00", "not-a-clock"]:
            with self.subTest(clock=clock), self.assertRaises(ValueError):
                self.bind(file=str(self.source), as_of=clock)
        self.assertEqual(list(self.runner.iterdir()), [])

    def test_bound_size_regular_file_and_symlink_rules(self):
        oversized = self.consumer / "oversized.json"
        oversized.write_bytes(b" " * (binding.MAX_PLAN + 1))
        symbolic = self.consumer / "alias.json"
        symbolic.symlink_to(self.source)
        for path in [oversized, symbolic, self.consumer]:
            with self.subTest(path=path.name), self.assertRaises((OSError, ValueError)):
                self.bind(file=str(path))
        symlink_parent = self.root / "linked"
        symlink_parent.symlink_to(self.consumer, target_is_directory=True)
        with self.assertRaises(ValueError):
            self.bind(file=str(symlink_parent / "plan.json"))
        with self.assertRaises(ValueError):
            self.bind(inline=" " * (binding.MAX_PLAN + 1), checksum="a" * 64)

    @unittest.skipUnless(hasattr(os, "mkfifo"), "POSIX FIFO control")
    def test_fifo_plan_is_denied_without_blocking_a_runner(self):
        fifo = self.consumer / "pipe.json"
        os.mkfifo(fifo)
        command = [sys.executable, "-I", str(SCRIPT), "--plan", str(fifo), "--as-of", "2026-12-08T03:00:00Z",
                   "--runner-temp", str(self.runner), "--repository-root", str(self.consumer),
                   "--visibility", "public", "--github-output", str(self.runner / "github-output")]
        result = subprocess.run(command, capture_output=True, timeout=5)
        self.assertEqual(result.returncode, 3)
        self.assertEqual(result.stdout, b"")
        self.assertEqual(result.stderr.decode().strip(), binding.DENIAL)

    def test_private_workspace_cannot_overlap_or_follow_symlink(self):
        nested = self.consumer / "runner"
        nested.mkdir()
        for runner, consumer in [(nested, self.consumer), (self.runner, self.runner), (self.root, self.consumer)]:
            with self.subTest(runner=runner), self.assertRaises(ValueError):
                self.bind(file=str(self.source), runner=runner, consumer=consumer)
        linked = self.root / "runner-link"
        linked.symlink_to(self.runner, target_is_directory=True)
        with self.assertRaises(ValueError):
            self.bind(file=str(self.source), runner=linked)

    def test_private_or_unknown_caller_is_denied_before_any_path_is_read(self):
        for visibility in ["private", "internal", "unknown", ""]:
            with self.subTest(visibility=visibility), patch.object(binding, "read") as read:
                with self.assertRaises(ValueError):
                    self.bind(file="never-inspect-this-path", visibility=visibility)
                read.assert_not_called()
        self.assertEqual(list(self.runner.iterdir()), [])

    def test_cli_outputs_only_checked_private_path_and_clock(self):
        output = self.runner / "github-output"
        result = subprocess.run([sys.executable, "-I", str(SCRIPT), "--plan-json", self.content.decode(),
            "--plan-sha256", self.checksum, "--as-of", "2026-12-08T03:00:00Z", "--runner-temp", str(self.runner),
            "--repository-root", str(self.consumer), "--visibility", "public", "--github-output", str(output)], capture_output=True, timeout=5)
        self.assertEqual(result.returncode, 0, result.stderr.decode())
        self.assertEqual(result.stdout, b"")
        entries = dict(line.split("=", 1) for line in output.read_text().splitlines())
        self.assertEqual(set(entries), {"plan-path", "as-of"})
        self.assertEqual(Path(entries["plan-path"]).read_bytes(), self.content)
        self.assertEqual(entries["as-of"], "2026-12-08T03:00:00Z")


if __name__ == "__main__":
    unittest.main()
