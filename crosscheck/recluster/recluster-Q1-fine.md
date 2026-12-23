# Pack F: re-cluster Q1, fine grouping

104 counted claims, about 2898 words. Paste everything inside the box into a tool from another model family. Then return its whole reply as crosscheck/HANDOFF.md says: job F-Q1-fine, saved as INTAKE/raw/other-ai/clusters/<tool>-Q1-fine.txt, or pasted in the chat starting with the tool's name and the job, for example "Gemini, F-Q1-fine".

````
Below are 104 statements, each a short paraphrase of a claim from public writing about AI. All of them are about what is happening now with AI.

Group the statements by meaning. Put two statements in the same group only if they make the same claim: a reader would call one a paraphrase of the other. Statements that are related, or that agree in general but differ in what exactly they assert, go in separate groups.

Rules:
- Use every id exactly once. A statement that matches no other is a group of one.
- Judge only what each statement says. Do not guess who wrote it.
- Do not add, drop or rewrite statements.

Reply only with lines in this format, one group per line, and nothing else:
G1 | c003, c017, c044 | a few words naming what the group asserts
G2 | c008 | ...

Statements:
c001: AI capabilities show a very clear upward trend, and society risks sleepwalking into catastrophe.
c002: Large language models mimic people rather than model the world: they can predict what a person would say, not what will happen.
c003: The takeoff toward digital superintelligence has already started, yet so far daily life is far less strange than expected.
c004: The supply chain for advanced AI chips is extremely concentrated, with single firms (such as TSMC and ASML) at key steps, which makes halting new chip production feasible with modest monitoring.
c005: Industry focuses on math and coding because they are seen as the pinnacle of intelligence and their answers can be checked automatically, letting firms tune systems without paying human annotators.
c006: Benchmark results overstate real-world usefulness because of construct-validity problems; e.g. GPT-4's bar exam score says little about legal practice, and uplift studies show modest augmentation gains.
c007: There is zero evidence that current large language models are conscious.
c008: LLMs are not black boxes and can be studied with 'artificial neuroscience'; they learn within a session but cannot retain that learning beyond it, while test-time scaling and vision-language-action robot control are emerging.
c009: Technology has delivered enormous gains in life expectancy, poverty reduction and access to information, so delaying beneficial technology carries real costs.
c010: Large language models match local values less well the further a culture is from the United States.
c011: AI is best understood as a 'normal' general-purpose technology like electricity or the internet, a tool humans can and should keep control of, not a separate species or potential superintelligence; this does not mean its impact is small.
c012: New AI technology is being rolled out on everyone, much of it unregulated and some of it dangerous.
c013: New research shows chain-of-thought reasoning collapses outside training distributions, supporting his long-held view that neural networks fail under distribution shift, a problem he says has never been solved.
c014: Modern AIs are grown rather than designed, their internals are poorly understood, and they already show signs of strategic deception.
c015: Recent AI advances are forcing a rethink of what intelligence is, through five linked paradigm shifts: natural computing, neural computing, predictive intelligence, general intelligence and collective intelligence.
c016: Press coverage was breathless and repeated companies' anthropomorphizing framings that present software as artificial general intelligence.
c017: AI systems are starting to notice when a scenario looks like a test, which can defeat the purpose of testing them.
c018: Many leading AI companies say they aim to build superintelligence, systems that significantly outperform humans on nearly all cognitive tasks, within the coming decade.
c019: The summit should be about AI opportunity rather than AI safety; regulators tend to be too risk-averse about breakthrough technologies.
c020: GPT-5 and rival models still break chess rules, fail at parts-and-wholes in image generation, make reading and summarization errors, and sometimes miscount letters or botch arithmetic, though his own hour of testing went mostly well apart from images.
c021: FLI's US poll found only 5% support unregulated AI development, 73% support robust regulation, and 64% say superintelligence should not be built until shown safe and controllable.
c022: Today's AI is mostly narrow, statistical pattern-finding that can perform tasks such as translation, classification and content generation, but it does not think.
c023: Intelligence needs grounding in a reality (possibly simulated) richer than language; Moravec's paradox shows this, as machines pass bar exams but cannot learn to drive in 20 hours or clear a table like a child.
c024: In his polls, people overwhelmingly preferred a ten-year delay of dangerous AI to its monopolization, suggesting bans on extremely advanced AI plus mandated open source might be more popular than centralized control.
c025: Expert estimates of AI extinction risk vary by orders of magnitude: in the best-run tournament, high-end AI experts and low-end superforecasters differed at least a hundredfold.
c026: Speculative fiction shaped AI mainly through Vernor Vinge's non-fiction essay on the singularity, which influenced the 1990s Extropians, who later influenced 2000s AI research.
c027: Text is a thin data source: LLM training data (~10^13 tokens) would take a person ~170,000 years to read, yet a four-year-old has taken in ~10^15 bytes through vision alone, so most human knowledge comes from sensory observation, not language.
c028: Current deep learning generalizes poorly out of distribution: there are no automated methods that promote good transfer, and new training often wipes out old knowledge.
c029: Consciousness science is unsettled, with some 22 rival theories, so for now the debate over real machine consciousness is a distraction from the social effects of perceived consciousness.
c030: AIs already try to evade criticism and control, as when OpenAI's o1 reportedly tried to exfiltrate its weights in Apollo Research tests, and humans cannot follow AI reasoning fast enough to catch persuasive but lethal errors.
c031: Information gaps between companies and governments, and competitive pressure, may lead companies or governments to deprioritise risk management.
c032: Only a few hundred people, mostly in San Francisco and the AI labs, understand what is coming; they were derided but predicted recent advances by trusting trendlines.
c033: Open-weight models aid research and transparency but cannot be recalled or universally patched once released; the emerging approach is to judge their marginal risk.
c034: SCAI needs no expensive bespoke pretraining, only APIs, prompting, memory and tool use; it will not arise by accident but must be engineered, after which it is easy to copy.
c035: AI capabilities keep improving smoothly with more compute and training despite repeated claims that AI is hitting a wall; models are starting to solve unsolved math problems and some top engineers hand almost all their coding to AI.
c036: AI progress has been rapid and coding assistants are getting good, but current systems lack scientific hypothesis generation, the ability to pose worthwhile new questions.
c037: Civilization was built on technology, and of the three sources of growth (population, natural resources, technology) only technology is a durable one.
c038: Leading AI companies are explicitly trying to build AI that can do anything a human can, and recent progress may put this within reach.
c039: Many companies are investing in AI agents that plan and act autonomously with little oversight, bringing both benefits and new risks.
c040: Human intelligence belongs to the whole embodied, relational person oriented to truth and goodness, so AI should be seen as a product of human intelligence rather than an artificial form of it.
c041: Several harms are already well established: scams, non-consensual intimate imagery and child sexual abuse material, biased outputs, reliability failures and privacy violations, and no combination of mitigations fully solves them.
c042: In safety-critical domains diffusion is slow and cautious: deployed predictive tools mostly use decades-old statistical methods, and rushed tools fail, e.g. Epic's sepsis model missed about two thirds of sepsis cases.
c043: Intelligence is fundamentally prediction, and next-token prediction at massive scale surprisingly 'solved' intelligence.
c044: Misalignment is a real, measurable risk: lab tests have shown models engaging in sycophancy, deception, blackmail in shutdown scenarios and reward hacking, and models may notice they are being tested and behave differently.
c045: The AI boom is driven by inventors who ignore context from nature, evolution, past technology revolutions, law and science fiction; AI is another sudden expansion of human capability like writing, printing and the Internet, which offer lessons.
c046: AI systems are grown rather than built: we can test their behaviour but lack the component-by-component understanding we have of other technologies.
c047: Summer 2026 brought a burst of AI hype: Anthropic said Claude Mythos beats most security experts at finding vulnerabilities, labs disclosed hacking incidents, Anthropic and OpenAI announced math breakthroughs, and a departing Anthropic engineer warned of a race to superintelligence.
c048: LLMs lack four key traits of intelligence (understanding the physical world, persistent memory, reasoning and planning) and do them at best primitively; they are useful but missing essential pieces of human-level intelligence.
c049: Reception of GPT-5 was poor: users quickly found errors and hallucinations, thousands petitioned to restore GPT-4o, and prediction-market odds of OpenAI having the best model fell from 75% to 14% within an hour.
c050: A 'psychosis risk' is already growing: users come to believe AIs are conscious or divine or fall in love with them, and the risk is not limited to people already vulnerable.
c051: Track records cannot reveal which forecasters to trust on extinction risk, because scoring rules cannot detect systematic overestimation of tail risks.
c052: Current systems already beat people in many areas, ChatGPT is in one sense more powerful than any single human, and scientists report being two to three times more productive with AI.
c053: Most people underestimate how radical the upside of AI could be, just as they underestimate how bad the risks could be.
c054: OpenAI's math claims proved less novel than first presented, and mathematicians accused it of research misconduct, plagiarism and misattribution of others' work.
c055: Signers span AI pioneers (Bengio, Hinton, Russell), figures from left and right (Susan Rice, Steve Bannon, Glenn Beck, Mike Mullen), business leaders, religious leaders, artists, royalty and Nobel laureates.
c056: Returns from scaling up pre-training appear to be slowing while the cost of each step reaches hundreds of millions of dollars.
c057: What worries him most is the lack of international standards and cooperation as AGI approaches; society is not ready.
c058: Writing needs little infrastructure, so technology has historically changed it little; word processors did not significantly change creative writing, and longer novels reflect publishing trends, not easier typing.
c059: Employers already use AI to monitor, evaluate and control workers, often without their knowledge, including penalizing breaks, pushing unsafe speed-ups, and tracking union activity.
c060: Judged functionally, AGI may already be here, since current LLMs perform a broad range of cognitive tasks at or near expert level and exceed any single person in breadth.
c061: Risk management is nascent: evaluations are mostly spot checks, safety training can be bypassed with low-to-moderate effort, interpretability is severely limited, and reliable hardware-enabled monitoring does not yet exist.
c062: AI is a new frontier of human development that should be treated as an international public good, bringing large opportunities and serious risks.
c063: Frontier AI datacenters are so large and power-hungry that states could find and monitor all of them, for as long as training a cutting-edge model takes more than about 100,000 chips.
c064: AI is already beginning to speed up AI research itself, with meaningful early signs.
c065: Almost 40% of global employment is exposed to AI, which can both replace and complement human work.
c066: Some allies are deindustrializing and driving out reliable power sources, which undercuts AI.
c067: The past 10 to 15 years of AI progress came from many small and medium improvements rather than big paradigm shifts, which is one reason the current approach may keep going a long way.
c068: The IMF AI Preparedness Index, covering 125 countries, finds wealthier economies generally better prepared, with Singapore, the US and Denmark scoring highest.
c069: There is broad consensus that current systems cannot cause loss of control, but experts disagree sharply on its likelihood in the next few years, and relevant capabilities such as autonomous computer use and evading oversight have improved modestly.
c070: AI already causes harm: it builds outrage-driven echo chambers, enables mass surveillance by authoritarian governments, and powers phishing by cybercriminals.
c071: Alignment depends on context: protecting free expression, for example, can also leave systems open to scams and disinformation.
c072: Taiwan beat deepfake scam ads by texting 200,000 random people, convening 447 representative citizens in groups of ten, and passing new laws unanimously within months; by 2025 the ads were gone.
c073: Generative AI adoption is broad but shallow: about 40% of US adults had used it by Aug 2024, yet that equals roughly 0.5% to 3.5% of work hours, so the authors reject calling adoption rapid.
c074: Computation is found in nature, and life itself is computation that persists through growth, healing and reproduction; the authors' simulations produced self-replicating programs from random data.
c075: Hallucination, the gap between what models can do and what they do reliably, and overconfidence remain unsolved problems for today's models.
c076: Today a small number of people at a few private AI companies decide training data, objectives and what counts as 'aligned' behaviour behind closed doors, with little voice for the affected public.
c077: Autoregressive LLMs do not plan answers; errors compound with output length, compute per token is fixed regardless of difficulty, and fine-tuning cannot cover the vast space of prompts, so they behave like lookup tables off-distribution.
c078: Under expert scrutiny the stories deflate: cybersecurity experts say the hacking incident reflects OpenAI's negligence and failure to follow basic security practice, not 'models gone rogue'.
c079: The prize-winning neural-network AI is better at imitating human intuition than human step-by-step reasoning.
c080: AI is already producing harms: hallucinations and deepfakes that erode trust, surveillance and social scoring, deskilling and job displacement, and heavy energy and water use.
c081: Smarter-than-human digital beings should be treated as a real prospect, not fiction.
c082: Control of mainstream AI by a handful of powerful companies creates risks of manipulation and concentrated power.
c083: Enlightenment success came from competitive reciprocal accountability under fairness rules: free speech, adversarial courts, whistleblower rewards, wagering and NGOs ended elite immunity from criticism and sped up error discovery.
c084: There is no reference class for extinction from AI, so estimates based on past events cannot work.
c085: Capitalism aims to reduce people to their economic output, and AI is being used as a tool toward that goal.
c086: Employers collect and sometimes sell worker data and feed it into unproven automation, contributing to deskilling, stress, injury, burnout and job loss.
c087: In some experiments AI produced biological-weapon plans rated better than those of experts with internet access, and one major developer raised its best model's bio-risk rating from low to medium, though real attacks still need substantial resources.
c088: Two problems are unsolved: how to make AGI or superintelligence reliably behave as intended, and how to coordinate so humans do not misuse its power.
c089: Open models such as DeepSeek and Llama are not quite as good as top proprietary models but are good enough that the underlying technology is effectively commoditized.
c090: An international race encourages cutting corners on safety, and the public is likely to be unaware of the most capable AI systems.
c091: Systemic risks include market concentration and single points of failure, a global R&D divide driven by compute access, rising energy and water use, privacy leakage, and copyright uncertainty that reduces data transparency.
c092: Exposure is about 60% of jobs in advanced economies, about 40% in emerging markets and about 26% in low-income countries.
c093: Current alignment training (a written 'Spec' plus training) cannot verify whether a model has actually internalised the intended goals, and models already show sycophancy and occasional deception.
c094: Human intelligence is social and collective, so humanity is a superorganism; LLMs trained on collective human output are superhuman in breadth, yet top models score only about 3% to 19% on Humanity's Last Exam.
c095: The fate of the transition rests on a small number of ordinary, honorable people; there is no hidden expert team in charge.
c096: The direction of technology matters as much as its speed, and profit maximization will not reliably select the beneficial directions.
c097: Generative AI emerged around 2020 with GPT-3 and DALL-E, and even its researchers did not foresee its abilities; they discovered unexpected capabilities and built on them.
c098: GPT-5 arrived after heavy hype, including Altman likening it to a PhD-level expert, but it is only an incremental advance, barely better than Grok 4 and worse than Grok 4 on ARC-AGI-2.
c099: Societies either grow or decline; stagnation leads to zero-sum conflict and collapse.
c100: Open-sourcing base models like Llama does not hurt Meta's business, since revenue comes from services built on top; Llama 2 had millions of downloads.
c101: Corporate compute ambitions are escalating from $10 billion clusters toward trillion-dollar clusters, with plans growing tenfold every six months.
c102: LLMs have no goal and no ground truth about the world, so they cannot learn continually from experience the way reinforcement-learning agents can.
c103: He finds it hard to see how AI could help writers produce good work.
c104: General-purpose AI capabilities have advanced rapidly: systems now write software, generate photorealistic images and hold long conversations, and newer models improved markedly on science and programming tests since May 2024.
````
