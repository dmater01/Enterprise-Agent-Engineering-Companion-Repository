# Getting Started

Run commands from the `companion-repository/` root with CPython 3.11:

```bash
python scripts/validate_all.py
python scripts/run_lab.py --scenario labs/chapter-01/scenario.json
python -m unittest discover -s tests -v
```

Standalone validation requires only this repository. If the canonical book source is available separately, its mapping lock can also be verified explicitly:

```bash
python validators/validate_source_lock.py --book-root /path/to/Enterprise_Agent_Engineering_Book
```

The optional source-lock command is not required by public CI and fails clearly when `--book-root` is omitted or does not contain the governed book files.

The lab runner is offline and uses a process-local demo receiver. A successful run prints a JSON record containing the contract digest, one effect receipt, the terminal journal state, and reconciliation evidence. It creates no durable external resource.

Start with the [repository map](repository-map.md), then select a chapter from the [book mapping](book-mapping.md). Read the corresponding chapter before using a scaffold; the scaffold intentionally does not repeat the lab instructions or technical explanation.

## Safety

- Do not replace synthetic fixture identifiers with real people or systems.
- Do not add credentials or production endpoints.
- Do not interpret schema validation as authorization.
- Do not adapt the demo receiver to a consequential service without real authentication, authoritative state, policy enforcement, durable idempotency, and operational review.
