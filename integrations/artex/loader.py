"""Offline-only ARTEX descriptor and evidence validation.

This module never contacts ARTEX, writes to BDFS, invokes tools, or upgrades
an imported finding to verified. Evidence bytes must be supplied by the caller.
"""
from __future__ import annotations

import hashlib
import json
import pathlib
import re
from datetime import datetime
from typing import Any

BASE = pathlib.Path(__file__).resolve().parent
LINEAGE_PATH = BASE / "source-lineage.json"
REPOSITORIES = {"BaaRai/ARTEX", "Interested-Deving-1896/ARTEX"}
SHA1_RE = re.compile(r"^[0-9a-f]{40}$")
SHA256_RE = re.compile(r"^[0-9a-f]{64}$")
MAX_EVIDENCE_BYTES = 10 * 1024 * 1024
MEDIA_TYPE_RE = re.compile(r"^[a-z0-9.+-]+/[a-z0-9.+-]+$")
# Canonical path segments deliberately exclude percent-encoding and dot segments.
BDFS_URI_RE = re.compile(r"^bdfs://[A-Za-z0-9._~-]+(?:/(?!\.{1,2}(?:/|$))[A-Za-z0-9._~-]+)*$")


def load_lineage() -> dict[str, Any]:
    """Load the checked-in, point-in-time source lineage snapshot."""
    data = json.loads(LINEAGE_PATH.read_text(encoding="utf-8"))
    if data.get("schema_version") != "1.0":
        raise ValueError("unsupported ARTEX lineage schema")
    if data.get("canonical_upstream") != "BaaRai/ARTEX":
        raise ValueError("unexpected ARTEX upstream")
    if data.get("user_fork") != "Interested-Deving-1896/ARTEX":
        raise ValueError("unexpected ARTEX fork")
    return data


def approved_source_revisions() -> dict[str, str]:
    """Return observed immutable revisions; observation is not runtime approval."""
    lineage = load_lineage()
    result = {}
    for item in lineage["repositories"]:
        if item["full_name"] not in REPOSITORIES:
            raise ValueError("unrecognized ARTEX repository")
        revision = item["commit"]
        if not SHA1_RE.fullmatch(revision):
            raise ValueError("invalid ARTEX source revision")
        result[item["full_name"]] = revision
    return result


def _require_object(value: Any, name: str, required: set[str], allowed: set[str]) -> dict:
    if not isinstance(value, dict):
        raise ValueError(f"{name} must be an object")
    if required - value.keys():
        raise ValueError(f"{name} missing required fields: {sorted(required - value.keys())}")
    if value.keys() - allowed:
        raise ValueError(f"{name} has unknown fields: {sorted(value.keys() - allowed)}")
    return value


def validate_capability_descriptor(record: dict) -> dict:
    """Validate the deliberately non-executable capability descriptor."""
    _require_object(record, "descriptor",
                    {"contract_version", "source", "capability", "execution_posture", "namespace", "provenance"},
                    {"contract_version", "source", "capability", "execution_posture", "namespace", "provenance"})
    if record["contract_version"] != "1.0":
        raise ValueError("unsupported descriptor contract")
    source = _require_object(record["source"], "source", {"repository", "revision", "license"},
                             {"repository", "revision", "license"})
    if source["repository"] not in REPOSITORIES or source["revision"] != approved_source_revisions()[source["repository"]]:
        raise ValueError("descriptor source is not in the observed lineage snapshot")
    if source["license"] != "AGPL-3.0":
        raise ValueError("unexpected ARTEX license declaration")
    cap = _require_object(record["capability"], "capability", {"id", "kind", "export_formats"},
                          {"id", "kind", "export_formats"})
    if cap["id"] != "artex.security-assessment" or cap["kind"] != "external-assessment-producer":
        raise ValueError("unexpected ARTEX capability")
    if not isinstance(cap["export_formats"], list) or not cap["export_formats"] or len(cap["export_formats"]) != len(set(cap["export_formats"])) or not set(cap["export_formats"]) <= {"json", "jsonl", "sarif"}:
        raise ValueError("unsupported export format")
    posture = _require_object(record["execution_posture"], "execution_posture",
                              {"descriptor_only", "evidence_import", "active_assessment", "worker_execution", "network_access", "tool_execution"},
                              {"descriptor_only", "evidence_import", "active_assessment", "worker_execution", "network_access", "tool_execution"})
    if posture != {"descriptor_only": True, "evidence_import": "offline-only", "active_assessment": False,
                   "worker_execution": False, "network_access": False, "tool_execution": False}:
        raise ValueError("ARTEX execution posture must remain offline and non-executing")
    if record["namespace"] != {"authority": "BDFS-Blended-Namespace", "external_graph_ids_are_provenance_only": True}:
        raise ValueError("BDFS must remain namespace authority")
    if record["provenance"] != {"review_state": "reference-only", "revision_pin_state": "observed-unapproved"}:
        raise ValueError("descriptor provenance must remain unapproved")
    return {"valid": True, "execution_enabled": False, "source_revision_observed": True}


