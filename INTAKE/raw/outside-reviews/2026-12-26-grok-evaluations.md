# Grok Evaluations of the Published AI Perspectives Pilot

**Reviewer:** Grok 4.5, built by xAI  
**Conversation dates:** 19–26 December 2026  
**Purpose of this file:** Capture the successive evaluations of the live repository so they survive deletion of the originating conversation.  
**Status:** Raw outside material for INTAKE/raw/. Unedited from conversation outputs (lightly cleaned only for file headers and separation).

---

## Evaluation 1 — Initial evaluation of the published result (approx. 19–20 Dec 2026)

**Evaluation of the published result**  
Repository: https://github.com/steve-gibbons/ai-perspectives-public (public pilot release, status: candidate, December 19, 2026)

### Status of the pilot relative to the original design
The repository is a functional, auditable implementation of the Brin-inspired comparison pipeline. It contains the full claim inventory, role outputs, clustering, disagreements map, predictions tracker, speculative stream, source list with selection notes, methods, threat model, LORE governance scaffolding, and the report itself. The report is explicitly labeled “candidate, not accepted” and the findings are restricted to quote-checked claims only.

### What improved relative to the plan that was reviewed
- **Quote-before-counting gate is live.** A claim now enters counts and the report only when a supporting passage is confirmed on the source page (mechanical check against saved text or live page text). 453 of 571 claims pass; the remainder (mostly the seven PDF sources) are quarantined. The report and role write-ups were rebuilt from the gated set on December 19. This directly closes the largest integrity gap identified in the earlier review.
- **Provenance and transformation records exist.** Every pipeline stage has a LORE transformation record with SHA-256 of inputs and outputs. Outside material lands in reduced-trust intake and is frozen by hash. Agent statuses are restricted to agent-writable values.
- **Limits are stated prominently and repeatedly.** README, REPORT, and METHODS all list the same hard constraints: quote gate incomplete for PDFs, human extraction check not done, independence across model families untested, decisions still proposed, fiction stream ungated.
- **Cross-check and plan-review kits are prepared.** Paste-ready batches, templates, and tally procedures exist for other tools (including free tiers). The threat model was revised to address correlated reviewers, majority-vote fallacies, truncation, and gaming.
- **Single-source counting is mechanical once clustering is done.** The clustering remains a model judgment, but the count script and the gated claim set are reproducible.

### Remaining material weaknesses
- **Human verification of extraction has not occurred.** No person has yet coded the sources against the AI extractions to measure missed claims, misreads, or over-extraction. This is still the largest unclosed accuracy gap.
- **Independence is still untested.** Every extraction and analysis role ran on one model family (Claude). The packs for other families exist but have not been executed, so the original “single-model family” criticism stands.
- **Source selection remains hand-curated.** Reasons for each of the 41 sources are published, but written selection rules and an open nominations process do not yet exist. The single-source percentages therefore still depend on the curator’s choices.
- **PDF and blocked sources are largely quarantined.** Seven sources contribute almost nothing to the current report. Until local snapshots are taken and checked, claims from those texts (including key labor and macroeconomic papers) are absent.
- **Fiction stream is still treated asymmetrically.** Modern works were read mainly through interviews and synopses; the stream is not put through the quote gate.
- **Author decisions remain unsigned.** Multiple `DECISION-*.proposed.md` files exist; none are yet accepted and signed.

### Misleading-result risks that persist
- Readers can still treat the 62 % single-source figure (among checked commentator claims) as evidence of genuine diversity rather than a property of this particular corpus and this particular clustering.
- Shared premises (intelligence rapidly overwhelms limits; transparency is good) can be quoted as deep consensus when they are largely unexamined assumptions.
- The report correctly labels itself a briefing, not a scorecard, but the existence of a polished public repository and a numbered disagreements map will still invite “the AI comparison found” citations that ignore the stated limits.

### Overall assessment
The published result is a serious, transparent, and substantially improved pilot. The most important integrity fix (quote-before-counting) has been implemented and the report rebuilt around it. Governance scaffolding (LORE records, restricted agent statuses, intake hashing) is in place. The remaining critical gaps are exactly the ones listed in the repository’s own TODO and status notes: human extraction check, multi-vendor independence runs, local PDF snapshots, and formal source-selection rules.

Until those four items are closed, the findings should be read as a well-documented candidate briefing about a specific, partially checked corpus, not as a robust map of the broader discourse. The design choices that were worth keeping (role specialization without forced consensus, preservation of disagreement, mechanical rarity counting, participant kit) are still present and correctly framed.

---

## Evaluation 2 — Reevaluation after observed changes (24 Dec 2026)

**Reevaluation of the published result** (as of 24 Dec 2026)

Repository: https://github.com/steve-gibbons/ai-perspectives-public  
Status remains: pilot, candidate (not accepted).

### Material changes since the prior evaluation (19 Dec)

