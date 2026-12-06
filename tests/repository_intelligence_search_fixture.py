# Copyright 2026 Ego Hygiene
# SPDX-License-Identifier: MIT

"""Public synthetic Search fixtures from independently authored owner vectors."""

from copy import deepcopy
import hashlib
from html.parser import HTMLParser
import json
from pathlib import Path

from test_repository_intelligence_search import SOURCE_COMMIT, load_module, ACTION_ROOT

FIXTURE = Path(__file__).parent / "fixtures/repository-intelligence-search/search-fields.v1.json"
OWNER_COMMIT = "485c12bc8d0f829b9bdbe7ca2bab194476876faa"
FIXTURE_SHA256 = "b9eda6a63ca4f3f154894903fe81cab8e7189e2a23a6710d89f0ecad70b3d393"
search = load_module("qualified_relay_search", ACTION_ROOT / "scripts/render_repository_intelligence_search.py")


def vectors():
    data = FIXTURE.read_bytes()
    if hashlib.sha256(data).hexdigest() != FIXTURE_SHA256:
        raise ValueError("Search qualification vectors differ from their immutable owner source")
    return json.loads(data)


def records():
    """Add renderer envelope facts without changing any owner match input."""
    return [dict(deepcopy(case["record"]), id=f"ri:example/repository:search-fixture:{index}",
                 assertion="authoritative", confidence="authoritative", visibility="public",
                 freshness=("current" if index % 2 == 0 else "unknown"),
                 canonical_url=f"https://github.com/example/repository/issues/{index + 1}")
            for index, case in enumerate(vectors()["cases"])]


def snapshot():
    original = json.loads((Path(__file__).parent / "fixtures/repository-intelligence-site/snapshot.json").read_bytes())
    original["views"]["search"] = {"records": records()}
    return original


class RenderedRecords(HTMLParser):
    """Parse actual HTML attributes; entity-escaping alone is not a DOM proof."""
    def __init__(self):
        super().__init__()
        self.records = []
        self.sources = []

    def handle_starttag(self, tag, attrs):
        attributes = dict(attrs)
        if tag == "article" and "data-search-record" in attributes:
            self.records.append((attributes, json.loads(attributes["data-search-record"])))
        if tag == "a" and attributes.get("href"):
            self.sources.append(attributes["href"])
