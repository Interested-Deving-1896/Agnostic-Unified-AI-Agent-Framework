#!/usr/bin/env python3
"""Validate the canonical crypto research artifact schema and its minimal fixture."""

from __future__ import annotations

import json
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[1]
SCHEMA_PATH = ROOT / "schemas" / "crypto-research-artifact.schema.json"
FIXTURE_PATH = ROOT / "fixtures" / "crypto-research-artifact-minimal.json"


def load_json(path: Path):
    with path.open("r", encoding="utf-8") as stream:
        return json.load(stream)


def main() -> int:
    schema = load_json(SCHEMA_PATH)
    fixture = load_json(FIXTURE_PATH)

    Draft202012Validator.check_schema(schema)
    validator = Draft202012Validator(schema, format_checker=FormatChecker())
    errors = sorted(validator.iter_errors(fixture), key=lambda error: list(error.path))

    if errors:
        for error in errors:
            location = ".".join(str(part) for part in error.path) or "<root>"
            print(f"{FIXTURE_PATH.relative_to(ROOT)}:{location}: {error.message}")
        return 1

    print("Schema is valid; minimal provenance fixture conforms.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
