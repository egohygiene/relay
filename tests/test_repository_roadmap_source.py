# Copyright 2026 Ego Hygiene
# SPDX-License-Identifier: MIT

"""Current alpha.2 Roadmap source acceptance, separate from the old review lock."""

from __future__ import annotations

import argparse
import copy
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "actions/repository-intelligence/scripts"
FIXTURES = ROOT / "tests/fixtures/repository-roadmap-source"
SOURCE = json.loads((FIXTURES / "organization-source.json").read_bytes())


def module(name, filename):
    spec = importlib.util.spec_from_file_location(name, SCRIPTS / filename)
    result = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(result)
    return result


try:
    roadmap = module("tested_alpha2_roadmap", "collect_repository_roadmap_source.py")
except ModuleNotFoundError as error:
    if error.name not in {"jsonschema", "yaml"}:
        raise
    raise unittest.SkipTest("install the pinned roadmap collector requirements") from error


def git(root, *arguments):
    return subprocess.check_output(
        ["git", "-c", "core.hooksPath=/dev/null", "-c", "core.fsmonitor=false", "-C", str(root), *arguments],
        stderr=subprocess.PIPE,
    )


class RoadmapSourceInterfaceTests(unittest.TestCase):
    def test_exact_public_source_capture_and_canonical_mapping(self):
        raw = (FIXTURES / "organization.ROADMAP.md").read_bytes()
        self.assertEqual(len(raw), SOURCE["size_bytes"])
        self.assertEqual(hashlib.sha256(raw).hexdigest(), SOURCE["sha256"])
        self.assertEqual(
            hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest(),
            SOURCE["git_blob_sha1"],
        )
        steps = roadmap.base.extract(raw.decode())
        self.assertEqual([step["id"] for step in steps], SOURCE["selected_step_ids"])
        self.assertEqual([step["status"] for step in steps], ["complete", "active", "planned", "planned", "planned"])
        self.assertEqual(roadmap.base.manifest(raw.decode())["updated"], SOURCE["source_manifest_updated"])

