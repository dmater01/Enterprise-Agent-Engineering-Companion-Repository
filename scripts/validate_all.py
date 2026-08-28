#!/usr/bin/env python3
"""Run all offline companion validation gates."""

from __future__ import annotations

from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
COMMANDS = [
    [sys.executable, "-m", "unittest", "discover", "-s", "tests", "-v"],
    [sys.executable, "validators/canonical-objects/validate_ids.py"],
    [sys.executable, "validators/schemas/validate_action_contract.py"],
    [sys.executable, "validators/schemas/validate_receipts.py"],
    [sys.executable, "validators/links/check_internal_links.py"],
    [sys.executable, "validators/examples/check_examples.py"],
    [sys.executable, "validators/scan_secrets.py"],
]


def main() -> int:
    for command in COMMANDS:
        print("+", " ".join(command), flush=True)
        completed = subprocess.run(command, cwd=ROOT, check=False)
        if completed.returncode:
            return completed.returncode
    print("companion validation: PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
