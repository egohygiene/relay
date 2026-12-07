#!/usr/bin/env python3
# Copyright 2026 Ego Hygiene
# SPDX-License-Identifier: MIT
"""Build and validate identical attributed bundles from two exact source exports.

This offline synthetic consumer qualification reuses the existing real builder,
manifest and validator. It does not collect provider evidence, publish a site or
qualify a release. The source declaration in release.json supplies the version;
the exact exported commit supplies generator provenance.
"""

import argparse
import hashlib
import io
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tarfile

ROOT = Path(__file__).resolve().parents[1]


def sha(data):
    return hashlib.sha256(data).hexdigest()


def worker(consumer, receipt, revision):
    sys.path.insert(0, str(ROOT / "tests"))
    from test_repository_intelligence_search import RepositoryIntelligenceSearchTests, search
    from test_repository_intelligence_site import RepositoryIntelligenceSiteTests

    fixture = RepositoryIntelligenceSiteTests()
    fixture.setUp()
    try:
        if consumer.exists():
            raise ValueError("consumer must be new")
        shutil.move(str(fixture.repository), consumer)
        fixture.repository = consumer
        legacy = RepositoryIntelligenceSearchTests()
        legacy.setUpClass()
        records = legacy.populated()["views"]["search"]["records"]
        records = json.loads(json.dumps(records).replace("1" * 40, fixture.source_commit))
        for record in records[:-1]:
            record["search_fields"] = search.search_contract.build_search_fields(record)
            search.search_contract.validate_search_record(record)
        fixture.snapshot["views"]["search"] = {"records": records}
        version = json.loads((ROOT / "release.json").read_bytes())["version"].removeprefix("v")
        bundle = fixture.build("dist/intelligence", generator_revision=revision, generator_version=version)
        result = {
            "status": "passed", "source_revision": revision, "generator_version_declaration": version,
            "consumer_revision": fixture.source_commit, "source_epoch": fixture.source_epoch,
            "snapshot_sha256": sha(json.dumps(fixture.snapshot, sort_keys=True).encode()),
            "search_records": {"attributed": 3, "legacy": 1},
            "files": {p.relative_to(bundle).as_posix(): sha(p.read_bytes())
                      for p in sorted(bundle.rglob("*")) if p.is_file()},
            "manifest": json.loads((bundle / "build-manifest.json").read_bytes()),
        }
        receipt.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    finally:
        fixture.doCleanups()


def export(revision, destination):
    archive = subprocess.check_output(["git", "-C", str(ROOT), "archive", "--format=tar", revision])
    destination.mkdir()
    with tarfile.open(fileobj=io.BytesIO(archive), mode="r:") as source:
        members = source.getmembers()
        for member in members:
            if Path(member.name).is_absolute() or ".." in Path(member.name).parts or not (member.isdir() or member.isfile()):
                raise ValueError("unsafe source archive member")
        source.extractall(destination, members=members, filter="data")


def qualify(output):
    revision = subprocess.check_output(["git", "-C", str(ROOT), "rev-parse", "HEAD"], text=True).strip()
    if subprocess.check_output(["git", "-C", str(ROOT), "status", "--porcelain", "--untracked-files=no"], text=True).strip():
        raise ValueError("commit the candidate before qualifying its immutable source")
    output = output.resolve()
    if output.exists() or ROOT in output.parents or output in ROOT.parents:
        raise ValueError("output must be a new directory outside the source checkout")
    output.mkdir(parents=True)
    results = []
    for producer_name, consumer_name in (("short-producer", "consumer-a"), ("differently-named-source-export", "second-consumer-name")):
        producer, consumer = output / producer_name, output / consumer_name
        export(revision, producer)
        receipt = output / (consumer_name + "-result.json")
        subprocess.run([sys.executable, "-B", str(producer / "tests/qualify_search_attribution_bundle.py"),
                        "--worker", "--consumer", str(consumer), "--receipt", str(receipt),
                        "--generator-revision", revision], check=True)
        results.append(json.loads(receipt.read_bytes()))
    if results[0] != results[1]:
        raise ValueError("complete bundles or normalized source inputs differ across checkout names")
    result = {"schema": "relay.search-attribution-bundle-qualification/v1", **results[0],
              "producer_exports": 2, "consumer_roots": 2, "all_files_equal_including_manifest": True,
              "file_count": len(results[0]["files"]),
              "limits": ["public synthetic same-repository fixture", "no provider capture or native collection",
                         "declared source version is not release publication", "no hosted publication or consumer rollout"]}
    (output / "result.json").write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(json.dumps({k: v for k, v in result.items() if k not in {"files", "manifest"}}, indent=2))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--worker", action="store_true", help=argparse.SUPPRESS)
    parser.add_argument("--consumer", type=Path, help=argparse.SUPPRESS)
    parser.add_argument("--receipt", type=Path, help=argparse.SUPPRESS)
    parser.add_argument("--generator-revision", help=argparse.SUPPRESS)
    args = parser.parse_args()
    if args.worker:
        worker(args.consumer, args.receipt, args.generator_revision)
    elif args.output is None:
        parser.error("--output is required")
    else:
        qualify(args.output)


if __name__ == "__main__":
    main()
