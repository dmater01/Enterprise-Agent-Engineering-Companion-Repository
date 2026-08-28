from __future__ import annotations

import json
from pathlib import Path
import unittest

from scripts.run_lab import run
from validators.schemas.validate_scenarios import validate_scenario


ROOT = Path(__file__).resolve().parents[1]


class ScenarioTests(unittest.TestCase):
    def test_all_24_scenarios_are_unique_and_reconcile(self) -> None:
        paths = sorted((ROOT / "labs").glob("chapter-*/scenario.json"))
        self.assertEqual(len(paths), 24)
        ids: set[str] = set()
        for path in paths:
            value = json.loads(path.read_text(encoding="utf-8"))
            validate_scenario(value)
            self.assertNotIn(value["lab_id"], ids)
            ids.add(value["lab_id"])
            result = run(path)
            self.assertEqual(result["journal_state"], "RECONCILED")
            self.assertEqual(result["external_network_effects"], 0)

    def test_unknown_scenario_field_is_rejected(self) -> None:
        value = json.loads((ROOT / "labs/chapter-01/scenario.json").read_text(encoding="utf-8"))
        value["untrusted_extension"] = True
        with self.assertRaises(ValueError):
            validate_scenario(value)


if __name__ == "__main__":
    unittest.main()

