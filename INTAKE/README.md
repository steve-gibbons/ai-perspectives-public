# INTAKE (LORE)

Material from outside this repo's own pipeline arrives here, at reduced trust.

- `raw/` holds what was received, exactly as received, and is never edited afterwards. Every file's SHA-256 is recorded in `RAW-MANIFEST.sha256` (run `python3 tools/freeze_raw.py .` after adding files; LORE validator Check 6 verifies it).
  - `outside-reviews/`: the plan reviews other AI tools wrote on Dec 19, as Steve pasted them, and Grok 4.5's Dec 26 plan review and evaluations (`2026-12-26-grok-*.md`), which Steve landed on the public repo first (public commit f6eda26) and which were copied here byte for byte.
  - `human-coding/`: coding sheets people paste back, one file per person and source (`<coder>-<ID>.txt`). Their pasted text is the record.
  - `other-ai/extraction/` and `other-ai/gems/`: replies from other AI tools to the packs in kit/OTHER_AI_PACKS.md (`<tool>-<ID>.txt`).
  - `sources/`: raw snapshots of the source pages (from tools/snapshot_sources.py).
- `quarantine/`: received material under evaluation that shouldn't be relied on yet.
- `normalized/`: things derived from raw intake, such as `sources/<ID>.txt`, the plain text the quote check reads.

Nothing in raw intake is authoritative. Outside reviews and other tools' replies are `evidence-only` at most; a claim is restored only when its quote passes the mechanical check, and decisions stay with the author.
