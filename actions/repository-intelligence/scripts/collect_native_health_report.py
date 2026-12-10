#!/usr/bin/env python3
# Copyright 2026 Ego Hygiene
# SPDX-License-Identifier: MIT

"""Bind canonical EgoLint reports to the existing, independently faceted Health model.

This read-only adapter consumes an independently reviewed selection. It neither
executes a report producer nor authenticates a hosted run from report assertions.
Import and retained-result validation use only the standard library; canonical
raw-report schema validation imports jsonschema only on the observed read path.
"""

from __future__ import annotations

from collections import Counter
from datetime import UTC, datetime, timedelta
import hashlib
import json
from pathlib import Path
import re
import types

ROOT = Path(__file__).resolve().parents[1]
LOCK_PATH = ROOT / "contracts/native-health-report.v1.lock.json"
SCHEMA = "egohygiene.relay.native-health-admission/v1"
SELECTION_SCHEMA = "egohygiene.relay.native-health-selection/v1"
SHA = re.compile(r"[a-f0-9]{40}")
HASH = re.compile(r"[a-f0-9]{64}")
CAPTURE_STATES = {"observed", "missing", "unavailable", "failed", "cancelled", "skipped"}
TOOL_STATES = {"selected", "not_applicable", "disabled_by_profile", "disabled_by_configuration",
               "missing_from_image", "configuration_error", "passed", "passed_with_warnings",
               "failed_findings", "execution_error", "timed_out"}
EXECUTED = {"passed", "passed_with_warnings", "failed_findings", "execution_error", "timed_out"}
SEVERITIES = {"info", "warning", "error", "critical"}
MODES = {"manual", "observe", "ratchet", "enforce"}
INVOCATIONS = {"local", "workflow_dispatch", "pull_request", "push", "schedule", "release", "automatic"}
BASELINES = {"not_used", "valid", "expired", "incompatible", "unavailable"}
RETAINED_KEYS = {"status", "capture_state", "producer_revision", "report_sha256", "policy_sha256",
                 "executable_sha256", "generated_at", "expires_at", "maximum_age_seconds", "freshness",
                 "native_status", "completeness", "execution_skipped", "adoption_mode", "invocation",
                 "baseline_status", "effective_exit_code", "egolint_exit_code", "profile", "tool_count",
                 "finding_count", "suppression_count", "suppressed_findings", "tool_states", "severities"}
RESULT_KEYS = {"schema", "status", "publication", "repository", "represented_commit", "source_tree",
               "observed_at", "admission", "sources", "checks", "coverage", "retained", "diagnostics"}
MESSAGES = {
    "PUBLIC_SCOPE": "Select an explicitly admitted public repository before inspecting native report evidence.",
    "MISSING": "Supply the selected source-bound native report; absent evidence is not a passing check.",
    "UNAVAILABLE": "Retain the unavailable native capture state without substituting another report.",
    "FAILED": "Retain the failed native capture state and its separately preserved producer evidence.",
    "CANCELLED": "Retain cancellation; a cancelled capture cannot establish current native findings.",
    "SKIPPED": "Retain the skipped capture state; skipping does not establish clean findings.",
    "SELECTION": "Use a closed independently reviewed native report selection and matching capture state.",
    "PIN": "Use the exact selected canonical report schema and native producer revision.",
    "REPORT": "Recapture a canonical native report with internally consistent bounded counts and adoption metadata.",
    "BINDING": "Supply the exact selected original report bytes; never assign current provenance to old input.",
    "SOURCE": "Recapture the exact represented commit and tree with an explicit clean source binding.",
    "DIRTY": "Capture clean committed source; dirty findings cannot be relabeled as the represented tree.",
    "POLICY": "Select the original effective policy digest independently from the native report.",
    "EXECUTABLE": "Qualify the actual producing executable and retain its matching original digest.",
    "FUTURE": "Use the report's original generation time at or before the selected observation boundary.",
    "STALE": "Refresh expired evidence without rewriting its original source or generation time.",
    "INCOMPLETE": "Preserve partial or unobserved native execution and findings coverage.",
    "RUNTIME": "Use the existing pinned report-schema validator; no report code is executed by this adapter.",
}


