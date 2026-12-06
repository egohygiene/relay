#!/usr/bin/env python3
# Copyright 2026 Ego Hygiene
# SPDX-License-Identifier: MIT
"""Qualify actual production Search HTML and JavaScript in local Chromium.

The public owner vectors drive a deliberately synthetic browser fixture. Its
Search records are independent matching controls, not graph/source facts, so
the seed bundle manifest is removed. Complete sealed-bundle qualification is a
separate witness using canonical same-repository records. No provider request,
publication or native source collection is performed here.
"""

from __future__ import annotations

import argparse
from functools import partial
import hashlib
from http.server import ThreadingHTTPServer
import json
from pathlib import Path
import shutil
import sys
from threading import Thread

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from repository_intelligence_search_fixture import ACTION_ROOT, records, search, snapshot, vectors
from test_repository_intelligence_search import summary
sys.path.insert(0, str(Path(__file__).resolve().parent))
from svg_context_regression import QuietHandler, build_fixture

LABELS = {"title": "Title", "key": "Key", "kind": "Kind", "state": "State", "repository": "Repository"}


def build(output: Path, site_script: Path | None = None):
    build_fixture(output, site_script, None, None)
    directory = output / "intelligence"
    # This fixture changes only the Search view to exercise independent owner
    # vectors. Do not retain a manifest describing the seed's different bytes.
    (directory / "build-manifest.json").unlink()
    page = search.render_page(snapshot=snapshot(), summary=summary(), repository="example/repository",
                              source_commit="1" * 40)
    (directory / "search/index.html").write_text(page, encoding="utf-8")
    # Client-side defensive intake must also survive a substituted static
    # attribute. The normal Python renderer correctly refuses this input.
    record = records()[0]
    embedded = {name: record[name] for name in ("title", "key", "kind", "state", "repository", "search_text", "search_fields")}
    original = search.site.escaped(json.dumps(embedded, ensure_ascii=False, separators=(",", ":"), allow_nan=False))
    embedded["search_fields"]["fields"][0]["field"] = "body"
    substituted = search.site.escaped(json.dumps(embedded, ensure_ascii=False, separators=(",", ":"), allow_nan=False))
    assert original in page
    (directory / "search/incompatible.html").write_text(page.replace(original, substituted, 1), encoding="utf-8")
    legacy_cr = snapshot()
    legacy_cr["views"]["search"]["records"][-1]["search_text"] = "opaque a\rb"
    (directory / "search/legacy-cr.html").write_text(search.render_page(
        snapshot=legacy_cr, summary=summary(), repository="example/repository", source_commit="1" * 40), encoding="utf-8")
    return page


