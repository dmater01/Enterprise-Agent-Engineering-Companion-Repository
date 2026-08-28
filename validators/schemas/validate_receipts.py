#!/usr/bin/env python3
"""Validate deterministic effect-receipt binding against a demo receiver."""

from __future__ import annotations

import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from scripts.run_lab import run  # noqa: E402


def validate(result: dict[str, object]) -> list[str]:
    receipt = result.get("effect_receipt")
    if not isinstance(receipt, dict):
        return ["effect receipt missing"]
    errors: list[str] = []
    required = {"operation_id", "idempotency_key", "target_resource", "effect_digest", "receiver_sequence"}
    if set(receipt) != required:
        errors.append("effect receipt has missing or unknown fields")
    if not str(receipt.get("effect_digest", "")).startswith("sha256:"):
        errors.append("effect receipt digest is invalid")
    if result.get("journal_state") != "RECONCILED":
        errors.append("receipt was not reconciled")
    return errors


if __name__ == "__main__":
    result = run(ROOT / "labs/chapter-01/scenario.json")
    problems = validate(result)
    if problems:
        raise SystemExit("\n".join(problems))
    print("effect receipt and reconciliation: PASS")

