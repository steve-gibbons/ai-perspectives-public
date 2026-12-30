"""Deterministic grouping of counted commentator claims by text similarity.

Asked for by the author ("Build it", Dec 23, 2026) as a repeatable check on
Claude's judgment-based groupings. No model judgment is involved: the same
inputs and library versions give the same groups on any machine.

Method (fixed before any result was seen):
- Text: each counted commentator claim's English claim text.
- Vectors: TF-IDF over word unigrams and bigrams, English stop words removed,
  sublinear term frequency, fitted on all counted claims together
  (scikit-learn TfidfVectorizer). A sentence-embedding model was asked for,
  but the model host (huggingface.co) is not reachable from the session that
  built this, so a lexical method stands in; it misses paraphrase.
- Groups: within each Brin question, average-linkage hierarchical clustering on
  cosine distance (scipy), cut at a fixed similarity. The cutoff chosen before
  any result was seen was 0.30 (A_PRIORI). With these sparse vectors it leaves
  almost every claim alone, so lower cutoffs were added after that result was
  seen (SWEEP); the groups and themes below use 0.10 (SHOWN), which is a
  post-hoc choice and is labeled so.
- Themes: group centroids clustered again the same way at similarity 0.05.
  Each group and theme is labeled by its top shared terms and by its
  representative claim (the member most similar on average to the others).
  These labels are mechanical, not written summaries.
- Comparison: adjusted Rand index against results/clusters.json (one-pass)
  and results/clusters_v1.json (Phase 1 method), and the single-source share
  under the report's voice rule.
Nothing here changes the headline; it writes results/SIMILARITY_GROUPS.md and
results/similarity_groups.json only.
"""
import json, os, sys, collections
import numpy as np
import scipy, sklearn
from scipy.cluster.hierarchy import linkage, fcluster
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics import adjusted_rand_score

root = next((a for a in sys.argv[1:] if not a.startswith("--")), ".")
sys.path.insert(0, os.path.join(root, "tools"))
import linked
J = lambda p: json.load(open(os.path.join(root, p), encoding="utf-8"))
A_PRIORI = 0.30
SWEEP = [0.05, 0.08, 0.10, 0.12, 0.15, 0.20, 0.30, 0.40]
PRIMARY = 0.10  # SHOWN: post-hoc, see the docstring
THEME = 0.05
# Embedding run (Dec 23, 2026, after the author allowed huggingface.co): with
# --embed, vectors come from a pinned sentence-embedding model instead of TF-IDF.
# Its cutoffs were fixed before that run was seen: 0.60 for groups (a usual
# paraphrase level for this model), 0.45 for themes, sweep 0.45 to 0.75.
MODEL, REVISION = "", ""
OUT = "similarity_groups"
TITLE = "Similarity groups (word matching)"
if "--embed" in sys.argv:
    MODEL, REVISION = "sentence-transformers/all-mpnet-base-v2", "e8c3b32edf5434bc2275fc9bab85f82640a19130"
    A_PRIORI = PRIMARY = 0.60
    SWEEP = [0.45, 0.50, 0.55, 0.60, 0.65, 0.70, 0.75]
    THEME = 0.45
    OUT = "similarity_groups_embed"
    TITLE = "Similarity groups (sentence embeddings)"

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

vec = TfidfVectorizer(lowercase=True, stop_words="english", ngram_range=(1, 2), sublinear_tf=True, min_df=1)
X = vec.fit_transform([cl[c]["claim"] for c in ok]).toarray()
TFIDF = X.copy()
if MODEL:
    from sentence_transformers import SentenceTransformer
    import torch
    torch.manual_seed(0)
    X = SentenceTransformer(MODEL, revision=REVISION, device="cpu").encode([cl[c]["claim"] for c in ok], normalize_embeddings=True, batch_size=32)
    X = np.asarray(X, dtype=np.float64)
X = X / np.maximum(np.linalg.norm(X, axis=1, keepdims=True), 1e-12)
idx = {c: i for i, c in enumerate(ok)}
terms = np.array(vec.get_feature_names_out())

def cut(rows, sim):
    if len(rows) == 1:
        return np.array([1])
    Z = linkage(X[rows], method="average", metric="cosine")
    return fcluster(Z, t=1 - sim, criterion="distance")

def groups_at(sim):
    out = {}
    for q in (1, 2, 3, 4):
        cs = [c for c in ok if cl[c]["q"] == q]
        lab = cut([idx[c] for c in cs], sim)
        for c, l in zip(cs, lab):
            out[c] = f"Q{q}-{l}"
    return out

def single_share(assign):
    mem = collections.defaultdict(list)
    for c, g in assign.items():
        mem[g].append(c)
    single = sum(len(m) for m in mem.values() if len({voice(x) for x in m}) == 1)
    three = sum(1 for m in mem.values() if len({voice(x) for x in m}) >= 3)
    return single, three, len(mem)

