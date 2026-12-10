# Copyright 2026 Ego Hygiene
# SPDX-License-Identifier: MIT

"""Tests for Relay action discovery and catalog integrity."""

from __future__ import annotations

import importlib.util
import json
from pathlib import Path
import unittest

REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
MODULE_PATH = REPOSITORY_ROOT / "scripts/validate_actions.py"
SPEC = importlib.util.spec_from_file_location("validate_actions", MODULE_PATH)
assert SPEC is not None
assert SPEC.loader is not None
validator = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(validator)


class ActionCatalogTests(unittest.TestCase):
    """Require every public action to remain packaged and discoverable."""

    def test_catalog_matches_discovered_actions(self) -> None:
        self.assertEqual(validator.validate_catalog(REPOSITORY_ROOT), [])

    def test_expected_first_release_actions_are_present(self) -> None:
        self.assertEqual(
            validator.discovered_action_paths(REPOSITORY_ROOT),
            {
                "actions/artifact-budget",
                "actions/normalize-repository-report",
                "actions/preserve-ci-report",
                "actions/publish-report-snapshot",
                "actions/repository-continuity-preflight",
                "actions/repository-intelligence",
                "actions/repository-intelligence-deployment-provenance",
                "actions/repository-journal",
                "actions/repository-labels",
                "actions/stale-pull-requests",
                "actions/validate-release-bundle",
                "actions/validate-publication-site",
                "actions/verify-publication-pages",
                "actions/verify-release-plan",
            },
        )

    def test_reusable_workflow_resolves_its_own_relay_revision(self) -> None:
        workflow = (
            REPOSITORY_ROOT / ".github/workflows/repository-intelligence.yml"
        ).read_text(encoding="utf-8")

        self.assertIn("uses: $/actions/repository-intelligence", workflow)
        self.assertNotIn("uses: ./actions/repository-intelligence", workflow)
        for filename in ("repository-journal.yml", "repository-journal-copilot.yml"):
            journal_workflow = (
                REPOSITORY_ROOT / ".github/workflows" / filename
            ).read_text(encoding="utf-8")
            self.assertIn("uses: $/actions/repository-journal", journal_workflow)
            self.assertNotIn("uses: ./actions/repository-journal", journal_workflow)
        self.assertEqual(
            validator.discovered_reusable_workflows(REPOSITORY_ROOT),
            {
                ".github/workflows/artifact-budget.yml",
                ".github/workflows/publication-pages.yml",
                ".github/workflows/publication-review.yml",
                ".github/workflows/continuity-preflight.yml",
                ".github/workflows/egolint-native.yml",
                ".github/workflows/repository-architecture-validation.yml",
                ".github/workflows/label-sync-apply.yml",
                ".github/workflows/label-sync-plan.yml",
                ".github/workflows/pull-request-label-apply.yml",
                ".github/workflows/pull-request-label-plan.yml",
                ".github/workflows/release-artifact.yml",
                ".github/workflows/release-prepare.yml",
                ".github/workflows/repository-intelligence.yml",
                ".github/workflows/repository-journal-copilot.yml",
                ".github/workflows/repository-journal.yml",
                ".github/workflows/semantic-release.yml",
                ".github/workflows/stale-pull-requests.yml",
            },
        )

    def test_dashboard_action_guards_artifact_path_scope(self) -> None:
        action = (
            REPOSITORY_ROOT / "actions/repository-intelligence/action.yml"
        ).read_text(encoding="utf-8")

        self.assertIn("^[A-Za-z0-9._-]+(/[A-Za-z0-9._-]+)*$", action)
        self.assertIn("reports-directory and output-directory must not overlap", action)
        self.assertIn("repository must not override the GitHub workflow repository", action)
        self.assertEqual(
            action.count(
                "${INPUT_WORK_DIRECTORY},${INPUT_REPORTS_DIRECTORY},${INPUT_OUTPUT_DIRECTORY}"
            ),
            2,
        )
        workflow_identity = action.index(
            'if [[ "${RELAY_WORKFLOW_REPOSITORY}" == "egohygiene/relay"'
        )
        direct_action_identity = action.index(
            'elif [[ "${generator_repository}" == "egohygiene/relay"'
        )
        self.assertLess(workflow_identity, direct_action_identity)
        self.assertIn(
            "egohygiene/relay/.github/workflows/repository-intelligence.yml@*",
            action,
        )
        self.assertIn("INPUT_MAX_DEPTH > 20", action)
        self.assertIn(
            'value: "${{ inputs.output-directory }}/decisions/index.html"',
            action,
        )
        self.assertIn(
            'value: "${{ inputs.output-directory }}/journey/index.html"',
            action,
        )

    def test_repository_intelligence_workflow_evidence_helper_is_internal(self) -> None:
        """Package the exact-revision helper without publishing another action surface."""

        helper = REPOSITORY_ROOT / "actions/repository-intelligence/workflow-evidence"
        self.assertTrue((helper / "action.yml").is_file())
        self.assertTrue((helper / "README.md").is_file())
        self.assertTrue(
            (
                helper
                / "scripts/repository_intelligence_workflow_evidence.py"
            ).is_file()
        )
        self.assertNotIn(
            "actions/repository-intelligence/workflow-evidence",
            validator.discovered_action_paths(REPOSITORY_ROOT),
        )
        catalog = json.loads(
            (REPOSITORY_ROOT / "action-catalog.json").read_text(encoding="utf-8")
        )
        self.assertNotIn(
            "actions/repository-intelligence/workflow-evidence",
            {entry["path"] for entry in catalog["actions"]},
        )

    def test_validation_and_release_gates_are_present(self) -> None:
        validation = (REPOSITORY_ROOT / ".github/workflows/validate.yml").read_text(
            encoding="utf-8"
        )
        release = (REPOSITORY_ROOT / ".github/workflows/release.yml").read_text(
            encoding="utf-8"
        )
        reusable = (
            REPOSITORY_ROOT / ".github/workflows/repository-intelligence.yml"
        ).read_text(encoding="utf-8")

        self.assertIn("python3 -m unittest discover", validation)
        self.assertIn("python3 -m compileall", validation)
        self.assertIn("bash -n", validation)
        self.assertIn("uses: $/.github/workflows/repository-intelligence.yml", validation)
        self.assertIn("uses: $/.github/workflows/artifact-budget.yml", validation)
        self.assertIn("Verify reusable-workflow generator provenance", reusable)
        self.assertIn('EXPECTED_WORKFLOW_REF: "${{ job.workflow_ref }}"', reusable)
        self.assertIn("workflow_dispatch:", release)
        self.assertIn("release.json", release)
        self.assertIn("uses: $/.github/workflows/semantic-release.yml", release)
        self.assertNotIn("  push:", release)

    def test_pull_request_label_handoff_recomputes_before_writing(self) -> None:
        planner = (
            REPOSITORY_ROOT / ".github/workflows/pull-request-label-plan.yml"
        ).read_text(encoding="utf-8")
        apply = (
            REPOSITORY_ROOT / ".github/workflows/pull-request-label-apply.yml"
        ).read_text(encoding="utf-8")

        self.assertIn('ref: "${{ github.event.pull_request.base.sha }}"', planner)
        self.assertNotIn("pull_request_target", planner + apply)
        self.assertIn("actions/runs/${RUN_ID}/pull_requests", apply)
        self.assertIn("Independently recompute the trusted plan", apply)
        self.assertIn('ref: "${{ steps.provider.outputs.base-sha }}"', apply)
        self.assertIn('CANDIDATE_SHA256: "${{ steps.candidate.outputs.plan-sha256 }}"', apply)
        self.assertIn('TRUSTED_SHA256: "${{ steps.trusted.outputs.plan-sha256 }}"', apply)
        self.assertIn('plan: ".relay/trusted-pull-request-label-plan.json"', apply)

    def test_extracted_v1_contract_ids_remain_compatible(self) -> None:
        expected_ids = {
            "actions/artifact-budget/schemas/artifact-budget-report.schema.json":
                "https://egohygiene.github.io/relay/contracts/artifact-budget-report/v1/schema.json",
            "actions/repository-intelligence/schemas/repository-analytics.schema.json":
                "https://egohygiene.github.io/contracts/repository-analytics/v1/schema.json",
            "actions/repository-intelligence/schemas/repository-tree.schema.json":
                "https://egohygiene.github.io/contracts/repository-tree/v1/schema.json",
            "actions/repository-intelligence/schemas/repository-intelligence-dashboard.schema.json":
                "https://egohygiene.dev/schemas/repository-intelligence-dashboard/v3.json",
            "actions/repository-intelligence/schemas/repository-intelligence-build-manifest.schema.json":
                "https://egohygiene.github.io/relay/contracts/repository-intelligence-build-manifest/v1/schema.json",
            "actions/repository-intelligence-deployment-provenance/schemas/consumer-route-baseline.schema.json":
                "https://egohygiene.github.io/relay/contracts/repository-intelligence-consumer-route-baseline/v1/schema.json",
            "actions/repository-intelligence-deployment-provenance/schemas/composition-verification.schema.json":
                "https://egohygiene.github.io/relay/contracts/repository-intelligence-composition-verification/v1/schema.json",
            "actions/repository-intelligence-deployment-provenance/schemas/deployment-receipt.schema.json":
                "https://egohygiene.github.io/relay/contracts/repository-intelligence-deployment-receipt/v1/schema.json",
            "actions/repository-intelligence/workflow-evidence/schemas/repository-intelligence-workflow-report.schema.json":
                "https://egohygiene.github.io/relay/contracts/repository-intelligence-workflow-report/v1/schema.json",
            "actions/normalize-repository-report/schemas/repository-report-summary.schema.json":
                "https://egohygiene.dev/schemas/repository-report-summary/v1.json",
            "actions/preserve-ci-report/schemas/ci-report-manifest.schema.json":
                "https://egohygiene.github.io/relay/contracts/ci-report-manifest/v1/schema.json",
        }

        for relative_path, expected_id in expected_ids.items():
            document = json.loads(
                (REPOSITORY_ROOT / relative_path).read_text(encoding="utf-8")
            )
            self.assertEqual(document["$id"], expected_id)

    def test_new_provenance_contract_uses_the_relay_namespace(self) -> None:
        document = json.loads(
            (
                REPOSITORY_ROOT
                / "actions/repository-intelligence/schemas/"
                "repository-intelligence-provenance.schema.json"
            ).read_text(encoding="utf-8")
        )

        self.assertEqual(
            document["$id"],
            "https://egohygiene.github.io/relay/contracts/"
            "repository-intelligence-provenance/v1/schema.json",
        )
        self.assertEqual(
            document["properties"]["schema"]["const"],
            "egohygiene.relay.repository-intelligence-provenance/v1",
        )


if __name__ == "__main__":
    unittest.main()
