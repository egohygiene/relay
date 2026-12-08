# Copyright 2026 Ego Hygiene
# SPDX-License-Identifier: MIT

"""Public-selection, path and byte controls for optional Identity pack intake."""

from __future__ import annotations

import copy
import hashlib
import importlib.util
import json
from pathlib import Path
import struct
import tempfile
import unittest
import zlib

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "actions/repository-intelligence/scripts"


def module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    result = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(result)
    return result


identity = module("test_optional_identity", SCRIPTS / "apply_repository_identity.py")
validator = module("test_identity_bundle", SCRIPTS / "validate_repository_intelligence_bundle.py")
site_tests = module("test_identity_site_fixture", ROOT / "tests/test_repository_intelligence_site.py")


def png(size):
    def chunk(kind, value):
        return struct.pack(">I", len(value)) + kind + value + struct.pack(">I", zlib.crc32(kind + value))
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", size, size, 8, 6, 0, 0, 0))
            + chunk(b"IDAT", zlib.compress((b"\0" + b"\x37\xbd\xf8\xff" * size) * size))
            + chunk(b"IEND", b""))


class RepositoryIdentityTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name) / "consumer"
        self.root.mkdir()
        self.manifest_path = "assets/identity/.identity-manifest.json"
        self.model_path = "assets/identity/packages/renderer/brand-kit.view-model.json"
        self.svg = b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><path fill="#37bdf8" d="M0 0h32v32H0z"/></svg>'
        self.assets = {"web-favicon-svg": ("web/favicon.svg", "web", "image/svg+xml", self.svg),
                       "web-favicon-32": ("web/favicon-32.png", "web", "image/png", png(32)),
                       "web-favicon-64": ("web/favicon-64.png", "web", "image/png", png(64)),
                       "pwa-icon-192": ("pwa/icon-192.png", "pwa", "image/png", png(192)),
                       "pwa-icon-512": ("pwa/icon-512.png", "pwa", "image/png", png(512)),
                       "pwa-maskable-512": ("pwa/icon-maskable-512.png", "pwa", "image/png", png(512)),
                       "core-mark-svg": ("brand/mark.svg", "core", "image/svg+xml", self.svg),
                       "public-lockup-svg": ("brand/lockup.svg", "core", "image/svg+xml", self.svg)}
        self.manifest = {"schema": "identity.compiler-manifest/v1", "projectId": "example-repository",
                         "sourceDigest": "a" * 64, "planDigest": "b" * 64, "outputs": [],
                         "adapters": [], "evidence": []}
        self.model = {"schema": "identity.brand-kit-view-model/v1", "projectId": "example-repository",
            "project": {"displayName": "Synthetic fixture", "repository": "https://github.com/example/repository", "tagline": "Test-only artwork"},
            "release": {"version": "1.0.0", "profileVersion": "1.0.0", "sourceDigest": "a" * 64,
                        "immutableId": "sha256:" + "a" * 64, "status": "generated"},
            "assets": [{"id": "public-mark", "label": "Synthetic public mark", "mediaType": "image/svg+xml",
                        "sha256": hashlib.sha256(self.svg).hexdigest(), "availability": "embedded-source",
                        "altText": "Synthetic mark", "dimensions": "32 × 32", "intendedUse": "Test fixture",
                        "text": self.svg.decode()}],
            "tokens": [], "packages": [],
            "guidance": {"voice": {"status": "not-declared", "canonical": True},
                         "usage": {"status": "not-declared", "canonical": True}},
            "support": {name: {"status": "not-declared"} for name in ("motion", "imagery", "mascot")},
            "downloads": []}
        for target, (path, profile, media, value) in self.assets.items():
            self.manifest["outputs"].append({"targetId": target, "profile": profile,
                "path": "assets/identity/" + path, "mediaType": media,
                "adapterId": "synthetic-image", "adapterVersion": "1.0.0", "inputFingerprint": "c" * 64,
                "sha256": hashlib.sha256(value).hexdigest(), "bytes": len(value)})
            self.model["downloads"].append({"id": target, "label": "Synthetic " + target,
                "path": path, "profile": profile, "mediaType": media,
                "sourceAssetId": "public-mark", "sourceSha256": hashlib.sha256(self.svg).hexdigest(),
                "dimensions": "Synthetic target dimensions"})
        self.save(self.root)

    def save(self, root):
        for _target, (path, _profile, _media, value) in self.assets.items():
            output = root / "assets/identity" / path
            output.parent.mkdir(parents=True, exist_ok=True)
            output.write_bytes(value)
        for path, value in [(self.manifest_path, self.manifest), (self.model_path, self.model)]:
            output = root / path
            output.parent.mkdir(parents=True, exist_ok=True)
            output.write_text(json.dumps(value))

    def select(self, root=None):
        return identity.select_pack(root or self.root, self.manifest_path, self.model_path, "example/repository")

    def pages(self, root):
        output = root / "dist/intelligence"
        for path in ("index.html", "now/index.html", "dashboard/index.html"):
            page = output / path
            page.parent.mkdir(parents=True, exist_ok=True)
            page.write_text('<!doctype html><html><head><link rel="icon" type="image/png" href="egohygiene.png"></head>'
                            '<body><nav aria-label="Global navigation"></nav><h1>Fixture</h1></body></html>')
        return output

    def test_all_public_variants_and_each_route_have_local_icons(self):
        output = self.pages(self.root)
        receipt = identity.apply_pack(self.root, output, self.manifest_path, self.model_path, "example/repository")
        self.assertEqual(len(receipt["images"]), 8)
        expected = identity.bundle_files(output, "example/repository")
        self.assertIn("brand/public-lockup-svg.svg", expected)
        self.assertIn("brand/identity-pack.html", expected)
        self.assertIn("brand/site.webmanifest", expected)
        for path, prefix in [("index.html", ""), ("now/index.html", "../"), ("dashboard/index.html", "../")]:
            page = (output / path).read_text()
            self.assertIn(f'href="{prefix}brand/web-favicon-svg.svg"', page)
            self.assertIn(f'href="{prefix}brand/web-favicon-32.png"', page)
            self.assertIn(f'href="{prefix}brand/site.webmanifest"', page)
            self.assertIn(f'href="{prefix}brand/identity-pack.html"', page)
            self.assertNotIn('href="egohygiene.png"', page)
        pwa = json.loads((output / "brand/site.webmanifest").read_text())
        self.assertEqual(pwa["scope"], "../")
        self.assertEqual(pwa["display"], "browser")
        self.assertEqual([icon["purpose"] for icon in pwa["icons"]], ["any", "any", "maskable"])

    def test_private_unselected_generated_output_does_not_enter_payload(self):
        baseline = self.select()
        hidden = copy.deepcopy(self.manifest["outputs"][0])
        hidden.update(targetId="hidden-source", path="private/hidden.svg")
        self.manifest["outputs"].append(hidden)
        self.save(self.root)
        changed = self.select()
        self.assertEqual(baseline[1], changed[1])
        self.assertEqual(baseline[0]["images"], changed[0]["images"])
        self.assertNotIn("hidden", json.dumps(changed[0]))
        self.model["assets"] = []
        self.save(self.root)
        with self.assertRaisesRegex(identity.IdentityInputError, "public master"):
            self.select()

    def test_source_repo_and_output_bindings_are_distinct(self):
        for mutate in [lambda: self.model["release"].update(sourceDigest="f" * 64),
                       lambda: self.model["project"].update(repository="https://github.com/another/repository"),
                       lambda: self.model["downloads"][0].update(sourceSha256="f" * 64),
                       lambda: self.manifest["outputs"][0].update(sha256="f" * 64),
                       lambda: self.manifest["outputs"][0].update(bytes=1)]:
            original = copy.deepcopy((self.manifest, self.model))
            mutate()
            self.save(self.root)
            with self.assertRaises(identity.IdentityInputError):
                self.select()
            self.manifest, self.model = original

    def test_paths_symlinks_and_unsafe_svg_refuse_before_writes(self):
        output = self.pages(self.root)
        baseline = (output / "index.html").read_bytes()
        for path in ("../hidden.svg", "/hidden.svg", "brand/%2e%2e/hidden.svg", "brand/file.svg?query", "brand\\file.svg"):
            self.model["downloads"][0]["path"] = path
            self.save(self.root)
            with self.assertRaises(identity.IdentityInputError):
                identity.apply_pack(self.root, output, self.manifest_path, self.model_path, "example/repository")
            self.assertEqual(baseline, (output / "index.html").read_bytes())
            self.assertFalse((output / "brand").exists())
        self.model["downloads"][0]["path"] = "web/favicon.svg"
        self.save(self.root)
        source = self.root / "assets/identity/web/favicon.svg"
        source.unlink()
        source.symlink_to(self.root / "assets/identity/brand/mark.svg")
        with self.assertRaisesRegex(identity.IdentityInputError, "symbolic"):
            self.select()
        for svg in [b'<svg xmlns="http://www.w3.org/2000/svg"><script>alert(1)</script></svg>',
                    b'<svg xmlns="http://www.w3.org/2000/svg" onload="alert(1)"/>',
                    b'<svg xmlns="http://www.w3.org/2000/svg"><use href="https://example.test/art.svg"/></svg>',
                    b'<!DOCTYPE svg><svg xmlns="http://www.w3.org/2000/svg"/>',
                    b'<svg xmlns="http://www.w3.org/2000/svg"><path fill="url(https://example.test/a)"/></svg>',
                    br'<svg xmlns="http://www.w3.org/2000/svg"><rect fill="u\72l(\68ttps:\2f\2fexample.invalid/a.svg#p)"/></svg>']:
            with self.assertRaises(identity.IdentityInputError):
                identity.safe_image(svg, "image/svg+xml")

    def test_missing_favicon_and_wrong_native_icon_size_are_not_fallback_success(self):
        original = copy.deepcopy(self.model)
        self.model["downloads"] = [item for item in self.model["downloads"] if item["profile"] != "web"]
        self.save(self.root)
        with self.assertRaisesRegex(identity.IdentityInputError, "favicon"):
            self.select()
        self.model = original
        wrong = png(48)
        self.assets["web-favicon-32"] = ("web/favicon-32.png", "web", "image/png", wrong)
        self.manifest["outputs"][1].update(sha256=hashlib.sha256(wrong).hexdigest(), bytes=len(wrong))
        self.save(self.root)
        with self.assertRaisesRegex(identity.IdentityInputError, "dimensions"):
            self.select()

    def test_output_bundle_is_portable_and_revalidates_exact_payload(self):
        first = self.pages(self.root)
        identity.apply_pack(self.root, first, self.manifest_path, self.model_path, "example/repository")
        other = Path(self.temp.name) / "differently-named-checkout"
        other.mkdir()
        self.save(other)
        second = self.pages(other)
        identity.apply_pack(other, second, self.manifest_path, self.model_path, "example/repository")
        first_bytes = {p.relative_to(first).as_posix(): p.read_bytes() for p in first.rglob("*") if p.is_file()}
        second_bytes = {p.relative_to(second).as_posix(): p.read_bytes() for p in second.rglob("*") if p.is_file()}
        self.assertEqual(first_bytes, second_bytes)
        with self.assertRaises(identity.IdentityInputError):
            identity.bundle_files(first, "another/repository")
        (first / "brand/web-favicon-32.png").write_bytes(png(64))
        with self.assertRaises(identity.IdentityInputError):
            identity.bundle_files(first)

    def test_full_native_bundle_admission_includes_pack_and_refuses_extra_payload(self):
        fixture = site_tests.RepositoryIntelligenceSiteTests(methodName="runTest")
        fixture.setUp()
        self.addCleanup(fixture.doCleanups)
        self.save(fixture.repository)
        output = fixture.build("dist/intelligence")
        identity.apply_pack(fixture.repository, output, self.manifest_path, self.model_path, "example/repository")
        manifest = site_tests.build_manifest.build_manifest(output_root=output, repository="example/repository",
            consumer_revision=fixture.source_commit, generator_revision=site_tests.GENERATOR_COMMIT,
            generator_version="1.2.0", source_epoch=fixture.source_epoch)
        site_tests.build_manifest.write_json(output / "build-manifest.json", manifest)
        validator.validate_bundle(repository_root=fixture.repository, output_root=output,
            repository="example/repository", repository_visibility="public", source_commit=fixture.source_commit,
            generator_version="1.2.0", generator_source_ref=site_tests.GENERATOR_COMMIT,
            generator_source_commit=site_tests.GENERATOR_COMMIT, generator_immutable=True,
            source_epoch=fixture.source_epoch)
        (output / "brand/unchecked.svg").write_bytes(self.svg)
        with self.assertRaises(validator.BundleValidationError):
            validator.collect_bundle_files(output)


if __name__ == "__main__":
    unittest.main()
