# Third batch collected: five sources from the second Dec 23 screen

Status: proposed. Collected Dec 23, 2026 on the author's instruction ("1 and screen the op Ed's and essays", answering the question whether to raise the group cap so the six shortlisted candidates could come in). Each source is marked as picked under the draft selection rules (SOURCE-SELECTION.proposed.md, not yet signed) and will be rechecked once they are signed. New commentator sources are a fresh run against the frozen baseline (baseline/).

## What changed

- **Draft rule 6:** the group cap is raised from 8 to 10 in the proposed rules, with the reason recorded there. Draft rule 14 still allows no swaps.
- **Added:** five sources, 66 claims, every supporting passage copied from the page text in the browser Dec 23 (provenance/spans_batch10.json); all 66 pass the quote gate.

| id | source | base | stream | claims |
|---|---|---|---|---|
| B9 | Mohamed El Louadi and Emna Ben Romdhane, "Will Humanity Be Rendered Obsolete by Artificial Intelligence?" (arXiv v3, Nov 30, 2025) | Tunisia | 2 labeled preprint | 14 |
| C9 | Anye Nyamnjoh and Scott Timcke, "The stories shaping Africa's AI future" (UCT EthicsLab, Jul 2026) | South Africa | 1 institutional site | 12 |
| D9 | Debjani Ghosh with Nidhi Singh, "India's AI Ambitions and the Road to Viksit Bharat" (Carnegie India podcast, Jul 2, 2026) | India | 3 host transcript | 13 |
| D10 | Janet Vertesi, danah boyd, Alex Taylor and Benjamin Shestakofsky, "Reckoning with the Political Economy of AI" (arXiv v1, Apr 17, 2026) | United States and United Kingdom | 2 labeled preprint | 14 |
| E9 | Rajeev Sangal, "Why India Needs an AI Vision and Strategy" (IIIT Hyderabad blog, May 22, 2026) | India | 1 institutional site | 13 |

Groups now: A 8, B 9, C 9, D 10, E 9 (45 commentator sources, 60 in all).

## Not added

- **Melanie Mitchell's newsletter post** (Jun 9, 2026) fails draft rule 2: it is a two-paragraph note pointing to her Yale Review essay, which is a magazine page outside the approved streams. No substitute was chosen. Her own archive page shows a later post, "Misleading Metaphors and Real Risks" (Sep 10, 2026), which was not opened and would need the author's word.

## Caveats on the five

- **D9 is a machine-made transcript.** The page says it is AI-generated and may contain errors. Its passages match the page, but the page may not match what Ghosh said; each quote needs the audio checked before it is relied on. Claims come only from Ghosh's turns.
- **C9's first edition is a magazine's** (*Africa Is a Country*, Jul 7, 2026). The authors' institution republished it under CC BY-NC-ND with a note that the text is unchanged; that copy is the stream-1 edition read.
- **D10 was read in part:** the abstract, introduction, section 2, sections 3.1 and 3.4, the opening of 3.5, and section 4 through the second anchoring frame. It criticizes Anthropic, the maker of Claude, the extractor, among other AI companies; the conflict is noted in sources.csv.
- **E9's author led Mission Bhashini,** which the essay holds up as a model.
- **B9** criticizes B1 (AI 2027) and B7 (Yudkowsky and Soares) by name, which adds to Q4. No shared author with either.
- **Linked voices:** none of the ten named people shares a name with another source or a registered link (tools/linked_voices.py: 0 flags).
- **No claim joins** were added in tools/multi_ext.py for the new claims; overlaps with existing claims are left to the next clustering pass.

## Counts after the batch

results/DEMOGRAPHIC_SPREAD.md is regenerated: 26 of 40 voices are based in the United States or Canada (65%, was 71%); six voices are based outside North America, Europe and international bodies (was two). results/POLITICAL_SPREAD.md has a row for each new source.
