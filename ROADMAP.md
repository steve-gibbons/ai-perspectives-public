# Roadmap

The pilot was growing faster than it was being checked, so the work is now in phases. Each phase finishes before the next starts, and nothing from a later phase goes into the headline findings of the write-up.

## Phase 1: finish the pilot core (done except steps 2 and 4, which wait on runs by people and other AI tools)

The five fixes adopted from the outside review, in the order Steve chose, plus one wording fix.

| Step | What | Status |
|---|---|---|
| 1 | Quote before counting: a claim enters counts only with a supporting passage confirmed on the page | Web pages and arXiv papers done (<!--n:claims_counted-->553<!--/n--> of <!--n:claims_total-->648<!--/n--> claims pass, Dec 19); write-ups and report rebuilt from checked claims only; the PDF sources wait for the local snapshot step on Steve's Mac |
| 2 | Human check of the extraction. Version 2 (Dec 22, after the second review round): support and fidelity on a 43-claim stratified sample, whole-source coding of A3 and C2 for recall, a second coder for agreement | Guide, sample and scoring scripts ready; waiting on coding |
| 3 | Rename "originality candidates" to "single-source claims" and separate any novelty judgment | Done (Dec 19): counts now by author, gated, in results/ |
| 4 | Test independence at the extraction layer: packs for free tools (independent extraction of the five people-check sources; missed gems among set-aside claims) | Packs ready (kit/OTHER_AI_PACKS.md); waiting on runs |
| 5 | Prediction resolution rules: wording, date, measure, deadline, resolution source; vague ones not scored | Rules written for all <!--n:predictions_total-->118<!--/n--> (results/PREDICTION_RULES.md); <!--n:predictions_checkable-->15<!--/n--> of the <!--n:predictions_listed-->101<!--/n--> listed are checkable; wording waits on verified spans |
| 6 | Soften "fiction came first, uncredited" to resemblance, not influence | Done (report and Doc) |
| 7 | Update the write-up and the Doc with the gated counts | Done (Dec 19) |

## Governance

The repo became a LORE deployment on Dec 19 (branch lore-adoption, awaiting the author's merge). See AGENTS.md and DECISION-LORE-DEPLOYMENT.proposed.md.

## Phase 2: institutional layers (approved; sampling rules written Dec 19 in phase2/SAMPLING_RULES.md; nothing collected)

Each layer is small, sampled with rules written before any data is collected, and runs under the same quote-before-counting rule. PDFs are quarantined until the snapshot step, like the rest.

- **Public comment dockets.** A sample of signed comments from federal AI dockets on regulations.gov (for example NTIA, OSTP, the Copyright Office, the FTC). Stratified by commenter type: individual, company, NGO, academic, trade group. Reported as themes and stances by type, not claims per person. Private individuals are never named in outputs; organizations are cited by name. New risks: comment campaigns and form letters (detect and collapse near-duplicates before counting), and sampling bias across dockets.
- **Earnings calls versus public statements.** For a handful of AI company CEOs already in the corpus, pair what they told investors (public earnings call transcripts or shareholder letters) with what they said publicly in the same period, and map where the messages diverge. Both sides quoted and dated. New risk: selective quoting of financial statements (rule: quote the full sentence and the question it answered, and record forward-looking-statement disclaimers).
- **OECD AI policy observatory.** National AI strategies and laws, with the observatory's own metadata, to close the non-US gap.
- **US congressional hearing transcripts.** Testimony on AI, where witnesses speak on the record.

## Phase 3: harder layers (later)

- NGO and think-tank reports and other PDF-heavy sources (needs the snapshot step)
- Courts (AI lawsuits on CourtListener, where claims are made under oath)
- Standards bodies (NIST drafts and their public comments, ISO work items)
- Polls (Pew, Gallup), with exact question wording
- Sampled social chatter, measured only as themes and timing, never as claims attributed to private people
- The book-scale run Brin proposed, once access is solved

The question that ties the layers together, and probably the one that would interest Brin most: how an idea moves from the dreamers to the experts, then to trade press, media and public chatter, and where it gets distorted on the way.
