#!/usr/bin/env python3
"""Verify the companion maps to the unchanged book source baseline."""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def validate(book_root: Path) -> list[str]:
    lock = json.loads((ROOT / "manifests/book-source-lock.json").read_text(encoding="utf-8"))
    errors: list[str] = []
    assembled = book_root / lock["canonical_assembled_markdown"]["path"]
    if not assembled.is_file():
        errors.append(f"canonical assembled Markdown missing: {assembled}")
    elif sha256(assembled) != lock["canonical_assembled_markdown"]["sha256"]:
        errors.append("canonical assembled Markdown hash mismatch")
    for item in lock["chapters"]:
        source = book_root / item["path"]
        if not source.is_file():
            errors.append(f"chapter source missing: {source}")
        elif sha256(source) != item["sha256"]:
            errors.append(f"chapter source hash mismatch: {item['path']}")
    return errors


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Optionally verify companion mappings against a co-located canonical book source."
    )
    parser.add_argument(
        "--book-root",
        required=True,
        type=Path,
        help="path containing book.md and book/chapters/ for Enterprise Agent Engineering v1.0.0",
    )
    return parser.parse_args()


if __name__ == "__main__":
    arguments = parse_args()
    problems = validate(arguments.book_root.resolve())
    if problems:
        raise SystemExit("\n".join(problems))
    print("book source lock: PASS")
