"""Pure validation and adapter interface for a future BDFS gateway.

This module performs no I/O and deliberately contains no transport or daemon
client. A production adapter must authenticate the principal, obtain a fresh
policy decision, enforce namespace ownership, and persist audit records before
it may call a provider.
"""
from __future__ import annotations

import json
import re
import uuid
from typing import Any, Protocol
from urllib.parse import urlsplit

MAX_REQUEST_BYTES = 1_048_576
MAX_CONTENT_BYTES = 10 * 1024 * 1024
MIN_DEADLINE_MS = 1
MAX_DEADLINE_MS = 300_000

_READ_CAPABILITY = {
    "read": "namespace.read",
    "stat": "namespace.read",
}
_WRITE_CAPABILITY = {
    "create": "namespace.write",
    "write": "namespace.write",
}
_SUPPORTED_OPERATIONS = frozenset((*_READ_CAPABILITY, *_WRITE_CAPABILITY))
_URI = re.compile(r"^bdfs://[A-Za-z0-9._~-]+(?:/[A-Za-z0-9._~!$&'()*+,;=:@-]+)*$")


class GatewayContractError(ValueError):
    """A request or response violates the BDFS gateway contract."""


class ProviderAdapter(Protocol):
    """Transport boundary; implementations are separately reviewed and injected."""

    def exchange(self, request: dict[str, Any], *, timeout_ms: int) -> dict[str, Any]:
        """Exchange one validated envelope with a provider."""


def _canonical_uri(uri: Any) -> bool:
    if not isinstance(uri, str) or not _URI.fullmatch(uri):
        return False
    parsed = urlsplit(uri)
    try:
        port = parsed.port
    except ValueError:
        return False
    return (
        bool(parsed.netloc)
        and parsed.username is None
        and parsed.password is None
        and port is None
        and not parsed.query
        and not parsed.fragment
        and all(part not in {".", ".."} for part in parsed.path.split("/") if part)
    )


def _within_owned_prefix(uri: str, prefixes: tuple[str, ...]) -> bool:
    return any(uri == prefix.rstrip("/") or uri.startswith(prefix.rstrip("/") + "/")
               for prefix in prefixes)


