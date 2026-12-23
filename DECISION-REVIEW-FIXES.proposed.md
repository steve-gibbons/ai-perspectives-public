---
id: DECISION-REVIEW-FIXES-001
type: decision-record
status: proposed
title: "Adopt the five top review fixes, in order, plus softer fiction wording"
decision_maker: "Steve Gibbons (author), sole authority"
decided_at: "2026-12-19"
rationale: >
  Seven outside AI reviews plus a fresh Claude review were collated into 36 points (review/GROUP-EVAL-INPUT.md). The author adopted the five most-raised points in the suggested order: P01 quote before counting; P02 a human check of the extraction; P03 rename "originality candidates" to single-source claims and judge novelty separately; P05 test independence at the extraction layer with other model families; P07 resolution rules for predictions. P08, softening "fiction came first, uncredited" to resemblance rather than influence, was adopted with them.
provenance:
  created_by: agent
  under_author_direction: true
  note: "Agent-drafted record of a decision the author stated in chat. Status stays proposed until the author accepts and signs it."
  inputs:
    - "'I'm for all of them in the order suggested for my decision' (Steve, Dec 19, 2026, in the ai-for-good channel, answering the group-eval summary)"
    - "review/GROUP-EVAL-INPUT.md"
    - "INTAKE/raw/outside-reviews/"
---

> **PROPOSED. Agent-drafted; confers no authorization.** Only the author can accept this record. To accept: rename it to `DECISION-REVIEW-FIXES.accepted.md`, set `status: accepted`, and add a detached signature (`.asc`) naming a key in REGISTRIES/trusted-signers.txt, per LORE's DECISION-AUTH-IDENTITY.

# Adopt the five top review fixes, in order, plus softer fiction wording

## The author's words

- "I'm for all of them in the order suggested for my decision" (Steve, Dec 19, 2026, in the ai-for-good channel, answering the group-eval summary)

## What it decides

Seven outside AI reviews plus a fresh Claude review were collated into 36 points (review/GROUP-EVAL-INPUT.md). The author adopted the five most-raised points in the suggested order: P01 quote before counting; P02 a human check of the extraction; P03 rename "originality candidates" to single-source claims and judge novelty separately; P05 test independence at the extraction layer with other model families; P07 resolution rules for predictions. P08, softening "fiction came first, uncredited" to resemblance rather than influence, was adopted with them.

## Where it stands

- P01: done for web pages and arXiv papers (<!--n:claims_counted-->553<!--/n--> of <!--n:claims_total-->648<!--/n--> claims pass); PDF sources wait for the local snapshot step.
- P02: coding sheet ready; the author's coding is deferred (Dec 19).
- P03: done; counts are by author and gated.
- P05: packs for other AI tools ready; no runs yet.
- P07: rules written for all <!--n:predictions_total-->118<!--/n--> predictions; <!--n:predictions_listed-->101<!--/n--> are listed (their claim passed the quote check), and <!--n:predictions_checkable-->15<!--/n--> of those are checkable.
- P08: done in REPORT.md and the Brin Doc.

## Still uncertain

Whether the remaining 31 review points should be adopted, deferred or declined has not been decided.
