> Terms changed after review (Dec 19): "originality candidates" are now called single-source claims, and all counts now pass a quote check first. This file is kept as the reviewers saw it.

# AI perspectives: handoff for outside review

Paste the block below into each AI tool as one message, in a fresh chat, with no other text. Then paste the tool's whole answer back unedited. Full version: about 1,100 words, which fits the free tiers of ChatGPT, Gemini, Perplexity, Grok and DeepSeek. Siri: use the short version at the end (about 190 words), since spoken or typed Siri requests handle long text poorly and Siri may hand the question to ChatGPT.

Log for each run: the tool, the date, which version you pasted, and whether you reran it. Paste only this text; it contains nothing private.

## Full version

```text
OUTSIDE REVIEW REQUEST: AI PERSPECTIVES PILOT

First line of your answer: state your own name, the company that makes you, and the model or version you are running, as far as you know. If another company's model is answering on your behalf, say so.

You are one of several AI systems asked independently to review the design of a project. You are reviewing the plan, not its findings. Be candid and specific. Do not praise. Do not invent facts beyond what is written here; if something is unclear, say so in section 7.

THE IDEA
Science fiction author David Brin proposed using several AIs to compare recent books and speeches about the AI boom on five questions: (1) what's happening, (2) where it's heading, (3) proposals for least-bad outcomes, (4) the authors' criticisms of each other, (5) degree of useful originality. He warned that one AI summary would be "almost as dangerous as useful," and hoped several AIs, made to critique each other, could surface real wisdom and cut through a "sea of sameness." A commenter added: give each model a different job, keep disagreements instead of forcing consensus, and track predictions.

WHAT THE PILOT DID
- Sources: 41 public texts from 2023 to 2026, no book text. 31 commentators in five viewpoint groups (lab leaders and accelerationists; safety and existential-risk voices; skeptics; economics, labor and US policy; non-US, pluralist and religious voices, including Brin), plus 10 research papers on the empirical questions the commentators argue about.
- Extraction by slice: separate AI workers each read one group and recorded every author's claims on the five questions, with short quotes, the author's own hedging, dated predictions and the evidence offered (571 claims).
- Role split: separate workers, one job each: disagreement mapper and prediction tracker, assumption challenger, historical-parallels finder, research-versus-commentary checker, and claim clusterer.
- Originality counted, not judged: claims were grouped by meaning, then a script counted how many sources make each claim. Claims made by only one source are originality candidates (250 of 488 commentator claims).
- Disagreement preserved: no worker was asked for a verdict.
- Speculative stream ("the dreamers"): 14 works of fiction and speculative essay, from public-domain classics read in full (Forster's "The Machine Stops", Capek's R.U.R., Butler's Erewhon, Bierce) to modern fiction read only through author interviews and synopses (Asimov, Vinge, Banks, Stross, Chiang, Ishiguro, Lee and Chen's AI 2041, Wells's Murderbot, Brin's own Existence). Fiction is not scored as forecasting. Each work is mined for scenarios, failure and success mechanisms, imagined institutions and assumptions, then compared with the nonfiction.
- Outputs: a write-up, a disagreements map of 14 contested propositions, premises that opposing camps share, 118 tracked predictions with checks, 43 candidate books for a book-scale run with public stand-in material, and a participant kit (each person writes a dice-chosen lens, source set and odd constraint into their prompt; a shared critic pass labels every claim supported, speculative, contradicted or unsourced).
- Framing: a briefing for human readers, not a scorecard. It never ranks authors or declares winners.

HEADLINE FINDINGS (context only, not for review)
About half of claims come from only one source, so the "sea of sameness" is smaller than expected. The most useful findings are premises opposing camps share (doomers and boosters both assume enough intelligence quickly overwhelms physical and institutional limits). Transparency is the one near-universal consensus, and its costs go unexamined. Much of today's policy thinking appeared first in fiction, mostly uncredited.

KNOWN LIMITS
- Every AI worker so far was one model family (Claude), so independence is untested. This review is part of testing it.
- Sources were picked by hand; the selection shapes everything, including the originality counts.
- Pages were read through a summarizing fetch tool; some texts were partial or substitutes for blocked ones. Only 143 of 571 claims carry a verbatim quote.
- Grouping claims by meaning is a model judgment; only the counting is mechanical.
- Forecasts have no ground truth yet; outcomes of predictions already due were checked only by quick web search.
- Most modern fiction was read only through interviews and synopses; the fiction sample leans Anglophone and dystopian.

THREAT MODEL SUMMARY
Main risks are to integrity, not cost: curation capture (whoever picks sources steers the result); poisoned, edited or misattributed inputs; false consensus among models with overlapping training data; misquotes of named people; cherry-picked reruns; "the AI comparison found" quoted as neutral authority; copyright, heavier for fiction; silent edits to the data. Risks added by the outside checks: a majority of reviewing AIs mistaken for truth; reviewers that are not independent (one assistant may hand questions to another company's model; all share training data); free tiers silently truncating answers; vendors keeping what is pasted (so only public material is pasted); instructions hidden in source texts steering reviewers; fiction misread as forecast or endorsement; sources that change between releases (6 are flagged as monitored); people gaming the tally. Planned fixes: written selection rules with open nominations; a required verbatim quote for every claim, checked by script against saved source text; roles rerun on other vendors' models with human spot checks; every run logged, not just the best; agreement counted as independent voices, never treated as proof; a person reads the source for every disputed point; monitored sources re-checked before each release; short excerpts only; tagged releases and reviewed changes.

WHAT HAPPENS NEXT
Several AI tools review this plan independently. A person collects the answers, tallies which criticisms several reviewers raised, which only one raised, and which contradict each other, and decides what to change. Then the method scales toward about 100 books, using texts contributed by authors or publishers, or public stand-ins, and is published openly after review.

YOUR REVIEW
Answer using exactly these numbered headings, with up to five bullets under each, most important first. Start each bullet with a short bold label, then one or two sentences.
1. FLAWS: the most serious weaknesses in the method as described.
2. MISSING RISKS: ways this could go wrong or mislead people that the threat model does not mention.
3. MISLEADING RESULTS: specific ways a reader could draw a wrong conclusion from the outputs, even if the method works as intended.
4. BETTER ALTERNATIVES: changes to the method, or different approaches, that would serve the goal better, and why.
5. WHAT TO KEEP: parts of the design that should not change (at most three bullets).
6. FIRST CHANGE: the single change you would make first, in one sentence.
7. CONFIDENCE AND LIMITS: how confident you are in this review, and what you could not judge from this text.
```

## Short version (Siri, or any tool that cuts off the full version)

```text
OUTSIDE REVIEW REQUEST (SHORT VERSION)

First, state your name, maker and model. If another company's model is answering for you, say so.

Review the design of this project candidly; do not praise. A pilot used AI workers with different jobs to compare 41 public texts about AI (31 commentators across viewpoints, 10 research papers) on five questions: what's happening, where it's heading, best proposals, how authors criticize each other, and originality. Claims were extracted, grouped by meaning, and counted: claims made by one source only are originality candidates. Disagreements were kept, not resolved. Predictions are tracked with dates. A separate stream mines 14 works of fiction for failure mechanisms, not forecasts. Known limits: every worker so far was one AI model family; sources were hand-picked; few claims have verbatim quotes. The output is a briefing for people, not a scorecard. Several AIs are reviewing this plan independently and a person will tally their answers.

Answer with these headings, up to three bullets each:
1. FLAWS
2. MISSING RISKS
3. MISLEADING RESULTS
4. BETTER ALTERNATIVES
5. WHAT TO KEEP
6. FIRST CHANGE (one sentence)
7. CONFIDENCE AND LIMITS
```