def run(output: Path, *, keep_going=False, site_script: Path | None = None):
    from playwright.sync_api import sync_playwright

    renderer_sha256 = hashlib.sha256((ACTION_ROOT / "scripts/render_repository_intelligence_search.py").read_bytes()).hexdigest()
    static_html = build(output, site_script)
    report = {"scope": "synthetic owner-vector production renderer/browser fixture; unsealed; no publication",
              "checks": [], "failures": [], "page_errors": [], "console_errors": [],
              "unexpected_requests": [], "vector_queries": 0, "layouts": []}
    server = ThreadingHTTPServer(("127.0.0.1", 0), partial(QuietHandler, directory=str(output)))
    thread = Thread(target=server.serve_forever, daemon=True)
    thread.start()
    origin = f"http://127.0.0.1:{server.server_port}"

    def check(name, operation):
        try:
            operation()
        except AssertionError as error:
            report["failures"].append({"check": name, "detail": str(error)})
            if not keep_going:
                raise
        else:
            report["checks"].append(name)

    try:
        with sync_playwright() as playwright:
            browser = playwright.chromium.launch(executable_path=shutil.which("chromium"))
            report["browser_version"] = browser.version
            context = browser.new_context(reduced_motion="reduce")
            page = context.new_page()
            page.on("pageerror", lambda error: report["page_errors"].append(str(error)))
            page.on("console", lambda msg: report["console_errors"].append(msg.text) if msg.type == "error" else None)

            def request_route(route):
                if route.request.url.startswith(origin + "/") or route.request.url.startswith("data:"):
                    route.continue_()
                else:
                    report["unexpected_requests"].append(route.request.url)
                    route.abort()

            context.route("**/*", request_route)
            target = origin + "/intelligence/search/"
            page.goto(target, wait_until="networkidle")
            query = page.locator("[data-filter-query]")
            rows = page.locator("article[data-search-record]")
            assert rows.count() == len(records())
            original_order = rows.evaluate_all("nodes => nodes.map(node => node.dataset.entityId)")
            for index, case in enumerate(vectors()["cases"]):
                for expectation in case["queries"]:
                    value, expected = expectation["query"], expectation["expected"]
                    query.fill(value)
                    row = rows.nth(index)
                    assert row.is_visible() == expected["matched"], (case["name"], repr(value), expected)
                    text = row.locator("[data-search-attribution]").text_content()
                    if expected["attribution_status"] == "unavailable":
                        assert "attribution unavailable" in text
                    elif not expectation["normalized"]:
                        assert text == "Field attribution is available when filtering by text.", (case["name"], repr(value), text)
                    elif expected["matched"]:
                        assert text == "Matched fields: " + ", ".join(LABELS[f] for f in expected["matched_fields"]) + ".", (case["name"], repr(value), text)
                    else:
                        assert text == "No text match."
                    assert rows.evaluate_all("nodes => nodes.map(node => node.dataset.entityId)") == original_order
                    report["vector_queries"] += 1
            report["checks"].append("all 41 independent owner query expectations retain visible ordered text attribution and source order")

            def bom_status():
                query.fill("\ufeff")
                observed = page.locator("[data-filter-results]").text_content()
                assert observed == "2 matching records", observed
                # The unversioned opaque row retains its earlier host-trim
                # semantics: an empty legacy query still admits that row.
                assert rows.nth(7).is_visible()
                assert page.evaluate("new URL(location.href).searchParams.get('q')") == "\ufeff"
                page.reload(wait_until="networkidle")
                assert query.input_value() == "\ufeff"
                assert rows.nth(6).is_visible()
                assert page.locator("[data-filter-results]").text_content() == "2 matching records"

            check("owner-significant BOM survives URL reload and reports active filtering", bom_status)

            def bom_no_result():
                # BOM is significant even when the supplied record set lacks it.
                page.evaluate("[...document.querySelectorAll('article[data-search-record]')].slice(6).forEach(node=>node.remove())")
                query.fill("\ufeff")
                assert page.locator("[data-filter-results]").text_content() == "0 matching records"
                assert page.locator("[data-no-results]").is_visible()
                page.reload(wait_until="networkidle")

            check("significant-query zero results expose the existing no-result status", bom_no_result)

            def resume_and_history():
                query.fill("\ufeff")
                stored = page.evaluate("JSON.parse(localStorage.getItem('egohygiene.repository-intelligence.resume.v1:example/repository'))")
                assert stored["q"] == "\ufeff", stored
                href = page.locator('nav[data-preserve-context-links] a').filter(has_text="Now").first.get_attribute("href")
                page.goto(href, wait_until="networkidle")
                resume = page.locator("[data-resume-link]")
                assert resume.is_visible()
                assert page.evaluate("new URL(document.querySelector('[data-resume-link]').href).searchParams.get('q')") == "\ufeff"
                page.go_back(wait_until="networkidle")
                assert query.input_value() == "\ufeff"
                assert page.evaluate("new URL(location.href).searchParams.get('q')") == "\ufeff"
                page.go_forward(wait_until="networkidle")
                assert page.evaluate("new URL(location.href).searchParams.get('q')") == "\ufeff"
                page.goto(target, wait_until="networkidle")

            check("raw owner query survives resume and cross-route back/forward navigation", resume_and_history)

            def invalid_query():
                page.goto(target, wait_until="networkidle")
                error_count = len(report["page_errors"])
                page.evaluate("""() => {const input=document.querySelector('[data-filter-query]');
                    input.value=String.fromCharCode(0xd800); input.dispatchEvent(new Event('input',{bubbles:true}));} """)
                assert len(report["page_errors"]) == error_count, report["page_errors"][error_count:]
                assert page.locator("[data-search-contract-error]").is_visible()
                assert page.locator("[data-filter-results]").text_content() == "Search unavailable for this query"
                assert not page.locator("[data-no-results]").is_visible()
                assert rows.locator(":visible").count() == 0
                query.fill("")
                assert not page.locator("[data-search-contract-error]").is_visible()
                assert rows.nth(0).is_visible()

            check("malformed Unicode query fails closed without aborting the page and recovers on clear", invalid_query)

            def line_break_query():
                raw = "a\tb\nc"
                # The input cannot display LF, so matching must retain the raw
                # URL value until an actual edit rather than use sanitized text.
                page.goto(target + "?q=a%09b%0Ac", wait_until="networkidle")
                expected = page.evaluate("q => EgoHygieneSearchFieldsV1.matchRecord(JSON.parse(document.querySelectorAll('article[data-search-record]')[4].dataset.searchRecord), q)", raw)
                assert expected == {"matched": True, "attribution_status": "available", "matched_fields": ["title"]}
                assert page.evaluate("new URL(location.href).searchParams.get('q')") == raw
                assert query.input_value() == "a\tb↵c"
                assert page.locator("[data-search-contract-error]").is_visible()
                assert "exact text is used" in page.locator("[data-search-contract-error]").text_content()
                assert page.locator("[data-filter-results]").text_content() == "1 matching records"
                assert not page.locator("[data-no-results]").is_visible()
                assert page.locator("article[data-search-record]:visible").count() == 1
                assert rows.nth(4).locator("[data-search-attribution]").text_content() == "Matched fields: Title."
                stored = page.evaluate("JSON.parse(localStorage.getItem('egohygiene.repository-intelligence.resume.v1:example/repository'))")
                assert stored["q"] == raw
                page.locator('[data-filter-extra="freshness"]').select_option("current")
                assert page.evaluate("new URL(location.href).searchParams.get('q')") == raw
                assert rows.nth(4).is_visible()
                page.reload(wait_until="networkidle")
                assert rows.nth(4).is_visible()
                assert page.locator("[data-filter-results]").text_content() == "1 matching records"
                page.locator("[data-filter-reset]").click()
                assert not page.locator("[data-search-contract-error]").is_visible()
                assert rows.nth(4).is_visible()
                assert page.evaluate("new URL(location.href).searchParams.get('q')") is None
                page.goto(target + "?q=a%0Db", wait_until="networkidle")
                assert query.input_value() == "a␍b"
                assert page.locator("[data-search-contract-error]").is_visible()
                query.fill("review")
                assert not page.locator("[data-search-contract-error]").is_visible()
                assert rows.nth(0).is_visible()

            check("valid line-break URL queries match exact owner text through reload and facets until edit or clear", line_break_query)

            def legacy_control_character():
                page.goto(target + "legacy-cr.html?q=a%0Db", wait_until="networkidle")
                assert rows.nth(7).is_visible()
                assert rows.nth(7).locator("[data-search-attribution]").text_content() == "Matched normalized text; field attribution unavailable in this snapshot."
                assert page.locator("[data-filter-results]").text_content() == "1 matching records"
                page.goto(target, wait_until="networkidle")

            check("legacy opaque matching uses exact decoded aggregate rather than HTML-normalized attribute bytes", legacy_control_character)

            def incompatible_record():
                page.goto(target + "incompatible.html", wait_until="networkidle")
                query.fill("review")
                assert not rows.nth(0).is_visible()
                assert page.locator("[data-search-contract-error]").is_visible()
                query.fill("")
                assert rows.nth(0).is_visible()
                assert "incompatible" in rows.nth(0).locator("[data-search-attribution]").text_content()
                page.goto(target, wait_until="networkidle")

            check("incompatible field metadata denies filtering while retaining static evidence", incompatible_record)

            def filters_and_sources():
                page.goto(target + "?q=active&entity=fixture-context&date=2026-08-25", wait_until="networkidle")
                assert page.locator("[data-filter-query]").input_value() == "active"
                page.locator("[data-filter-state]").select_option("active")
                page.locator("[data-filter-kind]").select_option("roadmap_step")
                page.locator('[data-filter-extra="freshness"]').select_option("current")
                first = rows.nth(0)
                assert first.is_visible()
                assert first.locator("[data-search-attribution]").text_content() == "Matched fields: State."
                assert "authoritative" in first.text_content().lower()
                assert "freshness" in first.text_content().lower()
                assert first.locator('a[href="https://github.com/example/repository/issues/1"]').count() == 1
                href = page.locator('nav[data-preserve-context-links] a').filter(has_text="Roadmap").first.get_attribute("href")
                page.goto(href, wait_until="networkidle")
                params = page.evaluate("Object.fromEntries(new URL(location.href).searchParams)")
                for name, value in {"q": "active", "state": "active", "kind": "roadmap_step", "freshness": "current", "entity": "fixture-context", "date": "2026-08-25"}.items():
                    assert params[name] == value, params
                page.go_back(wait_until="networkidle")
                assert first.is_visible()
                page.locator("[data-filter-reset]").click()
                assert rows.evaluate_all("nodes => nodes.every(node => !node.hidden)")

            check("existing state/kind/freshness facets and canonical/entity/time context remain compatible", filters_and_sources)

            def accessibility_and_layout():
                page.goto(target, wait_until="networkidle")
                assert page.get_by_role("searchbox").get_attribute("aria-label") or page.get_by_role("searchbox").evaluate("node => node.labels.length")
                query.focus()
                assert query.evaluate("node => node===document.activeElement")
                page.keyboard.type("Review")
                assert rows.nth(0).is_visible()
                assert "Matched fields: Title." in rows.nth(0).text_content()
                page.keyboard.press("Escape")
                assert query.input_value() == ""
                assert page.locator('[data-filter-results][aria-live="polite"]').count() == 1
                for width, height in ((1440, 1000), (768, 1024), (390, 844)):
                    page.set_viewport_size({"width": width, "height": height})
                    dimensions = page.evaluate("({viewport:innerWidth,document:document.documentElement.scrollWidth})")
                    report["layouts"].append(dimensions)
                    assert dimensions["document"] <= dimensions["viewport"] + 1, dimensions
                assert page.locator("article script, article iframe, article img[onerror]").count() == 0
                assert page.locator('article a[href^="javascript:"]').count() == 0
                page.screenshot(path=str(output / "search-mobile.png"), full_page=True)

            check("labelled keyboard controls, live status, textual labels and three responsive layouts", accessibility_and_layout)

            no_js = browser.new_context(java_script_enabled=False, viewport={"width": 390, "height": 844})
            static = no_js.new_page()
            static.goto(target + "?q=absent", wait_until="networkidle")
            def no_script():
                assert static.locator("article[data-search-record]").count() == 8
                assert static.locator("article[data-search-record]").evaluate_all("nodes => nodes.every(node => !node.hidden)")
                # Playwright's text engine deliberately excludes noscript;
                # inspect the real disabled-script DOM with a CSS locator.
                notice = static.locator("noscript p")
                assert notice.is_visible()
                assert "Query-specific matched-field details require JavaScript." in notice.text_content()
                assert static.locator('a[href^="https://github.com/example/repository/issues/"]').count() == 8

            check("no-JavaScript output retains every source record and explicit enhancement notice", no_script)
            no_js.close()
            browser.close()
    finally:
        server.shutdown()
        server.server_close()
    report["source_sha256"] = {
        "assets/site.js": hashlib.sha256((output / "intelligence/site.js").read_bytes()).hexdigest(),
        "assets/site.css": hashlib.sha256((output / "intelligence/site.css").read_bytes()).hexdigest(),
        "scripts/render_repository_intelligence_search.py": renderer_sha256,
    }
    report["script_override"] = site_script is not None
    report["fixture_html_sha256"] = hashlib.sha256(static_html.encode()).hexdigest()
    report["status"] = "passed" if not any(report[name] for name in ("failures", "page_errors", "console_errors", "unexpected_requests")) else "failed"
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--keep-going", action="store_true", help="retain all diagnostic assertions for an unchanged-source control")
    parser.add_argument("--site-script", type=Path, help="exact historical production script for a before-fix control")
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=False)
    report = run(args.output, keep_going=args.keep_going, site_script=args.site_script)
    (args.output / "result.json").write_text(json.dumps(report, indent=2, ensure_ascii=True) + "\n")
    print(json.dumps(report, indent=2, ensure_ascii=True))
    return 0 if report["status"] == "passed" else 1


if __name__ == "__main__":
    raise SystemExit(main())
