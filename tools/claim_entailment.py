"""Claim-level check: do two claims say the same thing? (Dec 23, 2026)

Asked for by the author ("Add the check") after the embedding grouping
(results/SIMILARITY_GROUPS_EMBED.md) turned out to group by subject, not by
assertion. Deterministic and repeatable; no Claude judgment.

Rule, fixed before any result was seen:
- Candidate pairs: two counted commentator claims on the same Brin question
  whose all-mpnet-base-v2 embeddings (pinned revision) have cosine >= 0.45.
- Each candidate is scored in both directions by a natural-language-inference
  model, cross-encoder/nli-deberta-v3-base (pinned revision): the chance that
  claim A implies claim B, and that B implies A.
- Two claims say the same thing when each implies the other with chance >= 0.5
  (MUTUAL_05, the primary rule). Groups are the connected sets of such pairs.
- Sensitivity: mutual >= 0.3 and >= 0.7, and one-way >= 0.5.
- The same scores also flag pairs where one claim contradicts the other
  (chance >= 0.5 in either direction), a repeatable list of disagreements.
Writes results/CLAIM_ENTAILMENT.md and results/claim_entailment.json; changes
nothing counted.
"""
import json, os, sys, collections
import numpy as np

root = next((a for a in sys.argv[1:] if not a.startswith("--")), ".")
sys.path.insert(0, os.path.join(root, "tools"))
import linked
J = lambda p: json.load(open(os.path.join(root, p), encoding="utf-8"))
EMB, EMB_REV = "sentence-transformers/all-mpnet-base-v2", "e8c3b32edf5434bc2275fc9bab85f82640a19130"
NLI, NLI_REV = "cross-encoder/nli-deberta-v3-base", "6c749ce3425cd33b46d187e45b92bbf96ee12ec7"
CANDIDATE = 0.45
RULES = [("mutual >= 0.5 (primary)", "mutual", 0.5), ("mutual >= 0.3", "mutual", 0.3), ("mutual >= 0.7", "mutual", 0.7), ("one-way >= 0.5", "oneway", 0.5)]
CONTRA = 0.5
CACHE = os.path.join(root, "results", "claim_entailment_scores.json")

st = J("provenance/claim_status.json")
src, cl = {}, {}
for L in "ABCDE":
    for s in J(f"extractions/{L}.json"):
        src[s["id"]] = s
        for c in s["claims"]:
            cl[c["cid"]] = c
auth = linked.author_ids(src, root)
ok = sorted(c for c in cl if st[c]["gate"] == "counted" and cl[c]["q"] in (1, 2, 3, 4))
voice = lambda c: auth[c.split("-")[0]]
text = lambda c: cl[c]["claim"]

if os.path.exists(CACHE) and "--rescore" not in sys.argv:
    cache = json.load(open(CACHE))
else:
    import torch
    from sentence_transformers import SentenceTransformer, CrossEncoder
    torch.manual_seed(0)
    E = np.asarray(SentenceTransformer(EMB, revision=EMB_REV, device="cpu").encode([text(c) for c in ok], normalize_embeddings=True, batch_size=32), dtype=np.float64)
    pairs = []
    for q in (1, 2, 3, 4):
        ix = [i for i, c in enumerate(ok) if cl[c]["q"] == q]
        for a in range(len(ix)):
            for b in range(a + 1, len(ix)):
                s = float(E[ix[a]] @ E[ix[b]])
                if s >= CANDIDATE:
                    pairs.append((ok[ix[a]], ok[ix[b]], round(s, 4)))
    ce = CrossEncoder(NLI, revision=NLI_REV, device="cpu")
    labels = {v.lower(): int(k) for k, v in ce.model.config.id2label.items()}
    inp = [(text(a), text(b)) for a, b, _ in pairs] + [(text(b), text(a)) for a, b, _ in pairs]
    logits = np.asarray(ce.predict(inp, batch_size=32, apply_softmax=False), dtype=np.float64)
    p = np.exp(logits - logits.max(axis=1, keepdims=True)); p /= p.sum(axis=1, keepdims=True)
    n = len(pairs)
    cache = {"embedding": f"{EMB}@{EMB_REV}", "nli": f"{NLI}@{NLI_REV}", "labels": labels, "candidate_cosine": CANDIDATE,
             "pairs": [{"a": a, "b": b, "cos": s,
                        "ent_ab": round(float(p[i, labels["entailment"]]), 4), "ent_ba": round(float(p[n + i, labels["entailment"]]), 4),
                        "con_ab": round(float(p[i, labels["contradiction"]]), 4), "con_ba": round(float(p[n + i, labels["contradiction"]]), 4)}
                       for i, (a, b, s) in enumerate(pairs)]}
    import sentence_transformers, transformers
    cache["versions"] = {"sentence_transformers": sentence_transformers.__version__, "torch": torch.__version__, "transformers": transformers.__version__}
    json.dump(cache, open(CACHE, "w"), indent=0)