class NativeHealthError(ValueError):
    """A closed error code without paths, producer strings, or finding prose."""


def require(condition, code="REPORT"):
    if not condition:
        raise NativeHealthError(code)


def encoded(value):
    return (json.dumps(value, sort_keys=True, indent=2, ensure_ascii=False, allow_nan=False) + "\n").encode()


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def _pairs(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result)
        result[key] = value
    return result


def document(raw):
    value = json.loads(raw, object_pairs_hook=_pairs, parse_constant=lambda _: require(False))
    require(isinstance(value, dict))
    return value


def read(path, maximum):
    path = Path(path).absolute()
    require(".." not in path.parts and not any(p.is_symlink() for p in (path, *path.parents)))
    require(path.is_file() and 0 < path.stat().st_size <= maximum)
    with path.open("rb") as handle:
        raw = handle.read(maximum + 1)
    require(0 < len(raw) <= maximum)
    return raw


def _pin():
    lock = document(read(LOCK_PATH, 65536))
    require(lock.get("schema") == "egohygiene.relay.native-health-report-lock/v1", "PIN")
    return lock


def _catalog():
    """Use the existing explicit public30 capsule; do not change its old defaults."""
    lock = _pin()
    module_path = ROOT / "scripts/public_catalog_admission.py"
    raw = read(module_path, 65536)
    require(digest(raw) == lock["public_admission_module_sha256"], "PIN")
    pin_path = ROOT / "contracts/public-fleet-catalog-admission.v1.lock.json"
    require(digest(read(pin_path, 65536)) == lock["public_catalog_lock_sha256"], "PIN")
    module = types.ModuleType("relay_native_health_public_catalog")
    module.__file__ = str(module_path)
    # Execute only the hash-verified Relay adapter bytes, bypassing mutable pyc.
    exec(compile(raw, str(module_path), "exec"), module.__dict__)
    module.LOCK_PATH = pin_path
    module.PUBLIC_ARTIFACT = ROOT / "contracts/public-repositories.hygiene-eaee94c.json"
    return module


def _public_admission(repository):
    require(type(repository) is str, "PUBLIC_SCOPE")
    owner = _catalog()
    public = owner.public_document()
    rows = [row for row in public["repositories"]
            if row.get("visibility") == "public" and row.get("full_name") == repository]
    require(len(rows) == 1, "PUBLIC_SCOPE")
    # Membership and row equality are authenticated by the existing exact owner
    # capsule before hashing selected rows or touching any report selection.
    owner.validate_rows(rows)
    pin = owner.lock()
    metadata = {"schema": owner.SCHEMA, "owner": pin["owner"], "revision": pin["revision"],
                "artifact_path": pin["artifact_path"], "artifact_sha256": pin["files"][pin["artifact_path"]],
                "schema_sha256": pin["files"][pin["schema_path"]],
                "helper_sha256": pin["files"][pin["helper_path"]], "observed_at": public["observed_at"],
                "selected_sha256": owner.digest(owner.encoded(rows))}
    owner.validate_selection(rows, metadata)
    return metadata


def public_repository(repository):
    """Check supported public membership before the caller reads selection bytes."""
    try:
        _public_admission(repository)
        return True
    except (NativeHealthError, OSError, ValueError, KeyError, TypeError, RecursionError):
        return False


