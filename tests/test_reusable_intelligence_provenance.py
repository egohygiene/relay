# Copyright 2026 Ego Hygiene
# SPDX-License-Identifier: MIT

"""Exercise the actual reusable-workflow verifier at its provider boundary."""

from __future__ import annotations

import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import textwrap
import unittest


ROOT = Path(__file__).resolve().parents[1]
WORKFLOW = ROOT / ".github/workflows/repository-intelligence.yml"
PIN = "a" * 40
REPOSITORY = "egohygiene/relay"
WORKFLOW_REF = f"{REPOSITORY}/.github/workflows/repository-intelligence.yml@{PIN}"


def verifier_source() -> str:
    workflow = WORKFLOW.read_text(encoding="utf-8")
    step = workflow.split("      - name: Verify reusable-workflow generator provenance\n", 1)[1]
    return textwrap.dedent(step.split("<<'PYTHON'\n", 1)[1].split("          PYTHON\n", 1)[0])


class ReusableIntelligenceProvenanceTests(unittest.TestCase):
    def generator(self, source_ref: str = PIN, immutable: object = True) -> dict:
        return {
            "name": "egohygiene/relay/actions/repository-intelligence",
            "version": "1.6.0",
            "repository": REPOSITORY,
            "source_ref": source_ref,
            "source_commit": PIN,
            "immutable": immutable,
        }

    def verify(self, generator: dict, **context: str) -> subprocess.CompletedProcess:
        environment = {
            **os.environ,
            "EXPECTED_WORKFLOW_REF": WORKFLOW_REF,
            "EXPECTED_WORKFLOW_REPOSITORY": REPOSITORY,
            "EXPECTED_WORKFLOW_SHA": PIN,
            **context,
        }
        with tempfile.TemporaryDirectory() as directory:
            provenance = Path(directory) / "provenance.json"
            provenance.write_text(json.dumps({"generator": generator}), encoding="utf-8")
            return subprocess.run(
                [sys.executable, "-I", "-", str(provenance)],
                input=verifier_source(),
                text=True,
                capture_output=True,
                env=environment,
                check=False,
            )

    def test_pinned_owner_relative_action_revision_is_accepted(self) -> None:
        self.assertEqual(self.verify(self.generator()).returncode, 0)

    def test_original_full_workflow_ref_cases_are_preserved(self) -> None:
        for ref, immutable in (
            (WORKFLOW_REF, True),
            (f"{REPOSITORY}/.github/workflows/repository-intelligence.yml@refs/heads/main", False),
            (f"{REPOSITORY}/.github/workflows/repository-intelligence.yml@v1", False),
        ):
            with self.subTest(ref=ref):
                result = self.verify(self.generator(ref, immutable), EXPECTED_WORKFLOW_REF=ref)
                self.assertEqual(result.returncode, 0, result.stderr)

    def test_revision_alias_requires_exact_immutable_workflow_context(self) -> None:
        invalid_contexts = (
            {"EXPECTED_WORKFLOW_REF": WORKFLOW_REF.replace(REPOSITORY, "other/relay", 1)},
            {"EXPECTED_WORKFLOW_REPOSITORY": "other/relay"},
            {"EXPECTED_WORKFLOW_REF": WORKFLOW_REF.replace("repository-intelligence.yml", "other.yml")},
            {"EXPECTED_WORKFLOW_REF": WORKFLOW_REF + "/suffix"},
            {"EXPECTED_WORKFLOW_REF": "prefix/" + WORKFLOW_REF},
            {"EXPECTED_WORKFLOW_REF": WORKFLOW_REF.replace(PIN, "b" * 40)},
            {"EXPECTED_WORKFLOW_REF": WORKFLOW_REF.replace(PIN, "refs/heads/main")},
            {"EXPECTED_WORKFLOW_SHA": PIN[:-1]},
            {"EXPECTED_WORKFLOW_SHA": "A" * 40},
        )
        for context in invalid_contexts:
            with self.subTest(context=context):
                self.assertNotEqual(self.verify(self.generator(), **context).returncode, 0)
        wrong_owner = {**self.generator(), "repository": "other/relay"}
        self.assertNotEqual(
            self.verify(
                wrong_owner,
                EXPECTED_WORKFLOW_REPOSITORY="other/relay",
                EXPECTED_WORKFLOW_REF=WORKFLOW_REF.replace(REPOSITORY, "other/relay", 1),
            ).returncode,
            0,
        )

    def test_revision_alias_requires_exact_closed_generator_identity(self) -> None:
        mutations = (
            {"name": "other/action"},
            {"repository": "other/relay"},
            {"source_ref": PIN[:-1]},
            {"source_ref": PIN + "/suffix"},
            {"source_commit": "b" * 40},
            {"immutable": False},
            {"immutable": 1},
            {"immutable": "true"},
            {"extra": True},
        )
        for mutation in mutations:
            with self.subTest(mutation=mutation):
                self.assertNotEqual(self.verify({**self.generator(), **mutation}).returncode, 0)
        missing_version = self.generator()
        del missing_version["version"]
        self.assertNotEqual(self.verify(missing_version).returncode, 0)

    def test_mutable_workflow_does_not_gain_revision_alias(self) -> None:
        for ref in ("refs/heads/main", "v1"):
            with self.subTest(ref=ref):
                result = self.verify(
                    self.generator(),
                    EXPECTED_WORKFLOW_REF=WORKFLOW_REF.replace(PIN, ref),
                )
                self.assertNotEqual(result.returncode, 0)


if __name__ == "__main__":
    unittest.main()
