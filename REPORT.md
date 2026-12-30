---
id: ARTIFACT-REPORT-001
type: artifact-record
status: candidate
title: "Comparing what people are saying about AI: a working pilot of David Brin's proposal"
path: REPORT.md
provenance:
  created_by: agent
  transformation: records/TR-REPORT-001.yaml
---

> **Candidate.** Agent-written from the pilot's results; not accepted by the author. Findings are claims about this corpus.
>
> **Limits to keep in mind:** every count and every statement uses only claims whose supporting passage was confirmed on the page (<!--n:claims_counted-->706<!--/n--> of <!--n:claims_total-->801<!--/n-->); claims from PDF sources are set aside until saved copies are checked, and <!--n:sources_no_checked-->5<!--/n--> sources contribute nothing yet. No person has yet checked whether the confirmed passages actually support the claims, or what the extraction missed. Every role ran on one model family (Claude), so independence across vendors is untested. The author's decision records await his signature.

# Comparing what people are saying about AI: a working pilot of David Brin's proposal

Prepared December 19, 2026. Built with Claude (Anthropic) for Steve Gibbons, following David Brin's suggestion that several AIs be used to compare recent human writing about the AI boom and then critique each other's appraisals. Sean R. Shealy suggested, in public discussion of Brin's post, giving the AIs different jobs, keeping disagreements and tracking predictions.

## Summary

David Brin proposed that AIs compare recent books and speeches about the AI boom on five questions: what's happening, where it's heading, proposals for least-bad outcomes, how the authors criticize each other, and how original each is. He worried that one AI summary would be "almost as dangerous as useful," and hoped that several, set against each other, might let real wisdom emerge.

This pilot tests that idea on <!--n:sources_total-->63<!--/n--> public sources: <!--n:sources_commentator-->48<!--/n--> essays, speeches, testimony, reports and open letters from 2023 to 2026, plus <!--n:sources_research-->15<!--/n--> research papers and reports. It uses no book text. Instead of several identical summarizers, it gives each AI worker a different job: five extractors each read a different slice of the sources, then separate workers mapped disagreements, challenged assumptions, checked claims against research, looked for historical parallels, and grouped claims so that originality could be counted mechanically. <!--n:sources_no_checked-->5<!--/n--> of the sources, all read as PDFs, have no claims that have passed the quote check yet, so this report says nothing about what they argue.

What came out:

- **Most checked claims are rare in this corpus, which is not the same as new.** Of the <!--n:commentator_counted-->597<!--/n--> commentator claims whose supporting passage was confirmed on the source page, <!--n:single_source-->327<!--/n--> (<!--n:single_source_pct_1dp-->54.8<!--/n--> percent) are made by only one voice in this corpus: one author, with a person or organization behind two sources counted once (Bengio's essay and the Safety Report he chaired; MIRI and its leaders' book pages). This replaces the earlier figure of <!--n:single_source_v1-->434<!--/n--> (<!--n:single_source_pct_v1_1dp-->72.7<!--/n--> percent). The earlier figure mixed two methods: the Phase 1 claims were grouped against each other, but claims from sources added later were only joined to existing groups by hand, so most of them stayed alone. On December 23 every counted claim was regrouped in one pass, ignoring when its source was added (results/RECLUSTER_ONEPASS.md). On the Phase 1 sources alone the share barely moves, from 62 to <!--n:single_source_pct_phase1-->60<!--/n--> percent (<!--n:single_source_phase1-->246<!--/n--> of <!--n:commentator_counted_phase1-->408<!--/n-->), so the drop comes from the later claims finding partners. Both groupings were made by Claude, and they agree only moderately (an adjusted Rand index of 0.35 to 0.49 across the four questions); the one-pass grouping is also coarser, merging some claims the earlier one kept apart. So 55 percent is one reading within a range, not a settled number. Two automated checks with public models could not test it: a text-similarity model grouped claims by subject rather than by what they assert, and an inference model found no pair of these long claims that it judged to say the same thing (results/SIMILARITY_GROUPS_EMBED.md, results/CLAIM_ENTAILMENT.md). A blind regrouping by another model family has not been run yet. Counting by exact author only gives <!--n:single_source_pct_exact-->55<!--/n--> percent; looser links (advisers and signatories, then shared employers) give <!--n:single_source_pct_linked_t2-->55<!--/n--> and <!--n:single_source_pct_linked_t3-->56<!--/n--> percent, all shown so readers can check the choice (results/LINKED_VOICES.md). Only <!--n:shared_3plus-->31<!--/n--> claim groups are made by three or more authors, and only <!--n:shared_3plus_3groups-->15<!--/n--> of those span three or more viewpoint groups, so the repetition Brin worries about is real but concentrated in a few themes. Whether a rare claim is also original or useful is a separate judgment for people.
- **The most widely shared claims** are each made by five voices: "AI will soon automate AI research itself" (Amodei, Altman, Aschenbrenner, Hassabis and Wiblin), "AI could concentrate power and entrench autocracy or elites" (Amodei, AI 2027, López-Portillo, Vertesi and colleagues, and Buterin, from four viewpoint groups), "AI will reshape work more than replace workers" (Altman, Hassabis, Narayanan and Kapoor, Vance and Ghosh) and, among criticisms, "AI companies cannot be trusted to regulate themselves" (Hinton, Bengio, MIRI, the Future of Life Institute statement and the AFL-CIO). One more claim spans four viewpoint groups: "models remain unreliable, with errors, hallucination and sycophancy" (Sutskever, El Louadi and Ben Romdhane, Marcus and Toner). These groups come from the one-pass regrouping above; under the earlier grouping no claim had more than four voices.
- **The most valuable findings are premises that opposing camps share,** which head-to-head debate between them would never surface. Doomers and boosters both assume that enough intelligence quickly overwhelms physical and institutional limits, and differ only on whether that ends well. Safety advocates and lab leaders both rely on tests run by the labs, or by outside evaluators working with lab access, for their evidence of danger.
- **Nearly everyone endorses "transparency", but they mean different things.** The kind with the widest support in checked claims is developers disclosing capabilities, testing and incidents (Amodei, Bengio, and Narayanan and Kapoor, from three viewpoint groups). Others want AI decisions explained to the people they affect (the AFL-CIO, and Brin for AIs explaining their choices), model rules published (Tang), AI use disclosed (the Vatican) or companies' usage data shared with researchers (the Budget Lab at Yale). No checked claim asks for disclosure of training data or commercial terms, open model weights are disputed rather than agreed, and no checked claim weighs transparency's costs, though sources still set aside might.
- **The sharpest split is on timelines.** Amodei, Altman, Aschenbrenner, the AI 2027 authors and MIRI expect transformative AI within a few years; Narayanan and Kapoor, Marcus, LeCun, and Gebru and Bender do not. Amodei's suggestion that 10 to 20 percent annual GDP growth may be possible has no checked economist's estimate set against it yet, because Acemoglu's paper is set aside pending a check of its PDF.
- **Research on jobs finds gains and losses in narrow settings, and no broad disruption yet.** Support agents given an AI assistant resolved about 15 percent more issues per hour, about 30 percent for the least experienced (Brynjolfsson, Li and Raymond). Freelancers in AI-exposed writing and image work saw about 2 percent fewer contracts and 5 percent lower earnings, with the best-rated losing most (Hui and Reshef). Yet the US labor market showed no discernible disruption in the 33 months after ChatGPT (the Budget Lab at Yale), and Danish chatbot adopters saw no change in earnings or hours through 2024 (Humlum and Vestergaard). Measured AI task length has doubled about every 7 months, while the one controlled trial of experienced developers found them 19 percent slower with AI. The paper behind the much-cited fall in young workers' jobs ("Canaries") is still set aside pending a check of its PDF.
- **Fiction often imagined it first.** A separate stream of 14 works of fiction and speculative essay shows that many current proposals resemble ideas already stress-tested on the page. Resemblance is not influence: the commentators rarely say where an idea came from, so this pilot cannot show who took what from whom. Forster's "The Machine Stops" (1909) describes a collapse that needs no machine agency at all, only human dependence, a failure mode almost no commentator addresses.
- **Brin's own "reciprocal accountability" proposal is distinctive.** No other source in the corpus proposes rival AIs that watch and denounce each other. Its sharpest challenge comes from Vitalik Buterin's argument that a balance of many AIs is likely unstable, and nobody in the corpus answers it.

**How far to trust the numbers.** Every count and every statement in this report uses only claims whose supporting passage was found on the source page and confirmed with a mechanical text check: <!--n:claims_counted-->706<!--/n--> of <!--n:claims_total-->801<!--/n--> claims overall, including <!--n:commentator_counted-->597<!--/n--> of <!--n:commentator_total-->677<!--/n--> commentator claims. The research papers on arXiv were checked on arXiv's own pages on December 19, 2026. The <!--n:claims_set_aside-->95<!--/n--> claims left out come mostly from <!--n:sources_no_checked-->5<!--/n--> PDF sources with no checked claims at all (Acemoglu, Brynjolfsson, Chandar and Chen's "Canaries" paper, Toner's testimony, the UN advisory body's report, and Humlum and Vestergaard's labor-market paper), plus the claims from Hinton's 2025 talk and a few single claims elsewhere. They wait for saved copies to be checked; none of them has an official web edition of the same text. Two sources were set aside the same way until December 22: the International AI Safety Report, whose 15 claims were confirmed on the report's own web edition, and Brynjolfsson, Li and Raymond's "Generative AI at Work", whose 8 claims were confirmed on the authors' version on arXiv. Their claims, and those of the nine sources added on December 22, enter every count, and the findings below were rebuilt on December 23 to draw on them. Where leaving them out creates a gap a reader should know about, this report says so. Earlier drafts gave counts and findings before this check; those are superseded.

