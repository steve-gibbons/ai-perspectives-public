# AI Perspectives: comparing what people are saying about the AI boom

A working pilot of a proposal by David Brin: use several AIs to compare recent human writing about AI on five questions, then set them to critique each other, so that useful wisdom (or at least a clear map of the disagreements) can emerge from the "vast sea of sameness."

The five questions:
1. What's happening
2. Where it's heading
3. Proposals for least-bad outcomes
4. The authors' criticisms of each other
5. Degree of potentially useful originality

**What it is not:** a scorecard. The comparison is a briefing for human readers: it lays out claims, disagreements and evidence so people can judge them, and it never ranks authors or declares winners.

**Status: pilot, December 2026. Candidate, not accepted.** Read the findings with these limits:

- **Quote check:** a claim counts only when a supporting passage was confirmed on the source page. <!--n:claims_counted-->706<!--/n--> of <!--n:claims_total-->801<!--/n--> claims pass; the rest, mostly from <!--n:sources_no_checked-->5<!--/n--> PDF sources, are set aside until saved copies can be checked. The write-ups and the report are built from checked claims only.
- **Human check not done:** the quote check shows a passage is on the page, not that it supports the claim or represents the author fairly in context. People have checked support for <!--n:support_checked-->0<!--/n--> claims so far. The coding guide (human_check/CODING_GUIDE.md, version 2) measures support, fidelity in context and recall, and keeps the three states separate for every claim (provenance/verification_states.json).
- **Independence untested:** every extraction and analysis role ran on one model family (Claude). Packs for other families are ready (kit/OTHER_AI_PACKS.md) but haven't been run.
- **Decisions pending signature:** the decision records (DECISION-*.proposed.md) record the author's choices but await his signature.
- **Fiction stream ungated:** the speculative stream describes fiction and isn't put through the quote check.


## Governance (LORE)

**What LORE is, if you haven't met it.** LORE is an experimental framework by Steve Gibbons for recording not just what a project decided, but why, who had the authority to decide it, and what is still uncertain, in a form that people and AI agents can both read and neither can quietly rewrite. It is public at [github.com/steve-gibbons/lore-draft](https://github.com/steve-gibbons/lore-draft) (this repo pins draft version v0.6.2, commit `fc3e82d`); its README and MAP.md are the place to start. LORE is marked experimental and provisional, and its own license is evaluation-only for now.

Here it does three jobs. First, it keeps the AI doing the work from settling anything on the author's behalf: Claude can propose, but only the author can accept. Second, it freezes outside material (sources, outside AI reviews) by hash the moment it arrives, so later steps can't silently change what was read. Third, it records each step of the pipeline with the hashes of what went in and what came out, so a reader can trace any number in the report back to its inputs.

**What "proposed" and "signed" mean.** A decision record or rule set drafted by Claude has `status: proposed`, even when the author has agreed to it in a message; the message is quoted in the record. It becomes `accepted` only when the author signs it: the author changes the status and attaches a detached OpenPGP signature (`<file>.asc`) made with a key listed in LORE's trusted-signers registry. Anyone can check a signature with `gpg --verify <file>.asc <file>` against the author's public key in `lore/KEYS/`. The validator rejects an accepted record with no signature, which is how LORE makes a copied or forged "accepted" detectable.

**How it is wired in.** This repo is a LORE deployment: LORE's core (schemas, status registry, validator) is carried unmodified by the `lore/` submodule, pinned to a commit of steve-gibbons/lore-draft. Clone with `git clone --recurse-submodules`, or run `git submodule update --init` after cloning. Agent rules are in AGENTS.md. In short: agents use only LORE's agent-writable statuses, work on branches, and draft decisions as `DECISION-*.proposed.md`; only the author accepts, signs and merges. Outside material lands in `INTAKE/raw/` unedited and frozen by hash. `records/` holds one transformation record per pipeline stage, with SHA-256 of inputs and outputs. To check everything: `python3 tools/lore_export.py . && python3 lore/TOOLS/lore_validate.py --dir . --path .lore-build`.

## Start here

