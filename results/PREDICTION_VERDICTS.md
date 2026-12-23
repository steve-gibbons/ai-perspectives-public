# Draft verdicts on predictions that are due

Claude's draft reading of each prediction due by the end of 2026, against the rule written for it in advance (results/PREDICTION_RULES.md). **These are drafts, not results.** Status: proposed. Claude wrote the rules, read the sources and drafted the verdicts, so none of this is independent. A verdict stands only once tools from two other model families have scored the same rule without seeing the draft (job board, Pack P) and the author has reviewed any split.

**Rules written after their deadline.** Four of these rules were written on Dec 19, 2026, after the deadline or part of it had passed: the writer could already have known the outcome, and an AI writer may know it from training. Their verdicts below are marked **not blind** and should carry less weight than the others.

| prediction | due | rule written before the deadline? | draft verdict | independent scores in |
|---|---|---|---|---|
| B1-01: Stumbling but useful computer-using agents; coding agents start changing jobs (Daniel Kokotajlo) | 2025-08-31 | **no: written after its deadline** | met | 0 |
| B1-02: Frontier training run ~10^27 FLOP; datacenters for 10^28 (Daniel Kokotajlo) | 2025-12-31 | **no: written after its deadline** | partial | 0 |
| C2-06: GPT-5 will lose any lead within a couple of months (Gary Marcus) | 2025-10-31 | **no: written after its deadline** | met | 0 |
| B1-05: China centralizes AI research (mid-2026), then steals US frontier weights (Feb 2027) (Daniel Kokotajlo) | Part 1 (Chinese centralization, due 2026-08-31) | **no for the first part: written after 2026-08-31** | part 1 not met (provisional) | 0 |
| B1-04: AI R&D ~1.5x faster; junior software jobs disrupted; stock market up ~30% in 2026 (Daniel Kokotajlo) | 2026-12-31 | yes, written before every deadline | not yet resolvable | 0 |
| A3-03: Systems that find novel insights (2026); robots doing real-world tasks (2027) (Sam Altman) | Part 1 (novel-insight systems, due 2026-12-31) | yes, written before every deadline | not yet resolvable | 0 |
| B4-04: Training compute ~100x 2023's largest by end of 2026; ~10,000x by 2030 (if trends continue) (Yoshua Bengio (chair) and an international expert panel) | Part 1 (100x 2023 compute, due 2026-12-31) | yes, written before every deadline | leaning not met; not yet resolvable | 0 |

## B1-01: Stumbling but useful computer-using agents; coding agents start changing jobs

Daniel Kokotajlo, Scott Alexander, Thomas Larsen, Eli Lifland, Romeo Dean, 2025-04-03. Rule: By 2025-08-31 (mid-2025), at least one major AI developer makes a general computer-using agent available to paying users, and the best published OSWorld success rate is below the benchmark's reported human baseline (impressive but unreliable) Deadline 2025-08-31. Source the rule names: Developers' release announcements; OSWorld benchmark leaderboard published by its authors. Partial: Agent released but no published OSWorld score, or released later in 2025. The 'coding and research agents begin transforming those professions' part is not scored (no threshold).

**Draft verdict (as of 2026-12-23): met.** Rule written before the deadline: no: written after its deadline.

OpenAI made Operator, a general computer-using agent, available to paying ChatGPT Pro users on January 23, 2025. The best OSWorld-Verified results its authors published by July 28, 2025 were 60.76% (CoACT-1), below the human baseline of about 72% from the original OSWorld study. Both parts of the threshold hold by August 31, 2025.

Sources read:

