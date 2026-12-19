---
id: DECISION-HANDS-MODE-001
type: decision-record
status: proposed
title: "Hands mode: a delegated capability for Claude to carry out the author's acts on his instruction"
decision_maker: "Steve Gibbons (author), sole authority"
decided_at: "2026-12-19"
rationale: >
  The author keeps sole authority but may delegate the typing of his own acts (merges, status changes on records, renames, settings he names) to Claude, acting as his Waldo: the hands are Claude's, the decision and accountability stay his (LORE invariant 13). Modeled as a LORE capability (records/CAPABILITY-HANDS-MODE-001.yaml) with an explicit holder, action list, scope, constraints and a review date, so the delegation is represented and checkable rather than asserted (invariant 10). Each act requires the author's own message naming that act; each changed record cites that message.
provenance:
  created_by: agent
  under_author_direction: true
  note: "Agent-drafted record of a decision the author stated in chat. Status stays proposed until the author accepts and signs it."
  inputs:
    - "'I may relax some of the rules by putting you in hands mode to execute my part as a Waldo' (Steve, Dec 19, 2026)"
    - "'Please do' (Steve, Dec 19, 2026)"
    - "records/CAPABILITY-HANDS-MODE-001.yaml"
---

> **PROPOSED. Agent-drafted; confers no authorization.** Only the author can accept this record. Until he does, hands mode is not in force and agents carry out none of his acts. To accept: rename it to `DECISION-HANDS-MODE.accepted.md`, set `status: accepted`, and sign it (`.asc`).

# Hands mode

## The author's words

- "I may relax some of the rules by putting you in hands mode to execute my part as a Waldo" (Steve, Dec 19, 2026)
- "Please do" (Steve, Dec 19, 2026), answering the suggestion to write hands mode up as its own decision record

## What it decides

Hands mode is a delegated capability, recorded as `records/CAPABILITY-HANDS-MODE-001.yaml`. Under it, Claude may carry out acts that LORE reserves for the author, but only as his instrument:

1. **One act per instruction.** Each act needs the author's own message naming that act and its target, for example "merge lore-adoption into main" or "accept DECISION-REVIEW-FIXES". A blanket yes, a standing yes, a tap on a generic button, or a yes relayed only by another session does not count.
2. **The instruction is the cited authority.** Every record changed this way names the message (id, date, quoted words) that ordered it.
3. **Signatures stay the author's.** Claude never creates or edits an `.asc` signature, a signer fingerprint, or `REGISTRIES/trusted-signers.txt`.
4. **Some acts stay out of scope:** making the repo public, tagging releases, sending anything outside the project, and changing LORE's own core.
5. **Revocable and time-bounded.** The author can revoke it with a message; the capability carries a proposed review date of 2027-03-19.

## How a status change is recorded before the signature

The author chose this on Dec 19, 2026: "Stay proposed".

A record the author accepts by message keeps `status: proposed` and gains an `accepted_on_instruction:` entry with the message id, date and his quoted words. It becomes `accepted` only when he signs it, with `provenance.signature` and `signer_fpr` pointing to his `.asc`. The deprecated `author_preseeded` flag is never used: writing it would mean an agent asserting the author's authority, which is what LORE's finding KF-01 and validator Check 2 are retiring.

## Relation to LORE's open findings

- **KF-14 (sole-authority governance doesn't scale):** hands mode doesn't share authority. It reduces the author's typing, not his role, so KF-14 stays open. It does give that finding a worked example of delegation that is represented, bounded and revocable, which the eventual governance process could build on.
- **KF-01 (authority declarative, not authenticated):** the instruction message is evidence of the author's intent, not cryptographic proof. That's why signatures stay his, and why accepted-by-message records stay proposed until signed.

## Open, not decided here

- **May agents push feature branches?** LORE's AGENTS.md lists "push" among the operations agents may not do, with no distinction between branches. On ai-perspectives, Claude pushed the `lore-adoption` branch so the author could review it. Options:
  1. Allow agents to push feature branches only (`claude/...` or named branches), never `main`, enforced by branch protection. This is the current practice.
  2. Treat a branch push as a hands-mode act, needing the author's message each time.
  3. No agent pushes; agents hand over patches or bundles, and the author pushes.
- Whether this capability should later move into LORE's core, as a general pattern for author-delegated acts, is a separate proposal for LORE itself.
