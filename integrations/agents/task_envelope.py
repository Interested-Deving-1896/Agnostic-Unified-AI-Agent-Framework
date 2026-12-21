"""Offline validation for non-executable agent task envelopes."""
from __future__ import annotations

from datetime import datetime
from typing import Any

from jsonschema import Draft202012Validator, FormatChecker


def validate_task_envelope(document: Any, schema: dict[str, Any]) -> dict[str, Any]:
    """Validate a proposed task without evaluating policy or executing it."""
    validator = Draft202012Validator(schema, format_checker=FormatChecker())
    errors = sorted(validator.iter_errors(document), key=lambda error: list(error.path))
    if errors:
        first = errors[0]
        location = ".".join(str(part) for part in first.path) or "$"
        raise ValueError(f"invalid task envelope at {location}: {first.message}")

    created = datetime.fromisoformat(document["created_at"].replace("Z", "+00:00"))
    deadline = datetime.fromisoformat(document["deadline"].replace("Z", "+00:00"))
    if created.utcoffset() is None or deadline.utcoffset() is None:
        raise ValueError("created_at and deadline must include timezone offsets")
    if deadline <= created:
        raise ValueError("deadline must be later than created_at")

    # Inputs must remain within the task tenant's namespace root.
    root = f"bdfs://{document['tenant_id']}"
    for item in document["inputs"]:
        uri = item["uri"]
        if uri != root and not uri.startswith(root + "/"):
            raise ValueError("input URI is outside the task tenant namespace")
    return document
