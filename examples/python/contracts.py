"""Immutable exact-action contracts and current-authority receipts.

This module is companion-owned scaffolding. It is not production identity,
authorization, policy, or approval infrastructure.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass
from datetime import datetime, timezone
import hashlib
import json
from types import MappingProxyType
from typing import Any, Mapping


def canonical_json(value: Mapping[str, Any]) -> str:
    return json.dumps(dict(value), sort_keys=True, separators=(",", ":"), ensure_ascii=False)


def digest(value: Mapping[str, Any]) -> str:
    return "sha256:" + hashlib.sha256(canonical_json(value).encode("utf-8")).hexdigest()


@dataclass(frozen=True, slots=True)
class VerifiedPrincipal:
    principal_id: str
    tenant_id: str
    environment: str
    authentication_method: str


@dataclass(frozen=True, slots=True)
class ActionContract:
    action_id: str
    operation_id: str
    workflow_id: str
    actor_id: str
    agent_id: str
    tenant_id: str
    environment: str
    target_resource: str
    arguments_json: str
    service_id: str
    service_contract_version: str
    resource_version: str
    deployment_version: str
    lifecycle_version: str
    policy_version: str
    approval_id: str
    approval_scope: str
    idempotency_key: str
    expires_at: str

    @classmethod
    def build(
        cls,
        proposal: Mapping[str, Any],
        principal: VerifiedPrincipal,
    ) -> "ActionContract":
        # Identity and tenancy come from verified context, never the proposal.
        arguments = MappingProxyType(dict(proposal["arguments"]))
        return cls(
            action_id=str(proposal["action_id"]),
            operation_id=str(proposal["operation_id"]),
            workflow_id=str(proposal["workflow_id"]),
            actor_id=principal.principal_id,
            agent_id=str(proposal["agent_id"]),
            tenant_id=principal.tenant_id,
            environment=principal.environment,
            target_resource=str(proposal["target_resource"]),
            arguments_json=canonical_json(arguments),
            service_id=str(proposal["service_id"]),
            service_contract_version=str(proposal["service_contract_version"]),
            resource_version=str(proposal["resource_version"]),
            deployment_version=str(proposal["deployment_version"]),
            lifecycle_version=str(proposal["lifecycle_version"]),
            policy_version=str(proposal["policy_version"]),
            approval_id=str(proposal["approval_id"]),
            approval_scope=str(proposal["approval_scope"]),
            idempotency_key=str(proposal["idempotency_key"]),
            expires_at=str(proposal["expires_at"]),
        )

    def payload(self) -> dict[str, str]:
        return asdict(self)

    @property
    def contract_digest(self) -> str:
        return digest(self.payload())

    def assert_unexpired(self, now: datetime | None = None) -> None:
        current = now or datetime.now(timezone.utc)
        expiry = datetime.fromisoformat(self.expires_at.replace("Z", "+00:00"))
        if expiry <= current:
            raise ValueError("action contract is expired")


@dataclass(frozen=True, slots=True)
class AuthorityPackage:
    contract_digest: str
    authorization_receipt: str
    pep_receipt: str
    governance_receipt: str
    ownership_receipt: str
    fencing_receipt: str
    deployment_receipt: str
    lifecycle_receipt: str
    policy_receipt: str
    resource_receipt: str
    expected_tenant: str
    expected_environment: str


@dataclass(frozen=True, slots=True)
class EffectReceipt:
    operation_id: str
    idempotency_key: str
    target_resource: str
    effect_digest: str
    receiver_sequence: int
