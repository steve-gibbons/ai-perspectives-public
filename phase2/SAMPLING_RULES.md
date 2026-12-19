# Phase 2 sampling rules

Written December 19, 2026, before any Phase 2 data is collected. Nothing here has been collected yet. Rules are fixed in advance so the sample can't be shaped by what it turns up; any later change is logged at the end of this file with its date and reason.

Rules that apply to all four layers:

1. **Quote before counting.** Every coded item needs a verbatim passage confirmed on the source page (saved local copy, or the browser text check, dated). PDFs are quarantined until the local snapshot step, as in Phase 1.
2. **Separate layers.** Phase 2 results are reported layer by layer. They never change the Phase 1 counts or the headline findings in the write-up.
3. **Same five questions.** Items are coded under Q1 to Q4 (what's happening, where it's heading, what should be done, criticism of others). Single-source counts are computed only within a layer.
4. **Sampling is seeded.** Where a random draw is needed, use Python's `random.Random(2026)` on the sorted list of candidates, and save the candidate list and the draw in `phase2/<layer>/sample.csv`.
5. **Sources are official.** Use the issuing body's own site (agency docket, company investor-relations page, OECD.AI, congress.gov or govinfo.gov). No caches, archives or mirrors. Third-party transcripts only where no official one exists, marked as such.
6. **Size.** Each layer is capped so it fits a pilot: roughly 50 to 200 coded items. If a layer needs more to say anything, that's a finding to report, not a reason to grow it.

## Layer 1: public comment dockets

**Question:** what themes and stances appear in signed public comments on US federal AI dockets, and how do they differ by type of commenter?

**Frame:** federal AI dockets on regulations.gov that are closed and have at least 500 public comments. Candidates to confirm when collection starts: NTIA's AI accountability request for comment (2023), the Copyright Office's notice of inquiry on AI and copyright (2023), NTIA's request on open-weight models (2024), and OSTP's request for information on an AI action plan (2025). Pick three, from different agencies.

**Sample per docket (60 comments, 180 total):** classify every comment's submitter type from the docket's own metadata or the comment's letterhead: company, trade group, NGO or advocacy group, academic or research institution, individual. Draw 12 from each type (fewer if a type has fewer, with the remainder redistributed evenly). Only comments with readable text (not attachment-only PDFs, which are quarantined) are eligible for the first draw.

**Form letters and campaigns:** before drawing, collapse near-duplicates: two comments are the same if their 5-word shingles overlap by 80 percent or more. A collapsed group counts as one item, with its size recorded. Report the share of comments that were part of a campaign, by type.

**Coding:** themes and stances by commenter type, not claims per person. Each item gets: questions answered, up to three themes (from a codebook written after a 20-comment pilot read, then frozen), and stance toward regulation (more, less, different, unclear), each backed by a verbatim passage.

**People:** never name a private individual in any output; refer to them as "an individual commenter". Organizations are cited by name. Do not store individuals' names or contact details in the repo.

**Outputs:** `phase2/dockets/` with sample.csv, coded items, and a summary table of themes and stances by commenter type.

## Layer 2: what CEOs tell investors versus the public

**Question:** where do AI company leaders' messages to investors diverge from their public messages over the same period?

**Constraint:** most labs in the Phase 1 corpus (OpenAI, Anthropic) are private and publish no earnings calls. So this layer uses the public companies whose chief executives speak on earnings calls and also make public statements about AI.

**Sample:** five companies: Alphabet, Microsoft, Meta, Nvidia, Amazon. For each, two quarters: the most recent full quarter and the same quarter one year earlier. Investor side: the company's own earnings call transcript or prepared remarks from its investor-relations site (shareholder letters where there is no call). Public side: the same person's public statements about AI within 45 days either side of the call (keynotes, blog posts, op-eds, interviews on the company's own channels), up to two per quarter, chosen as the longest on AI in that window.

**Pairing:** code both sides on the same topics: AI timelines, capability claims, safety and risk, jobs, spending and returns, regulation. A divergence is recorded only when the same topic appears on both sides in the same window. Rate each pair as consistent, different emphasis, or contradictory, with both passages quoted and dated.

**Selective-quoting guard:** quote the full sentence and, on calls, the analyst question it answered. Record whether the call carried a forward-looking-statements disclaimer. Count topics that appear on only one side as well, so silence is visible, not just contradiction.

**Outputs:** `phase2/earnings/` with sample.csv, paired passages, and a table of divergences by company and topic.

## Layer 3: OECD AI policy observatory

**Question:** what national AI strategies and laws say about the five questions, especially outside the US, which Phase 1 covers thinly.

**Frame:** the policy initiatives database on OECD.AI, filtered to national strategies, laws and regulations adopted or updated 2023 to 2026.

**Sample (30 initiatives):** stratify by region (Africa, Asia-Pacific, Europe, Latin America and Caribbean, Middle East, North America) and country income group, drawing up to 5 per region with no more than one per country. Use the observatory's metadata for classification, then read the primary document it links to.

**Coding:** claims under Q1 to Q4 attributed to the issuing government, each with a verbatim passage from the primary document. Where the primary document isn't in English, code from an official translation if one exists; otherwise mark it as not coded rather than machine-translating claims.

**Outputs:** `phase2/oecd/` with sample.csv and coded claims.

## Layer 4: US congressional hearing transcripts

**Question:** what witnesses and members of Congress assert about AI when testifying on the record.

**Frame:** hearings held 2023 to 2026 whose title or official description names artificial intelligence, with a published transcript on govinfo.gov or the committee's site.

**Sample (8 hearings):** stratify by chamber (4 Senate, 4 House) and by committee, no more than two from any one committee, drawn with the seed above. Code every witness's written and oral testimony, and members' opening statements.

**Coding:** claims under Q1 to Q4, attributed to the named witness or member (all public figures speaking on the record), each with a verbatim passage and the hearing date. Record each witness's affiliation and who invited them (majority or minority) where the record shows it.

**Outputs:** `phase2/hearings/` with sample.csv and coded claims.

## Change log

- 2026-12-19: rules written; nothing collected.
