# Prediction outcomes draft (Gap 1) — 2026-12-25

**Status:** candidate (agent-drafted). Not accepted.  
**Purpose:** First public-source pass on predictions with horizons that have reached or are reaching decision points by end of 2026.  
**Limitations:** Single-family research (this agent). No independent multi-tool cross-check yet. No human adjudication. Epoch FLOP figures are mostly estimates. Full-year 2026 market and employment data incomplete as of 25 Dec 2026.  
**Next required steps:** Independent checks by at least two non-Claude tools/families (see `crosscheck/batches/independent-check-prompt.md`); author verdict and signature; only then update disagreements.md / REPORT.md.

## Table 1 — Original 8-item machine-readable batch (`predictions-due.md`)

| ID | Source | Prediction (short) | Horizon | Draft verdict | Confidence | Notes |
|----|--------|--------------------|---------|---------------|------------|-------|
| E7-13 | E7 (Brin) | AIs feign sapience / Turing thresholds by end 2023 | end 2023 | missed / too early | medium | No widely accepted controlled Turing-test suite showed consistent passage by end-2023. Later systems remain contested. |
| B1-01 | B1 (AI 2027) | Stumbling but useful computer-using agents; coding agents start changing jobs | mid-2025 | partly met | high | Operator (OpenAI Jan 2025), Claude Computer Use expansions, ChatGPT agent (Jul 2025), Gemini computer-use, multiple coding agents. Reliability still limited on hard benchmarks. Job impact real but not transformative. |
| B1-02 | B1 (AI 2027) | Frontier training ~10^27 FLOP; datacenters for 10^28 | late 2025 | partly met / upper end exceeded | medium | Epoch-linked estimates: 2025 runs reaching ~3–5e26; later estimates up to ~9e26. Exact 1e27 disclosed runs remain rare. Datacenter scale supports higher capacity. |
| C2-06 | C2 (Marcus) | GPT-5 will lose any lead within a couple of months | ~Oct 2025 | met | high | GPT-5 launched ~Aug 2025. By Oct 2025 LMArena overall rankings placed it around 8th, behind Claude Opus/Sonnet thinking variants and Gemini 2.5 Pro. |
| E2-05 | E2 (UN) | AI harms substantially more serious/widespread; development accelerates | by Nov 2025 | partly met | low–medium | Incident monitors show continued growth. Development accelerated. “Substantially more serious” is judgment-dependent. |
| C2-07 | C2 (Marcus) | OpenAI valuation and reputation take a serious hit | soon from Aug 2025 | missed on valuation; mixed on reputation | medium | Valuation rose (Mar 2026 ~$852B; late-2026 talks/closes around $1.25T range). Reputation debates continued; no collapse. |
| A1-03 | A1 (Amodei) | Powerful AI (“country of geniuses in a datacenter”) as early as 2026 | 2026+ | too early / not yet met | medium | No system currently meets the operational bar of Nobel-level performance across most fields at massive parallel multi-week autonomy. Horizon remains open. |
| B1-04 | B1 (AI 2027) | AI R&D ~1.5x; junior software jobs disrupted; S&P up ~30% in 2026 | 2026 | partial / data incomplete | low–medium | Junior coding disruption signals exist. R&D multiplier claims mostly lab-reported. Full-year 2026 S&P return not final as of 25 Dec 2026. |

## Table 2 — Additional items with 2025–2026 decision points

| ID | Source | Prediction (short) | Horizon | Draft verdict | Confidence | Notes |
|----|--------|--------------------|---------|---------------|------------|-------|
| E2-06 | E2 (UN) | Agentic AI deployed in 2025 | 2025 | met | high | Multiple major labs shipped computer-use / agent products in 2025 (Operator, ChatGPT agent, Claude computer use expansions, Gemini computer-use). |
| A6-08 | A6 (Hassabis) | More autonomous, self-improving agent systems | 2025–2028 | partly met | medium | Agent systems are more autonomous and multi-step than 2024. True self-improving (recursive self-modification of the agent itself at scale) not yet publicly demonstrated. |
| A5-04 | A5 (Aschenbrenner) | Machines outpace many college graduates (2025/26) | 2025–2026 | partly met / too early for full claim | medium | Models outperform average graduates on many professional knowledge and coding tasks in controlled settings. Blinded, real-work, multi-day professional replacement data remains limited. |
| A3-03 | A3 (Altman) | Systems that find novel insights (2026) | 2026 | too early / not yet met | medium | AI-assisted discovery is common. Peer-recognized, primarily AI-originated novel scientific insights at scale are still rare or contested. |
| B4-04 | B4 (Bengio panel) | Training compute ~100× 2023 largest by end 2026 | end 2026 | on track / partly met | medium | 2023 frontier ~2e25 FLOP class. 2025–2026 estimates reach mid-to-high e26 (roughly 10–50×). 100× (~2e27) is plausible by late 2026 but not yet clearly disclosed. |
| C3-09 | C3 (LeCun) | Planning-capable systems with architectures unlike autoregressive LLMs | 2024–2027 | partly met | medium | World-model / JEPA-style and other non-pure-next-token approaches continue to be researched and partially productized. Leading deployed systems remain heavily autoregressive with tool/planning scaffolding. |
| C6-04 | C6 (Agüera y Arcas / Manyika) | Truly neural computing paradigm (brain-like chips) | 2025–2028 | too early | medium | Neuromorphic and in-memory compute research continues. No widespread commercial “brain-like chips that don't run programs” paradigm shift visible yet. |
| B1-05 | B1 (AI 2027) | China centralizes AI research (mid-2026) | mid-2026 | can't tell / insufficient public evidence | low | No clear public evidence of a single consolidated Chinese AI research zone equivalent to the scenario description as of late 2026. |

## Source pointers (selected)

- Computer-using / agent products: OpenAI Operator (Jan 2025) + ChatGPT agent (Jul 2025); Anthropic Claude Computer Use; Google Gemini computer-use; OSWorld-style benchmarks.
- Training compute: Epoch AI notable-models estimates and related analyses (Grok 3/4, GPT-4.5 class, later GPT-6 Astra estimates).
- GPT-5 leaderboard: contemporaneous LMArena rankings ~Oct 2025.
- OpenAI funding: March 2026 ~$852B round; late-2026 reports around $1.25T range.
- Harms / incidents: AI Incident Database and similar monitors.

## Independent check handoff

A ready prompt for other tools/families is in `crosscheck/batches/independent-check-prompt.md`. Use it to produce independent verdicts on any row above. Two matching independent families + author ruling are required before any status promotion.

## Open questions for author

1. Accept, revise, or reject any draft verdicts in either table?
2. Preferred operational definitions for soft targets (“useful”, “serious hit”, “outpace many college graduates”, “novel insights”)?
3. Priority next: run independent Pack P / independent-check prompts, or unblock Pack R PDF retrievals?
4. Once accepted, preferred home for the outcomes (keep separate file vs fold into prediction_rules / predictions.json / disagreements.md)?

## LORE notes

- All material is agent-writable status: candidate.
- No changes to counted claims, quote gate, or Phase 1 findings.
- No private source material introduced.
