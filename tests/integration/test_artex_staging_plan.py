"""Offline tests for the ARTEX evidence staging-plan boundary."""
import copy
import json
import pathlib
import unittest

from integrations.artex.staging import plan_evidence_staging

ROOT = pathlib.Path(__file__).resolve().parents[2]
BASE = ROOT / "integrations" / "artex"
RECORD = json.loads((BASE / "fixtures" / "evidence.valid.json").read_text(encoding="utf-8"))
EVIDENCE = (BASE / "fixtures" / "evidence-01.txt").read_bytes()


class ArtexStagingPlanTests(unittest.TestCase):
    def test_returns_deterministic_plan_without_writes(self):
        first = plan_evidence_staging(copy.deepcopy(RECORD), EVIDENCE, request_id="test-request-001")
        second = plan_evidence_staging(copy.deepcopy(RECORD), EVIDENCE, request_id="test-request-001")
        self.assertEqual(first, second)
        self.assertEqual(first["namespace_authority"], "BDFS-Blended-Namespace")
        self.assertEqual(first["destination_uri"], RECORD["evidence"]["bdfs_uri"])
        self.assertEqual(first["content"]["sha256"], RECORD["evidence"]["sha256"])
        self.assertEqual(first["metadata"]["trust_state"], "untrusted-quarantined")
        self.assertEqual(first["metadata"]["verification_state"], "not-verified")
        self.assertFalse(first["execution"]["performed"])
        self.assertFalse(first["execution"]["writes_performed"])
        self.assertFalse(first["execution"]["filesystem_access"])
        self.assertFalse(first["execution"]["network_access"])
        self.assertFalse(first["execution"]["provider_calls"])
        self.assertFalse(first["execution"]["authorization_granted"])

    def test_request_id_changes_plan_identity(self):
        a = plan_evidence_staging(copy.deepcopy(RECORD), EVIDENCE, request_id="request-a")
        b = plan_evidence_staging(copy.deepcopy(RECORD), EVIDENCE, request_id="request-b")
        self.assertNotEqual(a["plan_id"], b["plan_id"])

    def test_rejects_empty_request_id(self):
        with self.assertRaisesRegex(ValueError, "request_id"):
            plan_evidence_staging(copy.deepcopy(RECORD), EVIDENCE, request_id="")

    def test_rejects_invalid_evidence_before_planning(self):
        with self.assertRaisesRegex(ValueError, "digest mismatch"):
            plan_evidence_staging(copy.deepcopy(RECORD), EVIDENCE + b"tampered", request_id="request-1")

    def test_rejects_traversal_uri(self):
        record = copy.deepcopy(RECORD)
        record["evidence"]["bdfs_uri"] = "bdfs://workspace/../escape"
        with self.assertRaisesRegex(ValueError, "BDFS logical URI|unsafe"):
            plan_evidence_staging(record, EVIDENCE, request_id="request-1")


if __name__ == "__main__":
    unittest.main()
