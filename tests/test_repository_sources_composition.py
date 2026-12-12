"""Regression controls for canonical event ordering across native sources."""

from __future__ import annotations

import copy
import importlib.util
from pathlib import Path
import unittest


SCRIPT = Path(__file__).resolve().parents[1] / "actions/repository-intelligence/scripts/prepare_repository_sources_build.py"
spec = importlib.util.spec_from_file_location("source_composition_order", SCRIPT)
composition = importlib.util.module_from_spec(spec)
spec.loader.exec_module(composition)
contract_spec = importlib.util.spec_from_file_location("source_composition_coverage", SCRIPT.with_name("repository_sources_build_contract.py"))
contract = importlib.util.module_from_spec(contract_spec)
contract_spec.loader.exec_module(contract)


def projection(events):
    # Controlled fragments isolate the composition contract. Native acceptance
    # is separately exercised with real owner schemas and normalization.
    return {"schema": "fixture", "contract_version": "fixture", "projection_id": "fixture",
            "repository": "egohygiene/fixture", "represented_commit": "1" * 40,
            "visibility": "public", "observed_at": "2026-11-14T00:00:00Z",
            "generator": {"name": "fixture"}, "sources": [], "entities": [],
            "relationships": [], "events": events}


class SourceCompositionEventTests(unittest.TestCase):
    def compose(self, inputs):
        normalized = []

        def normalize(runtime, value):
            normalized.append(value)
            return {"normalized": True}, {"hygiene": "valid", "coverage": "valid", "observatory": "normalized"}

        result, snapshot = composition.compose(inputs, normalize, None, {})
        self.assertEqual([result], normalized)
        self.assertEqual({"normalized": True}, snapshot)
        return result

    def test_empty_second_inventory_preserves_existing_event_chronology(self) -> None:
        events = [{"id": "event:z", "occurred_at": "2026-11-13T01:00:00Z"},
                  {"id": "event:a", "occurred_at": "2026-11-13T02:00:00Z"}]
        inputs = [projection(events), projection([])]
        original = copy.deepcopy(inputs)
        result = self.compose(inputs)
        self.assertEqual(["event:z", "event:a"], [event["id"] for event in result["events"]])
        self.assertEqual(original, inputs)

    def test_two_inventories_merge_by_time_with_identity_ties(self) -> None:
        early = {"id": "event:z", "occurred_at": "2026-11-13T01:00:00Z"}
        late_a = {"id": "event:a", "occurred_at": "2026-11-13T02:00:00Z"}
        late_b = {"id": "event:b", "occurred_at": "2026-11-13T02:00:00Z"}
        result = self.compose([projection([late_b]), projection([early, late_a])])
        self.assertEqual(["event:z", "event:a", "event:b"], [event["id"] for event in result["events"]])

    def test_conflicting_event_identity_still_fails_before_normalization(self) -> None:
        left = projection([{"id": "event:a", "occurred_at": "2026-11-13T01:00:00Z"}])
        right = projection([{"id": "event:a", "occurred_at": "2026-11-13T02:00:00Z"}])

        def forbidden_normalization(*args):
            self.fail("conflicting events reached normalization")

        with self.assertRaisesRegex(ValueError, "conflicting-record"):
            composition.compose([left, right], forbidden_normalization, None, {})

    def test_mixed_revision_and_observation_never_reach_normalization(self):
        for field, value in (("represented_commit", "2" * 40), ("observed_at", "2026-11-14T01:00:00Z")):
            left, right = projection([]), projection([])
            right[field] = value
            with self.subTest(field=field), self.assertRaisesRegex(ValueError, "mixed-source-plan"):
                composition.compose([left, right], lambda *_: self.fail("mixed sources normalized"), None, {})


class IndependentCheckInventoryTests(unittest.TestCase):
    @staticmethod
    def receipt(claim):
        return {"coverage": {"checks": claim}}

    def test_native_report_does_not_hide_missing_provider_inventory(self):
        available = {"collection": "partial", "freshness": "current", "reason": "filtered", "observed_at": "2026-11-14T01:00:00Z"}
        missing = {"collection": "failed", "freshness": "unknown", "reason": "collection_failed", "observed_at": None}
        result = contract.combined_coverage({"health": self.receipt(missing), "native_health": self.receipt(available)})
        self.assertEqual(result["checks"], {**available, "reason": "incomplete"})
        self.assertTrue(all(claim == contract.UNCOLLECTED for domain, claim in result.items() if domain != "checks"))

    def test_two_observed_inventories_cannot_prove_total_checks_or_hide_staleness(self):
        old = {"collection": "observed", "freshness": "stale", "reason": "complete", "observed_at": "2026-11-13T01:00:00Z"}
        new = {"collection": "observed_empty", "freshness": "current", "reason": "complete", "observed_at": "2026-11-14T01:00:00Z"}
        self.assertEqual(contract.combined_coverage({"health": self.receipt(old), "native_health": self.receipt(new)})["checks"],
            {"collection": "partial", "freshness": "stale", "reason": "incomplete", "observed_at": old["observed_at"]})

    def test_failed_and_unavailable_without_observation_remain_failed(self):
        failed = {"collection": "failed", "freshness": "unknown", "reason": "collection_failed", "observed_at": None}
        unavailable = {"collection": "unavailable", "freshness": "unknown", "reason": "provider_unavailable", "observed_at": None}
        self.assertEqual(contract.combined_coverage({"health": self.receipt(failed), "native_health": self.receipt(unavailable)})["checks"], failed)


if __name__ == "__main__":
    unittest.main()
