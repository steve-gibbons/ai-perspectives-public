---
status: candidate
created_by: agent (Claude)
date: 2026-12-29
data: review/prediction-precheck-2026-12-29.json
---

# Precheck of the three predictions due Dec 31, 2026

Status: candidate. Claude's precheck, two days before the deadline. It changes no verdict in `results/prediction_verdicts.json`, no rule, and no REPORT.md line. Each part is read against its rule in `results/prediction_rules.json` and the author's own words (the spans already matched in `provenance/`), not against the paraphrase. All research here is Claude's alone; Pack P (blind scoring by other model families) is still owed and should be run from Jan 1, 2027 without showing the tools this file.

| ID | Rule (short) | Where it stands on Dec 29 | Candidate verdict | Confidence |
|---|---|---|---|---|
| B1-04 | S&P 500 2026 close at least 25% above 2025's 6,845.50 (met 8,556.88; partial 7,872.33, or developer jobs aged 22-25 fall in the CPS) | 7,418.97 on Dec 28, +8.4% | index: leaning not met; jobs path: can't tell yet; overall not yet resolvable | high on the index miss |
| A3-03 pt 1 | A result accepted by experts as solving a recognized open problem, or peer reviewed, whose authors credit an AI system | Erdos unit distance conjecture disproved by an OpenAI model (May 20, 2026); nine outside mathematicians attribute it to the model | met | medium-high |
| B4-04 pt 1 | Epoch lists a model with at least 100x the largest 2023 model (Gemini 1.0 Ultra, 5e25: met 5e27, partial 1.65e27) | Largest is GPT-6 Astra, 9.4e26, about 19x | not met | medium |

## B1-04: stock market up about 30% in 2026

Author's words (AI 2027, Late 2026): "The stock market has gone up 30% in 2026" and "The job market for junior software engineers is in turmoil". The R&D multiplier ("making algorithmic progress 50% faster", Early 2026) is not scored by the rule.

S&P DJI gives the index's 2025 price gain as 16.39%, matching a 2025 close of 6,845.50. The latest close found is 7,418.97 (Dec 28, 2026, secondary site), up 8.4%. The partial band needs about another 6.1% in three sessions, so the index part will almost certainly miss.

The rule's other partial path, employment of software developers aged 22-25 falling during 2026 in the BLS Current Population Survey, cannot be read as written from BLS's published table: table 11b has 20-24 and 25-34 columns (2025: 140 thousand software developers aged 20-24). It needs CPS microdata or an author ruling. Stanford's ADP-based index for 22-25 (not the rule's source) gives no clean within-2026 change.

**Check on Jan 1:** S&P DJI's official Dec 31, 2026 close. If below 7,872.33, the verdict turns on the jobs path once BLS posts 2026 annual averages (usually in January).

## A3-03 part 1: systems that find novel insights in 2026

Author's words: "2026 will likely see the arrival of systems that can figure out novel insights."

On May 20, 2026 OpenAI announced that an internal general-purpose reasoning model disproved Erdos's unit distance conjecture. The same day Alon, Bloom, Gowers, Litt, Sawin, Shankar, Tsimerman, Wang and Wood posted "Remarks on the Disproof of the Unit Distance Conjecture" (arXiv:2605.20695), opening: "The following result is due to an internal model at OpenAI." That meets the rule's expert-acceptance branch. No journal version was found; the rule does not need one.

Caveats: the remarks credit the model with the result and proof, not in the words "key insight", which the author may want to rule on. OpenAI is the predictor's company, so the verdict rests on the outside mathematicians, not the announcement. Later 2026 claims that involve Anthropic were left out: Claude is not an independent judge there, and they are contested.

**Check on Jan 1:** nothing date-dependent. Optionally, whether a journal has accepted the remarks or any author has qualified the attribution.

## B4-04 part 1: about 100x 2023's largest training compute by end of 2026

Author's words (International AI Safety Report 2025): "by the end of 2026 some general-purpose AI models will be trained using roughly 100x more training compute than 2023's most compute-intensive models". The report names no 2023 model or FLOP figure.

Epoch's largest estimate is GPT-6 Astra (Sep 3, 2026), 9.4e26 FLOP, interval roughly 5e26 to 2e27. On the rule's baseline (Gemini 1.0 Ultra, 5e25) that is about 19x: not met, and even the interval's top (40x) would only be partial. On the public draft's baseline (GPT-4, about 2.1e25) it is about 45x: partial under our rule. The interpretation table asks for both readings when they differ, so both are given.

**Check on Jan 1:** re-read Epoch's frontier and notable files, record the version or download date, and look for any model published by Dec 31, 2026 at or above 1.65e27.

## Compared with the public draft

The unmerged public branch `agent/prediction-outcomes-gap1-draft` (d7b0fac, agent-drafted, single-family, unverified) was read as background only. It grades B1-04 "partial / data incomplete" on unscored parts, A3-03 "too early / not yet met" on a stricter at-scale reading, and B4-04 "on track / partly met" on the smaller 2e25 baseline. None of its verdicts is used here.

## Conflict found (outside this task's scope)

This read of Epoch's frontier file shows Grok 4 at 3.00001e26, GPT-4.5 at 2.5e26 and Grok 3 at 2.3e26. The Dec 23 B1-02 draft recorded 5.0e26, 3.8e26 and 3.5e26. Epoch may have revised its estimates, or one of the two summarised reads is wrong. B1-02's partial band (from 3e26) holds either way, but only just on the new figure. B1-02 is not changed here.

## Limitations

- Claude-only research; no other model family has checked any of it.
- epoch.ai and arxiv.org are blocked from this shell, so every Epoch figure and arXiv quote was read through a summarising fetch tool, not mechanically. New quotes are marked `match: unverifiable_here`.
- The S&P DJI index page and dashboard did not load; the 2026 level is from a secondary site and the 2025 level from Kiplinger, checked against S&P DJI's 16.39%.
- Quote limit: every quote here is under 50 words.
