"""Keep the Hygiene self-consumer exception confined to its pinned declaration."""

import importlib.util
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1] / "actions/repository-intelligence"
spec = importlib.util.spec_from_file_location("native_source_owner_links", ROOT / "scripts/validate_repository_intelligence_bundle.py")
validator = importlib.util.module_from_spec(spec)
spec.loader.exec_module(validator)


class NativeOwnerLinkTests(unittest.TestCase):
    def test_hygiene_can_link_only_the_exact_declared_owner_document(self):
        pin = json.loads((ROOT / "contracts/dependency-source.v1.lock.json").read_bytes())
        owner = pin["owner"]
        source = "1" * 40
        path = f'/{owner}/blob/{pin["revision"]}/catalog/dependency-boundaries.yaml'
        for name in ("dependency-boundaries.yaml", "repositories.yaml", "repository-context.json"):
            validator.validate_github_reference(path.replace("dependency-boundaries.yaml", name), owner, source, {owner})
        for denied in (path.replace(pin["revision"], "2" * 40),
                       path.replace("dependency-boundaries.yaml", "contracts.yaml"),
                       path.replace("catalog/dependency-boundaries.yaml", "schemas/repository-catalog.v1.schema.json"),
                       path.replace("/blob/", "/tree/")):
            with self.subTest(path=denied), self.assertRaises(validator.BundleValidationError):
                validator.validate_github_reference(denied, owner, source, {owner})
        with self.assertRaises(validator.BundleValidationError):
            validator.validate_github_reference(path, owner, source, set())


if __name__ == "__main__":
    unittest.main()
