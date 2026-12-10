#!/usr/bin/env python3
# Copyright 2026 Ego Hygiene
# SPDX-License-Identifier: MIT

"""Bind an explicitly selected native report to the existing source composer."""

from __future__ import annotations

import hashlib
import importlib.util
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
SELECTION = "egohygiene.relay.native-health-selection/v1"
SCHEMA = "egohygiene.relay.native-health-build/v1"
HASH = re.compile(r"[0-9a-f]{64}")
SHA = re.compile(r"[0-9a-f]{40}")
STATES = {"observed", "missing", "unavailable", "failed", "cancelled", "skipped"}


def require(value):
    if not value:
        raise ValueError("Native Health source selection is incompatible")


def module(name, filename):
    spec = importlib.util.spec_from_file_location(name, Path(__file__).with_name(filename))
    result = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(result)
    return result


def encoded(value):
    return (json.dumps(value, indent=2, sort_keys=True, ensure_ascii=False, allow_nan=False) + "\n").encode()


def digest(content):
    return hashlib.sha256(content).hexdigest()


def pairs(items):
    result = {}
    for key, value in items:
        require(key not in result)
        result[key] = value
    return result


def selection(args):
    adapter = module("relay_native_health_public_selection", "collect_native_health_report.py")
    # Establish public admission before selecting paths or hashing any capture.
    require(adapter.public_repository(args.repository))
    path = args.native_health_selection.absolute()
    require(not any(part.is_symlink() for part in (path, *path.parents))
        and path.is_file() and path.stat().st_size <= 16384)
    with path.open("rb") as handle:
        raw = handle.read(16385)
    require(len(raw) <= 16384)
    value = json.loads(raw, object_pairs_hook=pairs, parse_constant=lambda _value: require(False))
    require(isinstance(value, dict) and set(value) == {
        "schema", "repository", "source_commit", "source_tree", "producer_revision",
        "expected_report_sha256", "expected_policy_sha256", "expected_executable_sha256",
        "capture_state", "maximum_age_seconds"})
    require(value["schema"] == SELECTION and value["repository"] == args.repository
        and value["source_commit"] == args.source_commit
        and isinstance(value["source_tree"], str) and SHA.fullmatch(value["source_tree"])
        and isinstance(value["producer_revision"], str) and SHA.fullmatch(value["producer_revision"])
        and value["capture_state"] in STATES
        and type(value["maximum_age_seconds"]) is int and 1 <= value["maximum_age_seconds"] <= 2678400)
    observed = value["capture_state"] == "observed"
    require((args.native_health_report is not None) == observed)
    for field in ("expected_report_sha256", "expected_policy_sha256", "expected_executable_sha256"):
        require((isinstance(value[field], str) and HASH.fullmatch(value[field])) if observed else value[field] is None)
    return value, digest(raw)


def projection(result):
    # This is the existing alpha.2 Health graph shape. Keep receipt verification
    # stdlib-only; raw report schema validation belongs to the isolated adapter.
    repository, commit, observed = result["repository"], result["represented_commit"], result["observed_at"]
    url = "https://github.com/" + repository
    inventory = {"id": "source:health-inventory", "kind": "manual", "url": f"{url}/tree/{commit}",
        "repository": repository, "revision": commit, "observed_at": observed,
        "visibility": "public", "assertion": "authoritative", "freshness": "current"}
    root = {"id": f"ri:{repository}:repository:{repository}", "kind": "repository", "repository": repository,
        "key": repository, "title": repository, "canonical_url": url, "visibility": "public",
        "state": {"value": "unknown", "assertion": "unknown"}, "freshness": "unknown",
        "provenance": [inventory["id"]], "attributes": {}, "extensions": {}}
    coverage = {domain: {"collection": "uncollected", "freshness": "unknown", "reason": "not_requested", "observed_at": None}
        for domain in ("roadmap", "decisions", "git", "issues", "pull_requests", "checks", "releases", "deployments", "history")}
    coverage["checks"] = result["coverage"]
    return {"schema": "egohygiene.repository-intelligence/v1", "contract_version": "1.0.0-alpha.2",
        "projection_id": f"{repository}@{commit}", "repository": repository, "visibility": "public",
        "represented_commit": commit, "observed_at": observed,
        "generator": {"name": "egohygiene/relay:native-health-collector", "version": "0.1.0", "contract": "egohygiene.repository-intelligence/v1"},
        "sources": sorted([inventory, *result["sources"]], key=lambda item: item["id"]),
        "entities": sorted([root, *result["checks"]], key=lambda item: item["id"]),
        "relationships": [], "events": [], "redactions": [], "extensions": {}, "collection_coverage": coverage}


