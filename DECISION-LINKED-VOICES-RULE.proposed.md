---
id: DECISION-LINKED-VOICES-RULE-001
type: decision-record
status: proposed
title: "Counting rule: one voice per person or organization; looser links shown beside it"
decision_maker: "Steve Gibbons (author), sole authority"
decided_at: "2026-12-22"
rationale: >
  The single-source count treats as one voice any sources with the same exact author string or linked as the same person or organization (tier 1 in provenance/linked_voices.csv). Looser links (advisers, co-chairs, signatories and shared panel members; shared employers) are never merged, but the count under each is shown beside the headline so critics can check the choice.
provenance:
  created_by: agent
  under_author_direction: true
  note: "Agent-drafted record of a decision the author stated in chat. Status stays proposed until the author accepts and signs it."
  inputs:
    - "'Use Harvey balls to show each of the four linkage measures (or individual binary columns)' (Steve, Dec 22, 2026)"
    - "'Same person or organization leads and the others head off whataboutists' (Steve, Dec 22, 2026)"
    - "provenance/linked_voices.csv"
    - "results/LINKED_VOICES.md"
---

> **PROPOSED. Agent-drafted; confers no authorization.** Only the author can accept this record. To accept: rename it to `DECISION-LINKED-VOICES-RULE.accepted.md`, set `status: accepted`, and add a detached signature (`.asc`) naming a key in REGISTRIES/trusted-signers.txt, per LORE's DECISION-AUTH-IDENTITY.

# Counting rule: one voice per person or organization; looser links shown beside it

## The author's words

- "Use Harvey balls to show each of the four linkage measures (or individual binary columns)" (Steve, Dec 22, 2026)
- "Same person or organization leads and the others head off whataboutists" (Steve, Dec 22, 2026)

## What it decides

- The headline single-source figure counts one voice per exact author string or per person or organization (register tier 1). This settles the two open cases: Bengio's essay (B3) and the International AI Safety Report he chaired (B4) count once, and MIRI's essay (B5) and its leaders' book pages (B7) count once.
- The counts under the other three measures (exact author only; also advisers, co-chairs, signatories and shared panel members; also a shared employer) are shown beside it in REPORT.md, and every linked pair is shown under all four in results/LINKED_VOICES.md.

## Where it stands

Applied on the private branch: tools/linked.py (RULE_TIER = 1) feeds tools/single_source.py, tools/status_counts.py, tools/pool_sensitivity.py and tools/compare_clusters.py. The figure does not move today (282 of 444, 64 percent), because the tier-1 links don't make any claim single-voice; the number of commentator voices falls from 32 to 30.

## Still uncertain

- New tier-1 links will come with new sources; the linked-voices check holds a source back until its links are recorded.
- Former employment and funding ties are not in the register yet.
