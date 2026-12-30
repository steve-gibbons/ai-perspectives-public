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

6. **Viewpoint groups.** Each commentator source is placed in one group: A lab leaders and builders, B safety and risk, C skeptics and critics, D economics, labor and policy, E non-US, pluralist and religious voices. Each group gets between 5 and 10 sources, so no group outweighs another by more than 2 to 1. (Raised from 8 on Dec 23, 2026 on the author's instruction, '1 and screen the op Ed's and essays', so that six candidates from the screen for non-Western, Global South and women's voices could come in; draft rule 14 allows no swaps.) Research sources (F) are counted separately.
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

## Stream 7: signed op-eds and essays on news and magazine sites

Added Dec 23, 2026 on the author's instruction ("Add the stream"), after the op-ed screen (candidates/screen/OPED-SCREEN-2026-12-23b.md) found that the only Latin American voices in reach were newspaper columns. Proposed until signed, like every rule here.

16. **Signed op-eds and essays.** A column, op-ed or essay on a newspaper, magazine or news site can be a commentator source when all of these hold:
    - **The author's own argument, signed.** A named author or authors, writing in their own voice. News reports, features, wire stories, interviews, unsigned editorials, explainers and event write-ups stay outside the streams, even when they quote the right people.
    - **Free in full on the outlet's page.** Rule 1 applies as written: no paywall, sign-in or "subscribe to continue" cut, and no way round one. A page that shows a subscribe button but the whole text is fine.
    - **Two questions on a full reading.** Rule 2 is judged on the whole text and on the author's own points, not on the screen's tags or on views the author only reports.
    - **First edition preferred.** Where the piece says it ran elsewhere first, read the first edition; where the author's own site or institution carries it, that copy is a stream-1 source instead (as with C9).
    - **One piece per author per run,** and no more than two stream-7 sources from one outlet.
    - **No more than two stream-7 sources in any one group,** so newspaper columns don't replace the longer forms in the other streams.
    - **Original language kept.** Supporting passages stay in the original language; the English claim is marked as Claude's translation and checked by a second reading before it counts (the handling drafted in candidates/screen/SHORTLIST-2026-12-23b.md).
    - **Monitored.** News pages are edited, moved and put behind paywalls later, so every stream-7 source is classed monitored and its address and reading date are recorded.
    - **Quote limit.** The nonfiction limit (50 words) applies.

## Stream 8: vendor-sponsored pieces

Drafted Dec 30, 2026 on the author's instruction ("Draft it"), after his question "what about a bucket for vender produced pieces? They are common, but easily tainted" (Dec 30, 2026). The example that raised it: "The great acceleration: CIO perspectives on generative AI", MIT Technology Review Insights, sponsored by Databricks, July 2023. That report is not collected and is not in the corpus; it is named here only to illustrate the rule. Proposed until signed, like every rule here. Rule 17 adds a stream; it changes no other rule and no existing count.

17. **Vendor-sponsored pieces.** A piece whose making or publishing a vendor paid for, commissioned or produced can enter only through this stream, fenced off from the headline.
    - **Who is a vendor.** A company that sells AI models, AI products or services, or the chips, cloud, data platforms or consulting sold for building and running them. Its subsidiaries, and trade groups funded mainly by vendors, count as the vendor.
    - **What counts as vendor-sponsored.** Any of these:
      - a label on the piece or its landing page such as "sponsored by", "in partnership with", "in association with", "produced for", "commissioned by", "made possible by", "brought to you by" or "paid content";
      - a publisher's sponsored-content arm, such as MIT Technology Review Insights, whose work names a sponsor;
      - an analyst or consulting report that a vendor licenses and hosts on its own site ("complimentary copy", "reprint");
      - a vendor's own corporate or unsigned publication about AI: a survey, white paper, e-book, "state of AI" or "AI index" report, or report by its marketing or market-research arm.
      Where a piece names a sponsor anywhere (front matter, footer, methodology note, acknowledgments), it is in this stream even if the headline byline is the publisher's.
    - **What stays out of this stream.** A signed essay, talk or interview in a named person's own voice stays in its own stream even when the person works for a vendor (as group A's lab leaders do); their employer is already shown by the group and by the register's same-employer tier. A research paper with named authors stays in stream 2, with any vendor affiliation or funding recorded in its source record. Earnings calls and regulatory comments belong to the Phase 2 layers (phase2/SAMPLING_RULES.md), which keep their own rules.
    - **Fence 1: labeled, with the sponsor on every claim.** Each stream-8 source records the sponsor, the exact sponsorship label as it appears, and where it appears. Every claim extracted from it carries the sponsor's name, and every table, report line and export that shows the claim shows the sponsor beside it.
    - **Fence 2: the sponsor is the voice.** Under the linked-voices rule (rule 9 and DECISION-LINKED-VOICES-RULE.proposed.md), a stream-8 source counts as its sponsor, an organization, not as the publisher or the named writer. The Databricks example counts as Databricks, not as MIT Technology Review. Two pieces with the same sponsor are one voice however many publishers carry them, and the register gets a tier-1 row of kind "same sponsor" for them. A sponsored piece whose sponsor employs a corpus author is linked to that author at the same-employer tier (shown beside the count, not merged), unless that author signed the sponsored piece, which makes it the same person (tier 1).
    - **Fence 3: beside the headline, never inside it.** Stream-8 sources sit in their own group (V), outside the viewpoint groups A to E and outside their caps, like research sources (F). Their claims pass the same quote gate as every other claim, but no headline figure counts them: not the single-source share, not the shared-claims count, not the number of voices on a claim. Where a cluster also holds a claim from a source outside this stream, the sponsor is listed beside that cluster as also making the claim; the cluster's count comes from the independent sources alone, so a vendor can never turn a single-source claim into a shared one. (Ruled Dec 30, 2026, between this strict reading and a looser one in which the sponsor adds one voice once an independent source agrees: "Keep it strict".) Each report that gives the headline also gives the same figure with stream 8 included, so readers can see the difference.
    - **Fence 4: self-interest flagged.** A claim that favors the sponsor's own product, a product category it sells, or demand for what it sells, is flagged self-interested, with a one-line reason naming the product (in the Databricks example, the case for a single shared data platform, a lakehouse, which Databricks sells). A flagged claim is never counted, in or beside the headline, even where an independent source makes the same claim; the independent source's claim counts on its own. The flag is a judgment and is listed for a person to check, like the cluster joins.
    - **Surveys say how they were made.** A sponsored survey counts only if it states its sample size, who was asked, and when the fieldwork ran. Rule 4's window applies to the publication date, but the fieldwork dates are recorded and every claim drawn from the survey is dated by its fieldwork, not its publication (the Databricks survey was taken May to June 2022, before ChatGPT's release, and published in July 2023). A survey whose questions were written by the sponsor's own staff is marked so where the piece says it.
    - **Free in full.** Rule 1 applies as written: a form that asks for an email address, phone number or job title before showing the text is a sign-in, and the piece fails.
    - **Caps.** One stream-8 source per sponsor per run, and no more than five stream-8 sources in a run.
    - **Monitored.** Sponsored pages are often moved, re-gated or taken down when a campaign ends, so every stream-8 source is classed monitored, with its address, reading date and a hash of the text read.
    - **Quote limit.** The nonfiction limit (50 words) applies.
    - **Existing sources are not reclassified by this rule.** If a source already in the corpus turns out to meet the definition above, it is listed for the author to rule on; nothing moves until he does.

## What these rules don't settle

Whether a viewpoint grouping is fair is a judgment; the rules only make it explicit and fixed in advance. They don't make the corpus representative of everyone writing about AI, only reproducible: someone else applying them to the same candidates should get a similar list.
