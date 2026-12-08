#!/usr/bin/env python3
# Copyright 2026 Ego Hygiene
# SPDX-License-Identifier: MIT

"""Retain exact data-only public fleet plan bytes before artifact acquisition.

Canonical membership and per-repository artifact selection remain the existing
fleet transport's responsibility. This helper performs no provider lookup.
"""

from __future__ import annotations

import argparse
from datetime import datetime
import hashlib
import json
import os
from pathlib import Path
import re
import stat
import sys
import tempfile

MAX_PLAN = 262144
SCHEMA = "egohygiene.relay.public-fleet-artifact-plan/v1"
HASH = re.compile(r"[0-9a-f]{64}")
DENIAL = "Public fleet plan binding denied"


def require(condition):
    if not condition:
        raise ValueError(DENIAL)


def safe(path):
    path = Path(path).absolute()
    require(".." not in path.parts and ".git" not in path.parts)
    require(not any(item.is_symlink() for item in (path, *path.parents)))
    return path


def read(path):
    path = safe(path)
    info = path.lstat()
    require(stat.S_ISREG(info.st_mode) and 0 < info.st_size <= MAX_PLAN)
    descriptor = os.open(path, os.O_RDONLY | getattr(os, "O_NOFOLLOW", 0)
                         | getattr(os, "O_NONBLOCK", 0))
    with os.fdopen(descriptor, "rb") as handle:
        info = os.fstat(handle.fileno())
        require(stat.S_ISREG(info.st_mode) and 0 < info.st_size <= MAX_PLAN)
        content = handle.read(MAX_PLAN + 1)
    require(0 < len(content) <= MAX_PLAN)
    return content


def pairs(items):
    result = {}
    for key, value in items:
        require(key not in result)
        result[key] = value
    return result


def bind(plan_file, plan_json, expected_sha256, as_of, runner_temp, repository_root, request_json="",
         visibility="public"):
    """Bind one source, preserving legacy file callers and exact inline hashes."""
    require(visibility == "public")
    require(isinstance(plan_file, str) and isinstance(plan_json, str)
            and isinstance(expected_sha256, str) and isinstance(as_of, str)
            and isinstance(request_json, str))
    if request_json:
        require(not any((plan_file, plan_json, expected_sha256, as_of))
                and len(request_json.encode("utf-8")) <= 65536)
        request = json.loads(request_json, object_pairs_hook=pairs,
                             parse_constant=lambda _value: require(False))
        require(isinstance(request, dict) and set(request) == {"plan_json", "plan_sha256", "as_of"}
                and all(isinstance(value, str) for value in request.values()))
        plan_json, expected_sha256, as_of = request["plan_json"], request["plan_sha256"], request["as_of"]
    require(bool(plan_file) != bool(plan_json))
    require(re.fullmatch(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z", as_of))
    datetime.strptime(as_of, "%Y-%m-%dT%H:%M:%SZ")
    # Inline plans are selected data rather than a mutable file; require their
    # digest. A digest is optional for the historical explicit file interface.
    require(not plan_json or HASH.fullmatch(expected_sha256))
    require(not expected_sha256 or HASH.fullmatch(expected_sha256))
    content = plan_json.encode("utf-8") if plan_json else read(plan_file)
    require(0 < len(content) <= MAX_PLAN)
    checksum = hashlib.sha256(content).hexdigest()
    require(not expected_sha256 or checksum == expected_sha256)
    value = json.loads(content.decode("utf-8"), object_pairs_hook=pairs,
                       parse_constant=lambda _value: require(False))
    require(isinstance(value, dict)
            and set(value) == {"schema", "organization", "visibility", "catalog_revision", "repositories"}
            and value["schema"] == SCHEMA and value["organization"] == "egohygiene"
            and value["visibility"] == "public" and isinstance(value["repositories"], list))
    runner, consumer = safe(runner_temp), safe(repository_root)
    require(runner.is_dir() and consumer.is_dir() and not runner.is_relative_to(consumer)
            and not consumer.is_relative_to(runner))
    directory = Path(tempfile.mkdtemp(prefix="relay-public-fleet-plan-", dir=runner))
    directory.chmod(0o700)
    destination = directory / "plan.json"
    with destination.open("xb") as handle:
        handle.write(content)
    destination.chmod(0o600)
    return destination, checksum, as_of


def main():
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("--plan", default="")
    parser.add_argument("--plan-json", default="")
    parser.add_argument("--plan-sha256", default="")
    parser.add_argument("--as-of", default="")
    parser.add_argument("--request-json", default="")
    parser.add_argument("--visibility", required=True)
    parser.add_argument("--runner-temp", required=True)
    parser.add_argument("--repository-root", required=True)
    parser.add_argument("--github-output", required=True)
    args = parser.parse_args()
    try:
        path, _checksum, as_of = bind(args.plan, args.plan_json, args.plan_sha256, args.as_of,
                                     args.runner_temp, args.repository_root, args.request_json, args.visibility)
        output = safe(args.github_output)
        with output.open("a", encoding="utf-8") as handle:
            # The raw plan digest is a private invocation binding. In particular,
            # do not project a hash of non-admitted rows into public artifacts.
            handle.write(f"plan-path={path}\nas-of={as_of}\n")
    except (OSError, ValueError, TypeError, RecursionError, UnicodeError):
        print(DENIAL, file=sys.stderr)
        return 3
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
