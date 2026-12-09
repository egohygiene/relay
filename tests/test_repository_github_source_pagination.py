# Copyright 2026 Ego Hygiene
# SPDX-License-Identifier: MIT

"""Bounded PR pages retain truthful inventory and existing transport semantics."""

from __future__ import annotations

import copy
import importlib.util
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
import unittest
from unittest.mock import patch
from urllib.parse import parse_qs, urlsplit


SCRIPT = Path(__file__).resolve().parents[1] / "actions/repository-intelligence-github-sources/scripts/capture_github_sources.py"
spec = importlib.util.spec_from_file_location("github_source_pagination", SCRIPT)
capture = importlib.util.module_from_spec(spec)
spec.loader.exec_module(capture)
OBSERVED = "2026-12-09T06:00:00Z"


def rows(start, count):
    return [{"id": number, "number": number, "state": "open", "title": "Public PR",
        "created_at": "2026-12-01T00:00:00Z", "updated_at": OBSERVED,
        "closed_at": None, "merged_at": None, "draft": False}
        for number in range(start, start + count)]


class Pages:
    def __init__(self, responses):
        self.responses = iter(responses)
        self.calls = []

    def get(self, path, *, public_proof=False):
        self.calls.append((path, public_proof))
        response = next(self.responses)
        if isinstance(response, capture.CaptureError):
            raise response
        return copy.deepcopy(response)


