# Prediction interpretation log

Every judgment call made in turning a checkable prediction into a resolution rule (results/PREDICTION_RULES.md), one line per call. The rules were written on 2026-12-19. results/prediction_rules.json had SHA-256 b4eda99520fb3d60... when this log was built, and the Phase 1 baseline (baseline/phase1-baseline-2026-12-22.json) records the same file, so a later change to a rule shows. Status: proposed, for the author to accept or change.

**Before or after the deadline.** A rule written after its deadline, or after part of it, was not blind: the outcome may already have been known to whoever wrote it, and an AI writer may know it from training. Those rules are marked, and their scoring should be read with that in mind.

## B1-01: Stumbling but useful computer-using agents; coding agents start changing jobs

Daniel Kokotajlo, Scott Alexander, Thomas Larsen, Eli Lifland, Romeo Dean, 2025-04-03. Deadline 2025-08-31. Written after its deadline, not blind.

| On | The source said | Reading chosen | Main alternative | Leans |
|---|---|---|---|---|
| deadline | mid-2025 | 2025-08-31 | 2025-06-30 or 2025-09-30 | neutral |
| threshold | stumbling but useful agents | a paid general computer-using agent exists and the best OSWorld score is below the human baseline | a qualitative judgment of 'useful' | easier to meet |
| what is scored | coding agents start changing jobs | not scored (no threshold) | use developer employment data | narrower |

## C2-06: GPT-5 will lose any lead within a couple of months

Gary Marcus, 2025-08-09. Deadline 2025-10-31. Written after its deadline, not blind.

| On | The source said | Reading chosen | Main alternative | Leans |
|---|---|---|---|---|
| premise | GPT-5 will lose any lead | first check GPT-5 led LMArena at release; if not, record the premise unmet and do not score | score as met if any model beats it | neutral |
| deadline | within a couple of months (August 2025) | 2025-10-31 | 2025-11-30 (three months) | harder to meet |
| measure | lead (unspecified) | LMArena overall text score; other benchmark suites are partial only | Artificial Analysis index | neutral |

## B1-02: Frontier training run ~10^27 FLOP; datacenters for 10^28

Daniel Kokotajlo, Scott Alexander, Thomas Larsen, Eli Lifland, Romeo Dean, 2025-04-03. Deadline 2025-12-31. Written after its deadline, not blind.

| On | The source said | Reading chosen | Main alternative | Leans |
|---|---|---|---|---|
| threshold | a training run of about 10^27 FLOP | Epoch AI estimate of at least 1e27 FLOP; 3e26 to 1e27 is partial | within a factor of 3 either way counts as met | harder to meet |
| what is scored | datacenters for 10^28 FLOP; labs prioritise AI R&D | not scored | score from datacenter announcements | narrower |

## B1-04: AI R&D ~1.5x faster; junior software jobs disrupted; stock market up ~30% in 2026

Daniel Kokotajlo, Scott Alexander, Thomas Larsen, Eli Lifland, Romeo Dean, 2025-04-03. Deadline 2026-12-31. Written before every deadline.

| On | The source said | Reading chosen | Main alternative | Leans |
|---|---|---|---|---|
| threshold | stock market up about 30% in 2026 | S&P 500 2026 close at least 25% above its 2025 close; 15% to under 25% is partial | Nasdaq, or a world index | neutral |
| what is scored | AI R&D about 1.5x faster | not scored (no public measure) | none available | narrower |
| partial | junior software jobs disrupted | falling employment of software developers aged 22 to 25 counts only as a partial | score it as a separate part | easier to meet partially |

## B1-05: China centralizes AI research (mid-2026), then steals US frontier weights (Feb 2027)

Daniel Kokotajlo, Scott Alexander, Thomas Larsen, Eli Lifland, Romeo Dean, 2025-04-03. Deadline 2027-02-28. Written after the first part's deadline (2026-08-31), not blind for that part.

| On | The source said | Reading chosen | Main alternative | Leans |
|---|---|---|---|---|
| deadline, part 1 | mid-2026 | 2026-08-31 | 2026-06-30 | easier to meet |
| threshold, part 2 | China steals US frontier model weights | only public US government attribution counts (indictment, FBI or intelligence statement) | credible press reports | harder to meet |

## B1-08: Lab announces AGI; cheap remote-worker model released; lab approval about -35%

Daniel Kokotajlo, Scott Alexander, Thomas Larsen, Eli Lifland, Romeo Dean, 2025-04-03. Deadline 2027-07-31. Written before every deadline.

| On | The source said | Reading chosen | Main alternative | Leans |
|---|---|---|---|---|
| threshold | a lab announces AGI and releases a cheap remote-worker model | a leading developer states officially that a system it built is AGI and makes it publicly available | a release described as able to do remote work, without the word AGI | harder to meet |
| partial | lab approval about -35% | scored separately: net favorability of -25 or lower in a national poll from July to August 2027 | -35 or lower | easier to meet |

## B1-11: Whistleblower leak, backlash, government-company Oversight Committee; ~20% name AI top problem

Daniel Kokotajlo, Scott Alexander, Thomas Larsen, Eli Lifland, Romeo Dean, 2025-04-03. Deadline 2027-10-31. Written before every deadline.

| On | The source said | Reading chosen | Main alternative | Leans |
|---|---|---|---|---|
| threshold | about 20% name AI as the top problem | at least 20% in a Gallup 'most important problem' poll by 2027-10-31 | any national poll | harder to meet |
| threshold | a government-company Oversight Committee | a joint committee created by the US government with authority over a frontier model's use | an advisory committee | harder to meet |
| what is scored | leak, subpoenas, allied pause calls | not scored | score the leak | narrower |

