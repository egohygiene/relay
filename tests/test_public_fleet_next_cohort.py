# Copyright 2026 Ego Hygiene
# SPDX-License-Identifier: MIT

"""A qualified local source is not an uploaded provider artifact or live adoption."""

from copy import deepcopy
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import tempfile
from types import SimpleNamespace
import unittest

try:
    import jsonschema
except ModuleNotFoundError as error:
    raise unittest.SkipTest("install the pinned fleet runtime Python requirements") from error

ROOT = Path(__file__).resolve().parents[1]
FIXTURE = ROOT / "tests/fixtures/public-fleet-next-cohort"
PLAN = json.loads((FIXTURE / "source-only-plan.json").read_bytes())
PROOF = json.loads((FIXTURE / "qualification.json").read_bytes())
NEXT = {"egohygiene/holon", "egohygiene/hygiene", "egohygiene/relay"}
RETAINED = {"egohygiene/akashic", "egohygiene/empathy", "egohygiene/identity"}


class NextCohortPlanTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        schema = json.loads((ROOT / "actions/repository-intelligence/schemas/public-fleet-artifact-plan.v1.schema.json").read_bytes())
        cls.validator = jsonschema.Draft202012Validator(schema)

    def test_existing_schema_preserves_real_three_and_missing_next_three(self):
        self.assertTrue(self.validator.is_valid(PLAN))
        selected = {row["repository"]: row for row in PLAN["repositories"]}
        self.assertEqual({name for name, row in selected.items() if row["candidate"]}, RETAINED)
        for name in NEXT:
            self.assertIsNone(selected[name]["candidate"])
            self.assertIsNone(selected[name]["last_known"])
            self.assertEqual(selected[name]["represented_commit"],
                             PROOF["next_cohort_local_projection_inputs"][name]["represented_commit"])
        expected = {
            "egohygiene/akashic": (48242599497, 2, 16255903942),
            "egohygiene/empathy": (48257166366, 1, 16262047171),
            "egohygiene/identity": (48288249182, 1, 16275711832),
        }
        for name, identity in expected.items():
            choice = selected[name]["candidate"]
            self.assertEqual((choice["run_id"], choice["run_attempt"], choice["artifact_id"]), identity)
            self.assertEqual(choice["source_commit"], selected[name]["represented_commit"])

    def test_local_projection_or_native_receipt_cannot_stand_in_for_provider_selection(self):
        for name in NEXT:
            modified = deepcopy(PLAN)
            row = next(row for row in modified["repositories"] if row["repository"] == name)
            row["candidate"] = PROOF["next_cohort_local_projection_inputs"][name]
            self.assertFalse(self.validator.is_valid(modified))
        modified = deepcopy(PLAN)
        row = next(row for row in modified["repositories"] if row["repository"] in NEXT)
        row["candidate"] = {"artifact_id": 0, "artifact_sha256": "0" * 64,
                            "source_commit": row["represented_commit"], "run_id": 0, "run_attempt": 0}
        self.assertFalse(self.validator.is_valid(modified))

    def test_minimum_context_is_explicit_and_unavailable(self):
        context = next(row for row in PLAN["repositories"] if row["repository"] == "egohygiene/aether")
        self.assertIsNone(context["candidate"])
        self.assertIsNone(context["last_known"])
        self.assertEqual(context["represented_commit"], PROOF["minimum_extra_public_context"]["source_commit"])
        self.assertEqual(PROOF["minimum_extra_public_context"]["visibility"], "public")


@unittest.skipUnless(all(os.environ.get(name) for name in
    ("RELAY_PUBLIC_FLEET_RUNTIME", "RELAY_PUBLIC_CATALOG_REPOSITORY", "RELAY_FLEET_COHORT_INPUTS")),
    "select the pinned fleet runtime/catalog and retained actual local projection inputs")
class NextCohortNativeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        script = ROOT / "actions/repository-intelligence/scripts/assemble_public_fleet.py"
        spec = importlib.util.spec_from_file_location("tested_next_cohort_fleet", script)
        cls.fleet = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(cls.fleet)
        cls.input_root = Path(os.environ["RELAY_FLEET_COHORT_INPUTS"])

    def assemble(self, *, include_cohort=False, include_aether=True):
        references = dict(PROOF["retained_native_projection_inputs"])
        if include_cohort:
            references.update(PROOF["next_cohort_local_projection_inputs"])
        rows = []
        for original in PLAN["repositories"]:
            if not include_aether and original["repository"] == "egohygiene/aether":
                continue
            row = {**original, "candidate": None, "last_known": None}
            selected = references.get(row["repository"])
            if selected:
                raw = (self.input_root / selected["path"]).read_bytes()
                self.assertEqual(hashlib.sha256(raw).hexdigest(), selected["sha256"])
                self.assertEqual(json.loads(raw)["represented_commit"], row["represented_commit"])
                row["candidate"] = {"kind": "projection", "path": selected["path"],
                                    "sha256": selected["sha256"], "represented_commit": row["represented_commit"]}
            rows.append(row)
        local = {**PLAN, "schema": "egohygiene.relay.public-fleet-plan/v1",
                 "review_reference": "https://github.com/egohygiene/hygiene/issues/36", "repositories": rows}
        with tempfile.TemporaryDirectory() as directory:
            plan = Path(directory) / "plan.json"
            plan.write_bytes(self.fleet.base.json_bytes(local))
            result = self.fleet.assemble(SimpleNamespace(
                runtime=Path(os.environ["RELAY_PUBLIC_FLEET_RUNTIME"]),
                catalog_root=Path(os.environ["RELAY_PUBLIC_CATALOG_REPOSITORY"]),
                artifact_root=self.input_root, plan=plan, observed_at=PROOF["evaluation_at"],
                maximum_age_seconds=86400, maximum_last_known_age_seconds=2678400,
                maximum_catalog_age_days=31, catalog_profile="public-catalog-v1"))
        self.assertTrue(self.fleet.validator(self.fleet.REVIEW_PATH).is_valid(result))
        self.assertEqual(result["publication"], "denied")
        return result

    def test_null_artifacts_leave_only_three_observed_models(self):
        result = self.assemble()
        self.assertEqual(result["status"], "partial")
        self.assertEqual(result["candidate_sha256"], PROOF["three_model_fleet_sha256"])
        self.assertEqual(len(result["fleet_snapshot_candidate"]["repositories"]), 3)
        for row in result["repositories"]:
            if row["repository"] in NEXT:
                self.assertEqual(row["status"], "unavailable")
                self.assertIsNone(row["represented_commit"])
                self.assertIsNone(row["coverage"])
                self.assertIsNone(row["snapshot_sha256"])

    def test_local_six_model_rehearsal_preserves_original_clocks_and_stale_evidence(self):
        result = self.assemble(include_cohort=True)
        self.assertEqual(result["status"], "partial")
        self.assertEqual(result["candidate_sha256"], PROOF["six_model_local_fleet_sha256"])
        self.assertEqual(len(result["fleet_snapshot_candidate"]["repositories"]), 6)
        selected = {row["repository"]: row for row in result["repositories"]}
        for name in NEXT:
            self.assertEqual(selected[name]["status"], "stale")
            self.assertEqual(selected[name]["represented_commit"],
                             PROOF["next_cohort_local_projection_inputs"][name]["represented_commit"])
        for row in result["fleet_snapshot_candidate"]["repositories"]:
            name = row["repository"]["key"]
            if name in NEXT:
                self.assertEqual(row["observed_at"], PROOF["next_cohort_local_projection_inputs"][name]["observed_at"])
        self.assertEqual(selected["egohygiene/holon"]["coverage"]["roadmap"]["collection"], "uncollected")
        self.assertEqual(selected["egohygiene/relay"]["coverage"]["roadmap"]["collection"], "uncollected")

    def test_missing_public_context_still_denies_only_the_affected_source(self):
        result = self.assemble(include_cohort=True, include_aether=False)
        row = next(row for row in result["repositories"] if row["repository"] == "egohygiene/holon")
        self.assertEqual((row["status"], row["reason"]), ("unavailable", "PUBLIC_BOUNDARY"))
        self.assertEqual(len(result["fleet_snapshot_candidate"]["repositories"]), 5)


if __name__ == "__main__":
    unittest.main()