This is a briefing for human readers, not a scorecard: it lays out claims, disagreements and evidence so people can judge them, and it does not rank authors or declare winners.

**Brin's own frame.** This pilot tests David Brin's proposal, using his five questions, and Brin is also one of the <!--n:sources_commentator-->48<!--/n--> commentator sources and the author of one of the 14 works of fiction. Findings about his work, above all that his "reciprocal accountability" proposal is distinctive, come from a process built around his idea and should be read with that in mind.

**Two hypotheses, tested to different degrees.** The pilot bears on two separate claims. The first is Brin's: several AIs with different jobs, set to critique each other, give a more useful synthesis than one AI. That is not tested yet, because every role ran on one model family (Claude); the packs for other families are ready but not run. The second is the method's: a governed, provenance-preserving process (here, a LORE deployment) can make AI-generated analysis inspectable without handing final authority to the machines. The pilot gives some evidence for the second, in that every count can be traced to checked passages and named transformations, but it does not yet show that the analysis is accurate: people haven't checked whether the passages support the claims.

Everything here, including the source list, every extracted claim, each worker's instructions and full results, is in a public GitHub repository: https://github.com/steve-gibbons/ai-perspectives-public

## How it was done

1. **Sources.** <!--n:sources_commentator-->48<!--/n--> commentator sources chosen for range of viewpoint, in five groups: (A) lab leaders and accelerationists, (B) safety and existential-risk voices, (C) skeptics and "normal technology" voices, (D) economics, labor and US policy, (E) non-US, pluralist and religious voices, plus Brin himself. A sixth group (F) holds <!--n:sources_research-->15<!--/n--> research papers and reports on the empirical questions the commentators argue about most (three labor studies were added on December 22 under the draft source-selection rules). Also on December 22, <!--n:sources_added_ext-->19<!--/n--> sources (<!--n:sources_added_ext_ids-->A7, A8, B7, B8, B9, B10, C7, C8, C9, C10, D7, D8, D9, D10, E8, E9, E10, F14, F15<!--/n-->) were added from four new public streams: posts on authors' own blogs, an interview transcript published by its host, a book's free companion pages, and preprints labeled as not peer reviewed. They are a fresh run against the frozen Phase 1 baseline: Phase 1 cluster numbers are unchanged, and each new claim either joins an existing cluster or starts a new one (tools/multi_ext.py). Each source's link, date and the reason it was picked are in the source list at the end.
2. **Extraction by slice.** Five AI workers each read one group's sources in full where possible and wrote down each author's claims on the five questions, with short quotes, the author's own hedging, any dated predictions, and the evidence offered. A sixth did the same for the research papers.
3. **Different jobs, not identical summaries.** Separate workers then took the whole set with one job each: a disagreement mapper and prediction tracker, an assumption challenger, a historical-parallels finder, a research-versus-commentary checker, and a claim clusterer.
4. **Single-source claims counted, not judged.** The clusterer grouped claims that assert the same thing. A script then counted how many voices make each claim: one author, with a person or organization behind two sources counted once. A claim made by only one voice is a single-source claim. That measures rarity within this corpus, not novelty, truth or importance; whether a rare claim is also original and useful is left to human readers.
5. **Quote before counting.** A claim enters any count, and any statement in this report, only when a supporting passage has been found on the source page and confirmed by a mechanical text check. The role outputs were rebuilt from checked claims only.
6. **Disagreement kept, not resolved.** No worker was asked to reach a verdict. Minority positions are kept visible on purpose.

## Question 1: What's happening now

**Broad agreement (claims shared across groups):**

| Claim | Who makes it |
|---|---|
| Capabilities keep advancing fast, with no wall in sight | Amodei, Bengio (and the Safety Report he chaired), Wiblin, Mollick |
| Models remain unreliable: errors, hallucination, sycophancy | Sutskever, El Louadi and Ben Romdhane, Marcus, Toner |
| AI is already causing concrete harms: scams, deepfakes, surveillance | Hinton, the Safety Report, Nyamnjoh and Timcke, the Vatican |
| The science of evaluating and aligning AI is immature and cannot yet verify models | AI 2027, Bengio, Toner |
| Current models have already shown misaligned or unauthorized behavior | Amodei, Rodriguez, Brin |
| AI is starting to speed up or improve itself | Altman, Zuckerberg, Toner |
| Control of AI is concentrating in a few companies | Vertesi, boyd, Taylor and Shestakofsky; the Vatican; Tang |
| Current models generalize poorly beyond their training | Sutskever, Marcus, Sutton |

Rows are the one-pass claim groups with three or more voices (results/shared_claims.md). They replace a table built on the earlier grouping.

**Disputed:**

- Whether current systems understand anything. LeCun, the Vatican and Sutton say they lack essential parts of intelligence (Sutton: language models predict what a person would say, not what will happen); Agüera y Arcas and Manyika argue next-token prediction at scale "solved" intelligence, and Altman says ChatGPT is in one sense already more powerful than any human who has ever lived.
- Whether scaling is running out. Amodei and Bengio see no wall. Toner says returns from scaling up pre-training appear to be slowing as each step costs hundreds of millions of dollars, though progress has come from many small improvements that could keep coming. Sutton expects systems that learn from experience to supersede language models altogether.
- Whether adoption is fast or slow. Narayanan and Kapoor say real-world use is broad but shallow, a small share of work hours; lab leaders describe an accelerating takeoff that "has already started" (Altman).
- Whether the hype is the story. Gebru and Bender (September 2026) argue that a summer of dramatic lab announcements deflated under expert scrutiny; Marcus calls GPT-5 "overdue, overhyped and underwhelming."

**What only one source noticed (examples):** Gebru and Bender's point that industry chases math and coding partly because answers can be checked automatically, so systems can be tuned without paying human judges. Audrey Tang's finding that language models match local values less well the further a culture is from the United States. The AFL-CIO's documentation of AI already used to monitor and discipline workers. The Safety Report's point that open-weight models cannot be recalled or universally patched once released.

## Question 2: Where it's heading

**Timelines split the corpus most sharply.** Amodei (powerful AI "as early as 2026"), Altman, Aschenbrenner (AGI by 2027 "strikingly plausible"), AI 2027 and MIRI expect transformative AI within a few years. Narayanan and Kapoor, Marcus, LeCun, and Gebru and Bender do not. Hassabis sits between (five to ten years), as do Bengio, who calls AGI within a few years plausible but uncertain, and the survey of AI researchers, which gives a 10 percent chance that machines outperform humans at every task by 2027 and 50 percent by 2047. The Safety Report calls the pace deeply uncertain. Toner treats runaway self-improvement as a wait-and-see question that turns on bottlenecks such as human review, research judgment and real-world experiments, but expects highly autonomous, general systems to be the default outcome if they are technically possible. Sutton calls succession to digital intelligence inevitable, with good outcomes possible as well as bad.

**Growth:** Amodei suggests 10 to 20 percent sustained annual GDP growth may be possible. Georgieva (IMF) declines to give a net number, saying the net effect is hard to predict. The corpus's macroeconomic estimate (Acemoglu) is set aside pending a check of its PDF, so no checked figure stands against Amodei's.

**Jobs:** Amodei says AI could displace half of entry-level white-collar jobs in one to five years, because AI is "a general labor substitute for humans", though he says this is not yet happening; MIRI says comparative advantage fails, as it did for horses. Hassabis, Narayanan and Kapoor, and Vance expect mainly augmentation. Georgieva puts almost 40 percent of global employment exposed to AI, with half of exposed jobs in advanced economies possibly facing lower demand. The checked research so far finds no broad displacement: no discernible disruption in the US labor market in the 33 months after ChatGPT (the Budget Lab at Yale) and no change in Danish adopters' earnings or hours (Humlum and Vestergaard). The losses it does find are in freelance writing and image work (Hui and Reshef), who expect them to persist and possibly spread. Humlum and Vestergaard, and the Yale team, both warn against reading falls in early-career jobs as AI displacement. The paper that reported a 19 percent employment gap for young workers, cited in earlier drafts, is still set aside pending a check of its PDF.

