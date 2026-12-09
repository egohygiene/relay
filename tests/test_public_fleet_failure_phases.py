"""Closed local fleet diagnostics; synthetic controls are not provider evidence."""
from contextlib import redirect_stderr, redirect_stdout
import importlib.util
import io
from pathlib import Path
import subprocess
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch
import zlib

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("fleet_phase_test", ROOT / "actions/repository-intelligence/scripts/repository_fleet_artifact.py")
artifact = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(artifact)
GENERIC = "Public fleet artifact: catalog, source or artifact admission denied"
PRIVATE = "private-sentinel-token-url-path-body"


class HostileString(str):
    def __str__(self):
        raise AssertionError(PRIVATE)

    def __eq__(self, _other):
        raise AssertionError(PRIVATE)

    def __hash__(self):
        raise AssertionError(PRIVATE)


class HostileError(ValueError):
    def __str__(self):
        raise AssertionError(PRIVATE)

    def __repr__(self):
        raise AssertionError(PRIVATE)


class FleetFailurePhaseTests(unittest.TestCase):
    def invoke(self, args, prepare=None):
        stdout, stderr = io.StringIO(), io.StringIO()
        with patch.object(artifact, "parser", return_value=SimpleNamespace(parse_args=lambda: args)), redirect_stdout(stdout), redirect_stderr(stderr):
            if prepare is None:
                code = artifact.main()
            else:
                with patch.object(artifact, "prepare", side_effect=prepare):
                    code = artifact.main()
        self.assertEqual(stdout.getvalue(), "")
        self.assertNotIn(PRIVATE, stderr.getvalue())
        return code, stderr.getvalue()

    def basic(self):
        return SimpleNamespace(generator_commit="a" * 40)

    def fixture(self, temporary):
        root = Path(temporary)
        for name in ("runner", "consumer", "catalog", "runtime"):
            (root / name).mkdir()
        return SimpleNamespace(generator_commit="a" * 40, visibility="public", as_of="2026-12-09T11:16:04Z",
            repository="egohygiene/relay", repository_id="1", source_commit="b" * 40, run_id="2", run_attempt="1",
            event_name="workflow_dispatch", retention_days=30, maximum_age_seconds=86400,
            maximum_last_known_age_seconds=2678400, output=root / "runner/output", runner_temp=root / "runner",
            repository_root=root / "consumer", catalog_root=root / "catalog", runtime=root / "runtime",
            captured_inputs=None, github_output=root / "runner/outputs")

    def test_only_the_eight_fixed_builtin_phases_can_reach_stderr(self):
        self.assertEqual(artifact.GLOBAL_FAILURE_PHASES, {"invocation", "catalog-acquisition", "runtime-acquisition",
            "plan-admission", "output-initialization", "artifact-acquisition", "assembly", "handoff-output"})
        for phase in artifact.GLOBAL_FAILURE_PHASES:
            with self.subTest(phase=phase):
                def deny(args):
                    args._global_failure_phase = phase
                    raise ValueError(PRIVATE)
                self.assertEqual(self.invoke(self.basic(), deny), (3, GENERIC + " (phase=" + phase + ")\n"))

    def test_all_existing_caught_raw_error_classes_are_private(self):
        for error in (artifact.snapshot.ArtifactError(PRIVATE), OSError(PRIVATE), ValueError(PRIVATE), KeyError(PRIVATE),
                      TypeError(PRIVATE), ImportError(PRIVATE), RecursionError(PRIVATE), zlib.error(PRIVATE), subprocess.SubprocessError(PRIVATE)):
            with self.subTest(kind=type(error).__name__):
                def deny(args):
                    args._global_failure_phase = "assembly"
                    raise error
                self.assertEqual(self.invoke(self.basic(), deny), (3, GENERIC + " (phase=assembly)\n"))

    def test_error_subclasses_are_never_formatted_or_compared(self):
        def deny(args):
            args._global_failure_phase = "assembly"
            raise HostileError()
        self.assertEqual(self.invoke(self.basic(), deny), (3, GENERIC + " (phase=assembly)\n"))

    def test_unknown_missing_and_non_builtin_phases_keep_exact_generic_fallback(self):
        for phase in (PRIVATE, "assembly" + PRIVATE, "", None, 1, ["assembly"], {"assembly"}, HostileString("assembly")):
            with self.subTest(kind=type(phase).__name__):
                def deny(args):
                    args._global_failure_phase = phase
                    raise HostileError()
                self.assertEqual(self.invoke(self.basic(), deny), (3, GENERIC + "\n"))
        def missing(args):
            del args._global_failure_phase
            raise HostileError()
        self.assertEqual(self.invoke(self.basic(), missing), (3, GENERIC + "\n"))

    def test_success_zero_and_silent_stderr_are_unchanged(self):
        self.assertEqual(self.invoke(self.basic(), lambda _args: 0), (0, ""))

    def test_invocation_denial_stays_before_reads_and_outputs(self):
        args = self.basic()
        args.visibility = "private"
        with patch.object(artifact.transport, "request") as request:
            self.assertEqual(self.invoke(args), (3, GENERIC + " (phase=invocation)\n"))
            request.assert_not_called()

    def test_catalog_and_runtime_acquisition_failures_have_their_own_phase(self):
        for phase, catalog_missing in (("catalog-acquisition", True), ("runtime-acquisition", False)):
            with self.subTest(phase=phase), tempfile.TemporaryDirectory() as directory:
                args = self.fixture(directory)
                args.catalog_root = None if catalog_missing else args.catalog_root
                args.runtime = None
                external = SimpleNamespace(acquire=lambda *_args, **_kwargs: (_ for _ in ()).throw(HostileError()))
                with patch.object(artifact, "module", return_value=external), patch.object(artifact.transport, "request") as request:
                    self.assertEqual(self.invoke(args), (3, GENERIC + " (phase=" + phase + ")\n"))
                    self.assertFalse(args.output.exists())
                    request.assert_not_called()

    def test_plan_denial_does_not_initialize_output(self):
        with tempfile.TemporaryDirectory() as directory:
            args = self.fixture(directory)
            with patch.object(artifact, "plan", side_effect=HostileError()), patch.object(artifact.transport, "request") as request:
                self.assertEqual(self.invoke(args), (3, GENERIC + " (phase=plan-admission)\n"))
                self.assertFalse(args.output.exists())
                request.assert_not_called()

    def test_output_initialization_failure_has_no_provider_read(self):
        with tempfile.TemporaryDirectory() as directory:
            args = self.fixture(directory)
            mkdir = Path.mkdir
            def deny(path, *values, **kwargs):
                if path == args.output:
                    raise HostileError()
                return mkdir(path, *values, **kwargs)
            with patch.object(artifact, "plan", return_value=([], {}, {})), patch.object(Path, "mkdir", deny), patch.object(artifact.transport, "request") as request:
                self.assertEqual(self.invoke(args), (3, GENERIC + " (phase=output-initialization)\n"))
                request.assert_not_called()

    def test_unexpected_global_repository_loop_failure_is_closed(self):
        with tempfile.TemporaryDirectory() as directory:
            args = self.fixture(directory)
            with patch.object(artifact, "plan", return_value=([{}], {}, {})):
                self.assertEqual(self.invoke(args), (3, GENERIC + " (phase=artifact-acquisition)\n"))

    def test_native_assembly_and_handoff_output_phases_are_distinct(self):
        for phase in ("assembly", "handoff-output"):
            with self.subTest(phase=phase), tempfile.TemporaryDirectory() as directory:
                args = self.fixture(directory)
                def assemble(_native):
                    if phase == "assembly":
                        raise HostileError()
                    return {"fleet_snapshot_candidate": None, "status": "unavailable", "runtime": {}, "repositories": []}
                external = SimpleNamespace(assemble=assemble)
                write = artifact.write
                def deny(path, content):
                    if path.name == "public-fleet.review.json":
                        raise HostileError()
                    return write(path, content)
                with patch.object(artifact, "plan", return_value=([], {}, {"revision": "c" * 40})), patch.object(artifact, "module", return_value=external), patch.object(artifact, "write", side_effect=deny):
                    self.assertEqual(self.invoke(args), (3, GENERIC + " (phase=" + phase + ")\n"))


if __name__ == "__main__":
    unittest.main()
