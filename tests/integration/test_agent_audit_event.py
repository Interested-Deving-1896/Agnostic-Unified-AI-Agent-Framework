"""Schema and adversarial tests for append-oriented audit events."""
import json
import pathlib
import unittest
from copy import deepcopy

from jsonschema import Draft202012Validator, FormatChecker

ROOT = pathlib.Path(__file__).resolve().parents[2]
SCHEMA = ROOT / "schemas" / "agent-audit-event-v1.schema.json"

VALID = {
    "event_version": "1.0",
    "event_id": "event.demo-001",
    "occurred_at": "2026-12-21T10:05:00Z",
    "tenant_id": "tenant-demo",
    "task_id": "task.demo-001",
    "event_type": "task.proposed",
    "actor": {"kind": "human", "id": "requester"},
    "decision": {"outcome": "not_evaluated", "policy_reference": None},
    "provenance": {"source": "framework.task-envelope", "correlation_id": "corr.demo-001"}
}


class AgentAuditEventTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.schema = json.loads(SCHEMA.read_text(encoding="utf-8"))
        Draft202012Validator.check_schema(cls.schema)
        cls.validator = Draft202012Validator(cls.schema, format_checker=FormatChecker())

    def test_valid_proposal_event(self):
        self.assertEqual(list(self.validator.iter_errors(VALID)), [])

    def test_rejects_unknown_fields_and_missing_correlation(self):
        changed = deepcopy(VALID)
        changed["actor"]["token"] = "must-not-appear"
        self.assertTrue(list(self.validator.iter_errors(changed)))
        changed = deepcopy(VALID)
        del changed["provenance"]["correlation_id"]
        self.assertTrue(list(self.validator.iter_errors(changed)))

    def test_rejects_invalid_event_and_decision_values(self):
        for path, value in ((("event_type",), "shell.executed"), (("decision", "outcome"), "implicit_allow")):
            changed = deepcopy(VALID)
            if len(path) == 1:
                changed[path[0]] = value
            else:
                changed[path[0]][path[1]] = value
            with self.subTest(path=path):
                self.assertTrue(list(self.validator.iter_errors(changed)))


if __name__ == "__main__":
    unittest.main()