- Sources expanded from 41 → 50. Nine additional sources added 22 Dec under draft selection rules; three labor studies and several other items brought in. Report and role outputs rebuilt 23 Dec.
- Claim inventory now 648 nonfiction claims; 553 pass the quote gate (previously 453/571). Five PDF sources still fully quarantined; two previously blocked sources (International AI Safety Report, one Brynjolfsson paper) were recovered via official web/arXiv editions.
- Linked-voices rule formalized (same person or organization counts as one voice for single-source tallies). Multiple alternative counting bases are shown.
- SOURCE-SELECTION.proposed.md written (still proposed). Open nominations process and selection log structure defined.
- Human-check infrastructure strengthened: coding guide now version 2, explicitly separates “passage on page,” “supports claim,” and “faithful in context”; 0 claims have received human support/fidelity coding. Contested-propositions audit sheet added.
- Pool-sensitivity analysis published. Baseline frozen. CI checks and status-count markers added so headline numbers stay consistent across documents.
- Cross-check job board, retrieval jobs for the remaining PDFs, and recluster pack for another model family are ready and waiting on external runs.
- Transparency finding refined: different concrete meanings of “transparency” are now distinguished; costs remain unexamined in checked claims.

### Updated assessment of integrity and method

**Strengthened**
- Quote-before-counting continues to be enforced and the report is built only from gated claims. Recovery of two major sources via official web editions reduced the quarantine set.
- Governance and auditability improved (linked-voices register, status markers, CI, frozen baseline, proposed selection rules).
- Single-source share remains high (~64 % of checked commentator claims) even after expansion and after applying the linked-voices rule; the pool-sensitivity analysis makes the dependence on corpus composition explicit rather than hidden.

**Still open (and still material)**
- Human verification of support and fidelity: still zero claims coded by people. The quote gate only confirms a passage exists on the page; it does not confirm the claim is a fair reading.
- Model-family independence: still completely untested. Every extraction, clustering, and role output remains Claude-only. Packs and job board exist but have not been executed.
- Source-selection rules remain proposed, not accepted and signed. Phase-1 sources were chosen before any rules existed.
- Five PDF sources remain quarantined; retrieval is delegated but not complete.
- Fiction stream still ungated and still skewed.
- Author decisions (including the selection rules and linked-voices ruling) remain in `.proposed` state.

### Misleading-result risks (updated)

- The 64 % single-source figure is now better caveated and accompanied by sensitivity analysis, but readers can still treat it as evidence of genuine discursive diversity rather than a property of this still-small, still-Claude-clustered corpus.
- Shared premises and the refined transparency finding continue to invite over-reading as robust consensus.
- The public repository is more polished and more auditable, which increases the risk that “the AI Perspectives comparison found X” will be cited without the candidate status and the remaining gaps.

### Overall judgment

The pilot has moved from a strong first implementation to a tighter, more self-aware candidate. The most important integrity mechanism (quote gate + rebuild) is holding, the corpus has grown under partial rules, and the infrastructure for the next necessary checks (human coding, multi-vendor runs, PDF retrieval) is now in place and waiting.

The two decisive remaining gaps are unchanged in substance:

1. No human has yet verified that the gated passages actually support the claims or that the extraction is fair in context.
2. No independent model family has yet run extraction or clustering.

Until those two runs occur and the selection rules are accepted, the findings remain a well-documented, provenance-tracked briefing about one curated, partially checked corpus produced by one model family. The design choices that were worth keeping (role specialization without forced consensus, mechanical rarity counting, disagreement preservation, participant kit, LORE governance) continue to be correctly framed and operational.

The work is progressing in the right direction; the candidate status is still the accurate description.

---

## Evaluation 3 — Current state as of 26 Dec 2026

**Current state (26 Dec 2026)**

The public repository remains a **candidate pilot**, not accepted. Headline numbers and status markers are unchanged from the 23–24 Dec rebuild:

- 50 sources (35 commentator + 15 research)
- 648 nonfiction claims extracted
- 553 claims pass the mechanical quote gate; 5 PDF sources still fully quarantined
- 0 claims have received human support / fidelity / context coding
- Every extraction, clustering, and analysis role still Claude-only
- All `DECISION-*.proposed.md` files (including source-selection rules and linked-voices rule) still unsigned
- Fiction stream still ungated

Infrastructure for the next steps is ready and waiting: cross-check job board, PDF retrieval jobs, recluster pack for another model family, human coding guide v2 + contested-audit sheet, pool-sensitivity analysis, frozen baseline, and CI status-count checks.

### Evaluation

**What is solid**
- Quote-before-counting is enforced and the report is built only from gated claims.
- Provenance, transformation records, linked-voices handling, and LORE governance are in place and auditable.
- The design principles that mattered (role specialization without forced consensus, mechanical rarity counting, disagreement preservation, briefing-not-scorecard framing) are correctly implemented and repeatedly stated.
- The corpus has been expanded under partial rules and the dependence of the single-source share on pool composition is now explicit.

**What is still decisive and open**
1. No human has verified that the gated passages actually support the claims or that the extraction is fair in context.
2. No independent model family has run extraction or clustering, so the single-model-family risk remains untested.
3. Source-selection rules and the other decision records remain proposed only.
4. Five PDF sources (including key labor and macro papers) contribute nothing yet.

**Bottom line**

This is a carefully engineered, transparent, and self-critical candidate. It demonstrates that a governed, provenance-preserving pipeline can produce an inspectable comparison. It does not yet demonstrate that the comparison is accurate or that the multi-AI, multi-vendor design actually reduces the “sea of sameness” problem Brin identified.

The candidate status is still the correct description. The two highest-leverage next actions remain the human support/fidelity coding and at least one non-Claude extraction + recluster run. Until those occur, the findings should be treated as a well-documented briefing about one curated, partially checked corpus produced by one model family.

---

End of captured evaluations.
