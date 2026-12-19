# Jobs for the other AI tools (Phase 1, step 4)

Every extraction in this pilot so far was done by one model family (Claude). These two packs let other families do the same work independently, in free tiers, so the results can be compared mechanically. Steve suggested both jobs on Dec 19.

Ground rules from the cross-check kit still apply: paste the prompt exactly as written, log every run (crosscheck/RUN_LOG.csv), paste only public material, and use tools that can open web pages (a tool that can't should answer CAN'T OPEN, and that answer is logged too).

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

## Sizing

Each extraction prompt is under 250 words plus the page the tool reads. Gem batches run 100 to 650 words. If a free tier truncates, split the batch and log both halves.

## Suggested order

1. Pack D for A3 and C2 in two or three tools from different families (for example Gemini, Grok, DeepSeek or Perplexity, and one OpenAI-based tool).
2. Pack E for B2 first (Hinton's talk transcript, 9 claims; the page blocked the browser here, so other tools may reach it), then the arXiv papers still open (F3, F4, F5, F6, F9: one or two weak claims each), then the eight web pages with one weak claim each. PDF sources (B4, D1, D2, D3, E2, F1, F2) can be run too, but a passage found there can't be checked here until the local snapshot step, so those gems stay flagged but pending.
