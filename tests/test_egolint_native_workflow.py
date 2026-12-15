# Copyright 2026 Ego Hygiene
# SPDX-License-Identifier: MIT

"""Qualify the native trial contract and execute its real Bash boundaries offline."""

from __future__ import annotations

import importlib.util
import itertools
import json
import os
import subprocess
import tempfile
import unittest
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
WORKFLOW = ROOT / ".github/workflows/egolint-native.yml"
PRODUCER = "5c0f8e8914c8ce1ee0cf37e66fdf9d2f85ee4d77"


class EgoLintNativeWorkflowTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        # BaseLoader keeps GitHub's YAML 1.2 `on` spelling intact.
        cls.workflow = yaml.load(WORKFLOW.read_text(), Loader=yaml.BaseLoader)
        cls.job = cls.workflow["jobs"]["check"]
        cls.steps = cls.job["steps"]

    def step(self, identifier: str) -> dict:
        return next(step for step in self.steps if step.get("id") == identifier)

    def run_bash(self, script: str, **environment: str) -> tuple[int, str]:
        with tempfile.TemporaryDirectory() as temporary:
            output = Path(temporary) / "outputs"
            completed = subprocess.run(
                ["bash", "--noprofile", "--norc", "-c", script],
                env={
                    "PATH": os.environ["PATH"],
                    "GITHUB_OUTPUT": str(output),
                    "GITHUB_EVENT_NAME": "workflow_dispatch",
                    "GITHUB_RUN_ID": "101",
                    "GITHUB_RUN_ATTEMPT": "1",
                    "PROFILE": "fast",
                    "ENFORCEMENT": "observe",
                    "RETENTION_DAYS": "3",
                    **environment,
                },
                capture_output=True,
                text=True,
                check=False,
                timeout=5,
            )
            return completed.returncode, output.read_text() if output.exists() else ""

    def test_immutable_producer_is_separate_from_read_only_consumer(self) -> None:
        self.assertEqual(self.workflow["on"].keys(), {"workflow_call"})
        self.assertEqual(self.workflow["permissions"], {"contents": "read"})
        self.assertEqual(self.job["permissions"], {"contents": "read"})
        self.assertEqual(self.job["timeout-minutes"], "20")
        self.assertEqual(self.job["env"]["EGOLINT_SOURCE_REVISION"], PRODUCER)
        checkouts = [
            step
            for step in self.steps
            if step.get("uses", "").startswith("actions/checkout@")
        ]
        self.assertEqual(len(checkouts), 2)
        consumer, producer = [step["with"] for step in checkouts]
        self.assertEqual(consumer["path"], "consumer")
        self.assertEqual(consumer["ref"], "${{ github.sha }}")
        self.assertEqual(consumer["fetch-depth"], "0")
        self.assertEqual(producer["path"], "_egolint")
        self.assertEqual(producer["repository"], "egohygiene/egolint")
        self.assertEqual(producer["ref"], "${{ env.EGOLINT_SOURCE_REVISION }}")
        self.assertTrue(
            all(step["with"]["persist-credentials"] == "false" for step in checkouts)
        )
        check = self.step("check")
        self.assertEqual(check["uses"], "./_egolint")
        self.assertEqual(check["with"]["command"], "validate")
        self.assertEqual(check["with"]["workspace"], "consumer")
        self.assertEqual(check["with"]["changed-only"], "false")
        for name in ("profile", "config", "enforcement", "evaluation-date"):
            self.assertEqual(check["with"][name], "${{ inputs." + name + " }}")
        source = WORKFLOW.read_text()
        for forbidden in (
            "secrets:",
            "secrets.",
            "actions/cache",
            "contents: write",
            "pages: write",
            "id-token:",
        ):
            self.assertNotIn(forbidden, source)

    def test_workflow_catalog_and_cancellation_contract_include_native_trial(
        self,
    ) -> None:
        spec = importlib.util.spec_from_file_location(
            "relay_egolint_catalog", ROOT / "scripts/validate_actions.py"
        )
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        errors = []
        module.validate_workflow_catalog(ROOT, errors)
        self.assertEqual(errors, [])
        packages = json.loads((ROOT / "action-catalog.json").read_text())["workflows"]
        package = next(item for item in packages if item["id"] == "egolint-native")
        self.assertEqual(package["path"], ".github/workflows/egolint-native.yml")
        self.assertEqual(package["permissions"], {"contents": "read"})
        entries = json.loads((ROOT / "catalog/ci-run-lifecycle.json").read_text())[
            "workflows"
        ]
        entry = next(entry for entry in entries if entry["id"] == "egolint-native")
        self.assertEqual(entry["class"], "supersedable-check")
        self.assertIn(
            "${{ github.workflow_ref }}", self.workflow["concurrency"]["group"]
        )

    def test_real_preflight_accepts_supported_profiles_modes_and_events(self) -> None:
        for profile, mode, event in itertools.product(
            ("fast", "holistic", "security", "dependency-debt"),
            ("manual", "observe", "ratchet", "enforce"),
            ("workflow_dispatch", "pull_request", "push", "schedule", "release"),
        ):
            with self.subTest(profile=profile, mode=mode, event=event):
                code, output = self.run_bash(
                    self.step("preflight")["run"],
                    PROFILE=profile,
                    ENFORCEMENT=mode,
                    GITHUB_EVENT_NAME=event,
                )
                self.assertEqual(code, 0)
                self.assertEqual(output, "artifact-name=egolint-native-101-1\n")

    def test_real_preflight_denies_unsupported_and_control_inputs_before_checkout(
        self,
    ) -> None:
        cases = [
            {"GITHUB_EVENT_NAME": "pull_request_target"},
            {"GITHUB_EVENT_NAME": "workflow_run"},
            {"GITHUB_EVENT_NAME": ""},
            {"PROFILE": "unexpected"},
            {"ENFORCEMENT": "ignore"},
            {"PROFILE": "fast\n::warning::fixture"},
            {"RETENTION_DAYS": "0"},
            {"RETENTION_DAYS": "91"},
            {"RETENTION_DAYS": "3.5"},
            {"RETENTION_DAYS": "3\nfixture"},
            {"GITHUB_RUN_ID": "101\nfixture"},
        ]
        for case in cases:
            with self.subTest(case=case):
                code, output = self.run_bash(self.step("preflight")["run"], **case)
                self.assertEqual(code, 2)
                self.assertEqual(output, "")
        self.assertEqual(self.steps[0]["id"], "preflight")

    def test_real_final_gate_preserves_codes_and_unavailable_results(self) -> None:
        gate = self.steps[-1]
        self.assertEqual(gate["if"], "${{ always() }}")
        for status in ("0", "1", "2", "3", "4", "", "137", "4\n0"):
            with self.subTest(status=status):
                code, _ = self.run_bash(
                    gate["run"],
                    EXIT_CODE=status,
                    CHECK_OUTCOME="success" if status == "0" else "failure",
                    RETAIN_REPORTS="false",
                    UPLOAD_OUTCOME="skipped",
                )
                self.assertEqual(
                    code, int(status) if status in {"0", "1", "2", "3", "4"} else 3
                )
        code, _ = self.run_bash(
            gate["run"],
            EXIT_CODE="0",
            CHECK_OUTCOME="failure",
            RETAIN_REPORTS="false",
            UPLOAD_OUTCOME="skipped",
        )
        self.assertEqual(code, 3)

    def test_real_final_gate_refuses_failed_requested_report_retention(self) -> None:
        for status, upload in itertools.product(
            ("0", "1", "3"), ("failure", "skipped", "cancelled")
        ):
            code, _ = self.run_bash(
                self.steps[-1]["run"],
                EXIT_CODE=status,
                CHECK_OUTCOME="success" if status == "0" else "failure",
                RETAIN_REPORTS="true",
                UPLOAD_OUTCOME=upload,
            )
            self.assertEqual(code, 3)
        for status in ("0", "1", "2", "3", "4"):
            code, _ = self.run_bash(
                self.steps[-1]["run"],
                EXIT_CODE=status,
                CHECK_OUTCOME="success" if status == "0" else "failure",
                RETAIN_REPORTS="true",
                UPLOAD_OUTCOME="skipped" if status in {"2", "4"} else "success",
            )
            self.assertEqual(code, int(status))

    def test_artifact_retention_is_explicit_fixed_and_excludes_config_failure(
        self,
    ) -> None:
        call = self.workflow["on"]["workflow_call"]
        self.assertEqual(call["inputs"]["enforcement"]["default"], "observe")
        self.assertEqual(call["inputs"]["retain-reports"]["default"], "false")
        artifact = self.step("reports")
        self.assertIn("always()", artifact["if"])
        self.assertIn("inputs.retain-reports", artifact["if"])
        for status in ("0", "1", "3"):
            self.assertIn("exit-code == '" + status + "'", artifact["if"])
        self.assertNotIn("exit-code == '2'", artifact["if"])
        self.assertNotIn("exit-code == '4'", artifact["if"])
        self.assertEqual(
            artifact["with"]["path"].splitlines(),
            [
                "consumer/.reports/egolint/run.json",
                "consumer/.reports/egolint/egolint.sarif",
            ],
        )
        self.assertEqual(artifact["with"]["if-no-files-found"], "error")


if __name__ == "__main__":
    unittest.main()
