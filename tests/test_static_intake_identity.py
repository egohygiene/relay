# Copyright 2026 Ego Hygiene
# SPDX-License-Identifier: MIT

"""Exercise identity metadata through the native offline review boundary."""

from __future__ import annotations

import copy
from html import escape
import importlib.util
from pathlib import Path
import struct
import tempfile
import unittest
from unittest.mock import patch
import zlib


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "actions/repository-intelligence-static-intake/scripts/static_intake.py"
specification = importlib.util.spec_from_file_location("identity_static_intake_test", SCRIPT)
assert specification and specification.loader
intake = importlib.util.module_from_spec(specification)
specification.loader.exec_module(intake)
ORIGIN = "https://egohygiene.github.io"
BASE = "/.github/"
PRODUCER = "a" * 40


def png(pixels):
    def chunk(kind, data):
        return struct.pack(">I", len(data)) + kind + data + struct.pack(">I", zlib.crc32(kind + data))
    header = struct.pack(">IIBBBBB", pixels, pixels, 8, 6, 0, 0, 0)
    raster = (b"\x00" + b"\x22\x99\xcc\xff" * pixels) * pixels
    return b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", header) + chunk(b"IDAT", zlib.compress(raster)) + chunk(b"IEND", b"")


def named(prefix, content, suffix):
    return f"assets/identity/{prefix}-{intake.sha256(content)}.{suffix}"


