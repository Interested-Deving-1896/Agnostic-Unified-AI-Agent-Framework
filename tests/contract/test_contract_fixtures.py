"""Structural checks for BDFS contract fixtures; no live mount is exercised."""
import json
import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
FIXTURE = ROOT / "tests/contract/fixtures/conformance-cases.json"
SCHEMA = ROOT / "schemas/bdfs-namespace-provider-v1.schema.json"
OPERATIONS = {"resolve","stat","list","read","create","write","promote","delete","snapshot","provenance"}
STATUSES = {"ok","not_found","denied","conflict","unsupported","unavailable","invalid","error"}
LAYERS = {"btrfs_upper","dwarfs_lower","composite","unknown"}

class ContractFixtureTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.schema = json.loads(SCHEMA.read_text(encoding="utf-8"))
        cls.fixtures = json.loads(FIXTURE.read_text(encoding="utf-8"))

    def test_versioned_request_and_response_schema_exist(self):
        self.assertEqual(self.schema["$schema"], "https://json-schema.org/draft/2020-12/schema")
        self.assertIn("request", self.schema["$defs"])
        self.assertIn("response", self.schema["$defs"])
        for name in ("request", "response"):
            self.assertEqual(self.schema["$defs"][name]["properties"]["contract_version"]["const"], "1.0")

    def test_cases_are_unique_and_well_formed(self):
        cases = self.fixtures["cases"]
        self.assertGreaterEqual(len(cases), 8)
        ids = [case["id"] for case in cases]
        self.assertEqual(len(ids), len(set(ids)))
        for case in cases:
            with self.subTest(case=case["id"]):
                self.assertIn(case["operation"], OPERATIONS)
                self.assertIn(case["expected_status"], STATUSES)
                self.assertIn(case["expected_effective_layer"], LAYERS)
                self.assertTrue(case["uri"].startswith("bdfs://"))
                self.assertTrue(case["purpose"])

    def test_security_and_fail_closed_scenarios_exist(self):
        by_id = {case["id"]: case for case in self.fixtures["cases"]}
        self.assertEqual(by_id["deny-without-capability"]["expected_status"], "denied")
        self.assertEqual(by_id["reject-path-escape"]["expected_status"], "invalid")
        self.assertEqual(by_id["fail-closed-when-bdfs-unavailable"]["expected_status"], "unavailable")

    def test_blend_layer_semantics_are_covered(self):
        by_id = {case["id"]: case for case in self.fixtures["cases"]}
        for case_id in ("upper-layer-precedence","write-to-upper","copy-up-before-mutation","whiteout-lower-delete"):
            self.assertEqual(by_id[case_id]["expected_effective_layer"], "btrfs_upper")
        self.assertEqual(by_id["lower-layer-read-through"]["expected_effective_layer"], "dwarfs_lower")

if __name__ == "__main__":
    unittest.main()
