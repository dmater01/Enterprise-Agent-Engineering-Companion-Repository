# Public-Release Prerequisites

Owner Governance Gate 1A resolved the policy decisions required to prepare a Repository Release Candidate. RRC1 was reviewed at Gate 3 and was not accepted. Its three findings were addressed through focused remediation, and RRC2 is the current candidate. Public distribution still requires successful external review of RRC2 and explicit owner release approval.

| Prerequisite | Status | Release effect |
|---|---|---|
| Repository owner and visibility | Kenneth Terry; PUBLIC only after an accepted release candidate | Resolved for candidate preparation |
| Software/documentation license | Apache License 2.0; copyright 2026 Kenneth Terry | Resolved |
| Contribution and conduct enforcement owner | Kenneth Terry; public PRs; maintainer approval | Resolved |
| Security disclosure and response owner | Platform private reporting; Kenneth Terry; no email required | Resolved |
| Runtime maintenance window and owner | Current release only; best effort; Kenneth Terry | Resolved |
| Instructor-solution policy | Omitted | Resolved for public repository |
| Third-party runtime code/assets | No vendored or runtime package material | Resolved |
| Hosted CI actions | Commit-pinned `actions/checkout` and `actions/setup-python` | Resolved |
| Example-data rights | Generated synthetic data only | Resolved |
| CI budget and external services | GitHub Actions approved with default retention and least privilege | Resolved |
| Package/container registries | Not used | Resolved for initial release |

Current gate: RRC2 external review and defect disposition, separately authorized. Final release remains a separate owner decision; the repository owner remains the sole release authority.
