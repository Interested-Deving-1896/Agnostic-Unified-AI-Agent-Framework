import json
import unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
SCHEMA=json.loads((ROOT/"schemas/public-provider-discovery.schema.json").read_text())
FIXTURE=json.loads((ROOT/"fixtures/public-provider-discovery.json").read_text())
class PublicProviderDiscoveryTests(unittest.TestCase):
    def test_only_public_documentation_is_allowed(self):
        self.assertEqual(FIXTURE["allowed_capabilities"],["read_public_documentation"])
        self.assertEqual(FIXTURE["default_policy"]["effect"],"deny")
        self.assertFalse(FIXTURE["default_policy"]["execution_enabled"])
    def test_all_external_mutations_are_denied(self):
        denied=set(FIXTURE["denied_capabilities"])
        expected={"create_or_modify_legal_entity","submit_incorporation_or_government_filing","raise_funds","accept_or_disburse_donations","pay_out_funds","place_or_cancel_trade","deposit_or_withdraw_assets","initiate_payments","publish_content","pin_content","create_paid_storage_deal","delete_provider_content"}
        self.assertTrue(expected.issubset(denied))
    def test_provider_sources_cover_requested_domains(self):
        roles={x["domain_role"] for x in FIXTURE["sources"]}
        self.assertTrue({"business_service","affiliate_registry","fiscal_host_platform","exchange","content_addressing","storage_market","node_implementation"}.issubset(roles))
    def test_schema_is_draft_2020_12(self):
        self.assertEqual(SCHEMA["$schema"],"https://json-schema.org/draft/2020-12/schema")
if __name__=="__main__": unittest.main()
