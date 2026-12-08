#!/usr/bin/env python3
"""Qualify the existing fleet path against explicit retained public inputs.

This invokes the real pinned runtime. It does not acquire credentials, fetch a
provider, upload an artifact, dispatch a workflow or publish a site.
"""
import argparse
from copy import deepcopy
from datetime import timedelta
import hashlib
import importlib.util
import json
from pathlib import Path
import shutil
import tempfile
from types import SimpleNamespace

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("qualified_public_fleet", ROOT / "actions/repository-intelligence/scripts/assemble_public_fleet.py")
fleet = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fleet)


def qualify(args):
    original = fleet.base.load_json(args.plan.read_bytes())
    with tempfile.TemporaryDirectory(prefix="public-fleet-qualification-") as temporary:
        work = Path(temporary)
        artifacts = work / "inputs"
        shutil.copytree(args.artifact_root, artifacts)
        plan_file = work / "plan.json"
        records = []

        def run(plan, clock=args.observed_at, **overrides):
            plan_file.write_bytes(fleet.base.json_bytes(plan))
            settings = dict(runtime=args.runtime, catalog_root=args.catalog_root, artifact_root=artifacts,
                plan=plan_file, observed_at=clock, maximum_age_seconds=86400,
                maximum_last_known_age_seconds=2678400, maximum_catalog_age_days=31,
                catalog_profile="public-catalog-v1")
            settings.update(overrides)
            value = fleet.assemble(SimpleNamespace(**settings))
            assert fleet.validator(fleet.REVIEW_PATH).is_valid(value)
            return value

        baseline = run(original)
        assert baseline["fleet_snapshot_candidate"] is not None
        by_name = {row["repository"]: row for row in baseline["repositories"]}
        current = next(row for row in original["repositories"] if by_name[row["repository"]]["status"] == "current")
        assert any(row["status"] == "stale" for row in baseline["repositories"])
        assert any(row["status"] == "unavailable" for row in baseline["repositories"])
        assert baseline == run(original)
        records.append("actual-mixed-current-stale-unavailable-and-byte-repeat")

        hidden = deepcopy(original)
        hidden["repositories"] += [{"repository": "fixture-excluded/never-look-up", "candidate": {"path": "/private/negative-control", "sha256": {"invalid": True}}},
                                   {"repository": "egohygiene/not-admitted-fixture", "last_known": ["unvalidated"]}]
        assert run(hidden) == baseline
        records.append("excluded-inputs-do-not-change-public-bytes-or-diagnostics")

        def replace_current(choice):
            plan = deepcopy(original)
            next(row for row in plan["repositories"] if row["repository"] == current["repository"]).update(choice)
            return plan

        bad = deepcopy(current["candidate"])
        bad["sha256"] = "0" * 64
        isolated = run(replace_current({"candidate": bad}))
        assert next(row for row in isolated["repositories"] if row["repository"] == current["repository"])["status"] == "unavailable"
        assert isolated["fleet_snapshot_candidate"] is not None
        records.append("bad-checksum-isolated-with-other-native-evidence-retained")

        fallback = replace_current({"candidate": bad, "last_known": current["candidate"]})
        restored = run(fallback)
        restored_row = next(row for row in restored["repositories"] if row["repository"] == current["repository"])
        assert restored_row["status"] == "last_known" and restored_row["reason"] == "ARTIFACT"
        assert restored_row["represented_commit"] == current["represented_commit"]
        assert any(claim["freshness"] == "stale" for claim in restored_row["coverage"].values())
        records.append("failed-refresh-retains-explicit-baseline-as-stale-with-original-revision")

        later = (fleet.base.utc(args.observed_at) + timedelta(seconds=61)).strftime("%Y-%m-%dT%H:%M:%SZ")
        expired = run(fallback, later, maximum_age_seconds=1, maximum_last_known_age_seconds=60)
        assert next(row for row in expired["repositories"] if row["repository"] == current["repository"])["reason"] == "EXPIRED"
        records.append("explicit-simulated-age-boundary-refuses-expired-recovery")

        original_projection = fleet.base.load_json((artifacts / current["candidate"]["path"]).read_bytes())
        incompatible = {**original_projection, "contract_version": "unsupported-fixture"}
        incompatible_raw = fleet.base.json_bytes(incompatible)
        (artifacts / "incompatible.json").write_bytes(incompatible_raw)
        incompatible_choice = {**current["candidate"], "path": "incompatible.json", "sha256": hashlib.sha256(incompatible_raw).hexdigest()}
        incompatible_result = run(replace_current({"candidate": incompatible_choice}))
        assert next(row for row in incompatible_result["repositories"] if row["repository"] == current["repository"])["reason"] == "INCOMPATIBLE"
        assert incompatible_result["fleet_snapshot_candidate"] is not None
        records.append("unsupported-version-isolated-before-normalization")

        denied = []
        for marker in ("synthetic-private-negative-one", "synthetic-private-negative-two"):
            projection = deepcopy(original_projection)
            projection.update(visibility="private", secret=marker)
            raw = fleet.base.json_bytes(projection)
            (artifacts / "rejected.json").write_bytes(raw)
            choice = {**current["candidate"], "path": "rejected.json", "sha256": hashlib.sha256(raw).hexdigest()}
            value = run(replace_current({"candidate": choice}))
            row = next(row for row in value["repositories"] if row["repository"] == current["repository"])
            assert row["reason"] == "PUBLIC_BOUNDARY" and row["public_input_sha256"] is None
            assert marker not in fleet.base.json_bytes(value).decode()
            denied.append(value)
        assert denied[0] == denied[1]
        records.append("private-source-variants-have-identical-public-denial-without-rejected-hashes")

        other_root = work / "differently-named-checkout-artifacts"
        shutil.copytree(artifacts, other_root)
        assert run(original, artifact_root=other_root) == baseline
        records.append("complete-review-and-native-fleet-independent-of-input-directory")

        empty = deepcopy(original)
        for row in empty["repositories"]:
            row.update(candidate=None, last_known=None)
        unavailable = run(empty)
        assert unavailable["status"] == "unavailable" and unavailable["fleet_snapshot_candidate"] is None
        assert unavailable["candidate_sha256"] is None
        records.append("missing-inputs-never-become-an-observed-empty-fleet")

        return {"scope": "Actual explicitly supplied public source data, native owner execution and synthetic negative controls; no hosted acquisition/upload/publication qualification.",
                "observed_at": args.observed_at, "checks": records, "status": "passed",
                "catalog": baseline["inputs"]["catalog_metadata"], "fleet_sha256": baseline["candidate_sha256"],
                "availability": [{key: row[key] for key in ("repository", "represented_commit", "status", "reason")} for row in baseline["repositories"]],
                "implementation_sha256": hashlib.sha256(Path(fleet.__file__).read_bytes()).hexdigest()}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for key in ("runtime", "catalog-root", "artifact-root", "plan", "output"):
        parser.add_argument("--" + key, type=Path, required=True)
    parser.add_argument("--observed-at", required=True)
    args = parser.parse_args()
    result = qualify(args)
    with args.output.open("x", encoding="utf-8") as stream:
        stream.write(json.dumps(result, indent=2, sort_keys=True) + "\n")
    args.output.chmod(0o600)
    print(json.dumps({"status": result["status"], "checks": len(result["checks"])}))


if __name__ == "__main__":
    main()