def validate_gateway_request(
    request: Any,
    *,
    principal_id: str,
    capabilities: set[str] | frozenset[str],
    owned_uri_prefixes: tuple[str, ...],
) -> dict[str, Any]:
    """Validate identity context, operation, capability, ownership and bounds.

    The principal/capability/ownership arguments must come from a trusted
    authentication and policy layer, never from fields supplied by the caller.
    """
    if not isinstance(principal_id, str) or not principal_id.strip() or len(principal_id) > 256:
        raise GatewayContractError("authenticated principal is required")
    if not isinstance(request, dict):
        raise GatewayContractError("request must be an object")
    allowed = {"contract_version", "request_id", "operation", "resource", "deadline_ms"}
    if set(request) - allowed:
        raise GatewayContractError("request contains unsupported top-level fields")
    if request.get("contract_version") != "1.0":
        raise GatewayContractError("unsupported contract_version")
    try:
        uuid.UUID(request.get("request_id", ""))
    except (ValueError, TypeError, AttributeError):
        raise GatewayContractError("request_id must be a UUID") from None

    operation = request.get("operation")
    if operation not in _SUPPORTED_OPERATIONS:
        raise GatewayContractError("operation is not yet supported by the gateway contract")
    resource = request.get("resource")
    if not isinstance(resource, dict):
        raise GatewayContractError("resource must be an object")
    resource_allowed = {"uri", "resource_type", "content_type", "expected_version", "content_base64", "metadata"}
    if set(resource) - resource_allowed:
        raise GatewayContractError("resource contains unsupported fields")
    uri = resource.get("uri")
    if not _canonical_uri(uri):
        raise GatewayContractError("resource URI is not canonical")
    if not owned_uri_prefixes or not _within_owned_prefix(uri, owned_uri_prefixes):
        raise GatewayContractError("principal does not own the requested namespace URI")

    required = _READ_CAPABILITY.get(operation) or _WRITE_CAPABILITY[operation]
    if required not in capabilities:
        raise GatewayContractError(f"{required} capability is required")
    metadata = resource.get("metadata", {})
    if not isinstance(metadata, dict):
        raise GatewayContractError("resource metadata must be an object")
    if operation in _WRITE_CAPABILITY and metadata.get("trust_state") == "untrusted-quarantined":
        if "namespace.quarantine" not in capabilities:
            raise GatewayContractError("namespace.quarantine capability is required")

    if operation == "create" and "expected_version" in resource:
        raise GatewayContractError("create is create-only and must not carry expected_version")
    if operation == "write" and not resource.get("expected_version"):
        raise GatewayContractError("write requires expected_version; use create for create-only writes")
    if operation in _WRITE_CAPABILITY:
        encoded = resource.get("content_base64")
        if not isinstance(encoded, str):
            raise GatewayContractError("content_base64 is required for mutations")
        # Bound encoded length before decoding; this avoids allocating an
        # attacker-controlled decoded buffer.
        if len(encoded) > ((MAX_CONTENT_BYTES + 2) // 3) * 4:
            raise GatewayContractError("content exceeds the maximum size")
        import base64
        try:
            decoded = base64.b64decode(encoded, validate=True)
        except (ValueError, TypeError):
            raise GatewayContractError("content_base64 is invalid") from None
        if len(decoded) > MAX_CONTENT_BYTES:
            raise GatewayContractError("content exceeds the maximum size")

    deadline = request.get("deadline_ms", 30_000)
    if not isinstance(deadline, int) or isinstance(deadline, bool) or not MIN_DEADLINE_MS <= deadline <= MAX_DEADLINE_MS:
        raise GatewayContractError("deadline_ms is outside the permitted range")
    try:
        size = len(json.dumps(request, separators=(",", ":"), ensure_ascii=True).encode("utf-8"))
    except (TypeError, ValueError):
        raise GatewayContractError("request is not JSON serializable") from None
    if size > MAX_REQUEST_BYTES:
        raise GatewayContractError("request exceeds the maximum envelope size")
    return {"principal_id": principal_id, "operation": operation, "uri": uri,
            "request_id": request["request_id"], "deadline_ms": deadline}


def validate_gateway_response(response: Any, *, request_id: str) -> dict[str, Any]:
    """Reject malformed, mismatched, or unaudited provider responses."""
    if not isinstance(response, dict):
        raise GatewayContractError("provider response must be an object")
    allowed = {"contract_version", "request_id", "status", "resource", "version",
               "effective_layer", "provenance", "error", "audit_correlation_id"}
    if set(response) - allowed:
        raise GatewayContractError("provider response contains unsupported fields")
    if response.get("contract_version") != "1.0" or response.get("request_id") != request_id:
        raise GatewayContractError("provider response contract or request_id mismatch")
    if response.get("status") not in {"ok", "not_found", "denied", "conflict", "unsupported",
                                      "unavailable", "invalid", "error"}:
        raise GatewayContractError("provider response status is invalid")
    audit_id = response.get("audit_correlation_id")
    if not isinstance(audit_id, str) or not audit_id.strip() or len(audit_id) > 256:
        raise GatewayContractError("provider response is missing its audit correlation ID")
    if response["status"] == "ok":
        if "error" in response:
            raise GatewayContractError("successful response must not contain error")
    else:
        error = response.get("error")
        if not isinstance(error, dict) or not isinstance(error.get("code"), str) or not isinstance(error.get("message"), str):
            raise GatewayContractError("non-success response requires a typed error")
    return response


class BDFSGateway(Protocol):
    """Production-facing interface, not an implementation or authorization grant."""

    def execute(
        self,
        request: dict[str, Any],
        *,
        principal_id: str,
        capabilities: set[str] | frozenset[str],
        owned_uri_prefixes: tuple[str, ...],
    ) -> dict[str, Any]:
        """Authorize, validate, exchange, validate response, and audit one request."""
