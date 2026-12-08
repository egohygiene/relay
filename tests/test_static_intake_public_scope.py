"""Known owner admission profiles; no provider requests or arbitrary catalog trust."""
import copy
import importlib.util
import marshal
from pathlib import Path
import struct
import tempfile
import unittest
from unittest.mock import patch

import test_static_intake_identity as identity_fixture

intake = identity_fixture.intake


class ExplicitPublicScope(unittest.TestCase):
    def setUp(self):
        self.fixture = identity_fixture.StaticIntakeIdentityTests()
        self.fixture.setUp()
        pin = intake.document(intake.CURRENT_ADMISSION_LOCK.read_bytes())
        catalog = intake.document(intake.CURRENT_ADMISSION_ARTIFACT.read_bytes())
        rows = catalog["repositories"]
        self.names = [row["full_name"] for row in rows]
        self.proof = {"schema": "egohygiene.relay.public-catalog-admission/v1", "owner": pin["owner"],
            "revision": pin["revision"], "artifact_path": pin["artifact_path"],
            "artifact_sha256": pin["files"][pin["artifact_path"]],
            "schema_sha256": pin["files"][pin["schema_path"]],
            "helper_sha256": pin["files"][pin["helper_path"]], "observed_at": catalog["observed_at"],
            "selected_sha256": intake.sha256(intake.encoded(rows))}

    def test_exact_native_current30_scope_is_accepted(self):
        self.assertEqual(len(self.names), 30)
        self.assertIn("egohygiene/ethics", self.names)
        self.assertIn("egohygiene/deckystream", self.names)
        actual, _ = self.fixture.validate(repositories=self.names, admission=self.proof)
        self.assertEqual(actual["scope"]["admission"], self.proof)

    def test_legacy_profile_remains_valid_but_cannot_authorize_new_members(self):
        self.fixture.validate()
        old = copy.deepcopy(self.fixture.admission)
        old["selected_sha256"] = self.proof["selected_sha256"]
        with self.assertRaises(ValueError):
            self.fixture.validate(repositories=self.names, admission=old)

    def test_cross_profile_and_unknown_revisions_fail_before_navigation(self):
        for key, value in (("revision", "f" * 40),
                           ("artifact_sha256", self.fixture.admission["artifact_sha256"]),
                           ("selected_sha256", "0" * 64)):
            proof = {**self.proof, key: value}
            with self.assertRaises(ValueError):
                self.fixture.validate(repositories=self.names, admission=proof)

    def test_native_one_of_requires_exactly_one_profile(self):
        union = {"oneOf": [{"type": "string"}, {"const": "overlap"}]}
        intake.shape("single", union)
        for value in ("overlap", 1):
            with self.assertRaises(ValueError):
                intake.shape(value, union)

    def test_retained_source_does_not_execute_adjacent_helper_bytecode(self):
        with tempfile.TemporaryDirectory(prefix="static-admission-cache-") as directory:
            source = Path(directory) / "scripts/public_catalog_admission.py"
            source.parent.mkdir()
            raw = intake.ADMISSION_PATH.read_bytes()
            source.write_bytes(raw)
            cache = Path(importlib.util.cache_from_source(str(source)))
            cache.parent.mkdir()
            cache.write_bytes(importlib.util.MAGIC_NUMBER + struct.pack(
                "<III", 0, int(source.stat().st_mtime), len(raw)) + marshal.dumps(
                compile("raise RuntimeError('unchecked helper cache')", str(source), "exec")))
            ordinary = importlib.util.spec_from_file_location("ordinary_static_cache", source)
            with self.assertRaisesRegex(RuntimeError, "unchecked helper cache"):
                ordinary.loader.exec_module(importlib.util.module_from_spec(ordinary))
            with patch.object(intake, "ADMISSION_PATH", source):
                module = intake.admission_module(self.proof)
                self.assertEqual(module.validate_identities(self.names, self.proof),
                    module.public_document()["repositories"])


if __name__ == "__main__":
    unittest.main()
