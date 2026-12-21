"""Offline validation helpers for neutral agent capability manifests."""
from __future__ import annotations

from typing import Any

from jsonschema import Draft202012Validator, FormatChecker


def validate_manifest(document: Any, schema: dict[str, Any]) -> dict[str, Any]:
    """Validate a manifest and enforce uniqueness of capability identifiers.

    JSON Schema's uniqueItems compares complete objects, so this helper also
    enforces uniqueness of the capability_id field.
    """
    validator = Draft202012Validator(schema, format_checker=FormatChecker())
    errors = sorted(validator.iter_errors(document), key=lambda error: list(error.path))
    if errors:
        first = errors[0]
        location = ".".join(str(part) for part in first.path) or "$"
        raise ValueError(f"invalid agent manifest at {location}: {first.message}")
    identifiers = [item["capability_id"] for item in document["capabilities"]]
    if len(identifiers) != len(set(identifiers)):
        raise ValueError("capability_id values must be unique within an agent manifest")
    return document
