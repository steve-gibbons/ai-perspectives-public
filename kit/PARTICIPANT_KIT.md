# Participant kit: add your own angle, then let everyone check it

The pilot gives every model a different job so the results don't collapse into one bland average. This kit extends that to people. Each participant explores a different corner of the material by writing a few "uniqueifiers" into their prompt. The prompt itself is the record: anyone can rerun it and check the result. Then every idea goes through the same shared critic pass.

You need: any chat LLM, the source list (sources.md), and about 30 minutes.

## Step 1. Roll your uniqueifiers

Roll dice (or pick by hand if you have a reason, and say so). Rolling keeps people from all choosing the same popular lens.

**Lens (roll 2d6, read the total)**

| Roll | Lens |
|---|---|
| 2 | A 1950s science fiction writer |
| 3 | An insurance actuary pricing AI risk |
| 4 | An evolutionary biologist |
| 5 | A labor historian |
| 6 | A small-business owner in a developing country |
| 7 | A central banker |
| 8 | A trial lawyer looking for who is liable |
| 9 | A military logistics officer |
| 10 | A school teacher with 30 students |
| 11 | An ecologist thinking about energy and water |
| 12 | A theologian or moral philosopher |

**Sources (roll 1d6 three times, read the group, then pick any one source from that group in sources.md)**

| Roll | Group |
|---|---|
| 1 | A: lab leaders and accelerationists |
| 2 | B: safety and existential-risk voices |
| 3 | C: skeptics and "normal technology" |
| 4 | D: economics, labor, US policy |
| 5 | E: non-US, pluralist, religious, Brin |
| 6 | F: research papers |

**Odd constraint (roll 1d12)**

| Roll | Constraint |
|---|---|
| 1 | Argue from the source whose view you find least persuasive. |
| 2 | Assume the most widely shared claim in the corpus is wrong. Explain how. |
| 3 | Use only claims that appear in exactly one source (results/single_source_claims.md). |
| 4 | Find something all three of your sources take for granted, and attack it. |
| 5 | Make one forecast with a date and a test someone can run on that date. |
| 6 | Propose a policy that both a lab leader and a labor union could sign. |
| 7 | Find a historical parallel nobody in your sources uses. |
| 8 | Look 30 years out instead of 3. |
| 9 | Take the point of view of the AI systems themselves. |
| 10 | Find where your three sources would agree, if they used the same words. |
| 11 | Argue that the whole debate is asking the wrong question. |
| 12 | Find the cheapest experiment that would settle one disagreement. |

## Step 2. Write your prompt with the uniqueifiers in it

Copy this template, fill in the brackets, and paste the three sources (or their claim lists from the extractions folder) after it.

> You are helping with an open comparison of recent writing about the AI boom. Use this lens: [LENS]. Work only from these sources: [SOURCE 1], [SOURCE 2], [SOURCE 3]. Follow this constraint: [CONSTRAINT].
> Produce 3 to 5 ideas. For each idea give: the idea in one or two sentences; which source passages it rests on (quote 25 words or fewer, with the source name); what would show it is wrong. Mark anything that goes beyond the sources as "my speculation". Do not smooth over disagreements between the sources.

Save the exact prompt and the model's answer together, with the model name and date. That pair is your submission.

## Step 3. Run the shared critic pass

Every submission, from every participant, goes through this same prompt, ideally on a different model from the one that produced it.

> You are a strict, fair reviewer. Below is a prompt and the answer it produced, plus the source texts it cites.
> For every claim in the answer, label it one of:
> SUPPORTED (a cited source says this; quote the line),
> SPECULATIVE (goes beyond the sources but does not contradict them; say what evidence would test it),
> CONTRADICTED (a cited source, or another source in the corpus, says otherwise; quote it),
> UNSOURCED (no source given and none found).
> Then list: any idea that is genuinely new relative to the sources; any disagreement the answer hid; and one question the participant should take further.
> Do not rewrite the ideas. Do not judge whether you like them.

## Step 4. Share

Post the prompt, the answer, and the critic's labels together. Wild ideas are welcome. They survive if they hold up under Step 3, and they stay labeled "speculative" until someone tests them.

Why this works: the uniqueifiers send each person to a different corner, so the group covers more ground than any single model would. The critic pass is identical for everyone, so wildness is never confused with support. And because everything is in the prompt, anyone can rerun any submission and see whether they get the same thing.
