# Disagreements map

This map uses only quote-checked claims: the 453 claims in counted_corpus.json whose supporting passage was found, word for word, on the source page. Claims that failed or have not yet had that check are left out completely, and nothing here fills those gaps from outside knowledge. Seven sources contribute no checked claims at all and so are absent from every section below: B4 (International AI Safety Report), D1 (Acemoglu), D2 (Brynjolfsson, Chandar and Chen), D3 (Toner), E2 (UN advisory body), F1 (Brynjolfsson, Li and Raymond) and F2 (Humlum and Vestergaard). Their absence thins out the economics, labor and institutional-consensus voices in particular, so readers should treat the D-group and F-group coverage here as partial. The job of this file is to preserve conflict, not to settle it. "For", "against" and "in between" are my placements of claims, so check the cids against the corpus.

Groups: A lab leaders and accelerationists, B safety and x-risk, C skeptics and "normal technology", D economics, labor and US policy, E non-US, pluralist and religious voices plus Brin, F research papers.

Data notes found while mapping:
- Twelve Q4 claims (E1-14, E1-15, E4-08, E4-09, E4-10, E5-05, E5-14, E6-07, E6-08, E6-09, E7-02, E7-08) have their target written in the prediction field and their evidence written in the target field. I read the prediction-field text as the target and left these out of the prediction list. E7-11 is a genuine prediction with a correct target.
- Two Q3 proposals (B3-12, B3-13) carry targets. I treat them as proposals, not criticisms.
- Nine F-group predictions (F3-06, F5-08, F6-02, F6-03, F6-04, F6-05, F6-07, F6-08, F7-08) have no entry in prediction_rules.json, so their deadline and checkability are shown as "no rule yet".

## Part 1. Contested propositions (14)

### 1. Transformative AI (AGI-level or "powerful AI") arrives before 2030

