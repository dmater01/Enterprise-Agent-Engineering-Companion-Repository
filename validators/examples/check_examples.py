#!/usr/bin/env python3
"""Compile and execute every governed lab scenario."""

from __future__ import annotations

import compileall
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from scripts.run_lab import run  # noqa: E402


def check() -> list[str]:
    errors: list[str] = []
    if not compileall.compile_dir(ROOT, quiet=1):
        errors.append("Python compilation failed")
    scenarios = sorted((ROOT / "labs").glob("chapter-*/scenario.json"))
    if len(scenarios) != 24:
        errors.append(f"expected 24 scenarios, found {len(scenarios)}")
    for scenario in scenarios:
        try:
            result = run(scenario)
            if result["journal_state"] != "RECONCILED" or result["external_network_effects"] != 0:
                errors.append(f"unexpected result: {scenario}")
        except Exception as exc:  # validation boundary reports the exact failing file
            errors.append(f"{scenario.relative_to(ROOT)}: {exc}")
    return errors


if __name__ == "__main__":
    problems = check()
    if problems:
        raise SystemExit("\n".join(problems))
    print("examples and 24 lab scenarios: PASS")

