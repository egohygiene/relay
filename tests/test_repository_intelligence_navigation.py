# Copyright 2026 Ego Hygiene
# SPDX-License-Identifier: MIT

"""Explicit public organization return composition and native bundle controls."""

import importlib.util
import json
from pathlib import Path
import tempfile
import unittest

import test_repository_intelligence_site as baseline
import test_repository_intelligence_identity as identity_baseline

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("repository_navigation_test",
    ROOT / "actions/repository-intelligence/scripts/apply_repository_navigation.py")
navigation = importlib.util.module_from_spec(spec)
spec.loader.exec_module(navigation)
ORG = "https://egohygiene.github.io/.github/intelligence/"


class RepositoryNavigationTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(); self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name) / "first-consumer"; self.root.mkdir()

    def pages(self, root):
        output = root / "dist/intelligence"
        for path in ("index.html", "now/index.html", "dashboard/index.html", "identity/index.html", "brand/identity-pack.html"):
            page = output / path; page.parent.mkdir(parents=True, exist_ok=True)
            page.write_text('<!doctype html><html><head><title>Fixture</title></head><body><main>Evidence</main></body></html>')
        return output

    def apply(self, output, root=None, visibility="public", url=ORG):
        return navigation.apply_navigation(root or self.root, output, "example/repository", visibility, url)

    def test_all_pages_have_static_project_context_and_relative_assets(self):
        output = self.pages(self.root); self.apply(output)
        for path, view in (("index.html", "intelligence"), ("now/index.html", "now"),
                           ("dashboard/index.html", "dashboard"), ("identity/index.html", "identity_intelligence"),
                           ("brand/identity-pack.html", "intelligence")):
            text = (output / path).read_text()
            self.assertEqual(text.count('data-organization-return '), 1)
            self.assertIn('Organization overview', text)
            self.assertIn('repository=example%2Frepository&amp;view=' + view, text)
            prefix = "" if path == "index.html" else "../"
            self.assertIn('src="' + prefix + navigation.ASSET + '"', text)
            self.assertIn('href="' + prefix + navigation.STYLESHEET + '"', text)
        self.assertEqual(navigation.bundle_files(output, "example/repository"),
                         {navigation.RECEIPT, navigation.ASSET, navigation.STYLESHEET})

    def test_only_canonical_explicit_public_bases_are_supported(self):
        for value in ("http://example.org/intelligence/", "https://user:pass@example.org/intelligence/",
                      "https://example.org:443/intelligence/", "https://127.0.0.1/intelligence/",
                      "https://example.local/intelligence/", "https://example.org/intelligence/?redirect=x",
                      "https://example.org/intelligence/#entity", "https://example.org/a/../intelligence/",
                      "https://example.org/%2e/intelligence/", "https://example.org/not-intelligence/"):
            with self.subTest(value=value), self.assertRaises(ValueError):
                navigation.organization_url(value)
        self.assertEqual(navigation.organization_url("https://insights.example.org/team/intelligence/"),
                         "https://insights.example.org/team/intelligence/")

    def test_private_internal_or_unknown_consumers_cannot_emit_a_public_return(self):
        output = self.pages(self.root)
        before = {p.relative_to(output).as_posix(): p.read_bytes() for p in output.rglob("*") if p.is_file()}
        for visibility in ("private", "internal", "unknown", ""):
            with self.subTest(visibility=visibility), self.assertRaisesRegex(ValueError, "public consumer"):
                self.apply(output, visibility=visibility)
        self.assertEqual(before, {p.relative_to(output).as_posix(): p.read_bytes() for p in output.rglob("*") if p.is_file()})

    def test_output_cannot_escape_through_dotdot_or_symlink(self):
        outside = Path(self.temp.name) / "outside"; outside.mkdir()
        page = outside / "index.html"; page.write_text('<html><head></head><body>Outside</body></html>')
        before = page.read_bytes()
        for output in (self.root / "../outside", outside):
            with self.subTest(output=output), self.assertRaises(ValueError):
                self.apply(output)
        alias = self.root / "alias"; alias.symlink_to(outside, target_is_directory=True)
        with self.assertRaises(ValueError): self.apply(alias)
        self.assertEqual(before, page.read_bytes())
        self.assertEqual(["index.html"], sorted(path.name for path in outside.iterdir()))

    def test_context_cannot_change_selected_repo_host_or_become_a_redirect(self):
        selected = {"repository": "example/repository", "organization_dashboard_url": ORG}
        valid = navigation.return_href(ORG, "example/repository", "work")
        self.assertTrue(navigation.admitted_return(valid + "&entity=issue-31&q=build", selected))
        for value in (valid + "&redirect=https%3A%2F%2Fexample.org", valid + "&entity=one&entity=two",
                      valid + "&entity=%250a", valid + "&%65ntity=one", valid + "&entity=%5Cbad",
                      valid.replace("example%2Frepository", "another%2Frepository"),
                      valid.replace("egohygiene.github.io", "evil.example.org")):
            with self.subTest(value=value): self.assertFalse(navigation.admitted_return(value, selected))

    def test_receipt_and_asset_changes_cannot_bypass_native_selection(self):
        output = self.pages(self.root); self.apply(output)
        with self.assertRaises(ValueError): navigation.bundle_files(output, "another/repository")
        asset = output / navigation.ASSET; original = asset.read_bytes(); asset.write_text("unchecked()")
        with self.assertRaises(ValueError): navigation.bundle_files(output)
        asset.write_bytes(original)
        path = output / navigation.RECEIPT; value = json.loads(path.read_text()); value["visibility"] = "private"
        path.write_text(json.dumps(value))
        with self.assertRaises(ValueError): navigation.bundle_files(output)

    def test_equal_bytes_across_differently_named_checkouts(self):
        first = self.pages(self.root); self.apply(first)
        other = Path(self.temp.name) / "different-checkout"; other.mkdir()
        second = self.pages(other); self.apply(second, root=other)
        files = lambda root: {p.relative_to(root).as_posix(): p.read_bytes() for p in root.rglob("*") if p.is_file()}
        self.assertEqual(files(first), files(second))
        third = other / "nested/custom-output"
        third.mkdir(parents=True)
        (third / "index.html").write_text('<html><head></head><body>Portable</body></html>')
        self.apply(third, root=other)
        self.assertTrue(navigation.selection(third, "example/repository"))

    def test_identity_gallery_retains_exact_native_bytes_with_bound_navigation(self):
        fixture = identity_baseline.RepositoryIdentityTests(methodName="runTest")
        fixture.setUp(); self.addCleanup(fixture.doCleanups)
        output = fixture.pages(fixture.root)
        identity_baseline.identity.apply_pack(fixture.root, output, fixture.manifest_path,
                                             fixture.model_path, "example/repository")
        self.apply(output, root=fixture.root)
        files = identity_baseline.identity.bundle_files(output, "example/repository")
        self.assertIn("brand/identity-pack.html", files)
        gallery = output / "brand/identity-pack.html"
        self.assertIn('data-organization-return', gallery.read_text())
        gallery.write_text(gallery.read_text().replace("Identity pack", "Unchecked replacement", 1))
        with self.assertRaises(ValueError):
            identity_baseline.identity.bundle_files(output, "example/repository")

    def test_full_native_bundle_and_extra_or_unbound_reference_denial(self):
        fixture = baseline.RepositoryIntelligenceSiteTests(methodName="runTest")
        fixture.setUp(); self.addCleanup(fixture.doCleanups)
        output = fixture.build("dist/intelligence")
        self.apply(output, root=fixture.repository)
        def validate():
            baseline.build_manifest.write_json(output / "build-manifest.json",
                baseline.build_manifest.build_manifest(output_root=output, repository="example/repository",
                    consumer_revision=fixture.source_commit, generator_revision=baseline.GENERATOR_COMMIT,
                    generator_version="1.2.0", source_epoch=fixture.source_epoch))
            baseline.bundle_validator.validate_bundle(repository_root=fixture.repository, output_root=output,
                repository="example/repository", repository_visibility="public", source_commit=fixture.source_commit,
                generator_version="1.2.0", generator_source_ref=baseline.GENERATOR_COMMIT,
                generator_source_commit=baseline.GENERATOR_COMMIT, generator_immutable=True, source_epoch=fixture.source_epoch)
        validate()
        page = output / "now/index.html"; page.write_text(page.read_text().replace("view=now", "view=unknown"))
        with self.assertRaises(baseline.bundle_validator.BundleValidationError): validate()


if __name__ == "__main__":
    unittest.main()
