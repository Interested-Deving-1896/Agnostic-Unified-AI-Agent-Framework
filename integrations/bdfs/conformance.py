"""Offline BDFS provider conformance harness.

This in-memory reference provider is a test double, not a runtime adapter. It
performs no filesystem, network, mount, subprocess, or external provider I/O.
It intentionally supports only create, write, read, and stat so that the
harness cannot be mistaken for a complete production namespace gateway.
"""
from __future__ import annotations

import base64
import hashlib
import re
import uuid
from typing import Any
from urllib.parse import urlsplit

_URI = re.compile(r"^bdfs://[A-Za-z0-9._~-]+(?:/[A-Za-z0-9._~!$&'()*+,;=:@-]+)*$")


def validate_namespace_uri(uri: Any) -> bool:
    """Accept canonical, unencoded BDFS logical URIs only."""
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


class FakeBDFSProvider:
    """Small deterministic provider used exclusively by offline conformance tests."""

    def __init__(self) -> None:
        self._objects: dict[str, dict[str, Any]] = {}

    def execute(
        self,
        request: dict[str, Any],
        *,
        capabilities: set[str] | frozenset[str],
        available: bool = True,
    ) -> dict[str, Any]:
        request_id = request.get("request_id") if isinstance(request, dict) else None
        if not isinstance(request_id, str):
            request_id = str(uuid.uuid4())
        response: dict[str, Any] = {
            "contract_version": "1.0",
            "request_id": request_id,
            "audit_correlation_id": "bdfs-test:" + request_id,
        }

        def fail(status: str, code: str, message: str) -> dict[str, Any]:
            return {**response, "status": status, "error": {
                "code": code, "message": message, "retryable": status == "unavailable"
            }}

        if not available:
            return fail("unavailable", "BDFS_UNAVAILABLE", "BDFS provider is unavailable")
        if not isinstance(request, dict) or request.get("contract_version") != "1.0":
            return fail("invalid", "INVALID_CONTRACT", "Unsupported request contract")
        try:
            uuid.UUID(request_id)
        except (ValueError, TypeError, AttributeError):
            return fail("invalid", "INVALID_REQUEST_ID", "request_id must be a UUID")

        operation = request.get("operation")
        resource = request.get("resource")
        if operation not in {"create", "write", "read", "stat"} or not isinstance(resource, dict):
            return fail("unsupported", "UNSUPPORTED_OPERATION", "Operation is not supported by this test provider")
        uri = resource.get("uri")
        if not validate_namespace_uri(uri):
            return fail("invalid", "INVALID_URI", "BDFS URI is not canonical")
        if operation in {"create", "write"} and "namespace.write" not in capabilities:
            return fail("denied", "CAPABILITY_REQUIRED", "namespace.write capability is required")
        if operation == "read" and "namespace.read" not in capabilities:
            return fail("denied", "CAPABILITY_REQUIRED", "namespace.read capability is required")

        current = self._objects.get(uri)
        metadata = resource.get("metadata", {})
        if not isinstance(metadata, dict):
            return fail("invalid", "INVALID_METADATA", "metadata must be an object")
        quarantined = metadata.get("trust_state") == "untrusted-quarantined"
        if operation in {"create", "write"} and quarantined and "namespace.quarantine" not in capabilities:
            return fail("denied", "QUARANTINE_CAPABILITY_REQUIRED", "namespace.quarantine capability is required")

        if operation == "stat":
            if current is None:
                return fail("not_found", "NOT_FOUND", "Resource does not exist")
            return {**response, "status": "ok", "version": current["version"], "effective_layer": "btrfs_upper"}

        if operation == "read":
            if current is None:
                return fail("not_found", "NOT_FOUND", "Resource does not exist")
            return {**response, "status": "ok", "version": current["version"],
                    "effective_layer": "btrfs_upper", "resource": {
                        "uri": uri, "content_base64": base64.b64encode(current["content"]).decode("ascii"),
                        "metadata": current["metadata"]}}

        if operation == "create" and current is not None:
            return fail("conflict", "ALREADY_EXISTS", "Create-only operation refuses to replace an existing resource")
        expected = resource.get("expected_version")
        if operation == "write" and current is not None and expected != current["version"]:
            return fail("conflict", "VERSION_MISMATCH", "Existing resource requires its exact expected_version")
        if operation == "write" and current is None and expected is not None:
            return fail("conflict", "VERSION_MISMATCH", "expected_version supplied for a missing resource")
        encoded = resource.get("content_base64")
        if not isinstance(encoded, str):
            return fail("invalid", "CONTENT_REQUIRED", "content_base64 is required for writes")
        try:
            content = base64.b64decode(encoded, validate=True)
        except (ValueError, TypeError):
            return fail("invalid", "INVALID_CONTENT", "content_base64 is invalid")
        version = hashlib.sha256(content).hexdigest()
        self._objects[uri] = {"content": content, "version": version, "metadata": dict(metadata)}
        return {**response, "status": "ok", "version": version, "effective_layer": "btrfs_upper"}
