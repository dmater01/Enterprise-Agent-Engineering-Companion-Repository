# Repository Governance

## Authority

| Role | Decision |
|---|---|
| Repository owner | Kenneth Terry |
| Copyright holder | Kenneth Terry |
| Primary maintainer | Kenneth Terry |
| Release authority | Repository owner only |
| Security-response owner | Kenneth Terry, as primary maintainer |
| Backup maintainer | None at this time; revisit after a contributor earns trust |
| Visibility | Public, after an accepted Repository Release Candidate |
| License | Apache License 2.0 |

The published *Enterprise Agent Engineering* book remains authoritative and separately licensed. Companion governance cannot alter the book, its canonical identifiers, or its release history.

## Maintainer responsibilities

The primary maintainer:

- protects the canonical-book boundary and provenance lock;
- triages issues, discussions, pull requests, and private vulnerability reports;
- reviews rights, data, dependencies, tests, documentation, and compatibility;
- approves or rejects all merges;
- maintains the supported runtime and required checks on a best-effort basis; and
- prepares release candidates for the repository owner's final release decision.

No backup maintainer currently has merge or release authority. That decision must be revisited before delegating administrative access.

## Decision and merge policy

- `main` is the protected integration branch.
- Public changes enter through pull requests; direct and force pushes are disabled.
- Required tests and governance checks must pass before merge.
- The primary maintainer provides the required approval.
- Only the repository owner may authorize a release or change licensing, canonical compatibility, security policy, or governance authority.
- A companion change that conflicts with the book is rejected or escalated to book governance.

See [CONTRIBUTING.md](CONTRIBUTING.md), [SECURITY.md](SECURITY.md), [SUPPORT.md](SUPPORT.md), [VERSIONING.md](VERSIONING.md), and [RELEASE.md](RELEASE.md).