- **[REPORT.md](REPORT.md)**: the full write-up (summary, one section per question, disagreements map, shared blind spots, research vs commentary, historical parallels, tracked predictions, candidate books, participant kit, methods and limits).
- **[releases/PRELIMINARY-UPDATE-2026-12-29.md](releases/PRELIMINARY-UPDATE-2026-12-29.md)**: preliminary observations from the December 29 working copy (63 sources), labeled as preliminary; the selection rules behind it are not yet signed.
- **[sources.md](sources.md)** / [sources.csv](sources.csv): the <!--n:sources_total-->63<!--/n--> sources, with links, dates, why each was picked and how much was read.
- **[kit/PARTICIPANT_KIT.md](kit/PARTICIPANT_KIT.md)**: how anyone with a chat AI can add their own angle and have it checked by a shared critic prompt.

## What's in the repository

| Path | Contents |
|---|---|
| `extractions/A.json` to `F.json` | Every extracted claim (<!--n:claims_total-->801<!--/n--> nonfiction claims), with question, kind, paraphrase, short quote, the author's hedging, any dated prediction, and the evidence offered |
| `prompts/` | The instructions each AI worker received |
| `extractions/S1.json`, `S2.json` | The speculative stream: scenarios, mechanisms, imagined institutions and assumptions from 14 works of fiction and speculative essay |
| `results/speculative_comparison.md` | The dreamers set against the commentators: ideas that resemble earlier fiction, proposals fiction stress-tested, failure modes nobody addresses |
| `results/disagreements.md` | 14 contested propositions, who stands where, and a who-criticizes-whom table |
| `results/assumptions.md` | Load-bearing assumptions, shared blind spots, and premises nobody questions |
| `results/history.md` | Analogies the authors use, and relevant ones they don't |
| `results/research_vs_commentary.md` | What the first 10 research papers say about the commentators' empirical claims (written before F11 to F13 were added) |
| `results/predictions.json` | 118 predictions with horizons and concrete checks |
| `results/clusters.json` | Claims grouped by meaning in one pass, Dec 23, 2026 (the basis of the single-source count) |
| `results/clusters_v1.json` | The earlier grouping (Phase 1 clusters plus hand joins), kept for comparison |
| `results/single_source_claims.md` | Claims made by only one author (rare in this corpus; not a judgment of novelty) |
| `results/shared_claims.md` | Claims made by three or more sources |
| `results/single_source_by_source.md` | Share of each source's claims that no other source makes |
| `results/book_candidates.md` / `.json` | 43 candidate books for a book-scale run, ranked, with public stand-ins |
| `kit/CROSS_CHECK_KIT.md` | Copy-paste prompts for checking the results with other AI tools, plus how to combine their answers |
| `crosscheck/` | Paste-ready batches sized for free tiers, a results template and a tally sheet |
| `provenance/` | The quote-before-counting gate: which claims pass, which are quarantined and why |
| `crosscheck/HANDOFF.md`, `crosscheck/JOBS.md` | Start here for runs by other AI families: how to take a job and return it, and the generated board of open and finished jobs |
| `crosscheck/retrieve/`, `crosscheck/RETRIEVALS.csv` | Retrieval jobs for the five set-aside PDFs: how to save the official file and report its SHA-256; saved copies stay private |
| `crosscheck/recluster/` | Pack F: the counted claims for another AI family to re-cluster blind, at two granularities, and the comparison with Claude's clusters |
| `human_check/` | The people check of the AI's work: coding guide (support check on a 43-claim sample, whole-source coding for recall, a second coder), the sample, and the results |
| `human_check/CONTESTED_AUDIT.md` | A sheet for people or other AI tools to judge each of the 264 placements on the 14 contested propositions; `results/CONTESTED_CHECK.md` is the mechanical check of those placements and of the report's table |
| `results/POOL_SENSITIVITY.md` | How the single-source share changes when authors or whole viewpoint groups are left out, and with random smaller pools |
| `results/PREDICTION_INTERPRETATIONS.md` | Every judgment call behind the checkable prediction rules, and which rules were written after their deadline |
| `baseline/` | The frozen Phase 1 baseline (counts and data-file hashes) that later runs compare against |
| `CONTRIBUTING.md`, `.github/` | How to report a misquote, a missed claim or a source; CI that reruns every check (`sh tools/ci_check.sh`) |
| `review/` | The handoff for outside AI review (`HANDOFF.md`, one paste per tool), their responses and the group-evaluation tally |
| `plan-review/` | A short plan brief, one review prompt for other AI tools, a log template, and the group cross-check procedure for their reviews |
| `kit/OTHER_AI_PACKS.md` | Two jobs for other AI tools: independent extraction, and a search for missed gems |
| `AGENTS.md` | Rules for agents: LORE's agent rules plus this repo's specifics |
| `DECISION-*.md` | The author's decisions, drafted by agents as proposed until the author accepts and signs them |
| `INTAKE/` | Outside material at reduced trust: outside reviews, people's coding, other tools' replies, source snapshots |
| `records/`, `CORPUS-MANIFEST.yaml` | LORE transformation records per pipeline stage, and the corpus manifest (generated by tools/lore_records.py) |
| `lore/` | LORE's core, as a pinned submodule |
| `LICENSE`, `LICENSE-CONTENT.md` | Apache-2.0 for code; CC BY 4.0 for the project's text and data |
| `CORRECTIONS.md` | How to report a misquote, and what happens next |
| `tools/make_public_export.py` | Builds the curated single-commit public release (what is withheld and genericized goes in its PROVENANCE.md) |
| `results/REPORT_CHANGES_2026-12-19.md` | What changed in the findings when the write-ups were rebuilt from checked claims only |
| `ROADMAP.md` | The phases: what is in the pilot core and what comes after |
| `THREAT-MODEL.md` | What could undermine the project's integrity, and what is done about it |
| `TODO.md` | Open work, starting with the two gaps the threat model found |
| `tools/` | Scripts that rebuild the source list, the single-source counts, the status counts and the cross-check batches |

