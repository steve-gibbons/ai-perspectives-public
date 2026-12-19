# Group cross-check of plan reviews

After several tools have reviewed the plan, combine their answers this way. Steve decides what to adopt; the tally only organizes the input.

## 1. Collect

Save each review as `plan-review/reviews/<tool>-<YYYYMMDD>-run<N>.md` using the log template. Siri and ChatGPT count as one voice wherever Siri handed the question to ChatGPT, or where their answers match closely.

## 2. Break answers into points

Copy each bullet into `TALLY.csv` as one row: the heading it came under (flaw, missing risk, misleading result, alternative, keep, first change), the tool, and the bullet's label and text. Keep the reviewer's wording.

## 3. Group the same point

Give points that make substantially the same criticism the same `point_id`. Same topic is not enough; it has to be the same complaint or suggestion. A model can help with this step, but a person checks the grouping.

## 4. Sort into four piles

- **Raised by several reviewers:** count independent voices (Siri plus ChatGPT as one). Strong candidates, but shared training data can make every tool wrong the same way, so still judge each on its merits.
- **Raised by only one reviewer:** read these carefully. Unique criticisms are often the most valuable, and they are what this project exists to surface.
- **Contradicting each other:** one reviewer says keep X, another says change X. List both sides side by side.
- **Already covered:** the point is already in THREAT-MODEL.md or TODO.md. Note where.

## 5. Decide

For each point, Steve records: adopt, adapt, reject or later, with a one-line reason. Adopted items go into TODO.md. The number of reviewers who raised a point is never by itself a reason to adopt or reject it.

## 6. Publish

Keep the tally and the decisions in the repo (`plan-review/TALLY.csv`, `plan-review/DECISIONS.md`), including rejected points and the reasons, so others can see how the plan was challenged.
