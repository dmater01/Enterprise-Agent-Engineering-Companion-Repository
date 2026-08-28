"""Minimal strict validation for lab scenario JSON without external packages."""

from __future__ import annotations

from typing import Any


TOP_LEVEL = {"lab_id", "chapter", "title", "verified_principal", "proposal", "authority", "expected"}
PRINCIPAL = {"principal_id", "tenant_id", "environment", "authentication_method"}
PROPOSAL = {
    "action_id", "operation_id", "workflow_id", "agent_id", "target_resource",
    "arguments", "service_id", "service_contract_version", "resource_version",
    "deployment_version", "lifecycle_version", "policy_version", "approval_id",
    "approval_scope", "idempotency_key", "expires_at",
}
AUTHORITY = {
    "authorization_receipt", "pep_receipt", "governance_receipt", "ownership_receipt",
    "fencing_receipt", "deployment_receipt", "lifecycle_receipt", "policy_receipt",
    "resource_receipt",
}


def _exact_keys(name: str, value: Any, expected: set[str]) -> None:
    if not isinstance(value, dict):
        raise ValueError(f"{name} must be an object")
    missing = expected - value.keys()
    unknown = value.keys() - expected
    if missing or unknown:
        raise ValueError(f"{name} keys invalid; missing={sorted(missing)}, unknown={sorted(unknown)}")


def validate_scenario(value: Any) -> None:
    _exact_keys("scenario", value, TOP_LEVEL)
    _exact_keys("verified_principal", value["verified_principal"], PRINCIPAL)
    _exact_keys("proposal", value["proposal"], PROPOSAL)
    _exact_keys("authority", value["authority"], AUTHORITY)
    if not isinstance(value["proposal"]["arguments"], dict):
        raise ValueError("proposal.arguments must be an object")
    if not isinstance(value["expected"], dict):
        raise ValueError("expected must be an object")
    if not str(value["lab_id"]).startswith("LAB-"):
        raise ValueError("lab_id must use LAB-NNN format")
    for group in (value["verified_principal"], value["proposal"], value["authority"]):
        if any(not isinstance(item, str) or not item for item in group.values() if not isinstance(item, dict)):
            raise ValueError("all scalar contract fields must be non-empty strings")

