"""Offline ARTEX contract and evidence-integrity tests; no network or target activity."""
import hashlib
import json
import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
BASE = ROOT / "integrations" / "artex"
FIXTURES = BASE / "fixtures"
SCHEMAS = BASE / "schemas"


class ArtexContractTests(unittest.TestCase):
    def load_json(self, path):
        return json.loads(path.read_text(encoding="utf-8"))

    def test_capability_fixture_is_descriptor_only(self):
        item = self.load_json(FIXTURES / "capability.valid.json")
        self.assertEqual(item["contract_version"], "1.0")
        self.assertEqual(item["namespace"]["authority"], "BDFS-Blended-Namespace")
        self.assertTrue(item["execution_posture"]["descriptor_only"])
        for key in ("active_assessment", "worker_execution", "network_access", "tool_execution"):
            self.assertIs(item["execution_posture"][key], False)

    def test_evidence_is_untrusted_and_not_verified(self):
        item = self.load_json(FIXTURES / "evidence.valid.json")
        self.assertEqual(item["trust"]["state"], "untrusted-quarantined")
        self.assertEqual(item["trust"]["verification_state"], "not-verified")
        self.assertIs(item["trust"]["reported_verified"], False)
        self.assertTrue(item["evidence"]["bdfs_uri"].startswith("bdfs://"))

    def test_evidence_digest_matches_fixture_bytes(self):
        item = self.load_json(FIXTURES / "evidence.valid.json")
        data = (FIXTURES / "evidence-01.txt").read_bytes()
        self.assertEqual(item["evidence"]["sha256"], hashlib.sha256(data).hexdigest())

    def test_schemas_are_versioned_and_closed(self):
        for name in ("capability-descriptor-v1.schema.json", "evidence-import-v1.schema.json"):
            schema = self.load_json(SCHEMAS / name)
            self.assertEqual(schema["$schema"], "https://json-schema.org/draft/2020-12/schema")
            self.assertIs(schema["additionalProperties"], False)
            self.assertIn("contract_version", schema["required"])

    def test_external_claim_cannot_upgrade_trust(self):
        item = self.load_json(FIXTURES / "evidence.valid.json")
        item["trust"]["reported_verified"] = True
        self.assertEqual(item["trust"]["state"], "untrusted-quarantined")
        self.assertEqual(item["trust"]["verification_state"], "not-verified")

    def test_fixture_revisions_are_not_approved_pins(self):
        item = self.load_json(FIXTURES / "capability.valid.json")
        self.assertEqual(item["provenance"]["review_state"], "reference-only")
        self.assertEqual(item["provenance"]["revision_pin_state"], "fixture-only-unapproved")


if __name__ == "__main__":
    unittest.main()
