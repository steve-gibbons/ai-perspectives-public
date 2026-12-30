# Claude's one-pass recluster (Dec 23, 2026)

Status: proposed. On the author's instruction "Recluster" (Dec 23, 2026), Claude grouped every counted commentator claim again in one pass per question, from the Pack F broad prompts (the blind statements under neutral ids c001, c002, ..., in a shuffled order with no source, author, group or entry date shown). The grouping rule was Pack F's broad rule, which matches the grain of the Phase 1 clusters: same underlying position, even if detail or emphasis differs.

- Q1.txt to Q4.txt: the groups, one per line, in Pack F's reply format.
- key.json: a frozen copy of the neutral-id key these groups were made against (crosscheck/recluster/key.json is rebuilt whenever the claims change).

This is the same model family that made the original clusters, so it tests order, not independence. Pack F with other model families is still the independence test. Results: results/RECLUSTER_ONEPASS.md (tools/recluster_onepass.py).