## A3-03: Systems that find novel insights (2026); robots doing real-world tasks (2027)

Sam Altman, 2025-06-10. Deadline 2027-12-31. Written before every deadline.

| On | The source said | Reading chosen | Main alternative | Leans |
|---|---|---|---|---|
| threshold, part 1 | systems that can figure out novel insights (2026) | a peer-reviewed or expert-accepted result whose authors credit an AI system with the key insight | any AI-assisted discovery | harder to meet |
| threshold, part 2 | robots that can do tasks in the real world (2027) | commercial deployment of robots doing varied, unscripted physical tasks outside pilots | any commercial robot deployment | harder to meet |
| what is scored | agents doing real cognitive work arrived in 2025 | stated as already true; not scored | score it | narrower |

## C3-09: Planning-capable systems with architectures unlike autoregressive LLMs appear

Yann LeCun (interviewed by Lex Fridman), 2024-03-07. Deadline 2027-12-31. Written before every deadline.

| On | The source said | Reading chosen | Main alternative | Leans |
|---|---|---|---|---|
| deadline | next few years (interview, March 2024) | through 2027-12-31 | through 2029 (five years) | harder to meet |
| threshold | planning-capable systems with architectures unlike autoregressive LLMs | at least three systems from at least two developers, beyond toy benchmarks | any one system | harder to meet |
| what counts | not autoregressive LLMs | hybrids with a non-autoregressive planner as a major component count only as partial | hybrids count fully | harder to meet |

## A5-11: US government launches its own AGI project ('The Project')

Leopold Aschenbrenner, 2024-06. Deadline 2028-12-31. Written before every deadline.

| On | The source said | Reading chosen | Main alternative | Leans |
|---|---|---|---|---|
| deadline | 2027-2028 | 2028-12-31 | 2027-12-31 | easier to meet |
| threshold | the US government launches its own AGI project | established by executive order, statute or national-security directive, and runs or directs frontier training | a large federal AI initiative | harder to meet |

## C6-04: A truly neural computing paradigm (brain-like chips that don't run programs) emerges

Blaise Agüera y Arcas and James Manyika, 2025-04-08. Deadline 2028-12-31. Written before every deadline.

| On | The source said | Reading chosen | Main alternative | Leans |
|---|---|---|---|---|
| deadline | over the next few years (April 2025) | 2028-12-31 | 2030 | harder to meet |
| threshold | a truly neural computing paradigm emerges | a chip sold commercially and used in production AI, with on-device learning documented | research prototypes count | harder to meet |

## D4-03: Roughly $700B global AI spending in 2028, over half in the US

JD Vance, 2025-02-11. Deadline 2028-12-31. Written before every deadline.

| On | The source said | Reading chosen | Main alternative | Leans |
|---|---|---|---|---|
| threshold | roughly $700 billion, over half in the US | IDC's 2028 figure between $525B and $875B (within 25%) and a US share above 50% | another tracker (definitions of 'AI spending' differ a lot) | depends on the tracker |

## A5-06: Trillions in AI capex; US electricity output up tens of percent

Leopold Aschenbrenner, 2024-06. Deadline 2029-12-31. Written before every deadline.

| On | The source said | Reading chosen | Main alternative | Leans |
|---|---|---|---|---|
| deadline | before the decade ends | 2029-12-31 | 2030-12-31 | harder to meet |
| threshold | trillions in capex | cumulative AI-related capex of at least $2 trillion from the largest companies' 10-Ks | $1 trillion, or all companies | harder to meet |
| threshold | US electricity output up tens of percent | 2029 net generation at least 20% above 2024; 10% to under 20% is partial | 10% is met | harder to meet |

## A5-10: US-China AGI race, possibly all-out war

Leopold Aschenbrenner, 2024-06. Deadline 2029-12-31. Written before every deadline.

| On | The source said | Reading chosen | Main alternative | Leans |
|---|---|---|---|---|
| what is scored | an AGI race with China, possibly all-out war | only the war part is scored: sustained US-PRC armed hostilities coded by UCDP | score the race as well (no agreed measure) | narrower |
| deadline | this decade | 2029-12-31 | 2030-12-31 | harder to meet |

## B4-04: Training compute ~100x 2023's largest by end of 2026; ~10,000x by 2030 (if trends continue)

Yoshua Bengio (chair) and an international expert panel, 2025-01. Deadline 2030-12-31. Written before every deadline.

| On | The source said | Reading chosen | Main alternative | Leans |
|---|---|---|---|---|
| condition | if recent trends continue | the quantity is checked, not whether trends continued | score only if trends continued (circular) | neutral |
| baseline | 2023's most compute-intensive models | the largest 2023 model in Epoch AI's database, as estimated in the version used at checking | the estimate as of January 2025 | neutral; record both if they differ |
| partial | roughly 100x; 10,000x | within a factor of 3 below counts as partial (33x by end 2026; 3,300x by 2030) | 'roughly' read as met within a factor of 2 | harder to meet |

## Totals

37 calls across 15 predictions. Which way they lean: harder to meet 19; narrower 6; neutral 6; easier to meet 4; easier to meet partially 1; depends on the tracker 1.
Most calls make a prediction harder to meet or narrow what is scored, so the log errs toward not crediting a forecast on a loose reading.