class GitHubSourcePaginationTests(unittest.TestCase):
    def collect(self, responses, *, maximum_pages=3, maximum_records=256, per_page=50):
        client = Pages(responses)
        with patch.object(capture, "now", return_value=OBSERVED):
            result = capture.paginate(client, "/repos/egohygiene/empathy/pulls",
                lambda item: capture.work_record(item, "pull_request", True),
                maximum_pages, maximum_records,
                parameters={"state": "all", "sort": "updated", "direction": "desc"}, per_page=per_page)
        return client, result

    def test_full_fifty_record_page_with_next_is_not_complete(self):
        client, result = self.collect([(rows(1, 50), True), (rows(51, 2), False)])
        self.assertEqual((52, 2, True, False, "complete"),
            (len(result["records"]), result["pages"], result["exhausted"], result["truncated"], result["outcome"]))
        queries = [parse_qs(urlsplit(path).query) for path, _ in client.calls]
        self.assertEqual(["1", "2"], [query["page"][0] for query in queries])
        for query in queries:
            self.assertEqual(["50"], query["per_page"])
            self.assertEqual(["all"], query["state"])
            self.assertEqual(["updated"], query["sort"])
            self.assertEqual(["desc"], query["direction"])

    def test_short_page_with_next_still_continues(self):
        client, result = self.collect([(rows(1, 4), True), (rows(5, 2), False)])
        self.assertEqual(2, len(client.calls))
        self.assertEqual(6, len(result["records"]))
        self.assertTrue(result["exhausted"])

    def test_full_page_without_next_exhausts_exactly_fifty(self):
        client, result = self.collect([(rows(1, 50), False)])
        self.assertEqual(1, len(client.calls))
        self.assertTrue(result["exhausted"])
        self.assertFalse(result["truncated"])

    def test_page_budget_keeps_received_full_page_partial(self):
        _, result = self.collect([(rows(1, 50), True)], maximum_pages=1)
        self.assertEqual(50, len(result["records"]))
        self.assertFalse(result["exhausted"])
        self.assertTrue(result["truncated"])
        self.assertEqual({"pages_received": 1, "exhausted": False, "truncated": True},
            capture.work_inventory(result)["pagination"])

    def test_record_budget_does_not_invent_provider_exhaustion(self):
        _, result = self.collect([(rows(1, 50), True), (rows(51, 50), False)], maximum_records=53)
        self.assertEqual(53, len(result["records"]))
        self.assertEqual(2, result["pages"])
        self.assertFalse(result["exhausted"])
        self.assertTrue(result["truncated"])

    def test_later_failure_preserves_received_page_and_clock(self):
        _, result = self.collect([(rows(1, 50), True), capture.CaptureError("provider_unavailable")])
        self.assertEqual((50, 1, OBSERVED, "provider_unavailable"),
            (len(result["records"]), result["pages"], result["captured_at"], result["outcome"]))
        self.assertTrue(result["truncated"])
        self.assertFalse(result["exhausted"])

    def test_first_response_bound_stays_failed_with_no_usable_page(self):
        _, result = self.collect([capture.CaptureError("BOUND")])
        self.assertEqual(([], 0, None, "collection_failed"),
            (result["records"], result["pages"], result["captured_at"], result["outcome"]))
        self.assertFalse(result["exhausted"])
        self.assertFalse(result["truncated"])

    def test_later_response_bound_keeps_partial_failed_evidence(self):
        _, result = self.collect([(rows(1, 50), True), capture.CaptureError("BOUND")])
        self.assertEqual((50, 1, OBSERVED, "collection_failed"),
            (len(result["records"]), result["pages"], result["captured_at"], result["outcome"]))
        self.assertTrue(result["truncated"])
        self.assertFalse(result["exhausted"])

    def test_response_must_fit_the_requested_page_size(self):
        _, result = self.collect([(rows(1, 51), False)])
        self.assertEqual((0, "collection_failed", None),
            (result["pages"], result["outcome"], result["captured_at"]))

    def test_invalid_page_sizes_fail_before_any_request(self):
        for size in (0, 101, True, "50", None):
            with self.subTest(size=size):
                client = Pages([])
                with self.assertRaisesRegex(capture.CaptureError, "INPUT"):
                    capture.paginate(client, "/repos/egohygiene/empathy/pulls", lambda item: item,
                        3, 256, per_page=size)
                self.assertEqual([], client.calls)

    def test_other_endpoints_keep_default_hundred_record_pages(self):
        client = Pages([(rows(1, 100), False)])
        with patch.object(capture, "now", return_value=OBSERVED):
            result = capture.paginate(client, "/repos/egohygiene/empathy/issues",
                lambda item: capture.work_record(item, "issue", True), 3, 256)
        self.assertEqual(["100"], parse_qs(urlsplit(client.calls[0][0]).query)["per_page"])
        self.assertEqual(100, len(result["records"]))
        self.assertTrue(result["exhausted"])

    def test_moving_duplicate_inventory_is_deduplicated_and_failed(self):
        _, result = self.collect([(rows(1, 50), True), (rows(50, 2), False)])
        self.assertEqual(51, len(result["records"]))
        self.assertTrue(result["skipped"])
        self.assertEqual("collection_failed", capture.work_inventory(result)["outcome"])

    def test_same_inputs_and_clock_produce_identical_transport_bytes(self):
        inputs = [(rows(1, 50), True), (rows(51, 2), False)]
        original = copy.deepcopy(inputs)
        _, first = self.collect(inputs)
        _, second = self.collect(inputs)
        self.assertEqual(capture.encoded(capture.work_inventory(first)), capture.encoded(capture.work_inventory(second)))
        self.assertEqual(original, inputs)

    def test_capture_selects_fifty_only_for_pulls_and_replays_across_paths(self):
        revision = "1" * 40
        clients = []

        class WorkClient:
            def __init__(self, repository, token):
                self.prefix = "/repos/" + repository
                self.requests = 0
                self.admissions = []
                self.calls = []
                clients.append(self)

            def public_identity(self, repository, repository_id):
                self.admissions.append((repository, repository_id))

            def get(self, path, *, public_proof=False):
                self.requests += 1
                self.calls.append(path)
                if path == self.prefix + "/commits/" + revision:
                    return {"sha": revision}, False
                query = parse_qs(urlsplit(path).query)
                if urlsplit(path).path.endswith("/issues"):
                    self_page_size = query["per_page"]
                    if self_page_size != ["100"]:
                        raise AssertionError("Issue page size changed")
                    return rows(1001, 1), False
                if query["per_page"] != ["50"]:
                    raise capture.CaptureError("BOUND")
                return (rows(1, 50), True) if query["page"] == ["1"] else (rows(51, 1), False)

        snapshots = []
        with TemporaryDirectory() as directory:
            for name in ("first", "different-checkout-name"):
                root = Path(directory) / name
                runner = Path(directory) / (name + "-runner")
                root.mkdir()
                runner.mkdir()
                output = runner / "outputs"
                output.touch()
                args = SimpleNamespace(repository="egohygiene/empathy", repository_id=1,
                    source_commit=revision, repository_root=str(root), runner_temp=str(runner),
                    sources="work", maximum_pages=3, maximum_work_records=256,
                    maximum_age_seconds=86400, include_titles=True, github_output=str(output))
                with patch.object(capture, "Client", WorkClient), patch.object(capture, "now", return_value=OBSERVED), \
                        patch.object(capture, "source_exists", return_value=True):
                    capture.capture(args)
                values = dict(line.split("=", 1) for line in output.read_text().splitlines())
                source = Path(values["source-directory"])
                payload = (source / "work-provider.json").read_bytes()
                work = json.loads(payload)
                inventory = work["inventories"]["pull_requests"]
                self.assertEqual(51, len(inventory["records"]))
                self.assertTrue(inventory["pagination"]["exhausted"])
                snapshots.append((payload, (source / "source-plan.json").read_bytes(),
                    Path(values["producer-receipt"]).read_bytes()))
        self.assertEqual(snapshots[0], snapshots[1])
        for client in clients:
            self.assertEqual([("egohygiene/empathy", 1)] * 2, client.admissions)
            self.assertEqual(4, client.requests)


if __name__ == "__main__":
    unittest.main()