## Reproducing the counts

```
python3 tools/check_quotes.py .
python3 tools/single_source.py .
python3 tools/sources.py .
python3 tools/status_counts.py . --write
```
The source-class columns in `sources.csv` (`astra_source_class`, `class_note`) are kept by hand. `sources.py` reads them back by source id and writes them out again, so a rerun keeps them; a new source shows as "not yet classed" until someone fills them in. `status_counts.py` computes every headline count (claims checked and set aside, single-source claims, predictions) into `results/STATUS.json` and refreshes each count that README, REPORT, METHODS, THREAT-MODEL, ROADMAP, TODO and the decision records carry in a status marker (`<!--n:claims_counted-->706<!--/n-->`, which shows as plain 453). With `--check`, it fails on a stale count or on an unmarked "N of 571" count in those documents. `single_source.py` reads `extractions/`, `results/clusters.json` and the gate results in `provenance/claim_status.json`, and rewrites the three single-source files in `results/`. The cluster-building scripts (`tools/build.py`, `multi.py`, `validate.py`) run from the repository root.

## Copyright and use

No book text is included. Sources are public web pages, papers, speeches and transcripts, and every claim links to its source. Quoted passages are short excerpts for commentary and checking: at most 50 words from nonfiction public sources (essays, speeches, testimony, reports, papers), and at most 25 words from fiction and books. These limits are this project's house rule for brief excerpts with links, not a legal threshold. Claims are paraphrases made by AI and may contain errors; check the source before relying on any of them.

Spotted a misquote or a misattribution? Open an issue with the "Misquote or misattribution" template; see CORRECTIONS.md for what happens next.

## License

- **Code** (`tools/` and other scripts): Apache License 2.0, in LICENSE.
- **Text and data written for this project** (the report, write-ups, extractions, records): Creative Commons Attribution 4.0 International (CC BY 4.0), in LICENSE-CONTENT.md.
- **Quoted passages** belong to their authors and are reproduced briefly, with links, for commentary.
- **LORE**, in the `lore/` submodule, is under its own draft license (lore/LICENSE.DRAFT.md).

**Permission to run LORE here.** "As LORE's author, I permit anyone to run LORE's validator and tools, including in automated checks such as CI, on this repository, for the purpose of checking it." Steve Gibbons. Confirmed December 19, 2026: "Rebuild the write ups and I confirm the validator line".

## How to cite

Cite this repository by its tagged version where one exists (see CITATION.cff, which GitHub shows as "Cite this repository"). Cite LORE separately when you mean the governance framework rather than this comparison:

- Gibbons, S. *AI perspectives: a pilot comparison of public writing about AI on David Brin's five questions.* GitHub, 2026. https://github.com/steve-gibbons/ai-perspectives-public
- Gibbons, S. *LORE: a governed-memory experiment* (public draft, v0.6.2). GitHub, 2026. https://github.com/steve-gibbons/lore-draft

## Credits

Idea: David Brin. Built by Steve Gibbons with Claude (Anthropic). Giving the AIs different jobs, keeping disagreements and tracking predictions: suggested by Sean R. Shealy in public discussion of Brin's post.