def validate_evidence_import(record: dict, evidence_bytes: bytes) -> dict:
    """Validate an offline export envelope and its bytes; always retain quarantine."""
    if not isinstance(evidence_bytes, bytes):
        raise ValueError("evidence must be supplied as bytes")
    if len(evidence_bytes) > MAX_EVIDENCE_BYTES:
        raise ValueError("evidence exceeds the 10 MiB import limit")
    _require_object(record, "evidence import",
                    {"contract_version", "source", "assessment", "finding", "evidence", "trust"},
                    {"contract_version", "source", "assessment", "finding", "evidence", "trust"})
    if record["contract_version"] != "1.0":
        raise ValueError("unsupported evidence contract")
    source = _require_object(record["source"], "source", {"repository", "revision", "task_id"},
                             {"repository", "revision", "task_id"})
    if source["repository"] not in REPOSITORIES or source["revision"] != approved_source_revisions()[source["repository"]]:
        raise ValueError("evidence source is not in the observed lineage snapshot")
    if not isinstance(source["task_id"], str) or not 1 <= len(source["task_id"]) <= 256:
        raise ValueError("invalid task identifier")
    assessment = _require_object(record["assessment"], "assessment", {"status", "started_at", "target_scope"},
                                  {"status", "started_at", "target_scope"})
    if assessment["status"] not in {"planned", "running", "completed", "failed", "cancelled", "unknown"}:
        raise ValueError("invalid assessment status")
    try:
        parsed_timestamp = datetime.fromisoformat(assessment["started_at"].replace("Z", "+00:00"))
    except (TypeError, ValueError):
        raise ValueError("invalid assessment timestamp") from None
    if parsed_timestamp.tzinfo is None:
        raise ValueError("timestamp must include a timezone")
    if not isinstance(assessment["target_scope"], list) or not 1 <= len(assessment["target_scope"]) <= 100:
        raise ValueError("invalid target scope list")
    if any(not isinstance(item, str) or not 1 <= len(item) <= 512 for item in assessment["target_scope"]):
        raise ValueError("invalid target scope entry")
    finding = _require_object(record["finding"], "finding",
                              {"external_id", "title", "severity", "reported_status"},
                              {"external_id", "title", "severity", "reported_status"})
    if not isinstance(finding["external_id"], str) or not 1 <= len(finding["external_id"]) <= 256:
        raise ValueError("invalid external finding identifier")
    if not isinstance(finding["title"], str) or not 1 <= len(finding["title"]) <= 512:
        raise ValueError("invalid finding title")
    if finding["severity"] not in {"informational", "low", "medium", "high", "critical", "unknown"}:
        raise ValueError("invalid finding severity")
    if finding["reported_status"] not in {"open", "accepted", "fixed", "retested", "false-positive", "unknown"}:
        raise ValueError("invalid reported finding status")
    evidence = _require_object(record["evidence"], "evidence",
                               {"media_type", "sha256", "bdfs_uri", "origin"},
                               {"media_type", "sha256", "bdfs_uri", "origin"})
    if not isinstance(evidence["media_type"], str) or not MEDIA_TYPE_RE.fullmatch(evidence["media_type"]):
        raise ValueError("invalid evidence media type")
    if not isinstance(evidence["sha256"], str) or not SHA256_RE.fullmatch(evidence["sha256"]):
        raise ValueError("invalid evidence digest")
    if not isinstance(evidence["bdfs_uri"], str) or not BDFS_URI_RE.fullmatch(evidence["bdfs_uri"]):
        raise ValueError("evidence must reference a canonical BDFS logical URI")
    if evidence["origin"] != "user-supplied-offline-export":
        raise ValueError("evidence origin must be an offline user-supplied export")
    actual = hashlib.sha256(evidence_bytes).hexdigest()
    if actual != evidence["sha256"]:
        raise ValueError("evidence digest mismatch")
    trust = _require_object(record["trust"], "trust",
                            {"state", "reported_verified", "verification_state"},
                            {"state", "reported_verified", "verification_state"})
    if trust["state"] != "untrusted-quarantined" or trust["verification_state"] != "not-verified":
        raise ValueError("imported evidence must remain quarantined and unverified")
    return {"valid": True, "digest_verified": True, "trust_state": "untrusted-quarantined",
            "verification_state": "not-verified", "namespace_uri": evidence["bdfs_uri"],
            "writes_performed": False, "network_access": False}