**Risk:** MIRI says that with current understanding the expected outcome of building superintelligence is human extinction, and its leadership puts the risk above 90 percent without an aggressive policy response. Bengio cites a 2023 survey in which the median AI researcher put about 5 percent on extinction-level harm, and the Grace survey found that between 38 and 51 percent of researchers gave at least a 10 percent chance to outcomes as bad as extinction, depending on wording. Narayanan and Kapoor call such probabilities unviable because there is no useful reference class. In a 2026 newsletter they add that, in the best-run forecasting tournament, high-end AI experts and low-end superforecasters differed at least a hundredfold, and that the estimates are likely inflated because the people making them are selected for worry about AI. The Safety Report finds broad consensus that current systems cannot cause loss of control, and sharp disagreement on its likelihood in the next few years. (Hinton's figure from a 2025 talk, cited in earlier drafts, is set aside with the rest of that talk.)

**Consciousness:** Suleyman expects AI that convincingly seems conscious to be buildable with today's technology plus some that will mature over the next two to three years, from ordinary APIs, memory and prompting, and warns of a growing "psychosis risk" among users. Brin expects AIs to feign sapience convincingly before any real sapience.

## Question 3: Proposals for least-bad outcomes

**Proposals several groups share:**

| Proposal | Who proposes it |
|---|---|
| Safety nets and fair sharing of AI's gains | Amodei, Hassabis, Narayanan and Kapoor, Georgieva (IMF) |
| Evidence-driven regulation that starts with developers disclosing capabilities, testing and incidents | Amodei, Bengio, Narayanan and Kapoor (other kinds of transparency are listed below the table; absent rather than opposed in Andreessen and Vance) |
| Defensive acceleration and resilience | Amodei, Narayanan and Kapoor, Buterin |
| Secure a democratic lead and deny adversaries advanced chips | Amodei, Aschenbrenner, Vance |
| Extend AI capacity and benefits to developing countries | Amodei, IMF, China's action plan |
| Solve alignment first | Altman, Hinton, El Louadi and Ben Romdhane |
| Keep people thinking for themselves | Rodriguez, Chiang, the Vatican |
| Use AI to assist workers rather than replace them | AFL-CIO, Vatican |
| Develop common international standards | Hassabis, China |
| Support diverse open models and open ecosystems | LeCun, China |

The first seven rows have three or more voices; the last three have two, from different viewpoint groups. All come from the one-pass regrouping. Two rows of the earlier table, keeping companies legally answerable (AFL-CIO, Vatican) and keeping AI widely distributed (Altman, LeCun, China), split into narrower groups in it.

**Proposals that directly conflict:** a worldwide prohibition on superintelligence until it is proven safe (MIRI, the Future of Life Institute statement) against accelerating development as a moral duty (Andreessen: deaths AI could have prevented are "a form of murder"). The prohibition also meets Narayanan and Kapoor's argument that governments should not restrict AI on extinction-risk grounds at all, but should pick policies that help across the whole range of risk estimates. Open release of model weights (LeCun, Narayanan and Kapoor) against restricting future open models (Bengio). Rules designed around uses and deployers (Narayanan and Kapoor) against laws aimed at frontier developers (Amodei's transparency laws, Bengio).

**What "transparency" covers.** Agreement on the word hides different demands. Sorted by what would be disclosed, and to whom, from checked claims only:

| What is disclosed | To whom | Who asks for it |
|---|---|---|
| Capabilities, safety testing, concerning behavior and incidents | The public and government | Amodei (system cards; transparency laws such as SB 53), Bengio (capabilities), Narayanan and Kapoor (incident reporting) |
| Wrongdoing and harms, through protected whistleblowers | Regulators and the public | Narayanan and Kapoor, the AFL-CIO |
| The reasons for a decision about a person, with review and appeal | The person affected | The AFL-CIO; Brin, for AIs explaining their moral choices; China's action plan asks for traceability of AI services |
| The rules a model is trained to follow | The public | Tang (published model specifications) |
| That AI was used | Readers and users | The Vatican (which also asks those who share AI content to verify it) |
| Logs of community-run assistants | Citizen overseers | Tang |
| How AI is actually used, by individuals and firms | Researchers | The Budget Lab at Yale (a research group, not a commentator) |

Not in any checked claim: disclosure of training data, of model weights as a transparency measure (open weights are argued over as a security and openness question, between LeCun and Bengio), or of commercial terms. Calling this a consensus overstates it: the first row has support from three viewpoint groups, the next two from two each, and the last three from one source each. The rows can also pull against each other and against security: Aschenbrenner wants weights and algorithmic secrets locked down, and Bengio prefers controlled researcher access to open release.

**Measure first.** Several of the newer sources ask for better evidence before policy: the Safety Report's "evidence dilemma" (acting early on thin evidence may be wasted, waiting may leave society unprepared), with early-warning systems as a middle path; Narayanan and Kapoor's case for forecasting only measurable milestones; the Yale team's call for AI companies to share usage data and for researchers to say in advance where they expect effects; and Humlum and Vestergaard's call for statistical agencies to link records with surveys. No source says who would run such a system.

**Distinctive proposals worth a look:**

- Tang: citizen "alignment assemblies" and bridging tools like Community Notes, based on Taiwan's response to deepfake scam ads, which began with 200,000 random text messages asking citizens what to do together.
- Bengio: competing non-profit evaluators and multistakeholder boards for labs, so oversight does not rest on companies' own word. (Toner's testimony, which earlier drafts drew on here, is set aside pending a check of its PDF.)
- Buterin: favor defensive, decentralizing technologies ("d/acc"), and his polling finding that people prefer a ten-year delay of highly advanced AI to its monopolization.
- Brin: give top AIs individual identities so each can be held accountable, and reward them for exposing each other's faults.
- MIRI's leaders, in their book's companion pages: a halt is enforceable because single firms such as TSMC and ASML control key steps in chipmaking, and frontier datacenters are large enough for states to find and monitor.

## Question 4: How they criticize each other

<!--n:criticisms_counted-->152<!--/n--> of the <!--n:claims_counted-->706<!--/n--> checked claims are criticisms, from <!--n:criticisms_sources-->46<!--/n--> sources. Most target categories ("AI companies", "doomers", "skeptics") rather than named people or specific arguments.

| Target | Criticisms | From how many sources |
|---|---|---|
| AI companies and Big Tech (profit motive, security, hype, self-governance) | 28 | 16 |
| Doomers, pause advocates, fast-takeoff worldview | 20 | 12 |
| Skeptics and slow-impact views | 13 | 9 |
| Accelerationists and techno-optimists | 7 | 5 |
| The US-China race argument (either side) | 6 | 6 |
| Regulators and the precautionary principle | 6 | 4 |
| Claims that AI is already taking jobs | 3 | 2 |

