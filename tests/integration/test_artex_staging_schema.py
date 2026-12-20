"""Schema parity checks for deterministic ARTEX staging plans."""
import copy
import json
import pathlib
import unittest

from jsonschema import Draft202012Validator, FormatChecker

from integrations.artex.staging import plan_evidence_staging

ROOT = pathlib.Path(__file__).resolve().parents[2]
BASE = ROOT / "integrations" / "artex"


class ArtexStagingSchemaTests(unittest.TestCase):
    def test_generated_plan_matches_closed_schema(self):
        record = json.loads((BASE / "fixtures" / "evidence.valid.json").read_text(encoding="utf-8"))
        evidence = (BASE / "fixtures" / "evidence-01.txt").read_bytes()
        schema = json.loads((BASE / "schemas" / "evidence-staging-plan-v1.schema.json").read_text(encoding="utf-8"))
        Draft202012Validator.check_schema(schema)
        plan = plan_evidence_staging(copy.deepcopy(record), evidence, request_id="schema-test-001")
        errors = list(Draft202012Validator(schema, format_checker=FormatChecker()).iter_errors(plan))
        self.assertEqual(errors, [])

    def test_schema_rejects_execution_or_traversal_mutation(self):
        record = json.loads((BASE / "fixtures" / "evidence.valid.json").read_text(encoding="utf-8"))
        evidence = (BASE / "fixtures" / "evidence-01.txt").read_bytes()
        schema = json.loads((BASE / "schemas" / "evidence-staging-plan-v1.schema.json").read_text(encoding="utf-8"))
        validator = Draft202012Validator(schema, format_checker=FormatChecker())
        plan = plan_evidence_staging(copy.deepcopy(record), evidence, request_id="schema-test-002")
        unsafe = copy.deepcopy(plan)
        unsafe["execution"]["writes_performed"] = True
        self.assertTrue(list(validator.iter_errors(unsafe)))
        unsafe = copy.deepcopy(plan)
        unsafe["destination_uri"] = "bdfs://workspace/../escape"
        self.assertTrue(list(validator.iter_errors(unsafe)))


if __name__ == "__main__":
    unittest.main()