def utc(value):
    require(type(value) is str and re.fullmatch(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z", value), "SELECTION")
    return datetime.strptime(value, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=UTC)


def _integer(value, maximum=16384):
    return type(value) is int and 0 <= value <= maximum


def _diagnostic(code):
    return {"code": "NATIVE_HEALTH_" + code, "owner": "relay", "remediation": MESSAGES[code]}


def _claim(collection="unavailable", freshness="unknown", reason="provider_unavailable", observed_at=None):
    return {"collection": collection, "freshness": freshness, "reason": reason, "observed_at": observed_at}


def _denied():
    return {"schema": SCHEMA, "status": "denied", "publication": "denied", "repository": None,
            "represented_commit": None, "source_tree": None, "observed_at": None, "admission": None,
            "sources": [], "checks": [], "coverage": _claim(), "retained": None,
            "diagnostics": [_diagnostic("PUBLIC_SCOPE")]}


def _blank(capture_state, producer, maximum_age):
    result = dict.fromkeys(RETAINED_KEYS)
    result.update(status=capture_state, capture_state=capture_state, producer_revision=producer,
                  maximum_age_seconds=maximum_age, tool_states={}, severities={})
    return result


def _context(repository, commit, tree, observed):
    require(type(commit) is str and SHA.fullmatch(commit)
            and type(tree) is str and SHA.fullmatch(tree), "SELECTION")
    utc(observed)
    return {"repository": repository, "represented_commit": commit, "source_tree": tree, "observed_at": observed}


def _facts(context, retained):
    """Derive public records only from the finite allowlisted retained fields."""
    generated, expiry = retained["generated_at"], retained["expires_at"]
    repository, revision = context["repository"], context["represented_commit"]
    url = f"https://github.com/{repository}/commit/{revision}"
    source = {"id": "source:health-egolint-native", "kind": "check_provider", "url": url,
              "repository": repository, "revision": revision, "observed_at": generated,
              "visibility": "public", "assertion": "authoritative", "freshness": retained["freshness"]}
    executed = sum(count for state, count in retained["tool_states"].items() if state in EXECUTED)
    execution = ("skipped" if retained["execution_skipped"] else "failure"
                 if retained["native_status"] == "execution_error" else "success" if executed else "unknown")
    findings = ("unknown" if execution in {"skipped", "unknown", "failure"}
                or retained["completeness"] != "normalized" else "findings"
                if retained["finding_count"] or retained["native_status"] == "findings" else "clear")
    common = {"producer": "egolint-native", "generated_at": generated, "expires_at": expiry}
    facets = [
        ("execution", execution, {"status": "completed", "conclusion": execution,
          "native_status": retained["native_status"], "completeness": retained["completeness"],
          "execution_skipped": retained["execution_skipped"], "adoption_mode": retained["adoption_mode"],
          "invocation": retained["invocation"], "baseline_status": retained["baseline_status"],
          "effective_exit_code": retained["effective_exit_code"], "egolint_exit_code": retained["egolint_exit_code"],
          "tool_states": retained["tool_states"], "profile": retained["profile"]}),
        ("findings", findings, {"status": "completed", "conclusion": "success" if findings == "clear"
          else "neutral" if findings == "findings" else "unknown", "total": retained["finding_count"],
          "suppressed": retained["suppressed_findings"], "severity_counts": retained["severities"]}),
    ]
    checks = []
    for facet, state, attributes in facets:
        key = "report-egolint-native-" + facet
        title = "EgoLint native: " + ("producer execution" if facet == "execution" else "policy findings")
        checks.append({"id": f"ri:{repository}:check:{key}", "kind": "check", "repository": repository,
                       "key": key, "title": title, "canonical_url": url, "visibility": "public",
                       "state": {"value": state, "assertion": "authoritative"},
                       "freshness": retained["freshness"], "provenance": [source["id"]],
                       "attributes": {**common, "name": title, "facet": facet, **attributes}, "extensions": {}})
    incomplete = retained["completeness"] != "normalized" or execution != "success"
    claim = _claim("partial", retained["freshness"], "incomplete" if incomplete else "filtered", generated)
    codes = (["STALE"] if retained["freshness"] == "stale" else []) + (["INCOMPLETE"] if incomplete else [])
    return [source], checks, claim, [_diagnostic(code) for code in codes]


def _result(context, admission, retained, *, rejection=None):
    if retained["status"] == "admitted":
        sources, checks, coverage, diagnostics = _facts(context, retained)
        status = "partial"  # One selected producer never proves total Health inventory.
    else:
        sources, checks = [], []
        failed = retained["status"] in {"failed", "cancelled", "rejected"}
        coverage = _claim("failed" if failed else "unavailable", reason="collection_failed" if failed else "provider_unavailable")
        status = "failed" if failed else "unavailable"
        diagnostics = [_diagnostic(rejection or {"missing": "MISSING", "unavailable": "UNAVAILABLE",
                                  "failed": "FAILED", "cancelled": "CANCELLED", "skipped": "SKIPPED"}[retained["status"]])]
    return {"schema": SCHEMA, "status": status, "publication": "denied", **context, "admission": admission,
            "sources": sources, "checks": checks, "coverage": coverage, "retained": retained,
            "diagnostics": diagnostics}


def _report(raw, context, selection, lock):
    require(digest(raw) == selection["expected_report_sha256"], "BINDING")
    report = document(raw)
    schema_raw = read(ROOT / lock["schema_local_path"], 65536)
    require(digest(schema_raw) == lock["producer"]["schema_sha256"], "PIN")
    try:
        import jsonschema
    except ImportError:
        raise NativeHealthError("RUNTIME") from None
    require(jsonschema.Draft202012Validator(document(schema_raw)).is_valid(report))
    require(report["operation"] in lock["supported_operations"])
    source = report.get("source")
    require(isinstance(source, dict) and source.get("commit") == context["represented_commit"]
            and source.get("tree") == context["source_tree"], "SOURCE")
    require(source.get("dirty") is False, "DIRTY")
    require(report.get("policy_sha256") == selection["expected_policy_sha256"], "POLICY")
    decision = report.get("enforcement")
    require(isinstance(decision, dict), "EXECUTABLE")
    require(decision.get("executable_sha256") == selection["expected_executable_sha256"], "EXECUTABLE")
    require(decision["effective_exit_code"] == report["egolint_exit_code"]
            and _integer(report["egolint_exit_code"], 3))
    maximum = lock["maximum_records"]
    for key, summary in (("findings", "normalized_findings"), ("tool_results", "normalized_tool_results"),
                         ("suppressions", "normalized_suppressions")):
        require(len(report[key]) <= maximum and report["summary"][summary] == len(report[key]))
    if decision["execution_skipped"]:
        require(decision["mode"] == "manual" and decision["invocation"] not in {"local", "workflow_dispatch"}
                and not report["findings"] and not report["tool_results"] and report["egolint_exit_code"] == 0)
    if report["status"] == "execution_error":
        require(not decision["execution_skipped"] and report["egolint_exit_code"] == 3)
    elif not decision["execution_skipped"] and decision["mode"] == "observe":
        require(report["egolint_exit_code"] == 0)
    elif not decision["execution_skipped"] and decision["mode"] in {"manual", "enforce"}:
        require(report["egolint_exit_code"] == (1 if report["status"] == "findings" else 0))
    generated = datetime.fromtimestamp(report["generated_at_unix"], UTC)
    require(generated <= utc(context["observed_at"]), "FUTURE")
    expiry = generated + timedelta(seconds=selection["maximum_age_seconds"])
    def stamp(value):
        return value.strftime("%Y-%m-%dT%H:%M:%SZ")
    return {"status": "admitted", "capture_state": "observed", "producer_revision": selection["producer_revision"],
            "report_sha256": digest(raw), "policy_sha256": report["policy_sha256"],
            "executable_sha256": decision["executable_sha256"], "generated_at": stamp(generated),
            "expires_at": stamp(expiry), "maximum_age_seconds": selection["maximum_age_seconds"],
            "freshness": "stale" if utc(context["observed_at"]) >= expiry else "current",
            "native_status": report["status"], "completeness": report["completeness"],
            "execution_skipped": decision["execution_skipped"], "adoption_mode": decision["mode"],
            "invocation": decision["invocation"], "baseline_status": decision["baseline_status"],
            "effective_exit_code": decision["effective_exit_code"], "egolint_exit_code": report["egolint_exit_code"],
            "profile": report["profile"]["name"], "tool_count": len(report["tool_results"]),
            "finding_count": len(report["findings"]), "suppression_count": len(report["suppressions"]),
            "suppressed_findings": sum(item.get("suppressed_by") is not None for item in report["findings"]),
            "tool_states": dict(sorted(Counter(item["status"] for item in report["tool_results"]).items())),
            "severities": dict(sorted(Counter(item["severity"] for item in report["findings"]).items()))}


def admit_native_report(repository, source_commit, source_tree, observed_at, report_path, *,
                        expected_report_sha256, expected_policy_sha256, expected_executable_sha256,
                        producer_revision, capture_state="observed", maximum_age_seconds=86400):
    """Admit one selected report after public membership; do not execute input code.

    The source-build caller independently authenticates the Git commit/tree and
    actual capture/producer/executable before supplying the trusted selection.
    A report's own source or executable claim cannot supply these expected values.
    """
    if not public_repository(repository):
        return _denied()
    context = _context(repository, source_commit, source_tree, observed_at)
    admission, lock = _public_admission(repository), _pin()
    require(capture_state in CAPTURE_STATES and _integer(maximum_age_seconds, 2678400)
            and maximum_age_seconds >= 1, "SELECTION")
    retained = _blank(capture_state, lock["producer"]["revision"], maximum_age_seconds)
    try:
        require(producer_revision == lock["producer"]["revision"], "PIN")
        selected_hashes = (expected_report_sha256, expected_policy_sha256, expected_executable_sha256)
        if capture_state != "observed":
            require(report_path is None and all(value is None for value in selected_hashes), "SELECTION")
            return _result(context, admission, retained)
        if report_path is None:
            retained["status"] = "missing"
            return _result(context, admission, retained)
        require(all(type(value) is str and HASH.fullmatch(value) for value in selected_hashes), "SELECTION")
        raw = read(report_path, lock["maximum_report_bytes"])
        selected = {"expected_report_sha256": expected_report_sha256,
                    "expected_policy_sha256": expected_policy_sha256,
                    "expected_executable_sha256": expected_executable_sha256,
                    "producer_revision": producer_revision, "maximum_age_seconds": maximum_age_seconds}
        retained = _report(raw, context, selected, lock)
        return _result(context, admission, retained)
    except (NativeHealthError, OSError, ValueError, TypeError, KeyError, OverflowError, RecursionError):
        import sys
        error = sys.exception()
        code = str(error) if isinstance(error, NativeHealthError) and str(error) in MESSAGES else "REPORT"
        retained["status"] = "rejected"
        return _result(context, admission, retained, rejection=code)


def _validate_result(result, repository, commit, source_tree, observed_at):
    require(isinstance(result, dict) and set(result) == RESULT_KEYS)
    if not public_repository(repository):
        require(result == _denied())
        return result
    context = _context(repository, commit, source_tree, observed_at)
    require(all(result[key] == value for key, value in context.items()))
    require(result["schema"] == SCHEMA and result["publication"] == "denied")
    admission, lock = _public_admission(repository), _pin()
    require(result["admission"] == admission)
    retained = result["retained"]
    require(isinstance(retained, dict) and set(retained) == RETAINED_KEYS)
    require(retained["capture_state"] in CAPTURE_STATES
            and retained["producer_revision"] == lock["producer"]["revision"]
            and _integer(retained["maximum_age_seconds"], 2678400) and retained["maximum_age_seconds"] >= 1)
    if retained["status"] == "admitted":
        require(retained["capture_state"] == "observed")
        for key in ("report_sha256", "policy_sha256", "executable_sha256"):
            require(type(retained[key]) is str and HASH.fullmatch(retained[key]))
        generated, expiry = utc(retained["generated_at"]), utc(retained["expires_at"])
        require(generated <= utc(observed_at) and expiry == generated + timedelta(seconds=retained["maximum_age_seconds"]))
        require(retained["freshness"] == ("stale" if utc(observed_at) >= expiry else "current"))
        require(retained["native_status"] in {"clean", "findings", "execution_error"}
                and retained["completeness"] in {"adapter_exit_only", "partial", "normalized"}
                and type(retained["execution_skipped"]) is bool and retained["adoption_mode"] in MODES
                and retained["invocation"] in INVOCATIONS and retained["baseline_status"] in BASELINES
                and retained["profile"] in {"fast", "holistic", "security", "dependency-debt"}
                and _integer(retained["effective_exit_code"], 3)
                and _integer(retained["egolint_exit_code"], 3)
                and retained["effective_exit_code"] == retained["egolint_exit_code"])
        for key in ("finding_count", "tool_count", "suppression_count", "suppressed_findings"):
            require(_integer(retained[key], lock["maximum_records"]))
        require(retained["suppressed_findings"] <= retained["finding_count"])
        for key, states, count in (("tool_states", TOOL_STATES, "tool_count"), ("severities", SEVERITIES, "finding_count")):
            value = retained[key]
            require(isinstance(value, dict) and set(value) <= states
                    and all(_integer(number, lock["maximum_records"]) for number in value.values())
                    and sum(value.values()) == retained[count])
        if retained["execution_skipped"]:
            require(retained["adoption_mode"] == "manual" and retained["invocation"] not in {"local", "workflow_dispatch"}
                    and retained["tool_count"] == retained["finding_count"] == 0
                    and retained["effective_exit_code"] == 0)
        if retained["native_status"] == "execution_error":
            require(not retained["execution_skipped"] and retained["effective_exit_code"] == 3)
        elif not retained["execution_skipped"] and retained["adoption_mode"] == "observe":
            require(retained["effective_exit_code"] == 0)
        elif not retained["execution_skipped"] and retained["adoption_mode"] in {"manual", "enforce"}:
            require(retained["effective_exit_code"] == (1 if retained["native_status"] == "findings" else 0))
        expected = _result(context, admission, retained)
    else:
        require(retained["status"] in {"missing", "unavailable", "failed", "cancelled", "skipped", "rejected"})
        empty = _blank(retained["capture_state"], retained["producer_revision"], retained["maximum_age_seconds"])
        empty["status"] = retained["status"]
        require(retained == empty)
        if retained["status"] == "rejected":
            require(isinstance(result["diagnostics"], list) and len(result["diagnostics"]) == 1)
            code = result["diagnostics"][0].get("code", "").removeprefix("NATIVE_HEALTH_")
            require(code in MESSAGES)
            expected = _result(context, admission, retained, rejection=code)
        else:
            require(retained["status"] == retained["capture_state"]
                    or retained["capture_state"] == "observed" and retained["status"] == "missing")
            expected = _result(context, admission, retained)
    # JSON identity, not Python's True == 1 or 1.0 == 1 equivalence.
    require(encoded(result) == encoded(expected))
    return result


def validate_result(result, repository, commit, source_tree, observed_at):
    """Authenticate and recompute the closed receipt without third-party imports.

    This checks the selected public identity, receipt shape and its finite
    projection. Authenticating the original raw capture remains the collecting
    producer/source-build boundary; no hosted execution is inferred here.
    """
    try:
        return _validate_result(result, repository, commit, source_tree, observed_at)
    except (NativeHealthError, OSError, ValueError, TypeError, KeyError,
            OverflowError, RecursionError, AttributeError):
        raise NativeHealthError("REPORT") from None
