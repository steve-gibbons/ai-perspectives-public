---
id: DECISION-LORE-DEPLOYMENT-001
type: decision-record
status: proposed
title: "Make ai-perspectives a full LORE deployment before it goes public"
decision_maker: "Steve Gibbons (author), sole authority"
decided_at: "2026-12-19"
rationale: >
  Because the goal is to publish, the repo becomes a full LORE deployment now rather than a LORE-informed one, per LORE invariant 14 (no lite deployments). LORE's core is carried as a pinned submodule rather than a copy, which keeps the core identical to LORE's own and avoids redistributing it under LORE's draft license. Agents follow LORE's agent rules: agent-writable statuses only, work on branches, the author merges, accepts and signs.
provenance:
  created_by: agent
  under_author_direction: true
  note: "Agent-drafted record of a decision the author stated in chat. Status stays proposed until the author accepts and signs it."
  inputs:
    - "'Don't make changes, but evaluate what you would change in order to be LORE compliant' (Steve, Dec 19, 2026)"
    - "'The goal is to go public, so fixing things now is best' (Steve, Dec 19, 2026, answering the gap review)"
    - "lore/ (submodule, steve-gibbons/lore-draft at fc3e82d)"
    - "AGENTS.md"
---

> **PROPOSED. Agent-drafted; confers no authorization.** Only the author can accept this record. To accept: rename it to `DECISION-LORE-DEPLOYMENT.accepted.md`, set `status: accepted`, and add a detached signature (`.asc`) naming a key in REGISTRIES/trusted-signers.txt, per LORE's DECISION-AUTH-IDENTITY.

# Make ai-perspectives a full LORE deployment before it goes public

## The author's words

- "Don't make changes, but evaluate what you would change in order to be LORE compliant" (Steve, Dec 19, 2026)
- "The goal is to go public, so fixing things now is best" (Steve, Dec 19, 2026, answering the gap review)

## What it decides

Because the goal is to publish, the repo becomes a full LORE deployment now rather than a LORE-informed one, per LORE invariant 14 (no lite deployments). LORE's core is carried as a pinned submodule rather than a copy, which keeps the core identical to LORE's own and avoids redistributing it under LORE's draft license. Agents follow LORE's agent rules: agent-writable statuses only, work on branches, the author merges, accepts and signs.

## Where it stands

Applied on branch lore-adoption, awaiting the author's review and merge.

## Still uncertain

Whether agents may push feature branches at all (LORE's AGENTS.md lists push among prohibited operations) is for the author to settle; making the repo public is the author's call and is not decided here.
