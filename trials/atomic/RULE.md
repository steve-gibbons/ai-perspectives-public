# Atomic-claims trial: splitting rule (written before any claim was split)

Status: proposed. Written by Claude on Dec 23, 2026 on the author's instruction "Run the trial", before any claim was split. Committed on its own so the order can be checked in the history.

Scope: viewpoint group D (policy, labor, institutions), its 91 counted claims on Brin's questions 1 to 4. Group D was chosen because it is the smallest group and all its sources are in English, so no translation stands between a piece and its checked passage.

Rule:
1. A piece states one thing that can be true or false on its own.
2. Split where a claim joins separate assertions: "and", "but", "while", a semicolon, or a list of separate proposals, harms or findings. A list of examples that only illustrates one assertion stays with it.
3. Keep a condition with what it conditions ("if X, then Y" is one piece), and keep a hedge ("may", "likely") with its piece.
4. A stated reason ("because", "since", "so") becomes its own piece when it is itself a claim about the world; the main piece stays.
5. Use the claim's own words. Only restore a subject the piece needs to stand alone. Keep attributions ("he says").
6. Each piece carries its parent claim's checked passage, which was already confirmed on the source page. A piece counts only if that passage states it or directly supports it. Otherwise it is set aside as "not in the checked passage", even if the source says it elsewhere. This is Claude's judgment, marked piece by piece for a person to check.
7. Pieces are numbered from the parent: D7-02a, D7-02b, and so on. A claim that makes one assertion gives one piece with the suffix "a".

Test, fixed with the rule:
- Candidate pairs: a counted piece against every other counted piece from another voice and every counted claim from groups A, B, C and E, on the same question, with embedding cosine >= 0.45 (all-mpnet-base-v2, the pinned revision used in results/SIMILARITY_GROUPS_EMBED.md).
- Inference model: cross-encoder/nli-deberta-v3-base, the pinned revision used in results/CLAIM_ENTAILMENT.md.
- Piece and piece say the same thing when each implies the other with chance >= 0.5.
- An unsplit claim from another group covers a piece when the claim implies the piece with chance >= 0.5 (one way, since the claim may bundle more).
- A piece is single-source when nothing from another voice matches or covers it.
- Comparison: the same one-way test on group D's unsplit claims, so the effect of splitting can be seen; and group D's single-source share under the one-pass groups.
