# Copyright 2026 Ego Hygiene
# SPDX-License-Identifier: MIT

"""Exercise native report bindings and public projections, independently of producer execution."""

from copy import deepcopy
import importlib.util
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
MODULE = ROOT / "actions/repository-intelligence/scripts/collect_native_health_report.py"
SPEC = importlib.util.spec_from_file_location("native_health_under_test", MODULE)
adapter = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(adapter)
PRODUCER = "f26e5a17e0114792d342db2817b004b4d61d15e9"
COMMIT, TREE = "1" * 40, "2" * 40
POLICY, EXECUTABLE = "3" * 64, "4" * 64
OBSERVED = "2026-12-10T00:02:00Z"


def report(*, mode="observe", findings=True):
    """Synthetic canonical-shape control; actual native canaries are recorded separately."""
    tool = {"schema_version": 1, "tool_id": "egolint.test", "owner": "fixture-owner",
            "policy_source": "fixture-policy", "status": "failed_findings" if findings else "passed",
            "enforcement": "blocking", "finding_count": int(findings), "warning_count": 0, "evidence": []}
    finding = {"schema_version": 1, "id": "fixture-finding", "rule": {"tool_id": "egolint.test", "rule_id": "fixture-rule"},
               "severity": "error", "message": "private finding prose", "evidence": [],
               "ownership": {"owner": "fixture-owner", "policy_source": "fixture-policy"}}
    return {"schema_version": 1, "generated_at_unix": 1796860800, "operation": "check",
            "status": "findings" if findings else "clean", "egolint_exit_code": int(findings and mode == "enforce"),
            "image": "native-fixture", "profile": {"schema_version": 1, "name": "fast",
                "scope": "changed_files_with_repository_policy", "purpose": "fixture", "policy_source": "fixture-policy"},
            "source": {"commit": COMMIT, "tree": TREE, "dirty": False}, "policy_sha256": POLICY,
            "config_sources": ["private-config-path"], "report_path": ".reports/egolint/run.json",
            "completeness": "normalized", "summary": {"normalized_tool_results": 1,
                "normalized_findings": int(findings), "normalized_suppressions": 0},
            "tool_results": [tool], "findings": [finding] if findings else [], "suppressions": [], "evidence": [],
            "enforcement": {"schema_version": 1, "mode": mode, "invocation": "workflow_dispatch",
                "execution_skipped": False, "baseline_status": "not_used", "baseline_sha256": None,
                "executable_sha256": EXECUTABLE, "effective_exit_code": int(findings and mode == "enforce"),
                "changes": [], "reason": "private producer reason"}}


class NativeHealthTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.path = Path(self.tmp.name) / "run.json"

    def admit(self, value=None, **overrides):
        value = report() if value is None else value
        raw = adapter.encoded(value)
        self.path.write_bytes(raw)
        options = {"repository": "egohygiene/mantle", "source_commit": COMMIT, "source_tree": TREE,
                   "observed_at": OBSERVED, "report_path": self.path,
                   "expected_report_sha256": adapter.digest(raw), "expected_policy_sha256": POLICY,
                   "expected_executable_sha256": EXECUTABLE, "producer_revision": PRODUCER}
        options.update(overrides)
        result = adapter.admit_native_report(**options)
        adapter.validate_result(result, options["repository"], options["source_commit"], options["source_tree"], options["observed_at"])
        return result

    def test_native_findings_are_independent_of_observe_and_enforce_exit(self):
        observe, enforce = self.admit(), self.admit(report(mode="enforce"))
        self.assertEqual(observe["retained"]["status"], "admitted")
        self.assertEqual(observe["checks"][1], enforce["checks"][1])
        self.assertEqual(observe["checks"][1]["state"]["value"], "findings")
        self.assertEqual(observe["checks"][0]["state"]["value"], "success")
        self.assertEqual(observe["checks"][0]["attributes"]["effective_exit_code"], 0)
        self.assertEqual(enforce["checks"][0]["attributes"]["effective_exit_code"], 1)
        self.assertEqual(observe["coverage"]["collection"], "partial")

    def test_clean_native_report_has_observed_clear_findings_without_total_inventory(self):
        result = self.admit(report(findings=False))
        self.assertEqual(result["checks"][1]["state"]["value"], "clear")
        self.assertEqual(result["retained"]["tool_count"], 1)
        self.assertEqual(result["coverage"]["collection"], "partial")

    def test_source_tree_dirty_and_unbound_legacy_are_rejected(self):
        for mutate in (lambda x:x.pop("source"), lambda x:x["source"].update(commit="5" * 40),
                       lambda x:x["source"].update(tree="6" * 40), lambda x:x["source"].update(dirty=True),
                       lambda x:x.pop("policy_sha256"), lambda x:x.pop("enforcement")):
            value = report(); mutate(value)
            with self.subTest(value=value.get("source")):
                result = self.admit(value)
                self.assertEqual(result["retained"]["status"], "rejected")
                self.assertEqual(result["checks"], [])
                self.assertIsNone(result["retained"]["report_sha256"])

    def test_independent_digest_and_producer_selection_are_required(self):
        for key in ("expected_report_sha256", "expected_policy_sha256", "expected_executable_sha256"):
            with self.subTest(key=key):
                self.assertEqual(self.admit(**{key:"9" * 64})["retained"]["status"], "rejected")
        self.assertEqual(self.admit(producer_revision="9" * 40)["retained"]["status"], "rejected")

    def test_original_clock_stale_and_future_are_not_retimed(self):
        stale = self.admit(observed_at="2026-12-11T00:00:00Z")
        self.assertEqual(stale["checks"][0]["freshness"], "stale")
        self.assertEqual(stale["retained"]["generated_at"], "2026-12-10T00:00:00Z")
        future = self.admit(observed_at="2026-12-09T23:59:59Z")
        self.assertEqual(future["retained"]["status"], "rejected")

    def test_missing_failed_cancelled_and_skipped_do_not_create_observed_checks(self):
        for state in ("missing", "unavailable", "failed", "cancelled", "skipped"):
            with self.subTest(state=state):
                result = self.admit(capture_state=state, report_path=None, expected_report_sha256=None,
                                    expected_policy_sha256=None, expected_executable_sha256=None)
                self.assertEqual(result["checks"], [])
                self.assertEqual(result["retained"]["capture_state"], state)
                self.assertNotIn(result["coverage"]["collection"], {"observed", "observed_empty"})

    def test_native_manual_skip_and_incomplete_execution_keep_unknown_findings(self):
        value = report(findings=False)
        value["tool_results"] = []; value["summary"]["normalized_tool_results"] = 0
        value["enforcement"].update(mode="manual", invocation="push", execution_skipped=True)
        skipped = self.admit(value)
        self.assertEqual(skipped["checks"][0]["state"]["value"], "skipped")
        self.assertEqual(skipped["checks"][1]["state"]["value"], "unknown")
        value = report(); value["completeness"] = "partial"
        self.assertEqual(self.admit(value)["checks"][1]["state"]["value"], "unknown")

    def test_execution_failure_is_independent_of_partial_findings_and_observe_mode(self):
        value = report(); value["status"] = "execution_error"; value["completeness"] = "partial"
        value["egolint_exit_code"] = value["enforcement"]["effective_exit_code"] = 3
        value["tool_results"][0]["status"] = "execution_error"
        result = self.admit(value)
        self.assertEqual(result["checks"][0]["state"]["value"], "failure")
        self.assertEqual(result["checks"][1]["state"]["value"], "unknown")
        self.assertEqual(result["checks"][1]["attributes"]["total"], 1)
        value["egolint_exit_code"] = value["enforcement"]["effective_exit_code"] = 0
        self.assertEqual(self.admit(value)["retained"]["status"], "rejected")

    def test_untrusted_strings_do_not_enter_graph_or_change_public_projection(self):
        first = self.admit()
        value = report(); value["findings"][0]["message"] = "/private/path SECRET=fixture <script>"
        value["config_sources"] = ["/private/config"]
        value["enforcement"]["reason"] = "private changed reason"
        value["tool_results"][0]["owner"] = "private actor"
        second = self.admit(value)
        for key in ("sources", "checks", "coverage"):
            self.assertEqual(first[key], second[key])
        self.assertNotIn("/private/", json.dumps(second))
        self.assertNotIn("private actor", json.dumps(second))

    def test_private_and_unknown_inputs_are_excluded_before_poisoned_paths_or_hashes(self):
        class Poison:
            def __fspath__(self):
                raise AssertionError("excluded report path inspected")
            def __str__(self):
                raise AssertionError("excluded metadata inspected")
        for repository in ("egohygiene/private-fixture", "elsewhere/public", "egohygiene/alias"):
            result = adapter.admit_native_report(repository, Poison(), Poison(), Poison(), Poison(),
                expected_report_sha256=Poison(), expected_policy_sha256=Poison(),
                expected_executable_sha256=Poison(), producer_revision=Poison())
            self.assertEqual(result, adapter._denied())
            self.assertNotIn(repository, json.dumps(result))

    def test_counts_exit_and_receipt_tampering_are_rejected(self):
        value = report(); value["summary"]["normalized_findings"] = 7
        self.assertEqual(self.admit(value)["retained"]["status"], "rejected")
        value = report(); value["enforcement"]["effective_exit_code"] = 1
        self.assertEqual(self.admit(value)["retained"]["status"], "rejected")
        result = self.admit(); bad = deepcopy(result); bad["checks"][1]["attributes"]["total"] = 0
        with self.assertRaises(adapter.NativeHealthError):
            adapter.validate_result(bad, "egohygiene/mantle", COMMIT, TREE, OBSERVED)
        for mutate in (lambda x:x["checks"][1]["attributes"].update(total=True),
                       lambda x:x["checks"][1]["attributes"].update(total=1.0),
                       lambda x:x["retained"].update(capture_state=[])):
            bad = deepcopy(result); mutate(bad)
            with self.assertRaises(adapter.NativeHealthError):
                adapter.validate_result(bad, "egohygiene/mantle", COMMIT, TREE, OBSERVED)

    def test_symlink_report_is_rejected(self):
        target = Path(self.tmp.name) / "actual.json"; target.write_bytes(adapter.encoded(report()))
        link = Path(self.tmp.name) / "link.json"; link.symlink_to(target)
        self.assertEqual(self.admit(report_path=link)["retained"]["status"], "rejected")

    def test_stdlib_receipt_validation_and_closed_schema_agree(self):
        import jsonschema
        schema = json.loads((ROOT / "actions/repository-intelligence/schemas/native-health-admission.v1.schema.json").read_text())
        for value in (self.admit(), self.admit(capture_state="cancelled", report_path=None,
                     expected_report_sha256=None, expected_policy_sha256=None, expected_executable_sha256=None), adapter._denied()):
            jsonschema.Draft202012Validator(schema).validate(value)
        path = Path(self.tmp.name) / "admission.json"; path.write_bytes(adapter.encoded(self.admit()))
        code = "import importlib.util,json; s=importlib.util.spec_from_file_location('n',%r);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);m.validate_result(json.load(open(%r)),'egohygiene/mantle',%r,%r,%r)" % (str(MODULE), str(path), COMMIT, TREE, OBSERVED)
        subprocess.run([sys.executable, "-S", "-c", code], check=True, capture_output=True)

    def test_same_captured_bytes_reproduce_across_differently_named_adapter_checkouts(self):
        first = self.admit()
        checkout = Path(self.tmp.name) / "different-checkout-name"
        action = Path("actions/repository-intelligence")
        resources = ["scripts/collect_native_health_report.py", "scripts/public_catalog_admission.py",
                     "contracts/native-health-report.v1.lock.json", "contracts/native-health/egolint-report.schema.json",
                     "contracts/public-fleet-catalog-admission.v1.lock.json",
                     "contracts/public-repositories.hygiene-eaee94c.json"]
        for name in resources:
            dest = checkout / action / name; dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(ROOT / action / name, dest)
        spec = importlib.util.spec_from_file_location("different_native_health_checkout", checkout / action / "scripts/collect_native_health_report.py")
        other = importlib.util.module_from_spec(spec); spec.loader.exec_module(other)
        raw = adapter.encoded(report()); path = checkout / "captured-report.json"; path.write_bytes(raw)
        second = other.admit_native_report("egohygiene/mantle", COMMIT, TREE, OBSERVED, path,
            expected_report_sha256=adapter.digest(raw), expected_policy_sha256=POLICY,
            expected_executable_sha256=EXECUTABLE, producer_revision=PRODUCER)
        self.assertEqual(first, second)


if __name__ == "__main__":
    unittest.main()
