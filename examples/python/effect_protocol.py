"""Fail-closed, idempotent demo effect protocol with reconciliation."""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
from threading import Lock
from typing import Any

from examples.python.contracts import ActionContract, AuthorityPackage, EffectReceipt, digest


class ProtocolError(RuntimeError):
    pass


class SimulatedCrash(RuntimeError):
    pass


class JournalState(str, Enum):
    STARTED = "STARTED"
    EFFECT_APPLIED = "EFFECT_APPLIED"
    EFFECT_VERIFIED = "EFFECT_VERIFIED"
    COMMITTED = "COMMITTED"
    RECONCILED = "RECONCILED"


@dataclass(slots=True)
class JournalEntry:
    contract_digest: str
    state: JournalState
    receipt: EffectReceipt | None = None


class DurableOperationJournal:
    """Process-local teaching substitute for a transactional durable store."""

    def __init__(self) -> None:
        self.entries: dict[str, JournalEntry] = {}
        self._lock = Lock()

    def start(self, contract: ActionContract) -> JournalEntry:
        with self._lock:
            existing = self.entries.get(contract.operation_id)
            if existing:
                if existing.contract_digest != contract.contract_digest:
                    raise ProtocolError("operation identifier reused with a different contract")
                return existing
            entry = JournalEntry(contract.contract_digest, JournalState.STARTED)
            self.entries[contract.operation_id] = entry
            return entry

    def transition(
        self,
        operation_id: str,
        state: JournalState,
        receipt: EffectReceipt | None = None,
    ) -> JournalEntry:
        with self._lock:
            entry = self.entries[operation_id]
            entry.state = state
            if receipt is not None:
                entry.receipt = receipt
            return entry


class DemoReceiver:
    """In-memory, non-network receiver with atomic idempotency semantics."""

    def __init__(self) -> None:
        self.effects: dict[str, EffectReceipt] = {}
        self.apply_count = 0
        self._lock = Lock()

    def lookup(self, idempotency_key: str) -> EffectReceipt | None:
        return self.effects.get(idempotency_key)

    def apply(self, contract: ActionContract) -> EffectReceipt:
        with self._lock:
            existing = self.effects.get(contract.idempotency_key)
            if existing:
                return existing
            self.apply_count += 1
            receipt = EffectReceipt(
                operation_id=contract.operation_id,
                idempotency_key=contract.idempotency_key,
                target_resource=contract.target_resource,
                effect_digest=digest({"contract": contract.contract_digest, "result": "demo-applied"}),
                receiver_sequence=self.apply_count,
            )
            self.effects[contract.idempotency_key] = receipt
            return receipt


class AuthoritativeState:
    """Independent current-state snapshot used by the effect boundary."""

    def __init__(self, values: dict[str, str]) -> None:
        self.values = dict(values)

    def current(self) -> dict[str, str]:
        return dict(self.values)


