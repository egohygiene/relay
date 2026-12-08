"""Retained executable trust for the existing public fleet assembler."""
from contextlib import contextmanager
import hashlib
import importlib.util
import json
import marshal
from pathlib import Path
import struct
import subprocess
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "actions/repository-intelligence/scripts"
spec = importlib.util.spec_from_file_location("tested_public_fleet", SCRIPTS / "assemble_public_fleet.py")
fleet = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fleet)


class RetainedFleetRuntimeTests(unittest.TestCase):
    @contextmanager
    def runtime(self):
        with tempfile.TemporaryDirectory() as directory:
            work = Path(directory)
            source = work / "source"
            source.mkdir()
            files = {"tools/reader.py": b"from pathlib import Path\ndef value():\n    return Path(__file__).parents[1].joinpath('schema.json').read_text()\n",
                     "schema.json": b'{"verified":true}'}
            checksums = {}
            for name, content in files.items():
                target = source / "owner" / name
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(content)
                checksums[name] = hashlib.sha256(content).hexdigest()
            lock = {"sources": {"owner": {"files": checksums}}}
            pin = work / "lock.json"
            pin.write_bytes(fleet.base.json_bytes(lock))
            binary = b"#!/bin/sh\nprintf verified-native"
            (source / "egolint-bin").write_bytes(binary)
            (source / "egolint-bin").chmod(0o700)
            (source / "runtime.json").write_bytes(fleet.base.json_bytes({
                "lock_sha256": fleet.base.digest(pin.read_bytes()),
                "egolint_sha256": fleet.base.digest(binary)}))
            with patch.object(fleet, "LOCK_PATH", pin), patch.object(fleet.base, "check_python_runtime"):
                yield source

    def test_later_module_schema_and_executable_swaps_cannot_replace_checked_bytes(self):
        with self.runtime() as source:
            with fleet.retained_runtime(source) as (retained, _lock, _receipt):
                (source / "owner/tools/reader.py").write_text("raise RuntimeError('unchecked source')")
                (source / "owner/schema.json").write_text("unchecked schema")
                (source / "egolint-bin").write_text("#!/bin/sh\nprintf unchecked-native")
                owner = fleet.base.module(retained / "owner/tools/reader.py", "retained_owner_reader")
                self.assertEqual(owner.value(), '{"verified":true}')
                result = subprocess.run([str(retained / "egolint-bin")], capture_output=True, check=True)
                self.assertEqual(result.stdout, b"verified-native")
                self.assertEqual((retained / "egolint-bin").stat().st_mode & 0o777, 0o700)
                self.assertEqual((retained / "owner/schema.json").stat().st_mode & 0o777, 0o600)
            self.assertFalse(retained.exists())

    def test_valid_timestamp_bytecode_does_not_become_verified_owner_code(self):
        with self.runtime() as source:
            reader = source / "owner/tools/reader.py"
            cache = Path(importlib.util.cache_from_source(str(reader)))
            cache.parent.mkdir()
            code = compile("raise RuntimeError('unchecked cached code')", str(reader), "exec")
            header = importlib.util.MAGIC_NUMBER + struct.pack("<III", 0, int(reader.stat().st_mtime), len(reader.read_bytes()))
            cache.write_bytes(header + marshal.dumps(code))
            with self.assertRaisesRegex(RuntimeError, "unchecked cached code"):
                fleet.base.module(reader, "poison_control")
            with fleet.retained_runtime(source) as (retained, _lock, _receipt):
                owner = fleet.base.module(retained / "owner/tools/reader.py", "verified_owner_reader")
                self.assertEqual(owner.value(), '{"verified":true}')

    def test_changed_module_or_binary_is_refused_before_yield(self):
        for name in ("owner/tools/reader.py", "owner/schema.json", "egolint-bin"):
            with self.subTest(name=name), self.runtime() as source:
                (source / name).write_bytes(b"unchecked")
                with self.assertRaisesRegex(fleet.base.CollectorError, "^PIN$"):
                    with fleet.retained_runtime(source):
                        self.fail("unchecked runtime yielded")

    def test_recorded_lock_identity_cannot_be_reassigned(self):
        with self.runtime() as source:
            receipt = fleet.base.load_json((source / "runtime.json").read_bytes())
            receipt["lock_sha256"] = "0" * 64
            (source / "runtime.json").write_bytes(fleet.base.json_bytes(receipt))
            with self.assertRaisesRegex(fleet.base.CollectorError, "^PIN$"):
                with fleet.retained_runtime(source):
                    self.fail("foreign lock yielded")


if __name__ == "__main__":
    unittest.main()
