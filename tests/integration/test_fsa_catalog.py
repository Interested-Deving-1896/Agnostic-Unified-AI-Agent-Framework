"""Structural and safety checks for the FSA capability source catalog."""
import json
import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
CATALOG = ROOT / "integrations/fsa/catalog.json"

class FSACatalogTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.catalog = json.loads(CATALOG.read_text(encoding="utf-8"))

    def test_catalog_has_version_and_canonical_source(self):
        self.assertEqual(self.catalog["schema_version"], "1.0.0")
        self.assertEqual(
            self.catalog["source_of_truth"]["repository"],
            "Interested-Deving-1896/fork-sync-all",
        )

    def test_capability_references_are_unique_and_provenanced(self):
        capabilities = self.catalog["capabilities"]
        ids = [item["id"] for item in capabilities]
        self.assertGreaterEqual(len(capabilities), 40)
        self.assertTrue(any(item["source_state"] == "merged" for item in capabilities))
        self.assertEqual(len(ids), len(set(ids)))
        for item in capabilities:
            with self.subTest(capability=item["id"]):
                self.assertIn(item["source_state"], {"open-unmerged-at-inventory", "merged"})
                self.assertEqual(item["integration_state"], "reference-only")
                if item["source_state"] == "merged":
                    self.assertEqual(item["revision_status"], "immutable-merge-commit-pinned")
                    self.assertRegex(item["source_revision"], r"^[0-9a-f]{40}$")
                else:
                    self.assertEqual(item["revision_status"], "unverified-unpinned")
                self.assertTrue(item["source_url"].startswith(
                    "https://github.com/Interested-Deving-1896/fork-sync-all/pull/"
                ))

    def test_provider_profiles_have_source_provenance(self):
        profiles = self.catalog["provider_profiles"]
        self.assertGreaterEqual(len(profiles), 10)
        for profile in profiles:
            with self.subTest(provider=profile["id"]):
                self.assertTrue(profile["source_pull_requests"])
                self.assertTrue(all(isinstance(pr, int) for pr in profile["source_pull_requests"]))

    def test_execution_and_mutation_are_disabled(self):
        policy = self.catalog["integration_policy"]
        for key in (
            "execution", "workflow_dispatch", "provider_writes",
            "repository_mutations", "mirror_propagation",
            "merge_release_deploy",
        ):
            self.assertFalse(policy[key], key)

    def test_fsa_ai_is_downstream_not_an_upstream_engine(self):
        relation = self.catalog["downstream_relationships"][0]
        self.assertEqual(relation["id"], "fsa-ai-downstream")
        self.assertFalse(relation["automatic_sync"])
        self.assertIn("downstream", relation["role"])

    def test_inventory_does_not_claim_exhaustive_coverage(self):
        inventory = self.catalog["inventory_method"]
        self.assertTrue(inventory["counts_overlap"])
        self.assertIn("initial search-derived", inventory["completeness"])

if __name__ == "__main__":
    unittest.main()
