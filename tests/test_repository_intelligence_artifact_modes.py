# Copyright 2026 Ego Hygiene
# SPDX-License-Identifier: MIT

"""Read-only artifact-mode gates and the original site workflow boundary."""

import datetime
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import tempfile
import unittest

import yaml

ROOT = Path(__file__).resolve().parents[1]
BASE = "db2469f10fc4bf75dd7ff9dbb73467d8322a94dd"
WORKFLOW = ".github/workflows/repository-intelligence.yml"


def parsed(content):
    return yaml.load(content, Loader=yaml.BaseLoader)


class ArtifactModes(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.workflow = parsed((ROOT / WORKFLOW).read_text())
        cls.original = parsed(subprocess.check_output(["git", "show", BASE + ":" + WORKFLOW], cwd=ROOT, text=True))
        cls.script = cls.workflow["jobs"]["artifact_policy"]["steps"][0]["run"]

    def policy(self, **overrides):
        with tempfile.TemporaryDirectory() as temporary:
            output = Path(temporary) / "outputs"
            output.touch()
            values = {"ARTIFACT_MODE": "snapshot-seed", "ARTIFACT_EVENT": "workflow_dispatch",
                      "ARTIFACT_VISIBILITY": "public", "ARTIFACT_REPOSITORY": "egohygiene/relay",
                      "ARTIFACT_RETENTION_DAYS": "30", "GITHUB_OUTPUT": str(output)}
            values.update(overrides)
            result = subprocess.run(["bash", "-c", self.script], env={**os.environ, **values}, capture_output=True, text=True)
            return result, output.read_text()

    def test_default_site_job_is_unchanged_except_the_explicit_mode_gate(self):
        candidate = dict(self.workflow["jobs"]["generate"])
        self.assertEqual(candidate.pop("if"), "${{ inputs.artifact-mode == '' || inputs.artifact-mode == 'site' }}")
        self.assertEqual(candidate, self.original["jobs"]["generate"])
        self.assertEqual(self.workflow["permissions"], self.original["permissions"])
        self.assertEqual(self.workflow["concurrency"], self.original["concurrency"])
        for entry in ("workflow_call", "workflow_dispatch"):
            self.assertEqual(self.workflow["on"][entry]["inputs"]["artifact-mode"]["default"], "site")
            for name, value in self.original["on"][entry]["inputs"].items():
                self.assertEqual(self.workflow["on"][entry]["inputs"][name], value)

    def test_unknown_private_cross_repository_and_untrusted_modes_fail_before_source(self):
        for value in [dict(ARTIFACT_MODE="unknown"), dict(ARTIFACT_MODE="snapshot-seed\nsite"),
                      dict(ARTIFACT_EVENT="pull_request"), dict(ARTIFACT_EVENT="pull_request_target"),
                      dict(ARTIFACT_VISIBILITY="private"), dict(ARTIFACT_VISIBILITY=""),
                      dict(ARTIFACT_REPOSITORY="egohygiene/other"), dict(ARTIFACT_REPOSITORY="other/relay"),
                      dict(ARTIFACT_MODE="fleet", ARTIFACT_EVENT="push")]:
            with self.subTest(value=value):
                result, output = self.policy(**value)
                self.assertNotEqual(result.returncode, 0)
                self.assertEqual(output, "")

    def test_retention_is_validated_before_the_source_job(self):
        for value in ["0", "91", "1.5", "-1", "01", "", "1+1", "$(false)"]:
            result, output = self.policy(ARTIFACT_RETENTION_DAYS=value)
            self.assertNotEqual(result.returncode, 0, value)
            self.assertEqual(output, "")
        for value in ["1", "30", "90"]:
            result, output = self.policy(ARTIFACT_RETENTION_DAYS=value)
            self.assertEqual(result.returncode, 0, result.stderr)
            clock = output.removeprefix("as-of=").strip()
            self.assertEqual(datetime.datetime.fromisoformat(clock).tzinfo, datetime.timezone.utc)

    def test_seed_binds_immutable_native_collection_and_one_actual_clock(self):
        policy = self.workflow["jobs"]["artifact_policy"]
        self.assertEqual(policy["permissions"], {})
        self.assertNotIn("uses", policy["steps"][0])
        seed = self.workflow["jobs"]["snapshot_seed"]
        self.assertEqual(seed["needs"], "artifact_policy")
        self.assertEqual(seed["if"], "${{ inputs.artifact-mode == 'snapshot-seed' }}")
        self.assertEqual(seed["permissions"], {"contents": "read", "actions": "read"})
        self.assertNotIn("environment", seed)
        steps = {row.get("id"): row for row in seed["steps"] if row.get("id")}
        self.assertEqual(steps["seed_collection"]["uses"], "egohygiene/relay/actions/repository-intelligence@" + BASE)
        self.assertEqual(steps["seed"]["uses"], "egohygiene/relay/actions/repository-intelligence-compare-artifact@" + BASE)
        self.assertEqual(steps["seed_collection"]["with"]["journey-maximum-commits"], "8")
        self.assertEqual(steps["seed_collection"]["with"]["as-of"], "${{ needs.artifact_policy.outputs.as-of }}")
        self.assertEqual(steps["seed"]["with"]["as-of"], steps["seed_collection"]["with"]["as-of"])
        self.assertEqual(steps["seed"]["with"]["expected-baseline"], "none")
        self.assertEqual(steps["seed"]["with"]["normalization-profile"], "legacy-adr")
        body = (ROOT / WORKFLOW).read_text()
        self.assertNotIn("upload-pages-artifact", body)
        self.assertNotIn("deploy-pages", body)
        self.assertNotIn("secrets: inherit", body)

    def test_seed_layout_passes_the_actual_builder_contract(self):
        spec = importlib.util.spec_from_file_location("seed_output_contract", ROOT / "actions/repository-intelligence/scripts/prepare_output_directory.py")
        native = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(native)
        inputs = next(row for row in self.workflow["jobs"]["snapshot_seed"]["steps"] if row.get("id") == "seed_collection")["with"]
        with tempfile.TemporaryDirectory() as temporary:
            actual = native.validate_directory_layout(Path(temporary), inputs["output-directory"], inputs["work-directory"], ".reports")
            self.assertEqual(actual["output-directory"].name, "intelligence")
            with self.assertRaisesRegex(ValueError, "must end with the intelligence subtree"):
                native.validate_directory_layout(Path(temporary), ".cache/repository-intelligence-seed-site", inputs["work-directory"], ".reports")

    def test_fleet_carries_one_closed_request_without_consumer_checkout_or_extra_authority(self):
        fleet = self.workflow["jobs"]["fleet"]
        self.assertEqual(fleet["needs"], "artifact_policy")
        self.assertEqual(fleet["if"], "${{ inputs.artifact-mode == 'fleet' }}")
        self.assertEqual(fleet["permissions"], {"contents": "read", "actions": "read"})
        self.assertNotIn("environment", fleet)
        action = next(row for row in fleet["steps"] if row.get("id") == "fleet")
        self.assertEqual(action["with"], {"request-json": "${{ inputs.fleet-request-json }}", "retention-days": "${{ inputs.artifact-retention-days }}"})
        self.assertTrue(action["uses"].endswith("@71d3e4b2ec637751e71255618fbf9026b44e6cd8"))
        self.assertFalse(any("checkout" in row.get("uses", "") for row in fleet["steps"]))
        self.assertLessEqual(len(self.workflow["on"]["workflow_dispatch"]["inputs"]), 25)
        result, output = self.policy(ARTIFACT_MODE="fleet")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertTrue(output.startswith("as-of="))

    def test_success_gates_require_actual_upload_ids_and_digests(self):
        values = {"SNAPSHOT_ID": "1", "SNAPSHOT_DIGEST": "a" * 64,
                  "RECEIPT_ID": "2", "RECEIPT_DIGEST": "b" * 64}
        seed = self.workflow["jobs"]["snapshot_seed"]
        script = seed["steps"][-1]["run"]
        success = subprocess.run(["bash", "-c", script], env={**os.environ, **values}, capture_output=True)
        self.assertEqual(success.returncode, 0)
        for key in values:
            bad = {**values, key: ""}
            self.assertNotEqual(subprocess.run(["bash", "-c", script], env={**os.environ, **bad}, capture_output=True).returncode, 0)
        fleet_values = {"FLEET_ID": "3", "FLEET_DIGEST": "c" * 64,
                        "FLEET_CANONICAL_DIGEST": "d" * 64, "FLEET_MANIFEST_DIGEST": "e" * 64}
        script = self.workflow["jobs"]["fleet"]["steps"][-1]["run"]
        self.assertEqual(subprocess.run(["bash", "-c", script], env={**os.environ, **fleet_values}, capture_output=True).returncode, 0)
        for key in fleet_values:
            self.assertNotEqual(subprocess.run(["bash", "-c", script], env={**os.environ, **fleet_values, key: ""}, capture_output=True).returncode, 0)

    def test_catalog_exposes_the_same_optional_mode_and_snapshot_outputs(self):
        rows = json.loads((ROOT / "workflow-catalog.json").read_text())["workflows"]
        row = next(row for row in rows if row["id"] == "repository-intelligence")
        mode = next(value for value in row["inputs"] if value["name"] == "artifact-mode")
        self.assertEqual(mode["default"], "site")
        self.assertFalse(mode["required"])
        outputs = {value["name"] for value in row["outputs"]}
        for name in ["snapshot-artifact-id", "snapshot-artifact-digest", "snapshot-baseline-lease", "snapshot-observed-at"]:
            self.assertIn(name, outputs)


if __name__ == "__main__":
    unittest.main()
