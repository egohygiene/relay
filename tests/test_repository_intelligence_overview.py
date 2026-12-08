# Copyright 2026 Ego Hygiene
# SPDX-License-Identifier: MIT

"""Focused truth and navigation checks for the first repository screen."""
from __future__ import annotations

from datetime import date, timedelta
import unittest

from test_repository_intelligence_site import ACTION_ROOT, load_module

site = load_module('overview_visual_site', ACTION_ROOT / 'scripts/generate_repository_intelligence_site.py')
graph = load_module('overview_visual_graph', ACTION_ROOT / 'scripts/render_repository_intelligence_graph.py')


class RepositoryOverviewVisualTests(unittest.TestCase):
    def snapshot(self):
        states = ['observed', 'observed_empty', 'partial', 'unavailable', 'uncollected',
                  'failed', 'not_applicable', 'partial', 'observed']
        claims = {}
        for domain, state in zip(site.coverage_contract.DOMAINS, states):
            reasons, freshness, captured = site.coverage_contract.CLAIMS[state]
            claims[domain] = {'collection': state, 'freshness': 'stale' if state == 'partial' else sorted(freshness)[0],
                              'observed_at': '2026-12-07T00:00:00Z' if captured else None, 'reason': sorted(reasons)[0]}
        site.coverage_contract.validate_domains(claims, '2026-12-08T00:00:00Z')
        return {'contract_version': '1.0.0-alpha.2', 'visibility': 'public',
                'coverage': {'domains': claims}, 'views': {}}

    def summary(self):
        return {'repository': {'source_commit': 'a' * 40}, 'producers': {
            'osv': {'availability': 'available'}, 'megalinter': {'availability': 'unavailable'},
            'scorecard': {'availability': 'invalid'}}}

    def test_collection_chart_keeps_each_state_and_freshness_separate(self):
        html = site.overview_coverage(self.snapshot())
        self.assertIn('9 domains in total', html)
        self.assertIn('2 partial', html)
        self.assertIn('1 observed empty', html)
        self.assertIn('Partial · Stale', html)
        self.assertIn('Unavailable · Unknown', html)
        self.assertIn('does not measure health or completion', html)
        self.assertEqual(html.count('<a data-preserve-context'), 9)
        self.assertNotIn('%', html)

    def test_legacy_missing_and_nonpublic_coverage_never_invent_a_denominator(self):
        for snapshot in (None, {'coverage': {'status': 'current'}}, {**self.snapshot(), 'visibility': 'private'}):
            with self.subTest(snapshot=snapshot):
                html = site.overview_coverage(snapshot)
                self.assertIn('Domain coverage unavailable', html)
                self.assertNotIn('<circle', html)
                self.assertNotIn('9 domains', html)

    def test_hidden_coverage_changes_do_not_change_public_overview(self):
        hidden = self.snapshot()
        hidden['visibility'] = 'private'
        before = site.overview_coverage(hidden)
        hidden['coverage']['domains']['git']['collection'] = 'hidden-product'
        hidden['coverage']['domains']['protected-name'] = {'collection': 'secret'}
        self.assertEqual(before, site.overview_coverage(hidden))

    def test_report_availability_is_not_rendered_as_check_success(self):
        html = site.overview_activity(self.summary())
        self.assertIn('1 available; 1 unavailable; 1 invalid', html)
        self.assertIn('does not mean its checks passed', html)
        self.assertNotIn('0 commits', html)

    def test_activity_keeps_last_twelve_exact_buckets_and_source_boundary(self):
        summary = self.summary()
        start = date(2026, 8, 3)
        weeks = [{'week': (start + timedelta(weeks=i)).isoformat(), 'commits': i + 1, 'merges': i % 2}
                 for i in range(15)]
        summary['analytics'] = {'availability': 'available', 'summary': {
            'source': {'revision': 'a' * 40}, 'activity': {'weekly': weeks}}}
        html = site.overview_activity(summary)
        self.assertIn('Last 12 of 15 selected weekly buckets', html)
        self.assertNotIn('2026-08-03', html)
        self.assertIn('<th scope="row">2026-11-09</th><td>15</td><td>0</td>', html)
        self.assertIn('not progress', html)
        summary['analytics']['summary']['source']['revision'] = 'b' * 40
        self.assertNotIn('ri-activity-preview', site.overview_activity(summary))

    def test_invalid_or_boolean_activity_is_unavailable_not_numeric(self):
        summary = self.summary()
        for bad in (True, -1, '8'):
            summary['analytics'] = {'availability': 'available', 'summary': {
                'source': {'revision': 'a' * 40}, 'activity': {'weekly': [
                    {'week': '2026-12-07', 'commits': bad, 'merges': 0}]}}}
            self.assertNotIn('ri-activity-preview', site.overview_activity(summary))
        summary['analytics']['summary']['activity']['weekly'] = [
            {'week': '<script>', 'commits': 1, 'merges': 0}]
        self.assertNotIn('<script>', site.overview_activity(summary))

    def test_overview_map_is_initially_visible_bounded_and_idempotent(self):
        body = site.overview_body(snapshot=None, summary=self.summary())
        document = '<html><head></head><body data-ri-route="intelligence"><main id="main-content" tabindex="-1">' + body + '</main></body></html>'
        rendered = graph.enhance_document(document, None, 'example/repository')
        self.assertIn('data-ri-graph-disclosure open', rendered)
        self.assertIn('data-ri-graph-initial="fit"', rendered)
        self.assertLess(rendered.index('Repository evidence at a glance'), rendered.index(graph.BEGIN))
        self.assertLess(rendered.index(graph.BEGIN), rendered.index('id="intelligence-heading"'))
        self.assertNotIn('<details open><summary>Node directory', rendered)
        self.assertEqual(rendered, graph.enhance_document(rendered, None, 'example/repository'))


if __name__ == '__main__':
    unittest.main()
