"""Offline tests for the BDFS production-gateway boundary."""
import base64
import uuid
import unittest

from integrations.bdfs.gateway_contract import (
    GatewayContractError,
    validate_gateway_request,
    validate_gateway_response,
)


class BDFSGatewayContractTests(unittest.TestCase):
    def setUp(self):
        self.uri = "bdfs://agents/workspaces/agent-01/state.json"
        self.request = {
            "contract_version": "1.0",
            "request_id": str(uuid.uuid4()),
            "operation": "create",
            "resource": {
                "uri": self.uri,
                "content_base64": base64.b64encode(b"initial").decode("ascii"),
                "metadata": {},
            },
        }
        self.context = {
            "principal_id": "agent:agent-01",
            "capabilities": {"namespace.write", "namespace.read"},
            "owned_uri_prefixes": ("bdfs://agents/workspaces/agent-01",),
        }

    def validate(self, request=None, **overrides):
        context = {**self.context, **overrides}
        return validate_gateway_request(request or self.request, **context)

    def test_valid_create_returns_trusted_context_not_caller_identity(self):
        result = self.validate()
        self.assertEqual(result["principal_id"], "agent:agent-01")
        self.assertEqual(result["uri"], self.uri)
        self.assertEqual(result["operation"], "create")

    def test_rejects_missing_identity_and_capability(self):
        with self.assertRaises(GatewayContractError):
            self.validate(principal_id="")
        with self.assertRaises(GatewayContractError):
            self.validate(capabilities=set())

    def test_rejects_cross_namespace_access_and_path_traversal(self):
        other = {**self.request, "resource": {**self.request["resource"], "uri": "bdfs://agents/workspaces/agent-02/secret"}}
        with self.assertRaises(GatewayContractError):
            self.validate(other)
        escaped = {**self.request, "resource": {**self.request["resource"], "uri": "bdfs://agents/../secret"}}
        with self.assertRaises(GatewayContractError):
            self.validate(escaped)

    def test_write_requires_expected_version_and_create_is_create_only(self):
        update = {**self.request, "operation": "write"}
        with self.assertRaises(GatewayContractError):
            self.validate(update)
        update["resource"] = {**update["resource"], "expected_version": "a" * 64}
        self.assertEqual(self.validate(update)["operation"], "write")
        create_with_version = {**self.request, "resource": {**self.request["resource"], "expected_version": "a" * 64}}
        with self.assertRaises(GatewayContractError):
            self.validate(create_with_version)

    def test_quarantine_requires_independent_capability(self):
        quarantined = {**self.request, "resource": {**self.request["resource"], "metadata": {"trust_state": "untrusted-quarantined"}}}
        with self.assertRaises(GatewayContractError):
            self.validate(quarantined)
        self.assertEqual(self.validate(quarantined, capabilities={"namespace.write", "namespace.quarantine"})["operation"], "create")

    def test_rejects_oversized_content_and_invalid_deadline(self):
        oversized = {**self.request, "resource": {**self.request["resource"], "content_base64": base64.b64encode(b"x" * (10 * 1024 * 1024 + 1)).decode("ascii")}}
        with self.assertRaises(GatewayContractError):
            self.validate(oversized)
        bad_deadline = {**self.request, "deadline_ms": 0}
        with self.assertRaises(GatewayContractError):
            self.validate(bad_deadline)

    def test_response_must_match_request_and_carry_audit_id(self):
        good = {"contract_version": "1.0", "request_id": self.request["request_id"],
                "status": "ok", "audit_correlation_id": "audit:123"}
        self.assertEqual(validate_gateway_response(good, request_id=self.request["request_id"]), good)
        for bad in (
            {**good, "request_id": str(uuid.uuid4())},
            {k: v for k, v in good.items() if k != "audit_correlation_id"},
            {**good, "status": "error"},
        ):
            with self.subTest(bad=bad), self.assertRaises(GatewayContractError):
                validate_gateway_response(bad, request_id=self.request["request_id"])


if __name__ == "__main__":
    unittest.main()
