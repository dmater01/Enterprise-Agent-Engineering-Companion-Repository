from __future__ import annotations

import copy
import json
from pathlib import Path
from threading import Thread
import unittest

from examples.python.contracts import ActionContract, VerifiedPrincipal
from examples.python.effect_protocol import (
    DemoReceiver,
    DurableOperationJournal,
    EffectAdapter,
    JournalState,
    ProtocolError,
    SimulatedCrash,
    authority_from_scenario,
)


ROOT = Path(__file__).resolve().parents[1]


class EffectProtocolTests(unittest.TestCase):
    def setUp(self) -> None:
        self.scenario = json.loads((ROOT / "labs/chapter-07/scenario.json").read_text(encoding="utf-8"))
        principal = VerifiedPrincipal(**self.scenario["verified_principal"])
        self.contract = ActionContract.build(self.scenario["proposal"], principal)
        self.authority, self.state = authority_from_scenario(self.contract, self.scenario)
        self.receiver = DemoReceiver()
        self.journal = DurableOperationJournal()
        self.adapter = EffectAdapter(self.state, self.receiver)

    def test_duplicate_execution_has_one_effect(self) -> None:
        self.adapter.execute(self.contract, self.authority, self.journal)
        result = self.adapter.execute(self.contract, self.authority, self.journal)
        self.assertEqual(result.state, JournalState.RECONCILED)
        self.assertEqual(self.receiver.apply_count, 1)

    def test_ambiguous_outcome_reconciles_without_repeat(self) -> None:
        with self.assertRaises(SimulatedCrash):
            self.adapter.execute(self.contract, self.authority, self.journal, crash_after_effect=True)
        self.assertEqual(self.journal.entries[self.contract.operation_id].state, JournalState.STARTED)
        result = self.adapter.execute(self.contract, self.authority, self.journal)
        self.assertEqual(result.state, JournalState.RECONCILED)
        self.assertEqual(self.receiver.apply_count, 1)

    def test_stale_authorization_fails_closed(self) -> None:
        self.state.values["authorization"] = "AUTHZ-REVOKED"
        with self.assertRaises(ProtocolError):
            self.adapter.execute(self.contract, self.authority, self.journal)
        self.assertEqual(self.receiver.apply_count, 0)

    def test_stale_resource_version_fails_closed(self) -> None:
        self.state.values["resource_version"] = "resource-v2"
        with self.assertRaises(ProtocolError):
            self.adapter.execute(self.contract, self.authority, self.journal)
        self.assertEqual(self.receiver.apply_count, 0)

    def test_stale_governance_receipt_fails_closed(self) -> None:
        self.state.values["governance"] = "GOV-REVOKED"
        with self.assertRaises(ProtocolError):
            self.adapter.execute(self.contract, self.authority, self.journal)
        self.assertEqual(self.receiver.apply_count, 0)

    def test_stale_fencing_receipt_fails_closed(self) -> None:
        self.state.values["fence"] = "FENCE-SUPERSEDED"
        with self.assertRaises(ProtocolError):
            self.adapter.execute(self.contract, self.authority, self.journal)
        self.assertEqual(self.receiver.apply_count, 0)

    def test_stale_policy_receipt_fails_closed(self) -> None:
        self.state.values["policy_receipt"] = "POLICY-REVOKED"
        with self.assertRaises(ProtocolError):
            self.adapter.execute(self.contract, self.authority, self.journal)
        self.assertEqual(self.receiver.apply_count, 0)

    def test_exact_action_mutation_invalidates_approval(self) -> None:
        proposal = copy.deepcopy(self.scenario["proposal"])
        proposal["arguments"]["mode"] = "substituted"
        changed = ActionContract.build(proposal, VerifiedPrincipal(**self.scenario["verified_principal"]))
        with self.assertRaises(ProtocolError):
            self.adapter.execute(changed, self.authority, self.journal)
        self.assertEqual(self.receiver.apply_count, 0)

    def test_concurrent_duplicate_execution_has_one_effect(self) -> None:
        errors: list[BaseException] = []

        def invoke() -> None:
            try:
                self.adapter.execute(self.contract, self.authority, self.journal)
            except BaseException as exc:
                errors.append(exc)

        threads = [Thread(target=invoke) for _ in range(12)]
        for thread in threads:
            thread.start()
        for thread in threads:
            thread.join()
        self.assertEqual(errors, [])
        self.assertEqual(self.receiver.apply_count, 1)
        self.assertEqual(self.journal.entries[self.contract.operation_id].state, JournalState.RECONCILED)


if __name__ == "__main__":
    unittest.main()