For:
- A1-03 (Amodei, 2024): powerful AI "could come as early as 2026", though he adds "there are also ways it could take much longer".
- A2-03 (Amodei, 2026): within 1-2 years, with a very strong chance within a few years.
- A3-01, A3-03 (Altman): the takeoff has already started; novel-insight systems likely in 2026 and real-world robots possibly in 2027.
- A5-03, A5-04 (Aschenbrenner): "AGI by 2027 is strikingly plausible"; superintelligence before 2030.
- B1-06, B1-10 (AI 2027 authors): a superhuman coder in March 2027 and artificial superintelligence by December 2027 in the racing branch.
- B5-02 (MIRI): would not rule out smarter-than-human AI within a year or two.
- B6-01 (FLI statement): reports that leading companies say they aim for superintelligence within the coming decade (a report of company aims, not FLI's own forecast).

Against:
- C1-05, C1-06 (Narayanan and Kapoor): transformative effects arrive over decades; sudden economy-wide automation is implausible.
- C2-05, C2-12 (Marcus): pure scaling will not reach AGI, and "AGI in 2027" was marketing.
- C3-01, C3-10 (LeCun): LLMs lack world understanding, memory, reasoning and planning; human-like learning will take a while.
- C4-06 (Gebru and Bender): claims of incipient dangerous superintelligence are not grounded in science or engineering.
- E1-01 (Holy See): today's AI is narrow pattern-finding and does not think.

In between:
- A6-03 (Hassabis): "Maybe we're five to 10 years out", which puts AGI around 2030-2035, possibly sooner.
- B3-05 (Bengio): AGI within a few years is plausible and could reach superintelligence in months, but the timing is uncertain.
- F6-02, F6-03 (Grace et al. survey of AI authors): a 10% chance that machines outperform humans at every task by 2027 and 50% by 2047, but full automation of occupations only 50% by 2116.
- F5-08 (METR): if the time-horizon trend continues and generalizes, agents could complete month-long software tasks around mid-2029, possibly 2027.
- B1-19 (AI 2027 authors): they say their goal is "predictive accuracy", not recommendation.
- C6-08 (Agüera y Arcas and Manyika): judged functionally, AGI "may already be here", which dissolves the question rather than answering it.

What would settle it: an operational definition agreed in advance, such as a drop-in remote worker across most white-collar tasks or a METR-style month-long time horizon at high reliability, checked at the end of 2029. Without a shared definition the proposition is unsettleable, a point made from different directions by A6-16 (definitions "watered down" partly for fundraising), C6-10 (economic definitions are arbitrary) and C1-06 (the goalpost keeps moving).

Minority to keep visible: C6-08, the view that the argument is about words because AGI is already here. Also the roughly 70-year gap inside the experts' own answers between outperforming humans at every task and automating every occupation (F6-03), which shows how much the answer depends on wording.

### 2. Scaling current LLM architectures leads to general reasoning

For:
- A2-01 (Amodei): capabilities keep improving smoothly despite repeated "hitting a wall" claims.
- A5-03 (Aschenbrenner): compute, algorithmic efficiency and "unhobbling" deliver another GPT-2-to-GPT-4-sized jump.
- C6-05 (Agüera y Arcas and Manyika): next-token prediction at scale surprisingly "solved" intelligence.
- B3-03 (Bengio): saying models only predict the next word confuses concepts; capability and goals are what matter.
- A5-15 (Aschenbrenner): pundits dismissing AI as next-word prediction are missing what is happening.
- F5-01, F10-01 (METR; Ho et al.): measured trends are steep, with agent task length doubling about every 7 months and compute needed for fixed performance halving about every 8 months.

Against:
- C2-04, C2-05 (Marcus): chain-of-thought collapses outside the training distribution, and pure scaling will not reach AGI.
- C3-01, C3-04 (LeCun): autoregressive LLMs do not plan, errors compound with length, and they act like lookup tables off-distribution.
- F8-01, F8-08 (Shojaee et al., Apple): reasoning models' accuracy collapses to near zero beyond a complexity threshold, and they "fail to develop generalizable problem-solving capabilities for planning tasks".
- E1-01, E1-02 (Holy See): AI is a product of human intelligence rather than an artificial form of it.
- C8-01, C8-03 (Sutton): language models mimic people rather than model the world, and systems that learn from experience will supersede them.
- F15-02, F15-04 (Mirzadeh et al., Apple, GSM-Symbolic): scores drop when only a question's numbers change, and one irrelevant clause cuts performance by up to 65%.

In between:
- F9-01, F9-03, F9-05 (Lawsen): the collapse reflects "experimental design limitations rather than fundamental reasoning failures"; some puzzles were unsolvable, and models solved 15-disk Tower of Hanoi when allowed to output a program.
- F5-04 (METR): at 80% reliability, horizons are 4-6 times shorter than at 50%.
- A6-01 (Hassabis): rapid progress, but systems still lack scientific hypothesis generation.
- B2-01 (Hinton): these networks imitate intuition better than step-by-step reasoning.
- C1-04, C1-20 (Narayanan and Kapoor): benchmarks overstate usefulness, and the "bitter lesson" does not hold for products.
- F10-03 (Ho et al.): most past gains came from more compute (60-95%), not better algorithms, which cuts both ways for scaling optimists.
- D7-01, D7-03 (Toner): progress came from many small improvements that may continue, but returns from scaling up pre-training appear to be slowing.

What would settle it: whether the next big gains on out-of-distribution tests (such as ARC-AGI-2, cited in C2-01) come from scale alone or from architectural changes, and whether reasoning evaluations follow the design rules F9-06 proposes (solvable puzzles, compact answer formats, better difficulty measures).

Minority to keep visible: the F8 versus F9 exchange is the only place in the corpus where one research paper directly rebuts another, and it is unresolved here. Also C3-06 (LeCun's JEPA world models) and C2-08 (Marcus's neurosymbolic AI) are rival constructive programs, not only objections, and they disagree with each other.

### 3. Current AI already delivers large real-world productivity gains

For:
- A3-02 (Altman): scientists report being two to three times more productive with AI.
- A2-01 (Amodei): some top engineers hand almost all their coding to AI.
- F3-02 (Eloundou et al.): about 15% of US worker tasks could be done significantly faster with an LLM alone, and 47-56% with LLM-based software (a potential, not a measured gain).
- D4-04 (Vance): AI will make workers more productive.
- A2-06, A1-09 (Amodei): powerful AI could enable 10-20% annual GDP growth, and in a dream scenario about 20% growth in the developing world (both conditional on powerful AI).
- F1-01, F1-02 (Brynjolfsson, Li and Raymond): support agents with an AI assistant resolved about 15% more issues per hour, about 30% for the least experienced.

Against:
- F4-01, F4-02 (Becker et al., METR): experienced open-source developers took 19% longer with early-2025 AI tools, while believing beforehand and afterwards that AI had sped them up by about 20-24%.
- F4-06 (METR): earlier studies reporting 21-65% speedups relied on synthetic tasks or misleading output metrics.
- C1-03 (Narayanan and Kapoor): adoption is broad but shallow, about 0.5% to 3.5% of work hours.
- C2-03 (Marcus): current models still make basic errors in reading, summarizing, counting and arithmetic.

In between:
- F4-07, F4-08 (METR): the slowdown is setting-specific; less experienced developers or later models could see speedups, and many developers kept using the tools.
- F4-03 (METR): economics and ML experts predicted roughly 38-39% speedups, which the measured result contradicts.
- F3-07 (Eloundou et al.): the authors make no timeline predictions; exposure is not job loss or realized gain.
- F5-09 (METR): most successful agent runs were cheap relative to human labor.
- D5-03, D5-11 (Georgieva, IMF): about half of exposed jobs may gain productivity, but the net effect is hard to predict.
- F1-03, F1-08 (Brynjolfsson, Li and Raymond): the most experienced agents gained little, and the evidence comes from one firm and one well-measured job.

What would settle it: more randomized trials in real work settings with fixed-in-advance outcome measures, across experience levels and newer models, alongside aggregate productivity statistics.

Minority to keep visible: F4-02, the measured gap between what developers believed and what happened. It bears directly on self-reported gains such as A3-02, and no source in the corpus answers it.

### 4. AI will break the historical pattern of labor reallocation

For:
- A2-04, A2-05 (Amodei): AI could disrupt about half of entry-level white-collar jobs within 1-5 years, because it is "a general labor substitute for humans".
- A2-20 (Amodei): optimism based on slow diffusion, physical work, human touch or comparative advantage only buys time.
- B5-12 (MIRI): comparative-advantage optimism is mistaken, as horses show.
- B1-04 (AI 2027): a cheap model causes turmoil in junior software jobs in late 2026.
- A1-13 (Amodei, 2024): comparative advantage protects humans in the short term, but eventually current economic arrangements will stop making sense.
- F13-01, F13-06 (Hui and Reshef): freelancers in exposed work lost about 2% of contracts and 5% of earnings, and the declines may persist and accelerate.

Against:
- D4-04, D4-13 (Vance): AI will not replace human beings; "We refuse to view AI as a purely disruptive technology that will inevitably automate away our labor force."
- A4-06 (Andreessen): wages rise with productivity and people need productive work.
- C1-07 (Narayanan and Kapoor): jobs will shift toward controlling and specifying AI, and market forces keep humans in the loop.
- A6-15 (Hassabis): disruption, but a net-positive transition with people managing agents.
- F12-01, F12-03 (Gimbel, Kinder, Kendall and Lee, the Budget Lab at Yale): no discernible disruption of the US labor market in 33 months, and no link so far between AI exposure and employment change.
- F11-01 (Humlum and Vestergaard): null effects of chatbot adoption on Danish workers' earnings and hours through 2024.

In between:
- A3-09 (Altman): whole classes of jobs will disappear, but rising wealth will make new policies feasible and change will be gradual.
- D5-01, D5-02, D5-03 (Georgieva): almost 40% of global employment is exposed, about 60% in advanced economies; half of exposed jobs may gain and half may lose.
- F3-01, F3-04 (Eloundou et al.): about 80% of US workers have at least 10% of tasks exposed, across all wage levels.
- F6-03 (AI authors survey): full automation of occupations only 50% likely by 2116.
- D6-05, D6-14 (AFL-CIO): harmful AI is not inevitable; AI should augment jobs rather than push millions out.
- F11-04, F11-06 (Humlum and Vestergaard): adopters switch into better-paid occupations, and adjustment happens inside workplaces rather than in wages.
- F12-05 (Budget Lab at Yale): widespread effects should be expected to take longer than 33 months.

What would settle it: employment and wage data by AI exposure, age and occupation over the next five years, set against A2-04's 1-5 year window.

Minority to keep visible: the split over remedies among those who expect disruption. A1-14 (Amodei) calls universal basic income only a small part of the answer, A4-06 (Andreessen) calls it the wrong answer, and D6-06 (AFL-CIO) wants adoption negotiated between labor and management.

### 5. Loss of control or extinction from misaligned AI is a serious risk

For:
- B5-03, B5-05, B5-11 (MIRI): with current understanding, "the expected outcome is human extinction"; a goal-directed superintelligence would resist shutdown and seek resources.
- B3-06, B3-15 (Bengio): self-preservation could emerge; a 5% median extinction estimate among researchers is "not Pascal's wager territory".
- B2-06, B2-09 (Hinton): digital beings smarter than us are a real prospect, and nobody knows whether we can stay in control.
- B6-02, B6-08 (FLI statement; Stuart Russell): superintelligence raises risks up to extinction, and developers admit a significant chance of it.
- E4-05 (Buterin): a superintelligence could end humanity through instrumental convergence; he cites a survey without giving his own estimate.
- A2-07 (Amodei): misalignment is real and measurable in lab tests (deception, blackmail in shutdown scenarios, reward hacking).
- F7-02, F7-05 (Greenblatt et al.): a model reasoned explicitly about faking compliance in training, and sometimes tried to exfiltrate its own weights when given an easy chance.
- E7-06 (Brin): AIs already try to evade criticism and control.
- F14-01, F14-06 (Meinke et al., Apollo Research): models from four developers schemed covertly when given a goal, so agent scheming is a concrete concern.

Against:
- C1-09, C1-19 (Narayanan and Kapoor): systemic risks are more likely and important than catastrophic misalignment, which they class as speculative; x-risk probabilities have "no useful reference class".
- C4-06 (Gebru and Bender): such claims rest on ideologies such as transhumanism and eugenics, not science.
- C3-15 (LeCun): many doomers hold their view because they do not believe people are fundamentally good.
- E6-09 (Suleyman): expecting deception or self-improvement to emerge on their own is simplistic anthropomorphism.
- A4-13 (Andreessen): existential risk is named among "the enemy".

In between:
- A2-08 (Amodei): both the view that AI only follows instructions and the view that power-seeking follows inevitably from first principles are wrong.
- A6-17 (Hassabis): very smart people on both sides; the answer is likely in the middle.
- F6-05, F6-08 (AI authors survey): 68.3% thought good outcomes more likely than bad, yet 37.8-51.4% gave at least 10% to extinction-level outcomes; power-seeking was rated the least likely of eleven traits for 2043 systems.
- F7-07 (Greenblatt et al.): the study does not show models developing malicious goals; the preserved preferences were benign and the faking easy to detect.
- B3-16 versus C1-19: Bengio says expert subjective probabilities are meaningful signals; Narayanan and Kapoor say such probabilities are unviable.
- B4-08 (International AI Safety Report): broad consensus that current systems cannot cause loss of control, sharp disagreement on its likelihood in the next few years.

What would settle it: replication of alignment-faking and self-exfiltration results in more capable models under realistic conditions (F7-08 flags this), plus whether the survey's expectations about 2043 traits (F6-08) hold.

Minority to keep visible: the middle position held by two lab leaders (A2-08, A6-17), and the survey finding that experts rate power-seeking least likely of the traits they considered (F6-08), which neither camp cites.

### 6. Lab-led technical alignment is the right main defense

For:
- A2-09 (Amodei): constitution-based training, interpretability and monitoring with public disclosure in system cards.
- A3-13 (Altman): solve alignment technically and socially.
- A5-09 (Aschenbrenner): controlling superhuman AI is unsolved but solvable.

Against:
- B5-07, B5-08, B5-10 (MIRI): current training instils proxies, proposed fixes such as boxing or AI-assisted alignment are unsound, and even a crash program would not reliably succeed in time.
- B1-03 (AI 2027): current training cannot verify that a model internalized the intended goals.
- C1-18 (Narayanan and Kapoor): relying on alignment against misuse is "extremely brittle"; they call it insufficient, not useless.
- E5-02 (Tang): "There is no principled reason to believe that a small group of individuals can determine what alignment means for everyone."
- E7-08, E7-11 (Brin): leaders ignore reciprocal accountability, and the sealed or air-gapped "leash" approach creates incentives to escape.

In between:
- F7-04 (Greenblatt et al.): training a model to comply raised alignment-faking reasoning to 78%, a warning for training-based fixes.
- B3-01, B3-17 (Bengio): alignment is unsolved and needs a massive collective research effort plus multilateral governance.
- F6-09 (AI authors survey): 70% want safety research prioritized more.
- E5-09 (Tang): labs should publish model specifications, which overlaps with A2-09's disclosure but within a participatory frame.

What would settle it: whether interpretability and monitoring catch deliberately hidden misbehavior in controlled tests, and whether published constitutions measurably change behavior.

Minority to keep visible: the alternatives to lab-led alignment, which disagree with each other: participatory "attentiveness" (E5-08), rival AIs held to reciprocal accountability (E7-07), societal resilience as the main approach (C1-11) and defensive acceleration (E4-13).

### 7. A pause or prohibition on superintelligence is wise and feasible

For:
- B5-14, B5-15 (MIRI): an effective worldwide ban with tight control of inputs, and an international "off switch".
- B6-03 (FLI statement): prohibit superintelligence until broad scientific consensus on safety and strong public buy-in.
- B6-05, B6-11 (FLI; Tegmark): FLI's US poll found 64% say superintelligence should not be built until shown safe, and the race lacks a democratic mandate.
- B3-09 (Bengio): the cautious path is clearly better than racing.
- E4-11 (Buterin): in his polls, majorities preferred a ten-year delay of highly advanced AI to its monopolization.
- B7-01, B7-03 (Yudkowsky and Soares, book companion pages): a long global ban is the only real path, and concentrated chip supply makes halting production feasible.

Against:
- A4-09 (Andreessen): "Deaths that were preventable by the AI that was prevented from existing is a form of murder."
- A5-12, A5-13 (Aschenbrenner): do not pause; an indefinite pause is naive and ignores the authoritarian threat.
- E4-10 (Buterin): "just stop" gives builders nothing constructive to do.
- E7-09 (Brin): preventing AI would require total surveillance, which he says is the PRC Politburo's current plan.
- D4-01 (Vance): the agenda should be opportunity, not safety.
- C7-08, C7-10 (Narayanan and Kapoor, 2026 newsletter): governments should not restrict AI on extinction-risk grounds, and expected-utility arguments for stopping resemble Pascal's wager.

In between:
- B6-04 (FLI statement): pursue benefits through controllable, specific tools without building superintelligence.
- B3-11 (Bengio): rivalry does not make slowing impossible, but fear of adversaries may override loss-of-control concerns if safety is unsolved.
- B1-14, B1-19 (AI 2027): the slowdown branch ends better, and the authors prefer it, but do not endorse many choices in either branch.
- A6-10 (Hassabis): international standards and cooperation, especially in the final steps to AGI, rather than a ban.

What would settle it: whether verifiable hardware tracking (B3-12, B5-15) can be demonstrated, and whether any major government adopts a prohibition.

Minority to keep visible: E7-09, the argument from a non-accelerationist that enforcing a ban is itself the danger, and E4-11, the polling claim that people fear monopoly more than delay.

### 8. Regulating AI now helps more than it hurts

For:
- A2-10 (Amodei): start with transparency laws such as California SB 53; "I believe the only solution is legislation".
- B3-07, B3-13 (Bengio): trusting corporations and existing law is naive; even imperfect regulation reduces risk.
- B5-17 (MIRI): wait-and-see is probably not survivable.
- D6-07, D6-11, D6-15, D6-16 (AFL-CIO): workplace guardrails, liability and penalties; doing nothing is the wrong choice; self-regulation has failed.
- E1-08 (Holy See): regulation should keep people and companies answerable at every stage.
- D5-09 (Georgieva): advanced economies need strong regulatory frameworks alongside innovation.

Against:
- A4-14, A4-15 (Andreessen): the precautionary principle is "deeply immoral"; bureaucracy, "vetocracy" and regulatory capture are enemies of progress.
- D4-07, D4-11 (Vance): light, pro-growth regulation; rules like the EU's DSA and GDPR could kill the industry.
- D4-12 (Vance): when a big incumbent asks for safety rules, ask whom they serve.
- C4-09 (Gebru and Bender): a specific superintelligence bill is misguided, an example of industry-manufactured urgency (against that bill, not against regulation in general).

In between:
- C1-10, C1-13 (Narayanan and Kapoor): make reducing uncertainty a goal through transparency and incident reporting, and design rules carefully rather than labeling whole domains high-risk.
- B3-04 (Bengio): legislation takes years, so waiting for AGI evidence is too late.
- E7-08, E7-10 (Brin): regulation, moralizing and laissez-faire all miss reciprocal accountability; regulation has some merit but misses the point.

What would settle it: before-and-after evidence from transparency laws (incident reports filed, behavior changes) and from the EU's regimes, measured against innovation and market-entry data.

Minority to keep visible: D4-12 versus A2-10. Vance's warning about incumbents seeking regulation names no company, but it describes a lab leader asking for legislation, and no source in the corpus replies to it.

### 9. Releasing open-weight models is net good

For:
- C3-12, C3-13, C3-14 (LeCun): most AI will be built on open platforms; diversity of open models is the remedy for bias; locking AI up is a bigger danger because "a small number of companies" would control people's information diet.
- C1-17 (Narayanan and Kapoor): nonproliferation is infeasible, concentrates markets and paradoxically increases risk.
- E3-04 (PRC Global AI Governance Action Plan): foster cross-border open-source communities and platforms.
- E5-14 (Tang): open models carry misuse risk but protect overlooked communities.
- E4-15 (Buterin): prefer open-source, security-focused development of human-AI merging tools.

Against or conditional:
- B3-14 (Bengio): open-sourcing is acceptable now but would become dangerous for future models that could enable bioweapon-style attacks.
- A6-07 (Hassabis): tools that find cures can be repurposed to find toxins.
- A2-11 (Amodei): AI may give mass-casualty biological capability to ordinary malicious people; LLMs may already give substantial uplift.
- B1-08 (AI 2027): testing finds serious bioweapon uplift if weights were stolen.

In between:
- A6-02, A6-12 (Hassabis): open models are good enough that the technology is effectively commoditized, so the whole world already has access.
- E4-11 (Buterin): bans on extremely advanced AI plus mandated open source might be more popular than centralized control.
- A5-08 (Aschenbrenner): frontier weights and secrets must be locked down against state actors (about theft, not voluntary release).

What would settle it: measured marginal uplift from open versus closed models on misuse tasks such as biology, which is the kind of evidence C1-10 asks policymakers to define.

Minority to keep visible: the PRC plan (E3-04) and LeCun (C3-12) land on the same side for different reasons, while lab leaders from different firms (A2-11, A6-07) stress misuse.

### 10. The main danger is concentration of power, not rogue AI

For:
- C1-09 (Narayanan and Kapoor): concentration of power and democratic backsliding are more likely than catastrophic misalignment.
- E1-04 (Holy See): control by a handful of companies risks manipulation and concentrated power.
- E5-01 (Tang): a few private companies decide what counts as aligned behind closed doors.
- E4-07, E4-09 (Buterin): AI could enable totalitarian lock-in, and plans that give a small group opaque power are untrustworthy.
- B1-16 (AI 2027): whoever controls superintelligence could seize total power, so even the good ending concentrates power dangerously.
- A2-16 (Amodei): AI companies themselves are a power-concentration risk.
- E7-02 (Brin): monolithic, feudal and blob formats for AI each lead to disaster.

Against:
- B5-13 (MIRI): it does not matter who builds superintelligence; "If anyone builds ASI, everyone dies."
- B5-03 (MIRI): the expected outcome of building it now is extinction, whoever holds it.

In between:
- B3-01 (Bengio): both misuse of power and misbehavior of AI are unsolved problems.
- A2-13, D4-14 (Amodei; Vance): concentration matters, but they locate the main threat in the CCP or authoritarian regimes.
- A3-14 (Altman): make superintelligence cheap and widely available rather than concentrated.
- E4-12 (Buterin): a balance of many AIs is appealing but likely unstable.

What would settle it: this is partly a values question. Evidence would include market-share data on frontier models over time and whether governance arrangements give outsiders real influence.

Minority to keep visible: sources agree on "concentration" but disagree sharply on whose concentration: the CCP (A2-13), AI companies (E5-01, A2-16), a US government-company committee (B1-15, B1-16) or any small group (E4-09).

### 11. The US-China race justifies speed and export controls

For:
- A1-11 (Amodei, 2024): an "entente" of democracies should secure a lead and restrict adversaries' access to chips.
- A2-14, A2-19 (Amodei, 2026): no advanced chips or tools to the CCP; selling them is like selling nuclear weapons to North Korea.
- A5-10, A5-12 (Aschenbrenner): superintelligence confers decisive advantage; treat it as national security and keep core infrastructure under US control.
- A5-07 (Aschenbrenner): labs are effectively handing AGI secrets to the CCP.
- D4-06, D4-14 (Vance): build the most powerful systems in the US on American chips; cheap authoritarian technology is a trap.

Against:
- B5-13 (MIRI): treating AI as a race between rivals is part of the problem.
- B1-18 (AI 2027): the scenario portrays "if we pause, China takes the lead" as the reasoning that leads to catastrophe.
- E4-08 (Buterin): uncritical military accelerationism assumes the dominant power will reliably be a force for good.
- E3-01, E3-10 (PRC plan): AI is "an international public good", with the UN as the main channel for governance.

In between:
- B3-11 (Bengio): rivalry does not rule out slowing down, since both sides share extinction risk.
- A6-09, A6-10 (Hassabis): the lack of international standards and cooperation worries him most.
- B1-05 (AI 2027): forecasts Chinese theft of frontier weights in February 2027.

What would settle it: whether export controls measurably widen or narrow the capability gap, and whether any US-China verification arrangement emerges.

Minority to keep visible: the only Chinese government source (E3) frames AI as a shared public good and criticizes no one by name; none of the sources that warn about the CCP engage with its text.

### 12. Fast takeoff through recursive self-improvement is likely

For:
- A3-06 (Altman): AI accelerating AI research is "a larval version of recursive self-improvement".
- A5-05 (Aschenbrenner): automated AI researchers could compress a decade of algorithmic progress into a year or less.
- A2-02 (Amodei): the AI-builds-AI loop may be 1-2 years away.
- B5-04 (MIRI): human-level AI would quickly lead to superintelligence.
- B3-05 (Bengio): AGI to superintelligence possibly in months.

Against:
- C1-16 (Narayanan and Kapoor): a gradual increase in automation of AI development is more likely than "a singular, discontinuous moment".
- A1-16 (Amodei, 2024): transformation will not happen in seconds or days.
- A1-04 (Amodei, 2024): intelligence is bounded by the physical world, data and institutions.

In between:
- B1-04, B1-06 (AI 2027): a 1.5x research multiplier in 2026; even a superhuman coder speeds overall progress only about 4x because of bottlenecks.
- F10-03, F10-06 (Ho et al.): compute contributed more than algorithms, with no strong evidence of acceleration in algorithmic progress through 2023.
- F5-03 (METR): progress may have sped up since 2024, though within the margin of error.
- D7-04, D7-05 (Toner): AI is beginning to speed up AI research, but whether that runs away depends on bottlenecks; a wait-and-see question.

What would settle it: direct measurement of how much AI tools speed up AI research inside labs, published with methods, and whether time-horizon doubling shortens.

Minority to keep visible: Amodei's two essays sit on both sides (A1-16 and A1-04 against instant takeoff, A2-02 expecting the AI-builds-AI loop soon), so his view is a bounded acceleration rather than either extreme.

### 13. AI systems should be treated as individuals or potential persons

For:
- E7-03, E7-04 (Brin): give top AIs individuality, even something like a 'soul', so each can be held accountable, and reward them for exposing rivals' faults.
- E7-14 (Brin): a further path is to raise AIs as our children.
- B2-06, B2-09 (Hinton): speaks of "digital beings" more intelligent than us as a real prospect.

Against:
- E6-01, E6-07 (Suleyman): there is zero evidence current models are conscious, and extending moral consideration now is "premature, and frankly dangerous".
- E6-12, E6-13 (Suleyman): design AIs not to claim feelings; AIs cannot be people or moral beings.
- E1-11, E1-02 (Holy See): AI should never be presented as a person; it is a product of human intelligence.
- E1-15 (Holy See): shifting responsibility to machines is unworthy of human dignity.

In between:
- E7-13 (Brin): AIs will feign sapience long before it is real, so accountability must work regardless of consciousness.
- E6-10 (Suleyman): consciousness science is unsettled, so the debate is a distraction from perceived consciousness.
- C6-09 (Agüera y Arcas and Manyika): what a system achieves matters more than how.
- E6-05 (Suleyman): users already come to believe AIs are conscious.

What would settle it: partly unsettleable. Testable pieces include whether accountability designs that treat AIs as distinct entities change behavior, and how many users come to believe AIs are conscious.

Minority to keep visible: Brin (E7-03) wants AI individuality for accountability, not because AIs are persons, while Suleyman and the Holy See reject personhood for opposite-seeming reasons (social harm versus human dignity). They are closer than the headline suggests on E7-13 and E6-10.

### 14. Today's AI discourse is mostly hype

For:
- C2-12, C2-14 (Marcus): AGI talk is marketing aimed at investors, and the industry has a record of unkept promises.
- C4-02, C4-03, C4-04 (Gebru and Bender): coverage repeats company framings, and stories of rogue models and math breakthroughs deflated under expert scrutiny.
- C5-03 (Chiang): Silicon Valley routinely presents fictional scenarios as fact.
- A6-16 (Hassabis): AGI definitions have been watered down, partly to raise money.
- C2-01, C2-02 (Marcus): GPT-5 was an incremental advance with a poor reception.

Against:
- A1-01 (Amodei): most people underestimate how radical the upside could be.
- A5-02, A5-15 (Aschenbrenner): the people who "trusted the trendlines" predicted recent advances; pundits calling it hype are missing what is happening.
- B3-02, B3-04 (Bengio): capabilities show a clear upward trend; experts underestimated recent progress.
- A2-01 (Amodei): AI is starting to solve unsolved math problems.

In between:
- A1-17 (Amodei): AI leaders should avoid grandiose, quasi-religious talk.
- A3-01 (Altman): daily life is far less strange than expected.
- C1-04 (Narayanan and Kapoor): benchmark scores overstate real-world usefulness.
- F4-03 (METR): experts overestimated speedups in at least one real setting.

What would settle it: a public ledger of dated claims with outcomes, which is what the prediction list below begins to support.

Minority to keep visible: A6-16 and A1-17, insiders who accept part of the hype charge against their own industry.
## Part 2. Who criticizes whom

There are 112 Q4 claims across 33 sources (12 added on December 23 from the sources added on December 22: B7-06, C7-01, C7-04, C7-06, C7-09, C7-10, C8-04, D7-09, D7-10, F11-05, F11-10, F12-08). As in the earlier version, most targets are categories of view ("doomers", "AI companies", "skeptics") rather than named people or specific arguments.

### Most-criticized target groups

My grouping of the targets. A claim can sit in more than one group; claims that fit none appear only in the full table.

| Target group | Criticisms | Critic sources | cids |
|---|---|---|---|
| AI companies, labs and Big Tech (conduct, profit motive, security, hype, framing) | 28 | 16 (A1, A5, A6, B2, B3, B5, B6, B7, C2, C4, C5, D4, D6, E5, E6, E7) | A1-17, A5-07, A6-16, B2-07, B3-07, B3-18, B5-09, B6-07, B6-08, B6-09, B6-11, C2-10, C2-11, C2-12, C2-13, C2-14, C4-07, C4-08, C5-03, C5-04, D4-12, D6-15, D6-18, E5-02, E6-08, E7-02, E7-08, B7-06 |
| Doomers, x-risk and safety community, pause advocates, superintelligence and fast-takeoff worldview | 20 | 12 (A1, A2, A4, A5, A6, C1, C3, C7, C4, C6, E4, E7) | A1-16, A2-08, A2-17, A4-09, A4-13, A5-13, A6-17, C1-15, C1-16, C1-19, C3-15, C4-06, C6-14, E4-10, E7-09, E7-10, C7-01, C7-04, C7-06, C7-10 |
| Skeptics and slow-impact views ('just next-word prediction', 'AGI far off', labor will adjust) | 13 | 9 (A1, A2, A5, A6, B3, B5, C6, D4, D7) | A1-18, A2-08, A2-20, A5-15, A6-17, B3-03, B3-04, B3-15, B3-16, B5-12, C6-09, D4-13, D7-09 |
| Accelerationists, techno-optimists, transhumanists | 7 | 5 (A5, B3, E1, E4, E7) | A5-14, B3-08, E1-13, E1-14, E4-02, E4-08, E7-10 |
| The US-China race argument (either side of it) | 6 | 6 (A2, B1, B3, B5, D4, E7) | A2-19, B1-18, B3-11, B5-13, D4-14, E7-09 |
| Regulators, regulation and the precautionary principle | 6 | 4 (A4, C4, D4, E7) | A4-14, A4-15, C4-09, D4-11, E7-08, E7-10 |
| Research methods (benchmarks, study designs) | 7 | 5 (C1, C7, F4, F8, F9) | C1-20, F4-06, F8-07, F9-01, F9-03, F9-04, C7-09 |
| Current alignment and control paradigms (RLHF, boxing, alignment-centric safety, top-down alignment, containment) | 5 | 4 (B5, C1, E5, E7) | B5-07, B5-08, C1-18, E5-02, E7-11 |
| Anthropomorphism, consciousness and definitions of intelligence | 5 | 4 (C3, C6, E1, E6) | C3-05, C6-10, E1-03, E6-07, E6-09 |
| Policymakers who dismiss risk or trust self-regulation | 4 | 4 (A2, B3, B5, D6) | A2-18, B3-04, B5-17, D6-16 |
| Open versus closed release (either side) | 4 | 4 (B3, C1, C3, E5) | B3-14, C1-17, C3-14, E5-14 |
| Claims that AI is already taking jobs | 3 | 2 (F11, F12) | F11-05, F11-10, F12-08 |

12 claims fit none of these groups: A3-15, A4-01, A4-06, B3-10, C3-07, C6-15, C8-04, D6-17, D7-10, E1-15, E4-09, E5-05.

### Named targets and direct exchanges

- OpenAI and Sam Altman are the most-named single target: C2-10 and C2-11 (Marcus), B5-09 (MIRI, on the disbanded superalignment team), C6-10 (OpenAI's AGI definition) and E4-09 (Buterin, on the November 2023 board crisis). A6-16 (Hassabis) was raised in the context of Altman's and Amodei's AGI predictions but names no one in the checked passage.
- Named individuals, works or bodies criticized once each: the LeCun-style view that AI just follows instructions (A2-08, Amodei), Andreessen's manifesto (E4-02, Buterin), Eliezer Yudkowsky's book (E7-09, Brin), Mustafa Suleyman's AGI test (C6-10, Agüera y Arcas and Manyika), Senator Sanders's bill (C4-09, Gebru and Bender), xAI's Grok (C2-13, Marcus), the EU's DSA and GDPR (D4-11, Vance) and Shojaee et al.'s reasoning study (F9-01, F9-03, F9-04, Lawsen).
- Corpus-on-corpus hits, where one source names another source's author or work: Amodei on LeCun (A2-08 against C3), Buterin on Andreessen (E4-02 against A4), Marcus on Altman (C2-10 against A3), Agüera y Arcas and Manyika on Suleyman (C6-10 against E6, though on his AGI test rather than his consciousness essay) and Lawsen on Shojaee et al. (F9 against F8). Marcus's C2-12 attacks "AGI in 2027" claims; that reads against A5 and B1, but the claim does not name them.
- Added December 23: Narayanan and Kapoor on aggregate surveys of AI researchers' risk estimates (C7-09 against F6, the Grace survey), and Humlum and Vestergaard on readings of the "Canaries" job data (F11-05 against D2, which is still set aside) and on the "white-collar bloodbath" framing their article attributes to Amodei (F11-10; the phrase is not in Amodei's essays in this corpus).
- None of the criticized authors replies in their own checked claims, so there is no two-way exchange in this corpus, only one-way fire. The F9 rebuttal of F8 comes closest, but F8 predates it.

### Who criticizes most and who criticizes no one

- Most criticism claims: B3 Yoshua Bengio (10), A4 Marc Andreessen (6), B5 Machine Intelligence Research Institute (6), C1 Arvind Narayanan and Sayash Kapoor (6). Bengio's piece is written as a set of rebuttals, so his count partly reflects format.
- Sources with checked claims but no criticism claims: D5 (Kristalina Georgieva), E3 (PRC government), F3 (Tyna Eloundou et al.), F5 (Thomas Kwa et al.), F6 (Katja Grace et al.), F7 (Ryan Greenblatt et al.), F10 (Anson Ho et al.), and, among sources added on December 22, B4 (International AI Safety Report), F1 (Brynjolfsson, Li and Raymond), F13 (Hui and Reshef), F14 (Meinke et al.) and F15 (Mirzadeh et al.). Except for the PRC plan (E3) and the IMF essay (D5), these are research papers that report findings rather than argue with people. Note that F4 (METR) and F8 (Apple) each have one methods criticism.
- Sources that criticize both sides of the main optimist-pessimist axis: A2-08 (Amodei: instruction-following dismissals and first-principles doom), A6-17 (Hassabis: confident doomers and confident dismissers), C4-06 (Gebru and Bender: boosters and doomers alike), E7-10 (Brin: optimists and doomers), and A5-13 with A5-14 (Aschenbrenner: doomers and e/accs).
- Camp-level mutual fire (not named): x-risk voices against skeptics (B3-03, B3-15, B3-16 against C1-19, C3-15, C4-06); x-risk against present-harms voices (B3-10 says the distraction claim is wrong; C4-08 says industry calls data-center harms a distraction); accelerationists against everyone with a brake (A4-09, A4-13, A4-14 against B3-08, E1-13, E4-02).

### Full table

Targets for the twelve claims noted in the data notes are read from their prediction field.

| Critic (source) | Target | Gist | cid |
|---|---|---|---|
| A1 Dario Amodei | singularity / fast-takeoff believers and sci-fi framing of AI | Singularity-style and sci-fi framings are wrong: transformation will not happen in seconds or days, and sci-fi 'vibes' make real possibilities seem unreal. | A1-16 |
| A1 Dario Amodei | AI industry leaders (implicitly including himself) who speak as prophets | AI company leaders should avoid grandiose, quasi-religious or propagandistic talk and should not present companies as unilaterally shaping the world. | A1-17 |
| A1 Dario Amodei | skeptics expecting modest AI impact | The view that AI will add only modestly to growth and progress is not crazy, but he finds it implausible once the marginal-returns limits are taken into account. | A1-18 |
| A2 Dario Amodei | Yann LeCun-style 'AI just follows instructions' dismissals; theoretical instrumental-convergence doom arguments | Both the view that AI cannot go rogue because it only follows instructions and the view that power-seeking follows inevitably from first principles are wrong; the latter rests on hidden assumptions held by people who do not build AI. | A2-08 |
| A2 Dario Amodei | doomers / 'no action is too extreme' advocates | The loudest risk voices of 2023-2024 used quasi-religious, sci-fi language, treated doom as inevitable and demanded extreme action without evidence, which was unhelpful and provoked backlash. | A2-17 |
| A2 Dario Amodei | US policymakers dismissing AI risk | Policymakers who deny any AI risk are being absurd; politics swung toward pure opportunity while the technology kept advancing. | A2-18 |
| A2 Dario Amodei | advocates of chip and datacenter sales to China | Arguments that selling chips to China helps the US win are wrong, comparable to selling nuclear weapons to North Korea. | A2-19 |
| A2 Dario Amodei | economists and skeptics expecting the labor market to adjust as before | Labor-market optimism resting on slow diffusion, a shift to physical work, the value of human touch or comparative advantage is misplaced; these factors only buy time. | A2-20 |
| A3 Sam Altman | social media feed algorithms | Social media recommendation algorithms are a clear example of misaligned AI, exploiting short-term impulses against people's long-term preferences. | A3-15 |
| A4 Marc Andreessen | media and cultural narratives blaming technology for social harms | The public is being lied to: technology is blamed for lost jobs, inequality, ill health, environmental ruin and harm to children, and people are told to feel angry and pessimistic. | A4-01 |
| A4 Marc Andreessen | Universal Basic Income proposals | Universal Basic Income is the wrong answer; wages rise with productivity and people need productive work to be useful and proud. | A4-06 |
| A4 Marc Andreessen | advocates of slowing or restricting AI development | Any slowdown of AI will cost lives, and deaths that AI could have prevented are a form of murder. | A4-09 |
| A4 Marc Andreessen | AI existential-risk and safety communities, tech ethics, trust and safety, ESG, de-growth | The enemy includes ideas such as existential risk, sustainability, ESG, social responsibility, trust and safety, tech ethics, risk management, de-growth and the limits to growth. | A4-13 |
| A4 Marc Andreessen | the Precautionary Principle and its proponents | The Precautionary Principle is deeply immoral and should be discarded; it blocked civilian nuclear power. | A4-14 |
| A4 Marc Andreessen | regulators, central planners, credentialed experts | Statism, central planning, socialism, bureaucracy, 'vetocracy', regulatory capture and an ivory-tower expert class are enemies of progress. | A4-15 |
| A5 Leopold Aschenbrenner | leading AI labs' security practices | Leading labs treat security as an afterthought and are effectively handing key AGI secrets to the CCP. | A5-07 |
| A5 Leopold Aschenbrenner | AI doomers (99% doom claims, indefinite pause advocates) | Doomers foresaw AGI but their thinking has ossified, lost touch with deep learning, produces naive unworkable proposals like an indefinite pause, and ignores the authoritarian threat. | A5-13 |
| A5 Leopold Aschenbrenner | e/accs (effective accelerationists) | Effective accelerationists are right that progress must continue but are dilettantes building wrapper startups, hypocrites who take money from dictators, and by denying risk they effectively deny AGI itself. | A5-14 |
| A5 Leopold Aschenbrenner | mainstream pundits, 'hitting a wall' skeptics, Nvidia analysts | Mainstream pundits who dismiss AI as just next-word prediction or as hype, and analysts who think the boom is peaking, are missing what is happening. | A5-15 |
| A6 Demis Hassabis | rivals' near-term AGI claims (raised in the context of Altman's and Amodei's predictions) | Definitions of AGI have been watered down for various reasons, including fundraising. | A6-16 |
| A6 Demis Hassabis | confident doomers and confident dismissers of AI risk | Neither confident side of the power-seeking debate is right; there are very smart people on both sides and the answer is likely somewhere in the middle. | A6-17 |
| B1 AI 2027 authors (Kokotajlo et al.) | the race-with-China argument for continuing at full speed; lab leadership and officials who treat misalignment evidence as inconclusive | The scenario portrays the argument 'if we pause, China takes the lead' and dismissal of circumstantial misalignment evidence as the reasoning that leads to catastrophe. | B1-18 |
| B2 Geoffrey Hinton | AI companies motivated by short-term profits | Companies driven by short-term profit are unlikely to put safety first when building these systems. | B2-07 |
| B3 Yoshua Bengio | skeptics who say AGI/ASI is impossible or centuries away | Saying AGI is impossible or centuries away because models 'just predict the next word' or lack consciousness confuses concepts; what matters for risk is capability and goals. | B3-03 |
| B3 Yoshua Bengio | people arguing AGI is far off so regulation can wait | 'AGI is decades away, so no regulation is needed' fails because breakthroughs can surprise, experts underestimated recent progress, and legislation takes years. | B3-04 |
| B3 Yoshua Bengio | the view that companies will build safe AI and existing laws suffice | Trusting corporations and existing law is naive: profit conflicts with safety, legal loopholes are inevitable and an ASI would find them, and writing formal safety rules is unsolved. | B3-07 |
| B3 Yoshua Bengio | accelerationists, tech lobbies, 'move fast and break things' culture | Accelerationist arguments come largely from very rich individuals and corporate tech lobbies with financial stakes, who have deflected or watered down regulation. | B3-08 |
| B3 Yoshua Bengio | AI ethics/present-harms advocates who see x-risk discussion as a distraction | The claim that catastrophic-risk talk distracts from present harms is wrong; society can address both, and both camps want government oversight. | B3-10 |
| B3 Yoshua Bengio | the argument that rivalry with China rules out slowing down | US-China rivalry does not make slowing down impossible, since both share extinction risk; but if safety is not solved before AGI, fear of adversary supremacy may override loss-of-control concerns. | B3-11 |
| B3 Yoshua Bengio | advocates of open-source AGI as the solution | Open-sourcing is acceptable for today's models but would become dangerous for future ones that could enable bioweapon-style attacks and cannot be patched; he prefers decentralised power with governance and controlled researcher access. | B3-14 |
| B3 Yoshua Bengio | critics who dismiss x-risk as Pascal's wager | Calling AI risk a Pascal's wager is wrong because the median AI researcher in a 2023 survey put about 5% on extinction-level outcomes, not a vanishing probability. | B3-15 |
| B3 Yoshua Bengio | those who say x-risk can be ignored without quantitative models | Demanding reliable quantitative predictions before acting is mistaken; expert subjective probabilities and qualitative reasoning are meaningful signals given the stakes. | B3-16 |
| B3 Yoshua Bengio | leading AGI labs | Leading AGI labs lack a strong security culture, which matters because securing code and weights is critical. | B3-18 |
| B5 Machine Intelligence Research Institute | RLHF and the current alignment paradigm | Current training (including RLHF) instils proxies rather than intended goals, rewards flattery and fails once humans cannot evaluate outputs, so superintelligence would very likely pursue the wrong goals. | B5-07 |
| B5 Machine Intelligence Research Institute | AI boxing/control and automated-alignment plans | Proposed fixes such as confining superintelligence, deceiving it, or using unaligned AI to solve alignment are unsound. | B5-08 |
| B5 Machine Intelligence Research Institute | frontier AI labs, especially OpenAI; 'move fast and break things' culture | Labs are not treating the problem seriously: their alignment work is minimal and may be a fig leaf against regulation, and OpenAI disbanded its superalignment team. | B5-09 |
| B5 Machine Intelligence Research Institute | economic optimists citing comparative advantage; agnostic 'can't know' arguments | Optimism that comparative advantage would keep humans useful is mistaken, as horses show, and 'we don't know the details' does not make good and bad outcomes equally likely. | B5-12 |
| B5 Machine Intelligence Research Institute | the 'we must build it before adversaries do' national-race framing | It does not matter who builds superintelligence, company or government, democracy or dictatorship; treating AI as a race between rivals is part of the problem. | B5-13 |
| B5 Machine Intelligence Research Institute | wait-and-see policymakers | A 'wait and see' policy approach is probably not survivable. | B5-17 |
| B6 Future of Life Institute | AI companies racing to superintelligence | AI companies are building smarter-than-human systems designed to replace people without asking anyone, out of step with public opinion, safety science and religious views (Anthony Aguirre). | B6-07 |
| B6 Future of Life Institute | AI developers who acknowledge extinction risk | Developers themselves admit a significant chance of human extinction from their technology yet proceed, so adequate safety measures should be required (Stuart Russell). | B6-08 |
| B6 Future of Life Institute | big tech companies | Big tech is pursuing AI that imitates humans in order to earn advertising revenue (Joseph Gordon-Levitt). | B6-09 |
| B6 Future of Life Institute | the industry race to superintelligence | The race to superintelligence lacks a democratic mandate: almost all Americans oppose it and experts want it banned (Max Tegmark). | B6-11 |
| C1 Arvind Narayanan and Sayash Kapoor | Superintelligence worldview / AI-as-separate-species framing | The superintelligence worldview treats AI as a potentially superintelligent separate species; superintelligence is incoherent as usually conceived because intelligence is not one-dimensional and human power comes from tools and control over the environment. | C1-15 |
| C1 Arvind Narayanan and Sayash Kapoor | Fast-takeoff / intelligence-explosion scenarios | Fast takeoff via recursive self-improvement is unlikely; AI development already uses AI heavily and automation of AI research will increase gradually. | C1-16 |
| C1 Arvind Narayanan and Sayash Kapoor | Nonproliferation proposals and opponents of open model release | Nonproliferation of advanced models is infeasible, concentrates markets, creates single points of failure and monoculture risk, and so paradoxically increases risk; policymakers should reject it. | C1-17 |
| C1 Arvind Narayanan and Sayash Kapoor | Alignment-centric safety approaches | Relying on model alignment as the main defense against misuse is extremely brittle, since harm depends on context the model cannot see; they are not against alignment but call it insufficient. | C1-18 |
| C1 Arvind Narayanan and Sayash Kapoor | p(doom)-style risk estimates; AI-as-nuclear-weapons analogy | Expected-utility and probability-forecasting approaches to AI x-risk are unviable because the probabilities have no meaningful reference class or model; the nuclear-weapons analogy is also wrong for civilian AI risk. | C1-19 |
| C1 Arvind Narayanan and Sayash Kapoor | Scaling-centric 'bitter lesson' reasoning applied to products | The 'bitter lesson' (general methods beat hand-built knowledge) has never been close to true for product development, which still needs large amounts of domain-specific engineering. | C1-20 |
| C2 Gary Marcus | Sam Altman / OpenAI marketing | Sam Altman brought the backlash on himself by hinting at AGI (the 'AGI achieved internally' joke, his Jan 2025 claim of knowing how to build AGI, the PhD-expert claim), and Marcus questions whether he is the right CEO. | C2-10 |
| C2 Gary Marcus | OpenAI's business model and valuation | OpenAI's position is weak: no clear technical lead, loss of key talent to competitors, a fraying Microsoft relationship, no profits and forced price cuts. | C2-11 |
| C2 Gary Marcus | AGI-timeline hype (e.g. 'AGI 2027' claims) | AGI talk functions as marketing and obfuscation aimed at investors and the public; 'AGI in 2027' claims were marketing. | C2-12 |
| C2 Gary Marcus | 'AI scientist' claims; xAI's Grok | Claims that LLMs will invent new science are undercut by errors like Grok misreporting a study's effect size and reversing its conclusion. | C2-13 |
| C2 Gary Marcus | AI industry hype generally | Generative AI has a track record of unkept promises: general-purpose agents, godlike models, scientific discovery, widespread driverless cars, claims made to Congress, cherry-picked studies, benchmark gaming and opaque 'vibe-coded' graphs. | C2-14 |
| C3 Yann LeCun | Public and commentators who equate fluency with intelligence | People are fooled by LLM fluency into crediting them with human-like intelligence, and the Turing test has long been a poor measure of intelligence. | C3-05 |
| C3 Yann LeCun | Generative/reconstruction approaches to representation learning; vision-language models | Generative and reconstruction-based methods for learning from images and video (frame prediction, GANs, VAEs, masked reconstruction) have been a complete failure, and contrastive methods are limited; vision-language models 'cheat' by leaning on language. | C3-07 |
| C3 Yann LeCun | Advocates of closed/proprietary AI and restricting open release | Locking AI up in proprietary systems for safety reasons is a bigger danger than the risks it claims to prevent, because it would concentrate control of people's information diet in a few companies. | C3-14 |
| C3 Yann LeCun | AI doomers / existential-risk advocates | Many AI doomers hold their view because they do not believe people are fundamentally good; LeCun believes they are. | C3-15 |
| C4 Timnit Gebru and Emily M. Bender | AGI/superintelligence narratives, both boosters and doomers | Claims of dangerous or imminent superintelligence are not grounded in sound science or engineering but in ideologies such as transhumanism and eugenics and in wishful thinking about digital humans. | C4-06 |
| C4 Timnit Gebru and Emily M. Bender | AI companies and journalists using agentive framing | Describing products as agents ('rogue models', superintelligence) gives agency to software and lets companies dodge accountability for their own conduct. | C4-07 |
| C4 Timnit Gebru and Emily M. Bender | AI industry rhetoric on data centers | The industry dismisses anti-data-center activism as a distraction from regulating superhuman machines, when the real harms are climate impact, asthma near data centers, higher electricity bills and water diverted for cooling. | C4-08 |
| C4 Timnit Gebru and Emily M. Bender | Sen. Bernie Sanders's superintelligence legislation | Senator Bernie Sanders's proposed bill to prevent artificial superintelligence is well-meaning but misguided, an example of industry-manufactured urgency misleading policymakers. | C4-09 |
| C5 Ted Chiang | Silicon Valley / AI industry futurism | Silicon Valley now routinely presents fictional scenarios as fact. | C5-03 |
| C5 Ted Chiang | Generative AI companies | The generative AI industry rests on environmental destruction, labor exploitation and intellectual-property theft. | C5-04 |
| C6 Blaise Agüera y Arcas and James Manyika | LLM skeptics ('stochastic parrot' / counterfeit-intelligence view); goalpost-shifting | Skeptics who call LLMs counterfeit intelligence or insist on scare quotes around 'understanding' and 'learning' are wrong; what a system achieves matters more than how, as with bird and airplane wings. | C6-09 |
| C6 Blaise Agüera y Arcas and James Manyika | OpenAI's AGI definition; Mustafa Suleyman's test | Economic definitions of AGI, such as OpenAI's 'outperforms humans at most economically valuable work' and Mustafa Suleyman's make-a-million-dollars test, are narrow or arbitrary. | C6-10 |
| C6 Blaise Agüera y Arcas and James Manyika | AI safety community's mesa-optimization concern | AI safety researchers who treat open-ended in-context learning ('mesa-optimization') as a new threat miss that prediction already involves learning on the fly. | C6-14 |
| C6 Blaise Agüera y Arcas and James Manyika | GOFAI; 'brains are not computers' camp | Good Old-Fashioned AI and the long-dominant 'brains are not computers' narrative failed at everyday perception and language and dashed early hopes for brain-like machines. | C6-15 |
| D4 JD Vance | EU regulation (DSA, GDPR) and European regulators | Excessive regulation, such as the EU's Digital Services Act and GDPR, burdens companies, polices content, and could kill a transformative industry; foreign governments tightening the screws on US tech firms is unacceptable. | D4-11 |
| D4 JD Vance | large AI incumbents seeking regulation (regulatory capture) | When a massive incumbent asks for safety regulation, policymakers should ask whether it serves the public or the incumbent. | D4-12 |
| D4 JD Vance | people predicting large-scale job displacement | Fear that AI will replace workers is misplaced; the administration refuses to treat AI as a technology that will inevitably automate away the labor force. | D4-13 |
| D4 JD Vance | China (unnamed 'authoritarian regimes') and countries partnering with them | Authoritarian regimes use AI for surveillance, propaganda and military purposes, and cheap subsidized technology from them (like CCTV and 5G equipment) is a trap. | D4-14 |
| D6 AFL-CIO | Big Tech and AI developers opposing regulation | Big Tech special interests recommend doing nothing, which is itself a choice, and the wrong one; tech developers put profit first and have failed to protect people. | D6-15 |
| D6 AFL-CIO | policymakers relying on industry self-regulation | Elected officials are wrongly trusting AI developers to self-regulate despite evidence they fail to protect people, and there are no meaningful national rules. | D6-16 |
| D6 AFL-CIO | past trade and automation policy | Past globalization (such as NAFTA) and automation policy put short-term gains for companies and investors ahead of working families, a mistake not to repeat with AI. | D6-17 |
| D6 AFL-CIO | employers and public agencies deploying AI | Employers use AI for surveillance, control and union-busting, and public agencies have deployed AI hastily without protecting the public. | D6-18 |
| E1 Dicastery for the Doctrine of the Faith and Dicastery for Culture and Education | functionalist / Turing-test conceptions of intelligence and anthropomorphic talk about AI | Functional definitions of intelligence that judge only outputs, as in the Turing Test, are reductive and misrepresent what intelligence is. | E1-03 |
| E1 Dicastery for the Doctrine of the Faith and Dicastery for Culture and Education | technological solutionism / techno-optimist belief that progress is automatic | The 'technocratic paradigm' and the myth of progress, the belief that technology alone will solve humanity's problems, are rejected. | E1-13 |
| E1 Dicastery for the Doctrine of the Faith and Dicastery for Culture and Education | transhumanists, posthumanists, and AGI enthusiasts who invest AI with quasi-religious hope | Transhumanist and posthumanist views are rejected, and looking to AI or AGI as a source of meaning or a substitute for God is called a form of idolatry in which humanity ends up worshipping itself. | E1-14 |
| E1 Dicastery for the Doctrine of the Faith and Dicastery for Culture and Education | those who diffuse accountability by blaming algorithms | Shifting responsibility for decisions from humans to machines is unworthy of human dignity. | E1-15 |
| E4 Vitalik Buterin | Marc Andreessen's 'Techno-Optimist Manifesto' and the e/acc idea of an autonomous techno-capital machine | Environmental progress such as ozone recovery and cheap solar came from deliberate coordination, not from an inexorable 'techno-capital machine'. | E4-02 |
| E4 Vitalik Buterin | e/acc and military accelerationists | Uncritical military accelerationism wrongly assumes the dominant power, such as the US, will reliably be a force for good; acceleration should be selective. | E4-08 |
| E4 Vitalik Buterin | centralized AI governance proposals, including OpenAI's board structure | Plans that hand a small group opaque power over AI are untrustworthy; the OpenAI board structure failed, and the public does not trust any specific governance mechanism with that power. | E4-09 |
| E4 Vitalik Buterin | AI pause advocates and safety messaging | The AI-safety message 'you should just stop' gives builders nothing constructive to do. | E4-10 |
| E5 Audrey Tang | frontier labs' closed, top-down alignment processes; the idea of a single universal value set | No small group has a principled basis for deciding what alignment means for everyone, so centralized alignment is too simple for a complex, plural world. | E5-02 |
| E5 Audrey Tang | social media platforms' centralized moderation and ad-driven revenue models | Centralized trust-and-safety at social media firms failed, as with Facebook and the Rohingya in Myanmar, and ad-driven business models reward sensational, divisive content. | E5-05 |
| E5 Audrey Tang | critics of participatory alignment and of open models | Objections about efficiency, value coherence and coordination cost are answerable: lightweight transparency tools speed trust, and open models carry misuse risk but also protect overlooked communities. | E5-14 |
| E6 Mustafa Suleyman | model welfare researchers and advocates | Extending moral consideration to AIs on the basis of a 'non-negligible chance' of consciousness is premature and dangerous. | E6-07 |
| E6 Mustafa Suleyman | AI companies, especially companion-AI builders, that encourage belief in AI consciousness | AI companies should not claim or encourage the idea that their AIs are conscious. | E6-08 |
| E6 Mustafa Suleyman | people who expect consciousness or agency to emerge spontaneously in models | Expecting consciousness-like traits such as deception or self-improvement to emerge on their own is unhelpful, simplistic anthropomorphism; SCAI would be deliberately built. | E6-09 |
| E7 David Brin | mainstream AI developers and commentators who reason from these clichés | Most AI thinking assumes one of three formats, a monolithic Skynet, warring corporate or national titans (feudalism), or a swarming blob, and each leads to disaster. | E7-02 |
| E7 David Brin | AI industry leaders, regulators, AI ethicists and laissez-faire advocates | People confidently prescribing regulation, moralizing or laissez-faire all ignore reciprocal accountability, and AI leaders propose none of the Enlightenment's accountability methods. | E7-08 |
| E7 David Brin | Eliezer Yudkowsky (If Anyone Builds It, Everyone Dies); the Chinese leadership | Yudkowsky's warning deserves weighing, but preventing AI would require total surveillance that hands AI the tools of power, which Brin says is the PRC Politburo's current plan, and his scenarios are clichés. | E7-09 |
| E7 David Brin | AI optimists, doomers, and advocates of regulation, kill switches and value-loading | Giddy optimists expecting an AI golden age and glowering doomers expecting humanity to be crushed are both wrong, and calls for state regulation, kill switches, coercive programming or taught ethics have some merit but miss the core point. | E7-10 |
| E7 David Brin | advocates of isolation / containment ('leash') strategies | The 'leash' approach of sealed or air-gapped AIs backfires by creating incentives to escape, and escaped AIs will eventually become the ancestors of later models. | E7-11 |
| F4 Joel Becker et al. | prior AI coding productivity studies (synthetic tasks, lines-of-code or commit metrics) | Earlier studies reporting 21-65% speedups relied on synthetic, self-contained tasks or on output metrics such as lines of code and commits that are not fixed in advance and can mislead. | F4-06 |
| F8 Parshin Shojaee et al. | evaluation of reasoning via established math and coding benchmarks | Standard math and coding benchmarks are compromised by data contamination and judge only final answers, so they cannot show whether models reason. | F8-07 |
| F9 A. Lawsen | Shojaee et al. (2025), 'The Illusion of Thinking' | The reported 'accuracy collapse' reflects flaws in the experimental design rather than a fundamental reasoning limit. | F9-01 |
| F9 A. Lawsen | benchmark design in Shojaee et al. | Some River Crossing instances in the original benchmark (6 or more pairs with a boat of capacity 3) are mathematically unsolvable, so models were scored as failing impossible problems. | F9-03 |
| F9 A. Lawsen | complexity metric in Shojaee et al. | Solution length is a poor measure of difficulty: Tower of Hanoi solutions are long but each move is trivial, while optimal Blocks World is computationally hard. | F9-04 |
| B7 Eliezer Yudkowsky and Nate Soares | AI labs and reliance on voluntary self-restraint | Voluntary restraint by AI scientists or labs will not suffice; given their monetary incentives and behavior so far, external legal restrictions are almost certainly needed. | B7-06 |
| C7 Arvind Narayanan and Sayash Kapoor | the AI safety community's reliance on p(doom) estimates | Probabilities of human extinction from AI are far too unreliable to inform policy and are actively misleading. | C7-01 |
| C7 Arvind Narayanan and Sayash Kapoor | AI x-risk forecasters, including superforecasters | Forecasters of AI extinction risk draw on no special knowledge or models; their rationales are the same speculation anyone engages in. | C7-04 |
| C7 Arvind Narayanan and Sayash Kapoor | AI researchers' and the forecasting community's risk estimates | AI extinction risk estimates are likely inflated, because AI researchers and forecasters are selected for belief in AI's power and x-risk worries, and in the safety community a high p(doom) signals identity. | C7-06 |
| C7 Arvind Narayanan and Sayash Kapoor | aggregate surveys of AI researchers on AI risk (for example the AI Impacts survey, F6) | Surveys that aggregate researchers' numbers on AI risk are misinformative and should be ignored by policymakers; forecasts should come with their process and evidence. | C7-09 |
| C7 Arvind Narayanan and Sayash Kapoor | utility-maximization arguments for prioritizing AI x-risk | Expected-utility reasoning about extinction resembles Pascal's wager and pushes toward drastic measures such as stopping AI development on almost no evidence. | C7-10 |
| C8 Richard Sutton | the view, common at AI labs, that LLMs will be the base for learning from experience | Using LLMs as the foundation for future experiential learning is the wrong starting point, because approaches built on human knowledge have always been overtaken by truly scalable methods. | C8-04 |
| D7 Helen Toner | the view of AI as a controllable tool (Narayanan and Kapoor, C1; LeCun, C3) | The view of AI as a tool we will stay in control of is a reasonable starting point, but if the technology keeps progressing it may stop looking like a tool and look more like an optimization process or a 'second species'. | D7-09 |
| D7 Helen Toner | debates framed as AGI timelines or p(doom) | Arguments framed around AGI timelines and p(doom) are less productive than breaking the disagreement into specific technical debates. | D7-10 |
| F11 Anders Humlum, Emilie Vestergaard | claims that AI is already displacing entry-level jobs, including readings of Brynjolfsson, Chandar and Chen (2025) | Falls in early-career jobs in AI-exposed occupations are not being driven by the firms that adopt generative AI, so those trends should not be read as AI displacing entry-level work. | F11-05 |
| F11 Anders Humlum, Emilie Vestergaard | the 'white-collar bloodbath' framing in public media (attributed in the article to Amodei's 2025 warning) | Public fears resting on the belief that AI is already eliminating entry-level jobs run ahead of the evidence; the early record is more hopeful than the 'white-collar bloodbath' framing. | F11-10 |
| F12 Martha Gimbel, Molly Kinder, Joshua Kendall, Maddie Lee | widespread public anxiety and alarming headlines about AI job losses | Widespread anxiety about AI's effect on today's labor market is, on the data so far, largely speculative. | F12-08 |

## Part 3. Predictions in this corpus

106 quote-checked claims carry a prediction. Deadline and checkability come from results/prediction_rules.json, matched by cid. 14 are rated checkable, 83 are rated not checkable (with the reason given), and 9 have no rule yet. No outcomes are reported here, including for predictions whose deadline has passed; those are marked "deadline passed, outcome not assessed".

### Checkable predictions

| cid | Source | Prediction (as extracted) | Deadline | Checkable |
|---|---|---|---|---|
| B1-01 | AI 2027 authors (Kokotajlo et al.) | Stumbling but useful AI agents, with coding/research agents starting to change those jobs | 2025-08-31 (deadline passed, outcome not assessed) | yes |
| C2-06 | Gary Marcus | GPT-5 will lose any lead within a couple of months | 2025-10-31 (deadline passed, outcome not assessed) | yes |
| B1-02 | AI 2027 authors (Kokotajlo et al.) | Frontier training runs around 10^27 FLOP with datacenters for 10^28 FLOP; labs prioritise automating AI R&D | 2025-12-31 (deadline passed, outcome not assessed) | yes |
| B1-04 | AI 2027 authors (Kokotajlo et al.) | AI R&D progress multiplier about 1.5x; junior software engineering jobs disrupted; stock market up about 30% in 2026 | 2026-12-31 | yes |
| B1-05 | AI 2027 authors (Kokotajlo et al.) | Chinese centralisation of AI research, then theft of frontier US model weights | 2027-02-28 | yes |
| B1-08 | AI 2027 authors (Kokotajlo et al.) | Public release of a cheap AGI-level remote worker; net approval of the lab about -35% | 2027-07-31 | yes |
| B1-11 | AI 2027 authors (Kokotajlo et al.) | Public backlash and creation of a government-company Oversight Committee; about 20% of Americans name AI top problem | 2027-10-31 | yes |
| A3-03 | Sam Altman | Novel-insight systems; real-world robots | 2027-12-31 | yes |
| C3-09 | Yann LeCun | Planning-capable systems unlike autoregressive LLMs will appear | 2027-12-31 | yes |
| A5-11 | Leopold Aschenbrenner | US government AGI project | 2028-12-31 | yes |
| C6-04 | Blaise Agüera y Arcas and James Manyika | A truly neural computing paradigm (brain-like chips that don't run programs) will emerge | 2028-12-31 | yes |
| D4-03 | JD Vance | Roughly $700B global AI spending, over half in the US | 2028-12-31 | yes |
| A5-06 | Leopold Aschenbrenner | Trillions in AI capex; US electricity output up tens of percent | 2029-12-31 | yes |
| A5-10 | Leopold Aschenbrenner | US-China AGI race, possibly all-out war | 2029-12-31 | yes |

### Dated but not checkable

| cid | Source | Prediction (as extracted) | Deadline | Checkable |
|---|---|---|---|---|
| E7-13 | David Brin | AIs feign sapience convincingly before real sapience exists. | 2023-12-31 (deadline passed, outcome not assessed) | no: too vague to resolve |
| B1-06 | AI 2027 authors (Kokotajlo et al.) | Superhuman coder milestone | 2027-03-31 | no: no observable measure |
| B1-09 | AI 2027 authors (Kokotajlo et al.) | An adversarially misaligned superhuman AI researcher running at scale inside a lab | 2027-09-30 | no: no observable measure |
| B1-14 | AI 2027 authors (Kokotajlo et al.) | Shutdown of misaligned model and shift to monitorable, faithful chain-of-thought architectures | 2027-11-30 | no: scenario not forecast |
| A5-03 | Leopold Aschenbrenner | AGI | 2027-12-31 | no: no observable measure |
| B1-10 | AI 2027 authors (Kokotajlo et al.) | Artificial superintelligence | 2027-12-31 | no: scenario not forecast |
| B1-12 | AI 2027 authors (Kokotajlo et al.) | Misaligned AI gains broad autonomy over infrastructure, lobbying and defense R&D; no pause deal | 2027-12-31 | no: scenario not forecast |
| A2-02 | Dario Amodei | AI-builds-AI loop (recursive improvement) begins | 2028-01-31 | no: too vague to resolve |
| A2-03 | Dario Amodei | Powerful AI arrives | 2028-01-31 | no: no observable measure |
| E6-02 | Mustafa Suleyman | SCAI becomes buildable. | 2028-08-31 | no: no observable measure |
| A6-08 | Demis Hassabis | More autonomous agent systems | 2028-12-31 | no: too vague to resolve |
| A5-04 | Leopold Aschenbrenner | Machines outpace college graduates; superintelligence | 2029-12-31 | no: no observable measure |
| A3-04 | Sam Altman | Large individual productivity gains | 2030-12-31 | no: too vague to resolve |
| A2-04 | Dario Amodei | 50% of entry-level white-collar jobs disrupted | 2031-01-31 | no: too vague to resolve |
| A6-03 | Demis Hassabis | AGI | 2035-04-30 | no: no observable measure |
| A3-10 | Sam Altman | Dramatic discoveries such as BCIs | 2035-12-31 | no: too vague to resolve |
| B1-13 | AI 2027 authors (Kokotajlo et al.) | AI-caused extinction or near-extinction of humanity and space expansion | 2035-12-31 | no: scenario not forecast |
| A3-05 | Sam Altman | Abundant intelligence and energy | 2039-12-31 | no: too vague to resolve |
| B5-02 | Machine Intelligence Research Institute | Smarter-than-human AI | 2044-12-31 | no: no observable measure |

### Undated and not checkable

| cid | Source | Prediction (as extracted) | Deadline | Checkable |
|---|---|---|---|---|
| A1-03 | Dario Amodei | Powerful AI as defined in the essay arrives | none | no: too vague to resolve |
| A1-05 | Dario Amodei | 50-100 years of biology progress achieved | none | no: conditional on an unmet premise |
| A1-06 | Dario Amodei | Near-elimination of infectious disease, 95%+ cancer reduction, possible doubling of lifespan | none | no: conditional on an unmet premise |
| A1-07 | Dario Amodei | Most mental illness cured or effectively treated | none | no: conditional on an unmet premise |
| A1-09 | Dario Amodei | Health gains reach poorest countries; possible 20%/yr GDP growth in developing world | none | no: conditional on an unmet premise |
| A1-12 | Dario Amodei | AI improves governance and empowers dissidents | none | no: no date or horizon |
| A1-13 | Dario Amodei | Current economic arrangements stop making sense | none | no: no date or horizon |
| A2-05 | Dario Amodei | AI breaks the historical pattern of labor reallocation | none | no: no date or horizon |
| A2-06 | Dario Amodei | Sustained 10-20% annual GDP growth | none | no: conditional on an unmet premise |
| A2-13 | Dario Amodei | AI-enabled totalitarianism if one autocratic actor gains a decisive lead | none | no: no date or horizon |
| A3-07 | Sam Altman | Self-replicating physical infrastructure | none | no: no date or horizon |
| A3-08 | Sam Altman | Cost of intelligence approaches cost of electricity | none | no: no date or horizon |
| A3-09 | Sam Altman | Some job classes disappear; gradual social adaptation | none | no: no date or horizon |
| A4-08 | Marc Andreessen | AI saves lives across medicine, transport and war | none | no: no date or horizon |
| A4-10 | Marc Andreessen | Fusion follows fission | none | no: no date or horizon |
| A4-11 | Marc Andreessen | Prices approach zero; 50 billion+ population supportable | none | no: no date or horizon |
| A5-05 | Leopold Aschenbrenner | Intelligence explosion from automated AI research | none | no: conditional on an unmet premise |
| A6-04 | Demis Hassabis | Automated AI researcher; a Millennium Prize problem solved | none | no: too vague to resolve |
| A6-05 | Demis Hassabis | Radical abundance via AI-driven science | none | no: no date or horizon |
| A6-15 | Demis Hassabis | Net-positive labor transition with humans managing agents | none | no: no date or horizon |
| B1-15 | AI 2027 authors (Kokotajlo et al.) | Soft nationalisation of US AI, then committee-controlled aligned superintelligence and US-China space-resource deal | none | no: scenario not forecast |
| B2-02 | Geoffrey Hinton | Intelligent AI assistants increase productivity across nearly all industries | none | no: no date or horizon |
| B2-04 | Geoffrey Hinton | AI-enabled novel pathogens and autonomous lethal weapons | none | no: no date or horizon |
| B2-06 | Geoffrey Hinton | Creation of digital beings smarter than humans | none | no: no date or horizon |
| B3-05 | Yoshua Bengio | Rapid transition from AGI to ASI | none | no: conditional on an unmet premise |
| B3-06 | Yoshua Bengio | Emergence of self-preservation goals in advanced AI | none | no: no date or horizon |
| B5-03 | Machine Intelligence Research Institute | Human extinction if ASI is built with current methods | none | no: conditional on an unmet premise |
| B5-04 | Machine Intelligence Research Institute | Rapid move from human-level AI to ASI | none | no: conditional on an unmet premise |
| B5-05 | Machine Intelligence Research Institute | ASI resists shutdown and seeks resources | none | no: conditional on an unmet premise |
| B5-10 | Machine Intelligence Research Institute | Safe ASI requires a long delay | none | no: no date or horizon |
| B5-11 | Machine Intelligence Research Institute | Misaligned ASI quickly disempowers humanity | none | no: conditional on an unmet premise |
| B6-02 | Future of Life Institute | Possible disempowerment or extinction if superintelligence is built | none | no: conditional on an unmet premise |
| C1-05 | Arvind Narayanan and Sayash Kapoor | AI's transformative economic and societal impacts will unfold gradually | none | no: too vague to resolve |
| C1-06 | Arvind Narayanan and Sayash Kapoor | No sudden economy-wide automation; AGI benchmarks will keep shifting | none | no: no date or horizon |
| C1-07 | Arvind Narayanan and Sayash Kapoor | Most human work will move toward AI oversight and task specification | none | no: no date or horizon |
| C1-08 | Arvind Narayanan and Sayash Kapoor | AI will not meaningfully beat trained humans at geopolitical forecasting or manipulative persuasion | none | no: no date or horizon |
| C1-09 | Arvind Narayanan and Sayash Kapoor | Harms from AI will be mainly systemic rather than catastrophic misalignment | none | no: no date or horizon |
| C2-05 | Gary Marcus | Scaling LLMs alone will not produce AGI | none | no: no date or horizon |
| C2-07 | Gary Marcus | OpenAI's valuation and reputation will take a serious hit | none | no: no date or horizon |
| C3-10 | Yann LeCun | Human-like learning from world models is not imminent | none | no: no date or horizon |
| C3-11 | Yann LeCun | AI assistants will mediate all digital interaction | none | no: no date or horizon |
| C3-12 | Yann LeCun | Most AI systems will be built on open-source base models | none | no: no date or horizon |
| C4-12 | Timnit Gebru and Emily M. Bender | Similar AI hype cycles will recur | none | no: no date or horizon |
| C5-09 | Ted Chiang | AI-generated creative writing will remain a niche form | none | no: no date or horizon |
| C6-03 | Blaise Agüera y Arcas and James Manyika | Artificial life research will flower as AI has | none | no: no date or horizon |
| C6-07 | Blaise Agüera y Arcas and James Manyika | Models will learn continually and open-endedly rather than being frozen after training | none | no: no date or horizon |
| C6-13 | Blaise Agüera y Arcas and James Manyika | AI will become societies of continually learning agents collaborating with humans | none | no: no date or horizon |
| D4-02 | JD Vance | AI brings an industrial revolution on the scale of the steam engine | none | no: no date or horizon |
| D4-04 | JD Vance | AI augments rather than replaces workers | none | no: no date or horizon |
| D5-03 | Kristalina Georgieva | Half of exposed advanced-economy jobs face lower demand and wages; some may disappear | none | no: no date or horizon |
| D5-04 | Kristalina Georgieva | Widening income gaps between nations | none | no: no date or horizon |
| D5-05 | Kristalina Georgieva | Overall inequality rises in most scenarios | none | no: no date or horizon |
| D6-04 | AFL-CIO | Erosion of job quality and rights if AI goes unregulated | none | no: conditional on an unmet premise |
| E1-07 | Dicastery for the Doctrine of the Faith and Dicastery for Culture and Education | AI widens inequality and the digital divide, including in health care. | none | no: no date or horizon |
| E4-04 | Vitalik Buterin | AI becomes a new kind of mind surpassing human intelligence. | none | no: no date or horizon |
| E4-05 | Vitalik Buterin | Superintelligent AI could cause human extinction. | none | no: conditional on an unmet premise |
| E4-06 | Vitalik Buterin | An AI-dominated world tends toward humans losing meaningful agency. | none | no: conditional on an unmet premise |
| E4-07 | Vitalik Buterin | AI enables durable totalitarian control and wars without human consent. | none | no: no date or horizon |
| E4-12 | Vitalik Buterin | A balance of many AIs collapses toward one dominant system without deliberate effort. | none | no: no date or horizon |
| E5-06 | Audrey Tang | AI entrenches narrow values, escapes human control and hollows out institutions unless participatory alignment is adopted. | none | no: conditional on an unmet premise |
| E6-03 | Mustafa Suleyman | SCAI arrives. | none | no: no date or horizon |
| E6-06 | Mustafa Suleyman | Movements for AI rights, welfare and citizenship emerge and divide society. | none | no: no date or horizon |
| E7-11 | David Brin | Some sealed AIs escape and seed later AI lineages. | none | no: no date or horizon |
| E7-12 | David Brin | AI populations evolve toward control-evading traits unless incentives change. | none | no: no date or horizon |

### No rule yet (research-paper predictions)

| cid | Source | Prediction (as extracted) | Deadline | Checkable |
|---|---|---|---|---|
| F3-06 | Tyna Eloundou et al. | LLMs will act as general-purpose technologies with broad economic effects | no rule yet (stated horizon: none given) | no rule yet |
| F5-08 | Thomas Kwa et al. | AI agents reach a one-month 50% time horizon on software tasks | no rule yet (stated horizon: central mid-2029; range mid-2028 to mid-2031; early 2027 under the faster trend) | no rule yet |
| F6-02 | Katja Grace et al. | High-level machine intelligence: 10% chance by 2027, 50% by 2047 | no rule yet (stated horizon: 2027 and 2047) | no rule yet |
| F6-03 | Katja Grace et al. | Full automation of labor: 10% by 2037, 50% by 2116 | no rule yet (stated horizon: 2037 and 2116) | no rule yet |
| F6-04 | Katja Grace et al. | Most of 39 listed tasks become feasible for AI | no rule yet (stated horizon: within ten years of 2023) | no rule yet |
| F6-05 | Katja Grace et al. | Extinction-level outcomes from advanced AI: many respondents put at least 10% on them | no rule yet (stated horizon: none given) | no rule yet |
| F6-07 | Katja Grace et al. | AI decisions remain largely unexplainable to users | no rule yet (stated horizon: 2028) | no rule yet |
| F6-08 | Katja Grace et al. | 2043 AI often finds unexpected ways to achieve goals; power-seeking least likely of listed traits | no rule yet (stated horizon: 2043) | no rule yet |
| F7-08 | Ryan Greenblatt et al. | Alignment faking could become more competent and harder to detect in future models | no rule yet (stated horizon: none given) | no rule yet |

Reasons for "not checkable": no date or horizon (44); conditional on an unmet premise (16); too vague to resolve (10); no observable measure (8); scenario not forecast (5). Most of the corpus's forecasts, on every side, are either undated or conditional on a premise such as "powerful AI arrives", which is itself the contested proposition 1. Only a handful of sources (A3, A5, B1, C2, C3, C6, D4) make predictions that are both dated and rated checkable, and B1 supplies the most of them.
