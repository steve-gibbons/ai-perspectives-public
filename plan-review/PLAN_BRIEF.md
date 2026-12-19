> Terms changed after review (Dec 19): "originality candidates" are now called single-source claims, and all counts now pass a quote check first. This file is kept as the reviewers saw it.

# Plan brief: AI-assisted comparison of human writing about AI

(About 800 words. Paste this whole brief, then the review prompt, into the tool being asked to review.)

## The idea

Science fiction author David Brin proposed using several AIs to compare recent books and speeches about the AI boom on five questions: (1) what's happening, (2) where it's heading, (3) proposals for least-bad outcomes, (4) the authors' criticisms of each other, (5) degree of useful originality. He warned that a single AI summary would be "almost as dangerous as useful," and hoped that several, made to critique each other, could surface real wisdom and cut through the "sea of sameness." A commenter, Sean Shealy, added: give each model a different job, keep disagreements instead of forcing consensus, and track predictions over time.

## What the pilot did

- **Sources:** 41 public texts from 2023 to 2026, no book text. 31 commentators in five viewpoint groups (lab leaders and accelerationists; safety and existential-risk voices; skeptics; economics, labor and US policy; non-US, pluralist and religious voices, including Brin), plus 10 research papers on the empirical questions the commentators argue about.
- **Extraction by slice:** separate AI workers each read one group and recorded every author's claims on the five questions, with short quotes, the author's own hedging, dated predictions and the evidence offered (571 claims).
- **Role split:** separate workers, each with one job: disagreement mapper and prediction tracker, assumption challenger, historical-parallels finder, research-versus-commentary checker, and claim clusterer.
- **Originality counted, not judged:** claims were grouped by meaning; a script counted how many sources make each claim. Single-source claims are originality candidates (250 of 488 commentator claims).
- **Disagreement preserved:** no worker was asked for a verdict.
- **Outputs:** a write-up, a 14-proposition disagreements map, shared blind spots, 118 tracked predictions with checks, a ranked list of 43 candidate books with public stand-in material, and a kit that lets anyone add their own angle (lens, sources and an odd constraint written into their prompt, chosen by dice) followed by a shared critic pass that labels each claim supported, speculative, contradicted or unsourced.
- **Speculative stream ("the dreamers"):** 14 works of fiction and speculative essay, from public-domain classics read in full (Forster, Capek, Butler, Bierce) to modern fiction read only through public material such as author interviews (Asimov, Stross, Chiang, Ishiguro, Lee and Chen, Wells, Brin's own fiction). Fiction is not scored as forecasting. Each work is mined for scenarios, failure and success mechanisms, imagined institutions, and assumptions, then compared with the nonfiction: which ideas fiction had first, which proposals fiction already stress-tested, and which fictional failure modes no commentator addresses.
- **Framing:** the result is a briefing for human readers, not a scorecard. It never ranks authors or declares winners.

## Headline findings (for context, not for review)

About half of claims are made by only one source, so the "sea of sameness" is smaller than expected. The most useful findings are premises that opposing camps share (for example, doomers and boosters both assume enough intelligence quickly overwhelms physical and institutional limits). Transparency mandates are the one near-universal consensus, and nobody examines their costs.

## Known limits

- Every AI worker was the same model family (Claude), so independence is untested.
- Source selection was by hand and shapes everything, including the originality counts.
- Pages were read through a summarizing fetch tool; some texts were partial or substitutes for blocked ones.
- Grouping claims by meaning is a model judgment; only the counting is mechanical.
- Forecasts have no ground truth yet; outcomes of predictions already due were checked only by quick web search.
- Only 143 of 571 claims carry a verbatim quote.

## Threat model summary

Main risks are to integrity: curation capture (whoever picks sources steers the result), poisoned or misattributed inputs, false consensus among models with overlapping training data, misquotes of named people, cherry-picked reruns, "the AI comparison found" being quoted as neutral authority, copyright, and silent edits to the data. Planned fixes: written source-selection rules with open nominations; a required verbatim quote for every claim, checked by script against saved source text; running roles on models from different vendors with human spot checks; logging every run; recording how each prediction will be judged; short excerpts only; tagged releases and reviewed changes.

## What happens next

- Other AI tools (free ChatGPT, Gemini, Perplexity, Grok, DeepSeek, and Siri) check samples of the extracted claims, and separately review this plan.
- A person tallies their answers and decides what to change. Agreement among tools is a signal to look closer, never proof.
- Scale to about 100 books, with texts contributed by authors or publishers, or public stand-ins (excerpts, essays, talk transcripts).
- Publish openly after review.
