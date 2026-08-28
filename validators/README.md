# Validators

The validators are reader-useful, offline, standard-library checks:

- `validate_source_lock.py` — detects drift from the mapped book baseline;
- `canonical-objects/validate_ids.py` — verifies 24 unique lab mappings;
- `schemas/validate_scenarios.py` — rejects missing and unknown scenario fields;
- `schemas/validate_action_contract.py` — checks complete immutable contract shape and digest binding;
- `schemas/validate_receipts.py` — checks effect receipt shape and reconciled terminal state;
- `examples/check_examples.py` — compiles code and executes all 24 lab scenarios;
- `links/check_internal_links.py` — resolves companion Markdown file links; and
- `scan_secrets.py` — detects common credential-shaped material.

They are independent companion tools, not the book repository's publication validators.
