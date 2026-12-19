> The reviews themselves moved to INTAKE/raw/outside-reviews/ on Dec 19 (LORE intake: kept exactly as received, frozen by hash). This folder keeps the derived tally.

# Responses to the outside review

One file per tool per run: `<tool>-<YYYYMMDD>-run<N>.md` (for example `gemini-20261219-run1.md`). Each file holds:

- Tool, tier and the model the tool named in its first line
- Date and time
- Version pasted (full or short)
- Run number (log reruns too, not just the best answer)
- For Siri: whether it handed the question to ChatGPT
- The tool's whole answer, unedited

## Group evaluation

`TALLY.csv` is the input for the group evaluation. Each row is one point, with every reviewer who raised it, the independent voices (OpenAI-family tools count as one voice; Claude is listed separately as a weaker voice), and an empty decision column. The narrative version is `../GROUP-EVAL-INPUT.md`. Each point then lands in one pile:

- **several:** raised by two or more independent voices (Siri and ChatGPT count as one if Siri handed off or their answers match)
- **one:** raised by a single reviewer (read these closely; unique criticisms are often the most useful)
- **contradicts:** reviewers disagree with each other
- **covered:** already in THREAT-MODEL.md or TODO.md

Steve records a decision for each point: adopt, adapt, reject or later, with a one-line reason. The number of reviewers raising a point is never by itself the reason.
