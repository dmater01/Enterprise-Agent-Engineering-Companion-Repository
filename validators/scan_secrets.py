#!/usr/bin/env python3
"""Conservative offline scan for credential-shaped material."""

from __future__ import annotations

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
SKIP = {"scan_secrets.py"}
PATTERNS = {
    "private key": re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"),
    "cloud access key": re.compile(r"AKIA[0-9A-Z]{16}"),
    "github token": re.compile(r"gh[pousr]_[A-Za-z0-9]{30,}"),
    "assigned credential": re.compile(r"(?i)(?:password|secret|api[_-]?key)\s*[:=]\s*['\"][^'\"]{8,}['\"]"),
}


def scan() -> list[str]:
    errors: list[str] = []
    for path in ROOT.rglob("*"):
        if not path.is_file() or path.name in SKIP or "__pycache__" in path.parts:
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        for name, pattern in PATTERNS.items():
            if pattern.search(text):
                errors.append(f"{path.relative_to(ROOT)}: {name}")
    return errors


if __name__ == "__main__":
    problems = scan()
    if problems:
        raise SystemExit("possible embedded secrets:\n" + "\n".join(problems))
    print("secret hygiene: PASS")

