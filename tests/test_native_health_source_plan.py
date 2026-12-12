# Copyright 2026 Ego Hygiene
# SPDX-License-Identifier: MIT

"""Keep native Health transport and explicit source selection unambiguous."""

import importlib.util
import json
from pathlib import Path
import tempfile
import unittest

SCRIPTS = Path(__file__).resolve().parents[1] / "actions/repository-intelligence/scripts"


def load(name, filename):
    spec = importlib.util.spec_from_file_location(name, SCRIPTS / filename)
    result = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(result)
    return result


composer = load("native_plan_composer", "prepare_repository_sources_build.py")
plan = load("native_plan_inputs", "repository_source_capture_inputs.py")
transport = load("native_plan_transport", "repository_capture_artifact.py")
native = load("native_plan_selection", "repository_native_health_build.py")


class NativeHealthPlanTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name)
        self.plan = self.root / "source-plan.json"

    def args(self, *extra):
        return composer.parser().parse_args(["--repository-root", str(self.root),
            "--repository", "egohygiene/identity", "--visibility", "public",
            "--source-commit", "1" * 40, "--observed-at", "2026-12-10T00:00:00Z", *extra])

    def write_plan(self, report="native.json", selection="selection.json"):
        value = {"schema": plan.SCHEMA, "native_health": {"report": report, "selection": selection}}
        self.plan.write_text(json.dumps(value))
        return self.plan.read_bytes()

    def test_runtime_acquisition_replays_plan_without_duplicate_expanded_flags(self):
        self.write_plan()
        args = self.args("--capture-plan", str(self.plan))
        first = plan.apply(args)
        replay = composer.replay_arguments(args, self.root / "trusted-runtime")
        self.assertNotIn("--native-health-report", replay)
        self.assertNotIn("--native-health-selection", replay)
        replayed = composer.parser().parse_args(replay)
        self.assertEqual(plan.apply(replayed), first)
        self.assertEqual(replayed.native_health_report, args.native_health_report)
        self.assertEqual(replayed.native_health_selection, args.native_health_selection)

    def test_transport_inventory_contains_only_the_explicit_json_inputs(self):
        raw = self.write_plan()
        self.assertEqual(transport.plan_selection(self.root, raw), {
            "source-plan.json": "plan", "native.json": "native-health-report",
            "selection.json": "native-health-selection"})
        raw = self.write_plan(report=None)
        self.assertEqual(transport.plan_selection(self.root, raw), {
            "source-plan.json": "plan", "selection.json": "native-health-selection"})

    def test_plan_and_explicit_or_aliased_selection_are_denied(self):
        self.write_plan()
        args = self.args("--capture-plan", str(self.plan), "--native-health-selection", str(self.root / "other.json"))
        with self.assertRaises(ValueError):
            plan.apply(args)
        raw = self.write_plan(selection="native.json")
        with self.assertRaises(ValueError):
            transport.plan_selection(self.root, raw)

    def test_unadmitted_identity_is_denied_before_the_selection_path(self):
        class PoisonPath:
            def absolute(self):
                raise AssertionError("unadmitted source selected a private path")

        args = self.args()
        args.repository = "egohygiene/not-admitted"
        args.native_health_selection = PoisonPath()
        with self.assertRaises(ValueError):
            native.selection(args)

    def test_missing_capture_requires_absent_report_and_no_asserted_digests(self):
        selected = {"schema": native.SELECTION, "repository": "egohygiene/identity",
            "source_commit": "1" * 40, "source_tree": "2" * 40,
            "producer_revision": "f26e5a17e0114792d342db2817b004b4d61d15e9",
            "capture_state": "missing", "maximum_age_seconds": 86400,
            "expected_report_sha256": None, "expected_policy_sha256": None, "expected_executable_sha256": None}
        path = self.root / "selection.json"
        path.write_text(json.dumps(selected))
        args = self.args("--native-health-selection", str(path))
        self.assertEqual(native.selection(args)[0], selected)
        args.native_health_report = self.root / "unread.json"
        with self.assertRaises(ValueError):
            native.selection(args)
        args.native_health_report = None
        selected["expected_report_sha256"] = "3" * 64
        path.write_text(json.dumps(selected))
        with self.assertRaises(ValueError):
            native.selection(args)


if __name__ == "__main__":
    unittest.main()