- OpenAI, "Introducing Operator" (release announcement, Jan 23, 2025): https://openai.com/index/introducing-operator/ (primary; release date and availability also reported the same day by MIT Technology Review; not opened)
- XLANG Lab (OSWorld's authors), "Introducing OSWorld-Verified" (Jul 28, 2025): human performance about 72%; top scores 60.76%, 56.0%, 53.1%: https://xlang.ai/blog/osworld-verified (primary)

Open: No score above the human baseline was found for the window, but the leaderboard's state on August 31, 2025 itself was not read. Anthropic's computer-use release (October 2024, API) also counts as a paying-user release; it was not needed for the verdict, and Claude is not an independent judge of Anthropic's product.

## B1-02: Frontier training run ~10^27 FLOP; datacenters for 10^28

Daniel Kokotajlo, Scott Alexander, Thomas Larsen, Eli Lifland, Romeo Dean, 2025-04-03. Rule: Epoch AI lists at least one model with estimated training compute of 1e27 FLOP or more, trained or announced by 2025-12-31 Deadline 2025-12-31. Source the rule names: Epoch AI notable and large-scale AI models database (record the database version used). Partial: Largest estimate between 3e26 and 1e27 FLOP. The 'datacenters for 1e28 FLOP' and 'labs prioritise AI R&D' parts are not scored.

**Draft verdict (as of 2026-12-23): partial.** Rule written before the deadline: no: written after its deadline.

No model in Epoch AI's frontier models file dated on or before December 31, 2025 has an estimate at or above 1e27 FLOP. The largest is Grok 4 (xAI, July 9, 2025) at 5.0e26 FLOP, rated speculative, followed by GPT-4.5 (3.8e26) and Grok 3 (3.5e26). That falls in the rule's partial band (3e26 to under 1e27).

Sources read:

- Epoch AI, frontier AI models data file (frontier_ai_models.csv), read Dec 23, 2026; the dataset page lists it as updated Dec 21, 2026: https://epoch.ai/data/frontier_ai_models.csv (primary (the rule's named source); estimates are Epoch's, Grok 4's marked speculative)
- Epoch AI, "Grok 4 training resources" (Sep 12, 2025): "the largest AI training run to date": https://epoch.ai/data-insights/grok-4-training-resources (primary)

Open: Most frontier models released since mid-2025 have no public compute estimate, so a run above 1e27 FLOP by the deadline cannot be ruled out; the rule scores Epoch's listing as it stands. Record the file version used when this is confirmed.

## C2-06: GPT-5 will lose any lead within a couple of months

Gary Marcus, 2025-08-09. Rule: First check that GPT-5 led LMArena at its August 2025 release; if not, record the premise as unmet and do not score. If it did, met if by 2025-10-31 a model from a developer other than OpenAI has an overall text score equal to or above the best GPT-5 variant Deadline 2025-10-31. Source the rule names: LMArena leaderboard archived snapshots, August to October 2025. Partial: GPT-5 overtaken on most benchmark suites tracked by Artificial Analysis but not on LMArena.

**Draft verdict (as of 2026-12-23): met.** Rule written before the deadline: no: written after its deadline.

Premise: Arena (formerly LMArena) announced on August 7, 2025 that GPT-5 was #1 in the Text arena at release. Outcome: by October 20, 2025 a ranking reported from LMArena put Claude Opus 4.1 Thinking first and Claude Sonnet 4.5 Thinking second, with GPT-5 (high) eighth, so a non-OpenAI model was at or above the best GPT-5 variant before October 31, 2025.

Sources read:

- Arena's own post on X, Aug 7, 2025 ("#1 in Text, WebDev, and Vision Arena"): https://x.com/arena/status/1953504958378356941 (primary, but seen only as a search-result excerpt; the post itself was not opened; not opened)
- Arena leaderboard changelog: GPT-5 added Aug 7, 2025; Claude Opus 4.1 Thinking Aug 18; Claude Sonnet 4.5 Oct 2 (no scores on that page): https://arena.ai/company/leaderboard-changelog (primary (dates only))
- Blog du Modérateur, "Top 20 des modèles d'IA les plus performants en octobre 2025" (Oct 20, 2025): ranking from LMArena with GPT-5 high eighth: https://www.blogdumoderateur.com/top-20-modeles-ia-octobre-2025-classement-complet/ (secondary; gives ranks, not scores, and doesn't say it is the text board)

Open: The rule names LMArena's own archived snapshots. Arena publishes every past leaderboard in a dataset on Hugging Face (lmarena-ai/leaderboard-dataset); this session could not reach it. Scoring job P-C2-06 asks for the October 2025 text snapshot's scores.

## B1-05: China centralizes AI research (mid-2026), then steals US frontier weights (Feb 2027)

Daniel Kokotajlo, Scott Alexander, Thomas Larsen, Eli Lifland, Romeo Dean, 2025-04-03. Rule: Part 1 by 2026-08-31 (mid-2026) and Part 2 by 2027-02-28, both publicly confirmed Deadline 2027-02-28. Source the rule names: Part 1: official PRC announcements (State Council, Xinhua). Part 2: US government attribution (DOJ indictment, FBI or CISA statement) or the affected developer's own disclosure. Partial: One of the two parts, or a partial consolidation (a state-led national lab absorbing some but not most leading labs).

**Draft verdict (as of 2026-12-23): part 1 not met (provisional).** Rule written before the deadline: no for the first part: written after 2026-08-31.

No official PRC announcement was found that consolidates the leading Chinese AI labs' research into one centralized zone or entity by August 31, 2026. What was found is narrower: a February 2026 SASAC push for central state-owned enterprises to provide computing and adopt AI, and a state-owned enterprises' embodied-intelligence consortium. The prediction's second part (theft of US frontier weights) is due February 28, 2027.

Sources read:

- China Daily, report on the SASAC "AI+" meeting (Feb 13, 2026): no merger of AI companies or labs: https://www.chinadaily.com.cn/a/202602/13/WS698e785ca310d6866eb390de.html (state media)
- Jamestown Foundation, "Beijing Accelerates State-Led AI Mobilization Under Xi's 'New National System'" (Jun 16, 2025): policy alignment and support, not consolidation: https://jamestown.org/program/beijing-accelerates-state-led-ai-mobilization-under-xis-new-national-system/ (secondary analysis)
- AI 2027 Tracker, "China nationalizes/centralizes AI research" (Nov 22, 2026): "Not Yet Testable"; no evidence of consolidation of leading labs: https://ai2027-tracker.com/predictions/china-centralization/ (secondary, a third-party tracker)

Open: This rests on not finding an announcement, which is weaker than finding one. A consolidation done quietly would not show. The rule names State Council and Xinhua as the sources; a check of both is scoring job P-B1-05.

## B1-04: AI R&D ~1.5x faster; junior software jobs disrupted; stock market up ~30% in 2026

Daniel Kokotajlo, Scott Alexander, Thomas Larsen, Eli Lifland, Romeo Dean, 2025-04-03. Rule: S&P 500 closes 2026 at least 25% above its 2025 close (scenario: 'about 30%') Deadline 2026-12-31. Source the rule names: S&P Dow Jones Indices official closing levels. Partial: Return of 15% to under 25%; or the index misses but employment of software developers aged 22-25 falls during 2026 (BLS Current Population Survey). The 1.5x AI R&D multiplier part is not scored (no public measure).

**Draft verdict (as of 2026-12-23): not yet resolvable.** Rule written before the deadline: yes, written before every deadline.

Needs the S&P 500's official closing level for December 31, 2026. Check from January 1, 2027.

## A3-03: Systems that find novel insights (2026); robots doing real-world tasks (2027)

Sam Altman, 2025-06-10. Rule: Part 1 by 2026-12-31: at least one result published in a peer-reviewed venue, or accepted by the relevant expert community as solving a recognized open problem, whose authors credit an AI system with the key insight. Part 2 by 2027-12-31: at least one company deploys robots doing varied, unscripted physical tasks commercially, outside pilot programs Deadline 2027-12-31. Source the rule names: Peer-reviewed journals and the authors' own statements; companies' deployment disclosures and filings. Partial: One of the two parts met.

**Draft verdict (as of 2026-12-23): not yet resolvable.** Rule written before the deadline: yes, written before every deadline.

Needs a search of peer-reviewed results published by December 31, 2026 whose authors credit an AI system with the key insight. Not yet searched. Check from January 1, 2027.

## B4-04: Training compute ~100x 2023's largest by end of 2026; ~10,000x by 2030 (if trends continue)

Yoshua Bengio (chair) and an international expert panel, 2025-01. Rule: Part 1: by 2026-12-31, Epoch AI lists a model with at least 100 times the training compute of the largest 2023 model. Part 2: by 2030-12-31, at least 10,000 times Deadline 2030-12-31. Source the rule names: Epoch AI notable and large-scale AI models database (record the version used). Partial: Within a factor of 3 below the stated multiple (at least 33x by end 2026; at least 3,300x by 2030).

**Draft verdict (as of 2026-12-23): leaning not met; not yet resolvable.** Rule written before the deadline: yes, written before every deadline.

The largest 2023 model in Epoch's frontier file is Gemini 1.0 Ultra at 5.0e25 FLOP, so 100 times is 5e27 and the partial band starts at 1.65e27. The largest estimate as of December 23, 2026 is GPT-6 Astra (OpenAI, September 3, 2026) at 9.4e26 FLOP, about 19 times, below even the partial band. Check from January 1, 2027.

Sources read:

- Epoch AI, frontier AI models data file, read Dec 23, 2026: https://epoch.ai/data/frontier_ai_models.csv (primary (the rule's named source))

Open: Epoch's Astra estimate carries an interval of roughly 5e26 to 2e27 FLOP; the upper end would reach the partial band.
