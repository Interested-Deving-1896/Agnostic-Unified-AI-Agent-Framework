#!/usr/bin/env python3
"""Offline policy tests for read-only public RTR discovery."""
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCHEMA = json.loads((ROOT / "schemas/read-only-payment-discovery.schema.json").read_text())
FIXTURE = json.loads((ROOT / "fixtures/read-only-payment-discovery.json").read_text())

class ReadOnlyPaymentDiscoveryTests(unittest.TestCase):
    def test_tool_is_read_only_and_fail_closed(self):
        self.assertEqual(FIXTURE["allowed_capabilities"], ["read_public_documentation"])
        self.assertEqual(FIXTURE["policy"]["default_effect"], "deny")
        self.assertFalse(FIXTURE["policy"]["execution_enabled"])

    def test_financial_and_account_operations_are_denied(self):
        denied = set(FIXTURE["denied_capabilities"])
        self.assertTrue({"read_customer_account_data", "read_balances", "read_transactions",
                         "collect_account_identifiers", "collect_credentials", "link_accounts",
                         "initiate_or_cancel_transfers", "move_funds",
                         "automate_consumer_banking_app"}.issubset(denied))

    def test_participation_does_not_imply_api_access(self):
        self.assertIn("infer_public_api_from_participation", FIXTURE["denied_capabilities"])

    def test_schema_and_fixture_versions_match(self):
        self.assertEqual(SCHEMA["$schema"], "https://json-schema.org/draft/2020-12/schema")
        self.assertEqual(FIXTURE["schema_version"], "1.0.0")
        self.assertEqual(SCHEMA["properties"]["policy"]["properties"]["execution_enabled"]["const"], False)

if __name__ == "__main__":
    unittest.main()