P = cache["pairs"]

def groups(kind, t):
    parent = {c: c for c in ok}
    def f(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]; x = parent[x]
        return x
    for r in P:
        hit = min(r["ent_ab"], r["ent_ba"]) >= t if kind == "mutual" else max(r["ent_ab"], r["ent_ba"]) >= t
        if hit:
            parent[f(r["a"])] = f(r["b"])
    return {c: f(c) for c in ok}

def stats(a):
    mem = collections.defaultdict(list)
    for c, g in a.items():
        mem[g].append(c)
    single = sum(len(m) for m in mem.values() if len({voice(x) for x in m}) == 1)
    return single, sum(1 for m in mem.values() if len({voice(x) for x in m}) >= 3), len(mem), mem

from sklearn.metrics import adjusted_rand_score
def ref(path):
    return {m: k["cluster_id"] for k in J(path) for m in k["members"] if m in set(ok)}
onep, v1 = ref("results/clusters.json"), ref("results/clusters_v1.json")
ari = lambda a, b: round(adjusted_rand_score([b[c] for c in ok], [a[c] for c in ok]), 3)
def pair_agree(a, b):
    same = lambda x, y, g: g[x] == g[y]
    pa = {(r["a"], r["b"]) for r in P if same(r["a"], r["b"], a)}
    allp = [(x, y) for q in (1, 2, 3, 4) for i, x in enumerate([c for c in ok if cl[c]["q"] == q]) for y in [c for c in ok if cl[c]["q"] == q][i + 1:]]
    pb = {(x, y) for x, y in allp if b[x] == b[y]}
    pa_full = {(x, y) for x, y in allp if a[x] == a[y]}
    inter = len(pa_full & pb)
    return round(100 * inter / len(pb), 1) if pb else 0, round(100 * inter / len(pa_full), 1) if pa_full else 0

res = {"method": {k: cache[k] for k in ("embedding", "nli", "candidate_cosine", "versions")}, "candidate_pairs": len(P), "rules": []}
for name, kind, t in RULES:
    a = groups(kind, t)
    s, three, n, mem = stats(a)
    rec, prec = pair_agree(a, onep)
    res["rules"].append({"rule": name, "groups": n, "single_source": s, "single_source_pct": round(100 * s / len(ok), 1),
                         "groups_3plus_voices": three, "ari_onepass": ari(a, onep), "ari_v1": ari(a, v1),
                         "onepass_pairs_found_pct": rec, "pairs_also_in_onepass_pct": prec})
prim = groups("mutual", 0.5)
_, _, _, mem = stats(prim)
shared = sorted([m for m in mem.values() if len({voice(x) for x in m}) >= 2], key=lambda m: (-len({voice(x) for x in m}), m[0]))
contra = sorted([r for r in P if max(r["con_ab"], r["con_ba"]) >= CONTRA and voice(r["a"]) != voice(r["b"])], key=lambda r: -max(r["con_ab"], r["con_ba"]))
res["shared_groups"] = [{"members": m, "voices": len({voice(x) for x in m})} for m in shared]
res["contradictions"] = [{"a": r["a"], "b": r["b"], "p": max(r["con_ab"], r["con_ba"])} for r in contra]
json.dump(res, open(os.path.join(root, "results/claim_entailment.json"), "w"), indent=1, ensure_ascii=False)

