---
status: candidate
created_by: agent (Claude)
date: 2026-12-29
---

# Public outcomes draft compared with the private draft verdicts

Status: candidate. A comparison only. It changes no verdict, status, REPORT.md line or rule. Both sides are drafts.

**What is compared.**

- Public side: `results/prediction_outcomes_draft_2026-12.md` on the unmerged public branch `agent/prediction-outcomes-gap1-draft` (steve-gibbons/ai-perspectives-public, head d7b0fac, Dec 25, 2026). Its own header says it is agent-drafted, single-family and unchecked; it does not say which agent or model family wrote it. It names no URLs and gives "source pointers" only.
- Private side: `results/PREDICTION_VERDICTS.md` and `results/prediction_rules.json` on private main 91856cd (Claude's draft verdicts of Dec 23, 2026, status proposed, each scored against a rule written in advance, with the sources it opened listed).

Neither side is independent. If the public draft was also written by a Claude model, agreement between the two counts as one family, not two. Pack P (blind scoring by other model families) is still the check that would count.

## Items both sides scored

| ID | Due | Private draft (rule-based) | Public draft | Same? | Why they differ |
|---|---|---|---|---|---|
| B1-01 | 2025-08-31 (passed) | met | partly met (high) | no | The private rule scores only "agent released to paying users" and "best OSWorld score below human baseline", and leaves the "coding agents change jobs" part unscored. The public draft grades the jobs part too. |
| B1-02 | 2025-12-31 (passed) | partial (Grok 4, 5.0e26, Epoch) | partly met / "upper end exceeded" (medium) | same band | The public draft's "up to ~9e26" is GPT-6 Astra, Sep 2026, after the deadline. Its "upper end exceeded" is not explained. |
| C2-06 | 2025-10-31 (passed) | met | met (high) | yes | Same evidence: GPT-5 around 8th by Oct 2025. |
| B1-05 part 1 | 2026-08-31 (passed) | part 1 not met (provisional) | can't tell (low) | no | Same finding (no public consolidation announcement). Private scores absence under its rule as not met, marked provisional; the public draft declines to score. |
| B1-04 | **2026-12-31** | not yet resolvable | partial / data incomplete (low-medium) | no | The private rule scores only the S&P 500's official close (at least 25% above the 2025 close; partial 15% to under 25%, or a fall in developer jobs for ages 22-25). The public draft scores before the close and on the unscored R&D multiplier. |
| A3-03 part 1 | **2026-12-31** | not yet resolvable (not searched) | too early / not yet met (medium) | roughly | Neither has searched for a peer-reviewed result crediting AI with the key insight. |
| B4-04 part 1 | **2026-12-31** | leaning not met (largest 9.4e26 is about 19x Gemini 1.0 Ultra's 5.0e25) | on track / partly met (medium) | no | Different 2023 baseline: the public draft uses "~2e25" (100x = 2e27); the private rule uses Epoch's largest 2023 model, 5.0e25 (100x = 5e27, partial band from 1.65e27). On either baseline no listed estimate reaches the rule's partial band. |

## Items only the public draft scored

| ID | Private rule says | Public draft |
|---|---|---|
| E2-06 (agentic AI deployed in 2025) | checkable, due 2025-12-31, **no private verdict drafted yet** | met (high) |
| E7-13 | not checkable: too vague | missed / too early |
| E2-05 | not checkable: too vague | partly met |
| C2-07 | not checkable: no date | missed on valuation; mixed on reputation |
| A1-03 | not checkable: too vague | too early / not yet met |
| A6-08 | not checkable: too vague | partly met |
| A5-04 | not checkable: no observable measure | partly met / too early |
| C3-09 | checkable, due 2027-12-31 | partly met |
| C6-04 | checkable, due 2028-12-31 | too early |

The public draft gives verdicts on six items the private rules (written in advance, unsigned) set aside as not checkable, and on two that are not due. Those verdicts have no rule to be scored against.

## Due on Dec 31, 2026

B1-04 (S&P 500 close), A3-03 part 1 (peer-reviewed AI-credited insight) and B4-04 part 1 (Epoch's largest estimate). All three can be checked from Jan 1, 2027, ideally by a non-Claude tool running the blind Pack P jobs (`crosscheck/batches/score-*.md`) first.

## Open questions for the author

1. Should outcome verdicts be scored only against the rules in `results/prediction_rules.json` (the private approach), or should the public draft's whole-prediction grading be kept beside them?
2. E2-06 is due and checkable but has no private draft verdict. Draft one?
3. The public branch has an unmerged outcomes draft and a second prompt pack. Keep it as a candidate, fold the useful parts into Pack P, or leave it?
