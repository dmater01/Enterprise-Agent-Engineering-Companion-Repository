#!/usr/bin/env python3
"""Generate chapter-mapped lab scaffolds and mechanical provenance.

This build helper reads governed catalogs but never writes to the book tree.
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BOOK_ROOT = ROOT.parent

LABS = [
    (1, "Model Engineering", "LAB-003", "Build an Architecture Review Board model-selection package", "CHK-003", "evaluate_model_candidate"),
    (2, "Prompt Engineering", "LAB-002", "Engineer and evaluate a secure hospital incident prompt pipeline", "CHK-002", "evaluate_prompt_pipeline"),
    (3, "Context Engineering", "LAB-004", "Engineer an auditable hospital incident context", "CHK-004", "assemble_incident_context"),
    (4, "Context Architecture", "LAB-005", "Architect the secure hospital context plane", "CHK-005", "publish_context_package"),
    (5, "Memory Engineering", "LAB-024", "Chapter 5 Hands-On Lab", "CHK-024", "record_governed_memory"),
    (6, "Knowledge Engineering", "LAB-001", "Build and Evaluate a Governed Knowledge Retrieval Design", "CHK-001", "retrieve_governed_knowledge"),
    (7, "Tool Engineering", "LAB-006", "Build a Governed Tool-Execution Layer for a Hospital IT Agent", "CHK-006", "invoke_demo_tool"),
    (8, "Skill Engineering", "LAB-007", "Build and Evaluate a Governed Enterprise Skill", "CHK-007", "execute_governed_skill"),
    (9, "Workflow Engineering", "LAB-008", "Build a Durable Governed Workflow", "CHK-008", "advance_workflow"),
    (10, "Orchestration Engineering", "LAB-009", "Build a Governed Enterprise Orchestrator", "CHK-009", "coordinate_plan"),
    (11, "Multi-Agent Systems", "LAB-010", "Build a Governed Multi-Agent Incident Response System", "CHK-010", "dispatch_agent_task"),
    (12, "Agent Communication", "LAB-011", "Build a Governed Agent Communication Layer", "CHK-011", "deliver_agent_message"),
    (13, "Identity Engineering", "LAB-012", "Build a Governed Enterprise Identity Plane", "CHK-012", "bind_verified_identity"),
    (14, "Authorization Engineering", "LAB-013", "Build a Governed Enterprise Authorization Layer", "CHK-013", "authorize_exact_action"),
    (15, "Policy Engineering", "LAB-014", "Build a Governed Enterprise Policy Lifecycle", "CHK-014", "evaluate_current_policy"),
    (16, "Governance Engineering", "LAB-015", "Build a Governed Enterprise Governance Control Plane", "CHK-015", "record_governance_decision"),
    (17, "Compliance Engineering", "LAB-016", "Build a Governed Continuous-Compliance Control Plane", "CHK-016", "collect_compliance_evidence"),
    (18, "Risk Engineering", "LAB-017", "Build a Governed Enterprise AI Risk Control Plane", "CHK-017", "evaluate_risk_treatment"),
    (19, "Enterprise AI Architecture", "LAB-018", "Build a Governed Enterprise AI Architecture Package", "CHK-018", "validate_architecture_package"),
    (20, "Enterprise AI Operations", "LAB-019", "Governed Enterprise AI Operations Laboratory", "CHK-019", "perform_operational_change"),
    (21, "Enterprise AI Security", "LAB-020", "Governed Enterprise AI Security laboratory", "CHK-020", "contain_security_event"),
    (22, "Enterprise AI Reliability & Resilience", "LAB-021", "Governed Enterprise AI Reliability: Failure, Fenced Recovery, and Reconciled Return", "CHK-021", "restore_authoritative_checkpoint"),
    (23, "Enterprise AI Lifecycle Engineering", "LAB-022", "Governed enterprise lifecycle transition laboratory", "CHK-022", "migrate_lifecycle_version"),
    (24, "Enterprise AI Reference Architecture & Future Directions", "LAB-023", "Governed End-to-End Enterprise Laboratory", "CHK-023", "complete_governed_effect"),
]


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def chapter_path(chapter: int) -> Path:
    matches = list((BOOK_ROOT / "book/chapters").glob(f"chapter-{chapter:02d}-*.md"))
    if len(matches) != 1:
        raise RuntimeError(f"expected one canonical file for chapter {chapter}")
    return matches[0]


def scenario(chapter: int, title: str, lab_id: str, lab_title: str, action: str) -> dict[str, object]:
    suffix = f"{chapter:02d}"
    return {
        "lab_id": lab_id,
        "chapter": chapter,
        "title": lab_title,
        "verified_principal": {
            "principal_id": "principal-demo-001",
            "tenant_id": "tenant-synthetic",
            "environment": "development",
            "authentication_method": "test-harness",
        },
        "proposal": {
            "action_id": f"ACTION-{suffix}-001",
            "operation_id": f"OP-{suffix}-001",
            "workflow_id": f"WORKFLOW-{suffix}-001",
            "agent_id": "agent-demo-001",
            "target_resource": f"synthetic-resource-{suffix}",
            "arguments": {"operation": action, "mode": "simulation", "record": f"fixture-{suffix}"},
            "service_id": "in-memory-demo-receiver",
            "service_contract_version": "1.0",
            "resource_version": "resource-v1",
            "deployment_version": "demo-deployment-v1",
            "lifecycle_version": "active-v1",
            "policy_version": "demo-policy-v1",
            "approval_id": f"APPROVAL-{suffix}-001",
            "approval_scope": f"{lab_id}:{action}",
            "idempotency_key": f"IDEMPOTENCY-{suffix}-001",
            "expires_at": "2099-12-31T23:59:59Z",
        },
        "authority": {
            "authorization_receipt": f"AUTHZ-{suffix}-CURRENT",
            "pep_receipt": f"PEP-{suffix}-CURRENT",
            "governance_receipt": f"GOV-{suffix}-CURRENT",
            "ownership_receipt": f"OWNER-{suffix}-CURRENT",
            "fencing_receipt": f"FENCE-{suffix}-CURRENT",
            "deployment_receipt": f"DEPLOY-{suffix}-CURRENT",
            "lifecycle_receipt": f"LIFECYCLE-{suffix}-CURRENT",
            "policy_receipt": f"POLICY-{suffix}-CURRENT",
            "resource_receipt": f"RESOURCE-{suffix}-CURRENT",
        },
        "expected": {
            "terminal_state": "RECONCILED",
            "receiver_effect_count": 1,
            "network_effect_count": 0,
        },
    }


def lab_readme(chapter: int, chapter_title: str, lab_id: str, lab_title: str, checklist_id: str) -> str:
    return f"""# {lab_id} — {lab_title}

