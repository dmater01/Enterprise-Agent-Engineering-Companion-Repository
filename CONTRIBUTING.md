# Contributing

Public contributions are accepted through pull requests. Submission does not guarantee acceptance; the primary maintainer must approve every merge.

## Contribution requirements

A contribution must:

1. identify the supported book version and affected companion asset;
2. preserve the book as the canonical source;
3. avoid changing or reassigning canonical identifiers;
4. use synthetic, redistributable fixtures and no secrets;
5. include tests for success and fail-closed paths;
6. pass `python scripts/validate_all.py`; and
7. document provenance, dependencies, and third-party rights.

A companion change that appears to contradict the published book must be raised for governance; it must not silently redefine the book. Pull requests must not include private instructor solutions, real patient data, production logs, credentials, or third-party material without verified redistribution rights.

## Workflow

1. Open or reference an issue for a reproducible defect or bounded companion improvement.
2. Work on a topic branch; do not push directly to `main`.
3. Use a clear commit category such as `fix:`, `docs:`, `test:`, `build:`, `security:`, or `release:`.
4. Complete the pull-request template and update provenance when mappings change.
5. Run `python scripts/validate_all.py`.
6. Address review comments and obtain primary-maintainer approval.
7. The maintainer merges only after required checks pass.

Breaking changes, new dependencies, governance changes, security-sensitive changes, and release changes require explicit repository-owner approval in addition to ordinary review.

## Contribution license

Unless explicitly marked "Not a Contribution," an intentional submission for inclusion is provided under the Apache License 2.0 contribution terms. Contributors must have authority to submit their work and must preserve applicable notices. No separate contributor agreement or Developer Certificate of Origin is required by the initial policy.

Contributors must follow [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md), report vulnerabilities through [SECURITY.md](SECURITY.md), and consult [SUPPORT.md](SUPPORT.md), [VERSIONING.md](VERSIONING.md), and [GOVERNANCE.md](GOVERNANCE.md).

