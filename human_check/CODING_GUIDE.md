# Human extraction check: coding sheet

Purpose: check, before the method scales, whether the AI found what a careful person finds in a source, and whether its quotes match the page. You code a few sources yourself without looking at the AI's extraction. A script then compares the two.

This is the short version, made to fill in on a phone. For each source you answer two things:

1. **Which of the five questions does it answer?**
2. **For each one it answers, what is the single strongest line?** Copy it word for word from the page.

About five lines per source. Your pasted text is the record: it is saved exactly as you send it.

## The five questions

- **Q1** What's happening now
- **Q2** Where it's heading (forecasts)
- **Q3** What should be done (proposals)
- **Q4** Criticism of other people's views or proposals
- **Q5** The most original idea in the piece, in your judgment (optional)

## Rules

1. Don't look at the AI's results for these sources until you've sent yours.
2. The line must be the author's own words, in their own voice, copied exactly. Aim for one or two sentences. Copy-paste on the phone is fine.
3. If the source doesn't answer a question, write `none`.
4. Pick the line you'd most want quoted if this source had only one line in a comparison.

## The sources (one per viewpoint group)

If you only have time for two, do A3 and C2.

- **A3** Sam Altman, "The Gentle Singularity" (June 2025): https://blog.samaltman.com/the-gentle-singularity
- **B3** Yoshua Bengio, "Reasoning through arguments against taking AI safety seriously" (July 2024): https://yoshuabengio.org/2024/07/09/reasoning-through-arguments-against-taking-ai-safety-seriously/
- **C2** Gary Marcus, "GPT-5: Overdue, overhyped and underwhelming" (Aug 2025): https://garymarcus.substack.com/p/gpt-5-overdue-overhyped-and-underwhelming
- **D4** JD Vance, remarks at the AI Action Summit, Paris (Feb 2025): https://presidency.ucsb.edu/documents/remarks-the-vice-president-the-artificial-intelligence-action-summit-paris-france
- **E6** Mustafa Suleyman, "We must build AI for people; not to be a person" (Aug 2025): https://mustafa-suleyman.ai/seemingly-conscious-ai-is-coming

## The template

Copy one block per source, fill in after each `|`, and paste it back. Start each block with the source ID.

```
A3
Q1 | 
Q2 | 
Q3 | 
Q4 | 
Q5 | 
```

Example of a filled line: `Q2 | 2026 will likely see the arrival of systems that can figure out novel insights.`

Several people can code the same source; the script compares coders with each other too.

## What the comparison measures

Run: `python3 tools/compare_human_coding.py .` (writes human_check/COMPARISON.md)

- **Question coverage:** for each question, did you and the AI both say the source answers it, or only one of you?
- **Quote accuracy, part 1 (on the page):** is your line word for word on the page? Checked against a saved copy of the page (INTAKE/normalized/sources/) when one exists, otherwise against a browser text check recorded in human_check/page_checks.json.
- **Quote accuracy, part 2 (in the AI's claims):** did the AI pick the same passage? Each line gets one of: same passage (the texts share five or more words in a row), same idea in other words, or not in the AI's claims. It also notes whether the AI filed that passage under the same question.
- **Q5:** whether the passage you picked as most original is one the AI's count marks as a single-source claim. These differ on purpose: the count says only that no other source in the pilot made the claim, while you are judging novelty.

Limits: in this pilot the AI listed claims under all four of Q1 to Q4 for all five sources, so coverage mainly shows whether you agree each question is really answered. The quote checks carry most of the weight.
