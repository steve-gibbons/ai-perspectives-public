# AGENTS.md: operating rules for agents working on ai-perspectives

This repo is a LORE deployment. LORE's core is carried, unmodified, by the `lore/` submodule (steve-gibbons/lore-draft, pinned commit). Its agent rules in `lore/AGENTS.md` apply here in full and win over anything below; `lore/CORE-INVARIANTS.md` is normative. `REGISTRIES/` and `SCHEMAS/` at the root are links into the submodule, so this repo and LORE share one status registry and one trusted-signer list.

**Authority:** Steve Gibbons (author) is the sole authority for accepting, promoting, publishing and interpreting ambiguity. Agents do bounded work and draft candidates.

## Rules specific to this repo

1. **Statuses.** Agents write only agent-writable statuses (candidate, proposed, derived, generated, evidence-only, quarantined, unknown, unresolved). Checker verdicts go in their own fields, never in `status`: the quote gate's verdict in `gate` (counted or set_aside), a quote or span check's result in `match` (verbatim, matched, weak, partial, not_found, unverifiable_here).
2. **Branches.** Agents work on a feature branch (`claude/...` or a named branch such as `lore-adoption`) and never push to `main`. The author reviews and merges.
3. **Decisions.** Decisions the author states in chat are drafted by agents as `DECISION-<NAME>.proposed.md` with the author's words quoted. Only the author renames one to `.accepted.md`, sets `status: accepted` and signs it (`.asc`). A record the author accepts by message but hasn't signed stays `status: proposed` with an `accepted_on_instruction:` entry citing his message; never write `author_preseeded`.
4. **Intake.** Outside AI reviews, other AI tools' replies and people's pasted coding land in `INTAKE/raw/` exactly as received, are frozen with `python3 tools/freeze_raw.py .`, and are never edited. They carry no authority: a claim is restored only when its quote passes the mechanical check.
5. **Provenance.** After changing any pipeline stage, rerun `python3 tools/lore_records.py .` so `records/TR-*.yaml` name the current inputs and outputs by SHA-256.
6. **Findings stay candidate.** REPORT.md and the Brin Doc are `candidate` until the author accepts them. Later-phase layers never change the Phase 1 headline findings.
7. **No fabrication.** Never invent quotes, sources or provenance. "Not found" and "couldn't check" are results.

## Before committing

```
python3 tools/check_quotes.py . && python3 tools/single_source.py .
python3 tools/lore_records.py .
python3 tools/lore_export.py .
python3 lore/TOOLS/lore_validate.py --dir . --path .lore-build
```

`tools/hooks/pre-commit` runs the checks; enable it with `git config core.hooksPath tools/hooks`.

## Completion report

End each piece of agent work with LORE's completion report (lore/AGENTS.md section 6): changed paths, commands run, check results, validator status, limitations, and open questions for the author.
