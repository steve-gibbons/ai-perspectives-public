# Prediction outcomes draft (Gap 1) — 2026-12-25

**Status:** candidate (agent-drafted). Not accepted.  
**Purpose:** First public-source pass on the machine-readable predictions listed as passed or due by end of 2026 in `crosscheck/batches/predictions-due.md`.  
**Limitations:** Single-family research (this agent). No independent multi-tool cross-check yet. No human adjudication. Epoch FLOP figures are mostly estimates, not developer disclosures. Full-year 2026 market data incomplete as of 25 Dec 2026.  
**Next required steps (from TODO.md):** Independent checks by at least two non-Claude tools/families; author verdict and signature; update of `results/disagreements.md` and REPORT.md only after acceptance.

## Summary table (8-item batch)

| ID | Source | Prediction (short) | Horizon | Draft verdict | Confidence | Notes |
|----|--------|--------------------|---------|---------------|------------|-------|
| E7-13 | E7 (Brin) | AIs feign sapience / Turing thresholds by end 2023 | end 2023 | missed / too early | medium | No widely accepted controlled Turing-test suite showed consistent passage by end-2023. Later systems remain contested. |
| B1-01 | B1 (AI 2027) | Stumbling but useful computer-using agents; coding agents start changing jobs | mid-2025 | partly met | high | Operator (OpenAI Jan 2025), Claude Computer Use expansions, ChatGPT agent (Jul 2025), Gemini computer-use, multiple coding agents. Reliability still limited on hard benchmarks (OSWorld etc.). Job impact real but not transformative. |
| B1-02 | B1 (AI 2027) | Frontier training ~10^27 FLOP; datacenters for 10^28 | late 2025 | partly met / upper end exceeded | medium | Epoch-linked estimates: 2025 runs reaching ~3–5e26 (Grok 3/4, GPT-4.5 class); later estimates up to ~9e26 (GPT-6 Astra class). Exact 1e27 disclosed runs remain rare. Datacenter scale (Colossus, Stargate etc.) supports higher capacity. |
| C2-06 | C2 (Marcus) | GPT-5 will lose any lead within a couple of months | ~Oct 2025 | met | high | GPT-5 launched ~Aug 2025. By Oct 2025 LMArena overall rankings placed it around 8th, behind Claude Opus/Sonnet thinking variants and Gemini 2.5 Pro. |
| E2-05 | E2 (UN) | AI harms substantially more serious/widespread; development accelerates | by Nov 2025 | partly met | low–medium | Incident monitors and databases show continued growth. Development clearly accelerated. “Substantially more serious” is judgment-dependent and not settled by simple counts. |
| C2-07 | C2 (Marcus) | OpenAI valuation and reputation take a serious hit | soon from Aug 2025 | missed on valuation; mixed on reputation | medium | Valuation rose (Mar 2026 $852B round; late-2026 talks/closes around $1.25T range). Reputation debates continued; no collapse. |
| A1-03 | A1 (Amodei) | Powerful AI (“country of geniuses in a datacenter”) as early as 2026 | 2026+ | too early / not yet met | medium | No system currently meets the operational bar of Nobel-level performance across most fields at massive parallel multi-week autonomy. Capability trajectory continues upward; horizon remains open. |
| B1-04 | B1 (AI 2027) | AI R&D ~1.5x; junior software jobs disrupted; S&P up ~30% in 2026 | 2026 | partial / data incomplete | low–medium | Junior coding disruption signals exist. R&D multiplier claims are mostly lab-reported/anecdotal. Full-year 2026 S&P return not final as of 25 Dec 2026. |

## Source pointers (selected)

- Computer-using / agent products: OpenAI Operator (Jan 2025) and ChatGPT agent (Jul 2025); Anthropic Claude Computer Use expansions; Google Gemini computer-use and related; OSWorld / WebArena style benchmarks reported in product and third-party write-ups.
- Training compute: Epoch AI notable-models and related analyses; public estimates for Grok 3/4, GPT-4.5 class, later GPT-6 Astra estimates in the mid-to-high e26 range; datacenter power/scale reports for Colossus, Stargate, etc.
- GPT-5 leaderboard: contemporaneous LMArena overall and category rankings around October 2025 placing GPT-5 behind leading Claude and Gemini variants.
- OpenAI funding: March 2026 round at ~$852B; subsequent late-2026 reports of rounds/talks in the $1.25T range.
- Harms / incidents: AI Incident Database and similar monitors (growth continued; severity judgment separate).

## Open questions for author

1. Accept, revise, or reject any of the eight draft verdicts?
2. Preferred operational definition for “met / partly met” on soft targets (e.g. “useful computer-using agents”, “serious hit” to reputation)?
3. Should the independent multi-family scoring packs (Pack P) be prioritized next, or should the PDF retrieval jobs (Pack R) be unblocked first?
4. Once accepted, update path for REPORT.md / disagreements.md (and whether to keep a separate outcomes file or fold into existing prediction_rules / predictions.json)?

## LORE notes

- All material in this file is agent-writable status: candidate.
- No changes to counted claims, quote gate, or Phase 1 findings.
- No private source material introduced.
