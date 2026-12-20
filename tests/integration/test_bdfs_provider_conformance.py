"""Offline conformance tests for the in-memory BDFS provider test double."""
import base64
import uuid
import unittest

from jsonschema import Draft202012Validator, FormatChecker

from integrations.bdfs.conformance import FakeBDFSProvider, validate_namespace_uri


class BDFSProviderConformanceTests(unittest.TestCase):
    def test_provider_responses_match_bdfs_contract_schema(self):
        root = __import__("pathlib").Path(__file__).resolve().parents[2]
        schema = __import__("json").loads((root / "schemas" / "bdfs-namespace-provider-v1.schema.json").read_text(encoding="utf-8"))
        validator = Draft202012Validator(schema, format_checker=FormatChecker())
        request = self.request("create", content_base64=base64.b64encode(b"contract").decode())
        success = self.provider.execute(request, capabilities={"namespace.write"})
        self.assertEqual(list(validator.iter_errors(success)), [])
        denied = self.provider.execute(self.request("create"), capabilities=set())
        self.assertEqual(list(validator.iter_errors(denied)), [])

    def setUp(self):
        self.provider = FakeBDFSProvider()
        self.uri = "bdfs://agents/workspaces/agent-01/state.json"

    def request(self, operation, **resource):
        return {
            "contract_version": "1.0",
            "request_id": str(uuid.uuid4()),
            "operation": operation,
            "resource": {"uri": self.uri, **resource},
        }

    def test_uri_validation_rejects_traversal_and_encoded_paths(self):
        self.assertTrue(validate_namespace_uri(self.uri))
        for uri in (
            "bdfs://agents/../secret",
            "bdfs://agents/%2e%2e/secret",
            "bdfs://agents/path?query=1",
            "bdfs://agents/path#fragment",
            "bdfs://user@agents/path",
        ):
            with self.subTest(uri=uri):
                self.assertFalse(validate_namespace_uri(uri))

    def test_write_requires_capability_and_fails_closed(self):
        req = self.request("create", content_base64=base64.b64encode(b"hello").decode())
        denied = self.provider.execute(req, capabilities=set())
        self.assertEqual(denied["status"], "denied")
        self.assertEqual(denied["error"]["code"], "CAPABILITY_REQUIRED")
        self.assertNotIn(self.uri, self.provider._objects)

    def test_quarantined_write_requires_separate_quarantine_capability(self):
        req = self.request(
            "create", content_base64=base64.b64encode(b"evidence").decode(),
            metadata={"trust_state": "untrusted-quarantined", "verification_state": "not-verified"},
        )
        denied = self.provider.execute(req, capabilities={"namespace.write"})
        self.assertEqual(denied["status"], "denied")
        accepted = self.provider.execute(req, capabilities={"namespace.write", "namespace.quarantine"})
        self.assertEqual(accepted["status"], "ok")
        self.assertEqual(self.provider._objects[self.uri]["metadata"]["trust_state"], "untrusted-quarantined")

    def test_create_is_create_only_and_write_requires_expected_version(self):
        content = base64.b64encode(b"v1").decode()
        create = self.request("create", content_base64=content)
        created = self.provider.execute(create, capabilities={"namespace.write"})
        self.assertEqual(created["status"], "ok")
        duplicate = self.provider.execute(create, capabilities={"namespace.write"})
        self.assertEqual(duplicate["status"], "conflict")

        stale = self.request("write", content_base64=base64.b64encode(b"v2").decode(), expected_version="0" * 64)
        self.assertEqual(self.provider.execute(stale, capabilities={"namespace.write"})["status"], "conflict")
        update = self.request("write", content_base64=base64.b64encode(b"v2").decode(), expected_version=created["version"])
        updated = self.provider.execute(update, capabilities={"namespace.write"})
        self.assertEqual(updated["status"], "ok")
        self.assertNotEqual(updated["version"], created["version"])

    def test_unavailable_provider_never_falls_back_or_writes(self):
        req = self.request("create", content_base64=base64.b64encode(b"hello").decode())
        result = self.provider.execute(req, capabilities={"namespace.write"}, available=False)
        self.assertEqual(result["status"], "unavailable")
        self.assertTrue(result["error"]["retryable"])
        self.assertNotIn(self.uri, self.provider._objects)

    def test_successful_operations_emit_audit_correlation(self):
        req = self.request("create", content_base64=base64.b64encode(b"hello").decode())
        result = self.provider.execute(req, capabilities={"namespace.write"})
        self.assertEqual(result["status"], "ok")
        self.assertEqual(result["audit_correlation_id"], "bdfs-test:" + req["request_id"])

    def test_read_requires_its_own_capability(self):
        create = self.request("create", content_base64=base64.b64encode(b"hello").decode())
        self.provider.execute(create, capabilities={"namespace.write"})
        read = self.request("read")
        self.assertEqual(self.provider.execute(read, capabilities=set())["status"], "denied")
        self.assertEqual(self.provider.execute(read, capabilities={"namespace.read"})["status"], "ok")


if __name__ == "__main__":
    unittest.main()
