#!/usr/bin/env python3
"""Generate title-only reader maps from governed catalogs."""

from __future__ import annotations

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
BOOK_ROOT = ROOT.parent


def rows(path: Path) -> list[tuple[str, str]]:
    output: list[tuple[str, str]] = []
    for line in path.read_text(encoding="utf-8").splitlines():
        match = re.match(r"\|\s*(\d+)\s*\|\s*(.*?)\s*\|", line)
        if match:
            output.append((match.group(1), match.group(2)))
    return output


def write_map(source_name: str, title: str, output_name: str, template: str) -> None:
    entries = rows(BOOK_ROOT / "reference" / source_name)
    lines = [
        f"# {title}",
        "",
        "This title-only map helps readers find canonical objects without reproducing their descriptions. The published book and governed catalog remain authoritative.",
        "",
        "| Chapter | Canonical object | Companion resource |",
        "|---:|---|---|",
    ]
    for chapter, name in entries:
        lines.append(f"| {chapter} | {name} | [`{template}`](../{template}) |")
    (ROOT / "docs" / output_name).write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> int:
    write_map("pattern-catalog.md", "Design Pattern Mapping", "pattern-mapping.md", "templates/patterns/pattern-template.md")
    write_map("anti-pattern-catalog.md", "Anti-Pattern Mapping", "anti-pattern-mapping.md", "templates/anti-patterns/anti-pattern-template.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

