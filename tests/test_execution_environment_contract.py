import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCHEMA_PATH = ROOT / "schemas" / "execution-environment-request.schema.json"
FIXTURE_PATH = ROOT / "fixtures" / "execution-environment" / "mock-plan.json"


class ExecutionEnvironmentContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
        cls.fixture = json.loads(FIXTURE_PATH.read_text(encoding="utf-8"))

    def test_schema_is_versioned_and_closed(self):
        self.assertEqual(self.schema["$schema"], "https://json-schema.org/draft/2020-12/schema")
        self.assertEqual(self.schema["properties"]["schema_version"]["const"], "1.0.0")
        self.assertFalse(self.schema["additionalProperties"])

    def test_fixture_has_required_top_level_fields(self):
        required = set(self.schema["required"])
        self.assertTrue(required.issubset(self.fixture))
        allowed = set(self.schema["properties"])
        self.assertTrue(set(self.fixture).issubset(allowed))

    def test_fixture_uses_bounded_values(self):
        self.assertIn(self.fixture["operation"], self.schema["properties"]["operation"]["enum"])
        limits = self.fixture["limits"]
        for key in ("timeout_seconds", "memory_mib", "cpu_millis", "output_bytes", "artifact_bytes"):
            rule = self.schema["properties"]["limits"]["properties"][key]
            self.assertGreaterEqual(limits[key], rule["minimum"])
            self.assertLessEqual(limits[key], rule["maximum"])
        self.assertLessEqual(len(self.fixture["mounts"]), 32)
        self.assertLessEqual(len(self.fixture["capability_grants"]), 16)

    def test_fixture_source_and_digests_are_well_formed(self):
        source = self.fixture["source"]
        self.assertRegex(source["revision"], r"^[0-9a-fA-F]{40,64}$")
        self.assertRegex(source["task_digest"], r"^sha256:[0-9a-f]{64}$")
        self.assertRegex(self.fixture["policy_digest"], r"^sha256:[0-9a-f]{64}$")

    def test_fixture_defaults_to_no_network(self):
        self.assertEqual(self.fixture["network"]["mode"], "disabled")
        self.assertEqual(self.fixture["network"].get("destinations", []), [])

    def test_mounts_are_explicit_and_non_host_paths(self):
        for mount in self.fixture["mounts"]:
            self.assertTrue(mount["guest_path"].startswith("/"))
            self.assertIn(mount["access"], ("read-only", "write-scratch", "write-output"))
            self.assertNotIn("host_path", mount)
            self.assertNotIn("host_socket", mount)

    def test_fixture_does_not_carry_credentials(self):
        forbidden = {"token", "api_key", "password", "oauth", "ssh_key", "credential"}
        self.assertTrue(forbidden.isdisjoint({key.lower() for key in self.fixture}))


if __name__ == "__main__":
    unittest.main()