class EffectAdapter:
    REQUIRED_RECEIPTS = (
        "authorization_receipt",
        "pep_receipt",
        "governance_receipt",
        "ownership_receipt",
        "fencing_receipt",
        "deployment_receipt",
        "lifecycle_receipt",
        "policy_receipt",
        "resource_receipt",
    )

    def __init__(self, state: AuthoritativeState, receiver: DemoReceiver) -> None:
        self.state = state
        self.receiver = receiver

    def validate(self, contract: ActionContract, authority: AuthorityPackage) -> None:
        contract.assert_unexpired()
        if authority.contract_digest != contract.contract_digest:
            raise ProtocolError("exact action binding mismatch")
        if any(not getattr(authority, field) for field in self.REQUIRED_RECEIPTS):
            raise ProtocolError("authority package is incomplete")
        if authority.expected_tenant != contract.tenant_id:
            raise ProtocolError("tenant mismatch")
        if authority.expected_environment != contract.environment:
            raise ProtocolError("environment mismatch")

        current = self.state.current()
        expected = {
            "tenant_id": contract.tenant_id,
            "environment": contract.environment,
            "actor_id": contract.actor_id,
            "agent_id": contract.agent_id,
            "target_resource": contract.target_resource,
            "resource_version": contract.resource_version,
            "deployment_version": contract.deployment_version,
            "lifecycle_version": contract.lifecycle_version,
            "policy_version": contract.policy_version,
            "owner": authority.ownership_receipt,
            "fence": authority.fencing_receipt,
            "authorization": authority.authorization_receipt,
            "pep": authority.pep_receipt,
            "governance": authority.governance_receipt,
            "deployment_receipt": authority.deployment_receipt,
            "lifecycle_receipt": authority.lifecycle_receipt,
            "policy_receipt": authority.policy_receipt,
            "resource_receipt": authority.resource_receipt,
        }
        mismatches = [key for key, value in expected.items() if current.get(key) != value]
        if mismatches:
            raise ProtocolError("stale or inconsistent current authority: " + ", ".join(mismatches))

    def execute(
        self,
        contract: ActionContract,
        authority: AuthorityPackage,
        journal: DurableOperationJournal,
        *,
        crash_after_effect: bool = False,
    ) -> JournalEntry:
        entry = journal.start(contract)
        self.validate(contract, authority)  # fresh receiver-side validation

        prior = self.receiver.lookup(contract.idempotency_key)
        if prior is not None:
            if prior.operation_id != contract.operation_id:
                raise ProtocolError("idempotency key is bound to another operation")
            journal.transition(contract.operation_id, JournalState.EFFECT_APPLIED, prior)
        else:
            receipt = self.receiver.apply(contract)
            if crash_after_effect:
                raise SimulatedCrash("ambiguous outcome after receiver accepted the effect")
            journal.transition(contract.operation_id, JournalState.EFFECT_APPLIED, receipt)

        receipt = journal.entries[contract.operation_id].receipt
        if receipt is None or self.receiver.lookup(contract.idempotency_key) != receipt:
            raise ProtocolError("effect verification failed")
        journal.transition(contract.operation_id, JournalState.EFFECT_VERIFIED, receipt)
        journal.transition(contract.operation_id, JournalState.COMMITTED, receipt)
        return journal.transition(contract.operation_id, JournalState.RECONCILED, receipt)


def authority_from_scenario(contract: ActionContract, scenario: dict[str, Any]) -> tuple[AuthorityPackage, AuthoritativeState]:
    receipts = scenario["authority"]
    package = AuthorityPackage(
        contract_digest=contract.contract_digest,
        authorization_receipt=receipts["authorization_receipt"],
        pep_receipt=receipts["pep_receipt"],
        governance_receipt=receipts["governance_receipt"],
        ownership_receipt=receipts["ownership_receipt"],
        fencing_receipt=receipts["fencing_receipt"],
        deployment_receipt=receipts["deployment_receipt"],
        lifecycle_receipt=receipts["lifecycle_receipt"],
        policy_receipt=receipts["policy_receipt"],
        resource_receipt=receipts["resource_receipt"],
        expected_tenant=scenario["verified_principal"]["tenant_id"],
        expected_environment=scenario["verified_principal"]["environment"],
    )
    state = AuthoritativeState(
        {
            "tenant_id": contract.tenant_id,
            "environment": contract.environment,
            "actor_id": contract.actor_id,
            "agent_id": contract.agent_id,
            "target_resource": contract.target_resource,
            "resource_version": contract.resource_version,
            "deployment_version": contract.deployment_version,
            "lifecycle_version": contract.lifecycle_version,
            "policy_version": contract.policy_version,
            "owner": package.ownership_receipt,
            "fence": package.fencing_receipt,
            "authorization": package.authorization_receipt,
            "pep": package.pep_receipt,
            "governance": package.governance_receipt,
            "deployment_receipt": package.deployment_receipt,
            "lifecycle_receipt": package.lifecycle_receipt,
            "policy_receipt": package.policy_receipt,
            "resource_receipt": package.resource_receipt,
        }
    )
    return package, state
