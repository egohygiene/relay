"""Closed public transport admission; fixtures are not real provider evidence."""
import importlib.util
from pathlib import Path
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("tested_fleet_artifact", ROOT / "actions/repository-intelligence/scripts/repository_fleet_artifact.py")
artifact = importlib.util.module_from_spec(spec)
spec.loader.exec_module(artifact)


class FleetArtifactAdmissionTests(unittest.TestCase):
    def test_private_caller_is_denied_before_any_identity_path_or_provider_read(self):
        with patch.object(artifact.transport, "request") as request:
            with self.assertRaises(artifact.snapshot.ArtifactError):
                artifact.prepare(SimpleNamespace(visibility="private"))
            request.assert_not_called()

    def test_unknown_artifact_rows_are_not_validated_or_looked_up(self):
        revision = "a" * 40
        public = {"full_name": "egohygiene/relay", "repository_id": 1}
        metadata = {"revision": revision}
        selection = {"repository": "egohygiene/relay", "represented_commit": "b" * 40,
                     "candidate": None, "last_known": None}
        fake_catalog = SimpleNamespace(load=lambda *_args, **_kwargs: ([public], metadata))
        with tempfile.TemporaryDirectory() as temporary:
            path = Path(temporary) / "plan.json"
            def plan(rows):
                path.write_bytes(artifact.transport.encoded({"schema": artifact.PLAN,
                    "organization": "egohygiene", "visibility": "public",
                    "catalog_revision": revision, "repositories": rows}))
                return artifact.plan(SimpleNamespace(plan=path, catalog_root=Path(temporary)))
            with patch.object(artifact, "module", return_value=fake_catalog), patch.object(artifact.transport, "request") as request:
                baseline = plan([selection])
                other = plan([selection, {"repository": "fixture-hidden/not-admitted", "candidate": {"invalid": ["never-read"]}}])
                self.assertEqual(baseline, other)
                request.assert_not_called()

    def test_provider_identity_rejects_foreign_repository_before_artifact_use(self):
        args = SimpleNamespace(public={"egohygiene/relay": {"repository_id": 1}})
        choice = {"run_id": 11, "run_attempt": 1, "source_commit": "a" * 40}
        run = {"id": 11, "run_attempt": 1, "head_sha": "a" * 40, "status": "completed",
               "conclusion": "success", "event": "push",
               "repository": {"id": 2, "full_name": "fixture-foreign/repository", "private": False}}
        with self.assertRaisesRegex(artifact.snapshot.ArtifactError, "wrong_repository"):
            artifact.provider_identity(args, "egohygiene/relay", choice, run, {})


if __name__ == "__main__":
    unittest.main()
