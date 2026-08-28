from __future__ import annotations

from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]


class RepositoryBoundaryTests(unittest.TestCase):
    def test_approved_license_is_present(self) -> None:
        self.assertTrue((ROOT / "LICENSE").is_file())
        self.assertFalse((ROOT / "LICENSE-PENDING.md").exists())
        text = (ROOT / "LICENSE").read_text(encoding="utf-8")
        self.assertIn("Apache License", text)
        self.assertIn("Version 2.0", text)

    def test_private_solutions_are_not_present(self) -> None:
        area = ROOT / "exercises/solutions-private-or-omitted"
        files = [path for path in area.rglob("*") if path.is_file()]
        self.assertEqual([path.name for path in files], ["README.md"])

    def test_no_chapter_manuscripts_in_companion(self) -> None:
        self.assertEqual(list(ROOT.rglob("chapter-*-*.md")), [])


if __name__ == "__main__":
    unittest.main()
