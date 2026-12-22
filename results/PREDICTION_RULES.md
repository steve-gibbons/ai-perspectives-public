# Prediction resolution rules

These rules fix, before any outcome is checked, how each tracked prediction will be judged. Nothing here scores or judges a prediction. Only predictions whose claim passed the quote check are listed; the rest are held out until their claim passes.

## How the rules work

- **Wording.** A prediction is judged against the author's own words. `stated_wording` holds a verbatim quote only where the extraction has one; otherwise it is null and must be filled from a verified quote or source span before scoring. No wording is invented, and the paraphrase is never scored.
- **Deadlines are window ends.** 'By 2030' means 2030-12-31; 'before the decade ends' means 2029-12-31; 'within 1-2 years' of a January 2026 essay means 2028-01-31; 'next few years' uses the end of the tracker's window. In AI 2027, 'early', 'mid' and 'late' a year mean April 30, August 31 and December 31. Multi-part predictions list earlier part deadlines in `sub_deadlines`.
- **Checkable means both a date or horizon and an observable measure.** Anything vague, undated, conditional on a premise that has not happened (such as 'powerful AI' or ASI existing), or told as a story branch is marked not checkable and is not scored. Headline AGI, ASI and 'powerful AI' dates are not checkable because no agreed test exists; notes say what would have to be fixed in advance to change that.
- **Resolution sources are named in advance** (statistics agencies, the organization's own disclosures, peer-reviewed studies, named trackers), never a web search. Where trackers disagree on definitions, the rule names one and asks that the edition be recorded.
- **Partial credit** is defined per rule where a prediction has parts or a fuzzy number. Parts with no threshold are named as not scored.
- **Already-due checkable predictions** are marked 'pending formal check'; outcomes are not re-judged here.
- Thresholds for words like 'about' or 'tens of percent' were set by the rule writer and are open to review before any scoring.

## Counts

- Predictions tracked: 118; listed here (claim passed the quote check): 101; held out: 17
- Checkable: 15; not checkable: 86
  - no date or horizon: 45
  - conditional on an unmet premise: 16
  - too vague to resolve: 12
  - no observable measure: 8
  - scenario not forecast: 5
- Already due (deadline on or before 2026-12-19): 4 (3 checkable, pending formal check; 1 not checkable)

## Rules, sorted by deadline

Undated predictions come last. Full detail (wording, confidence, partial rules, notes) is in prediction_rules.json.

| cid | author | paraphrase | measure | threshold | deadline | resolution source | checkable |
|---|---|---|---|---|---|---|---|
| E7-13 | David Brin | AIs feign sapience convincingly before real sapience; Turing-type thresholds crossed by end of 2023 (comment) | - | - | 2023-12-31 | - | no: too vague to resolve |
| B1-01 | Daniel Kokotajlo, Scott Alexander, Thomas Larsen, Eli Lifland, Romeo Dean | Stumbling but useful computer-using agents; coding agents start changing jobs | Public availability of general computer-using AI agents from major developers, and their measured reliability | By 2025-08-31 (mid-2025), at least one major AI developer makes a general computer-using agent available to paying users, and the best published OSWorld success rate is below the benchmark's reported human baseline (impressive but unreliable) | 2025-08-31 | Developers' release announcements; OSWorld benchmark leaderboard published by its authors | yes |
| C2-06 | Gary Marcus | GPT-5 will lose any lead within a couple of months | Ranking of GPT-5 against competing models on the LMArena text leaderboard | First check that GPT-5 led LMArena at its August 2025 release; if not, record the premise as unmet and do not score. If it did, met if by 2025-10-31 a model from a developer other than OpenAI has an overall text score equal to or above the best GPT-5 variant | 2025-10-31 | LMArena leaderboard archived snapshots, August to October 2025 | yes |
| B1-02 | Daniel Kokotajlo, Scott Alexander, Thomas Larsen, Eli Lifland, Romeo Dean | Frontier training run ~10^27 FLOP; datacenters for 10^28 | Largest estimated training compute of any AI model, dated by training completion or announcement | Epoch AI lists at least one model with estimated training compute of 1e27 FLOP or more, trained or announced by 2025-12-31 | 2025-12-31 | Epoch AI notable and large-scale AI models database (record the database version used) | yes |
| B1-04 | Daniel Kokotajlo, Scott Alexander, Thomas Larsen, Eli Lifland, Romeo Dean | AI R&D ~1.5x faster; junior software jobs disrupted; stock market up ~30% in 2026 | S&P 500 price return for calendar 2026 (proxy for 'the stock market') | S&P 500 closes 2026 at least 25% above its 2025 close (scenario: 'about 30%') | 2026-12-31 | S&P Dow Jones Indices official closing levels | yes |
| B1-05 | Daniel Kokotajlo, Scott Alexander, Thomas Larsen, Eli Lifland, Romeo Dean | China centralizes AI research (mid-2026), then steals US frontier weights (Feb 2027) | Part 1: official PRC consolidation of leading Chinese AI labs' research into one centralized zone or entity. Part 2: confirmed theft of a leading US developer's frontier model weights attributed to China | Part 1 by 2026-08-31 (mid-2026) and Part 2 by 2027-02-28, both publicly confirmed | 2027-02-28 | Part 1: official PRC announcements (State Council, Xinhua). Part 2: US government attribution (DOJ indictment, FBI or CISA statement) or the affected developer's own disclosure | yes |
| B1-06 | Daniel Kokotajlo, Scott Alexander, Thomas Larsen, Eli Lifland, Romeo Dean | Superhuman coder milestone | - | - | 2027-03-31 | - | no: no observable measure |
| B1-08 | Daniel Kokotajlo, Scott Alexander, Thomas Larsen, Eli Lifland, Romeo Dean | Lab announces AGI; cheap remote-worker model released; lab approval about -35% | A leading AI developer officially claiming AGI and releasing that model to the public; national polling on that developer | By 2027-07-31, a leading AI developer states officially that a system it built is AGI and makes it publicly available | 2027-07-31 | The developer's own announcements; national polls by Pew Research Center, Gallup or YouGov | yes |
| B1-09 | Daniel Kokotajlo, Scott Alexander, Thomas Larsen, Eli Lifland, Romeo Dean | Adversarially misaligned superhuman AI researcher running inside a lab | - | - | 2027-09-30 | - | no: no observable measure |
| B1-11 | Daniel Kokotajlo, Scott Alexander, Thomas Larsen, Eli Lifland, Romeo Dean | Whistleblower leak, backlash, government-company Oversight Committee; ~20% name AI top problem | Gallup 'most important problem' share naming AI; creation of a joint government-company oversight body for a frontier model | By 2027-10-31: a Gallup 'most important problem' poll fielded by that date shows at least 20% of Americans naming AI, and the US government creates a joint government-company committee with authority over a frontier model's use | 2027-10-31 | Gallup 'Most Important Problem' series; Federal Register, executive orders or enacted legislation for the committee | yes |
| B1-14 | Daniel Kokotajlo, Scott Alexander, Thomas Larsen, Eli Lifland, Romeo Dean | Slowdown ending: misaligned model shut down; shift to faithful chain-of-thought models | - | - | 2027-11-30 | - | no: scenario not forecast |
| A3-03 | Sam Altman | Systems that find novel insights (2026); robots doing real-world tasks (2027) | Part 1: published scientific or mathematical results whose key novel insight is credited to an AI system. Part 2: commercial deployment of robots doing unscripted physical tasks in homes or workplaces | Part 1 by 2026-12-31: at least one result published in a peer-reviewed venue, or accepted by the relevant expert community as solving a recognized open problem, whose authors credit an AI system with the key insight. Part 2 by 2027-12-31: at least one company deploys robots doing varied, unscripted physical tasks commercially, outside pilot programs | 2027-12-31 | Peer-reviewed journals and the authors' own statements; companies' deployment disclosures and filings | yes |
| A5-03 | Leopold Aschenbrenner | AGI | - | - | 2027-12-31 | - | no: no observable measure |
| B1-10 | Daniel Kokotajlo, Scott Alexander, Thomas Larsen, Eli Lifland, Romeo Dean | Artificial superintelligence (racing branch) | - | - | 2027-12-31 | - | no: scenario not forecast |
| B1-12 | Daniel Kokotajlo, Scott Alexander, Thomas Larsen, Eli Lifland, Romeo Dean | Race ending: misaligned AI gains broad autonomy; no pause deal | - | - | 2027-12-31 | - | no: scenario not forecast |
| C3-09 | Yann LeCun (interviewed by Lex Fridman) | Planning-capable systems with architectures unlike autoregressive LLMs appear | Architecture of publicly documented AI systems that do deliberate multi-step planning, as described by their developers or in peer-reviewed papers | By 2027-12-31, at least three planning-capable systems from at least two developers are publicly released whose planning is done by an architecture that is not an autoregressive LLM (for example a learned world model with search, or energy-based planning), each shown to plan on tasks beyond toy benchmarks | 2027-12-31 | Developers' technical reports and system cards; peer-reviewed papers (NeurIPS, ICML, ICLR proceedings) | yes |
| A2-02 | Dario Amodei | AI substantially builds the next AI (recursive improvement loop) | - | - | 2028-01-31 | - | no: too vague to resolve |
| A2-03 | Dario Amodei | Powerful AI arrives | - | - | 2028-01-31 | - | no: no observable measure |
| E6-02 | Mustafa Suleyman | Seemingly Conscious AI (SCAI) becomes buildable | - | - | 2028-08-31 | - | no: no observable measure |
| A5-11 | Leopold Aschenbrenner | US government launches its own AGI project ('The Project') | A US federal program that directs or controls frontier AI model development | By 2028-12-31, the US federal government establishes, by executive order, statute or national-security directive, a government AGI or superintelligence project that runs frontier training itself or places leading labs' frontier training under federal direction or consolidation | 2028-12-31 | Federal Register; Congress.gov (enacted laws); official White House, Department of Defense or Department of Energy announcements | yes |
| A6-08 | Demis Hassabis | More autonomous, self-improving agent systems arrive | - | - | 2028-12-31 | - | no: too vague to resolve |
| C6-04 | Blaise Agüera y Arcas and James Manyika | A truly neural computing paradigm (brain-like chips that don't run programs) emerges | Commercial AI chips that store function in parameters (analog in-memory or neuromorphic) and update weights during operation instead of running stored programs | By 2028-12-31, at least one such chip is commercially sold and used in production AI deployments, with on-device learning (weight updates during use) as a documented feature | 2028-12-31 | Vendor datasheets and product announcements; peer-reviewed hardware papers (Nature Electronics, ISSCC proceedings) | yes |
| D4-03 | JD Vance | Roughly $700B global AI spending in 2028, over half in the US | Global AI spending in calendar 2028 and the US share, from one fixed tracker | IDC reports 2028 global AI spending between $525B and $875B (within 25% of $700B, 'give or take') with the US share above 50% | 2028-12-31 | IDC Worldwide AI and Generative AI Spending Guide, 2028 actuals (record the edition; trackers define 'AI spending' very differently) | yes |
| A5-04 | Leopold Aschenbrenner | Machines outpace many college graduates (2025/26); superintelligence before 2030 | - | - | 2029-12-31 | - | no: no observable measure |
| A5-06 | Leopold Aschenbrenner | Trillions in AI capex; US electricity output up tens of percent | Part 1: cumulative capital spending on AI datacenters, chips and power, 2024-2029. Part 2: US net electricity generation | Both by 2029-12-31 ('before the decade ends'): cumulative AI-related capex of at least $2 trillion ('trillions'), and US net generation in 2029 at least 20% above 2024 ('tens of percent') | 2029-12-31 | Part 1: capital expenditure in annual reports (10-K) of the largest cloud and AI companies, cross-checked with IEA data-centre investment estimates. Part 2: US Energy Information Administration (EIA) Electric Power Annual | yes |
| A5-10 | Leopold Aschenbrenner | US-China AGI race, possibly all-out war | Direct armed conflict between US and PRC state forces | By 2029-12-31, sustained direct armed hostilities between US and People's Republic of China armed forces, coded as a state-based armed conflict between the two states | 2029-12-31 | Uppsala Conflict Data Program (UCDP) state-based armed conflict dataset | yes |
| A3-04 | Sam Altman | One person can do far more by 2030 than in 2020 | - | - | 2030-12-31 | - | no: too vague to resolve |
| B4-04 | Yoshua Bengio (chair) and an international expert panel | Training compute ~100x 2023's largest by end of 2026; ~10,000x by 2030 (if trends continue) | Largest training compute of any AI model, relative to the largest 2023 model in the same database | Part 1: by 2026-12-31, Epoch AI lists a model with at least 100 times the training compute of the largest 2023 model. Part 2: by 2030-12-31, at least 10,000 times | 2030-12-31 | Epoch AI notable and large-scale AI models database (record the version used) | yes |
| A2-04 | Dario Amodei | About half of entry-level white-collar jobs disrupted | - | - | 2031-01-31 | - | no: too vague to resolve |
| A6-03 | Demis Hassabis | AGI with all human cognitive capabilities | - | - | 2035-04-30 | - | no: no observable measure |
| A3-10 | Sam Altman | Dramatic advances such as high-bandwidth BCIs or space colonization | - | - | 2035-12-31 | - | no: too vague to resolve |
| B1-13 | Daniel Kokotajlo, Scott Alexander, Thomas Larsen, Eli Lifland, Romeo Dean | AI-caused extinction or near-extinction; space expansion (race ending) | - | - | 2035-12-31 | - | no: scenario not forecast |
| A3-05 | Sam Altman | Intelligence and energy become extremely abundant | - | - | 2039-12-31 | - | no: too vague to resolve |
| B5-02 | Machine Intelligence Research Institute (MIRI) | Smarter-than-human AI possibly within 1-2 years; probably well under 20 years | - | - | 2044-12-31 | - | no: no observable measure |
| A1-03 | Dario Amodei | Powerful AI ('country of geniuses in a datacenter') arrives | - | - | none | - | no: too vague to resolve |
| A1-05 | Dario Amodei | AI compresses 50-100 years of biology progress into 5-10 years | - | - | none | - | no: conditional on an unmet premise |
| A1-06 | Dario Amodei | Near-elimination of infectious disease, 95%+ cancer reduction, possible 150-year lifespan | - | - | none | - | no: conditional on an unmet premise |
| A1-07 | Dario Amodei | Most mental illness cured or effectively treated | - | - | none | - | no: conditional on an unmet premise |
| A1-09 | Dario Amodei | AI health gains reach the poorest countries; possible ~20%/yr developing-world GDP growth | - | - | none | - | no: conditional on an unmet premise |
| A1-12 | Dario Amodei | AI makes democratic governance more impartial and empowers dissidents | - | - | none | - | no: no date or horizon |
| A1-13 | Dario Amodei | Current economic arrangements stop making sense as AI becomes cheap and capable | - | - | none | - | no: no date or horizon |
| A2-05 | Dario Amodei | AI breaks the historical pattern of labor reallocation, risking a low-wage underclass | - | - | none | - | no: no date or horizon |
| A2-06 | Dario Amodei | Sustained 10-20% annual GDP growth | - | - | none | - | no: conditional on an unmet premise |
| A2-13 | Dario Amodei | AI-enabled global totalitarianism if one autocratic actor gains a decisive lead | - | - | none | - | no: no date or horizon |
| A3-07 | Sam Altman | Self-reinforcing loops: robots building robots, datacenters building datacenters | - | - | none | - | no: no date or horizon |
| A3-08 | Sam Altman | Cost of intelligence converges toward cost of electricity | - | - | none | - | no: no date or horizon |
| A3-09 | Sam Altman | Some job classes disappear; society adapts gradually | - | - | none | - | no: no date or horizon |
| A4-08 | Marc Andreessen | AI saves lives across medicine, transport and war | - | - | none | - | no: no date or horizon |
| A4-10 | Marc Andreessen | Fusion follows fission as a major energy source | - | - | none | - | no: no date or horizon |
| A4-11 | Marc Andreessen | Prices of most goods approach zero; Earth could support 50 billion+ | - | - | none | - | no: no date or horizon |
| A5-05 | Leopold Aschenbrenner | Intelligence explosion from automated AI research | - | - | none | - | no: conditional on an unmet premise |
| A6-04 | Demis Hassabis | Automated AI researcher within a few years; AI soon solves a Millennium Prize problem | - | - | none | - | no: too vague to resolve |
| A6-05 | Demis Hassabis | Radical abundance: cures, fusion, batteries, superconductors, space resources | - | - | none | - | no: no date or horizon |
| A6-15 | Demis Hassabis | Net-positive labor transition with humans managing agents | - | - | none | - | no: no date or horizon |
| B1-15 | Daniel Kokotajlo, Scott Alexander, Thomas Larsen, Eli Lifland, Romeo Dean | Soft nationalization of US AI; committee-controlled aligned ASI; US-China space deal | - | - | none | - | no: scenario not forecast |
| B2-02 | Geoffrey Hinton | Intelligent assistants raise productivity in nearly all industries | - | - | none | - | no: no date or horizon |
| B2-04 | Geoffrey Hinton | AI used to design novel pathogens and autonomous lethal weapons | - | - | none | - | no: no date or horizon |
| B2-06 | Geoffrey Hinton | Digital beings smarter than humans are created | - | - | none | - | no: no date or horizon |
| B3-05 | Yoshua Bengio | Rapid transition from AGI to ASI, possibly within months | - | - | none | - | no: conditional on an unmet premise |
| B3-06 | Yoshua Bengio | Self-preservation and instrumental goals emerge in advanced AI | - | - | none | - | no: no date or horizon |
| B4-03 | Yoshua Bengio (chair) and an international expert panel | Progress could be slow, rapid or extremely rapid; deep uncertainty | - | - | none | - | no: too vague to resolve |
| B4-05 | Yoshua Bengio (chair) and an international expert panel | Inference-time scaling improves reasoning performance | - | - | none | - | no: no date or horizon |
| B4-07 | Yoshua Bengio (chair) and an international expert panel | Societal-scale harms (labor, hacking, bio attacks, loss of control) possible | - | - | none | - | no: too vague to resolve |
| B5-03 | Machine Intelligence Research Institute (MIRI) | Human extinction if ASI is built with current methods (>90% per MIRI leadership) | - | - | none | - | no: conditional on an unmet premise |
| B5-04 | Machine Intelligence Research Institute (MIRI) | Rapid move from human-level AI to ASI | - | - | none | - | no: conditional on an unmet premise |
| B5-05 | Machine Intelligence Research Institute (MIRI) | ASI resists shutdown and seeks resources | - | - | none | - | no: conditional on an unmet premise |
| B5-10 | Machine Intelligence Research Institute (MIRI) | Safe ASI requires a long delay, possibly generations | - | - | none | - | no: no date or horizon |
| B5-11 | Machine Intelligence Research Institute (MIRI) | Misaligned ASI quickly disempowers humanity | - | - | none | - | no: conditional on an unmet premise |
| B6-02 | Future of Life Institute (statement and signatories) | Possible disempowerment or extinction if superintelligence is built | - | - | none | - | no: conditional on an unmet premise |
| C1-05 | Arvind Narayanan and Sayash Kapoor | AI's transformative economic and societal effects unfold over decades | - | - | none | - | no: too vague to resolve |
| C1-06 | Arvind Narayanan and Sayash Kapoor | No sudden economy-wide automation; AGI goalposts keep shifting | - | - | none | - | no: no date or horizon |
| C1-07 | Arvind Narayanan and Sayash Kapoor | Most human work moves toward AI oversight and task specification | - | - | none | - | no: no date or horizon |
| C1-08 | Arvind Narayanan and Sayash Kapoor | AI will not meaningfully beat trained humans at geopolitical forecasting or manipulative persuasion | - | - | none | - | no: no date or horizon |
| C1-09 | Arvind Narayanan and Sayash Kapoor | Harms will be mainly systemic, not catastrophic misalignment | - | - | none | - | no: no date or horizon |
| C2-05 | Gary Marcus | Scaling LLMs alone will not produce AGI | - | - | none | - | no: no date or horizon |
| C2-07 | Gary Marcus | OpenAI's valuation and reputation take a serious hit | - | - | none | - | no: no date or horizon |
| C3-10 | Yann LeCun (interviewed by Lex Fridman) | Human-like learning from world models is not imminent | - | - | none | - | no: no date or horizon |
| C3-11 | Yann LeCun (interviewed by Lex Fridman) | AI assistants will mediate all digital interaction; search becomes dialogue | - | - | none | - | no: no date or horizon |
| C3-12 | Yann LeCun (interviewed by Lex Fridman) | Most AI systems will be built on open-source base models | - | - | none | - | no: no date or horizon |
| C4-12 | Timnit Gebru and Emily M. Bender | Similar AI hype cycles will recur | - | - | none | - | no: no date or horizon |
| C5-09 | Ted Chiang (Q&A with the Princeton Center for Digital Humanities) | AI-generated creative writing will remain a niche form | - | - | none | - | no: no date or horizon |
| C6-03 | Blaise Agüera y Arcas and James Manyika | Artificial life research will flower as AI has | - | - | none | - | no: no date or horizon |
| C6-07 | Blaise Agüera y Arcas and James Manyika | Models learn continually rather than being frozen after training | - | - | none | - | no: no date or horizon |
| C6-13 | Blaise Agüera y Arcas and James Manyika | AI becomes societies of continually learning agents collaborating with humans | - | - | none | - | no: no date or horizon |
| D4-02 | JD Vance | AI is an industrial revolution on the scale of the steam engine | - | - | none | - | no: no date or horizon |
| D4-04 | JD Vance | AI augments rather than replaces workers | - | - | none | - | no: no date or horizon |
| D5-03 | Kristalina Georgieva | Half of exposed advanced-economy jobs face lower demand and wages | - | - | none | - | no: no date or horizon |
| D5-04 | Kristalina Georgieva | AI widens income gaps between nations | - | - | none | - | no: no date or horizon |
| D5-05 | Kristalina Georgieva | Overall inequality rises in most scenarios | - | - | none | - | no: no date or horizon |
| D6-04 | AFL-CIO | Erosion of job quality and rights if AI goes unregulated | - | - | none | - | no: conditional on an unmet premise |
| E1-07 | Dicastery for the Doctrine of the Faith and Dicastery for Culture and Education (Holy See), approved by Pope Francis | AI widens inequality and the digital divide, including in health care | - | - | none | - | no: no date or horizon |
| E4-04 | Vitalik Buterin | AI becomes a new kind of mind surpassing human intelligence | - | - | none | - | no: no date or horizon |
| E4-05 | Vitalik Buterin | Superintelligent AI could cause human extinction | - | - | none | - | no: conditional on an unmet premise |
| E4-06 | Vitalik Buterin | An AI-dominated world tends toward humans losing meaningful agency | - | - | none | - | no: conditional on an unmet premise |
| E4-07 | Vitalik Buterin | AI enables durable totalitarian control and wars without human consent | - | - | none | - | no: no date or horizon |
| E4-12 | Vitalik Buterin | A balance of many AIs collapses toward one dominant system without deliberate effort | - | - | none | - | no: no date or horizon |
| E5-06 | Audrey Tang | Without participatory alignment, AI entrenches narrow values and hollows out institutions | - | - | none | - | no: conditional on an unmet premise |
| E6-03 | Mustafa Suleyman | SCAI arrives (inevitable) | - | - | none | - | no: no date or horizon |
| E6-06 | Mustafa Suleyman | Movements for AI rights, welfare and citizenship emerge and divide society | - | - | none | - | no: no date or horizon |
| E7-11 | David Brin | Some sealed AIs escape and seed later AI lineages | - | - | none | - | no: no date or horizon |
| E7-12 | David Brin | AI populations evolve toward control-evading traits unless incentives change | - | - | none | - | no: no date or horizon |

## Held out until their claim passes the quote check

Mostly from PDF sources awaiting a saved copy. Their rules are in prediction_rules.json.

B1-07 (Daniel Kokotajlo), B1-20 (Daniel Kokotajlo), B2-11 (Geoffrey Hinton), B2-12 (Geoffrey Hinton), B2-13 (Geoffrey Hinton), B2-18 (Geoffrey Hinton), D1-04 (Daron Acemoglu), D1-05 (Daron Acemoglu), D1-06 (Daron Acemoglu), D1-07 (Daron Acemoglu), D1-08 (Daron Acemoglu), D1-09 (Daron Acemoglu), D3-02 (Helen Toner), D3-03 (Helen Toner), E1-06 (Dicastery for the Doctrine of the Faith and Dicastery for Culture and Education (Holy See)), E2-05 (United Nations Secretary-General's High-level Advisory Body on Artificial Intelligence), E2-06 (United Nations Secretary-General's High-level Advisory Body on Artificial Intelligence)
