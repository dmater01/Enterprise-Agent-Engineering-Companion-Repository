# LAB-002 — Engineer and evaluate a secure hospital incident prompt pipeline

**Book reference:** Chapter 2, *Prompt Engineering*  
**Canonical laboratory:** `LAB-002`  
**Related checklist:** `CHK-002`  
**Implementation class:** companion-owned safe executable scaffold

The published chapter is authoritative for objectives, engineering explanation, tasks, and acceptance criteria. This directory supplies a minimal offline trust-path harness; it does not reproduce or replace the canonical laboratory.

## Run

From the companion repository root:

```bash
python scripts/run_lab.py --scenario labs/chapter-02/scenario.json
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
