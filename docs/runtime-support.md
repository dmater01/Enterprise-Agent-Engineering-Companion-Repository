# Runtime Support Matrix

| Runtime/platform | Phase 1 status | Evidence |
|---|---|---|
| CPython 3.11 on Linux | Validated | Compile, unit, lab, schema, link, and secret checks |
| CPython 3.12 on Linux | CI candidate | Workflow matrix configured; hosted execution not authorized in this phase |
| Windows/macOS | Not claimed | Not tested |
| Containers | Not supported | No container image or registry decision |
| External model/tool providers | Not supported | Examples are provider-neutral and offline |
| Production services | Prohibited default | Demo receiver only |

The supported standalone command is `python scripts/validate_all.py`; it requires no external book checkout. A co-located canonical source can be checked optionally with `python validators/validate_source_lock.py --book-root /path/to/book-repository`. The optional source-lock check is not a public CI dependency. Support is best effort, covers the current repository release only, and is owned initially by Kenneth Terry as primary maintainer.
