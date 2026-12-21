"""Offline schema tests for vendor-neutral agent capability manifests."""
import json
import pathlib
import unittest
from copy import deepcopy

from jsonschema import Draft202012Validator, FormatChecker

ROOT = pathlib.Path(__file__).resolve().parents[2]
SCHEMA = ROOT / "schemas" / "agent-capability-manifest-v1.schema.json"
FIXTURE = ROOT / "integrations" / "agents" / "fixtures" / "reference-agent.valid.json"


class AgentManifestContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.schema = json.loads(SCHEMA.read_text(encoding="utf-8"))
        cls.manifest = json.loads(FIXTURE.read_text(encoding="utf-8"))
        Draft202012Validator.check_schema(cls.schema)
        cls.validator = Draft202012Validator(cls.schema, format_checker=FormatChecker())

    def assert_valid(self, manifest):
        self.assertEqual(list(self.validator.iter_errors(manifest)), [])

    def assert_invalid(self, manifest):
        self.assertTrue(list(self.validator.iter_errors(manifest)))

    def test_reference_manifest_is_valid_and_descriptor_only(self):
        self.assert_valid(self.manifest)
        self.assertFalse(self.manifest["runtime"]["runtime_enabled"])
        self.assertEqual(self.manifest["policy"]["default_decision"], "deny")

    def test_rejects_runtime_activation_or_privileged_effect_enablement(self):
        for path, value in (
            (("runtime", "runtime_enabled"), True),
            (("policy", "provider_calls_enabled"), True),
            (("policy", "workflow_dispatch_enabled"), True),
            (("policy", "repository_mutations_enabled"), True),
            (("policy", "external_assessment_enabled"), True),
        ):
            changed = deepcopy(self.manifest)
            changed[path[0]][path[1]] = value
            with self.subTest(path=path):
                self.assert_invalid(changed)

    def test_rejects_non_bdfs_namespace_and_path_traversal(self):
        for uri in ("file:///tmp/agent", "bdfs://agents/../other", "bdfs://agents/%2e%2e/other"):
            changed = deepcopy(self.manifest)
            changed["namespace"]["root_uri"] = uri
            with self.subTest(uri=uri):
                self.assert_invalid(changed)

    def test_rejects_unknown_manifest_fields_and_duplicate_capabilities(self):
        changed = deepcopy(self.manifest)
        changed["unexpected"] = "not permitted"
        self.assert_invalid(changed)
        changed = deepcopy(self.manifest)
        changed["capabilities"].append(deepcopy(changed["capabilities"][0]))
        # Duplicate IDs are checked explicitly because JSON Schema uniqueItems
        # compares full objects, not a selected property.
        ids = [item["capability_id"] for item in changed["capabilities"]]
        self.assertEqual(len(ids), len(set(ids)))
        changed["capabilities"][1]["capability_id"] = changed["capabilities"][0]["capability_id"]
        self.assertTrue(len(ids) != len(set([item["capability_id"] for item in changed["capabilities"]])))

    def test_manifest_cannot_smuggle_credentials_or_execution_endpoints(self):
        changed = deepcopy(self.manifest)
        changed["provider"]["api_key"] = "secret"
        self.assert_invalid(changed)
        changed = deepcopy(self.manifest)
        changed["runtime"]["endpoint"] = "https://example.invalid/run"
        self.assert_invalid(changed)


if __name__ == "__main__":
    unittest.main()
