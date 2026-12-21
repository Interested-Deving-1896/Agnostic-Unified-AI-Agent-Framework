"""Offline adversarial tests for proposed agent task envelopes."""
import json
import pathlib
import unittest
from copy import deepcopy

from jsonschema import Draft202012Validator

from integrations.agents.task_envelope import validate_task_envelope

ROOT = pathlib.Path(__file__).resolve().parents[2]
SCHEMA = ROOT / "schemas" / "agent-task-envelope-v1.schema.json"

VALID = {
    "envelope_version": "1.0",
    "task_id": "task.demo-001",
    "tenant_id": "tenant-demo",
    "agent_id": "agent.reference",
    "created_at": "2026-12-21T10:00:00Z",
    "deadline": "2026-12-21T10:30:00Z",
    "state": "proposed",
    "intent": {"kind": "research", "summary": "Prepare a bounded offline summary."},
    "inputs": [{
        "uri": "bdfs://tenant-demo/workspace/source.txt",
        "trust_state": "untrusted-quarantined",
        "sha256": "a" * 64
    }],
    "requested_capabilities": ["research.read"],
    "authorization": {"decision": "not_evaluated", "evaluated": False, "grant_reference": None},
    "execution": {"enabled": False, "dispatch_requested": False, "runtime_profile": "none"},
    "correlation_id": "corr.demo-001"
}


class AgentTaskEnvelopeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.schema = json.loads(SCHEMA.read_text(encoding="utf-8"))
        Draft202012Validator.check_schema(cls.schema)

    def test_valid_task_is_proposal_only(self):
        self.assertEqual(validate_task_envelope(deepcopy(VALID), self.schema)["state"], "proposed")

    def test_execution_and_authorization_cannot_be_enabled(self):
        for section, key, value in (
            ("execution", "enabled", True),
            ("execution", "dispatch_requested", True),
            ("authorization", "evaluated", True),
            ("authorization", "decision", "allow"),
            ("state", None, "queued"),
        ):
            changed = deepcopy(VALID)
            if key is None:
                changed[section] = value
            else:
                changed[section][key] = value
            with self.subTest(section=section, key=key):
                with self.assertRaises(ValueError):
                    validate_task_envelope(changed, self.schema)

    def test_rejects_cross_tenant_and_traversal_inputs(self):
        for uri in ("bdfs://tenant-other/private", "bdfs://tenant-demo/../other", "file:///tmp/data"):
            changed = deepcopy(VALID)
            changed["inputs"][0]["uri"] = uri
            with self.subTest(uri=uri):
                with self.assertRaises(ValueError):
                    validate_task_envelope(changed, self.schema)

    def test_rejects_expired_or_timezone_naive_deadlines(self):
        for deadline in ("2026-12-21T09:59:00Z", "2026-12-21T10:30:00"):
            changed = deepcopy(VALID)
            changed["deadline"] = deadline
            with self.subTest(deadline=deadline):
                with self.assertRaises(ValueError):
                    validate_task_envelope(changed, self.schema)

    def test_rejects_unknown_fields_and_invalid_digest(self):
        changed = deepcopy(VALID)
        changed["execution"]["shell"] = True
        with self.assertRaises(ValueError):
            validate_task_envelope(changed, self.schema)
        changed = deepcopy(VALID)
        changed["inputs"][0]["sha256"] = "not-a-digest"
        with self.assertRaises(ValueError):
            validate_task_envelope(changed, self.schema)


if __name__ == "__main__":
    unittest.main()
