# Release and Deprecation Policy

## Release authority

Only the repository owner, Kenneth Terry, may approve a companion repository release. Maintainer approval of a pull request is not release approval.

## Release workflow

1. Confirm the exact compatible book version and source digest.
2. Verify licensing, provenance, dependency, synthetic-data, instructor-solution, and security boundaries.
3. Run the full supported-runtime validation in GitHub Actions using least-privilege permissions.
4. Perform a clean-environment build and test.
5. Create an immutable Repository Release Candidate with manifest and checksums.
6. Complete independent review and defect disposition.
7. Obtain repository-owner approval.
8. Create an annotated namespaced tag, archive, manifest, dependency inventory, and checksums.
9. Publish, redownload, and verify distributed files.

No deployment or package-publication automation is approved by this policy.

## Tagging

While the companion remains co-located with the book project, tags use the `companion-` namespace so the book's `v1.0.0` tag cannot be confused or replaced. The initial candidate is expected to use `companion-v1.0.0-rc1`; a separately approved final release may use `companion-v1.0.0`.

## Deprecation

Deprecation is announced in documentation and release notes for at least one minor release or 90 days, whichever is longer. Removal normally occurs only in a major repository release. A confirmed security or legal issue may require immediate withdrawal, but the owner must record the reason, affected versions, replacement or mitigation, and archive disposition.

See [VERSIONING.md](VERSIONING.md), [SUPPORT.md](SUPPORT.md), [SECURITY.md](SECURITY.md), and [GOVERNANCE.md](GOVERNANCE.md).

