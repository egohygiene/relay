# Copyright 2026 Ego Hygiene
# SPDX-License-Identifier: MIT

"""Caller-selected navigation never grants an arbitrary external destination."""

import copy
from html import escape
import unittest

import test_static_intake_identity as baseline

intake, PRODUCER, ORIGIN, BASE = baseline.intake, baseline.PRODUCER, baseline.ORIGIN, baseline.BASE


class StaticIntakeNavigationTests(unittest.TestCase):
    def setUp(self):
        self.fixture = baseline.StaticIntakeIdentityTests()
        self.fixture.setUp()
        self.policy = {"schema": "egohygiene.website.repository-publications/v1", "visibility": "public",
            "publications": [{"repository": "egohygiene/akashic", "visibility": "public",
                "source_commit": "a" * 40, "generator_commit": "b" * 40,
                "intelligence_base_url": "https://akashic.egohygiene.io/intelligence/",
                "surfaces": ["intelligence", "work"], "observed_at": "2026-12-08T00:10:00Z",
                "configuration_url": "https://github.com/egohygiene/akashic/blob/" + "a" * 40 + "/.github/workflows/pages.yml",
                "evidence_url": "https://github.com/egohygiene/akashic/actions/runs/12345"}]}
        self.link("https://akashic.egohygiene.io/intelligence/work/?entity=issue-31&state=open")

    def link(self, href):
        path = "intelligence/index.html"
        page = self.fixture.site[path].decode()
        page = page.split("<a data-test-navigation", 1)[0].replace("</body></html>\n", "")
        self.fixture.site[path] = (page + '<a data-test-navigation href="' + escape(href, quote=True)
                                   + '">Repository evidence</a></body></html>\n').encode()

    def validate(self, policy=None, expected=None):
        files = self.fixture.payload()
        raw = intake.encoded(self.policy if policy is None else policy)
        return intake.validate(files, set(), manifest_sha256=intake.sha256(files["export-manifest.json"]),
            producer_commit=PRODUCER, target_origin=ORIGIN, target_base=BASE,
            navigation_publications=raw, navigation_publications_sha256=expected or intake.sha256(raw))

    def test_exact_public_declared_route_and_entity_context_admit(self):
        self.link("https://akashic.egohygiene.io/intelligence/work/?q=dependency&state=open&evidence=source&entity=issue-31")
        manifest, lock = self.validate()
        self.assertEqual(len(manifest["routes"]), 39)
        self.assertFalse(intake.receipt(manifest, lock, manifest_sha256="a" * 64,
                                       archive_sha256=None)["deployment_authorized"])

    def test_missing_selection_or_wrong_hash_keeps_external_denial(self):
        with self.assertRaises(ValueError):
            self.fixture.validate()
        with self.assertRaises(ValueError):
            self.validate(expected="0" * 64)

    def test_no_host_wide_route_or_alias_authority(self):
        for href in ("https://unrelated.egohygiene.io/intelligence/work/",
                     "https://akashic.egohygiene.io/private/",
                     "https://akashic.egohygiene.io/intelligence/search/",
                     "https://akashic.egohygiene.io/intelligence/work/extra/",
                     "https://akashic.egohygiene.io/intelligence/work/%2e%2e/",
                     "https://akashic.egohygiene.io.evil.org/intelligence/work/"):
            with self.subTest(href=href), self.assertRaises(ValueError):
                self.link(href); self.validate()

    def test_query_is_bounded_canonical_and_not_a_redirect_channel(self):
        for query in ("redirect=https%3A%2F%2Fexample.org", "entity=a&entity=b", "%65ntity=a",
                      "entity=%250A", "entity=%5Cbad", "entity=%00", "entity=" + "a" * 513,
                      "q=one&q=two", "entity=a&&state=open", "token=secret", "entity=a#../bad"):
            with self.subTest(query=query), self.assertRaises(ValueError):
                self.link("https://akashic.egohygiene.io/intelligence/work/?" + query); self.validate()

    def test_immutable_provenance_repository_and_clock_are_checked(self):
        for field, value in (("configuration_url", "https://github.com/egohygiene/other/blob/" + "a" * 40 + "/pages.yml"),
                             ("configuration_url", "https://github.com/egohygiene/akashic/blob/main/pages.yml"),
                             ("evidence_url", "https://github.com/egohygiene/other/actions/runs/123"),
                             ("source_commit", "main"), ("observed_at", "2027-01-01T00:00:00Z"),
                             ("surfaces", ["intelligence", "../other"])):
            policy = copy.deepcopy(self.policy); policy["publications"][0][field] = value
            with self.subTest(field=field, value=value), self.assertRaises(ValueError):
                self.validate(policy)

    def test_duplicate_public_rows_and_private_destination_are_denied(self):
        policy = copy.deepcopy(self.policy); policy["publications"] *= 2
        with self.assertRaises(ValueError):
            self.validate(policy)
        policy = copy.deepcopy(self.policy); policy["publications"][0]["visibility"] = "private"
        with self.assertRaises(ValueError):
            self.validate(policy)

    def test_hidden_rows_cannot_change_public_admission_or_receipt(self):
        initial, lock = self.validate()
        original = intake.receipt(initial, lock, manifest_sha256="a" * 64, archive_sha256=None)
        for hidden in ({"visibility": "private", "repository": "secret/private", "intelligence_base_url": []},
                       {"visibility": "public", "repository": "secret/private", "configuration_url": "javascript:bad"},
                       {"visibility": "public", "repository": "secret/private", "generator_commit": {}}, None):
            policy = copy.deepcopy(self.policy); policy["publications"].append(hidden)
            manifest, result_lock = self.validate(policy)
            self.assertEqual(original, intake.receipt(manifest, result_lock, manifest_sha256="a" * 64, archive_sha256=None))

    def test_hidden_duplicate_provenance_is_ignored_after_identity_filter(self):
        files = self.fixture.payload()
        original, lock = self.validate()
        receipt = intake.receipt(original, lock, manifest_sha256="a" * 64, archive_sha256=None)
        prefix = '{"schema":"egohygiene.website.repository-publications/v1","visibility":"public","publications":[' + intake.encoded(self.policy["publications"][0]).decode().strip()
        for hidden in ('{"repository":"secret/private","visibility":"public","configuration_url":{},"configuration_url":"bad"}',
                       '{"repository":"egohygiene/akashic","visibility":"private","configuration_url":{},"configuration_url":"bad"}'):
            raw = (prefix + "," + hidden + "]}\n").encode()
            result, result_lock = intake.validate(files, set(), manifest_sha256=intake.sha256(files["export-manifest.json"]),
                producer_commit=PRODUCER, target_origin=ORIGIN, target_base=BASE,
                navigation_publications=raw, navigation_publications_sha256=intake.sha256(raw))
            self.assertEqual(receipt, intake.receipt(result, result_lock, manifest_sha256="a" * 64, archive_sha256=None))
        raw = intake.encoded(self.policy).replace(b'"configuration_url":', b'"configuration_url":{},"configuration_url":', 1)
        with self.assertRaises(ValueError):
            intake.validate(files, set(), manifest_sha256=intake.sha256(files["export-manifest.json"]),
                producer_commit=PRODUCER, target_origin=ORIGIN, target_base=BASE,
                navigation_publications=raw, navigation_publications_sha256=intake.sha256(raw))

    def directory(self):
        def source(repository, path):
            return {"repository": repository, "revision": "a" * 40, "path": path,
                    "sha256": "b" * 64, "observed_at": "2026-12-08T00:10:00Z"}
        return {"schema": "egohygiene.repository-dashboard-directory/v1",
            "scope": {"kind": "fixed-reviewed-public-roster", "organization_total_claim": False,
                      "model_evidence": False, "current_availability_checked": False},
            "catalog": source("egohygiene/hygiene", "catalog/public-repositories.json"),
            "source_inventory": source("egohygiene/.github", "docs/intelligence/repositories.source.json"),
            "entries": [{"repository": "egohygiene/akashic", "repository_id": 42,
                "repository_url": "https://github.com/egohygiene/akashic",
                "source_observation": {"revision": "a" * 40, "observed_at": "2026-12-08T00:10:00Z",
                                       "state": "pages-composition-source-declared"},
                "dashboard": {"url": "https://akashic.egohygiene.io/intelligence/",
                              "link_state": "source-declared", "publication": {"state": "unknown"}}}]}

    def test_directory_admits_root_without_inventing_child_surface_adoption(self):
        raw = intake.encoded(self.directory())
        self.link("https://akashic.egohygiene.io/intelligence/")
        files = self.fixture.payload()
        args = dict(manifest_sha256=intake.sha256(files["export-manifest.json"]), producer_commit=PRODUCER,
                    target_origin=ORIGIN, target_base=BASE, navigation_directory=raw,
                    navigation_directory_sha256=intake.sha256(raw))
        manifest, unused = intake.validate(files, set(), **args)
        self.assertEqual(manifest["scope"]["repositories"], [])
        self.link("https://akashic.egohygiene.io/intelligence/work/?entity=issue-31")
        files = self.fixture.payload(); args["manifest_sha256"] = intake.sha256(files["export-manifest.json"])
        with self.assertRaises(ValueError):
            intake.validate(files, set(), **args)
        public = intake.encoded(self.policy)
        intake.validate(files, set(), **args, navigation_publications=public,
                        navigation_publications_sha256=intake.sha256(public))

    def test_navigation_assessment_is_separate_from_unchanged_model_clock(self):
        directory = self.directory()
        for key in ("catalog", "source_inventory"):
            directory[key]["observed_at"] = "2026-12-08T00:20:00Z"
        directory["entries"][0]["source_observation"]["observed_at"] = "2026-12-08T00:20:00Z"
        raw = intake.encoded(directory)
        self.link("https://akashic.egohygiene.io/intelligence/")
        files = self.fixture.payload()
        args = dict(manifest_sha256=intake.sha256(files["export-manifest.json"]), producer_commit=PRODUCER,
            target_origin=ORIGIN,target_base=BASE,navigation_directory=raw,navigation_directory_sha256=intake.sha256(raw))
        with self.assertRaises(ValueError): intake.validate(files, set(), **args)
        manifest, unused = intake.validate(files, set(), **args,navigation_as_of="2026-12-08T00:30:00Z")
        self.assertEqual(manifest["as_of"], intake.document(files["export-manifest.json"])["as_of"])
        for clock in ("2026-12-08T00:19:59Z", "2099-01-01T00:00:00Z", "2026-02-31T00:30:00Z"):
            with self.subTest(clock=clock), self.assertRaises(ValueError):
                intake.validate(files,set(),**args,navigation_as_of=clock)
        with self.assertRaises(ValueError):
            intake.validate(files,set(),manifest_sha256=args["manifest_sha256"],producer_commit=PRODUCER,
                target_origin=ORIGIN,target_base=BASE,navigation_as_of="2026-12-08T00:30:00Z")


if __name__ == "__main__":
    unittest.main()
