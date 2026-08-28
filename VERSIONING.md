# Versioning and Book Compatibility

## Initial designation

The repository is **v1.0.0-compatible**, meaning that its mappings and examples target *Enterprise Agent Engineering* v1.0.0. The compatibility designation does not change or replace the book version.

## Independent repository versions

Repository releases follow Semantic Versioning independently:

- patch: backward-compatible fixes and maintenance;
- minor: backward-compatible companion capabilities; and
- major: breaking repository interfaces, structure, runtime, or support-policy changes.

Every repository release records compatible book versions and source digests. A repository release never changes the book. A new book edition does not automatically change the repository version; compatibility must be reviewed and declared.

Companion maintenance may change wrappers, tests, or dependency constraints without changing the book when canonical meaning and provenance remain intact. A canonical-code correction requires the book's governed release process.

While co-located with the book project, release tags use the `companion-` namespace. See [RELEASE.md](RELEASE.md), [SUPPORT.md](SUPPORT.md), [CONTRIBUTING.md](CONTRIBUTING.md), and [GOVERNANCE.md](GOVERNANCE.md).