class StaticIntakeIdentityTests(unittest.TestCase):
    def setUp(self):
        self.routes = intake.owner_resources()[2]
        admission = intake.admission_module()
        pin = admission.lock()
        self.admission = {
            "schema": admission.SCHEMA, "owner": pin["owner"], "revision": pin["revision"],
            "artifact_path": pin["artifact_path"], "artifact_sha256": pin["files"][pin["artifact_path"]],
            "schema_sha256": pin["files"][pin["schema_path"]],
            "helper_sha256": pin["files"][pin["helper_path"]],
            "observed_at": admission.public_document()["observed_at"],
            "selected_sha256": intake.sha256(intake.encoded([])),
        }
        self.site = {}
        self.icons = {}
        for prefix, size in (("favicon", 32), ("apple-touch-icon", 180), ("icon-192x192", 192), ("icon-512x512", 512)):
            content = png(size)
            self.icons[prefix] = named(prefix, content, "png")
            self.site[self.icons[prefix]] = content
        self.browser = {
            "name": "Ego Hygiene · Organization Intelligence", "short_name": "Ego Hygiene",
            "id": BASE + "intelligence/", "start_url": BASE + "intelligence/", "scope": BASE,
            "display": "browser", "background_color": "#120d1f", "theme_color": "#120d1f",
            "icons": [{"src": BASE + self.icons[f"icon-{size}x{size}"], "sizes": f"{size}x{size}",
                       "type": "image/png", "purpose": "any"} for size in (192, 512)],
        }
        content = intake.encoded(self.browser)
        self.manifest_name = named("site", content, "webmanifest")
        self.site[self.manifest_name] = content
        notice = b"Ego Hygiene identity notice\nCopyright 2026 Ego Hygiene\n"
        self.notice_name = named("notice", notice, "txt")
        self.site[self.notice_name] = notice
        self.render(intake.CSP_IDENTITY, identity=True)

    def render(self, policy, *, identity):
        links = (f'<link rel="icon" href="{BASE + self.icons["favicon"]}" type="image/png" sizes="32x32">'
                 f'<link rel="apple-touch-icon" href="{BASE + self.icons["apple-touch-icon"]}" sizes="180x180">'
                 f'<link rel="manifest" href="{BASE + self.manifest_name}">') if identity else ""
        for route in self.routes:
            canonical = ORIGIN + BASE.rstrip("/") + route["canonical_path"]
            refresh = f'<meta http-equiv="refresh" content="0; url={canonical}">' if route["path"] != route["canonical_path"] else ""
            self.site[route["file"]] = (f'<!doctype html><html lang="en"><head><meta charset="UTF-8">'
                f'<meta http-equiv="Content-Security-Policy" content="{escape(policy, quote=True)}">'
                f'<title>Organization Intelligence</title><link rel="canonical" href="{canonical}">'
                f'{links}{refresh}</head><body><h1>Organization Intelligence</h1></body></html>\n').encode()
        self.site["404.html"] = (f'<!doctype html><html><head><meta http-equiv="Content-Security-Policy" '
            f'content="{escape(policy, quote=True)}"><title>Unavailable</title>{links}</head>'
            '<body><h1>Unavailable</h1></body></html>\n').encode()
        self.site[".nojekyll"] = b""

    def payload(self, *, repositories=None, admission=None):
        manifest = {
            "schema": "egohygiene.website.organization-intelligence-export/v1",
            "contract_version": "1.0.0-alpha.1", "visibility": "public",
            "producer": {"repository": "egohygiene/egohygiene.io", "revision": PRODUCER},
            "target": {"origin": ORIGIN, "base_path": BASE}, "as_of": "2026-12-08T00:16:30Z",
            "scope": {"kind": "organization", "repositories": [] if repositories is None else repositories,
                      "admission": self.admission if admission is None else admission},
            "models": {key: {"schema": "egohygiene.observatory." + name + "/v1",
                             "contract_version": version, "state": "unavailable", "presentation_sha256": None}
                       for key, name, version in (("core", "repository-intelligence-fleet", "1.0.0-alpha.2"),
                                                  ("audits", "fleet-audits", "1.0.0-alpha.1"),
                                                  ("sanity", "fleet-sanity", "1.0.0-alpha.1"))},
            "routes": self.routes,
            "files": [{"path": path, "sha256": intake.sha256(content), "size_bytes": len(content)}
                      for path, content in sorted(self.site.items())],
            "publication": "review-only",
        }
        raw = intake.encoded(manifest)
        return {"export-manifest.json": raw, **{"site/" + path: content for path, content in self.site.items()}}

    def validate(self, **kwargs):
        files = self.payload(**kwargs)
        return intake.validate(files, set(), manifest_sha256=intake.sha256(files["export-manifest.json"]),
            producer_commit=PRODUCER, target_origin=ORIGIN, target_base=BASE)

    def replace_browser(self, mutate=None, *, raw=None):
        value = copy.deepcopy(self.browser)
        if mutate:
            mutate(value)
        content = intake.encoded(value) if raw is None else raw
        old = self.manifest_name
        self.manifest_name = named("site", content, "webmanifest")
        del self.site[old]
        self.site[self.manifest_name] = content
        for path in list(self.site):
            if path.endswith(".html"):
                self.site[path] = self.site[path].replace(old.encode(), self.manifest_name.encode())

    def test_complete_identity_pack_all_routes_and_review_receipt(self):
        manifest, lock = self.validate()
        self.assertEqual(len(manifest["routes"]), 39)
        evidence = intake.receipt(manifest, lock, manifest_sha256=intake.sha256(self.payload()["export-manifest.json"]), archive_sha256=None)
        intake.shape(evidence, intake.document(intake.RECEIPT_SCHEMA.read_bytes()))
        self.assertFalse(evidence["deployment_authorized"])

    def test_historical_exact_csp_and_no_identity_remain_compatible(self):
        self.site = {}
        self.render(intake.CSP, identity=False)
        manifest, _ = self.validate()
        self.assertEqual(len(manifest["files"]), 41)

    def test_external_icon_and_mount_escape_rejected_after_rehash(self):
        for source in ("https://external.example/icon.png", "/outside/icon.png", "//egohygiene.github.io/icon.png",
                       BASE + self.icons["icon-192x192"] + "?token=hidden", "../icon.png"):
            with self.subTest(source=source):
                self.setUp()
                self.replace_browser(lambda value: value["icons"][0].update(src=source))
                with self.assertRaises(ValueError):
                    self.validate()

    def test_start_scope_identity_and_installability_rejected_after_rehash(self):
        for key, value in (("id", "/"), ("start_url", "https://external.example/"),
                           ("scope", "/"), ("display", "standalone"),
                           ("serviceworker", {"src": "/sw.js"}), ("related_applications", []),
                           ("shortcuts", [])):
            with self.subTest(key=key):
                self.setUp()
                self.replace_browser(lambda item: item.update({key: value}))
                with self.assertRaises(ValueError):
                    self.validate()

    def test_maskable_duplicate_size_and_wrong_type_rejected(self):
        for mutate in (lambda value: value["icons"][0].update(purpose="maskable"),
                       lambda value: value["icons"][1].update(sizes="192x192"),
                       lambda value: value["icons"][0].update(type="image/svg+xml")):
            with self.subTest(mutate=mutate):
                self.setUp()
                self.replace_browser(mutate)
                with self.assertRaises(ValueError):
                    self.validate()

    def test_manifest_hash_and_actual_png_size_cannot_be_relabelled(self):
        content = self.site[self.manifest_name] + b" "
        self.site[self.manifest_name] = content
        with self.assertRaises(ValueError):
            self.validate()
        self.setUp()
        wrong = png(32)
        wrong_name = named("icon-192x192", wrong, "png")
        self.site[wrong_name] = wrong
        self.replace_browser(lambda value: value["icons"][0].update(src=BASE + wrong_name))
        with self.assertRaises(ValueError):
            self.validate()

    def test_duplicate_json_keys_and_unsafe_notice_rejected(self):
        raw = intake.encoded(self.browser).replace(b'"display": "browser",', b'"display": "browser", "display": "browser",')
        self.replace_browser(raw=raw)
        with self.assertRaises(ValueError):
            self.validate()
        self.setUp()
        del self.site[self.notice_name]
        content = b"Notice\x00hidden"
        self.site[named("notice", content, "txt")] = content
        with self.assertRaises(ValueError):
            self.validate()

    def test_manifest_requires_exact_csp_and_head_without_credentials(self):
        for old, new in ((intake.CSP_IDENTITY, intake.CSP),
                         (intake.CSP_IDENTITY, intake.CSP_IDENTITY + "; connect-src *"),
                         ('rel="manifest"', 'rel="manifest" crossorigin="use-credentials"')):
            with self.subTest(new=new):
                self.setUp()
                self.site["intelligence/index.html"] = self.site["intelligence/index.html"].replace(
                    escape(old, quote=True).encode(), escape(new, quote=True).encode()) if old.startswith("default-src") else self.site["intelligence/index.html"].replace(old.encode(), new.encode())
                with self.assertRaises(ValueError):
                    self.validate()
        self.setUp()
        link = f'<link rel="manifest" href="{BASE + self.manifest_name}">'.encode()
        self.site["intelligence/index.html"] = self.site["intelligence/index.html"].replace(link, b"").replace(b"<body>", b"<body>" + link)
        with self.assertRaises(ValueError):
            self.validate()

    def test_private_wrong_scope_and_changed_compatibility_lock_denied(self):
        with self.assertRaises(ValueError):
            self.validate(repositories=["egohygiene/not-in-public-roster"])
        wrong = {**self.admission, "revision": "0" * 40}
        with self.assertRaises(ValueError):
            self.validate(admission=wrong)
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "changed-lock.json"
            path.write_bytes(intake.ADMISSION_LOCK.read_bytes() + b" ")
            with patch.object(intake, "ADMISSION_LOCK", path), self.assertRaises(ValueError):
                self.validate()


if __name__ == "__main__":
    unittest.main()
