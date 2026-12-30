"""Atomic-claims trial for group D (Dec 23, 2026). Rule and test: trials/atomic/RULE.md.

Scores counted pieces of group D against other voices' pieces and against
counted claims from groups A, B, C and E, with the pinned embedding and
inference models used in results/CLAIM_ENTAILMENT.md. Scores are saved in
trials/atomic/scores.json, so the result rebuilds without the models.
Writes trials/atomic/RESULT.md and trials/atomic/result.json. Changes nothing counted.
"""
import json, os, sys, collections
import numpy as np
root = next((a for a in sys.argv[1:] if not a.startswith("--")), ".")
sys.path.insert(0, os.path.join(root, "tools")); sys.path.insert(0, os.path.join(root, "trials", "atomic"))
import linked
from pieces_src import P as PIECES
J = lambda p: json.load(open(os.path.join(root, p), encoding="utf-8"))
EMB, EMB_REV = "sentence-transformers/all-mpnet-base-v2", "e8c3b32edf5434bc2275fc9bab85f82640a19130"
NLI, NLI_REV = "cross-encoder/nli-deberta-v3-base", "6c749ce3425cd33b46d187e45b92bbf96ee12ec7"
CAND, T = 0.45, 0.5
SC = os.path.join(root, "trials", "atomic", "scores.json")

st = J("provenance/claim_status.json")
src, cl = {}, {}
for L in "ABCDE":
    for s in J(f"extractions/{L}.json"):
        src[s["id"]] = s
        for c in s["claims"]:
            cl[c["cid"]] = c
auth = linked.author_ids(src, root)
counted = lambda c: st[c]["gate"] == "counted" and cl[c]["q"] in (1, 2, 3, 4)
voice = lambda cid: auth[cid.split("-")[0]]
pieces = {pid: {"parent": pid[:-1], "text": t, "in_passage": ok, "q": cl[pid[:-1]]["q"]} for pid, t, ok in PIECES}
cp = sorted(p for p, v in pieces.items() if v["in_passage"])
others = sorted(c for c in cl if counted(c) and not c.startswith("D"))
Dclaims = sorted(c for c in cl if counted(c) and c.startswith("D"))
txt = lambda x: pieces[x]["text"] if x in pieces else cl[x]["claim"]
q = lambda x: pieces[x]["q"] if x in pieces else cl[x]["q"]

if os.path.exists(SC) and "--rescore" not in sys.argv:
    S = json.load(open(SC))
else:
    import torch
    from sentence_transformers import SentenceTransformer, CrossEncoder
    torch.manual_seed(0)
    items = cp + others
    E = dict(zip(items, np.asarray(SentenceTransformer(EMB, revision=EMB_REV, device="cpu").encode([txt(x) for x in items], normalize_embeddings=True, batch_size=32), dtype=np.float64)))
    pp, pc = [], []
    for i, a in enumerate(cp):
        for b in cp[i + 1:]:
            if q(a) == q(b) and voice(a) != voice(b) and float(E[a] @ E[b]) >= CAND:
                pp.append((a, b, round(float(E[a] @ E[b]), 4)))
        for c in others:
            if q(a) == q(c) and float(E[a] @ E[c]) >= CAND:
                pc.append((a, c, round(float(E[a] @ E[c]), 4)))
    ce = CrossEncoder(NLI, revision=NLI_REV, device="cpu")
    lab = {v.lower(): int(k) for k, v in ce.model.config.id2label.items()}
    inp = [(txt(a), txt(b)) for a, b, _ in pp] + [(txt(b), txt(a)) for a, b, _ in pp] + [(txt(c), txt(a)) for a, c, _ in pc]
    lg = np.asarray(ce.predict(inp, batch_size=32, apply_softmax=False), dtype=np.float64) if inp else np.zeros((0, 3))
    pr = np.exp(lg - lg.max(axis=1, keepdims=True)); pr /= pr.sum(axis=1, keepdims=True)
    n1 = len(pp)
    S = {"embedding": f"{EMB}@{EMB_REV}", "nli": f"{NLI}@{NLI_REV}",
         "piece_piece": [{"a": a, "b": b, "cos": s, "ent_ab": round(float(pr[i, lab["entailment"]]), 4), "ent_ba": round(float(pr[n1 + i, lab["entailment"]]), 4)} for i, (a, b, s) in enumerate(pp)],
         "claim_piece": [{"piece": a, "claim": c, "cos": s, "ent_claim_to_piece": round(float(pr[2 * n1 + i, lab["entailment"]]), 4), "con": round(float(pr[2 * n1 + i, lab["contradiction"]]), 4)} for i, (a, c, s) in enumerate(pc)]}
    json.dump(S, open(SC, "w"), indent=0)

match = collections.defaultdict(set)
for r in S["piece_piece"]:
    if min(r["ent_ab"], r["ent_ba"]) >= T:
        match[r["a"]].add(r["b"]); match[r["b"]].add(r["a"])
for r in S["claim_piece"]:
    if r["ent_claim_to_piece"] >= T:
        match[r["piece"]].add(r["claim"])
shared = {p for p in cp if any(voice(m) != voice(p) for m in match[p])}
# Control: group D's unsplit claims under the same one-way test, from the full-corpus scores.
full = J("results/claim_entailment_scores.json")["pairs"]
ctrl = collections.defaultdict(set)
for r in full:
    for a, b, e in ((r["a"], r["b"], r["ent_ba"]), (r["b"], r["a"], r["ent_ab"])):  # e = chance that b implies a
        if a.startswith("D") and voice(a) != voice(b) and e >= T:
            ctrl[a].add(b)
