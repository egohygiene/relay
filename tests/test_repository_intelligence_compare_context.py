# Copyright 2026 Ego Hygiene
# SPDX-License-Identifier: MIT

"""Replaced Compare pages keep selected native identity and organization context."""

import importlib.util
import json
from pathlib import Path
import unittest

import test_repository_intelligence_compare as compare_fixture
import test_repository_intelligence_identity as identity_fixture
import test_repository_intelligence_site as baseline

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "actions/repository-intelligence/scripts"
ORG = "https://egohygiene.github.io/.github/intelligence/"


def module(name, filename):
    specification = importlib.util.spec_from_file_location(name, SCRIPTS / filename)
    result = importlib.util.module_from_spec(specification)
    specification.loader.exec_module(result)
    return result


composer = module("compare_context_composer", "compose_repository_intelligence_compare.py")
renderer = module("compare_context_renderer", "render_repository_intelligence_compare.py")
identity = module("compare_context_identity", "apply_repository_identity.py")
navigation = module("compare_context_navigation", "apply_repository_navigation.py")


class CompareContextTests(unittest.TestCase):
    def setUp(self):
        self.fixture = baseline.RepositoryIntelligenceSiteTests(methodName="runTest")
        self.fixture.setUp()
        self.addCleanup(self.fixture.doCleanups)
        self.output = self.fixture.build("dist/intelligence")

    def native_pack(self):
        fixture = identity_fixture.RepositoryIdentityTests(methodName="runTest")
        fixture.setUp()
        self.addCleanup(fixture.doCleanups)
        fixture.save(self.fixture.repository)
        return identity.apply_pack(self.fixture.repository, self.output,
            fixture.manifest_path, fixture.model_path, "example/repository")

    def validate(self):
        fixture = self.fixture
        baseline.build_manifest.write_json(self.output / "build-manifest.json",
            baseline.build_manifest.build_manifest(output_root=self.output, repository="example/repository",
                consumer_revision=fixture.source_commit, generator_revision=baseline.GENERATOR_COMMIT,
                generator_version="1.2.0", source_epoch=fixture.source_epoch))
        baseline.bundle_validator.validate_bundle(repository_root=fixture.repository, output_root=self.output,
            repository="example/repository", repository_visibility="public", source_commit=fixture.source_commit,
            generator_version="1.2.0", generator_source_ref=baseline.GENERATOR_COMMIT,
            generator_source_commit=baseline.GENERATOR_COMMIT, generator_immutable=True,
            source_epoch=fixture.source_epoch)

    def raw_compare(self, *, available=False):
        comparison = None
        snapshot = {**self.fixture.snapshot, "contract_version": "1.0.0-alpha.1"}
        if available:
            comparison = compare_fixture.comparison_fixture(snapshot)
            comparison["contract_version"] = snapshot["contract_version"]
            comparison = json.loads(json.dumps(comparison).replace(compare_fixture.SOURCE_COMMIT,
                self.fixture.source_commit))
        summary = json.loads((self.output / "summary.json").read_bytes())
        return renderer.render_page(comparison=comparison, snapshot=snapshot, summary=summary,
            repository="example/repository", source_commit=self.fixture.source_commit).encode()

    def inventory(self):
        return {path.relative_to(self.output).as_posix(): path.read_bytes()
                for path in self.output.rglob("*") if path.is_file()}

    def test_native_icons_and_bound_return_survive_unavailable_and_available_compare(self):
        selected = self.native_pack()
        navigation.apply_navigation(self.fixture.repository, self.output, "example/repository", "public", ORG)
        self.validate()
        original = self.inventory()
        for available in (False, True):
            with self.subTest(available=available):
                content = composer.decorate_page(self.raw_compare(available=available), self.output, "example/repository")
                text = content.decode()
                self.assertEqual(text.count("data-organization-return "), 1)
                self.assertIn("repository=example%2Frepository&amp;view=compare", text)
                self.assertIn('href="../brand/identity-pack.html"', text)
                self.assertIn('src="../brand/core-mark-svg.svg"', text)
                self.assertIn(identity.icon_links(selected["images"], "../"), text)
                self.assertIn('src="../organization-navigation.js"', text)
                (self.output / "compare/index.html").write_bytes(content)
                self.validate()
                after = self.inventory()
                changed = {name for name in original if original[name] != after[name]}
                self.assertLessEqual(changed, {"compare/index.html", "build-manifest.json"})
                self.assertEqual(original.keys(), after.keys())

    def test_unselected_presentation_keeps_legacy_compare_bytes(self):
        for available in (False, True):
            with self.subTest(available=available):
                content = self.raw_compare(available=available)
                self.assertEqual(composer.decorate_page(content, self.output, "example/repository"), content)

    def test_selected_context_is_reused_without_new_assets_or_writes(self):
        self.native_pack()
        navigation.apply_navigation(self.fixture.repository, self.output, "example/repository", "public", ORG)
        before = self.inventory()
        decorated = composer.decorate_page(self.raw_compare(), self.output, "example/repository")
        self.assertIn(b"data-organization-return", decorated)
        self.assertEqual(before, self.inventory())
        selected = self.output / navigation.RECEIPT
        selected.write_bytes(selected.read_bytes().replace(ORG.encode(), b"http://localhost/intelligence/"))
        damaged = self.inventory()
        with self.assertRaises(ValueError):
            composer.decorate_page(self.raw_compare(), self.output, "example/repository")
        self.assertEqual(damaged, self.inventory())


if __name__ == "__main__":
    unittest.main()