def ref(path):
    a = {}
    for k in J(path):
        for m in k["members"]:
            if m in idx:
                a[m] = k["cluster_id"]
    return a

onep, v1 = ref("results/clusters.json"), ref("results/clusters_v1.json")
def ari(a, b, q=None):
    cs = [c for c in ok if q is None or cl[c]["q"] == q]
    # ARI per question then averaged would differ; here groups never cross questions
    return adjusted_rand_score([b[c] for c in cs], [a[c] for c in cs])

def label(rows):
    cen = TFIDF[rows].mean(axis=0)
    top = [t for t in terms[np.argsort(-cen)][:5]]
    sims = X[rows] @ X[rows].T
    rep = rows[int(np.argmax(sims.mean(axis=1)))] if len(rows) > 1 else rows[0]
    return top, ok[rep]

res = {"method": {"vectors": "TF-IDF word 1-2 grams, English stop words, sublinear tf", "linkage": "average, cosine",
                  "a_priori_cutoff": A_PRIORI, "shown_cutoff_post_hoc": PRIMARY, "model": MODEL or None, "revision": REVISION or None, "theme_cutoff": THEME, "sklearn": sklearn.__version__,
                  "scipy": scipy.__version__, "numpy": np.__version__, "claims": len(ok)},
       "sweep": [], "groups": [], "themes": []}
for sim in SWEEP:
    a = groups_at(sim)
    s, three, n = single_share(a)
    row = {"cutoff": sim, "groups": n, "single_source": s, "single_source_pct": round(100 * s / len(ok), 1),
           "groups_3plus_voices": three, "ari_onepass": round(ari(a, onep), 3), "ari_v1": round(ari(a, v1), 3),
           "ari_onepass_by_q": {q: round(ari(a, onep, q), 3) for q in (1, 2, 3, 4)}}
    res["sweep"].append(row)

prim = groups_at(PRIMARY)
mem = collections.defaultdict(list)
for c in ok:
    mem[prim[c]].append(c)
gid = sorted(mem, key=lambda g: (int(g[1]), -len({voice(x) for x in mem[g]}), mem[g][0]))
for g in gid:
    rows = [idx[c] for c in mem[g]]
    top, rep = label(rows)
    res["groups"].append({"group": g, "q": int(g[1]), "members": mem[g], "voices": len({voice(x) for x in mem[g]}),
                          "top_terms": top, "representative": rep})
for q in (1, 2, 3, 4):
    gs = [g for g in res["groups"] if g["q"] == q]
    C = np.array([X[[idx[c] for c in g["members"]]].mean(axis=0) for g in gs])
    C = C / np.maximum(np.linalg.norm(C, axis=1, keepdims=True), 1e-12)
    lab = fcluster(linkage(C, method="average", metric="cosine"), t=1 - THEME, criterion="distance") if len(gs) > 1 else [1]
    th = collections.defaultdict(list)
    for g, l in zip(gs, lab):
        th[l].append(g)
    for l in sorted(th, key=lambda l: -sum(len(g["members"]) for g in th[l])):
        members = [c for g in th[l] for c in g["members"]]
        top, rep = label([idx[c] for c in members])
        res["themes"].append({"theme": f"Q{q}-T{len([t for t in res['themes'] if t['q']==q])+1}", "q": q,
                              "groups": [g["group"] for g in th[l]], "claims": len(members),
                              "voices": len({voice(x) for x in members}), "top_terms": top, "representative": rep})
if MODEL:
    import sentence_transformers, torch, transformers
    res["method"].update({"vectors": f"{MODEL} at revision {REVISION}", "sentence_transformers": sentence_transformers.__version__, "torch": torch.__version__, "transformers": transformers.__version__})
json.dump(res, open(os.path.join(root, f"results/{OUT}.json"), "w"), indent=1, ensure_ascii=False)

