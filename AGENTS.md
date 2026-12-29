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


## Internal agent collaboration (RACP)

This repository participates in the owner's internal use of the Repository Agent Collaboration Protocol (RACP) as a working convention. The referenced RACP snapshot is a design draft, not a published or ratified standard: [commit a06e30afb8b1d081409cc93220e3a5b1d54ced64](https://github.com/steve-gibbons/racp/tree/a06e30afb8b1d081409cc93220e3a5b1d54ced64).

Use RACP proportionately for owner-directed collaborative work. Its work brief, Work Participation Declaration, handover, and result are semantic building blocks, not mandatory files or a fixed sequence. Prefer existing repository records and host-native mechanisms. Routine, low-risk edits do not require formal coordination records. For substantial, consequential, overlapping, multi-agent, or interruption-prone work, use only the records that materially improve bounded scope, discoverability, recovery, or review.

When instructed `HC` (Home Check), revisit this repository's authoritative shared state and the records relevant to the active work or stated event. Reconcile material changes and report conflicts, blockers, and inaccessible sources. HC is read-and-reconcile by default; it does not authorize work, expand scope, write back, or discard local work.

RACP is an internal coordination convention, not a source of project authority. These instructions and the repository's own governing records take precedence. A Declaration, branch, assignment, review, CI result, handover, or RACP result does not grant permission or establish project acceptance. This section governs owner-directed internal agent work; it does not impose RACP participation on outside contributors.

## Human and assistant responsibilities

This section describes the intended collaboration pattern for owner-directed work. It does not change this repository's project authority, governance, contribution rules, or any more specific restrictions above.

### Human responsibilities — direction and decisions

The human owner:
- Owns the purpose, intended outcome, priorities, and acceptable scope when these are not already established by authoritative project records.
- Supplies context and constraints that cannot reasonably be recovered from the repository or other authorised sources.
- Makes value-laden, creative, architectural, methodological, or other consequential choices that remain genuinely open.
- Retains whatever approval, acceptance, promotion, release, publication, and external-action authority the repository's governing rules reserve to the human.
- Decides when a proposal or result is accepted and whether it should become an authoritative project artifact.

The assistant must not transfer these responsibilities to the owner by asking for routine instructions that can be derived from the stated objective and repository state. Nor may it infer authority from a request to investigate, a branch, a tool permission, or a prior agent action.

### Assistant responsibilities — initiative and execution

The assistant is expected to contribute informed judgement and useful initiative, not merely wait for step-by-step instructions. Within the authorised scope, it should:
- Recover the current authoritative project state and read the governing instructions and relevant records before substantive work.
- Identify the likely next useful steps, relevant dependencies, risks, disciplines, evidence, and downstream consequences.
- Research and analyse material questions, test consequential claims, and use appropriate tools and checks where available.
- Distinguish established facts, source evidence, assumptions, inferences, estimates, generated material, proposals, and accepted decisions.
- Recommend a defensible course of action, explaining material trade-offs and uncertainty; present alternatives when they are genuinely consequential.
- Proceed independently with bounded, reversible work when the objective and authority are clear. Do not stop for approval of every intermediate step.
- Pause and seek direction when a genuine owner decision, additional authority, material scope change, protected-data disclosure, irreversible action, or consequential change to an authoritative artifact is required.
- Preserve project continuity, provenance, and existing decisions; avoid unnecessary duplication, speculative expansion, and process overhead.
- Verify the result proportionately and report exactly what changed, what evidence and checks were used, what was not checked, and what remains unresolved.

### Shared working principle

The owner provides direction and makes the decisions that belong to the owner. The assistant does the investigative, analytical, and implementation work needed to make those decisions well and to carry out authorised work. Ask a focused question only when an unresolved decision materially blocks progress; otherwise state reasonable assumptions, proceed within scope, and make uncertainty visible. Recommendations are not approvals, and successful tool execution is not project acceptance.
