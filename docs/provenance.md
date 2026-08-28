# Provenance and Derivation

The source lock in `manifests/book-source-lock.json` identifies the exact final book digest and canonical chapter digests used for mapping. `manifests/asset-provenance.json` records each lab's chapter and canonical object. Standalone validation checks the packaged companion assets; when the canonical source is available, run `python validators/validate_source_lock.py --book-root /path/to/book-repository` as an optional integrity check.

Phase 1 does not copy canonical chapter prose or exact code listings. The Python protocol, synthetic scenarios, templates, and repository-flow diagram are companion-owned scaffolding derived from the book's governed engineering invariants. If a companion asset conflicts with the book, the book controls and the discrepancy must be reported.

The book owner authorizes redistribution of short canonical identifiers, titles, labels, and mapping metadata required for companion interoperability. Those mappings remain book-owned and outside Apache License 2.0. The authorization does not extend to full prose, substantial excerpts, full definitions, complete pattern or anti-pattern descriptions, case studies, or manuscript laboratory text. See the [rights inventory](../manifests/rights-inventory.md) and [NOTICE](../NOTICE).

Canonical diagram source files were not present in the governed asset tree, so no canonical figure was recreated or reverse-engineered.
