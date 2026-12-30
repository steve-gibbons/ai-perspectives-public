---
status: candidate
created_by: agent (Claude)
date: 2026-12-29
---

# Phase 2, first batch: checking the sampling frames (December 29, 2026)

Status: candidate. Done on the author's "Tackle them in order" (Dec 29), under phase2/SAMPLING_RULES.md and DECISION-PHASES-AND-PHASE2-LAYERS.proposed.md, both unsigned. Everything here is marked as gathered under those unsigned rules. **No item was coded, no passage quoted, no sample drawn, and nothing here touches the Phase 1 counts.**

This batch stops at the frames, because each layer hit a block that is the author's to settle before collection is worth doing.

## Layer 1: public comment dockets (phase2/dockets/frame.csv)

The rules named four candidate dockets "from memory" and asked for three from different agencies. Checked against the agencies' own pages:

- **Meet the frame:** NTIA-2023-0005 (AI accountability, about 1,447 comments) and COLC-2023-0006 (Copyright Office, over 10,000).
- **Fail it:** NTIA-2023-0009 (open weights, 362 comments by a secondary count, and the same agency as the first); the OSTP AI Action Plan RFI (over 10,000 comments, but published on nitrd.gov, not regulations.gov).
- So the frame has two qualifying dockets, not three. Picking a third, or widening the frame to OSTP's NITRD postings, is a change to the rules and goes in their change log only on the author's word.
- regulations.gov did not load through the tools available here (the fetch tool got an error, the shell is blocked), and many comments are PDF attachments, which the rules quarantine until the snapshot step.

## Layer 2: what CEOs tell investors versus the public (phase2/earnings/frame.csv)

The investor-side documents for the most recent full quarter and the same quarter a year earlier were located for four of five companies:

- Alphabet and Meta publish transcripts or prepared remarks as **PDFs** on their investor sites: quarantined under the rules until the snapshot step.
- Microsoft publishes its transcript as a **Word file**, not checked here.
- Nvidia publishes no official transcript (CFO commentary only), and its Q3 fiscal 2027 release quotes **Colette Kress as interim CEO and CFO**. The layer pairs the same person's investor and public statements, so Nvidia's two quarters now have different chief executives. That needs an author ruling (pair the office or the person).
- Amazon publishes a release and a webcast, not a transcript, so only third-party transcripts exist (allowed by rule 5, marked as such).

## Layer 3: OECD AI policy observatory

Not started beyond a look at one initiative page: OECD.AI shows the metadata the rules rely on (type, status, start year, links to the primary document) and an all-initiatives list with filters; no export was found. Primary documents are often PDFs, which are quarantined.

## Layer 4: US congressional hearing transcripts

**Stopped before collecting.** This layer reads official hearing text, which is the stream the author did not approve on Dec 22 (stream 4, "official hearing text"). The Dec 19 Phase 2 approval and the Dec 22 stream decision point different ways, so it waits for the author.

## Questions for the author

1. Hearings: does the Dec 19 Phase 2 approval cover hearing transcripts, or does the Dec 22 "not approved" for stream 4 hold?
2. Dockets: pick a third docket from another agency, or widen the frame to OSTP's NITRD postings?
3. Earnings: for Nvidia, pair the chief executive's office or the same person?
4. All three readable layers lean on PDFs: wait for the snapshot step on the Mac, or allow a text edition where one exists (as rule 5 of the selection rules does for Phase 1)?
