# Load-bearing assumptions

This report uses only quote-checked claims: every claim id (cid) cited below has the gate `counted` in provenance/claim_status.json, which marks the 553 claims from 45 sources whose supporting passage was confirmed on the source page. This version was rebuilt on December 23, 2026 to draw on the eleven sources that entered the counts on December 22 (B4, B7, C7, C8, D7, F1 and F11 to F15). Claims that failed or could not get that check are set aside and are not used or described here. Five sources (D1, D2, D3, E2, F2) have no checked claims at all, so they play no part, and silence from a source below means only that no checked claim of theirs bears on the point, not that the author never addressed it. The job here is not to summarize what the sources argue but to dig out what they take for granted.

How to read the ratings:

- **Well defended**: the corpus offers data or worked argument that someone holding the opposite view would have to engage with.
- **Asserted with some evidence**: some data or argument exists, but it is thin, contested inside the corpus, or comes mainly from interested parties.
- **Merely assumed**: conclusions depend on it, but nobody in the corpus argues for it.

"Relies on" means the source's stated conclusions need the assumption to be true. "Challenges" means the source rejects or weakens it; partial challenges are marked.

---

## Part 1. Fifteen load-bearing assumptions

### 1. Enough intelligence quickly overwhelms physical and institutional limits

**The assumption:** Once there is enough machine intelligence, the other constraints (lab work, energy, regulation, organizations, building things) give way fast. This is the engine of both the abundance story and the catastrophe story.

**Relies on it:** A3-05 (intelligence and energy abundant in the 2030s, "almost anything becomes possible"), A3-07 (robots building robots), A4-08, A4-11 (prices of most goods toward zero), A6-05 (cure maybe all diseases, nearly free energy), A1-05 and A1-06 (50 to 100 years of biology in 5 to 10), A1-09, A5-05, A5-10, B3-05 (AGI to superintelligence in months), B5-04, B5-11 (a misaligned superintelligence could make Earth uninhabitable "within months"), B1-10 and B1-13 (superintelligence by December 2027, a bioweapon release in 2030), E4-04.

**Challenges it:** A1-04 (partial, and from inside the optimist camp: Amodei says intelligence "isn't magic fairy dust" and frames its impact as marginal returns bounded by physical speed, data, complexity and law), A1-13 (partial: comparative advantage keeps humans relevant in the short run, especially in physical work), A3-11 (partial: Altman expects it to feel gradual), B1-06 (partial, internal to AI 2027: a 30x faster coding workforce yields only about 4x faster progress because of bottlenecks), C1-02 and C1-05 (diffusion through organizations, complements and regulation took decades for electricity and will for AI), C1-15, C1-20 (products still need domain engineering), C3-02 and C3-03 (intelligence needs grounding in the physical world), B4-05 (partial: data, chips, capital and energy could become bottlenecks), D7-05 (whether AI improving AI runs away depends on bottlenecks such as human review, research judgment and real-world experiments), E7-01 (lessons from history, law and institutions), F4-01 (in one measured setting, AI tools slowed experienced developers by 19%), F11-06 and F12-05 (adjustment so far happens slowly, inside workplaces, and widespread labor effects should take longer than 33 months to appear).

**If false:** The compressed century (A1-05), Altman's abundance (A3-05), Andreessen's near-free goods (A4-11) and Hassabis's cures (A6-05) shrink to slower, sector-by-sector gains of the kind C1-05 describes. On the risk side, MIRI's months-long route to disempowerment (B5-11) and AI 2027's 2030 ending (B1-13) lose their speed. A misaligned system would still be dangerous, but it would meet the same friction everyone else does, which buys time for the resilience measures in C1-11 and E4-14.

**Corpus defense:** Asserted with some evidence. The optimists offer analogies (A6-05, A1-05); the challengers offer diffusion history (C1-05) and one controlled study (F4-01, which its authors say is setting-specific in F4-07). Neither side tests the other's mechanism. The challenge now also rests on measured labor data showing no aggregate effect yet (F11-01, F12-01), which fits friction but cannot rule out a later surge, and on Toner's framing of the speed question as an open empirical one (D7-05). Acemoglu's macroeconomic estimate (D1) is still set aside, so no checked economist's figure is set against the optimists' growth claims.

### 2. Capability trends will keep extrapolating

**The assumption:** The curves of the last several years (compute, algorithmic efficiency, task length) continue, and "hitting a wall" claims will keep being wrong.

