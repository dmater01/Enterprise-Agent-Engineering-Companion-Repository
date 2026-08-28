from __future__ import annotations

import json
from pathlib import Path
import subprocess
import sys
import tomllib
import unittest


ROOT = Path(__file__).resolve().parents[1]


class MetadataTests(unittest.TestCase):
    def test_json_files_parse(self) -> None:
        for path in ROOT.rglob("*.json"):
            with self.subTest(path=path):
                json.loads(path.read_text(encoding="utf-8"))

    def test_pyproject_parses_and_has_no_runtime_dependencies(self) -> None:
        value = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))
        self.assertEqual(value["project"]["dependencies"], [])
        self.assertEqual(value["project"]["requires-python"], ">=3.11,<3.13")

    def test_ci_has_no_deployment_or_publication_job(self) -> None:
        text = (ROOT / ".github/workflows/ci.yml").read_text(encoding="utf-8").lower()
        self.assertNotIn("gh release", text)
        self.assertNotIn("docker push", text)
        self.assertNotIn("pypi", text)
        self.assertIn("validate_all.py", text)

    def test_standalone_validation_excludes_book_source_lock(self) -> None:
        text = (ROOT / "scripts/validate_all.py").read_text(encoding="utf-8")
        self.assertNotIn("validate_source_lock.py", text)

    def test_optional_book_source_lock_requires_explicit_root(self) -> None:
        completed = subprocess.run(
            [sys.executable, "validators/validate_source_lock.py"],
            cwd=ROOT,
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertNotEqual(completed.returncode, 0)
        self.assertIn("--book-root", completed.stderr)

    def test_mapping_rights_are_authorized_and_separate(self) -> None:
        rights = (ROOT / "manifests/rights-inventory.md").read_text(encoding="utf-8")
        notice = (ROOT / "NOTICE").read_text(encoding="utf-8")
        self.assertNotIn("Redistribution scope pending", rights)
        self.assertIn("Owner-authorized for companion interoperability", rights)
        self.assertIn("outside Apache-2.0", rights)
        self.assertIn("limited authorization", notice)
        self.assertIn("not licensed under", notice)


if __name__ == "__main__":
    unittest.main()
