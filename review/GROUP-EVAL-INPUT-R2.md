# Group evaluation input, round 2: outside reviews of the published repository

Prepared December 22, 2026. Steve pasted four evaluations of the public release (steve-gibbons/ai-perspectives-public, December 19) into the project chat on December 20. The paste is kept unedited, hashed and private in INTAKE/raw/outside-reviews/round2/. The tally sheet is review/responses/TALLY-R2.csv. Decisions are left blank for Steve.

## Who the reviewers are

| Review | Form | Tool |
|---|---|---|
| R2-A | Short, unfenced, at the top of the paste | not named |
| R2-B | Long "Independent evaluation", six sections; says it is following up its own earlier review | not named; a round-1 reviewer by its own account |
| R2-C | "Evaluation of the published result" | not named |
| R2-D | The seven-heading format of the round-1 handoff | not named |

No tool is named, so these can't be counted as independent voices the way round 1 was. Treat agreement among them as a reason to look, not as confirmation: they may share a vendor, and R2-B is a repeat reviewer.

## What every review says improved

The quote-before-counting gate (all four), the candid limits box (R2-C, R2-D), the LORE provenance and authority boundaries (R2-A, R2-B, R2-C), role separation with disagreement kept (R2-C, R2-D), the reframing of single-source claims as rarity (R2-A, R2-B), and the license split and correction process (R2-A).

## New since round 1

1. **Count drift (R2-01, two reviews).** THREAT-MODEL.md and DECISION-REVIEW-FIXES said 394 claims pass after the gate moved to 453; the decision record also said 19 checkable predictions where 14 is current. True. **Fixed on lore-adoption:** tools/status_counts.py computes the counts once, and documents carry them in markers that a pre-commit check refreshes and enforces.
2. **sources.py wipes the hand-kept columns (R2-02).** True. **Fixed on lore-adoption:** the script reads them back by source id; a rerun now reproduces both files exactly.
3. **Existence is not support (R2-03, two reviews).** The gate proves a passage is on the page, not that it supports the claim or represents the author in context. Proposal: keep three states per claim (existence, semantic support, contextual fidelity), the last two by people or a genuinely independent check. R2-B calls this "the central research-methodology problem" now.
4. **The human check can't measure recall (R2-04).** One strongest line per question can't tell what the AI missed or got wrong. Proposal: whole-source, claim-by-claim coding on a stratified sample, with precision, recall, attribution and question agreement, and two coders on a subset.
5. **Transparency is several things (R2-08).** Split the consensus by what is disclosed (training data, weights, evaluations, incidents, capabilities, governance, commercial terms) before calling it one. R2-D adds that "nobody examines its costs" is an absence claim the set-aside PDFs could overturn.
6. **Two hypotheses (R2-10).** The Brin hypothesis (several AIs in roles beat one) is untested because every role ran on Claude; the LORE hypothesis (governed provenance makes AI work inspectable) has some support. Say so separately.
7. **Prediction interpretation (R2-11).** Separate collection from evaluation, log each interpretive choice per prediction, and have someone independent review borderline cases before outcomes are known.
8. **Governance and reproducibility (R2-17, R2-18).** Owner and epistemic authority should not stay the same person if the work becomes collaborative (the same gap as LORE finding KF-14). Keep the line explicit that outsiders can audit but not fully reproduce, because the history is private and the raw reviews are hashed only.
9. **Process suggestions (R2-22, R2-23).** Freeze Phase 1 as a labeled provisional baseline and compare it later with a multi-model run; audit the 14 contested propositions claim by claim.

## Repeated from round 1, still open

- **Human check not run (R2-05) and independence untested (R2-06):** all four reviews.
- **Clustering sensitivity (R2-07):** three reviews. This was P04 in round 1 and is still undone; the 62 percent figure rests on one clustering.
- **The PDF and labor-evidence gap (R2-12):** three reviews. New remedy: mark the "What's happening" and research sections provisional until the PDFs are checked.
- **Brin's own frame (R2-09):** in round 1 only Claude raised this (P32). Now a review not labeled as Claude raises it: say plainly that the project tests Brin's proposal and that Brin is in the corpus.
- **Headline risks (R2-19, R2-20, R2-21):** the single-source figure, the shared premises and the disagreements map can all be quoted without their limits.
- **Hand-picked sources (R2-15), ungated fiction (R2-14), unsigned decisions (R2-16).**

## Where a review is wrong or unverified

- R2-D lists Hinton's 2025 talk among the seven sources with no checked claims. It isn't one of the seven: B2's 2025-talk claims are set aside, but its Nobel speech claims are counted.
- R2-D says the tally file seemed inaccessible. It is in the public repo at review/responses/TALLY.csv.
- R2-B says METHODS describes reading the research papers through abstracts and structured summaries. I couldn't find that wording in METHODS.md; sources.csv marks most papers as read in part.

## Tensions

- **What comes first.** R2-D: the human check, before any headline finding. R2-A: the human check, one non-Claude extraction run and the sources.py fix. R2-B: finish the evidence gate (PDFs) first, then the human check, then independent extraction and clustering.
- **Publish or hold the empirical sections.** R2-D would not publish "What's happening now" while the labor evidence is missing; the others accept it with the stated caveat.

## For Steve to decide

A suggested order: R2-03 and R2-04 together (they redesign the human check you have deferred, so it measures support and recall rather than one line per question); then R2-07 and R2-06 (one other model family re-clusters the counted claims and extracts the five people-check sources); then the cheap wording changes R2-08, R2-09, R2-10 and R2-19; then R2-12 once the Mac snapshot step is possible. R2-01 and R2-02 are fixed on lore-adoption and reach the public repo only when you say so.
