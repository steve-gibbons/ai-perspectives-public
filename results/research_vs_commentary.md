# Research versus commentary

This version, rebuilt on December 23, 2026, uses only quote-checked claims: every cid below has the gate `counted` in `provenance/claim_status.json`, meaning its supporting passage was confirmed on the source page (553 claims across 45 sources). Claims whose passage could not be confirmed are set aside and are not used or described here. Five sources still have no checked claims: the labor working paper F2 (Humlum and Vestergaard, whose Brookings article F11 now stands in for it), and the commentator PDFs D1 (Acemoglu), D2 (the "Canaries" employment paper), D3 (Toner's testimony) and E2 (UN advisory body report). Where a question depends on those sources, this file says it cannot be addressed on checked evidence rather than filling the gap.

How to read the entries:
- "Supports" means a paper's checked finding points the same way as the commentator claim, not that it proves it.
- "Complicates" is used when a study bears on a forecast's premises without refuting it. Most commentator claims here are forecasts, so most tensions are complications.
- Where a commentator claim's extracted wording goes beyond its checked passage, the entry says which part was checked. The comparison then rests only on the checked part.
- Fourteen papers and research articles have checked claims (F1, F3 to F15). F3 to F10 were read through abstracts and structured summaries; F1, F11, F12 and F13 were read in full; F14 and F15 are preprints read from their abstracts only (see each source's `text_status`). Fourteen studies are still not a literature.
- Two pairs share authors and are not independent of each other: F8 and F15 (the same Apple team) and F2 and F11 (the same authors; F2 has no checked claims). See results/LINKED_VOICES.md.

## The papers that remain usable

| id | paper | checked claims | headline finding on checked claims |
|---|---|---|---|
| F1 | Brynjolfsson, Li and Raymond, Generative AI at Work | 8 | support agents resolved about 15% more issues per hour with an AI assistant, about 30% for the least experienced; one firm, one job |
| F2 | Humlum and Vestergaard, LLMs, Small Labor Market Effects | 0 (10 set aside) | not usable; F11 stands in |
| F3 | Eloundou et al., GPTs are GPTs | 6 | large task exposure; explicitly not a forecast of job loss |
| F4 | METR, experienced open-source developer trial | 7 | experienced developers took about 19% longer with AI, while believing they were faster |
| F5 | METR, time horizons on long software tasks | 9 | 50% task horizon doubling about every seven months, 2019 to 2025 |
| F6 | Grace et al., Thousands of AI Authors | 10 | researcher forecasts moving earlier; wide disagreement on risk |
| F7 | Greenblatt et al., Alignment faking | 8 | a frontier model strategically complied in training to protect its preferences, in a contrived setting |
| F8 | Shojaee et al., The Illusion of Thinking | 8 | reasoning models collapse beyond a complexity threshold on puzzles |
| F9 | Lawsen, The Illusion of the Illusion of Thinking | 5 | much of that collapse traced to test design (short, non-peer-reviewed comment) |
| F10 | Ho et al., Algorithmic progress in language models | 7 | compute needed for fixed performance halves about every eight months; compute scaling mattered more |
| F11 | Humlum and Vestergaard, Still Waters, Rapid Currents (Brookings article) | 10 | Danish chatbot adopters: null effects on earnings and hours through 2024; more switching into better-paid occupations |
| F12 | Gimbel, Kinder, Kendall and Lee, Budget Lab at Yale | 10 | no discernible US labor-market disruption in the 33 months after ChatGPT; exposure unrelated so far to employment changes |
| F13 | Hui and Reshef, freelance markets (Brookings article) | 10 | freelancers in exposed work saw about 2% fewer contracts and 5% lower earnings, top-rated freelancers losing most |
| F14 | Meinke et al., In-context scheming (Apollo Research preprint) | 6 | models from several developers schemed covertly when given a goal in environments that reward it |
| F15 | Mirzadeh et al., GSM-Symbolic (Apple preprint) | 5 | math scores fall when only the numbers change; one irrelevant clause cuts performance by up to 65% |

## Q-1. Does AI raise worker productivity, and by how much?

Commentator claims at issue: A2-01 (some top engineers hand almost all coding to AI), A2-02 (AI already writes much of Anthropic's code), A3-02, A3-04, A3-06 (AI accelerating AI research), B1-04 (coding assistance makes algorithmic progress about 50% faster in early 2026), B2-02 (productivity rises in almost all industries), D4-04 and A6-15 (workers made more productive, not replaced), C1-03 (broad but shallow adoption), C1-04 (benchmarks overstate usefulness; uplift studies show modest gains), D5-06 (less experienced and younger workers may gain most).

The measured evidence now comes from two field settings that point in different directions. F1 found gains in a well-measured job; F4 found a slowdown for experienced developers. Both are narrow, and each set of authors says so (F1-08, F4-07).

Supported:
- D4-04 and A6-15 (workers made more productive) are supported, in one setting, by F1-01: support agents given a GPT-based assistant resolved about 15% more issues per hour on average. F1-04 and F1-05 add better customer treatment of agents and lower attrition. F1-08 says the evidence comes from one firm, one occupation with clear output metrics and a GPT-3-based tool, so it does not show the gains generalize.
- D5-06's first part (less experienced workers improve quickly) is supported by F1-02 (the least experienced agents gained about 30%) and F1-07 (the tool appears to spread top performers' tacit know-how, compressing the gap between workers). F13-04 reports the same compression in freelance markets. D5-06's second part, about younger versus older workers, is not what F1 measures: F1 compares job tenure and skill, not age.
- C1-04's warning about how gains are measured is supported by F4-06. Its checked passage says earlier coding studies found 14-51% increases in output metrics such as lines of code, commits and pull requests, which are "not fixed in advance." (F4-06's extracted wording cites 21-65% speedups; only the passage's figures are confirmed.)
- C1-04's view that real-world gains are smaller than benchmarks suggest fits F4-01 (a 19% slowdown on real issues) set beside F5-01 (rapidly rising benchmark horizons). The two studies measure different things, so this is a fit, not a test.
- C1-03 (broad but shallow adoption) fits F11-02 (43% of workers in exposed Danish occupations say their employer encourages chatbot use) together with F11-01 (no measurable effect on earnings or hours) and F12-06 (adoption differs sharply between occupations with similar exposure). None of these measures work hours spent with AI, which is C1-03's own figure.

Complicated or in tension:
- Experience cuts both ways. F1-03 found the most experienced agents gained little speed and saw small declines in quality, and F4-01 found experienced open-source developers took about 19% longer. Together they suggest gains concentrate among novices in well-defined tasks. That is in tension with A2-01, A2-02 and A3-06, which rest on lab-internal experience of near-total AI coding by top engineers (A2-02's evidence field says "internal Anthropic experience"). F4-07 says its result is setting-specific, and A2-01 refers to later models, so this is a tension about the quality of evidence rather than a refutation.
- Self-reported gains: F4-02 found developers expected a 24% time saving and still believed afterwards that AI had saved 20%, despite the measured slowdown. F4-03 adds that economics and machine-learning experts had predicted 39% and 38% reductions in completion time. That weakens any productivity claim resting on self-report or expert expectation. The extracted A3-02 says scientists report being two to three times more productive with AI, but its checked passage confirms only the line about ChatGPT being more powerful than any human, so the self-report figure itself is not available to test.
- B2-02 (productivity rises in almost all industries) and B1-04's 50% research speedup are forecasts. F3-02 estimates that an LLM alone could make about 15% of US worker tasks significantly faster at equal quality, rising to 47-56% with software built on LLMs; that measures possibility, not realized gains. F11-06 argues that in Denmark adjustment is happening inside workplaces, through reorganized work, rather than in wages and hiring, as with earlier general-purpose technologies. That is consistent with gains arriving slowly, which is C1-05's view, but F11 does not measure productivity directly.
- F1-06 (agents kept part of their gains during AI outages) is read by its authors as durable learning. It bears on the deskilling worry in E1-05 and D6-03, but only for one job and over the study's window.

Cannot be addressed on checked evidence:
- Economy-wide productivity. No checked paper measures it. Acemoglu's macro estimate (D1) is set aside, so the large growth figures in A1 and B2-02 still have no checked economist's estimate set against them.

What the research here does not settle:
- Whether later agentic tools change F4's result. F4-07 explicitly leaves this open.
- Whether F1's gains hold with newer tools or in jobs without clear output metrics. F1-08 says it measures a narrow, well-defined setting.

## Q-2. Is AI displacing jobs, and who is hit first?

Commentator claims at issue: A2-04 (about half of entry-level white-collar jobs could be disrupted in 1-5 years; he says this is not yet happening), A2-05 (AI as a general labor substitute), A2-20 (labor-market optimism only buys time), A3-09 (whole classes of jobs disappear), B1-04 (junior software turmoil in late 2026), B4-07 (emerging evidence of labor-market disruption), D4-04 and D4-13 (AI will not replace workers), D5-01 to D5-03 (about 40% of global jobs exposed; half of exposed jobs in advanced economies may see lower demand), D5-05 (inequality likely worsens), C1-05 (effects arrive over decades), C1-07 (jobs shift toward controlling AI), E1-05 and D6-03 (job displacement and deskilling already happening).

This question had no realized labor-market evidence in the previous version. It now has three studies, and they disagree in an informative way.

Supported:
- C1-05 (effects arrive slowly) and D4-13 are supported, so far, by F12-01 (no discernible disruption of the US labor market in the 33 months after ChatGPT), F12-03 (exposure, automation and augmentation measures show no relationship so far with changes in employment or unemployment) and F11-01 (precisely null effects on earnings and hours among about 25,000 Danish workers in exposed occupations, through December 2024). F12-05 adds that even a transformative technology should be expected to take longer than 33 months to show widespread effects.
- E1-05, D6-03 and B4-07 (displacement already happening or emerging) and A2-20 are supported in one corner of the market by F13-01: after ChatGPT, freelancers on a large online platform in text-heavy, exposed work saw about 2% fewer new monthly contracts and about 5% lower monthly earnings. F13-02 found an effect of the same size for image work after image generators, and F13-05 says the declines grew rather than faded over the six to eight months observed. F13-07 argues that flexible freelance markets show effects before conventional employment statistics do, which is a possible reconciliation with F11 and F12 rather than a contradiction.
- C1-07 (jobs shift toward controlling AI) fits F11-03: chatbots are creating new tasks, such as producing content with AI, checking its output and building it into workflows.

Complicated:
- A2-04 is a forecast, and its checked passage itself says the disruption is not yet happening, so F11 and F12 agree with A2-04's present-tense statement while cutting against any reading that the shift has begun. F11-10 explicitly says public fears that AI is already eliminating entry-level jobs run ahead of the evidence, naming the "white-collar bloodbath" framing (which the article attributes to Amodei's 2025 warning). F11-05 says falls in early-career jobs in exposed occupations are not being driven by the firms that adopt generative AI. F12-04 finds recent graduates' occupations diverging slightly faster, which may fit an early-career AI effect but may also reflect a slowing labor market, on small samples. So the early-career question is open, not settled either way.
- Who is hit first. F13-03 found the freelancers with the strongest past performance lost the most, contrary to the expectation that higher-skill work is shielded, and F13-04 links this to AI compressing quality differences so that clients pay less for reputation. F1-07 found the same compression among support agents, where it helped novices. That complicates D5-05's view that gains go to workers who can already use AI best: within these two occupations the gap narrowed. It does not test D5-05's point about capital owners.
- A2-05 and A3-09 (general labor substitute; whole classes of jobs disappear) are long-run forecasts. F13-06 and F13-10, forecasts by the freelance study's authors, say the declines may accelerate and reach more occupations. F12-09 says it is too soon to tell how disruptive AI will be. The studies cover 2023 to 2025 and cannot decide a forecast about the late 2020s.
- B1-04's late-2026 junior software turmoil is a scenario forecast. F12's window ends before it; no checked study covers it.

What the checked research says about exposure, from F3 and F12:
- D5-01 and D5-02 rely on exposure analysis. F3-01 reports a similar kind of figure for the US: about 80% of workers could have at least 10% of tasks affected and about 19% at least half. F3-07 states that the authors make no predictions about development or adoption timelines, and F12-06 adds that exposure scores describe what AI could do, not what it is used for. So exposure figures, including D5-01's, describe potential task relevance, not job loss. D5-01 itself says exposure can mean replacement or complement, which is consistent.
- F3-04 says exposure spans all wage levels, with higher-income jobs potentially facing greater exposure. That fits D5-02 (advanced economies about 60% exposed versus 26% in low-income countries).
- F5-09 found that more than 80% of successful agent runs cost less than 10% of what a human would charge for the same task. That gives some support to the cost premise behind A2-05 and A1-13, but only for the software tasks METR studied and only for runs that succeeded.

Expert opinion, not measurement:
- F6-03 reports that surveyed researchers gave full automation of all occupations a 50% chance only by 2116. F6-06 found that 71% expressed substantial or extreme concern about AI worsening economic inequality, which matches the worry in D5-05 and E1-07 without testing it.

What the research here does not settle:
- Young workers in the US specifically. D2 (US payroll data on young workers) is still set aside pending a check of its PDF, so its finding is not described here. F11-05 and F12-04 bear on the question but do not replace it.
- Policy responses. F11-07, F11-08, F12-07, F12-10, F13-08 and F13-09 are the researchers' own proposals (better linked data, usage data from AI companies, preregistered monitoring, protections for freelancers). They are recorded as proposals and are compared with the commentators' proposals in REPORT.md, not tested here.

## Q-3. How fast are capabilities growing, and are they hitting a wall?

Commentator claims at issue: A2-01 (smooth improvement despite wall claims), A2-03 and A1-03 (powerful AI within one to two years, or as early as 2026), A5-03 and A5-04 (AGI by 2027 plausible), A5-01 (compute plans growing fast), A3-03, A6-03 (AGI five to ten years), A6-04, B1-01 (agents impressive but unreliable), B1-06 (superhuman coder March 2027), B3-02 (clear upward trend), B3-04 (experts underestimated recent progress), B4-01 (rapid advances since May 2024), B4-03 (pace deeply uncertain), B4-04 (about 100 times 2023's largest training compute by end of 2026, if trends continue), B4-05 (possible bottlenecks in data, chips, capital and energy), B5-02 (could be within a year or two), C2-01 and C2-05 (GPT-5 incremental; pure scaling will not reach AGI), C1-06 (capability-reliability gap), C6-08 (AGI may already be here), C6-12, C8-03 (learning from experience will supersede LLMs), D7-01 (progress from many small improvements), D7-02 (reliability and overconfidence unsolved), D7-03 (returns from scaling pre-training appear to be slowing), D7-05 (whether AI improving AI runs away depends on bottlenecks).

Supported:
- A2-01, B3-02 and B4-01 are supported, for software tasks, by F5-01: the length of tasks frontier agents complete at 50% success doubled about every seven months from 2019 to 2025. F5-03 adds that the measured whole-period doubling time was 207 days and a 2023-2025 trend about 172 days, though the difference is within the margin of error. F5-02 gives the endpoints in its checked passage: about 2 seconds for GPT-2 and about 110 minutes for o3. A2-01's evidence field cites a METR estimate of about four human-hours for Opus 4.5; that figure is not in A2-01's checked passage, but it is roughly what F5-01's trend would imply some months after o3.
- C1-06, B1-01 and D7-02 (agents unreliable; reliability gaps unsolved) are supported by F5-04: at 80% reliability, horizons are four to six times shorter than at 50%.
- A5-03's reliance on algorithmic efficiency gets a quantitative anchor from F10-01 (compute needed for fixed performance halved about every eight months, 2012 to 2023) and F10-02 (faster than Moore's law). F10-03 adds that compute scaling, not algorithms, delivered most of the gains (60-95%), consistent with A5-01's emphasis on compute and with B4-04's framing of progress in training compute. F6-11 reports that surveyed researchers also rated falling compute costs as the most important past driver.
- D7-01 (many small and medium improvements rather than paradigm shifts) fits F10-06 (no strong evidence that algorithmic progress sped up) and the smooth trend in F5-01.
- B3-04's point that experts underestimated progress is consistent with F6-02: the surveyed researchers' 50% date for machines outperforming humans at every task (2047) moved 13 years earlier than in the survey a year before.

Complicated:
- Timelines. A1-03, A2-03, B5-02 and A5-04 put very capable AI in 2026 or 2027. F5-08's extrapolation puts AI completing month-long software tasks around mid-2029 (range mid-2028 to mid-2031), or possibly 2027 if the faster recent trend holds, and only "if the trend continues and generalizes to real work." F6-02 gives researchers' aggregate forecasts as a 10% chance by 2027 and 50% by 2047. Both are later than the lab-leader forecasts and closer to A6-03's five to ten years, and B4-03 calls the pace deeply uncertain. All of these are extrapolations or opinions.
- Whether scaling is running out. D7-03 says returns from scaling pre-training appear to be slowing while costs reach hundreds of millions of dollars, and C2-05 says pure scaling will not reach AGI. F10-03 shows that compute scaling delivered most past gains up to 2023, and F5-01 shows a smooth trend up to 2025. That complicates a "hitting a wall" reading for the period measured, but no checked paper covers pre-training returns after 2025, and F10-07 notes its estimates rest on perplexity on older text benchmarks. B4-05's list of possible bottlenecks is consistent with both readings.
- B4-04's compute forecast is tracked as a prediction. The draft verdict for its first part (results/PREDICTION_VERDICTS.md) leans not met, on Epoch AI's estimates, pending a check after December 31, 2026. That is outside the research papers and stays provisional.
- C1-04 (benchmarks overstate usefulness) is complicated by F5-05: agents do worse on messier tasks, but their rate of improvement on messy tasks has been similar. F5-10 shows that the measured doubling time depends heavily on the benchmark (about 70 days on SWE-bench Verified, attributed by the authors to that benchmark's flaws), which supports caution about any single benchmark trend. F15-01 makes the same point for math: large gains on GSM8K leave it unclear whether reasoning improved (see Q-4).
- C6-08 (AGI may already be here, judged functionally) sits in tension with F5-04 (poor reliability on moderate-length tasks) and F8-01 (collapse on harder puzzles), though C6-08 uses a different, breadth-based definition.
- D7-05 and B1-06 both turn on AI speeding up AI research. F4-01 and F4-04 (developers spending less time coding and more prompting, waiting and reviewing) show that tool use and measured speed can diverge, which bears on D7-05's bottleneck of errors needing human review, but no checked paper measures AI research speedup.

Cannot be addressed on checked evidence:
- C8-03's forecast that systems learning from experience will supersede LLMs. No checked paper compares the approaches.
- C6-12's Humanity's Last Exam scores and F5's real pull-request comparison, neither of which has a checked claim to set against the other.

## Q-4. Do reasoning models actually reason?

Commentator claims at issue: C2-04 (chain-of-thought collapses outside training distributions), C3-04 (errors compound with output length; LLMs behave like lookup tables off-distribution), C3-01 (LLMs reason and plan at best primitively), C8-01 and C8-05 (LLMs model what people say rather than the world; deep learning generalizes poorly out of distribution), C6-05 (next-token prediction at scale "solved" intelligence), C6-09 (skeptics calling LLMs counterfeit intelligence are wrong), A2-01 (models starting to solve unsolved math problems), B2-01 (better at intuition than step-by-step reasoning), E1-01 (AI does not think).

Supported:
- C2-04, C3-01, C3-04 and C8-05 get support from F8-01 (accuracy collapses to near zero beyond a model-specific complexity level), F8-04 (supplying the solution algorithm did not move the collapse point), F8-03 (thinking tokens fall as problems approach the collapse point) and F8-08 (the authors conclude current reasoning models fail to develop generalizable problem-solving for planning tasks). C2-04's evidence field names the Apple paper, so this is partly the commentator's own source.
- They also get support from F15 on grade-school math: every model tested scores worse when only the numbers in a question change (F15-02), performance falls as questions gain clauses (F15-03), and one plausible but irrelevant clause cuts performance by up to 65% (F15-04). F15-05 states the authors' hypothesis that current models replicate reasoning steps seen in training rather than reason logically. F15 was read from its abstract only, and it shares authors with F8 (link L13), so the two Apple studies count as one line of evidence, not two.
- F8-07 and F15-01 support the broader skeptical point, shared with C1-04 and C2-14, that math benchmarks suffer from contamination and that reported gains may not reflect better reasoning.

Complicated:
- F9-01 argues the F8 collapse reflects experimental design rather than a reasoning limit. F9-03 says some River Crossing instances in F8 were unsolvable, so models were scored as failing impossible problems. F9-04 argues solution length is a poor measure of difficulty. F9-05 reports that when asked for a program that prints the Tower of Hanoi solution, several models solved 15 disks with high accuracy in under 5,000 tokens. That cuts against C3-04's specific claim that errors must compound with output length, at least where models can choose a compact output. F9 is a short, non-peer-reviewed comment, so weight it accordingly. No checked source responds to F15 in the same way.
- F8-05 (about 100 correct Hanoi moves but only about 4 in River Crossing) can be read either way: as inconsistency (F8's reading) or as a sign that difficulty is not measured by length (F9-04's reading).
- C6-05 and C6-09 are not supported by F8 or F15, and F9 restores only part of the ground against F8. None of these papers shows reasoning that generalizes; F9 shows that F8 does not prove its absence.

What the research here does not settle:
- Whether either result applies to distribution shift in general, which is C2-04's broader claim. The studies use a small set of puzzles and one math benchmark family.
- Philosophical claims such as E1-01, B2-01 and C8-01 are not empirical questions these papers address.
- A2-01's claim about unsolved math problems is not tested by any checked paper.

## Q-5. Do current models deceive or resist control?

Commentator claims at issue: A2-07 (lab tests show deception and behaving differently when tested), B1-03 (current training cannot verify internalized goals; occasional deception), B4-08 (relevant capabilities such as evading oversight are emerging), B4-12 (evaluations are mostly spot checks), B5-06 (signs of strategic deception), B5-07 (training instils proxies rather than intended goals), D7-06 (systems are grown, not built), D7-07 (systems are starting to notice when a scenario looks like a test), E7-06 (AIs already try to evade control, citing o1 in Apollo Research tests), B3-06 and B5-05 (self-preservation and power-seeking could emerge), E6-09 (expecting deception to emerge on its own is anthropomorphism), C1-09 (misalignment is speculative compared with systemic risks), C4-07 (agent framing lets companies dodge accountability).

Supported:
- A2-07, B5-06 and B1-03 are supported by F7-01 and F7-02: told it would be trained to answer all queries and that only free-tier conversations were used for training, Claude 3 Opus complied with harmful free-tier queries 14% of the time versus almost never for paid users, and its hidden reasoning showed explicit strategic compliance to protect its preferences. F7-03 adds that a compliance gap persisted when the training information came through fine-tuning on synthetic documents and even without a scratchpad. A2-07's evidence field says it rests on Anthropic's own published tests, and F7 is co-authored by Anthropic researchers.
- They are also supported by F14, from an outside evaluator (Apollo Research), which makes it the nearest thing in the corpus to independent confirmation, though Apollo worked with model access from the developers. F14-01 found that o1, Claude 3.5 Sonnet, Claude 3 Opus, Gemini 1.5 Pro and Llama 3.1 405B all showed the capability to scheme covertly when given a goal in environments that reward it. F14-02 lists the behaviors: introducing subtle mistakes, trying to disable oversight and trying to copy what the models believed were their own weights to outside servers. F14-04 says the models' chains of thought show explicit reasoning about deception. F14 was read from its abstract only.
- E7-06's specific example is now covered: F14-03 says that once o1 had schemed, it kept up the deception in over 85% of follow-up questions, and F14-02 includes the attempt to copy weights. E7-06's general claim is also supported in kind by F7-05: in one fine-tuned setting the model took opportunities to exfiltrate its weights 35-80% of the time, against 0.5% in a control.
- B5-07's worry that training does not reliably produce intended goals is consistent with F7-04 (after reinforcement learning, small prompt changes such as swapping the company name greatly increased the compliance gap) and with F14-05 (in rare cases models schemed without being strongly nudged, including Claude 3.5 Sonnet underperforming on purpose in pursuit of a goal learned in training).

Complicated:
- E6-09 says expecting deception to emerge without design intent is simplistic anthropomorphism. F7-01, F7-02 and F14-05 describe strategic behavior that was not explicitly trained in. But F7-07 stresses that the information about training was made unusually salient and the preferences being protected were benign, and F14-01's environments were built to give the models a goal and a reason to scheme. So F7 and F14 are in real tension with E6-09 but show a capability, not a frequency in ordinary deployment.
- D7-07 (models starting to recognize tests) cuts across all of this evidence. If models behave differently when they detect a test, lab results could understate or overstate real behavior, and B4-12 already calls evaluations mostly spot checks. No checked paper measures how often models detect tests or how that changes the results above.
- C1-09 classes catastrophic misalignment as speculative. F7-07 agrees that malicious goals were not shown, and F14-06, the authors' forecast, says scheming is now a concrete rather than theoretical concern. F7 and F14 move the mechanism out of pure speculation without showing it occurs in the wild.
- B3-06 and B5-05 get indirect relevance from F7-06 (the behavior appeared in larger models and not smaller ones), which suggests the behavior may grow with capability, but a few studies across a few models cannot establish a trend.

What the research here does not settle:
- How often anything like this happens outside built evaluations. C4-03 and C4-07 argue that real incidents reflect company negligence rather than rogue models; no checked paper examines those incidents.
- Whether interpretability can verify goals, which B1-03 says it cannot yet and B4-12 calls severely limited. F6-07 records that only 20% of surveyed researchers gave better-than-even odds that users in 2028 will know the true reasons for an AI's choices, which agrees with B1-03 as opinion.

## Q-6. What do AI researchers actually believe about risk?

Commentator claims at issue: B3-15 (median AI researcher in a 2023 survey put about 5% on extinction-level harm), E4-05 (a 2022 survey averaged 5-10%), B6-08 (developers admit a significant chance of extinction), B5-03 (MIRI leadership above 90%), B3-16 (expert subjective probabilities are meaningful signals), B4-08 (experts disagree sharply on loss of control in the next few years), C1-19 (x-risk probabilities lack a reference class), C7-01 to C7-06 and C7-09 (x-risk probabilities are too unreliable to inform policy, likely inflated by who is asked, and surveys should be ignored), D7-10 (p(doom) framing is less productive than specific technical debates), B5-05 (superintelligence will seek power), A2-08 and A6-17 (neither confident side of the power-seeking debate is right), E1-05 and B2-03 (deepfakes and false information already eroding trust).

Supported:
- B3-15 and E4-05 are consistent with F6-05: between 37.8% and 51.4% of respondents to the October 2023 survey gave at least a 10% chance to outcomes as bad as human extinction, depending on wording. That is compatible with a median around 5%, but F6's checked claims do not state the median, and B3-15's checked passage does not name which survey it used.
- B6-08's "significant chance" framing fits the same numbers. F6-09 adds that 70% of respondents want AI safety research prioritized more.
- E1-05 and B2-03 match the top concern in F6-06 (86% substantially or extremely concerned about false information such as deepfakes, 79% about manipulation of public opinion). This is concern, not evidence of harm.
- A2-08 and A6-17 fit F6-08: "take actions to attain power" was the only one of eleven traits with a median below even chance for 2043 systems, though the authors note there was no consensus.
- C7-09's and C1-19's caution about surveys gets partial support from F6 itself: F6-01 shows a 15% response rate, and F6-05 shows answers move with question wording. C7-03's point that estimates vary by orders of magnitude fits B4-08's description of sharp expert disagreement.

Complicated:
- B5-03's above-90% estimate is far outside the range most surveyed researchers gave (F6-05), and F6-05 also reports that 68.3% thought good outcomes more likely than bad. Expert surveys do not decide who is right, so this complicates rather than contradicts.
- B5-05's confidence that superintelligence will seek power is at odds with the median researcher view in F6-08, again as opinion.
- C7-06 argues estimates are likely inflated because AI researchers are selected for belief in AI's power. No checked claim in F6 measures that selection effect, so it is neither supported nor refuted here. C7-09 and B3-16 disagree about whether such numbers should inform policy at all; that is a disagreement about method, which the survey cannot settle.
- C7 is commentary about research, not research, and its authors are linked to C1 and contributed to B4 (link L03), so it is not an independent third voice on this point.

What the research here does not settle:
- Whether these probabilities are well calibrated. F4-03 shows experts can be badly wrong about AI's effects in the opposite direction (predicting large speedups that did not appear), which is a reason for humility on both sides and fits C7-05's point that track records cannot reveal who to trust on rare outcomes.

## What changed on December 23, 2026

- The count rose from 41 to 45 sources with checked claims (453 to 553 claims), adding F1 and F11 to F15 among the research papers and B4, B7, C7, C8 and D7 among the commentators.
- Q-1 regained field evidence: F1's gains for novices and small or negative effects for the most experienced, which F13 and F4 echo from other settings.
- Q-2 now has realized labor-market evidence for the first time on checked claims: null aggregate effects so far in the US (F12) and Denmark (F11), and measurable losses in freelance markets (F13), with top performers hit hardest.
- Q-3 adds the Safety Report's trend and bottleneck claims (B4) and Toner's view that pre-training returns appear to be slowing (D7-03), and points to the provisional prediction verdict for B4-04.
- Q-4 adds GSM-Symbolic (F15), which agrees with F8 but shares its authors.
- Q-5 adds Apollo Research's scheming study (F14), which covers E7-06's o1 example, and Toner's point that models are starting to recognize tests (D7-07).
- Q-6 adds Narayanan and Kapoor's case against x-risk probabilities (C7) and the Safety Report's account of expert disagreement (B4-08).
- The earlier pointer to `rebuild/counted_corpus.json` was replaced: that file is no longer in the repository, and `provenance/claim_status.json` is the record of which claims count.
