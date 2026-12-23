"""Compare other AI families' clusterings (Pack F) with Claude's, and give the single-source range.

Input, saved exactly as pasted and frozen (reduced-trust intake):
    INTAKE/raw/other-ai/clusters/<tool>-Q<n>-<fine|broad>.txt
Each file holds the tool's reply: lines like "G1 | c003, c017 | label".
Neutral ids map back to claim ids through crosscheck/recluster/key.json.

For each tool and granularity, per question and overall (when all four
questions are in):
- Coverage: ids missing, repeated or unknown. A batch with problems is still
  scored, with missing ids treated as groups of one, and the problem is listed.
- Single-source claims: counted claims whose group holds claims from only one
  author (Amodei's two essays count as one author), the same rule as
  tools/single_source.py. Reported with Claude's figure beside it.
- Agreement with Claude's clusters (results/clusters.json): pair precision,
  pair recall and F1 over pairs of claims grouped together, and the adjusted
  Rand index (1 is identical, near 0 is no better than chance).

Usage: python3 tools/compare_clusters.py <repo_root>
Writes crosscheck/recluster/COMPARISON.md.
"""
import collections, glob, json, os, re, sys
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import linked
from math import comb

root = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else ".")
J = lambda p: json.load(open(os.path.join(root, p), encoding="utf-8"))
key = J("crosscheck/recluster/key.json")["batches"]
status = J("provenance/claim_status.json")
src = {}
for L in "ABCDE":
    for s in J(f"extractions/{L}.json"):
        src[s["id"]] = s
auth = linked.author_ids(src, root)  # one voice per person or organization (tools/linked.py)
author = lambda cid: auth[cid.split("-")[0]]

claude = {}
for k in J("results/clusters.json"):
    for m in k["members"]:
        claude[m] = k["cluster_id"]

def single(groups, cids):
    by = collections.defaultdict(set)
    for cid in cids:
        by[groups[cid]].add(author(cid))
    return sum(1 for cid in cids if len(by[groups[cid]]) == 1)

def pairs(groups, cids):
    by = collections.defaultdict(list)
    for cid in cids:
        by[groups[cid]].append(cid)
    return {tuple(sorted((a, b))) for g in by.values() for i, a in enumerate(g) for b in g[i + 1:]}

def ari(g1, g2, cids):
    cont = collections.Counter((g1[c], g2[c]) for c in cids)
    a = collections.Counter(g1[c] for c in cids)
    b = collections.Counter(g2[c] for c in cids)
    s_ij = sum(comb(v, 2) for v in cont.values())
    s_a = sum(comb(v, 2) for v in a.values())
    s_b = sum(comb(v, 2) for v in b.values())
    tot = comb(len(cids), 2)
    exp = s_a * s_b / tot if tot else 0
    mx = (s_a + s_b) / 2
    return 1.0 if mx == exp else (s_ij - exp) / (mx - exp)

LINE = re.compile(r"^\s*\**\s*(G\d+)\s*\**\s*[|:]\s*([^|]*)")
runs = collections.defaultdict(dict)  # (tool, gran) -> q -> (groups, problems)
for path in sorted(glob.glob(os.path.join(root, "INTAKE", "raw", "other-ai", "clusters", "*.txt"))):
    m = re.match(r"(.+)-Q([1-4])-(fine|broad)\.txt$", os.path.basename(path))
    if not m:
        continue
    tool, q, gran = m.group(1), m.group(2), m.group(3)
    ids = key[f"Q{q}"]
    groups, seen, probs = {}, collections.Counter(), []
    for line in open(path, encoding="utf-8"):
        lm = LINE.match(line)
        if not lm:
            continue
        for nid in re.findall(r"c\d{3}", lm.group(2)):
            seen[nid] += 1
            if nid not in ids:
                probs.append(f"unknown id {nid}")
            elif nid not in groups:
                groups[ids[nid]] = lm.group(1)
    rep = [n for n, k in seen.items() if k > 1]
    miss = [n for n in ids if n not in seen]
    if rep:
        probs.append(f"{len(rep)} ids used more than once (first group kept)")
    if miss:
        probs.append(f"{len(miss)} ids missing (scored as groups of one)")
    for n in miss:
        groups[ids[n]] = "missing-" + n
    runs[(tool, gran)][f"Q{q}"] = (groups, probs)

claude_all = [c for q in key.values() for c in q.values()]
claude_single_q = {q: single(claude, list(v.values())) for q, v in key.items()}
md = ["# Re-clustering by other model families (Pack F)", "",
      f"Claude's clustering: {sum(claude_single_q.values())} of {len(claude_all)} counted commentator claims are single-source "
      f"({round(100 * sum(claude_single_q.values()) / len(claude_all))}%). By question: " +
      "; ".join(f"{q} {claude_single_q[q]} of {len(v)}" for q, v in key.items()) + ".", ""]
if not runs:
    md.append("No re-clustering runs yet. Pack F is in crosscheck/recluster/; see crosscheck/HANDOFF.md and the job board, crosscheck/JOBS.md.")
else:
    md += ["| tool | grouping | question | single-source | Claude | pair precision | pair recall | F1 | adjusted Rand | problems |",
           "|---|---|---|---|---|---|---|---|---|---|"]
    rng = []
    for (tool, gran), qs in sorted(runs.items()):
        tot_s = tot_n = 0
        for q in sorted(qs):
            groups, probs = qs[q]
            cids = list(key[q].values())
            s = single(groups, cids)
            tot_s += s; tot_n += len(cids)
            p_o, p_c = pairs(groups, cids), pairs(claude, cids)
            prec = len(p_o & p_c) / len(p_o) if p_o else None
            rec = len(p_o & p_c) / len(p_c) if p_c else None
            f1 = 2 * prec * rec / (prec + rec) if prec and rec else 0.0
            fmt = lambda x: "n/a" if x is None else f"{x:.2f}"
            md.append(f"| {tool} | {gran} | {q} | {s} of {len(cids)} ({round(100 * s / len(cids))}%) | {claude_single_q[q]} | "
                      f"{fmt(prec)} | {fmt(rec)} | {f1:.2f} | {ari(groups, claude, cids):.2f} | {'; '.join(probs) or 'none'} |")
        if len(qs) == 4:
            rng.append((tool, gran, tot_s, tot_n))
    if rng:
        md += ["", "**Overall, where all four questions are in:**", ""]
        md += [f"- {t}, {g}: {s} of {n} single-source ({round(100 * s / n)}%)" for t, g, s, n in rng]
        lo, hi = min(r[2] / r[3] for r in rng), max(r[2] / r[3] for r in rng)
        md += ["", f"Range across these runs: {round(100 * lo)}% to {round(100 * hi)}%, against Claude's "
               f"{round(100 * sum(claude_single_q.values()) / len(claude_all))}%. Report the range, not one figure."]
md += ["", "Pair precision: of the pairs this tool grouped together, the share Claude also grouped together. Pair recall: of Claude's pairs, the share this tool also grouped. Agreement is not correctness: two clusterers can share a bias."]
open(os.path.join(root, "crosscheck", "recluster", "COMPARISON.md"), "w", encoding="utf-8").write("\n".join(md) + "\n")
print("\n".join(md[:3]))