**Book reference:** Chapter {chapter}, *{chapter_title}*  
**Canonical laboratory:** `{lab_id}`  
**Related checklist:** `{checklist_id}`  
**Implementation class:** companion-owned safe executable scaffold

The published chapter is authoritative for objectives, engineering explanation, tasks, and acceptance criteria. This directory supplies a minimal offline trust-path harness; it does not reproduce or replace the canonical laboratory.

## Run

From the companion repository root:

```bash
python scripts/run_lab.py --scenario labs/chapter-{chapter:02d}/scenario.json
```

## Expected output

- terminal journal state `RECONCILED`;
- one durable-shaped effect receipt from the in-memory receiver;
- zero network or production effects; and
- a deterministic digest binding the exact action contract.

## Validation exercises

1. Run the unchanged synthetic scenario and retain the output as execution evidence.
2. Change an approved argument after constructing a contract; observe rejection from the exact-action digest check.
3. Make authorization, ownership, fencing, policy, deployment, lifecycle, tenant, or environment state stale; observe fail-closed rejection.
4. Simulate a crash after the receiver accepts the effect and retry; observe reconciliation without a duplicate effect.

## Failure and security notes

The verified principal is test-harness context, not user/model input. Schema validity does not establish authority. The receiver independently reloads current state immediately before the effect. Missing, stale, mismatched, or incomplete evidence produces no effect. Do not adapt this scaffold to real systems without authenticated principals, authoritative services, durable storage, bounded operations, and operational approval.

## Inputs and cleanup

`scenario.json` contains synthetic identifiers only. The runner holds state in memory and creates no external resource, so cleanup is process termination. Never substitute PHI, PII, production logs, credentials, or production endpoints.
"""


def main() -> int:
    provenance: list[dict[str, object]] = []
    mapping = [
        "# Book-to-Companion Mapping",
        "",
        "The table maps companion assets to *Enterprise Agent Engineering* v1.0.0 without duplicating chapter prose. Canonical identifiers and titles are read from governed catalogs; the book remains authoritative.",
        "",
        "| Chapter | Title | Laboratory | Checklist | Executable scaffold | Examples | Diagrams | Templates/validators |",
        "|---:|---|---|---|---|---|---|---|",
    ]
    for chapter, title, lab_id, lab_title, checklist_id, action in LABS:
        lab_dir = ROOT / "labs" / f"chapter-{chapter:02d}"
        lab_dir.mkdir(parents=True, exist_ok=True)
        scenario_path = lab_dir / "scenario.json"
        scenario_path.write_text(json.dumps(scenario(chapter, title, lab_id, lab_title, action), indent=2) + "\n", encoding="utf-8")
        (lab_dir / "README.md").write_text(lab_readme(chapter, title, lab_id, lab_title, checklist_id), encoding="utf-8")
        source = chapter_path(chapter)
        provenance.append(
            {
                "companion_path": str(scenario_path.relative_to(ROOT)),
                "artifact_type": "safe executable lab scaffold",
                "owning_chapter": chapter,
                "canonical_object_id": lab_id,
                "canonical_checklist_id": checklist_id,
                "source_path": str(source.relative_to(BOOK_ROOT)),
                "source_sha256": sha256(source),
                "transformation": "companion-owned scaffold; no canonical prose copied",
                "runtime_profile": "CPython 3.11; standard library; offline",
                "license_classification": "Apache-2.0 companion asset",
            }
        )
        mapping.append(
            f"| {chapter} | {title} | `{lab_id}` — {lab_title} | `{checklist_id}` | [`labs/chapter-{chapter:02d}/`](../labs/chapter-{chapter:02d}/README.md) | Shared exact-action/effect protocol | Companion repository-flow source only | Shared templates and validators |"
        )

    (ROOT / "docs/book-mapping.md").write_text("\n".join(mapping) + "\n", encoding="utf-8")
    lock = {
        "book": "Enterprise Agent Engineering",
        "version": "v1.0.0",
        "git_tag_commit": "22f23ea7c59bd8f578c19864b9ed343da9550d8b",
        "canonical_assembled_markdown": {"path": "book.md", "sha256": sha256(BOOK_ROOT / "book.md")},
        "chapters": [
            {"chapter": chapter, "path": str(chapter_path(chapter).relative_to(BOOK_ROOT)), "sha256": sha256(chapter_path(chapter))}
            for chapter, *_ in LABS
        ],
    }
    (ROOT / "manifests/book-source-lock.json").write_text(json.dumps(lock, indent=2) + "\n", encoding="utf-8")
    (ROOT / "manifests/asset-provenance.json").write_text(
        json.dumps({"schema_version": 1, "labs": provenance}, indent=2) + "\n", encoding="utf-8"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
