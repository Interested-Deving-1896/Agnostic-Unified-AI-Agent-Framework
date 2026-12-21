"""Read-only FSA capability catalog loader."""

from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any


DEFAULT_CATALOG = Path(__file__).with_name("catalog.json")
DISABLED_ACTIONS = (
    "execution",
    "workflow_dispatch",
    "provider_writes",
    "repository_mutations",
    "mirror_propagation",
    "merge_release_deploy",
)
SOURCE_STATES = {"open-unmerged-at-inventory", "merged"}
_SHA1 = re.compile(r"^[0-9a-f]{40}$")


class CatalogError(ValueError):
    """Raised when an FSA catalog violates its read-only contract."""


def validate_catalog(catalog: dict[str, Any]) -> None:
    """Validate catalog provenance and enforce the reference-only safety policy."""
    if catalog.get("schema_version") != "1.0.0":
        raise CatalogError("unsupported catalog schema_version")
    if catalog.get("source_of_truth", {}).get("repository") != "Interested-Deving-1896/fork-sync-all":
        raise CatalogError("unexpected FSA source repository")

    capabilities = catalog.get("capabilities")
    if not isinstance(capabilities, list):
        raise CatalogError("capabilities must be a list")

    seen: set[str] = set()
    source_prs: set[int] = set()
    for item in capabilities:
        if not isinstance(item, dict):
            raise CatalogError("capability entries must be objects")
        capability_id = item.get("id")
        if not isinstance(capability_id, str) or not capability_id:
            raise CatalogError("capability id must be a non-empty string")
        if capability_id in seen:
            raise CatalogError(f"duplicate capability id: {capability_id}")
        seen.add(capability_id)

        pr = item.get("source_pull_request")
        if not isinstance(pr, int) or pr <= 0:
            raise CatalogError(f"{capability_id}: invalid source_pull_request")
        source_prs.add(pr)
        expected_url = f"https://github.com/Interested-Deving-1896/fork-sync-all/pull/{pr}"
        if item.get("source_url") != expected_url:
            raise CatalogError(f"{capability_id}: source URL does not match PR identity")
        if item.get("integration_state") != "reference-only":
            raise CatalogError(f"{capability_id}: only reference-only records are supported")

        state = item.get("source_state")
        if state not in SOURCE_STATES:
            raise CatalogError(f"{capability_id}: unsupported source state")
        if state == "merged":
            if item.get("revision_status") != "immutable-merge-commit-pinned":
                raise CatalogError(f"{capability_id}: merged source must have an immutable pin")
            if not isinstance(item.get("source_revision"), str) or not _SHA1.fullmatch(item["source_revision"]):
                raise CatalogError(f"{capability_id}: invalid immutable merge commit")
        elif item.get("revision_status") != "unverified-unpinned":
            raise CatalogError(f"{capability_id}: open source must remain unpinned")

    for profile in catalog.get("provider_profiles", []):
        if not isinstance(profile, dict) or not profile.get("id"):
            raise CatalogError("provider profiles require a non-empty id")
        refs = profile.get("source_pull_requests")
        if not isinstance(refs, list) or not refs or any(ref not in source_prs for ref in refs):
            raise CatalogError(f"{profile.get('id')}: provider profile has unknown source provenance")

    policy = catalog.get("integration_policy", {})
    for action in DISABLED_ACTIONS:
        if policy.get(action) is not False:
            raise CatalogError(f"unsafe policy: {action} must remain disabled")


def load_catalog(path: str | Path | None = None) -> dict[str, Any]:
    """Load and validate the local FSA catalog; never fetch or execute remote sources."""
    catalog_path = Path(path) if path is not None else DEFAULT_CATALOG
    try:
        catalog = json.loads(catalog_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise CatalogError(f"cannot load FSA catalog: {exc}") from exc
    if not isinstance(catalog, dict):
        raise CatalogError("catalog root must be an object")
    validate_catalog(catalog)
    return catalog


def list_capabilities(
    catalog: dict[str, Any],
    *,
    domain: str | None = None,
    source_state: str | None = None,
) -> list[dict[str, Any]]:
    """Return read-only capability descriptors filtered by domain and source state."""
    validate_catalog(catalog)
    if source_state is not None and source_state not in SOURCE_STATES:
        raise CatalogError(f"unsupported source_state: {source_state}")
    return [
        item
        for item in catalog["capabilities"]
        if (domain is None or item.get("domain") == domain)
        and (source_state is None or item.get("source_state") == source_state)
    ]


def get_provider_profiles(catalog: dict[str, Any]) -> list[dict[str, Any]]:
    """Return provider/agent profiles after validating their source provenance."""
    validate_catalog(catalog)
    return list(catalog.get("provider_profiles", []))
