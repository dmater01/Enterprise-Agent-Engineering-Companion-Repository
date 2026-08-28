#!/usr/bin/env python3
"""Validate mapped canonical object identity without modifying the book registry."""

from __future__ import annotations

import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[2]


def validate() -> list[str]:
    errors: list[str] = []
    manifest = json.loads((ROOT / "manifests/asset-provenance.json").read_text(encoding="utf-8"))
    ids = [entry["canonical_object_id"] for entry in manifest["labs"]]
    if len(ids) != 24 or len(set(ids)) != 24:
        errors.append("lab provenance must contain 24 unique canonical identifiers")
    for object_id in ids:
        if re.fullmatch(r"LAB-\d{3}", object_id) is None:
            errors.append(f"invalid lab identifier: {object_id}")
    return errors


if __name__ == "__main__":
    problems = validate()
    if problems:
        raise SystemExit("\n".join(problems))
    print("canonical-object mapping: PASS")

