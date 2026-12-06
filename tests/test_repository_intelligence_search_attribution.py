# Copyright 2026 Ego Hygiene
# SPDX-License-Identifier: MIT

"""Qualify Relay's actual renderer against the owner's independent expectations."""

from copy import deepcopy
import hashlib
import json
import unittest
from unittest import mock

from repository_intelligence_search_fixture import (
    ACTION_ROOT, FIXTURE, FIXTURE_SHA256, OWNER_COMMIT, RenderedRecords,
    records, search, snapshot, vectors,
)


class SearchAttributionTests(unittest.TestCase):
    def test_vector_source_is_separate_from_unchanged_runtime_owner_pin(self):
        self.assertEqual(hashlib.sha256(FIXTURE.read_bytes()).hexdigest(), FIXTURE_SHA256)
        self.assertEqual(len(OWNER_COMMIT), 40)
        lock = json.loads((ACTION_ROOT / "contracts/search-fields.v1.lock.json").read_bytes())
        self.assertEqual(lock["source_commit"], "49a8031f2a5124ff7ab09adbda50a9a5dbe6dec2")
        for entry in lock["files"].values():
            self.assertEqual(hashlib.sha256((ACTION_ROOT / entry["vendored"]).read_bytes()).hexdigest(), entry["sha256"])
        self.assertIsNotNone(search.load_search_contract())

    def test_rendered_query_records_preserve_every_owner_field_and_expected_match(self):
        rendered = search.search_body(snapshot())
        parsed = RenderedRecords()
        parsed.feed(rendered)
        self.assertEqual([attrs["data-entity-id"] for attrs, _ in parsed.records], [r["id"] for r in records()])
        for case, original, (attrs, embedded) in zip(vectors()["cases"], records(), parsed.records):
            with self.subTest(case=case["name"]):
                names = ("title", "key", "kind", "state", "repository", "search_text", "search_fields")
                self.assertEqual(embedded, {name: original[name] for name in names if name in original})
                self.assertEqual(attrs["data-search"], original["search_text"])
                self.assertIn(original["canonical_url"], parsed.sources)
                self.assertEqual(attrs["data-filter-freshness"], original["freshness"])
                for query in case["queries"]:
                    self.assertEqual(search.search_contract.match_search_record(embedded, query["query"]), query["expected"])

    def test_all_owner_malformed_mutations_fail_renderer_admission(self):
        for mutation in vectors()["invalid"]:
            with self.subTest(mutation=mutation["name"]):
                value = snapshot()
                target = value["views"]["search"]["records"][0]
                path = mutation["path"]
                for part in path[:-1]:
                    target = target[part]
                if mutation.get("delete"):
                    del target[path[-1]]
                else:
                    target[path[-1]] = deepcopy(mutation["value"])
                with self.assertRaises(search.SearchViewError):
                    search.search_body(value)

    def test_private_malformed_record_is_excluded_before_validation_or_counts(self):
        value = snapshot()
        value["views"]["search"]["records"].insert(0, {
            "visibility": "private", "title": "PRIVATE-SENTINEL", "search_fields": "malformed",
        })
        self.assertEqual(search.search_body(value), search.search_body(snapshot()))
        self.assertNotIn("PRIVATE-SENTINEL", search.search_body(value))

    def test_null_hostile_legacy_and_static_evidence_remain_distinct(self):
        value = snapshot()
        rendered = search.search_body(value)
        self.assertIn("<noscript>", rendered)
        self.assertIn("Field attribution unavailable in this snapshot.", rendered)
        self.assertIn("Field attribution is available when filtering by text.", rendered)
        self.assertNotIn(vectors()["cases"][3]["record"]["title"], rendered)
        parser = RenderedRecords()
        parser.feed(rendered)
        self.assertIsNone(parser.records[1][1]["title"])
        self.assertNotIn("search_fields", parser.records[-1][1])
        self.assertIn("Assertion", rendered)
        self.assertIn("Freshness", rendered)

    def test_owner_byte_or_browser_prefix_substitution_is_rejected(self):
        original = search.ROOT
        read_bytes = search.Path.read_bytes
        for target, message in (("assets/site.js", "browser contract differs"),
                                ("contracts/observatory/search_fields.py", "pinned contract")):
            with self.subTest(target=target), mock.patch.object(search.Path, "read_bytes", autospec=True) as read:
                read.side_effect = lambda path: b"substitution" if path == original / target else read_bytes(path)
                with self.assertRaisesRegex(search.SearchViewError, message):
                    search.load_search_contract()

    def test_static_attributed_output_is_byte_deterministic(self):
        self.assertEqual(search.search_body(snapshot()), search.search_body(deepcopy(snapshot())))


if __name__ == "__main__":
    unittest.main()
