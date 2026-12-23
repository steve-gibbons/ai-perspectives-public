# Jobs for the other AI tools (Phase 1, step 4)

Every extraction in this pilot so far was done by one model family (Claude). These packs let other families do the same work independently, in free tiers, so the results can be compared mechanically. Steve suggested both jobs on Dec 19.

Ground rules from the cross-check kit still apply: paste the prompt exactly as written, log every run (crosscheck/RUN_LOG.csv), paste only public material, and use tools that can open web pages (a tool that can't should answer CAN'T OPEN, and that answer is logged too).

Where to start: `crosscheck/HANDOFF.md` (how to take a job and return it) and `crosscheck/JOBS.md` (what is open, generated from the files in this repository).

## Pack D: independent extraction

Files: `crosscheck/batches/extract-A3.md`, `-B3`, `-C2`, `-D4`, `-E6` (the same five sources as the people check).

Each prompt asks the tool to open the page and list the author's assertions under Q1 to Q5, each as the author's exact words. The reply uses the same template as the people check, so one script scores people, Claude and the other families side by side.

How to record: save the tool's reply as `INTAKE/raw/other-ai/extraction/<tool>-<ID>.txt` (for example `gemini-C2.txt`), then run `python3 tools/compare_human_coding.py .`. For each line the script reports whether it is on the page word for word, whether Claude picked the same passage, and under which question.

What it tells us: claims the other families find and Claude missed (and the reverse), and how often each family quotes accurately. Coverage is per question; with up to 8 assertions per question from the tools and one line per question from people, compare passages, not totals.

## Pack E: missed gems

Files: `crosscheck/batches/gems-<ID>.md`, one per source, listing every claim the quote gate set aside (118 claims across 21 sources after the arXiv check on Dec 19).

Each prompt asks the tool to find the passage where the author makes each claim, and say whether the claim is worth restoring and why.

How to record: save the reply as `INTAKE/raw/other-ai/gems/<tool>-<ID>.txt`, then run `python3 tools/check_gems.py .`.

Rules, fixed before any run:
- A tool's verdict never restores a claim. A claim comes back only when a quote passes the mechanical check: found in a saved copy of the page, or confirmed by the browser's text filter and recorded in `provenance/spans_gems.json` (match "matched"). Then `tools/check_quotes.py` admits it like any other.
- Agreement between tools only flags a claim for Steve: two or more independent model families saying FOUND and restore yes. Tools on the same model count as one family (ChatGPT, Duck.ai, Copilot and Siri as OpenAI).
- A tool saying NOT FOUND where Claude had claimed something is worth a look too: it may mean the extraction drifted.

## Pack F: blind re-clustering (added Dec 22, after the second review round)

Files: `crosscheck/recluster/recluster-Q1-fine.md` to `recluster-Q4-broad.md`: one batch per question and per granularity, eight in all, each 2,300 to 3,100 words.

The 62 percent single-source figure rests on Claude's clustering alone. Each batch gives another model family the counted commentator claims for one question, under neutral ids in a fixed shuffled order, with no source, author or viewpoint group, and asks it to group them by meaning. The **fine** batches group only near paraphrases; the **broad** batches group statements that take the same underlying position. Running both gives a range rather than one figure.

How to record: save the reply as `INTAKE/raw/other-ai/clusters/<tool>-Q<n>-<fine|broad>.txt` (for example `gemini-Q2-broad.txt`), then run `python3 tools/compare_clusters.py .`. It writes `crosscheck/recluster/COMPARISON.md`: the single-source share under each tool's grouping beside Claude's, and agreement with Claude's clusters (pair precision and recall, and the adjusted Rand index).

Rules, fixed before any run:
- The single-source figure in the report is restated as a range only once at least one other family has done all four questions at one granularity.
- Agreement with Claude is not correctness: two clusterers can share a bias. A large gap between families is a finding to report, not a vote to settle.
- Tools on the same model count as one family, as for Pack E.

## Sizing

Each extraction prompt is under 250 words plus the page the tool reads. Gem batches run 100 to 650 words. If a free tier truncates, split the batch and log both halves.

## Suggested order

1. Pack D for A3 and C2 in two or three tools from different families (for example Gemini, Grok, DeepSeek or Perplexity, and one OpenAI-based tool).
2. Pack F, all eight batches, in one tool from another family (for example Gemini or Grok), then the same in a second family. This is the test the second review round asked for most.
3. Pack E for B2 first (Hinton's talk transcript, 9 claims; the page blocked the browser here, so other tools may reach it), then the arXiv papers still open (F3, F4, F5, F6, F9: one or two weak claims each), then the eight web pages with one weak claim each. PDF sources (D1, D2, D3, E2, F2) can be run too, but a passage found there can't be checked here until the local snapshot step, so those gems stay flagged but pending.
