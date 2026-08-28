#!/usr/bin/env python3
"""Validate exact-action contract shape and deterministic binding."""

from __future__ import annotations

import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from examples.python.contracts import ActionContract, VerifiedPrincipal  # noqa: E402

REQUIRED = set(ActionContract.__dataclass_fields__)


def validate(contract: ActionContract) -> list[str]:
    errors: list[str] = []
    payload = contract.payload()
    if set(payload) != REQUIRED:
        errors.append("action-contract fields differ from the immutable contract")
    if any(not isinstance(value, str) or not value for value in payload.values()):
        errors.append("every action-contract field must be a non-empty string")
    if not contract.contract_digest.startswith("sha256:") or len(contract.contract_digest) != 71:
        errors.append("contract digest must be sha256:<64 hex characters>")
    return errors


if __name__ == "__main__":
    scenario = json.loads((ROOT / "labs/chapter-01/scenario.json").read_text(encoding="utf-8"))
    value = ActionContract.build(scenario["proposal"], VerifiedPrincipal(**scenario["verified_principal"]))
    problems = validate(value)
    if problems:
        raise SystemExit("\n".join(problems))
    print("exact-action contract: PASS")

