# Second batch: what was collected (Dec 23, 2026)

Status: proposed. Picked under the draft selection rules (SOURCE-SELECTION.proposed.md), which the author has not yet signed. On the author's instruction ("Collect now, marked"), each source below carries that mark in its extraction record (`added_in`) and in candidates/SELECTION-LOG.csv, and is to be rechecked against the rules once they are signed. A fresh run against the frozen baseline (phase1-baseline-2026-12-22): Phase 1 cluster ids are unchanged.

## Collected (3 sources, 29 claims, every passage confirmed on the page)

| id | group | source | claims | link in the register |
|---|---|---|---|---|
| A7 | A | Mark Zuckerberg, "Personal Superintelligence" (meta.com, Jul 30, 2025), read in full | 8 | L18: same employer as LeCun (C3), Meta |
| A8 | A | Ilya Sutskever interviewed by Dwarkesh Patel (host's transcript, Nov 25, 2025); Sutskever's turns only | 11 | L19: OpenAI in Nov 2023, with Altman (A3) and Toner (D3, D7) |
| D8 | D | Ethan Mollick, "The Organizational AI Gap" (One Useful Thing, Nov 30, 2026), read in full | 10 | none found |

Passages: provenance/spans_batch8.json. Every quote is 50 words or fewer. New claims stay at prediction null; Sutskever's "5 to 20" years answer (A8-07) carries a note and is not yet in the prediction log, because it needs a resolution rule. One new claim joins an existing cluster (A8-02 to Q1-014, poor generalization; tools/multi_ext.py, Claude's judgment for a person to check).

Groups after this batch: A 8, B 7, C 8, D 8, E 7. Every group is within draft rule 6 (5 to 8).

## Not collected (2)

- **Harari, Nexus excerpt (CBS News):** fails draft rule 2. The free excerpt is the book's opening chapter on what information is (carrier pigeons in two wars) and makes no claim about AI.
- **Hao, Empire of AI:** the publisher's own excerpt exists (penguinrandomhouse.com, Read Sample) and was read, but it fails draft rule 2. It is the Prologue, a narrative of the November 2023 board firing, with no appraisal on two of the five questions. It is used only as the evidence page for register link L19.

No substitute was chosen for either; that is the author's call. Group E stays at 7, so the batch does not need a ninth source in any group.

## Things to know before relying on these

- **Conflict of interest (D8):** several of Mollick's examples come from Anthropic: a product (Claude Tag), a reported Riemann Hypothesis proof made with Anthropic's newest model (D8-04, passed on as Mollick's report, not checked), and an Anthropic study of 58 companies (D8-09). The extractor is Claude, made by Anthropic.
- **Edited transcript (A8):** the host says the transcript is reworded to read like an essay, so the words are close to, not exactly, what was said.
- **A7 is a company vision statement** signed by its chief executive, not an argument with evidence; its claims are tagged as such.
- **Write-ups not rebuilt:** the generated counts and packs include these sources; REPORT's narrative sections and the role outputs were not rewritten for this batch.
