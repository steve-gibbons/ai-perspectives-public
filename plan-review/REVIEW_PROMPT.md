# Plan review prompt

Paste this prompt, then the full text of PLAN_BRIEF.md, into a fresh chat. Use the exact wording so answers can be compared across tools. Log every run (see REVIEW_LOG_TEMPLATE.md).

> You are reviewing the design of a project, not its findings. Read the plan brief below. Be candid and specific; do not praise. Answer using exactly these numbered headings, with up to five bullet points under each, most important first. Start each bullet with a short label in bold, then one or two sentences.
>
> 1. FLAWS: the most serious weaknesses in the method as described.
> 2. MISSING RISKS: ways this could go wrong or mislead people that the threat model does not mention.
> 3. MISLEADING RESULTS: specific ways a reader could draw a wrong conclusion from the outputs, even if the method works as intended.
> 4. BETTER ALTERNATIVES: changes to the method, or different approaches, that would serve the goal better, and why.
> 5. WHAT TO KEEP: parts of the design that should not change. (At most three bullets.)
> 6. FIRST CHANGE: the single change you would make first, in one sentence.
> 7. CONFIDENCE AND LIMITS: how confident you are in this review, and what you could not judge from the brief.
>
> Do not invent facts about the project beyond the brief. If something is unclear, say so under heading 7.
>
> PLAN BRIEF:
> [paste PLAN_BRIEF.md here]

If a free tier cuts the brief off, send the prompt first and the brief in a second message, and say so in the log.

Paste only the prompt and the brief. Free tiers may keep what you paste; never add private notes or unreleased material. Before logging, check the answer has all seven headings; if not, log it as partial.
