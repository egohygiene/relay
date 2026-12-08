# Copyright 2026 Ego Hygiene
# SPDX-License-Identifier: MIT

"""Run the actual metadata shell with distinct consumer, action and wrapper pins.

These are local expression-bound checks, not provider scheduling evidence.
"""
import os
from pathlib import Path
import re
import subprocess
import tempfile
import unittest

import yaml

from tests.test_repository_intelligence_portability import git

ROOT = Path(__file__).resolve().parents[1]
ACTION = ROOT / "actions/repository-intelligence"


class GeneratorMetadata(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.workspace = Path(temporary.name)
        self.consumer = self.workspace / "consumer"
        self.consumer.mkdir()
        git(self.consumer, "init", "--quiet", "--initial-branch", "main")
        git(self.consumer, "config", "user.name", "Fixture")
        git(self.consumer, "config", "user.email", "fixture@example.test")
        (self.consumer / "README.md").write_text("# Fixture\n")
        git(self.consumer, "add", "README.md")
        git(self.consumer, "commit", "--quiet", "--message", "fixture")
        self.commit = git(self.consumer, "rev-parse", "HEAD")
        self.generator = git(ROOT, "rev-parse", "HEAD")

    def checkout(self, relative):
        return self.consumer

    def run_action(self, checkout, *, context=None, metadata_only=False):
        self.assertTrue(metadata_only)
        action = yaml.load((ACTION / "action.yml").read_text(), Loader=yaml.BaseLoader)
        step = action["runs"]["steps"][0]
        self.assertEqual(step["id"], "metadata")
        expressions = {"inputs." + key: value.get("default", "")
                       for key, value in action["inputs"].items()}
        expressions.update({
            "inputs.activity-ref": self.commit, "inputs.source-commit": self.commit,
            "inputs.repository": "example/repository",
            "github.event.repository.default_branch": "main",
            "github.event.repository.private": "false",
            "github.event.repository.visibility": "public",
            "github.action_ref": self.generator,
            "github.action_repository": "egohygiene/relay",
            "job.workflow_ref": "", "job.workflow_repository": "", "job.workflow_sha": "",
        })
        expressions.update(context or {})
        output = self.workspace / "outputs"
        output.write_text("")
        environment = {**os.environ, "GITHUB_WORKSPACE": str(checkout),
                       "GITHUB_ACTION_PATH": str(ACTION), "GITHUB_OUTPUT": str(output),
                       "GITHUB_REPOSITORY": "example/repository"}
        for name, expression in step["env"].items():
            binding = re.fullmatch(r"\$\{\{ (.+?) \}\}", expression)
            self.assertIsNotNone(binding)
            environment[name] = expressions[binding[1]]
        subprocess.run(["bash", "--noprofile", "--norc", "-c", step["run"]],
                       cwd=checkout, env=environment, check=True, capture_output=True, text=True)
        return dict(line.split("=", 1) for line in output.read_text().splitlines())

    def test_explicit_immutable_action_identifies_generator_inside_main_workflow(self) -> None:
        checkout = self.checkout("generator-authority/consumer")
        wrapper_commit = "d31c5eac8d98d40204c88016028415c759a92f7f"
        generator_commit = "db2469f10fc4bf75dd7ff9dbb73467d8322a94dd"
        self.assertNotEqual(self.commit, generator_commit)
        self.assertNotEqual(wrapper_commit, generator_commit)
        for workflow in ("repository-intelligence.yml", "repository-intelligence-captures.yml"):
            for ref in ("refs/heads/main", wrapper_commit):
                with self.subTest(workflow=workflow, ref=ref):
                    result = self.run_action(checkout, context={
                        "github.action_ref": generator_commit,
                        "job.workflow_repository": "egohygiene/relay",
                        "job.workflow_ref": f"egohygiene/relay/.github/workflows/{workflow}@{ref}",
                        "job.workflow_sha": wrapper_commit,
                    }, metadata_only=True)
                    self.assertEqual(result["source-commit"], self.commit)
                    self.assertEqual(result["generator-repository"], "egohygiene/relay")
                    self.assertEqual(result["generator-ref"], generator_commit)
                    self.assertEqual(result["generator-commit"], generator_commit)
                    self.assertEqual(result["generator-immutable"], "true")

    def test_generator_workflow_fallback_preserves_original_identity_and_immutability(self) -> None:
        checkout = self.checkout("workflow-fallback/consumer")
        wrapper_commit = "c" * 40
        for action_ref in ("", "main", "$/actions/repository-intelligence"):
            for ref, immutable in ((wrapper_commit, "true"), ("refs/heads/main", "false"),
                                   ("d" * 40, "false")):
                workflow_ref = f"egohygiene/relay/.github/workflows/repository-intelligence.yml@{ref}"
                with self.subTest(action_ref=action_ref, ref=ref):
                    result = self.run_action(checkout, context={
                        "github.action_ref": action_ref,
                        "job.workflow_repository": "egohygiene/relay",
                        "job.workflow_ref": workflow_ref,
                        "job.workflow_sha": wrapper_commit,
                    }, metadata_only=True)
                    self.assertEqual(result["generator-ref"], workflow_ref)
                    self.assertEqual(result["generator-commit"], wrapper_commit)
                    self.assertEqual(result["generator-immutable"], immutable)

    def test_untrusted_or_unresolved_generator_is_not_promoted(self) -> None:
        checkout = self.checkout("generator-denied/consumer")
        for context in (
            {"github.action_repository": "other/relay"},
            {"github.action_repository": "", "github.action_ref": "",
             "job.workflow_repository": "other/relay",
             "job.workflow_ref": "other/relay/.github/workflows/repository-intelligence.yml@" + "c" * 40,
             "job.workflow_sha": "c" * 40},
        ):
            with self.subTest(context=context), self.assertRaises(subprocess.CalledProcessError):
                self.run_action(checkout, context=context, metadata_only=True)
        for context in (
            {"github.action_ref": "main"},
            {"github.action_ref": "main", "job.workflow_repository": "egohygiene/relay",
             "job.workflow_ref": "egohygiene/relay/.github/workflows/unregistered.yml@" + "c" * 40,
             "job.workflow_sha": "c" * 40},
            {"github.action_ref": "main", "job.workflow_repository": "egohygiene/relay",
             "job.workflow_ref": "egohygiene/relay/.github/workflows/repository-intelligence.yml@main",
             "job.workflow_sha": "not-a-full-commit"},
        ):
            with self.subTest(context=context):
                result = self.run_action(checkout, context=context, metadata_only=True)
                self.assertEqual(result["generator-ref"], "main")
                self.assertEqual(result["generator-commit"], "")
                self.assertEqual(result["generator-immutable"], "false")


if __name__ == "__main__":
    unittest.main()
