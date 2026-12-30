---
status: candidate
created_by: agent (Claude)
date: 2026-12-29
data: review/monitored-recheck-2026-12-29.json
---

# Re-check of the monitored sources, December 29, 2026 (sample)

Status: candidate. A first pass at the re-check that sources.md and THREAT-MODEL.md ask for before each outside release. It changes no claim, span, gate verdict or count. It is a **sample**: for each source, the first and last counted supporting passage were looked for on the live page, plus the date, version or update note the page shows. It is not yet the full re-check, which would look for every counted passage.

**How it was read.** A7 and C7 were read in the cloud browser, and their passages were found in the page text. The other sources were read through a summarising fetch tool, because this shell cannot reach most of these sites; its yes/no answers are not a mechanical match, and some of its reads came from a cached copy (the date of each copy is in the JSON). Treat every "found" below as `unverifiable_here` until a mechanical check repeats it.

## Results

| id | passages looked for | found | page date, version or note | what changed |
|---|---|---|---|---|
| A7 | A7-01, A7-08 | both (browser) | signed July 30, 2025 | nothing seen |
| A8 | A8-01, A8-11 | both | Nov 25, 2025; metadata modified Oct 1, 2026, no visible note | possible silent edit; passages intact |
| B1 | B1-01, B1-18 | both | Apr 3, 2025; notes dated Jul 2025, Nov 22, 2025 and "added Dec 2025" revise the timelines (median pushed back 1.5 years) | **authors' timeline notes added since publication**; scenario text intact |
| B4 | B4-01, B4-15 | both | 2025 edition, with the Chair's note on later advances | the 2026 edition exists (sources.csv); the corpus reads 2025 |
| B5 | B5-01, B5-17 | both | published Dec 18, 2024; metadata modified Dec 9, 2025 | edited after publication; passages intact |
| B6 | B6-01 | yes | no date; 81,553 signatures, including 5,000 from an Ekō petition | **signatory list keeps growing**; new signatories not checked against the register |
| B7 | B7-01 | yes | no date or version | nothing seen; B7-08's page not re-read |
| B8 | B8-01, B8-10 | both | Aug 4, 2026; metadata modified Aug 6, 2026 | nothing seen |
| B10 | B10-01, B10-13 | both | Nov 13, 2026; full text free | nothing seen |
| C7 | C7-01, C7-02 | both (browser) | Sep 28, 2026 | the post promises a follow-up essay on a "big tent" safety movement (a lead, not collected) |
| C8 | C8-01, C8-08 | both | Sep 26, 2025; metadata modified Oct 1, 2026 | possible silent edit; passages intact |
| C10 | C10-01, C10-13 | both | Sep 21, 2026; full text free | nothing seen |
| D2 | none | not checked | PDF, no counted claims | still quarantined |
| D7 | D7-01, D7-10 | both | Jun 30, 2025; metadata modified Sep 3, 2025 | nothing new; the fetch used a copy from Nov 23, 2026 |
| D8 | D8-01, D8-10 | both | Nov 30, 2026 | nothing seen |
| E7 | E7-02, E7-12 | both | May 17, 2025 and May 12, 2026 | the second page says the book is revised almost monthly as e-book updates |
| E9 | E9-01, E9-13 | both | published May 22, 2026; modified Jun 8, 2026 | modified date predates the Dec 23 read; nothing new seen |
| E10 | E10-01, E10-14 | both | Dec 17, 2026; no paywall seen | nothing seen |
| F12 | F12-01, F12-10 | both | Oct 1, 2025; says it will be updated regularly | newer Budget Lab updates may exist on other pages (not looked for) |
| F14 | F14-01, F14-06 | both | v2, Jan 14, 2025 (the version read) | none; the fetch used a copy from Nov 8, 2026 |
| F15 | F15-01, F15-05 | both | v2, Aug 27, 2025 (the version read) | none; the fetch used a copy from Oct 27, 2026 |

**Summary.** All 38 sampled passages from 20 sources were reported present; D2 was not checked and B6 and B7 had one passage each. No passage was reported missing, so no claim needs re-extraction on this evidence. The changes worth the author's attention are AI 2027's later timeline notes, the FLI statement's growing signatory list, and the 2026 edition of the International AI Safety Report.

## New material (leads only, not collected)

None of these is in the corpus. Adding any would be a fresh run against the frozen baseline (draft rule 13), under the unsigned selection rules, and needs the author's word.

- International AI Safety Report 2026 (B4's next edition; B10's author sits on its advisory panel, register L20).
- AI 2027's authors' timeline notes (Jul 2025 to Dec 2025), as an update to B1 rather than a new source.
- Narayanan and Kapoor's promised follow-up essay on a "big tent" safety movement (C7's author voice; one per author per run under rule 16 applies only to stream 7).
- The Budget Lab at Yale's later updates of F12, if published.

## Not done

- The full re-check of every counted passage (225 counted claims across these 21 sources), with a mechanical match.
- New FLI signatories checked against the corpus authors for the register.
- D2's August 2026 PDF compared with any later revision (waits on the snapshot step).
