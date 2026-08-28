from __future__ import annotations

import copy
import json
from pathlib import Path
import unittest

from examples.python.contracts import ActionContract, VerifiedPrincipal


ROOT = Path(__file__).resolve().parents[1]


class ContractTests(unittest.TestCase):
    def setUp(self) -> None:
        self.scenario = json.loads((ROOT / "labs/chapter-01/scenario.json").read_text(encoding="utf-8"))
        self.principal = VerifiedPrincipal(**self.scenario["verified_principal"])

    def test_verified_identity_overrides_untrusted_proposal_identity(self) -> None:
        proposal = copy.deepcopy(self.scenario["proposal"])
        proposal["actor_id"] = "fabricated-actor"
        proposal["tenant_id"] = "fabricated-tenant"
        contract = ActionContract.build(proposal, self.principal)
        self.assertEqual(contract.actor_id, self.principal.principal_id)
        self.assertEqual(contract.tenant_id, self.principal.tenant_id)

    def test_argument_mutation_changes_exact_action_digest(self) -> None:
        first = ActionContract.build(self.scenario["proposal"], self.principal)
        changed = copy.deepcopy(self.scenario["proposal"])
        changed["arguments"]["mode"] = "changed-after-approval"
        second = ActionContract.build(changed, self.principal)
        self.assertNotEqual(first.contract_digest, second.contract_digest)

    def test_canonical_digest_is_order_independent(self) -> None:
        first = ActionContract.build(self.scenario["proposal"], self.principal)
        reordered = copy.deepcopy(self.scenario["proposal"])
        reordered["arguments"] = dict(reversed(list(reordered["arguments"].items())))
        second = ActionContract.build(reordered, self.principal)
        self.assertEqual(first.contract_digest, second.contract_digest)


if __name__ == "__main__":
    unittest.main()

