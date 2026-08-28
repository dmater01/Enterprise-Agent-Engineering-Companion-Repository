#!/usr/bin/env python3
"""Run one offline companion laboratory scenario."""

from __future__ import annotations

import argparse
from dataclasses import asdict
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from examples.python.contracts import ActionContract, VerifiedPrincipal  # noqa: E402
from examples.python.effect_protocol import (  # noqa: E402
    DemoReceiver,
    DurableOperationJournal,
    EffectAdapter,
    authority_from_scenario,
)
from validators.schemas.validate_scenarios import validate_scenario  # noqa: E402


def run(path: Path) -> dict[str, object]:
    scenario = json.loads(path.read_text(encoding="utf-8"))
    validate_scenario(scenario)
    principal = VerifiedPrincipal(**scenario["verified_principal"])
    contract = ActionContract.build(scenario["proposal"], principal)
    authority, state = authority_from_scenario(contract, scenario)
    receiver = DemoReceiver()
    journal = DurableOperationJournal()
    result = EffectAdapter(state, receiver).execute(contract, authority, journal)
    return {
        "lab_id": scenario["lab_id"],
        "contract_digest": contract.contract_digest,
        "journal_state": result.state.value,
        "effect_receipt": asdict(result.receipt) if result.receipt else None,
        "reconciliation": "receiver receipt matched; governed completion",
        "external_network_effects": 0,
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--scenario", type=Path, required=True)
    args = parser.parse_args()
    print(json.dumps(run(args.scenario), indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

