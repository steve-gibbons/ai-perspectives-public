# Independent check prompt — Prediction outcomes (Gap 1)

**Purpose:** Produce an independent verdict on any row from `results/prediction_outcomes_draft_2026-12.md` without seeing the agent draft first (or after seeing only the prediction text and check description).

**How to use:** Copy the prompt below into another model family (ChatGPT, Gemini, Grok, DeepSeek, etc.). Run on one or more IDs. Return the structured block. Two independent families + author ruling required before promotion.

---

## Prompt (copy from here)

You are checking whether a published prediction about AI has been met, partly met, missed, is still too early, or cannot be judged from public evidence.

Prediction ID: [INSERT ID e.g. B1-01]
Source: [INSERT]
Prediction text: [INSERT exact prediction]
Horizon / deadline: [INSERT]
Suggested check: [INSERT the “check” field]

Instructions:
1. Search only public, primary or high-quality secondary sources (lab announcements, Epoch AI or equivalent compute trackers, major leaderboards such as LMArena, official funding disclosures, peer-reviewed or expert assessments, government statistics).
2. Do not invent evidence. If you cannot find sufficient public evidence, say so.
3. Give one of these verdicts only: met | partly met | missed | too early | can’t tell.
4. State confidence: high | medium | low.
5. List 1–4 concrete sources with dates (title or short description + URL if possible).
6. One short paragraph of reasoning (max 80 words).
7. Note any important ambiguity in the prediction wording that affects the verdict.

Return exactly in this format:

```
ID: 
Verdict: 
Confidence: 
Sources:
- 
- 
Reasoning: 
Ambiguity notes: 
```

---

## Return location

Save replies as `INTAKE/raw/other-ai/scoring/<tool>-<ID>.txt` (or batch multiple IDs in one file if the tool allows). Then freeze with the usual tools.

## Status

This prompt file is candidate / generated. It does not itself constitute an independent check.
