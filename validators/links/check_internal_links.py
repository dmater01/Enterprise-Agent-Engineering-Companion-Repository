#!/usr/bin/env python3
"""Check relative Markdown file targets inside the companion tree."""

from __future__ import annotations

from pathlib import Path
import re
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[2]
LINK = re.compile(r"\[[^\]]+\]\(([^)]+)\)")


def check() -> list[str]:
    errors: list[str] = []
    for source in ROOT.rglob("*.md"):
        text = source.read_text(encoding="utf-8")
        for target in LINK.findall(text):
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            file_part = unquote(target.split("#", 1)[0])
            if file_part and not (source.parent / file_part).resolve().exists():
                errors.append(f"{source.relative_to(ROOT)} -> {target}")
    return errors


if __name__ == "__main__":
    problems = check()
    if problems:
        raise SystemExit("broken internal links:\n" + "\n".join(problems))
    print("internal links: PASS")

