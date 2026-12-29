---
status: candidate
title: "Preliminary observations from the AI-perspectives pilot (December 2026)"
created_by: agent (Claude)
date: 2026-12-29
built_from: private main 4b3d82f (REPORT.md, results/STATUS.json, review/PREDICTION-PRECHECK-2026-12-29.md)
published: 2026-12-29, on the author's word
---

> **PRELIMINARY. Candidate, agent-drafted, not accepted by the author.** These are working observations from a pilot, not findings. The source-selection rules and the decision records behind it are drafts the author has not yet signed. Every role, from extraction to write-up, ran on one AI model family (Claude), so nothing here has been checked by another family or by a person. Numbers will move.

# Preliminary observations from the AI-perspectives pilot

December 29, 2026. Prepared with Claude (Anthropic) for Steve Gibbons.

**About the numbers.** This update is built from the project's working copy as of December 29 (63 sources). The REPORT.md in this repository is the December 23 release (50 sources, 64 percent single-source under the same counting rule), so its figures differ; it will be refreshed in a later release.

## What this is

David Brin proposed that several AIs compare recent human writing about AI on five questions: what's happening, where it's heading, proposals for least-bad outcomes, how the authors criticize each other, and how original each is. He worried that a single AI summary would be "almost as dangerous as useful." Sean R. Shealy suggested giving the AIs different jobs, keeping disagreements, and tracking predictions.

This pilot tries that on 63 public sources: 48 commentators (essays, speeches, testimony, open letters, blog posts, interviews and columns from 2023 to 2026) in five viewpoint groups, plus 15 research papers. No book text was read. A claim counts only once its supporting passage has been found on the source page and confirmed by a mechanical text check: 706 of 801 claims so far.

## Before you read further

- **Unsigned rules.** The source-selection rules and the decision records are drafts. Sources added since December 22 were picked under those drafts and are marked that way.
- **One model family.** Every job ran on Claude. The packs for blind regrouping (Pack F) and blind prediction scoring (Pack P) by other model families are written but have not been run. Until they are, agreement inside the pilot is not independent agreement.
- **No human check yet.** No person has confirmed that the passages support the claims, or what the extraction missed.
- **A hand-picked start.** The first 41 sources were chosen by hand before any rules existed. A pool test shows the headline share below moves with who is in the pool.
- **Gaps.** Five sources read as PDFs (among them Acemoglu's macroeconomics paper and the "Canaries" paper on young workers) contribute nothing until saved copies are checked.

## Six observations

**1. Most claims are made by only one voice, but read that number carefully.** Of 597 checked commentator claims, 327 (54.8 percent) are made by a single voice in this corpus, counting a person or organization behind two sources once. An earlier figure of 72.7 percent came from mixing two grouping methods and is replaced. Both groupings were made by Claude and agree only moderately, so 55 percent is one reading within a range. Rare in this corpus is not the same as new, true or important. Only 31 claim groups are made by three or more voices, and only 15 of those span three or more viewpoint groups: the echo Brin worries about is real but concentrated in a few themes.

**2. The widest agreement is about power.** "AI could concentrate power and entrench autocracy or elites" is made by five voices from four viewpoint groups: Amodei, the AI 2027 authors, López-Portillo, Vertesi and colleagues, and Buterin. Nearly everyone names concentration as a core danger. They split on the cure, openness and diffusion against controlled centralization under oversight, and few notice that the second cure produces the concentration the first group fears.

**3. Opposing camps share premises that debate between them would never surface.** Doomers and boosters both assume enough intelligence quickly overwhelms physical and institutional limits, and differ only on whether that ends well. Safety advocates and lab leaders draw on the same pool of tests run by labs or with lab access for their evidence that models deceive. Hawks and pause advocates both assume frontier AI depends on a few scarce, trackable inputs, and want opposite things done with them. And opposed camps share faith in a human in the loop, while the evidence against it (people misjudging AI's effect on their own work, the speed of AI reasoning) sits in other groups and is never brought to bear.

**4. There is no conversation, only parallel monologues.** Most criticism (152 checked claims from 46 sources) targets categories such as "AI companies" or "doomers," not named people or arguments. The few direct hits between authors in the corpus are one-way: no target replies in its own text. A reciprocal-critique process of the kind Brin proposes would create an exchange the authors aren't having.

**5. Agreement on a word hides different demands.** Nearly everyone endorses "transparency," but the checked claims ask for different things: developers disclosing capabilities and incidents, reasons given to the person a decision affects, published model rules, disclosure that AI was used, usage data for researchers. No checked claim asks for training-data disclosure, and none weighs transparency's costs against security.

**6. The sharpest split is on timelines.** Amodei, Altman, Aschenbrenner, the AI 2027 authors and MIRI expect transformative AI within a few years; Narayanan and Kapoor, Marcus, LeCun, and Gebru and Bender do not. On jobs, the checked research finds gains and losses in narrow settings (support agents, freelance writers and image makers) and no broad labor-market disruption yet.

## Predictions coming due

The pilot logged 118 dated predictions and wrote a resolution rule for each in advance where it could; 15 are checkable as stated. Claude's draft verdicts, all provisional until other model families score the same rules blind:

| Prediction | Source | Deadline | Where it stands |
|---|---|---|---|
| Computer-using agents arrive, impressive but unreliable | AI 2027 | Aug 2025 | Met (rule written after the deadline) |
| GPT-5 loses any lead within a couple of months | Marcus | Oct 2025 | Met (rule written after the deadline) |
| A training run of about 10^27 FLOP | AI 2027 | Dec 2025 | Partial (rule written after the deadline) |
| China centralizes its AI research (first part) | AI 2027 | Aug 2026 | Not met, provisionally |
| Stock market up about 30% in 2026 | AI 2027 | Dec 31, 2026 | Near-certain miss on the index: the S&P 500 was up about 8.4% at Dec 28 |
| Systems that figure out novel insights (first part) | Altman | Dec 31, 2026 | Candidate met: in May 2026 nine outside mathematicians credited an OpenAI model with disproving Erdős's unit distance conjecture. OpenAI is the predictor's company, so the verdict rests on the outside mathematicians |
| Some model trained with about 100x 2023's largest compute (first part) | International AI Safety Report | Dec 31, 2026 | Not met on the pilot's baseline: the largest estimate found is about 19x |

The three December 31 items get a final check on January 1 against the official sources.

## Who bears the consequences

One lens the pilot has not yet applied systematically: give weight to the people who bear the consequences, in their own words, more than to those with the most power over the outcome. Read that way, the corpus is lopsided. Most of its voices build, fund, study or regulate AI. The only labor organization is the AFL-CIO, which documents AI already used to monitor and discipline workers. Freelancers appear only as data in a research paper. The voices from Africa, India and Latin America (Nyamnjoh and Timcke, Ghosh, Sangal, Toro, López-Portillo, Rodriguez) were added later, partly to correct that, and Audrey Tang's finding that models match local values less well the further a culture is from the United States points the same way. This is an observation about the pool, not a change to any counting rule.

## What would test this

- **Other model families** regrouping the claims blind (Pack F) and scoring the due predictions blind (Pack P). These are the only checks that can test the 55 percent figure and the draft verdicts.
- **People** checking a sample of claims against their passages, and saying what the extraction missed.
- **Nominations** of sources the pool lacks, judged against the published selection rules.
- **The author's signature** on the selection rules and decision records, after which sources picked under the drafts are rechecked.

The December 23 report, every claim with its checked passage, and the worker instructions are in this repository; the sources added since then follow in a later release.