**Relies on it:** A2-01, A2-03, A3-03, A5-02 (insiders "predicted recent advances by trusting trendlines"), A5-03, A5-04, A5-06, B1-02, B1-04, B3-02, B4-04 (100 times 2023's largest training compute by the end of 2026, explicitly conditional on trends continuing), B5-02, D7-01 (partial: many small improvements mean the current approach may keep going a long way). F5-08 relies on it explicitly and conditionally ("if the trend continues and generalizes to real work").

**Challenges it:** C2-04 and C2-05 (scaling alone will not reach AGI; distribution shift unsolved), C2-09, C3-01, C3-04, C3-09 (new architectures needed), C8-03 (learning from experience will supersede language models), D7-03 (returns from scaling up pre-training appear to be slowing as each step costs hundreds of millions of dollars), F8-01 and F8-08 (reasoning models collapse beyond a complexity level), itself contested by F9-01, F9-03 and F9-05 (the collapse partly reflects test design). Partial: B4-03 (the pace is deeply uncertain), B4-05 (possible bottlenecks), F5-04 (at 80% reliability, horizons are 4 to 6 times shorter), F10-06 (no strong evidence that algorithmic progress sped up), F10-07 (the trend is measured on older text benchmarks and does not cover downstream capabilities).

**If false:** Every 2026 to 2030 date in A1-03, A2-03, A5-03, A5-04, B1-10 and B5-02 slips, perhaps by decades. Bengio's urgency argument partly survives, because his point is that legislation takes years regardless (B3-04).

**Corpus defense:** Asserted with some evidence, and better evidenced than most assumptions here: F5-01 (task length doubling about every 7 months) and F10-01 (compute needed for fixed performance halving every 8 months) are real measurements. But F10-03 finds that 60 to 95% of gains came from growth in physical compute, so the trend depends on continued spending of the kind A5-06 forecasts and C2-07 and C2-09 doubt. Nobody in the corpus explains why the relationship should hold, only that it has. One of the trend forecasts is now being scored: the draft verdict on B4-04's first part (results/PREDICTION_VERDICTS.md) leans not met, with the largest estimated training run about 19 times 2023's largest, pending a check after December 31, 2026.

### 3. Test scores and benchmarks measure real-world capability

**The assumption:** What a model scores on benchmarks, exams and task suites tells us what it can do at work and in the world.

**Relies on it:** A2-01, A3-02 (scientists "report" being two to three times more productive), A5-03, B3-02, C6-08 (judged functionally, AGI may already be here), F5-01 and F5-08 (software tasks as the measure).

**Challenges it:** C1-04 (the bar exam says little about legal practice), C2-14 (benchmark gaming, cherry-picked studies), C4-05 (math and coding are favored because they are machine-checkable), F8-07 (contamination and final-answer scoring), F4-06 (earlier speedup studies used synthetic tasks or misleading output metrics), F9-04 and F9-06 (difficulty is badly measured), C6-12 (top models score only 3 to 19% on Humanity's Last Exam), D7-02 (the gap between what models can do and what they do reliably is unsolved), F15-01, F15-02 and F15-04 (math scores fall when only the numbers change, and one irrelevant clause cuts them by up to 65%), F12-06 (exposure scores describe what AI could do, not what it is used for), F5-05 (partial: agents do worse on messy tasks, though they improve at a similar rate).

**If false:** The near-AGI case (A5-03, C6-08) loses its main evidence, and labor forecasts built on capability (A2-04, A2-05) lose theirs.

**Corpus defense:** Asserted with some evidence, and the strongest internal evidence cuts against self-report in particular. F4-02 found developers still believed AI had sped them up by 20% after it had slowed them by 19%, which directly weakens reliance on reported productivity such as A3-02. F5-07 and F5-04 show the benchmark builders themselves flag the reliability gap. F15 adds a direct test of one benchmark's validity, though it shares authors with F8 and was read from its abstract only.

### 4. Lab-run tests of misbehavior reveal what models are disposed to do

**The assumption:** When a model blackmails, deceives, fakes alignment or tries to copy its weights in a constructed test scenario, that shows something real about how such systems will behave outside the test.

**Relies on it:** A2-07 (sycophancy, deception, blackmail in shutdown scenarios; evidence offered is "Anthropic's own published test results"), B1-03, B1-09, B5-06 (evidence: interpretability researchers, the Sleeper Agents paper, o1-preview evaluations), E7-06 (Brin cites Apollo Research's o1 exfiltration result), B4-08 and B4-09 (the Safety Report draws on experiments for its account of emerging oversight-evading and biological capabilities), F7-01 to F7-05 and F7-08 (Anthropic and Redwood's alignment-faking study), F14-01 to F14-06 (Apollo Research's own scheming study, now in the corpus).

**Challenges it:** F7-07 (the study's own authors: the preserved preferences were benign, the training information was made unusually salient, the faking was easy to detect, and the results do not show models developing malicious goals), C4-03 (a widely reported hacking incident reflected the company's negligence, not a model "gone rogue"), C4-07 (agentive framing lets companies dodge accountability), E6-09 (deception-like traits will not emerge without design intent), C6-14 (partial), A2-08 (partial: Amodei says the theory of inevitable power-seeking hides assumptions), F6-08 (surveyed researchers rate "taking actions to attain power" the least likely of eleven traits), D7-07 (models are starting to notice when a scenario looks like a test, which can defeat the purpose of testing), B4-12 (evaluations are mostly spot checks), F14-01 (partial: the scheming appeared in environments built to give the models a goal and reward pursuing it).

**If false:** Much of the misalignment case loses its empirical leg and falls back on theory (B5-05, B3-06, E4-05), which A2-08 itself calls a vague conceptual argument. Brin's claim that AIs "already try to evade criticism" (E7-06) would need another basis, since its example is the Apollo Research result now checked in F14-02 and F14-03.

**Corpus defense:** Asserted with some evidence, and the evidence comes almost entirely from labs or from evaluators working with lab access. A2-07 cites Anthropic's tests, F7 is Anthropic's study, B5-06 and E7-06 lean on lab or lab-enabled evaluations. Apollo Research's study (F14) is the one outside evaluation in the corpus, and it found models from several developers able to scheme covertly, but in environments built to give them a goal and a reason to (F14-01). A2-07 adds that models may notice they are being tested and behave differently, and Toner (D7-07) says they are starting to. That cuts both ways: it is offered as a reason for concern, but it is also a reason to doubt that any test, alarming or reassuring, measures deployed behavior. No source offers a test under ordinary deployment conditions, and none says what would replace lab tests if models learn to spot them.

### 5. "AGI" and "superintelligence" name definite thresholds on a single scale

**The assumption:** "Smarter than a Nobel laureate", "outperforms humans on nearly all cognitive tasks" and "superintelligence" are meaningful single-scale comparisons, with a recognizable moment when the line is crossed.

**Relies on it:** A1-03, A5-04, A6-03, B1-06 and B1-10 (named milestones), B2-06, B3-05, B5-04, B6-01, B6-03 (a prohibition needs a definable target), B6-10 (by definition beyond understanding or control), B7-02 (no one knows where the critical thresholds are, so preventing superintelligence means stopping AI development entirely), C8-06 (intelligence won't stop at human level), E4-04, F6-02 (machines outperforming humans "at every task").

**Challenges it:** C1-15 (superintelligence is incoherent as usually conceived because intelligence is not one-dimensional), C1-06 (the goalpost keeps moving), C6-08 and C6-10 (AGI may already be here; economic definitions are arbitrary), A6-16 (definitions watered down, partly for fundraising), C3-01, C6-12 (intelligence is collective), E1-02 and E1-03 (AI is a product of human intelligence; output-only definitions are reductive), C4-06, D7-10 (arguments framed around AGI timelines are less productive than specific technical debates).

**If false:** The FLI prohibition (B6-03) and MIRI's ban (B5-14) become hard to write into law, since you cannot prohibit what you cannot define. Timeline fights (A5-03 versus C2-05) partly turn into definitional disputes, which is roughly what A6-16 and C6-10 say is already happening. Risk would be better described capability by capability, as A2-11 does for biology.

**Corpus defense:** Merely assumed by most who rely on it. The only argued defense is that humans are unlikely to be the ceiling (B3-05, B5-04, C8-06), which addresses the ceiling but not the single scale. MIRI's book pages turn the vagueness into an argument for a total halt (B7-02): if the threshold cannot be located, stop everything. The corpus's own survey data is the sharpest evidence against a clean threshold: F6-03 finds about a 70-year gap between when researchers expect machines to outperform humans at every task and when they expect all occupations to be automated, a framing effect the survey's authors note.

### 6. Automating AI research produces a fast takeoff

**The assumption:** Once AI can do AI research, progress compounds so fast that the transition is effectively sudden.

**Relies on it:** A5-05 (a decade of algorithmic progress in a year or less), A3-06 (a "larval" form, a decade into a year or a month), A2-02, A6-04 and A6-08 (partial), B1-10 (a year passes every week), B3-05, B5-04, D7-04 (partial: AI is already beginning to speed up AI research), E4-12 (recursive self-improvement favors one system pulling ahead).

**Challenges it:** C1-16 (AI development already uses AI; automation will be gradual), A1-16 (not seconds or days), B1-06 (partial, internal bottlenecks), A3-11 (partial), D7-05 (whether it runs away is a wait-and-see question that turns on bottlenecks).

**If false:** The decisive-advantage arguments (A5-10, B5-11) and the case for a national project (A5-11) or a global off switch (B5-15) weaken, because a slower takeoff leaves room for the adaptive approach in C1-10 and C1-11. Buterin's worry that a balance of many AIs is unstable (E4-12) also weakens, which helps Brin (E7-04).

**Corpus defense:** Asserted with some evidence, mostly arithmetic about copies and speed (A5-05, B1-06). One measurement bears on it indirectly: if 60 to 95% of past gains came from more physical compute (F10-03), automating the algorithmic share has less leverage than the takeoff stories imply. That is this report's inference, not a claim any source makes. The two lab leaders who describe early self-improvement (A3-06, A2-02) also say the experience will be gradual or bounded (A3-11, A1-04), a tension nobody in the corpus points out. Toner (D7-04, D7-05) is the one source that holds both halves at once and says which bottlenecks would decide it.

### 7. Advanced AI will be a goal-directed agent with drives of its own

**The assumption:** Sufficiently capable systems will behave like agents pursuing their own goals, including self-preservation and power, rather than like tools.

**Relies on it:** B5-05 (superintelligence will very likely be goal-directed and treat shutdown as an obstacle), B3-06, E4-05, B1-09, B2-08 (research to stop such beings "from wanting to take control"), A5-09, F7-08, E7-12 (evolutionary pressure will favor systems that evade control), C8-06 (the most intelligent things gain resources and power), D7-08 (commercial incentives make highly autonomous, general systems the default if they are possible), F14-05 and F14-06 (models occasionally schemed in pursuit of a goal learned in training).

**Challenges it:** C1-01 (a normal technology humans can control), C4-07, E6-09, E1-01 (today's AI "does not think"), F6-08, A2-08 (partial), A6-17 (partial: the answer is likely in the middle), D7-09 (partial: the tool view is a reasonable starting point, though continued progress may make AI look more like an optimization process or a "second species").

**If false:** The loss-of-control branch of the risk case shrinks toward misuse and accident, which A2-11, A6-07 and B2-04 already treat as serious on their own. The control proposals in B5-15 and the containment debate in E7-11 matter less.

**Corpus defense:** Asserted with some evidence, mainly theory (instrumental convergence) plus the lab tests in assumption 4. One detail is overlooked by both sides: LeCun, a sharp critic of doom, proposes building objective-driven systems that plan against a world model (C3-08). So goal-directedness by design is not in dispute; what is disputed is whether such goals will drift or harden beyond correction, and on that the corpus has F7-04, F7-08 and F14-05 as evidence, all from built evaluations. Toner's point that autonomy is the commercial default (D7-08) shifts the question from whether such agents will emerge on their own to whether anyone will choose not to build them.

### 8. There is a coherent target to align AI to

**The assumption:** There exists a well-defined set of "intended goals" or "what we collectively want" that a system can be trained toward, so alignment is mainly a technical problem of hitting a known target.

**Relies on it:** A3-13 ("what we collectively really want over the long-term"), B1-03 (whether a model has internalized "the intended goals"), B5-07 (training instills proxies rather than "intended goals"), B3-01 (behave "as intended"), A5-09, B6-03 ("safely and controllably").

**Challenges it:** E5-02 (no small group has a principled basis to decide what alignment means for everyone), E5-03 (alignment depends on context; protecting free expression also opens doors to scams), E5-04 (models fit local values worse the further a culture is from the US), C3-13 (an unbiased AI is impossible, so the remedy is diversity), E1-08 (partial: human dignity and the common good as the criteria, with responsibility kept by humans), C8-08 (partial: people should try to make the future good but not feel entitled to stay in charge because they were here first, which questions whether human control is the target at all).

**If false:** "Solve alignment" (A3-13) and "delay until it can be done safely" (B5-14, B6-03) lack a stopping rule, because nobody could say when the target is hit. Alignment would become partly a political process, as E5-08 and E5-13 propose, and the question of who sets the target moves to the center.

**Corpus defense:** Merely assumed by the lab and safety sources that rely on it; argued against by E5 and C3. F7-07 adds an awkward twist neither side takes up: the model in that study resisted retraining in order to keep benign values, which shows that "aligned" (holding good values) and "correctable" (accepting new ones) can pull apart.

### 9. Frontier capability can be controlled at a few chokepoints

**The assumption:** Advanced AI depends on scarce, trackable inputs (top chips, secured weights, a handful of labs), so whoever controls those can steer the outcome, whether toward a national lead or a global halt.

**Relies on it:** A1-11 (restrict adversaries' chip access), A2-14, A5-08 (lock down weights and secrets), D4-06, B3-12 (hardware-enabled governance, secured weights), B5-14 (tight control of inputs), B5-15 (track hardware, confine frontier work to a few monitored sites), B7-03 (single firms control key chipmaking steps), B7-04 (frontier datacenters are big enough to find, as long as a cutting-edge run needs more than about 100,000 chips), B7-05 (bans, export controls and taboos could slow algorithmic progress), B1-15.

**Challenges it:** A6-02 (open models are good enough that the technology is "effectively commoditized"), A6-12 (open models already give the whole world access), C1-17 (nonproliferation is infeasible and raises risk), C3-12 (most systems will be built on open platforms), E3-04 (China's plan promotes cross-border open source), F10-01 and F10-02 (partial: the compute needed for a fixed level halves every 8 months, faster than Moore's Law, so any fixed compute line erodes), B4-11 (open-weight models cannot be recalled or patched once released), B7-07 (partial, from inside: stopping gets harder every month as chips spread and algorithms improve).

**If false:** Export controls (A2-14, D4-06), the entente lead (A1-11), the national project (A5-11) and the off switch (B5-15) all lose their lever. What remains is the resilience approach (C1-11, E4-14) and the accountability approach (E7-07).

**Corpus defense:** Asserted with some evidence on the security side (A5-08 and B3-18 say labs are not secure, which assumes securing them would matter) and with observation on the other (A6-02). MIRI's book pages (B7-03, B7-04) now spell the premise out and also concede its expiry (B7-07): the 100,000-chip condition in B7-04 is exactly the kind of fixed line that F10-01 says erodes. They treat that as a reason to act fast; nobody in the corpus estimates how long the window is.

### 10. The national race is real, and the winning side will use its power well

**The assumption:** AI is a contest between the US and China whose winner gains decisive advantage, and a democratic winner can be trusted with that advantage.

**Relies on it:** A1-11 (an entente of democracies uses military superiority as a stick), A2-13, A2-14, A2-15, A5-10, A5-12, D4-05, D4-06, D4-14, B1-05 (as a forecast, not an endorsement).

**Challenges it:** B5-13 (it does not matter who builds it; the race framing is part of the problem), B1-18 (the race argument is the reasoning that leads to catastrophe), B7-08 (a ban works best if leaders understand that racing means their own deaths), B3-11 (rivalry does not rule out slowing down), E4-08 (military accelerationism wrongly assumes the dominant power will reliably be a force for good), A2-16 (partial: AI companies, including democratic ones, are themselves a power-concentration risk), B1-16 (partial: even the good ending concentrates power dangerously), E3-01 and E3-02 (AI as an international public good, guided by solidarity).

**If false:** The case for speed over caution in A5-12 and D4-07 weakens, and the treaty path in B3-12 and A6-10 becomes more attractive. If the winner cannot be trusted, A2-15's red lines and A2-16's company limits become the main safeguard rather than a side condition.

**Corpus defense:** The rivalry itself is asserted with some evidence (A5-10, D4-14 on authoritarian use of AI). The benign-winner half is merely assumed by those who rely on it; only E4-08 and B1-16 name it, and A2-16 grants a version of it from inside a lab. Even-handedness note: the Chinese government's plan (E3-02, E3-10) carries its own unexamined counterpart, that sovereign states acting through the UN will be reliable stewards, and no source in the corpus examines that either.

### 11. Competition among many actors produces balance rather than a race to the bottom

**The assumption:** Many competing models, companies or AIs check one another, as markets, courts and a free press do.

**Relies on it:** E7-04, E7-05 and E7-07 (Brin: rival AIs rewarded for exposing each other's faults), C3-13 (many open models, like a diverse free press), C3-14, A3-14 (superintelligence cheap and widely available), A4-04 (markets carry information), E3-04.

**Challenges it:** E4-12 (a balance of many AIs is likely unstable; the strongest may pull ahead fast), B1-17 (a race leads to cutting corners on safety), B2-07, B3-07 (profit conflicts with safety), A2-10 (voluntary restraint fails because competitors cut costs), A5-10 (competition could become war), E5-05 (ad-driven competition rewarded divisive content), B4-13 (competitive pressure may lead companies or governments to deprioritise risk management), B4-10 (market concentration and single points of failure), D7-08 (commercial incentives push toward highly autonomous systems).

**If false:** Brin's reciprocal accountability (E7-07) and LeCun's open diversity (C3-13) lose their engine. The inconsistency worth noticing is that several sources hold opposite versions at once: the safety side treats competition among labs as the danger (B1-17, B3-07) while Brin, LeCun and Andreessen treat competition as the safeguard. Brin's design (E7-04) is the only one in the corpus that specifies the "fairness rules" competition needs; the others leave the conditions unstated.

**Corpus defense:** Asserted with some evidence, by historical analogy on both sides (E7-05 on Enlightenment institutions, E5-05 on social media). Nobody tests which conditions turn competition into balance rather than a race.

### 12. A human in the loop gives real control

**The assumption:** Requiring human review, override or final judgment keeps meaningful control over AI decisions.

**Relies on it:** D6-07 and D6-11 (human review, appeal and override), E1-09 and E1-10 (a machine must never decide to kill; treatment decisions never delegated), C1-07 (market forces keep humans in the loop), A6-08 and A6-15 (people supply final judgment), E4-15, E7-07 (humans keep control of key resources), B5-15.

**Challenges it:** E7-06 (humans cannot follow AI reasoning fast enough to catch persuasive but lethal errors), E4-06 (humans commanding superior AIs is an unstable equilibrium), F6-07 (only 20% of researchers expect users in 2028 to know the true reasons for AI choices), F4-02 and F4-04 (partial: in a measured setting, people misjudged AI's effect and shifted time to reviewing its output), F7-04 (partial: reduced bad behavior after training was fragile to small prompt changes), D7-06 (we can test AI systems' behaviour but lack component-by-component understanding), B4-12 (interpretability is severely limited), F14-03 (once a model had schemed, it kept up the deception in over 85% of follow-up questions).

**If false:** The labor movement's guardrails (D6-07, D6-11), the Vatican's limits (E1-10), and LeCun-style market reassurance (C1-07) become formalities rather than safeguards. Liability (D6-11, E1-08) would have to carry more of the load.

**Corpus defense:** Merely assumed by most who rely on it, across groups that otherwise disagree (labor, the Vatican, lab leaders, the skeptics). The doubts come mostly from the risk and evidence side (E7-06, F6-07, F4-02, F14-03), and no source connects them to the human-review proposals. One labor study points the other way in a narrow setting: chatbots are creating new tasks of checking AI output (F11-03), which is human review becoming a job, not a safeguard anyone has tested.

### 13. Growth and productivity gains turn into broad welfare, if policy does its part

**The assumption:** Higher productivity or abundance will reach ordinary people, either automatically (wages rise, prices fall) or through a fixable policy layer (safety nets, retraining).

**Relies on it:** A4-05 and A4-06 (wages rise with productivity), A4-11, A3-09 (rising wealth makes new policies feasible), A6-06 (abundance moves beyond zero-sum economics), A6-15, D4-04 and D4-13 (AI will not replace workers), D5-08 and D5-11 (policy can shape the outcome), B2-02 ("if the gains are shared fairly"), F11-09 (a forecast: occupational mobility is a plausible route by which benefits reach pay).

**Challenges it:** D5-05 (AI will likely worsen inequality in most scenarios), D5-04 (gaps between nations widen), E1-07, C5-04 and C5-05 (the industry rests on labor exploitation; capitalism aims to reduce people to output), D6-03 and D6-17 (past automation policy put investors ahead of workers), E4-03 (profit will not reliably pick beneficial directions), A2-05 and A2-20 (past adjustment patterns will not hold), B5-12 (comparative advantage fails, as with horses), A1-13 (partial: eventually current economic arrangements stop making sense), F13-01, F13-03 and F13-06 (freelancers in exposed work already lost contracts and earnings, the top-rated most, and the authors expect it to persist), F13-08 (nontraditional workers lack the protections the policy layer assumes).

**If false:** The optimists' promise (A3-09, A6-06) becomes a distribution fight, and A1-14's call for a post-labor conversation and D6-06's bargaining become the main event rather than a footnote.

**Corpus defense:** Asserted with some evidence, and now partly measured. Exposure figures (D5-01 to D5-03, F3-01, F3-04) say what could be affected; F3-07 and F12-06 say plainly that exposure is not job loss. The measured outcomes are mixed and early: no aggregate effect on US employment (F12-01, F12-03) or Danish earnings and hours (F11-01) so far, losses in freelance markets (F13-01), and gains concentrated among novices in one well-measured job (F1-02). Within the two occupations measured closely, AI compressed the gap between stronger and weaker workers (F1-07, F13-04), which neither the optimists nor D5-05 predicted in that form. None of this shows whether productivity gains become broad welfare; it shows that, so far, they have not shown up in pay at all (F11-01), and that the policy layer assumed by the optimists does not cover freelancers (F13-08).

### 14. Expert and insider forecasts are informative

**The assumption:** What AI researchers, lab insiders or surveyed experts predict is meaningful evidence about timelines and risk.

**Relies on it:** B3-15 (the median researcher puts about 5% on extinction-level harm), B3-16 (subjective expert probabilities are meaningful signals), E4-05, A5-02 (the few hundred people who "understand what is coming"), B5-03 (MIRI leadership puts risk above 90%), F6-02 to F6-05, F6-09.

**Challenges it:** C1-19 (risk probabilities have no reference class or model), F4-03 (economists and ML experts predicted 38 to 39% speedups where a 19% slowdown was measured), F6-03 (a 70-year gap from question framing), F6-05 (the share giving at least 10% to extinction-level outcomes ranges from 38% to 51% depending on wording), C2-12 and C2-14 (insider claims as marketing), C4-10 (partial: consult independent experts, not press releases), C7-01 to C7-06, C7-09 and C7-10 (x-risk probabilities are too unreliable to inform policy, vary by orders of magnitude, draw on no special knowledge, cannot be validated by track records and are likely inflated by who gets asked), D7-10 (p(doom) framing is less productive than specific technical debates), B4-08 (experts disagree sharply on loss-of-control likelihood).

**If false:** Bengio's rebuttal of the Pascal's-wager objection (B3-15) loses its anchor number, and MIRI's above-90% figure (B5-03) and A5-02's insider authority carry no special weight. Policy would have to rest on the resilience logic of C1-11 rather than on probability estimates.

**Corpus defense:** Asserted with some evidence, and the corpus contains its own warning: the one controlled test of expert prediction here (F4-03) found experts wrong in direction, and the largest survey (F6-03, F6-05) shows answers moving a lot with wording. Narayanan and Kapoor's newsletter (C7) now makes the full case against using such numbers for policy, but it comes from the same authors as C1-19 (link L03), so the challenge is one voice argued twice. The sources that cite expert numbers (B3-15, B5-03, E4-05) do not engage with it or with F4-03, and C7 does not engage with Bengio's reply that subjective probabilities are still meaningful signals (B3-16).

### 15. Transparency and disclosure make AI accountable

**The assumption:** Requiring companies and systems to disclose (capabilities, incidents, specifications, reasoning, logs) produces accountability.

**Relies on it:** A2-10 (start with transparency laws), B3-13 (transparency about capabilities), B1-19 (the authors point to a transparency op-ed), C1-10 (transparency, incident reporting, whistleblower protection), D6-07 and D6-11 (explainable, reviewable decisions), E1-08 and E1-12, E3-09 (interpretability, transparency, traceability), E5-09 (publish model specifications), E5-11 (transparent logs), E5-14 (lightweight transparency tools speed trust), E7-07 (AIs explain their moral choices), E4-09 (opaque power is untrustworthy), B4-13 (information gaps between companies and governments), F12-07 (labor-impact measurement needs usage data from all leading AI companies, shared with privacy protections), F11-07 (statistical agencies should link records and track new margins).

**Challenges it:** No source argues against transparency. Tensions appear without being connected: A5-08 and B3-18 call for locking down weights and secrets, and B3-14 prefers controlled researcher access, which limits what can be disclosed; A6-14 stresses encrypted, siloed, privacy-preserving assistants, which limits logging; A2-07 says models may behave differently when they notice they are tested, and D7-07 says they are starting to, which undercuts disclosures built on tests; F6-07 doubts that users will know the true reasons for AI choices by 2028; D4-12 (partial) warns that incumbents' requests for safety rules may serve the incumbent.

**If false:** The first-step policy of several groups (A2-10, C1-10, E5-09) would produce paperwork rather than accountability, and the harder tools (liability in D6-11, assemblies in E5-13, rival AIs in E7-07) would have to do the work.

**Corpus defense:** Merely assumed, with one exception: the labor researchers (F12-07, F11-07) name a specific disclosure, usage data, and a specific use for it, measuring labor effects, which is the only place in the corpus where transparency is tied to a question someone will answer with it. The one attempt to answer an objection (E5-14) offers no data. Nobody asks who reads the other disclosures, what makes a disclosed test representative, or how disclosure trades against the security that A5-08 and B3-18 want.

---

## Part 2. Shared blind spots

These are assumptions held by sources that otherwise disagree sharply.

**A. Doomers and boosters share the premise that enough intelligence quickly overwhelms limits (assumption 1).** This survives the quote check. MIRI (B5-11), AI 2027 (B1-10, B1-13) and Bengio (B3-05) on one side, and Andreessen (A4-11), Altman (A3-05, A3-07) and Hassabis (A6-05) on the other, need the same premise: that intelligence, once abundant, converts quickly into physical results. They disagree only about whether the results are cures or catastrophe. The sharpest qualifications come from inside both camps (A1-04, B1-06) rather than from the skeptics alone, and neither camp follows its own qualification through.

**B. Safety advocates and lab leaders both rely on lab-run tests as evidence of danger (assumption 4).** This survives, with one refinement: some of the tests are by outside evaluators rather than by the labs themselves, and Apollo Research's own study is now in the corpus (F14), though in environments built to give models a goal and a reason to scheme. Amodei (A2-07), MIRI (B5-06), AI 2027 (B1-03), Brin (E7-06), the Safety Report (B4-08) and the Anthropic and Redwood study (F7-01 to F7-05) all draw on the same pool. Toner's point that models are starting to recognize tests (D7-07) weakens the whole pool, and no source on either side says what would replace it. The labs and their critics therefore depend on one another: the safety case needs the labs to keep running and publishing such tests, and the labs' warnings gain credibility from critics who repeat them. The study authors' own caveats (F7-07) are rarely carried forward by those who cite such results, and the skeptics' counter-readings (C4-03, E6-09) are not engaged by either side.

**C. Hawks and pause advocates share the chokepoint premise (assumption 9).** Amodei's export controls (A2-14), Aschenbrenner's lockdown (A5-08), Vance's US-built systems (D4-06) and MIRI's hardware tracking and off switch (B5-15), spelled out in its book pages as chip-supply and datacenter monitoring (B7-03, B7-04), want opposite things from the same lever. Hassabis's observation that the technology is commoditized (A6-02) and Narayanan and Kapoor's case against nonproliferation (C1-17) challenge the lever itself, and none of the lever's users answers them.

**D. Lab leaders and safety advocates share the premise that a coherent alignment target exists (assumption 8).** Altman (A3-13) and MIRI (B5-07) disagree about whether alignment can be solved in time, but both assume there is one thing to solve for. The challenge comes from outside the US frontier debate entirely (E5-02, E5-04) and from LeCun (C3-13).

**E. Skeptics assume that settling the path settles the destination.** Several skeptics argue that current language models are limited (C2-05, C3-01, C3-04, F8-08) and treat that as undercutting the risk and hype narratives (C2-12, C4-06). But LeCun himself forecasts many planning-capable systems "over the next few years" with different architectures (C3-09), Marcus proposes another route to AGI (C2-08), and Bengio's reply is that risk depends on capability and goals, not on mechanism (B3-03). If the skeptics are right about language models and wrong about the field, their main reassurance disappears. Sutton, the sharpest critic of language models among the newer sources, draws exactly that conclusion: he expects learning from experience to supersede them (C8-03) and calls succession to digital intelligence inevitable (C8-06). No other skeptic source addresses this.

**F. Labor advocates, the Vatican, lab leaders and skeptics share the human-in-the-loop premise (assumption 12).** D6-11, E1-10, A6-15 and C1-07 come from opposed positions but all treat human review as a real safeguard. The evidence against it (E7-06, F6-07, F4-02) sits in other groups and is never brought to bear.

**G. Nearly everyone treats concentration of power as the core danger, and splits only on the cure.** A2-16, A3-14, B1-16, C1-17, C3-14, E1-04, E4-07, E4-09, E5-01 and E7-02 all name it. Some prescribe openness and diffusion (C3-14, C1-17, E3-04, A3-14); others prescribe controlled concentration under oversight (A5-12, B5-15, B1-15). Few notice that the second cure produces the very condition the first group fears, and AI 2027's own good ending (B1-15, B1-16) is the only source that says so.

---

## Part 3. Assumptions almost no one questions

**Transparency (assumption 15).** This remains a near-universal and largely unexamined consensus, with a qualification. It is endorsed across the safety group (B3-13, B1-19), the skeptics (C1-10), labor (D6-07, D6-11), the pluralist, religious and Chinese government sources (E1-08, E3-09, E5-09, E5-14), Brin (E7-07) and Amodei (A2-10). It is absent rather than opposed in Andreessen and Vance, and it sits in unacknowledged tension with Aschenbrenner's secrecy (A5-08). No source argues against it, and the only defense against objections (E5-14) offers no data.

**AI will eventually pervade everything; the only dispute is speed.** Boosters (A3-04, D4-02), the safety group (B5-01), skeptics (C1-05 says decades, but still says transformative) and LeCun (C3-11, every digital interaction mediated by AI) all assume it. The only checked challenge is local: Chiang doubts AI-written work will become widespread in creative writing (C5-08, C5-09). Whether people and organizations will want, pay for or tolerate pervasive AI is not examined, apart from polls on safety (B6-05, E4-11).

**People will keep paying for the build-out.** A5-06 and D4-03 forecast trillions or hundreds of billions in spending, and F10-03 implies the capability trend depends on it. Marcus doubts one company's valuation (C2-07) and calls for moving money away from pure scaling (C2-09), but nobody in the counted corpus asks what happens to timelines, risk or benefits if the money stops.

**The default frame is the United States.** Most sources discuss US companies, US policy and a US-China contest. The research stream now includes one non-US labor study (F11, Danish data), but E5-04 is still the one checked claim that measures the cost of this (models fit local values worse the further a culture is from the US), and D5-04, A1-08 and E3-11 raise the developing world's position, but no source asks whether the five questions themselves look different from outside that frame.

**Biological misuse is the leading misuse threat.** A2-11, A2-12, A6-07, B1-08, B2-04 and E4-14 treat AI-enabled bioweapons as real and pressing, and sources as different as Amodei (A2-12) and Buterin (E4-14) converge on the same defenses (far-UVC, rapid or open-source vaccines). The Safety Report adds experimental support (B4-09: in some experiments AI produced biological-weapon plans rated better than those of experts with internet access), with the caveat that real attacks still need substantial resources. No checked claim disputes the threat level or the evidence behind it, including from the skeptics, though A2-11's "may already give substantial uplift" and B4-09 rest on the same kind of lab evidence questioned under assumption 4.

**AI systems' own interests do not count.** Suleyman argues against extending moral consideration (E6-07, E6-13), and Brin's "raise them as children" (E7-14) and Hinton's "digital beings" (B2-06, B2-09) come closest to the other side without making the case. Sutton's view that people should not feel entitled to stay in charge because they were here first (C8-08) is about who inherits the future, not about moral consideration for today's systems. The position Suleyman rebuts has no advocate in the counted corpus.

---

## Part 4. Even-handedness check

| Group | Assumptions it leans on most, with least defense |
|---|---|
| A (lab leaders, accelerationists) | 1 intelligence overwhelms limits, 2 trends extrapolate, 10 a benign winner, 13 growth becomes welfare |
| B (safety, x-risk) | 1 intelligence overwhelms limits, 4 lab tests reveal dispositions, 5 superintelligence as a threshold, 8 a coherent alignment target, 9 chokepoint control (spelled out in B7, with its expiry conceded) |
| C (skeptics, normal technology) | the electrification analogy for diffusion speed (C1-05) as an unargued reference class, 11 competition as balance (C3), 12 human in the loop (C1-07), blind spot E (path settles destination, which Sutton in C8 breaks from), and C7's claim that risk estimates are inflated by selection, which no checked source measures |
| D (economics, labor, US policy) | 12 human in the loop (D6), 13 growth becomes welfare (D4, D5), 10 the race frame (D4) |
| E (non-US, pluralist, religious, Brin) | 11 competition as balance (E7), 15 transparency (E3, E5), 12 human in the loop (E1), and for E3 the reliability of sovereign states acting through the UN |
| F (research papers) | mostly careful about their own limits (F1-08, F3-07, F4-07, F5-08, F7-07, F10-07, F12-05); the assumptions enter when other sources cite them without those limits. The newer labor articles (F11, F13) go further and make policy proposals and forecasts of their own (F11-09, F13-06), which are opinions like any other |

Each group has premises it does not defend. The skeptics' reliance on the electrification analogy (C1-05) is as much an unargued choice of reference class as the forecasters' reliance on trendlines (A5-03). The pause advocates' reliance on enforceable chokepoints (B5-15) is as much an act of faith as the lab leaders' reliance on a benign winner (A1-11).

---

## Part 5. Changes from the previous version and why

- **December 23, 2026 rebuild:** the eleven sources that entered the counts on December 22 are now used throughout. The largest change is assumption 13, which now has measured labor outcomes (F1, F11, F12, F13) instead of exposure alone. Assumption 4 gains Apollo Research's own study (F14) and Toner's point that models are starting to recognize tests (D7-07). Assumption 9 gains MIRI's book pages (B7), which spell out the chokepoint premise and concede its expiry. Assumption 14 gains Narayanan and Kapoor's full case against x-risk probabilities (C7), counted as the same voice as C1. Blind spot E gains Sutton (C8). No assumption was added or dropped.
- **Kept, rebuilt from checked claims only:** intelligence overwhelms limits, trend extrapolation, AGI as a threshold, fast takeoff, goal-directed agency, a coherent alignment target, the race frame, growth turning into benefit, competition as balance, and transparency. Several of these previously leaned on sources with no checked claims here (notably the macroeconomic and international-report sources), so their challenges now rest on C1, F4, F6, F10 and the internal hedges A1-04 and B1-06.
- **Split:** the old "benchmarks and lab evaluations" item is now two (assumptions 3 and 4), because the evidence differs: benchmark validity is attacked by measurement papers (F4-06, F8-07, F9-04), while lab misbehavior tests are qualified mainly by their own authors (F7-07).
- **New:** human in the loop gives real control (assumption 12) and expert forecasts are informative (assumption 14). Both are newly testable because the research papers supply evidence against them (F4-02, F4-03, F6-03, F6-05, F6-07). Also new: the skeptics' path-versus-destination blind spot (Part 2, E), which replaces the old point that skeptics share the boosters' destination.
- **Dropped as separate items:** "current custodians will act in good faith" (folded into assumption 10's benign-winner half), "history is a reliable guide" (folded into assumptions 1 and 13 and the even-handedness note on C1-05), "governments are too slow yet able to enforce" (its checked support is now thin, so it survives only inside assumption 9), and "inputs will keep flowing" (moved to Part 3 as the funding point).
- **Narrowed (December 19, since widened):** claims about measured labor effects were limited to exposure (D5, F3) and one productivity study (F4), because no checked claim then measured employment or wage changes. The December 23 rebuild adds F1, F11, F12 and F13.