def collect(args, base):
    selected, selected_hash = selection(args)
    # The declared tree is checked independently of the producer report and
    # caller selection. No dirty worktree or provider head is relabelled.
    tree = base.git(args.repository_root, "rev-parse", args.source_commit + "^{tree}", limit=4096).decode().strip()
    require(tree == selected["source_tree"])
    adapter = module("relay_native_health_source", "collect_native_health_report.py")
    result = adapter.admit_native_report(args.repository, args.source_commit, tree,
        args.observed_at, args.native_health_report,
        **{key: selected[key] for key in ("expected_report_sha256", "expected_policy_sha256",
            "expected_executable_sha256", "producer_revision", "capture_state", "maximum_age_seconds")})
    adapter.validate_result(result, args.repository, args.source_commit, tree, args.observed_at)
    if result["retained"]["status"] == "rejected":
        args.source_diagnostic = result["diagnostics"][0]["code"]
        raise ValueError("native-health-source-validation")
    graph = projection(result)
    lock, runtime = base.runtime_files(args.runtime, lock_path=ROOT / "contracts/adr-collector.v1.lock.json")
    receipt = {"schema": SCHEMA, "kind": "native_health", "repository": args.repository,
        "source_commit": args.source_commit, "source_tree": tree, "observed_at": args.observed_at,
        "selection_sha256": selected_hash, "admission": result,
        "runtime": {"lock_sha256": runtime["lock_sha256"], "egolint_sha256": runtime["egolint_sha256"], "pins": lock},
        "coverage": graph["collection_coverage"], "projection_sha256": digest(encoded(graph))}
    validate(receipt, args.repository, args.source_commit, args.observed_at)
    return {"projection": graph, "receipt": receipt}


def validate(value, repository, source_commit, observed_at):
    require(isinstance(value, dict) and set(value) == {"schema", "kind", "repository", "source_commit",
        "source_tree", "observed_at", "selection_sha256", "admission", "runtime", "coverage", "projection_sha256"})
    require(value["schema"] == SCHEMA and value["kind"] == "native_health"
        and value["repository"] == repository and value["source_commit"] == source_commit
        and value["observed_at"] == observed_at and isinstance(value["source_tree"], str)
        and SHA.fullmatch(value["source_tree"]))
    adapter = module("relay_native_health_receipt", "collect_native_health_report.py")
    adapter.validate_result(value["admission"], repository, source_commit, value["source_tree"], observed_at)
    graph = projection(value["admission"])
    require(value["coverage"] == graph["collection_coverage"]
        and value["projection_sha256"] == digest(encoded(graph))
        and isinstance(value["selection_sha256"], str) and HASH.fullmatch(value["selection_sha256"]))
    raw = (ROOT / "contracts/adr-collector.v1.lock.json").read_bytes()
    runtime = value["runtime"]
    require(isinstance(runtime, dict) and set(runtime) == {"lock_sha256", "egolint_sha256", "pins"}
        and runtime["lock_sha256"] == digest(raw) and runtime["pins"] == json.loads(raw)
        and isinstance(runtime["egolint_sha256"], str) and HASH.fullmatch(runtime["egolint_sha256"]))
    return value