P = [r for r in res["sweep"] if r["cutoff"] == PRIMARY][0]
s1, _, _ = single_share(onep); s0, _, _ = single_share(v1)
o = [f"# {TITLE}: a deterministic check on the claim groupings (Dec 23, 2026)", "",
     "Status: proposed. Built on the author's instruction \"Build it\" as a repeatable grouping that does not depend on Claude's judgment. It changes nothing counted: the headline still uses the one-pass groups (results/clusters.json). Generated by tools/similarity_groups.py.", "",
     (f"**Method.** {len(ok)} counted commentator claims, embedded with {MODEL} at revision {REVISION} (sentence-transformers {res['method']['sentence_transformers']}, torch {res['method']['torch']}, run on CPU). Cosine similarity within each Brin question, average-linkage clustering cut at a similarity of {A_PRIORI}, fixed before this run was seen, with other cutoffs as a sensitivity check. The theme layer clusters the groups again at {THEME}. Group and theme labels are their top shared words (TF-IDF) and their most central claim. scikit-learn {sklearn.__version__}, scipy {scipy.__version__}, numpy {np.__version__}." if MODEL else
     f"**Method.** {len(ok)} counted commentator claims. TF-IDF vectors (word unigrams and bigrams, English stop words removed), cosine similarity within each Brin question, and average-linkage clustering cut at a fixed similarity. The cutoff fixed before any result was seen, {A_PRIORI}, left almost every claim in a group of its own, so lower cutoffs were run afterwards; the groups and themes shown below use {PRIMARY}, a post-hoc choice. The theme layer clusters those groups again at {THEME}. scikit-learn {sklearn.__version__}, scipy {scipy.__version__}, numpy {np.__version__}. Anyone with those versions gets the same groups."), "",
     ("**Limit.** One embedding model, run once; its sense of similar meaning is its own, and labels are mechanical, not written summaries. Claims from non-English sources are embedded as Claude's English translations." if MODEL else
      "**Limit.** A sentence-embedding model was asked for, but its download host was not reachable from this session, so this lexical method stands in. It groups claims that share words and misses claims that say the same thing in different words, so it will split more than a reader would. The embedding run, done once the host was allowed, is results/SIMILARITY_GROUPS_EMBED.md."), "",
     "## Single-source share under each grouping", "",
     "| Grouping | Groups | Single-source claims | Share | Adjusted Rand with one-pass | Adjusted Rand with Phase 1 method |", "|---|---|---|---|---|---|",
     f"| Phase 1 method (clusters_v1.json) | | {s0} | {round(100*s0/len(ok),1)}% | | |",
     f"| Claude one-pass (clusters.json, the headline) | | {s1} | {round(100*s1/len(ok),1)}% | | |"]
for r in res["sweep"]:
    star = " (chosen before results)" if r["cutoff"] == A_PRIORI else (" (shown below, post hoc)" if r["cutoff"] == PRIMARY else "")
    star = " (fixed before this run; shown below)" if MODEL and r["cutoff"] == A_PRIORI else star
    o.append(f"| Similarity, cutoff {r['cutoff']}{star} | {r['groups']} | {r['single_source']} | {r['single_source_pct']}% | {r['ari_onepass']} | {r['ari_v1']} |")
if MODEL:
    o += ["", "**What it shows.** The model groups claims by subject, not by what they assert. At the fixed cutoff, group Q2-64 puts Amodei's claim that AI could disrupt half of entry-level white-collar jobs beside Vance's that AI will not replace human beings and Narayanan and Kapoor's that effects will arrive slowly over decades; group Q1-74 puts Gebru and Bender's account of a summer of AI hype beside claims that capabilities keep advancing. So its single-source share counts claims whose subject no one else takes up, which is a different thing from the report's count of claims no one else makes, and the two should not be compared as if they measured the same thing. The share also moves from 18% to 91% across the cutoffs, so where the line is drawn decides most of the answer. The theme layer is a usable, repeatable map of subjects; the groups are not a usable count of shared claims."]
o += ["", "Adjusted Rand index: 1 is identical, about 0 is chance. By question at the cutoff shown below ("+str(PRIMARY)+"), against one-pass: " + ", ".join(f"Q{q} {v}" for q, v in P["ari_onepass_by_q"].items()) + ".", "",
      ("## Themes at the fixed cutoff (largest first, top three per question)" if MODEL else "## Themes at the post-hoc cutoff (largest first, top three per question)"), "",
      "| Theme | Groups | Claims | Voices | Top terms | Representative claim |", "|---|---|---|---|---|---|"]
for q in (1, 2, 3, 4):
    for t in [t for t in res["themes"] if t["q"] == q][:3]:
        o.append(f"| {t['theme']} | {len(t['groups'])} | {t['claims']} | {t['voices']} | {', '.join(t['top_terms'])} | {t['representative']}: {cl[t['representative']]['claim'][:110]} |")
o += ["", ("## Groups with three or more voices at the fixed cutoff" if MODEL else "## Groups with three or more voices at the post-hoc cutoff"), "", "| Group | Voices | Claims | Top terms | Representative claim |", "|---|---|---|---|---|"]
for g in sorted(res["groups"], key=lambda g: (-g["voices"], g["group"])):
    if g["voices"] >= 3:
        o.append(f"| {g['group']} | {g['voices']} | {len(g['members'])} | {', '.join(g['top_terms'])} | {g['representative']}: {cl[g['representative']]['claim'][:110]} |")
open(os.path.join(root, f"results/{OUT.upper()}.md"), "w", encoding="utf-8").write("\n".join(o) + "\n")
print(json.dumps(res["sweep"], indent=0)[:2000])
