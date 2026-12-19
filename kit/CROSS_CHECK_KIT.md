# Cross-check kit: sanity checks with other AI tools

Every analysis role in this pilot ran on one model family (Claude). This kit lets anyone check the results with other tools, including free tiers, and then combine the checks. The goal is to find errors and hidden agreement, not to vote on truth.

Planned tools: ChatGPT, Gemini, Perplexity, Grok and DeepSeek (free versions), and Siri.

**Independence note:** Siri can hand questions to ChatGPT, so a Siri answer may really be a ChatGPT answer. Record Siri results separately and don't count Siri and ChatGPT as two independent votes when they agree. More broadly, all of these models learned from overlapping public data, so agreement among them is weaker evidence than it looks.

## Ground rules

1. **Paste the inputs; don't ask the tool to remember.** Each prompt works on the text you paste with it.
2. **Keep batches small for free tiers.** Use the ready-made batches in `crosscheck/batches/` (10 claims each, about 1,500 words). If a tool truncates or refuses, split the batch in half.
3. **Log every run, not just the best one.** If you rerun a prompt, log both runs. A result that only appears on the third try is a result worth knowing about.
4. **Don't edit the prompt between tools.** Use the exact text below so results are comparable. If you must change it, log the change.
5. **Paste only public material.** Free tiers may keep what you paste and train on it. Paste the batches and the plan brief only; never paste private notes, unreleased drafts, personal data or copyrighted fiction beyond short quotes.
6. **Check the answer is complete** before logging it: every claim ID in the batch should appear. If some are missing, the tool truncated; log it as partial and rerun the rest.
7. **Tools with web search should use it** (Perplexity, and others when available) for checks A and C, and should give the links they used.

## Check A: attribution check (does the source really say this?)

Use with: `crosscheck/batches/attribution-*.md`

> I am checking whether paraphrased claims are faithful to their sources. Below are claims, each with an ID, a paraphrase, a short quote where available, and the source link. For each claim, open or search for the source if you can. Then answer in a table with columns: ID; VERDICT (FAITHFUL, DISTORTED, NOT FOUND, or CAN'T CHECK); the exact sentence from the source that supports your verdict (25 words or fewer); and a one-line reason. FAITHFUL means the source says this. DISTORTED means the source says something different, weaker, stronger, or attributes it to someone else. NOT FOUND means you looked and could not find it. CAN'T CHECK means you could not open or search the source. Do not guess; use CAN'T CHECK when unsure.

## Check B: single-source challenge (is this claim really unique?)

Use with: `crosscheck/batches/single-source-*.md`

> The claims below were each found in only one of 31 recent essays, speeches and reports about AI (listed at the end). For each claim, answer in a table with columns: ID; ALSO MADE BY (any other author or source, inside or outside the list, who made substantially the same claim before or around the same time, with a link or citation if you can; or "none known"); CONFIDENCE (high, medium, low); and a one-line note. Only count a match if it is substantially the same proposition, not just the same topic. Do not invent citations: if you are not sure a source exists, say "none known".

## Check C: prediction outcome check (did it happen?)

Use with: `crosscheck/batches/predictions-due.md`

> Below are predictions made in 2023 to 2025 about AI, each with an ID, the prediction, its horizon and a suggested check. Today's date is [DATE]. For each, answer in a table with columns: ID; OUTCOME (MET, PARTLY MET, MISSED, TOO EARLY, or CAN'T TELL); the evidence, with a link to a primary source (official statistics, the organization's own announcement, or a credible expert assessment); and a one-line reason. If your knowledge stops before the horizon date and you cannot search the web, answer CAN'T TELL and say so.

## Recording results

Copy `crosscheck/RESULTS_TEMPLATE.md` once per tool per run, fill it in, and save it under `crosscheck/results/` with the name `<tool>-<check>-<batch>-<YYYYMMDD>-run<N>.md`. Paste the tool's full answer, not a summary.

## The collective cross-check

When several tools have run the same batch:

1. **Tally per claim.** For each claim ID, list each tool's verdict side by side (`crosscheck/TALLY_TEMPLATE.csv`). Count Siri and ChatGPT as one voice if they agree.
2. **Sort into three piles.**
   - *All agree with the pilot* (for example, everyone says FAITHFUL): low priority, but spot-check a few anyway, because shared training data can make every tool wrong the same way.
   - *Split:* tools disagree with each other. Flag for human review.
   - *All disagree with the pilot:* flag for human review first. This is where errors in the pilot are most likely.
3. **Human review decides.** A person opens the source, reads the passage, and records the final verdict and the reason in the tally. Tool agreement alone never settles anything; the source text does.
4. **Look for patterns, not just verdicts.** Does one tool keep finding matches the others miss? Does one source keep getting DISTORTED verdicts? Those patterns say more about reliability than any single claim.
5. **Publish the tally,** including the splits and the claims where tools were wrong, in `results/cross_check_summary.md`.

## Making new batches

`tools/make_batches.py` builds the batch files from the extractions. It uses a fixed random seed, so anyone running it gets the same sample; change the seed and note it to draw a different sample.
