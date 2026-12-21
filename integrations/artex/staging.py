"""Offline ARTEX-to-BDFS evidence staging planner.

This module produces an authorization-ready *plan only*. It does not resolve,
mount, open, create, write, or otherwise contact a BDFS namespace or filesystem.
"""
from __future__ import annotations

import hashlib
import json
import re
from typing import Any

from integrations.artex.loader import validate_evidence_import

BDFS_URI_RE = re.compile(r"^bdfs://[A-Za-z0-9._~-]+(?:/[A-Za-z0-9._~!$&'()*+,;=:@%-]+)*$")
MAX_METADATA_BYTES = 64 * 1024


def _canonical_json(value: Any) -> bytes:
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")


def plan_evidence_staging(record: dict, evidence_bytes: bytes, *, request_id: str) -> dict:
    """Validate supplied evidence and return a deterministic, non-executing plan.

    The request ID is caller-supplied for traceability. No capability token is
    accepted or generated here; authorization belongs to the eventual BDFS
    provider/gateway and must be evaluated again at execution time.
    """
    if not isinstance(request_id, str) or not 1 <= len(request_id) <= 128:
        raise ValueError("request_id must be a non-empty string of at most 128 characters")
    validation = validate_evidence_import(record, evidence_bytes)
    uri = validation["namespace_uri"]
    if not BDFS_URI_RE.fullmatch(uri) or any(part in {".", ".."} for part in uri.split("/")):
        raise ValueError("unsafe BDFS logical URI")

    metadata = {
        "schema_version": "1.0",
        "source_system": "ARTEX",
        "source_repository": record["source"]["repository"],
        "source_revision": record["source"]["revision"],
        "external_task_id": record["source"]["task_id"],
        "external_finding_id": record["finding"]["external_id"],
        "assessment_status": record["assessment"]["status"],
        "assessment_started_at": record["assessment"]["started_at"],
        "declared_target_scope": record["assessment"]["target_scope"],
        "reported_severity": record["finding"]["severity"],
        "reported_status": record["finding"]["reported_status"],
        "reported_verified": record["trust"]["reported_verified"],
        "trust_state": "untrusted-quarantined",
        "verification_state": "not-verified",
        "evidence_sha256": record["evidence"]["sha256"],
        "evidence_media_type": record["evidence"]["media_type"],
        "evidence_origin": "user-supplied-offline-export",
    }
    metadata_bytes = _canonical_json(metadata)
    if len(metadata_bytes) > MAX_METADATA_BYTES:
        raise ValueError("staging metadata exceeds the 64 KiB limit")

    plan_material = {
        "request_id": request_id,
        "operation": "stage-quarantined-evidence",
        "uri": uri,
        "evidence_sha256": record["evidence"]["sha256"],
        "metadata_sha256": hashlib.sha256(metadata_bytes).hexdigest(),
    }
    return {
        "plan_version": "1.0",
        "plan_id": hashlib.sha256(_canonical_json(plan_material)).hexdigest(),
        "request_id": request_id,
        "operation": "stage-quarantined-evidence",
        "namespace_authority": "BDFS-Blended-Namespace",
        "destination_uri": uri,
        "content": {
            "media_type": record["evidence"]["media_type"],
            "byte_length": len(evidence_bytes),
            "sha256": record["evidence"]["sha256"],
            "source": "caller-supplied-bytes",
        },
        "metadata": metadata,
        "required_capabilities": ["namespace.write", "namespace.quarantine"],
        "preconditions": [
            "revalidate authorization at execution time",
            "verify BDFS namespace availability and URI ownership",
            "enforce create-only or explicit expected-version semantics",
            "preserve quarantine and not-verified state",
            "record an audit correlation identifier",
        ],
        "execution": {
            "performed": False,
            "writes_performed": False,
            "filesystem_access": False,
            "network_access": False,
            "provider_calls": False,
            "authorization_granted": False,
        },
    }
