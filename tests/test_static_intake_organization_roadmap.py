# Copyright 2026 Ego Hygiene
# SPDX-License-Identifier: MIT
"""The v2 profile keeps organization roadmap outside the Core model contract."""
from __future__ import annotations

import copy
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

import test_static_intake_identity as baseline

intake = baseline.intake


class RoadmapIntakeTests(unittest.TestCase):
    def setUp(self):
        self.fixture = baseline.StaticIntakeIdentityTests()
        self.fixture.setUp()
        self.files = self.fixture.payload()
        self.manifest = intake.document(self.files["export-manifest.json"])
        self.manifest.update(schema="egohygiene.website.organization-intelligence-export/v2",
            module_as_of=dict.fromkeys(("core", "audits", "sanity")),
            organization_roadmap={"state": "partial", "schema": "egohygiene.observatory.organization-roadmap/v1",
                "contract_version": "1.0.0-alpha.1", "input_sha256": "1" * 64,
                "presentation_sha256": "2" * 64, "as_of": "2026-12-08T00:00:00Z",
                "owner": {"repository": "egohygiene/observatory", "revision": "3" * 40}})

    def validate(self, manifest=None, profile="v2"):
        files = dict(self.files)
        files["export-manifest.json"] = intake.encoded(self.manifest if manifest is None else manifest)
        return intake.validate(files, set(), manifest_sha256=intake.sha256(files["export-manifest.json"]),
            producer_commit=baseline.PRODUCER, target_origin=baseline.ORIGIN, target_base=baseline.BASE,
            export_profile=profile)

    def test_partial_native_binding_original_clock_and_closed_receipt(self):
        manifest, lock = self.validate()
        evidence = intake.receipt(manifest, lock, manifest_sha256=intake.sha256(intake.encoded(manifest)), archive_sha256=None)
        intake.shape(evidence, intake.document(intake.RECEIPT_SCHEMA_V2.read_bytes()))
        self.assertEqual(evidence["organization_roadmap"], self.manifest["organization_roadmap"])
        self.assertEqual(evidence["module_as_of"], self.manifest["module_as_of"])
        self.assertEqual(set(evidence["models"]), {"core", "audits", "sanity"})
        self.assertFalse(evidence["deployment_authorized"])
        self.assertEqual(len(manifest["routes"]), 39)

    def test_legacy_default_and_explicit_profiles_cannot_cross(self):
        self.fixture.validate()
        with self.assertRaises(ValueError): self.validate(profile="v1")
        with self.assertRaises(ValueError): self.validate(intake.document(self.files["export-manifest.json"]))
        with self.assertRaises(ValueError): self.validate(profile="v3")

    def test_absent_model_requires_closed_null_binding(self):
        value = copy.deepcopy(self.manifest)
        row = value["organization_roadmap"]
        row.update(state="unavailable", input_sha256=None, presentation_sha256=None, as_of=None)
        row["owner"]["revision"] = None
        self.validate(value)
        for key, item in (("input_sha256", "a" * 64), ("presentation_sha256", "b" * 64),
                ("as_of", "2026-12-08T00:00:00Z")):
            changed = copy.deepcopy(value); changed["organization_roadmap"][key] = item
            with self.subTest(key=key), self.assertRaises(ValueError): self.validate(changed)

    def test_source_identity_clock_and_core_domain_extension_fail_closed(self):
        for change in ("owner", "clock", "digest", "model", "clock_extension"):
            value = copy.deepcopy(self.manifest)
            if change == "owner": value["organization_roadmap"]["owner"]["repository"] = "egohygiene/relay"
            if change == "clock": value["organization_roadmap"]["as_of"] = "2026-12-09T00:00:00Z"
            if change == "digest": value["organization_roadmap"]["input_sha256"] = None
            if change == "model": value["models"]["organization_roadmap"] = {}
            if change == "clock_extension": value["module_as_of"]["organization_roadmap"] = None
            with self.subTest(change=change), self.assertRaises(ValueError): self.validate(value)

    def test_private_capture_produces_only_sanitized_denial_and_no_stage(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary); source = root / "candidate"; source.mkdir()
            value = copy.deepcopy(self.manifest); value["visibility"] = "private"
            value["scope"] = {"private_marker": "PROTECTED_ROADMAP_SENTINEL"}
            files = dict(self.files); files["export-manifest.json"] = intake.encoded(value)
            for name, raw in files.items():
                path = source / name; path.parent.mkdir(parents=True, exist_ok=True); path.write_bytes(raw)
            result = subprocess.run([sys.executable, "-I", str(baseline.SCRIPT), "--directory", str(source),
                "--manifest-sha256", intake.sha256(files["export-manifest.json"]),
                "--producer-commit", baseline.PRODUCER, "--origin", baseline.ORIGIN, "--base-path", baseline.BASE,
                "--export-profile", "v2", "--output-directory", str(root / "review")],
                capture_output=True, text=True, check=False)
            self.assertEqual(result.returncode, 1)
            self.assertEqual(result.stdout, "")
            self.assertEqual(result.stderr, intake.DENIAL + "\n")
            self.assertFalse((root / "review").exists())


if __name__ == "__main__": unittest.main()