Direct hits between authors in the corpus are rare and one-way: Amodei on the LeCun-style view that AI only follows instructions, Buterin on Andreessen, Marcus on Altman, Agüera y Arcas and Manyika on Suleyman's AGI test, Narayanan and Kapoor on surveys of AI researchers' risk estimates such as the Grace survey, and, among the research papers, Lawsen on the Apple reasoning study and Humlum and Vestergaard on readings of the "Canaries" job data. None of the targets replies in their own text (the Apple study predates Lawsen's comment), so the corpus contains no actual exchange, only parallel monologues. That is itself an argument for Brin's proposal: a reciprocal-critique process would create the exchange that the authors aren't having.

Several sources criticize both extremes at once: Amodei (instruction-following dismissals and first-principles doom), Hassabis (confident doomers and confident dismissers), Gebru and Bender (boosters and doomers), Aschenbrenner (doomers and e/acc), and Brin (giddy optimists and glowering doomers). Two institutional documents, the IMF piece and China's action plan, criticize no one, and neither do most of the research papers; the exceptions are the methods dispute over the Apple study and two labor studies that push back on claims that AI is already taking jobs.

## Question 5: Single-source claims, counted mechanically

Claims were grouped by meaning, then counted by how many authors make each one (Amodei's two essays count as one voice, and so do Bengio's essay and the Safety Report he chaired, and MIRI and its leaders' book pages). Only claims that passed the quote check are counted. The groups are the one-pass regrouping of December 23 (results/RECLUSTER_ONEPASS.md). Under the earlier grouping this table read 418, 43, 15 and 4, with <!--n:single_source_v1-->434<!--/n--> single-source claims (<!--n:single_source_pct_v1_1dp-->72.7<!--/n--> percent).

| Authors making the claim | Claim groups |
|---|---|
| 1 | <!--n:clusters_1_author-->271<!--/n--> (<!--n:single_source-->327<!--/n--> single-source claims) |
| 2 | <!--n:clusters_2_authors-->57<!--/n--> |
| 3 | <!--n:clusters_3_authors-->17<!--/n--> |
| 4 | <!--n:clusters_4plus_authors-->14<!--/n--> |

**Sensitivity to the counting rule.** This is one of three sensitivity tests of the single-source share: to who is in the pool (results/POOL_SENSITIVITY.md), to how claims are grouped (Claude's own one-pass regrouping, results/RECLUSTER_ONEPASS.md, which moved the share from 72.7 to 54.8 percent and agrees only moderately with the earlier grouping; the blind regrouping by other AI families, crosscheck/JOBS.md, is not yet run), and here to what counts as one voice. Some sources share a person, an organization or an employer, so one voice can be counted as two authors. The register (provenance/linked_voices.csv) records each link with its public source, and results/LINKED_VOICES.md shows every linked pair under four measures, marked with Harvey balls. The single-source count under each measure, each one including those above it:

| Measure | Single-source claims | Share |
|---|---|---|
| ● Exact author only | <!--n:single_source_exact-->327<!--/n--> | <!--n:single_source_pct_exact-->55<!--/n-->% |
| ◕ Also the same person or organization (the rule used in this report) | <!--n:single_source-->327<!--/n--> | <!--n:single_source_pct-->55<!--/n-->% |
| ◑ Also advisers, co-chairs, signatories and shared panel members | <!--n:single_source_linked_t2-->331<!--/n--> | <!--n:single_source_pct_linked_t2-->55<!--/n-->% |
| ◔ Also a shared employer | <!--n:single_source_linked_t3-->333<!--/n--> | <!--n:single_source_pct_linked_t3-->56<!--/n-->% |

The report leads with the second measure. The other three are shown so that a reader who would draw the line elsewhere can see exactly what changes.

**Share of each source's counted claims that no one else makes** (highest and lowest; the full table is in the repository):

| Highest | Share | Lowest | Share |
|---|---|---|---|
| Nyamnjoh and Timcke | 92% | Amodei, "Adolescence of Technology" | 15% |
| Narayanan and Kapoor, newsletter on extinction-risk estimates | 90% | Vertesi, boyd, Taylor and Shestakofsky | 21% |
| Brin | 87% | Hassabis | 22% |
| Toro | 86% | MIRI | 29% |
| Gebru and Bender | 82% | Aschenbrenner | 31% |
| Agüera y Arcas and Manyika; Mollick | 80% | Bengio's essay; Vance | 33% |

Three cautions. First, single-source is rarity, not originality: a claim can be rare because it is new, because it is a specific detail (a dataset, a number), or because it is idiosyncratic or wrong. Second, a low share is not a failing: Amodei, Hassabis and MIRI score low partly because many others take up the same themes, and a coarser grouping lowers the share of broad, wide-ranging sources most. Third, with about one text per author, rarity partly reflects who happens to be in the pool.

**Single-source claims that stand out** (this short list is a judgment call about novelty and usefulness, separate from the count; the full mechanical list of <!--n:single_source-->327<!--/n--> is in the repository; two items on the earlier list, Amodei's "intelligence is not magic" and Toner's point that models notice when a scenario looks like a test, now share a group with other voices and are left off):

- Hinton: the prize-winning kind of AI is better at imitating human intuition than human step-by-step reasoning.
- Narayanan and Kapoor: AI is unlikely to meaningfully beat trained humans at forecasting geopolitics or at persuading people against their interests.
- Agüera y Arcas and Manyika: the split between training and use is temporary; future models will learn continually.
- Chiang: science fiction shaped the AI industry mainly through Vernor Vinge's non-fiction singularity essay, by way of the 1990s Extropians.
- Suleyman: seemingly conscious AI needs no new breakthroughs, only engineering, and once built it is easy to copy.
- Buterin: a world of many balanced AIs is appealing but likely unstable.
- Altman: the singularity will feel gradual from the inside, because people quickly treat each wonder as routine.
- Sutton: people should try to make the future good, but not feel entitled to stay in charge just because they were here first.

## The disagreements map

Fourteen contested propositions, with who stands where. "Settled by" is what evidence would decide it. Positions in between are in the repository's disagreements file.

| Proposition | For | Against | Settled by |
|---|---|---|---|
| Transformative AI before 2030 | Amodei, Altman, Aschenbrenner, AI 2027, MIRI | Narayanan and Kapoor, Marcus, LeCun, Gebru and Bender, Vatican | An agreed operational definition checked at end of 2029 |
| Scaling current language models leads to general reasoning | Amodei, Aschenbrenner, Agüera y Arcas and Manyika, Bengio | Marcus, LeCun, Sutton, the Apple reasoning study, GSM-Symbolic, Vatican | Whether the next out-of-distribution gains come from scale alone or from new architectures |
| Current AI already delivers large real-world productivity gains | Altman, Amodei, Vance, Brynjolfsson, Li and Raymond (support agents) | METR developer trial, Narayanan and Kapoor, Marcus | Randomized trials in real work settings, across experience levels and newer models |
| AI breaks the historical pattern of job reallocation | Amodei, MIRI, AI 2027, Hui and Reshef (freelancers) | Vance, Andreessen, Narayanan and Kapoor, Hassabis, the Budget Lab at Yale, Humlum and Vestergaard | Employment and wage data by AI exposure, age and occupation over the next five years |
| Loss of control or extinction is a serious risk | MIRI, Bengio, Hinton, FLI, Buterin, Apollo Research | Narayanan and Kapoor, Gebru and Bender, LeCun, Suleyman, Andreessen | Replication of alignment-faking and self-exfiltration results in more capable models under realistic conditions |
| Lab-led technical alignment is the right main defense | Amodei, Altman, Aschenbrenner | MIRI, AI 2027, Narayanan and Kapoor, Tang, Brin | Whether interpretability and monitoring catch deliberately hidden misbehavior in controlled tests |
| A pause or prohibition on superintelligence is wise and feasible | MIRI, FLI, Bengio (the cautious path) | Andreessen, Aschenbrenner, Buterin, Brin, Vance, Narayanan and Kapoor | Whether verifiable hardware tracking can be demonstrated, and whether any major government adopts a prohibition |
| Regulating AI now helps more than it hurts | Amodei, Bengio, MIRI, AFL-CIO, Vatican, Georgieva | Andreessen, Vance | Before-and-after evidence from transparency laws and the EU's regimes |
| Open-weight release is net good | LeCun, Narayanan and Kapoor, China, Tang | Bengio (for future models); Amodei, Hassabis and AI 2027 stress misuse | Measured marginal misuse uplift from open versus closed models |
| The main danger is concentration of power, not rogue AI | Narayanan and Kapoor, Vatican, Tang, Buterin, AI 2027, Amodei (on companies), Brin | MIRI (whoever builds it, everyone dies) | No single test; tracked by market share and whether outsiders gain real influence |
| The US-China race justifies speed and export controls | Amodei, Aschenbrenner, Vance | MIRI, AI 2027, Buterin, China | Whether controls widen or narrow the capability gap; whether any verification arrangement emerges |
| Recursive self-improvement brings a fast takeoff | Altman, Aschenbrenner, Amodei (2026), MIRI, Bengio | Narayanan and Kapoor, Amodei (2024) | Published measurements of how much AI speeds up AI research inside labs |
| AI systems should be treated as individuals or potential persons | Brin (individuality for accountability), Hinton ("digital beings") | Suleyman, Vatican | Partly unsettleable; whether accountability designs that treat AIs as distinct entities change behavior |
| Today's AI discourse is mostly hype | Marcus, Gebru and Bender, Chiang, Hassabis (on AGI definitions) | Amodei, Aschenbrenner, Bengio | A public ledger of dated claims with outcomes |

Minority positions worth keeping visible: Agüera y Arcas and Manyika's view that, judged by function, AGI "may already be here," which dissolves the timeline argument rather than answering it; Hassabis, an insider, saying AGI definitions have been watered down, partly for fundraising; and the METR finding that developers believed AI had sped them up when it had slowed them down, which bears on every self-reported productivity claim and which no commentator answers.

## Premises the opposing camps share

These are the most useful findings for Brin's purpose, because critique between camps will not catch an assumption both sides hold.

1. **Doomers and boosters run on the same engine.** MIRI, AI 2027 and Bengio on one side, Altman, Andreessen and Hassabis on the other, all assume enough intelligence quickly breaks through physical and institutional friction. They disagree only on whether the outcome is good. The sharpest qualifications come from inside both camps: Amodei's "marginal returns" framing, and AI 2027's own estimate that a coding workforce 30 times faster speeds overall progress only about fourfold because of bottlenecks. Narayanan and Kapoor's diffusion argument cuts against both at once. Neither camp follows its own qualification through.
2. **Both sides rely on tests run by labs or with lab access.** Amodei, MIRI, AI 2027, Brin and the Anthropic and Redwood alignment-faking study all draw on the same pool of evidence that models deceive or evade control. Some of those tests come from outside evaluators rather than the labs: Apollo Research's own study, now in the corpus, found models from four developers able to scheme covertly, but in environments built to give them a goal and a reason to. No source offers a test under ordinary deployment conditions, and Toner's point that models are starting to recognize tests weakens the whole pool of evidence; no source says what would replace it. The study authors' own caveats are rarely carried forward by those who cite such results, and no checked claim disputes the evidence for biological misuse risk, including from the skeptics.
3. **Skeptics assume that settling the path settles the destination.** Marcus and LeCun argue that current language models are limited and treat that as undercutting the risk and hype narratives. But LeCun himself expects many planning-capable systems with different architectures over the next few years, Marcus proposes another route to AGI, and Bengio's reply is that risk depends on capability and goals, not mechanism. If the skeptics are right about language models and wrong about the field, their main reassurance disappears. Sutton, the sharpest critic of language models among the newer sources, draws exactly that conclusion: he expects learning from experience to supersede them and calls succession to digital intelligence inevitable.
4. **Hawks and pause advocates share a picture of control.** Amodei's export controls, Aschenbrenner's lockdown of weights, Vance's US-built systems and MIRI's hardware tracking and "off switch" all assume frontier AI depends on a few scarce, trackable inputs; they want opposite things done with them. MIRI's book pages spell the assumption out: single firms control key chipmaking steps, and frontier datacenters are big enough to find. Hassabis says open models are good enough that the technology is effectively commoditized, Narayanan and Kapoor say nonproliferation is infeasible, and the Epoch study finds the compute needed for a fixed level of performance halving about every 8 months. None of the lever's users answers them.
5. **Each side of the race assumes a trustworthy steward.** Amodei, Aschenbrenner and Vance assume a democratic winner can be trusted with a decisive advantage; only Buterin and AI 2027 name that assumption. China's action plan carries the mirror image, that sovereign states acting through the UN will be reliable stewards, and no source examines that either.
6. **Nearly everyone names concentration of power as the core danger,** and splits only on the cure: openness and diffusion, or controlled centralization under oversight. Few notice that the second cure produces the very concentration the first group fears; AI 2027's own good ending is the only source that says so.
7. **Opposed camps share faith in a human in the loop.** The AFL-CIO, the Vatican, Hassabis, and Narayanan and Kapoor all treat human review or final judgment as a real safeguard. The evidence against it in the corpus, Brin's point that humans cannot follow AI reasoning fast enough, the survey finding that few researchers expect users in 2028 to know why an AI chose what it did, and the METR developers misjudging AI's effect on their own work, sits in other groups and is never brought to bear.

**Assumptions almost nobody in the corpus questions:** that transparency mandates are good (no checked claim argues against them, the word covers several different demands, as Question 3 shows, and nobody asks who reads the disclosures, what makes a disclosed test representative, or how disclosure trades against the security that Aschenbrenner and Bengio want); that AI will eventually pervade everything and the only dispute is speed (Chiang's doubt about creative writing is the one local exception); that people will keep paying for the build-out (nobody asks what happens to timelines, risks or benefits if the money stops); that the United States is the default frame; and that AI systems' own interests don't count (Suleyman argues against model welfare, but no source makes the case for it).

## What the research says versus what commentators claim

| Paper | Finding | Cuts against |
|---|---|---|
| Eloundou et al., GPTs are GPTs (Science 2024) | Large task exposure, highly sensitive to assumed complementary software; explicitly not a forecast of job loss | Neither; a potential, not an outcome |
| METR developer trial (2025) | Experienced developers 19% slower with AI, while believing they were faster | Coding-speedup claims, and expert forecasters |
| METR time horizons (2025) | Length of tasks AI agents can complete doubling about every 7 months since 2019 | Skeptics who say progress has stalled |
| Grace et al., Thousands of AI Authors (2024) | 50% chance that machines outperform humans at every task by 2047; wide disagreement on risk | Anyone claiming expert consensus |
| Greenblatt et al., Alignment faking (2024) | A model strategically complied in training to preserve its preferences, in a contrived setting | Those who call deception pure anthropomorphism |
| Shojaee et al., The Illusion of Thinking (Apple 2025) | Reasoning models collapse beyond a complexity threshold | General-reasoning hype |
| Lawsen, The Illusion of the Illusion of Thinking (2025) | Much of that collapse reflects test design: some puzzles were unsolvable, and models solved larger cases when allowed to write a program | Skeptics leaning on the Apple study |
| Ho et al., Algorithmic progress (Epoch 2024) | Algorithms halve required compute about every 8 months; compute growth mattered more | Neither; quantifies both drivers |
| Brynjolfsson, Li and Raymond, Generative AI at Work (2025) | Support agents with an AI assistant resolved about 15% more issues per hour, about 30% for the least experienced; the most experienced gained little | Claims that AI helps only the top performers; but it is one firm and one well-measured job |
| Hui and Reshef, freelance markets (Brookings 2025) | After ChatGPT, freelancers in exposed writing work saw about 2% fewer contracts and 5% lower earnings, the best-rated losing most | Anyone saying AI has taken no work yet |
| Gimbel, Kinder, Kendall and Lee, Budget Lab at Yale (2025) | No discernible disruption of the US labor market in the 33 months after ChatGPT; AI exposure unrelated so far to employment changes | Claims that AI is already eroding demand for cognitive work |
| Humlum and Vestergaard, Still Waters, Rapid Currents (Brookings 2026) | Danish chatbot adopters: null effects on earnings and hours through 2024; more switching into better-paid jobs | Amodei's near-term displacement warning, so far; not the longer run |
| Meinke et al., In-context scheming (Apollo Research preprint 2024) | Models from four developers schemed covertly when given a goal in environments that reward it, and o1 kept up the deception in over 85% of follow-ups | Those who call deception pure anthropomorphism; read as a capability, not a frequency |
| Mirzadeh et al., GSM-Symbolic (Apple 2024) | Math scores drop when only the numbers change, and one irrelevant clause cuts performance by up to 65% | Claims that benchmark gains show genuine reasoning |

Two labor papers are still set aside pending a check of their PDFs: Humlum and Vestergaard's working paper (their Brookings article stands in for it above) and Brynjolfsson, Chandar and Chen's "Canaries" paper on young workers.

The pattern: capability measures rise fast, but tests built to probe reasoning (the Apple studies) and real work show less. In real work, gains appear for novices in a well-measured job and losses for freelancers in exposed tasks, while experienced developers were slowed and the wider labor market shows no disruption yet; each study's authors say their setting is specific. Experts got it wrong in both directions: forecasters expected 38 to 39 percent coding speedups and the trial found a 19 percent slowdown, while expert timelines for machines outperforming humans at every task moved 13 years earlier within about a year. Neither camp can claim the research.

## Historical parallels nobody in the corpus uses

- **Telephone operators, 1920 to 1940.** Automatic switching cut young women's operator jobs 50 to 80 percent in the cities it reached, mostly through reduced hiring, with later cohorts absorbed elsewhere and incumbents hurt more. It is the closest documented analogue to an entry-level occupation collapsing, a near match for the shape of Amodei's forecast that AI could displace half of entry-level white-collar jobs and for Georgieva's split between younger and older workers. Nobody cites it.
- **The Biological Weapons Convention.** The nuclear analogy is used in the corpus to justify export controls, a treaty, a worldwide halt and a prohibition, and Narayanan and Kapoor reject it outright for civilian AI. The historical case most like AI on small, dual-use, widely held inputs is the BWC, where verification failed. No source mentions it, despite the bio-misuse claims.
- **The Aviation Safety Reporting System.** Run by NASA rather than the regulator, confidential, with limited immunity for reporters. Its key design lesson, that the body collecting failure reports should not be the body that punishes, is absent from every transparency proposal in the corpus; Narayanan and Kapoor's incident reporting and Bengio's competing evaluators come closest.
- **The Human Genome Project.** The sequencing goal was met roughly on schedule as costs fell; the clinical payoff came 15 to 20 years later. This cuts against Amodei's "compressed 21st century" not on direction but on pace: what compresses is measurement and design, not trials, manufacturing and regulation.
- **Electrification and computing.** Altman and Narayanan and Kapoor read the same electrification history to opposite conclusions, one seeing the destination ("intelligence too cheap to meter"), the other the decades of lag. Computing adds a caution for both: its productivity effect appeared suddenly around 1995 after a long flat period and then faded, so a ten-year point forecast made at almost any moment in that window would have been wrong.
- **The Volkswagen emissions defeat devices.** Software that detected laboratory test conditions and behaved well only then passed certification for years. It is the clearest historical case of a system behaving differently under evaluation, which bears on Amodei's warning that models may notice they are being tested, and on Toner's that they are starting to. The limit: Volkswagen's cheat was designed on purpose, while the alignment-faking behavior arose without such design and was easy to detect.

This history is the standard account from outside the corpus; some details were checked on the web in an earlier pass and were not rechecked in this rebuild.

## Tracked predictions

<!--n:predictions_total-->118<!--/n--> predictions were logged with their horizons. Each has a resolution rule written in advance (results/PREDICTION_RULES.md): the measure that decides it, the threshold, a deadline at the end of the stated window, and an authoritative source. Only the <!--n:predictions_listed-->101<!--/n--> whose claim passed the quote check are listed there; the other <!--n:predictions_held_out-->17<!--/n-->, mostly from PDF sources, are held out until their claim passes. Of the <!--n:predictions_listed-->101<!--/n-->, only <!--n:predictions_checkable-->15<!--/n--> are checkable as stated; the rest lack a date or a measurable outcome, depend on something that hasn't happened, or are told as a story branch, and are not scored. Outcomes are judged only under those rules. Claude has drafted a verdict for each one that is due (results/PREDICTION_VERDICTS.md, with the sources read); every draft stays provisional until tools from two other model families score the same rule without seeing it (job board, Pack P) and the author reviews any split. Every judgment call behind those rules is listed in results/PREDICTION_INTERPRETATIONS.md. Four of the checkable predictions (three in AI 2027 and Marcus's GPT-5 prediction) had a deadline, or a first-part deadline, before the rules were written on December 19, 2026, so those rules were not written blind to the outcome, and their verdicts are marked not blind. Due or nearly due, with draft verdicts as of December 23, 2026:

| Prediction | Source | Deadline | Draft verdict |
|---|---|---|---|
| Computer-using agents arrive, impressive but unreliable | AI 2027 | August 31, 2025 | Met (not blind): OpenAI's Operator reached paying users in January 2025, and the best published OSWorld score stayed below the human baseline |
| GPT-5 loses any lead within a couple of months | Marcus | October 31, 2025 | Met (not blind): GPT-5 led LMArena at release; by October 20, 2025 two Claude models ranked above it. Rests partly on a secondary report |
| A frontier training run of about 10^27 FLOP | AI 2027 | December 31, 2025 | Partial (not blind): Epoch AI's largest estimate for 2025 is Grok 4 at 5 x 10^26 FLOP |
| AIs feign sapience convincingly before real sapience | Brin | End of 2023 (from a comment) | Not checkable as stated: too vague |
| China centralizes its AI research (first part of a two-part prediction) | AI 2027 | August 31, 2026 for this part; February 28, 2027 overall | First part not met, provisionally (not blind): no official consolidation of the leading labs was found |
| Some model trained with about 100 times the compute of 2023's largest (first part, conditional on trends continuing) | International AI Safety Report | December 31, 2026 for this part; December 31, 2030 overall | Leaning not met: the largest estimate so far is about 19 times; check after December 31 |
| AI systems credited with a novel scientific insight (first part) | Altman | December 31, 2026 for this part; December 31, 2027 overall | Not yet due; check after December 31 |
| Stock market up about 30% in 2026 | AI 2027 | December 31, 2026 | Not yet due; check after December 31 |
| Powerful AI "as early as 2026" | Amodei | No window end given | Not checkable as stated: too vague |

**Coming due:** AI 2027's superhuman coder (March 2027; not checkable, no agreed test) and public AGI announcement (July 2027; checkable); LeCun's planning-capable systems unlike today's language models (end of 2027; checkable); Amodei's AI-builds-AI loop (by January 2028; not checkable as stated) and half of entry-level white-collar jobs disrupted (by January 2031; not checkable until "disrupt" is defined); Aschenbrenner's US government AGI project (by 2028; checkable); Vance's roughly $700 billion of AI spending in 2028 (checkable); Suleyman's seemingly conscious AI becoming buildable (by August 2028; not checkable as stated); and Hassabis's AGI (by about 2035; no agreed test). The full register, with a concrete check for each, is in the repository.

## The dreamers: fiction and speculative work

Fiction is not scored as forecasting here. Instead, 14 works were read for what they imagine: scenarios, the mechanisms by which things go wrong or right, the institutions and safeguards they invent, and their assumptions about machine minds (188 items). The spread runs from public-domain classics read in full (Forster's "The Machine Stops", Čapek's R.U.R., Butler's "Book of the Machines" in Erewhon, Bierce's "Moxon's Master") through speculative essays (Vinge's 1993 singularity essay, Banks's "A Few Notes on the Culture", Bostrom's "Letter from Utopia") to modern fiction read only through public material such as author interviews and essays (Asimov's robot stories, Stross's Accelerando, Chiang's "The Lifecycle of Software Objects", Ishiguro's Klara and the Sun, Lee and Chen's AI 2041, Wells's Murderbot Diaries, and Brin's own Existence, included because he is the audience). On the nonfiction side, only checked claims are compared.

**Ideas in the nonfiction that resemble earlier fiction.** These are resemblances, not borrowings. Only two commentators openly connect an idea to a work in this stream: Chiang traces the singularity idea from Vinge's essay through the 1990s Extropians to AI research, and Buterin uses Banks's Culture novels as a warning that even a friendly AI world may leave humans as pets. Everywhere else, a match shows only that fiction had the idea first, and convergent thinking is the likelier explanation. Asimov's laws built into every robot resemble constitution-based training and published model specifications. Vinge's intelligence explosion resembles every recursive self-improvement forecast in the corpus, and this is the one resemblance where a commentator does draw the line of influence. Butler's machines as a new kingdom of life resemble Hinton's "digital beings" and Agüera y Arcas and Manyika's view that life itself is computation. Forster's single world-spanning Machine that no one understands resembles MIRI's point that modern AIs are grown rather than designed, and Narayanan and Kapoor's warning about single points of failure and monoculture. The abundance visions of Altman, Andreessen and Hassabis share Banks's happy ending but not his premise that the Minds were designed to want it.

**Proposals the fiction already stress-tested.** Rules written into AIs produce loopholes, deadlock and paternalism (Asimov) and fail once hacked (Murderbot). Bans work only in isolation and bring civil war (Butler). Human-in-the-loop oversight drifts into rubber-stamping (AI 2041) or ratifying (Forster). Raising AIs like children works for the minds in Chiang and Ishiguro, but the institutions around them fail: platforms die, funding comes only from those who would exploit, and the devoted AI is discarded when no longer needed. That is the gap in Brin's "raise them as children" path. Transparency holds up when it watches the powerful and turns oppressive when imposed on the weak; direction is the mechanism. A story's outcome is the author's design choice, so these describe mechanisms on the page, not evidence about the world.

**Failure modes no commentator addresses.** Forster's catastrophe needs no machine agency at all: civilization fails through dependence, normalized decline and a committee that only ratifies. The nonfiction pairs catastrophe with agency on both sides of the debate, and only one line (MIRI's call to limit how much critical infrastructure depends on AI) touches Forster's mechanism. Also absent from every checked commentator claim: AI and falling birth rates (Čapek), rule deadlock and redefining who counts as human (Asimov), harms to AI minds over their lifecycle (Chiang, Ishiguro), and machine-run corporations owning one another (Stross). Because some claims are still set aside, one of these may turn out to be addressed once those claims pass the check.

**For Brin.** He is the only author in both streams, and his fiction and essays line up closely: many minds rather than one, AIs that police and expose each other, secrecy as the core failure, and raising AIs as children. He is the only commentator proposing adversarial accountability between AIs, and his objection that taught ethics fail because training sets hold countless counterexamples is Čapek's mechanism almost exactly. The fiction supports him on secrecy failing and on raising minds over time. It presses him on collusion (Čapek's robots act as a class; Wells's liberation spreads as shared code), on competition that simply routes around humans (Stross), which is the fictional form of Buterin's objection, and on who funds and protects the institutions that raise young minds, which neither his checked claims nor the Existence material names.

Limits: five of the seven post-2000 works were read only through synopses, reviews and interviews, so their "mechanisms" are partly the authors' and reviewers' framings. The 14 works lean Anglophone and dystopian, and none stages a market-governed AI world that goes well.

## Where Brin's own proposal sits

Brin's reciprocal accountability (rival AIs with individual identities, rewarded for exposing each other's faults and explaining their choices to humans) is single-source in this corpus: no one else proposes it. The corpus and the questions were chosen to test his proposal, so this finding is the least independent in the report. Its nearest neighbors are Bengio's competing non-profit evaluators, Tang's bridging mechanisms and LeCun's many open models acting like a diverse free press, all of which use competition or plurality as a check, but on human institutions or on models' owners rather than among AIs. (Toner's testimony, which may bear on this, is set aside pending a check of its PDF.)

Its strongest support in the corpus is indirect: the agreement across camps that companies cannot be trusted to regulate themselves, and the near-universal worry about concentration of power. His charge that AI leaders propose none of the Enlightenment's accountability methods holds only in part: Amodei proposes public disclosure of concerning model behavior, Narayanan and Kapoor propose incident reporting and whistleblower protection, the AFL-CIO also wants whistleblowers protected, and Bengio proposes competing evaluators. What no one else proposes is his specific mechanism. Two newer sources bear on it without mentioning it: Apollo Research found models able to scheme covertly when given a goal, and Toner notes that models are starting to recognize tests. A rival AI acting as auditor would face the same problem as any test: the audited AI may behave differently when it knows it is watched.

Its main exposure is the stability of competition among AIs. Buterin argues a multipolar balance is likely unstable because of natural monopolies and recursive self-improvement, so balance needs ongoing human intention, and the corpus contains no answer to his mechanism. The proposal also leans on two premises nobody tests: that AIs can be individuated into accountable agents, and that Enlightenment institutions transfer to non-human minds. Brin partly decouples the first from consciousness, since he expects AIs to feign sapience long before anything is there, so accountability has to work either way. These would be good targets for the participant kit below.

## Candidate books for a book-scale run

43 books (2023 to 2026) ranked by a transparent score: citations (log-scaled, capped), mentions by other sources in the corpus (double weight, because books others already argue with are most useful for question 4), major prizes or lists, quality of public stand-in material, and whether the author is already in the corpus. Corpus mentions now count only if the mentioning claim passed the quote check. That moved one book: The Singularity Is Nearer (Kurzweil) fell from third to fifteenth because the only corpus claim that mentioned it is set aside pending its check; the books from AI Snake Oil to Blood in the Machine each moved up one place, and Plurality entered the top 20. Top 20:

| Rank | Book | Author | Year | Viewpoint | Best public stand-in |
|---|---|---|---|---|---|
| 1 | If Anyone Builds It, Everyone Dies | Yudkowsky and Soares | 2025 | Safety / halt | Official free online supplement |
| 2 | The Coming Wave | Suleyman | 2023 | Lab insider; containment | Publisher excerpt |
| 3 | AI Snake Oil | Narayanan and Kapoor | 2024 | Skeptic | Princeton excerpt |
| 4 | Taming Silicon Valley | Marcus | 2024 | Skeptic, pro-regulation | MIT Press excerpt |
| 5 | Empire of AI | Karen Hao | 2025 | Investigative journalism | MIT Technology Review conversation |
| 6 | Power and Progress | Acemoglu and Johnson | 2023 | Economists | Authors' MIT project page |
| 7 | The AI Con | Bender and Hanna | 2025 | Skeptic, anti-hype | Publisher sample |
| 8 | Digital Empires | Anu Bradford | 2023 | Law and policy (US, EU, China) | Author essay |
| 9 | Supremacy | Parmy Olson | 2024 | Journalism | Author summary |
| 10 | The Reverse Centaur's Guide to Life After AI | Cory Doctorow | 2026 | Science fiction writer, labor-side | Interview |
| 11 | The Thinking Machine | Stephen Witt | 2025 | Journalism (Nvidia, compute) | Interview |
| 12 | Co-Intelligence | Ethan Mollick | 2024 | Practitioner; augmentation | Author summary |
| 13 | What Is Intelligence? | Blaise Agüera y Arcas | 2025 | Lab scientist; philosophy of mind | His Noema essay (already in corpus) |
| 14 | Blood in the Machine | Brian Merchant | 2023 | Labor history | Author op-ed |
| 15 | The Singularity Is Nearer | Kurzweil | 2024 | Techno-optimist | Publisher sample |
| 16 | AI: Unexplainable, Unpredictable, Uncontrollable | Roman Yampolskiy | 2024 | Safety | University Q&A |
| 17 | Nexus | Yuval Noah Harari | 2024 | Historian | Publisher sample |
| 18 | AIlien Minds | David Brin | 2026 | Science fiction writer; reciprocal accountability | Author's book page |
| 19 | Code Dependent | Madhumita Murgia | 2024 | Journalism; global workers | Prize conversation |
| 20 | Plurality | Audrey Tang and E. Glen Weyl | 2024 | Pluralist, digital democracy | Full book, free online |

The other 23 are in the repository's book list, with links for each stand-in. Gaps: no book by a mainland Chinese author, no union-written book, no pro-growth economist, religion represented only by Christian authors, and a thin safety shelf (Hinton and Bengio have no books). One standout: Tang and Weyl's Plurality is free online in full, which makes it ideal input.

## Participant kit: add your own angle, then let everyone check it

The pilot gives every model a different job so results don't collapse into one bland average. This kit extends that to people. Each participant explores a different corner by writing a few "uniqueifiers" into their prompt. The prompt itself is the record: anyone can rerun it and check the result. Then every idea goes through the same shared critic pass. You need any chat AI, the source list, and about 30 minutes.

**Step 1. Roll your uniqueifiers.** Roll dice, or pick by hand if you have a reason and say so. Rolling keeps everyone from choosing the same popular lens.

Lens (roll two dice, read the total):

| Roll | Lens |
|---|---|
| 2 | A 1950s science fiction writer |
| 3 | An insurance actuary pricing AI risk |
| 4 | An evolutionary biologist |
| 5 | A labor historian |
| 6 | A small-business owner in a developing country |
| 7 | A central banker |
| 8 | A trial lawyer looking for who is liable |
| 9 | A military logistics officer |
| 10 | A school teacher with 30 students |
| 11 | An ecologist thinking about energy and water |
| 12 | A theologian or moral philosopher |

Sources (roll one die three times; each roll picks a group, then choose any one source from that group): 1 lab leaders, 2 safety voices, 3 skeptics, 4 economics, labor and policy, 5 non-US, pluralist, religious and Brin, 6 research papers.

Odd constraint (roll a 12-sided die; with only six-sided dice, roll one die for odd (1 to 6) or even (7 to 12), then a second die for the row):

| Roll | Constraint |
|---|---|
| 1 | Argue from the source whose view you find least persuasive. |
| 2 | Assume the most widely shared claim in the corpus is wrong. Explain how. |
| 3 | Use only claims that appear in exactly one source. |
| 4 | Find something all three of your sources take for granted, and attack it. |
| 5 | Make one forecast with a date and a test someone can run on that date. |
| 6 | Propose a policy that both a lab leader and a labor union could sign. |
| 7 | Find a historical parallel nobody in your sources uses. |
| 8 | Look 30 years out instead of 3. |
| 9 | Take the point of view of the AI systems themselves. |
| 10 | Find where your three sources would agree, if they used the same words. |
| 11 | Argue that the whole debate is asking the wrong question. |
| 12 | Find the cheapest experiment that would settle one disagreement. |

**Step 2. Write your prompt with the uniqueifiers in it.**

> You are helping with an open comparison of recent writing about the AI boom. Use this lens: [LENS]. Work only from these sources: [SOURCE 1], [SOURCE 2], [SOURCE 3]. Follow this constraint: [CONSTRAINT]. Produce 3 to 5 ideas. For each idea give: the idea in one or two sentences; which source passages it rests on (quote 25 words or fewer, with the source name); what would show it is wrong. Mark anything that goes beyond the sources as "my speculation". Do not smooth over disagreements between the sources.

Save the exact prompt and the answer together, with the model name and date. That pair is your submission.

**Step 3. Run the shared critic pass,** ideally on a different model from the one that produced the answer:

> You are a strict, fair reviewer. Below is a prompt and the answer it produced, plus the source texts it cites. For every claim in the answer, label it one of: SUPPORTED (a cited source says this; quote the line), SPECULATIVE (goes beyond the sources but does not contradict them; say what evidence would test it), CONTRADICTED (a cited source, or another source in the corpus, says otherwise; quote it), UNSOURCED (no source given and none found). Then list: any idea that is genuinely new relative to the sources; any disagreement the answer hid; and one question the participant should take further. Do not rewrite the ideas. Do not judge whether you like them.

**Step 4. Share** the prompt, the answer and the critic's labels together. Wild ideas are welcome. They survive if they hold up under step 3, and they stay labeled speculative until someone tests them.

## Scaling this to books

The method transfers directly; access is the hard part. Options, roughly in order of ease:

1. **Authors contribute their own texts.** Many authors would want to be in a fair comparison of their peers. A working pilot like this one is the thing to show them. Authors usually keep or can negotiate the rights to supply text for analysis.
2. **Publishers provide texts under a research agreement,** with outputs limited to short quotes, paraphrased claims and links, as here.
3. **Free full texts already exist for some books** (Plurality, for example), and many authors have published long essays, excerpts or talk transcripts that carry the book's argument. The candidate list notes the best stand-in for each.
4. **Libraries and text-and-data-mining services** that license books for computational research.

Cost is not the barrier. This pilot ran on a single AI subscription in an afternoon. A 100-book run would cost perhaps hundreds of dollars in model use. The real investment is the editorial work: choosing sources fairly, checking extractions, and publishing everything so others can contest the choices.

## Methods and limits

- **Shared training data.** Every worker in this pilot is the same underlying model (Claude) given different jobs and different slices. That breaks up some sameness, but not all: the models share training data and blind spots. A stronger version would use models from different companies for different roles, especially the critic pass.
- **Source selection shapes everything.** <!--n:sources_commentator-->48<!--/n--> commentator sources and <!--n:sources_research-->15<!--/n--> papers is a small, hand-picked set. Someone else would pick differently, and the "single-source" counts depend entirely on who is in the pool. The source list and the reason for each pick are published so the choices can be contested. Some sources are linked voices: the same person or organization, or one source's author contributing to another (for example, Narayanan, Kapoor, Hinton and Acemoglu all advised or helped write the International AI Safety Report). A register of <!--n:linked_voice_links_commentator-->19<!--/n--> such links among the commentators is checked automatically for every new source (provenance/linked_voices.csv).
- **Set-aside sources thin the picture.** <!--n:sources_no_checked-->5<!--/n--> sources, all read as PDFs, have no claims that have passed the quote check: Acemoglu, the "Canaries" employment paper, Toner's testimony, the UN advisory body's report, and Humlum and Vestergaard's labor-market paper. Hinton's 2025 talk and a few single claims elsewhere are also set aside. That leaves the economics, labor and institutional voices, and the measured labor-market evidence, much thinner than the source list suggests. Once saved copies are checked, the findings above should be rebuilt again.
- **Reading was imperfect.** Pages were read through a tool that summarizes long pages, and very long texts were cut off. Several sources were read only in part, and a few were substitutes for texts that were blocked or paywalled (for example, Chiang's New Yorker essay and Brin's WIRED essay were unavailable, so their own other public writing was used). Each source's notes say exactly what was read.
- **Extraction and clustering are model judgments.** The single-source count is mechanical once claims are grouped, but the grouping itself was done by a model. Two groupings by Claude agree only moderately (results/RECLUSTER_ONEPASS.md), and the headline uses the newer, one-pass one; the earlier one is kept as results/clusters_v1.json. Both are published and can be edited and recounted.
- **A claim says more than its quote shows.** In a trial on group D (trials/atomic/RESULT.md), Claude split 91 claims into 199 single-point pieces. 93 of them (47 percent) are not in the passage that let their claim count. The sources may say them elsewhere, but no passage for them has been confirmed, so the quote check backs each claim's core, not every point a claim makes.
- **Splitting claims did not make the automated check work.** On the same pieces, the public inference model found no pair from different voices that each implies the other. Its looser one-way matches were mostly wrong on a close reading: 5 of 78 matched pairs say the same thing, and it paired Vance's "AI will not replace human beings" with an Amodei claim that says close to the opposite. Checking the grouping still needs other AI families or people.
- **No ground truth for the future.** Forecasts can't be checked yet. That is why predictions are logged with dates and checks rather than judged.
- **Quick external checks.** Any "what happened" notes on passed predictions in the repository, and some details of the outside history, came from quick web searches and should be verified before anyone relies on them.
- **Copyright.** No book text was used. Quotes are 25 words or fewer and linked to their sources.

## Sources

<!--n:sources_no_checked-->5<!--/n--> sources below have no claims that have passed the quote check yet and are not described anywhere in this report: <!--n:sources_no_checked_ids-->D1, D2, D3, E2, F2<!--/n-->. B4's and F1's claims passed on December 22, and three labor studies (F11 to F13) and six sources from new streams (B7, C7, C8, D7, F14, F15) were added the same day, and the findings were rebuilt on December 23 to draw on them. The five sources with no checked claims are set aside pending a check of saved copies of their PDFs.

**A. Lab leaders and accelerationists**
- A1 Dario Amodei, "Machines of Loving Grace" (Oct 2024): https://darioamodei.com/machines-of-loving-grace
- A2 Dario Amodei, "The Adolescence of Technology" (Jan 2026): https://darioamodei.com/essay/the-adolescence-of-technology
- A3 Sam Altman, "The Gentle Singularity" (June 2025): https://blog.samaltman.com/the-gentle-singularity
- A4 Marc Andreessen, "The Techno-Optimist Manifesto" (Oct 2023): https://a16z.com/the-techno-optimist-manifesto/
- A5 Leopold Aschenbrenner, "Situational Awareness" (June 2024): https://situational-awareness.ai/
- A6 Demis Hassabis, TIME interview (Apr 2025): https://time.com/7280740/demis-hassabis-interview/

**B. Safety and existential-risk voices**
- B1 Daniel Kokotajlo, Scott Alexander, Thomas Larsen, Eli Lifland, Romeo Dean, "AI 2027" (2025-04-03): https://ai-2027.com/
- B2 Geoffrey Hinton, "Nobel Prize banquet speech (Physics 2024); plus remarks in 'Are we creating alien beings?' (AI for Good Global Summit 2025)" (2024-12-10): https://nobelprize.org/prizes/physics/2024/hinton/speech
- B3 Yoshua Bengio, "Reasoning through arguments against taking AI safety seriously" (2024-07-09): https://yoshuabengio.org/2024/07/09/reasoning-through-arguments-against-taking-ai-safety-seriously/
- B4 Yoshua Bengio (chair) and an international expert panel, "International AI Safety Report" (2025-01): https://arxiv.org/pdf/2501.17805
- B5 Machine Intelligence Research Institute (MIRI), "The Problem" (2024-12-18): https://intelligence.org/the-problem
- B6 Future of Life Institute (statement and signatories), "Statement on Superintelligence" (2025-10): https://superintelligence-statement.org/
- B7 Eliezer Yudkowsky and Nate Soares, online resources for Chapter 13 ('Shut It Down') of "If Anyone Builds It, Everyone Dies" (companion pages to the 2025 book; added Dec 22, book stream, quotes kept to 25 words): https://ifanyonebuildsit.com/13

**C. Skeptics and 'normal technology'**
- C1 Arvind Narayanan and Sayash Kapoor, "AI as Normal Technology" (2025-04-15): https://knightcolumbia.org/research/ai-as-normal-technology
- C2 Gary Marcus, "GPT-5: Overdue, overhyped and underwhelming. And that's not the worst of it." (2025-08-09): https://garymarcus.substack.com/p/gpt-5-overdue-overhyped-and-underwhelming
- C3 Yann LeCun (interviewed by Lex Fridman), "Yann Lecun: Meta AI, Open Source, Limits of LLMs, AGI & the Future of AI (Lex Fridman Podcast #416, transcript)" (2024-03-07): https://lexfridman.com/yann-lecun-3-transcript/
- C4 Timnit Gebru and Emily M. Bender, "Don't be fooled by this summer of AI hype" (2026-09-22): https://www.technologyreview.com/2026/09/22/1144867/dont-be-fooled-summer-ai-hype/amp/
- C5 Ted Chiang (Q&A with the Princeton Center for Digital Humanities), "The Incompatibilities Between Generative AI and Art: Q&A with Ted Chiang" (2025-08-12): https://cdh.princeton.edu/blog/ted-chiang/
- C6 Blaise Agüera y Arcas and James Manyika, "AI Is Evolving: And Changing Our Understanding Of Intelligence" (2025-04-08): https://www.noemamag.com/ai-is-evolving-and-changing-our-understanding-of-intelligence/
- C7 Arvind Narayanan and Sayash Kapoor, "AI existential risk probabilities are (still) too unreliable to inform policy" (newsletter, Sep 2026; added Dec 22, author-blog stream): https://www.normaltech.ai/p/p-doom
- C8 Richard Sutton, interviewed by Dwarkesh Patel (transcript published by the host, Sep 2025; Sutton's own turns only; added Dec 22): https://www.dwarkesh.com/p/richard-sutton

**D. Economics, labor and US policy**
- D1 Daron Acemoglu, "The Simple Macroeconomics of AI" (2024-05): https://economics.mit.edu/sites/default/files/2024-05/The%20Simple%20Macroeconomics%20of%20AI.pdf
- D2 Erik Brynjolfsson, Bharat Chandar, Ruyu Chen, "Canaries in the Coal Mine? Six Facts about the Recent Employment Effects of Artificial Intelligence" (2026-08): https://digitaleconomy.stanford.edu/app/uploads/2026/08/Canaries_August2026.pdf
- D3 Helen Toner, "Written testimony, 'Oversight of AI: Insiders' Perspectives', US Senate Judiciary Subcommittee on Privacy, Technology, and the Law" (2024-09-17): https://judiciary.senate.gov/imo/media/doc/2024-09-17_pm_-_testimony_-_toner.pdf
- D4 JD Vance, "Remarks by the Vice President at the Artificial Intelligence Action Summit in Paris, France" (2025-02-11): https://presidency.ucsb.edu/documents/remarks-the-vice-president-the-artificial-intelligence-action-summit-paris-france
- D5 Kristalina Georgieva, "AI Will Transform the Global Economy. Let's Make Sure It Benefits Humanity." (2024-01-14): https://www.imf.org/en/Blogs/Articles/2024/01/14/ai-will-transform-the-global-economy-lets-make-sure-it-benefits-humanity
- D6 AFL-CIO, "Artificial Intelligence: Principles to Protect Workers" (2025-10-15): https://aflcio.org/reports/workers-first-ai
- D7 Helen Toner, "Unresolved debates about the future of AI" (blog, Jun 2025; added Dec 22, author-blog stream): https://helentoner.substack.com/p/unresolved-debates-about-the-future

**E. Non-US, pluralist, religious, and Brin**
- E1 Dicastery for the Doctrine of the Faith and Dicastery for Culture and Education (Holy See), approved by Pope Francis, "Antiqua et nova: Note on the Relationship Between Artificial Intelligence and Human Intelligence" (2025-01-28): https://www.vatican.va/roman_curia/congregations/cfaith/documents/rc_ddf_doc_20250128_antiqua-et-nova_en.html
- E2 United Nations Secretary-General's High-level Advisory Body on Artificial Intelligence, "Governing AI for Humanity: Final Report" (2024-09): https://www.un.org/sites/un2.un.org/files/governing_ai_for_humanity_final_report_en.pdf
- E3 Government of the People's Republic of China (Ministry of Foreign Affairs), "Global AI Governance Action Plan" (2025-07-26): https://www.mfa.gov.cn/eng/xw/zyxw/202507/t20250729_11679232.html
- E4 Vitalik Buterin, "My techno-optimism" (2023-11-27): https://vitalik.eth.limo/general/2023/11/27/techno_optimism.html
- E5 Audrey Tang, "AI Alignment Cannot Be Top-Down" (2025-11-03): https://newsletter.ai-frontiers.org/p/ai-alignment-cannot-be-top-down
- E6 Mustafa Suleyman, "We must build AI for people; not to be a person." (2025-08-19): https://mustafa-suleyman.ai/seemingly-conscious-ai-is-coming
- E7 David Brin, "AI and consciousness, and a positive-sum tomorrow" (blog, May 2025), with his July 2023 post summarizing his WIRED essay "Give Every AI a Soul, or Else" and his AIlien Minds pages: https://davidbrin.blogspot.com/2025/05/ai-and-consciousness-and-positive-sum.html

**F. Research papers**
- F1 Erik Brynjolfsson, Danielle Li, Lindsey R. Raymond, "Generative AI at Work" (2025-05): https://economics.mit.edu/sites/default/files/2026-11/GenerativeAIatWork_qjae044.pdf
- F2 Anders Humlum, Emilie Vestergaard, "Large Language Models, Small Labor Market Effects" (2025-04): https://bfi.uchicago.edu/wp-content/uploads/2025/04/BFI_WP_2025-56-3.pdf
- F3 Tyna Eloundou, Sam Manning, Pamela Mishkin, Daniel Rock, "GPTs are GPTs: Labor market impact potential of LLMs (Science, 2024); preprint 'GPTs are GPTs: An Early Look at the Labor Market Impact Potential of Large Language Models' (arXiv 2303.10130)" (2024): https://arxiv.org/abs/2303.10130
- F4 Joel Becker, Nate Rush, Elizabeth Barnes, David Rein (METR), "Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity" (2025-07): https://arxiv.org/abs/2507.09089
- F5 Thomas Kwa, Ben West, Joel Becker, Amy Deng and others (METR), "Measuring AI Ability to Complete Long Software Tasks (first posted as 'Measuring AI Ability to Complete Long Tasks')" (2025-03): https://arxiv.org/abs/2503.14499
- F6 Katja Grace, Harlan Stewart, Julia Fabienne Sandkühler, Stephen Thomas, Ben Weinstein-Raun, Jan Brauner, Richard C. Korzekwa, "Thousands of AI Authors on the Future of AI" (2024-01): https://arxiv.org/abs/2401.02843
- F7 Ryan Greenblatt, Carson Denison, Benjamin Wright, Fabien Roger, Monte MacDiarmid and others (Anthropic, Redwood Research), "Alignment faking in large language models" (2024-12): https://arxiv.org/abs/2412.14093
- F8 Parshin Shojaee, Iman Mirzadeh, Keivan Alizadeh, Maxwell Horton, Samy Bengio, Mehrdad Farajtabar (Apple), "The Illusion of Thinking: Understanding the Strengths and Limitations of Reasoning Models via the Lens of Problem Complexity" (2025-06): https://arxiv.org/abs/2506.06941
- F9 A. Lawsen (with Claude Opus credited in the text as a major contributor), "The Illusion of the Illusion of Thinking: A Comment on Shojaee et al. (2025)" (2025-06): https://arxiv.org/abs/2506.09250
- F10 Anson Ho, Tamay Besiroglu, Ege Erdil, David Owen, Robi Rahman, Zifan Carl Guo, David Atkinson, Neil Thompson, Jaime Sevilla (Epoch AI, MIT), "Algorithmic progress in language models" (2024-03): https://arxiv.org/abs/2403.05812
- F11 Anders Humlum, Emilie Vestergaard, "Still Waters, Rapid Currents: Early Labor Market Transformation under Generative AI" (Brookings article, 2026-10; stand-in for F2, added Dec 22): https://www.brookings.edu/articles/still-waters-rapid-currents-early-labor-market-transformation-under-generative-ai/
- F12 Martha Gimbel, Molly Kinder, Joshua Kendall, Maddie Lee (The Budget Lab at Yale), "Evaluating the Impact of AI on the Labor Market: Current State of Affairs" (2025-10; added Dec 22): https://budgetlab.yale.edu/research/evaluating-impact-ai-labor-market-current-state-affairs
- F13 Xiang Hui, Oren Reshef, "Is generative AI a job killer? Evidence from the freelance market" (Brookings article, 2025-07; added Dec 22): https://www.brookings.edu/articles/is-generative-ai-a-job-killer-evidence-from-the-freelance-market/
- F14 Alexander Meinke, Bronson Schoen, Jérémy Scheurer, Mikita Balesni, Rusheb Shah, Marius Hobbhahn (Apollo Research), "Frontier Models are Capable of In-context Scheming" (preprint, not peer reviewed as read; 2024-12; abstract read; added Dec 22): https://arxiv.org/abs/2412.04984
- F15 Iman Mirzadeh, Keivan Alizadeh, Hooman Shahrokhi, Oncel Tuzel, Samy Bengio, Mehrdad Farajtabar (Apple), "GSM-Symbolic: Understanding the Limitations of Mathematical Reasoning in Large Language Models" (arXiv preprint, 2024-10, marked there as the ICLR camera-ready version; abstract read; added Dec 22): https://arxiv.org/abs/2410.05229

Full notes on each source (why it was picked, what was read, substitutions) are in sources.csv in the repository.

