"""Build Pack F: blind re-clustering of the counted commentator claims by another AI family.

The 62 percent single-source figure rests on one clustering, made by Claude.
Pack F asks a different model family to group the same counted claims by
meaning, at two granularities, so the figure can be reported as a range and
the two clusterings compared (tools/compare_clusters.py).

Claude's clusters never cross questions, so there is one batch per question
(Q1 to Q4) and per granularity:
  fine   only statements that make the same claim, near paraphrases
  broad  statements that take the same underlying position, even if they
         differ in detail or emphasis
The tool sees only the paraphrased claims under neutral ids (c001, c002, ...)
in a fixed shuffled order: no source, author or viewpoint group, so grouping
can't follow the camps. Names that appear inside a claim are part of what it
says (for example the target of a criticism), not who made it. The key from neutral ids back to claim ids is in
crosscheck/recluster/key.json.

Usage: python3 tools/make_recluster_pack.py <repo_root>
Writes crosscheck/recluster/recluster-Q<n>-<fine|broad>.md and key.json.
"""
import hashlib, json, os, sys

root = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else ".")
SEED = "ai-perspectives recluster pack v1 2026-12-22"
J = lambda p: json.load(open(os.path.join(root, p), encoding="utf-8"))
status = J("provenance/claim_status.json")
claims = {}
for L in "ABCDE":
    for s in J(f"extractions/{L}.json"):
        for c in s["claims"]:
            if status[c["cid"]]["gate"] == "counted":
                claims[c["cid"]] = c
QN = {1: "what is happening now with AI", 2: "where AI is heading (forecasts)",
      3: "what should be done about AI (proposals)", 4: "criticisms of other people's views or proposals about AI"}
RULE = {
    "fine": "Put two statements in the same group only if they make the same claim: a reader would call one a paraphrase of the other. Statements that are related, or that agree in general but differ in what exactly they assert, go in separate groups.",
    "broad": "Put statements in the same group when they take the same underlying position, even if they differ in detail, degree or emphasis. Keep statements apart when they take different positions, even on the same topic.",
}
PROMPT = """Below are {n} statements, each a short paraphrase of a claim from public writing about AI. All of them are about {topic}.

Group the statements by meaning. {rule}

Rules:
- Use every id exactly once. A statement that matches no other is a group of one.
- Judge only what each statement says. Do not guess who wrote it.
- Do not add, drop or rewrite statements.

Reply only with lines in this format, one group per line, and nothing else:
G1 | c003, c017, c044 | a few words naming what the group asserts
G2 | c008 | ...

Statements:
{items}
"""

out = os.path.join(root, "crosscheck", "recluster")
os.makedirs(out, exist_ok=True)
for f in os.listdir(out):
    if f.startswith("recluster-") and f.endswith(".md"):
        os.remove(os.path.join(out, f))
key = {"seed": SEED, "batches": {}}
for q in (1, 2, 3, 4):
    cids = sorted((cid for cid, c in claims.items() if c["q"] == q), key=lambda cid: hashlib.sha256((SEED + cid).encode()).hexdigest())
    ids = {f"c{i:03d}": cid for i, cid in enumerate(cids, 1)}
    key["batches"][f"Q{q}"] = ids
    items = "\n".join(f"{nid}: {claims[cid]['claim']}" for nid, cid in ids.items())
    for g in ("fine", "broad"):
        body = PROMPT.format(n=len(ids), topic=QN[q], rule=RULE[g], items=items)
        words = len(body.split())
        md = [f"# Pack F: re-cluster Q{q}, {g} grouping", "",
              f"{len(ids)} counted claims, about {words} words. Paste everything inside the box into a tool from another model family. Then return its whole reply as crosscheck/HANDOFF.md says: job F-Q{q}-{g}, saved as INTAKE/raw/other-ai/clusters/<tool>-Q{q}-{g}.txt, or pasted in the chat starting with the tool's name and the job, for example \"Gemini, F-Q{q}-{g}\".", "",
              "````", body.rstrip(), "````", ""]
        open(os.path.join(out, f"recluster-Q{q}-{g}.md"), "w", encoding="utf-8").write("\n".join(md))
with open(os.path.join(out, "key.json"), "w", encoding="utf-8") as fh:
    json.dump(key, fh, indent=1)
    fh.write("\n")
print({q: len(v) for q, v in key["batches"].items()})