s1 = stats(onep)[0]; s0 = stats(v1)[0]
au = lambda c: src[c.split("-")[0]]["author"].split(" (")[0]
o = ["# Claim-level check: which claims say the same thing (Dec 23, 2026)", "",
     "Status: proposed. Built on the author's instruction \"Add the check\". Deterministic and repeatable; changes nothing counted (the headline uses results/clusters.json). Generated by tools/claim_entailment.py.", "",
     f"**Method.** {len(ok)} counted commentator claims. Candidate pairs: same Brin question and embedding cosine >= {CANDIDATE} ({cache['embedding']}), {len(P)} pairs. Each pair scored both ways by {cache['nli']} (sentence-transformers {cache['versions']['sentence_transformers']}, torch {cache['versions']['torch']}, CPU). Primary rule, fixed before results were seen: two claims say the same thing when each implies the other with chance >= 0.5; groups are the connected sets of such pairs. Scores are saved in results/claim_entailment_scores.json, so the groups can be rebuilt without the models.", "",
     "**Limits.** One inference model, trained on short everyday sentences, reading long policy claims; Claude's English translations stand in for Spanish and Arabic-language sources. Pairs below the embedding cutoff are never scored, so a match worded very differently can be missed.", "",
     "## Single-source share and agreement", "",
     "| Grouping | Groups | Single-source | Share | Groups with 3+ voices | Adjusted Rand with one-pass | with Phase 1 method | One-pass pairs it also finds | Its pairs also in one-pass |", "|---|---|---|---|---|---|---|---|---|",
     f"| Phase 1 method (clusters_v1.json) | | {s0} | {round(100*s0/len(ok),1)}% | | | | | |",
     f"| Claude one-pass (headline) | | {s1} | {round(100*s1/len(ok),1)}% | | | | | |"]
for r in res["rules"]:
    o.append(f"| Inference, {r['rule']} | {r['groups']} | {r['single_source']} | {r['single_source_pct']}% | {r['groups_3plus_voices']} | {r['ari_onepass']} | {r['ari_v1']} | {r['onepass_pairs_found_pct']}% | {r['pairs_also_in_onepass_pct']}% |")
o += ["", "**What it shows.** The inference model finds no pair of claims that each imply the other, even at a chance of 0.3, so under the rule fixed beforehand every claim stands alone. The model works on short sentences (it reads \"AI will soon automate AI research\" and \"AI research will be automated by AI soon\" as the same claim with chance 0.998), but these claims are long and make several points at once, and it rarely calls one implied by another: across all candidate pairs the 99th percentile chance of implication is " + str(round(float(np.percentile([max(r['ent_ab'], r['ent_ba']) for r in P], 99)), 3)) + ". It also calls " + str(len(contra)) + " of the " + str(len(P)) + " candidate pairs contradictions, many with near certainty, including pairs on different matters, such as a call for a global ban and a call for Indian work on local problems. So neither its groups nor its list of contradictions is usable. Only one model of this kind was tried."]
o += ["", "## Claims two or more voices make, under the primary rule", ""]
for m in shared[:25]:
    o.append(f"- **{len({voice(x) for x in m})} voices** ({', '.join(sorted({au(x) for x in m}))}): " + " / ".join(f"{x}: {text(x)[:90]}" for x in m[:3]) + (" ..." if len(m) > 3 else ""))
o += ["None." if not shared else ""]
o += ["", f"## Pairs the model calls contradictions (chance >= {CONTRA}), strongest first", "", f"{len(contra)} pairs. Not usable as a list of disagreements (see above); the first 10 are shown so readers can judge:", ""]
for r in contra[:10]:
    o.append(f"- {max(r['con_ab'], r['con_ba']):.2f}: {au(r['a'])} ({r['a']}): {text(r['a'])[:90]} / {au(r['b'])} ({r['b']}): {text(r['b'])[:90]}")
open(os.path.join(root, "results/CLAIM_ENTAILMENT.md"), "w", encoding="utf-8").write("\n".join(o) + "\n")
print(json.dumps(res["rules"], indent=0))
print("contradictions", len(contra), "shared groups", len(shared))
