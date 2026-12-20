"""Offline ARTEX contract and evidence-integrity tests; no network or target activity."""
import copy
import hashlib
import json
import pathlib
import unittest

from jsonschema import Draft202012Validator, FormatChecker

from integrations.artex.loader import (
    approved_source_revisions,
    load_lineage,
    validate_capability_descriptor,
    validate_evidence_import,
)

ROOT = pathlib.Path(__file__).resolve().parents[2]
BASE = ROOT / "integrations" / "artex"
FIXTURES = BASE / "fixtures"
SCHEMAS = BASE / "schemas"
EVIDENCE_BYTES = (FIXTURES / "evidence-01.txt").read_bytes()


class ArtexContractTests(unittest.TestCase):
    def load_json(self, path):
        return json.loads(path.read_text(encoding="utf-8"))

    def test_lineage_records_upstream_and_fork_at_same_observed_commit(self):
        lineage = load_lineage()
        repos = {item["full_name"]: item for item in lineage["repositories"]}
        upstream = repos["BaaRai/ARTEX"]
        fork = repos["Interested-Deving-1896/ARTEX"]
        self.assertFalse(upstream["is_fork"])
        self.assertTrue(fork["is_fork"])
        self.assertEqual(fork["parent"], "BaaRai/ARTEX")
        self.assertEqual(upstream["commit"], fork["commit"])
        self.assertEqual(upstream["tree"], fork["tree"])
        self.assertEqual(lineage["assessment"]["divergence_at_snapshot"], False)
        self.assertEqual(set(approved_source_revisions()), set(repos))

    def test_capability_fixture_is_descriptor_only_and_pinned_to_observed_source(self):
        item = self.load_json(FIXTURES / "capability.valid.json")
        self.assertEqual(item["contract_version"], "1.0")
        self.assertEqual(item["namespace"]["authority"], "BDFS-Blended-Namespace")
        self.assertEqual(item["provenance"]["revision_pin_state"], "observed-unapproved")
        self.assertTrue(validate_capability_descriptor(item)["valid"])
        for key in ("active_assessment", "worker_execution", "network_access", "tool_execution"):
            self.assertIs(item["execution_posture"][key], False)

    def test_evidence_is_untrusted_and_not_verified(self):
        item = self.load_json(FIXTURES / "evidence.valid.json")
        result = validate_evidence_import(item, EVIDENCE_BYTES)
        self.assertTrue(result["digest_verified"])
        self.assertEqual(result["trust_state"], "untrusted-quarantined")
        self.assertEqual(result["verification_state"], "not-verified")
        self.assertFalse(result["writes_performed"])
        self.assertTrue(item["evidence"]["bdfs_uri"].startswith("bdfs://"))

    def test_evidence_digest_matches_fixture_bytes(self):
        item = self.load_json(FIXTURES / "evidence.valid.json")
        self.assertEqual(item["evidence"]["sha256"], hashlib.sha256(EVIDENCE_BYTES).hexdigest())

    def test_schemas_are_versioned_and_closed(self):
        for name in ("capability-descriptor-v1.schema.json", "evidence-import-v1.schema.json"):
            schema = self.load_json(SCHEMAS / name)
            self.assertEqual(schema["$schema"], "https://json-schema.org/draft/2020-12/schema")
            self.assertIs(schema["additionalProperties"], False)
            self.assertIn("contract_version", schema["required"])
            Draft202012Validator.check_schema(schema)

    def test_fixtures_pass_draft_2020_12_validation(self):
        pairs = (
            ("capability-descriptor-v1.schema.json", "capability.valid.json"),
            ("evidence-import-v1.schema.json", "evidence.valid.json"),
        )
        for schema_name, fixture_name in pairs:
            schema = self.load_json(SCHEMAS / schema_name)
            fixture = self.load_json(FIXTURES / fixture_name)
            validator = Draft202012Validator(schema, format_checker=FormatChecker())
            self.assertEqual(list(validator.iter_errors(fixture)), [])

    def test_schema_rejects_execution_enablement_and_path_traversal(self):
        schema = self.load_json(SCHEMAS / "evidence-import-v1.schema.json")
        validator = Draft202012Validator(schema, format_checker=FormatChecker())
        item = self.load_json(FIXTURES / "evidence.valid.json")
        traversal = copy.deepcopy(item)
        traversal["evidence"]["bdfs_uri"] = "bdfs://security-assessments/../secret"
        self.assertTrue(list(validator.iter_errors(traversal)))
        encoded = copy.deepcopy(item)
        encoded["evidence"]["bdfs_uri"] = "bdfs://security-assessments/%2e%2e/secret"
        self.assertTrue(list(validator.iter_errors(encoded)))
        descriptor_schema = self.load_json(SCHEMAS / "capability-descriptor-v1.schema.json")
        descriptor_validator = Draft202012Validator(descriptor_schema)
        descriptor = self.load_json(FIXTURES / "capability.valid.json")
        descriptor["execution_posture"]["active_assessment"] = True
        self.assertTrue(list(descriptor_validator.iter_errors(descriptor)))

    def test_external_verified_claim_cannot_upgrade_trust(self):
        item = self.load_json(FIXTURES / "evidence.valid.json")
        item["trust"]["reported_verified"] = True
        result = validate_evidence_import(item, EVIDENCE_BYTES)
        self.assertEqual(result["trust_state"], "untrusted-quarantined")
        self.assertEqual(result["verification_state"], "not-verified")

    def test_evidence_size_is_bounded(self):
        item = self.load_json(FIXTURES / "evidence.valid.json")
        with self.assertRaisesRegex(ValueError, "10 MiB"):
            validate_evidence_import(item, b"x" * (10 * 1024 * 1024 + 1))

    def test_timezone_is_required(self):
        item = self.load_json(FIXTURES / "evidence.valid.json")
        item["assessment"]["started_at"] = "2026-01-01T00:00:00"
        with self.assertRaisesRegex(ValueError, "timezone"):
            validate_evidence_import(item, EVIDENCE_BYTES)

    def test_wrong_digest_is_rejected(self):
        item = self.load_json(FIXTURES / "evidence.valid.json")
        with self.assertRaisesRegex(ValueError, "digest mismatch"):
            validate_evidence_import(item, EVIDENCE_BYTES + b"tampered")

    def test_unknown_fields_are_rejected(self):
        item = self.load_json(FIXTURES / "evidence.valid.json")
        item["unexpected"] = "must not pass"
        with self.assertRaisesRegex(ValueError, "unknown fields"):
            validate_evidence_import(item, EVIDENCE_BYTES)

    def test_unobserved_source_revision_is_rejected(self):
        item = self.load_json(FIXTURES / "evidence.valid.json")
        item["source"]["revision"] = "f" * 40
        with self.assertRaisesRegex(ValueError, "not in the observed lineage"):
            validate_evidence_import(item, EVIDENCE_BYTES)

    def test_execution_cannot_be_enabled_in_descriptor(self):
        item = self.load_json(FIXTURES / "capability.valid.json")
        item["execution_posture"]["active_assessment"] = True
        with self.assertRaisesRegex(ValueError, "execution posture"):
            validate_capability_descriptor(item)

    def test_loader_rejects_bdfs_path_traversal(self):
        item = self.load_json(FIXTURES / "evidence.valid.json")
        item["evidence"]["bdfs_uri"] = "bdfs://security-assessments/../secret"
        with self.assertRaisesRegex(ValueError, "canonical BDFS logical URI"):
            validate_evidence_import(item, EVIDENCE_BYTES)
        item["evidence"]["bdfs_uri"] = "bdfs://security-assessments/%2e%2e/secret"
        with self.assertRaisesRegex(ValueError, "canonical BDFS logical URI"):
            validate_evidence_import(item, EVIDENCE_BYTES)


if __name__ == "__main__":
    unittest.main()