ctrl_shared = {c for c in Dclaims if ctrl[c]}
onep = {}
for k in J("results/clusters.json"):
    for m in k["members"]:
        onep[m] = k["cluster_id"]
mem = collections.defaultdict(list)
for c, g in onep.items():
    if counted(c):
        mem[g].append(c)
op_single = {c for c in Dclaims if len({voice(x) for x in mem[onep[c]]}) == 1}
res = {"pieces": len(pieces), "pieces_in_passage": len(cp), "set_aside_not_in_passage": len(pieces) - len(cp),
       "pairs_piece_piece": len(S["piece_piece"]), "pairs_claim_piece": len(S["claim_piece"]),
       "pieces_matched": len(shared), "pieces_single_source_pct": round(100 * (len(cp) - len(shared)) / len(cp), 1),
       "control_claims_matched": len(ctrl_shared), "control_single_source_pct": round(100 * (len(Dclaims) - len(ctrl_shared)) / len(Dclaims), 1),
       "onepass_single_source_pct_D": round(100 * len(op_single) / len(Dclaims), 1),
       "matches": {p: sorted(m for m in match[p] if voice(m) != voice(p)) for p in sorted(shared)}}
# Agreement with the one-pass groups: does a matched pair sit in the same one-pass group?
agree = tot = 0
for p in shared:
    for m in res["matches"][p]:
        mp = m[:-1] if m in pieces else m
        tot += 1; agree += onep[pieces[p]["parent"]] == onep[mp]
res["matched_pairs"] = tot; res["matched_pairs_in_same_onepass_group"] = agree
# Pieces that the one-pass grouping calls shared, and whether the test found a match.
op_shared_pieces = [p for p in cp if pieces[p]["parent"] not in op_single]
res["pieces_whose_parent_is_shared_in_onepass"] = len(op_shared_pieces)
res["of_those_matched_by_test"] = sum(1 for p in op_shared_pieces if p in shared)
json.dump(res, open(os.path.join(root, "trials", "atomic", "result.json"), "w"), indent=1, ensure_ascii=False)
au = lambda x: src[x.split("-")[0]]["author"].split(" (")[0]
o = ["# Atomic-claims trial, group D: result (Dec 23, 2026)", "", "Status: proposed. Rule and test fixed before splitting: trials/atomic/RULE.md. Generated by tools/atomic_trial.py; nothing counted changes.", "",
     f"- Group D's {len(Dclaims)} counted claims split into {len(pieces)} pieces; {len(cp)} are stated or directly supported by the claim's checked passage, and {len(pieces) - len(cp)} are set aside as not in it.",
     f"- Scored pairs: {len(S['piece_piece'])} piece against piece (both ways) and {len(S['claim_piece'])} other-group claim against piece (claim implies piece), all with embedding cosine >= {CAND}.",
     f"- Pieces matched by another voice: {len(shared)} of {len(cp)}, so {res['pieces_single_source_pct']}% are single-source.",
     f"- Control, the same test on the unsplit claims: {len(ctrl_shared)} of {len(Dclaims)} matched, {res['control_single_source_pct']}% single-source. Under Claude's one-pass groups, group D is {res['onepass_single_source_pct_D']}% single-source.",
     f"- Of {res['pieces_whose_parent_is_shared_in_onepass']} pieces whose parent claim shares a one-pass group with another voice, the test matched {res['of_those_matched_by_test']}. Of {tot} matched pairs, {agree} sit in the same one-pass group.",
     f"- Splitting also shows how much of each claim its checked passage covers: {len(pieces) - len(cp)} of {len(pieces)} pieces ({round(100 * (len(pieces) - len(cp)) / len(pieces))}%) are not in the passage that let the parent claim count. The source may say them elsewhere, but no passage for them has been confirmed."]
READ = {("D10-13a", "B10-09"), ("D7-02d", "C2-03"), ("D7-04a", "A2-01"), ("D4-13b", "A7-05"), ("D9-10a", "C1-07")}
PART = {("D9-06c", "E3-02"), ("D9-06c", "E3-09")}
o += ["", "## Claude's reading of the matches", "",
      f"Read pair by pair after the run (a judgment, not part of the test): {len(READ)} of the {tot} matched pairs say the same thing and {len(PART)} more overlap in part; the rest do not. Short, general pieces draw most of the false matches: 'AI's future is not inevitable' is matched by {len(res['matches'].get('D10-13a', []))} claims, most of them forecasts, and 'AI will not replace human beings' is matched by Amodei's claim that AI will not simply shift workers to new sectors, which says close to the opposite. No two pieces from different voices passed the both-ways test; {sum(max(r['ent_ab'], r['ent_ba']) >= T for r in S['piece_piece'])} passed one way.", "",
      "## Matches (S = same thing, P = in part, on Claude's reading)", ""]
for p in sorted(shared):
    for m in res["matches"][p]:
        mark = "S " if (p, m) in READ else ("P " if (p, m) in PART else "")
        o.append(f"- {mark}{p} ({au(p)}): {txt(p)} / {m} ({au(m)}): {txt(m)[:140]}")
open(os.path.join(root, "trials", "atomic", "RESULT.md"), "w", encoding="utf-8").write("\n".join(o) + "\n")
print(json.dumps({k: v for k, v in res.items() if k != "matches"}, indent=0))
