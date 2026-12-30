# Methods and limits

## How it was done

1. **Sources.** 31 commentators chosen for range of viewpoint, in five groups: (A) lab leaders and accelerationists, (B) safety and existential-risk voices, (C) skeptics and "normal technology" voices, (D) economics, labor and US policy, (E) non-US, pluralist and religious voices, plus Brin himself. A sixth group (F) holds <!--n:sources_research-->15<!--/n--> research papers and reports on the empirical questions the commentators argue about most (three labor studies were added on December 22 under the draft source-selection rules). Each source's link, date and the reason it was picked are in the source list at the end.
2. **Extraction by slice.** Five AI workers each read one group's sources in full where possible and wrote down each author's claims on the five questions, with short quotes, the author's own hedging, any dated predictions, and the evidence offered. A sixth did the same for the research papers.
3. **Different jobs, not identical summaries.** Separate workers then took the whole set with one job each: a disagreement mapper and prediction tracker, an assumption challenger, a historical-parallels finder, a research-versus-commentary checker, and a claim clusterer.
4. **Single-source claims counted, not judged.** The clusterer grouped claims that assert the same thing. Since Dec 23, 2026 the groups are one pass over every counted claim, ignoring when its source was added (results/RECLUSTER_ONEPASS.md); the earlier grouping, which joined later claims to Phase 1 groups by hand, is kept as results/clusters_v1.json. A script (tools/single_source.py) then counts how many voices make each claim, using only claims that passed the quote check. One voice is one exact author string, or one person or organization behind two sources (tier 1 in provenance/linked_voices.csv; the author's ruling of Dec 22, 2026). A claim made by only one voice is a single-source claim: rare in this corpus, which is not the same as new, true or useful. Novelty and usefulness are separate judgments for people.
5. **Quote before counting.** tools/check_quotes.py admits a claim to any count only when its quote, or a supporting passage found later, is confirmed on the source page: against a saved local copy when one exists, otherwise by the cloud browser's own text filter on the live page (provisional, dated). Everything else is set aside, with the reason recorded in provenance/claim_status.json.
5. **Disagreement kept, not resolved.** No worker was asked to reach a verdict. Minority positions are kept visible on purpose.

6. **A separate speculative stream.** Fiction and speculative essays were extracted with a different schema (scenarios, mechanisms, institutions, assumptions), never scored as forecasts, and compared with the nonfiction by a dedicated worker (results/speculative_comparison.md).

## Limits

- **Shared training data.** Every worker in this pilot is the same underlying model (Claude) given different jobs and different slices. That breaks up some sameness, but not all: the models share training data and blind spots. A stronger version would use models from different companies for different roles, especially the critic pass.
- **Source selection shapes everything.** 31 commentators and 10 papers is a small, hand-picked set. Someone else would pick differently, and the "single-source" counts depend entirely on who is in the pool. The source list and the reason for each pick are published so the choices can be contested.
- **Reading was imperfect.** Pages were read through a tool that summarizes long pages, and very long texts were cut off. Several sources were read only in part, and a few were substitutes for texts that were blocked or paywalled (for example, Chiang's New Yorker essay and Brin's WIRED essay were unavailable, so their own other public writing was used). Each source's notes say exactly what was read.
- **Extraction and clustering are model judgments.** The single-source count is mechanical once claims are grouped, but the grouping itself was done by a model. Two groupings by Claude agree only moderately; both are published and can be edited and recounted.
- **No ground truth for the future.** Forecasts can't be checked yet. That is why predictions are logged with dates and checks rather than judged.
- **Quick external checks.** The few "what happened" entries for passed predictions came from quick web searches on December 19, 2026, and should be verified before anyone relies on them.
- **Copyright.** No book text was used. Quotes are 25 words or fewer and linked to their sources.
- **Fiction access.** Five of the seven post-2000 works were read only through synopses, reviews and interviews, so their mechanisms are partly the authors' and reviewers' framings. The 14 works lean Anglophone and dystopian.

## Phase 2 layers (planned)

Four institutional layers are approved but not collected: public comment dockets, earnings calls versus public statements, the OECD AI policy observatory, and US congressional hearings. Their sampling rules were written before any collection, in `phase2/SAMPLING_RULES.md`. Their results will be reported separately and will not change the Phase 1 counts.

## Governance

The repo follows LORE (lore/ submodule; AGENTS.md). Every claim is an agent output and holds only an agent-writable status: `derived` once its quote passes the gate, otherwise `quarantined`. Checker verdicts live in their own fields (`gate`, `match`). Each pipeline stage has a transformation record in records/ naming its inputs and outputs by SHA-256. Outside material is reduced-trust intake in INTAKE/raw/, frozen by hash. The author's decisions are decision records the author accepts and signs.

On December 19, 2026 the role write-ups and the report were rebuilt from quote-checked claims only (role workers rerun over provenance-gated claims); results/REPORT_CHANGES_2026-12-19.md lists what changed.
