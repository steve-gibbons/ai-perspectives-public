# To do

## Gap 1: verify the outcomes of predictions already due
- [ ] For each prediction in `results/predictions.json` listed as passed or due in 2026 in `results/disagreements.md` (16 entries; the 8 with machine-readable years are batched in `crosscheck/batches/predictions-due.md`, so add the other 8 by hand), find a primary source for the outcome (official statistics, the lab's own announcement, a peer-reviewed or expert assessment). Record the link, the date read, and a verdict: met, partly met, missed, too early, or can't tell.
  - **2026-12-25 agent draft:** First public-source pass is in `results/prediction_outcomes_draft_2026-12.md` (candidate). Table 1 covers the original 8-item batch; Table 2 covers eight additional 2025–2026 horizon items. Independent multi-family checks and author ruling still required before any update to disagreements.md / REPORT.md.
  - Ready independent-check prompt: `crosscheck/batches/independent-check-prompt.md`.
- [ ] Have at least two people or tools check each verdict independently (prompt C in `kit/CROSS_CHECK_KIT.md` or the new independent-check-prompt.md). Where they disagree, a person decides and writes down why.
- [ ] Replace the pilot's quick-search notes in `results/disagreements.md` and `REPORT.md` with the verified entries.
- [ ] Set a recurring review date (for example, each January) for predictions that fall due that year.

## Gap 2: test independence from Claude
- [ ] Run the cross-check kit on a random sample of claims with at least three non-Claude tools (planned: ChatGPT, Gemini, Perplexity, Grok, DeepSeek free tiers; Siri noted as possibly not independent of ChatGPT).
- [ ] Re-run one extraction slice (suggest slice C, six sources) entirely on a non-Claude model and compare the claim sets: what each found that the other missed.
- [ ] Re-cluster the counted claims with a non-Claude model and compare single-source counts. Pack F is ready (crosscheck/recluster/, tools/compare_clusters.py); waiting on runs.
- [ ] Report the agreement rates, and the splits, in `results/cross_check_summary.md`.

## Other follow-ups from the threat model
- [ ] Make a verbatim quote required for every claim, and write a script that checks each quote appears in a saved copy of the source text.
- [ ] Save a copy (or hash) of each source text as read, with the date.
- [ ] Write source-selection rules and open a nominations process (GitHub issues work).
- [ ] Turn on branch protection and pull-request review before the repo goes public.
- [ ] Tag the pilot as v0.1 before the first outside review.

## From the revised threat model (Dec 19)
- [ ] When the cross-checks run, report agreement as independent voices (Siri plus ChatGPT as one; note any tool that relays another vendor's model).
- [x] Decide whether linked voices change the counting rule: decided Dec 22, same person or organization counts as one voice, the other measures shown beside it (DECISION-LINKED-VOICES-RULE.proposed.md).
- [ ] Re-check the <!--n:sources_monitored-->13<!--/n--> monitored sources (<!--n:sources_monitored_ids-->B1, B4, B5, B6, B7, C7, C8, D2, D7, E7, F12, F14, F15<!--/n-->) before the first outside release.
- [ ] Decide how to handle public participants in the tally (identity, one entry per person per run) before opening the kit widely.
- [ ] Widen the speculative stream beyond Anglophone, mostly dystopian works, including at least one work that stages a market-governed AI world going well.

## From the adopted review fixes (Dec 19)

- [ ] Run `python3 tools/snapshot_sources.py .` on a normal computer (Steve's Mac, once it's back after the move). Until then the claims from PDF sources (D1, D2, D3, E2, F2) stay quarantined; none has an official web edition of the same text (searched Dec 22). B4, the International AI Safety Report, passed on Dec 22 through its own web edition, and F1 through the authors' version on arXiv, along with B2's dig.watch transcript, which blocked the cloud browser.
- [ ] Delegated Dec 23 (author: "delegate the retrieval via handoff"): five retrieval jobs, R-D1 to R-F2, on crosscheck/JOBS.md. Each needs two matching saves by different people (or one by the author), then `tools/land_retrieval.py`, `tools/freeze_raw.py` and the quote check. Saved copies stay private.
- [ ] Review the 14 claims whose supporting passage was only weak (provenance/spans_batch*.json, match "weak").
- [x] Check the F group (arXiv papers) for spans on arXiv's own abstract and HTML pages (Dec 19: 59 of 64 matched).
- [ ] Fill predictions' stated wording from verified spans and review the thresholds set for words like "about".
- [x] Rerun the role outputs that still reflected only the Phase 1 sources (results/assumptions.md, results/research_vs_commentary.md, results/history.md) on all checked sources (Dec 23, after REPORT.md and results/disagreements.md). Still Claude-only: a second model family should redo them blind (job board).
