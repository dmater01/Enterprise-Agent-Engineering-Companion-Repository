# Canonical Source Inclusion Inventory

Inventory against the locked 24-chapter manuscript:

| Source class | Count observed | Phase 1 treatment |
|---|---:|---|
| Governed laboratories | 24 | Mapped one-to-one; safe executable scaffold created for each |
| Governed checklists | 24 | Mapped one-to-one; blank reusable checklist template provided |
| Design patterns | 241 | Owner-authorized title/identifier mapping plus blank template; prose not copied |
| Anti-patterns | 322 | Owner-authorized title/identifier mapping plus blank template; prose not copied |
| Python code fences | 49 | Inventory only; exact book listing mirrors remain excluded because the book is a separately licensed work |
| JSON code fences | 15 | Inventory only; companion-owned schemas and scenarios supplied separately |
| YAML code fences | 2 | Inventory only; no canonical extract |
| SQL code fences | 1 | Inventory only; no canonical extract |
| Text code fences | 330 | Not treated as executable listings |
| Governed editable diagram sources | 0 located | No reverse engineering; one companion-only source created |
| Instructor solutions | Not authorized | Omitted from the tree |

The companion Python protocol is new Apache-2.0 scaffolding that implements cross-book safety invariants. It is not represented as a byte-exact manuscript extract. Exact book-listing extraction remains a separately authorized activity and is outside the companion license unless the book rights holder explicitly adds it.

Short chapter and canonical-object identifiers, titles, labels, and mapping metadata are redistributed under the book owner's limited interoperability authorization recorded in `rights-inventory.md`. They remain book-owned and are not relicensed under Apache License 2.0.
