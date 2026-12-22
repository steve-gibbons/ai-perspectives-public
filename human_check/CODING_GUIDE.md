# Human check of the AI's work: coding guide (version 2)

The quote gate shows that each counted claim's passage is on the source page. That is one of three separate questions, and the other two need people:

1. **Exists:** is the passage on the page? The gate checks this; for now every counted claim passed through the browser, which is provisional until saved copies are checked.
2. **Supports:** does the passage actually back the AI's claim, or does the claim say more, less or something else?
3. **Faithful in context:** read around the passage. Does the claim represent the author's own position, or is it a hypothetical, someone else's view the author reports, a quip, or a hedged point with the hedge dropped?

A fourth question, **recall**, asks what the AI missed. It can only be measured by coding whole sources without looking at the AI's claims.

Version 1 of this guide asked for one strongest line per question. That can show whether the AI found the same passage, but not how much it missed or whether its other claims hold. Version 2 replaces it with three parts. Your pasted text is the record: it is saved exactly as you send it, frozen by hash, and never edited.

## Part A: support check (43 claims)

The list is human_check/SUPPORT_SAMPLE.md. It is a stratified sample of counted claims: 8 from each commentator group (6 from group D, where only three sources have checked claims) and 5 from the research papers, split by kind of evidence, with no more than 2 from one source. A script drew it, so anyone can reproduce it.

For each claim, open the link, find the passage, and read the paragraphs around it. Then write one line:

```
A4-14 | S partly | F yes | Q ok | the passage doesn't mention nuclear power
```

- **S (supports):** `yes` if the passage says what the claim says; `partly` if the claim adds, drops or strengthens something; `no` if the passage doesn't back it.
- **F (faithful in context):** `yes`, or `no:` and one reason: `hypothetical`, `reported` (the author describes someone else's view), `hedge dropped`, `overstated`, `out of context`, or `other`.
- **Q (question):** `ok` if it's filed under the right question, or the right one (`Q1` to `Q4`).
- **Note:** optional, a few words, after the last `|`.

Rules: judge the passage against the claim, not whether the claim is true. If you can't open the page, skip the claim and say so on a line starting with `#`.

## Part B: whole-source coding, for recall (A3 and C2)

Pick a short source: A3 (Sam Altman, "The Gentle Singularity": https://blog.samaltman.com/the-gentle-singularity) or C2 (Gary Marcus, "GPT-5: Overdue, overhyped and underwhelming": https://garymarcus.substack.com/p/gpt-5-overdue-overhyped-and-underwhelming). Don't look at the AI's claims for it first.

List **every** assertion the author makes in their own voice on the four questions, one line each, copied word for word from the page (one or two sentences). Several lines per question is expected.

```
C2
Q1 | 
Q1 | 
Q2 | 
Q3 | 
Q4 | 
```

- **Q1** What's happening now
- **Q2** Where it's heading (forecasts)
- **Q3** What should be done (proposals)
- **Q4** Criticism of other people's views or proposals
- **Q5** (optional) The most original idea in the piece, in your judgment

If a question isn't answered, write `Q3 | none`. Skip views the author only reports from others.

## Part C: a second coder

Agreement between people shows how much of any disagreement with the AI is just disagreement between people. A second person codes Part A claims 1 to 15 (marked "second coder too" in the sample) and one Part B source, under their own name, so each coder's answers stay separate.

## Sending it back

Paste each part into the chat, starting with a line that says who coded it and which part, for example `Steve, Part A` or `Sean, Part B, C2`. It is saved as:

- Part A: INTAKE/raw/human-coding/support/<coder>.txt
- Part B: INTAKE/raw/human-coding/<coder>-<source ID>.txt

## What the scripts measure

- `python3 tools/score_support_check.py .` (Parts A and C) writes human_check/SUPPORT_RESULTS.md and provenance/verification_states.json:
  - **Support rate:** share of coded claims whose passage supports the claim, with "partly" counted separately. This is the precision measure.
  - **Fidelity rate:** share faithful to the author in context, with the reasons when not.
  - **Question agreement:** share filed under the right question.
  - **Agreement between coders:** percent agreement and Cohen's kappa on support and fidelity, over claims coded twice.
  - **Three states per claim:** exists, supports and fidelity, kept separate. A claim nobody has coded stays "unchecked" for support and fidelity, whatever the gate says; coders who disagree make it "disputed".
- `python3 tools/compare_human_coding.py .` (Part B) writes human_check/COMPARISON.md: for each of your lines, whether it is on the page and whether the AI has the same passage, possibly the same idea, or nothing. **Recall** is a range: same passage only, then with "same idea" matches added. Those are word-overlap guesses, so each one is confirmed or rejected by hand.

Limits: 43 claims and two sources are a first measure, not a full validation. Recall from short sources may not hold for long ones, and a sample this size gives wide error bars. The results say how far to trust the counts; they don't change any claim by themselves. A claim that fails support or fidelity is corrected through CORRECTIONS.md.