@unittest.skipUnless(
    os.environ.get("RELAY_ADR_RUNTIME") and os.environ.get("RELAY_ROADMAP_SOURCE_REPOSITORY"),
    "set the pinned ADR runtime and a Git repository containing the immutable source fixture",
)
class RoadmapSourceNativeTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.folder = Path(self.temporary.name)
        self.runtime = Path(os.environ["RELAY_ADR_RUNTIME"])
        self.origin = Path(os.environ["RELAY_ROADMAP_SOURCE_REPOSITORY"])
        self.source = self.clone("first-name")
        self.arguments = argparse.Namespace(
            runtime=self.runtime, repository_root=self.source,
            repository=SOURCE["repository"], visibility="public", source_commit=SOURCE["revision"],
            observed_at=SOURCE["observed_at"], maximum_intent_age_days=30,
        )

    def clone(self, name):
        path = self.folder / name
        path.parent.mkdir(parents=True, exist_ok=True)
        subprocess.run(["git", "-c", "core.hooksPath=/dev/null", "clone", "--quiet", "--shared", "--no-checkout",
                        str(self.origin), str(path)], check=True, capture_output=True)
        git(path, "checkout", "--quiet", "--detach", SOURCE["revision"])
        self.assertEqual(git(path, "show", SOURCE["revision"] + ":ROADMAP.md"),
                         (FIXTURES / "organization.ROADMAP.md").read_bytes())
        return path

    def plan(self, source):
        command = [sys.executable, "-B", "-I", str(SCRIPTS / "prepare_repository_sources_build.py"),
                   "--runtime", str(self.runtime), "--repository-root", str(source),
                   "--repository", SOURCE["repository"], "--visibility", "public",
                   "--source-commit", SOURCE["revision"], "--observed-at", SOURCE["observed_at"],
                   "--collect-roadmap"]
        result = subprocess.run(command, capture_output=True, timeout=60)
        self.assertEqual(result.returncode, 0, result.stderr.decode())
        folder = source / ".cache/repository-intelligence/sources"
        return {name: (folder / name).read_bytes() for name in ("projection.json", "snapshot.json", "receipt.json")}

    def test_real_intent_and_current_collection_remain_independent(self):
        result = roadmap.collect(self.arguments)
        snapshot, receipt = result["snapshot"], result["receipt"]
        steps = snapshot["views"]["roadmap"]["steps"]
        self.assertEqual([step["entity"]["key"] for step in steps], SOURCE["selected_step_ids"])
        self.assertEqual([step["entity"]["state"] for step in steps],
                         ["complete", "active", "planned", "planned", "planned"])
        self.assertTrue(all(step["entity"]["freshness"] == "stale" for step in steps))
        self.assertEqual(receipt["intent_freshness"], "stale")
        self.assertEqual(receipt["coverage"]["roadmap"], {"collection": "observed", "freshness": "current",
                         "observed_at": SOURCE["observed_at"], "reason": "complete"})
        for domain, coverage in receipt["coverage"].items():
            if domain != "roadmap":
                self.assertEqual(coverage, {"collection": "uncollected", "freshness": "unknown",
                                 "observed_at": None, "reason": "not_requested"})
        self.assertFalse(any(entity["kind"] == "issue" for entity in result["projection"]["entities"]))
        self.assertTrue(any(step["issue_references"] for step in steps))
        self.assertTrue(all(not step["tracked_by"] for step in steps))
        self.assertTrue(all(SOURCE["revision"] in step["entity"]["canonical_url"] for step in steps))
        site = module("tested_roadmap_source_site", "generate_repository_intelligence_site.py")
        site.validate_snapshot(snapshot, SOURCE["repository"], SOURCE["revision"])
        html = site.roadmap_body(snapshot)
        self.assertIn("ORG-Q05", html)
        self.assertNotIn("Observatory roadmap unavailable", html)
        with self.assertRaises(site.SiteInputError):
            site.validate_snapshot({"schema": "egohygiene.relay.roadmap-source-review/v1",
                                    "publication": "denied", **result}, SOURCE["repository"], SOURCE["revision"])

    def test_native_source_plan_replays_across_checkout_paths_and_ignores_dirty_markdown(self):
        before = git(self.source, "ls-files", "--stage", "-z")
        first = self.plan(self.source)
        second_source = self.clone("different-parent/different-checkout")
        (second_source / "ROADMAP.md").write_text("uncommitted source must never enter collection")
        second = self.plan(second_source)
        self.assertEqual(first, second)
        self.assertEqual(git(self.source, "ls-files", "--stage", "-z"), before)
        self.assertEqual((self.source / "ROADMAP.md").read_bytes(),
                         (FIXTURES / "organization.ROADMAP.md").read_bytes())
        serialized = b"".join(first.values())
        self.assertNotIn(str(self.folder).encode(), serialized)
        self.assertNotIn(b"uncommitted source", serialized)

    def test_public_source_identity_and_runtime_boundaries_deny_without_output(self):
        for changes in ({"visibility": "private"}, {"repository": "egohygiene/foreign"},
                        {"source_commit": "0" * 40}, {"observed_at": "2026-01-01T00:00:00Z"},
                        {"runtime": self.source}):
            with self.subTest(changes=changes), self.assertRaises((ValueError, OSError)):
                roadmap.collect(argparse.Namespace(**{**vars(self.arguments), **changes}))
        output = self.folder / "denied-review.json"
        result = subprocess.run([sys.executable, "-B", "-I", str(SCRIPTS / "collect_repository_roadmap_source.py"),
            "--runtime", str(self.runtime), "--repository-root", str(self.source),
            "--repository", "protected/hidden", "--visibility", "private", "--source-commit", SOURCE["revision"],
            "--observed-at", SOURCE["observed_at"], "--output", str(output)], capture_output=True, timeout=60)
        self.assertEqual(result.returncode, 2)
        self.assertFalse(output.exists())
        self.assertNotIn(b"protected/hidden", result.stdout + result.stderr)
        self.assertNotIn(str(self.folder).encode(), result.stdout + result.stderr)

    def test_source_receipt_rejects_mixed_revision_and_uncollected_domain_promotion(self):
        receipt = json.loads(self.plan(self.source)["receipt.json"])
        contract = module("tested_roadmap_source_contract", "repository_sources_build_contract.py")
        contract.validate(receipt, SOURCE["repository"], SOURCE["revision"])
        variants = []
        mixed = copy.deepcopy(receipt)
        mixed["domains"]["roadmap"]["source_commit"] = "0" * 40
        variants.append(mixed)
        invented = copy.deepcopy(receipt)
        invented["coverage"]["issues"] = {"collection": "observed_empty", "freshness": "current",
                                         "observed_at": SOURCE["observed_at"], "reason": "complete"}
        variants.append(invented)
        for value in variants:
            with self.subTest(value=value), self.assertRaises(ValueError):
                contract.validate(value, SOURCE["repository"], SOURCE["revision"])

    def test_failed_collection_removes_previous_usable_candidate(self):
        self.plan(self.source)
        result = subprocess.run([sys.executable, "-B", "-I", str(SCRIPTS / "prepare_repository_sources_build.py"),
            "--runtime", str(self.runtime), "--repository-root", str(self.source),
            "--repository", SOURCE["repository"], "--visibility", "public", "--source-commit", "0" * 40,
            "--observed-at", SOURCE["observed_at"], "--collect-roadmap"], capture_output=True, timeout=60)
        self.assertEqual(result.returncode, 2)
        folder = self.source / ".cache/repository-intelligence/sources"
        self.assertTrue((folder / "failure.json").is_file())
        for name in ("projection.json", "snapshot.json", "receipt.json"):
            self.assertFalse((folder / name).exists())
        self.assertNotIn(str(self.folder).encode(), result.stdout + result.stderr)


if __name__ == "__main__":
    unittest.main()
