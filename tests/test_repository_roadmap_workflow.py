# Copyright 2026 Ego Hygiene
# SPDX-License-Identifier: MIT

"""Keep roadmap opt-in and its denial boundary aligned across public interfaces."""

import os
from pathlib import Path
import re
import subprocess
import tempfile
import unittest

try:
    import yaml
except ModuleNotFoundError as error:
    raise unittest.SkipTest("install the pinned roadmap collector requirements") from error

ROOT = Path(__file__).resolve().parents[1]


class RoadmapWorkflowTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.action = yaml.load((ROOT / "actions/repository-intelligence/action.yml").read_text(), Loader=yaml.BaseLoader)
        cls.workflow = yaml.load((ROOT / ".github/workflows/repository-intelligence.yml").read_text(), Loader=yaml.BaseLoader)

    def test_opt_in_and_exact_revision_forwarding_match_both_workflow_entries(self):
        self.assertEqual(self.action["inputs"]["collect-roadmap"]["default"], "false")
        for invocation in ("workflow_call", "workflow_dispatch"):
            selected = self.workflow["on"][invocation]["inputs"]["collect-roadmap"]
            self.assertEqual(selected["type"], "boolean")
            self.assertEqual(selected["default"], "false")
        builder = next(step for step in self.workflow["jobs"]["generate"]["steps"]
                       if step.get("uses") == "$/actions/repository-intelligence")
        self.assertEqual(builder["with"]["collect-roadmap"], "${{ inputs.collect-roadmap }}")
        self.assertNotIn("source-runtime", self.workflow["on"]["workflow_call"]["inputs"])
        self.assertIn("source-runtime", self.action["inputs"])
        self.assertEqual(self.workflow["permissions"], {"contents": "read"})

    def test_actual_composite_preflight_denies_ambiguous_source_selection(self):
        step = self.action["runs"]["steps"][0]
        defaults = {name: row.get("default", "") for name, row in self.action["inputs"].items()}
        cases = [
            {"collect-roadmap": "yes"},
            {"collect-roadmap": "true", "observatory-snapshot": "candidate.json"},
            {"collect-roadmap": "true", "observatory-comparison": "candidate.json"},
            {"source-runtime": "/trusted/runtime"},
            {"collect-roadmap": "true", "source-runtime": "/trusted/runtime", "adr-runtime": "/other/runtime"},
        ]
        with tempfile.TemporaryDirectory() as directory:
            for changes in cases:
                with self.subTest(changes=changes):
                    inputs = {**defaults, **changes}
                    environment = os.environ.copy()
                    for key in ("GH_TOKEN", "GITHUB_TOKEN", "RELAY_GITHUB_READ_TOKEN"):
                        environment.pop(key, None)
                    environment.update({"GITHUB_WORKSPACE": directory,
                                        "GITHUB_ACTION_PATH": str(ROOT / "actions/repository-intelligence")})
                    for key, expression in step["env"].items():
                        match = re.fullmatch(r"\$\{\{ inputs\.([^ ]+) \}\}", expression)
                        environment[key] = inputs[match[1]] if match else ""
                    result = subprocess.run(["bash", "--noprofile", "--norc", "-c", step["run"]],
                                            env=environment, cwd=directory, capture_output=True, timeout=15)
                    self.assertEqual(result.returncode, 2)
                    self.assertEqual(list(Path(directory).iterdir()), [])


if __name__ == "__main__":
    unittest.main()
