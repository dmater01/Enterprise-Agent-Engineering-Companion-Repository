# Enterprise Agent Engineering Companion Repository

This repository is the implementation companion to *Enterprise Agent Engineering* by Kenneth Terry. It supports the final book release **v1.0.0** and its published Markdown digest `f82239f37e2f4216c27c0bfec267a6d8edf0d72aae33157df1d349283247a50c`.

> The book is authoritative for engineering definitions and explanations. This repository provides supporting implementations and reusable assets; it is not a competing manuscript or edition.

## What is included

- safe, independently runnable scaffolds for all 24 governed laboratories;
- provider-neutral Python examples for immutable action contracts, current-authority validation, idempotent effects, receipts, and reconciliation;
- synthetic fixtures and configuration/schema examples;
- reusable engineering and decision-record templates;
- validators, tests, and a non-deploying continuous-integration workflow;
- chapter-to-asset and provenance mappings; and
- companion-owned editable architecture sources.

Canonical figure artwork and instructor solutions are not included. Canonical figures had no governed editable sources available for extraction, and private solution-distribution authority has not been established.

## Getting started

The validated baseline is CPython 3.11 on Linux. The implementation uses only the Python standard library.

```bash
python scripts/validate_all.py
python scripts/run_lab.py --scenario labs/chapter-01/scenario.json
```

See [Getting Started](docs/getting-started.md), [Environment Setup](docs/environment-setup.md), and the [Book Mapping](docs/book-mapping.md).

## Laboratory navigation

Each `labs/chapter-NN/` directory contains a book mapping, a safe scenario, expected behavior, negative paths, validation steps, and cleanup guidance. The shared runner creates no network traffic and performs effects only against an in-memory demo receiver.

## Runtime and support

The tested runtime and support limits are documented in [Runtime Support](docs/runtime-support.md) and [SUPPORT.md](SUPPORT.md). Optional third-party platforms, containers, cloud services, and production endpoints are not supported by this phase.

## Governance, contributions, and licensing

The companion repository is copyright 2026 Kenneth Terry and licensed under the [Apache License 2.0](LICENSE). The final book and its release artifacts remain separate works and are not relicensed by the companion license. See [NOTICE](NOTICE).

Short book-owned identifiers, titles, labels, and mapping metadata are redistributed only under the owner's limited interoperability authorization documented in the [rights inventory](manifests/rights-inventory.md). Full book prose and definitions are not included or Apache-licensed.

Repository governance is defined in [GOVERNANCE.md](GOVERNANCE.md). Public contributions use pull requests and require maintainer approval under [CONTRIBUTING.md](CONTRIBUTING.md). Release and deprecation rules are in [RELEASE.md](RELEASE.md), with compatibility rules in [VERSIONING.md](VERSIONING.md).

Security reporting guidance is in [SECURITY.md](SECURITY.md). Do not place secrets, vulnerabilities, patient data, or other sensitive information in public issues.

**Implementation status:** technically validated and governance-approved for a separately reviewed Repository Release Candidate. The repository has not yet been publicly released.
