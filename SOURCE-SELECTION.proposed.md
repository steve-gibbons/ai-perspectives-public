---
status: proposed
title: Source-selection rules for the comparison corpus
drafted_by: Claude, December 22, 2026, at the author's request ("4 draft some")
accepted_on_instruction: none yet
---

# Source-selection rules (draft)

**Status: proposed.** These rules are drafted for the author to accept, change or reject. They describe how a source gets into the corpus from now on. The Phase 1 pilot's 41 sources were picked by hand before any rules existed; this draft also says how those picks are to be reported (rule 10). Phase 2's layers keep their own rules in phase2/SAMPLING_RULES.md, which these don't replace.

Why rules at all: three outside reviews in two rounds said the source list is hand-curated with no written criteria, and the pool test (results/POOL_SENSITIVITY.md) shows the headline single-source share moves with who is in the pool (87 percent with 8 authors, 68 percent with 20, 62 percent with the pilot's 26). Rules don't remove that dependence; they make it visible and repeatable.

## What a source must be

1. **Public and readable in full, free.** The whole text is open to anyone without a paywall or sign-in. An abstract, a press release or a third party's summary is not the source.
2. **About AI and the five questions.** A commentator source makes claims on at least two of Brin's questions (what's happening, where it's heading, what to do, criticism of others). A research source reports evidence that bears on at least one claim already in the corpus.
3. **Attributable and dated.** A named author or issuing body, and a date of publication or delivery.
4. **In the window.** Published 2023 or later, unless it is fiction or a historical source in a stream that says otherwise.
5. **One edition, recorded.** Read the version the author published. Where that is a PDF the checks here can't read, an official web edition of the same text counts: the issuer's own HTML page, or the author's accepted manuscript on arXiv or a similar open repository. The edition read is recorded with its address and date (provenance/spans*.json notes). An edition with different words (an op-ed, an interview, a talk) is a different source, not an edition.

## How sources are balanced

6. **Viewpoint groups.** Each commentator source is placed in one group: A lab leaders and builders, B safety and risk, C skeptics and critics, D economics, labor and policy, E non-US, pluralist and religious voices. Each group gets between 5 and 8 sources, so no group outweighs another by more than about 1.6 to 1. Research sources (F) are counted separately.
7. **Beyond the obvious names.** In each group, at least one source comes from outside the five most-cited voices for that group, so the corpus isn't only the people already famous for the argument.
8. **Geography and institution.** At least a quarter of commentator sources come from outside the United States or from international bodies, and no single organization supplies more than two sources.
9. **One author, one voice.** Works by the same author count as one author in every single-source count (as Amodei's two essays do now). A report written by a panel counts as the panel's, even when a corpus author chairs it, and the report says so where it matters. (Decided Dec 22, 2026, DECISION-LINKED-VOICES-RULE.proposed.md: the same person or organization counts as one voice, so Bengio's essay and the Safety Report he chaired count once, as do MIRI and its leaders' book pages. Looser links are shown beside the count, never merged.)

## How sources are added, swapped or dropped

10. **Phase 1 picks are disclosed, not redone.** The 41 pilot sources stay as picked, with each one's reason in sources.csv (why_picked). The report states that they were chosen by hand before these rules, and the pool test is rerun whenever the pool changes.
11. **Open nominations.** Anyone can nominate a source with the Nominate a source issue template. Each nomination is judged against rules 1 to 9 and logged in candidates/SELECTION-LOG.csv with the decision and the reason, accepted or not.
12. **Stand-ins.** A source that fails rule 1 or 5 can be replaced by a stand-in only if it is by the same author or authors and reports the same evidence or argument. A stand-in is marked as one in sources.csv, and its claims are extracted fresh from the stand-in's own text, never carried over from the original.
13. **Fixed before extraction.** The source list for a run is fixed before extraction starts. A change after that is logged with its date and reason, and the results are compared with the frozen baseline (baseline/) rather than silently replaced.
14. **Dropping a source.** A source is dropped only if it fails rules 1 to 4 (for example, the page disappears or turns out not to be the author's). Its claims are set aside, not deleted, and the drop is logged.

15. **Linked voices.** Before a source is added, it is checked against the register of linked voices (provenance/linked_voices.csv): same person or organization, contributors and signatories, same employer. The check runs on every commit and in CI (tools/linked_voices.py) and blocks a source whose authors share a name with another source or with a registered link until a person records the link or marks the pair as reviewed. Whether a link merges two sources into one author for counting is decided separately and recorded here.

## What these rules don't settle

Whether a viewpoint grouping is fair is a judgment; the rules only make it explicit and fixed in advance. They don't make the corpus representative of everyone writing about AI, only reproducible: someone else applying them to the same candidates should get a similar list.
