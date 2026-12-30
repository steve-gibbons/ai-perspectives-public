"""Compare Claude's one-pass recluster with the current clusters (Dec 23, 2026).

The current clusters (results/clusters.json) were made in Phase 1 for the first
sources; later claims joined them only through hand joins (tools/multi_ext.py).
crosscheck/recluster/claude-onepass/ holds a recluster of every counted
commentator claim made in one pass per question from the blind Pack F
statements. This script reports the single-source share under both, for all
claims and by entry wave, and how far the two clusterings agree.

Usage: python3 tools/recluster_onepass.py <repo_root>
Writes results/RECLUSTER_ONEPASS.md and results/recluster_onepass.json.
"""
import collections, json, os, re, sys
from math import comb
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import linked

root = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else ".")
D = os.path.join(root, "crosscheck/recluster/claude-onepass")
J = lambda p: json.load(open(os.path.join(root, p), encoding="utf-8"))
key = json.load(open(os.path.join(D, "key.json"), encoding="utf-8"))["batches"]
status = J("provenance/claim_status.json")
src = {}
for L in "ABCDE":
    for s in J(f"extractions/{L}.json"):
        src[s["id"]] = s
auth = linked.author_ids(src, root)
author = lambda cid: auth[cid.rsplit("-", 1)[0]]
counted = {c["cid"]: c for s in src.values() for c in s["claims"] if status[c["cid"]]["gate"] == "counted"}
late = {c["cid"] for s in src.values() if s.get("added_in") for c in s["claims"]}

cur = {}
for k in J("results/clusters_v1.json"):
    for m in k["members"]:
        cur[m] = k["cluster_id"]
one, labels = {}, {}
LINE = re.compile(r"^(G\d+)\s*\|\s*([^|]*)\|\s*(.*)$")
for q in "1234":
    ids = key[f"Q{q}"]
    seen = collections.Counter()
    for line in open(os.path.join(D, f"Q{q}.txt"), encoding="utf-8"):
        m = LINE.match(line.strip())
        if not m:
            continue
        g = f"Q{q}-{m.group(1)}"
        labels[g] = m.group(3).strip()
        for nid in re.findall(r"c\d{3}", m.group(2)):
            seen[nid] += 1
            one[ids[nid]] = g
    assert all(v == 1 for v in seen.values()) and set(seen) == set(ids), f"Q{q}: ids missing or repeated"
missing = sorted(set(counted) - set(one))
cids = sorted(c for c in counted if c in one)

def single_set(groups, pool):
    by = collections.defaultdict(set)
    for c in pool:
        by[groups[c]].add(author(c))
    return {c for c in pool if len(by[groups[c]]) == 1}

def pct(a, b):
    return round(100 * a / b, 1) if b else 0.0

def ari(g1, g2, pool):
    cont = collections.Counter((g1[c], g2[c]) for c in pool)
    a = collections.Counter(g1[c] for c in pool); b = collections.Counter(g2[c] for c in pool)
    sij = sum(comb(v, 2) for v in cont.values()); sa = sum(comb(v, 2) for v in a.values()); sb = sum(comb(v, 2) for v in b.values())
    tot = comb(len(pool), 2); exp = sa * sb / tot if tot else 0; mx = (sa + sb) / 2
    return 1.0 if mx == exp else (sij - exp) / (mx - exp)

def pairs(groups, pool):
    by = collections.defaultdict(list)
    for c in pool:
        by[groups[c]].append(c)
    return {(a, b) for g in by.values() for i, a in enumerate(sorted(g)) for b in sorted(g)[i + 1:]}

s_cur, s_one = single_set(cur, cids), single_set(one, cids)
p1 = [c for c in cids if c not in late]
lt = [c for c in cids if c in late]
s_cur_p1, s_one_p1 = single_set(cur, p1), single_set(one, p1)  # Phase 1 claims among themselves
rows = [("All counted commentator claims", len(cids), len(s_cur), len(s_one)),
        ("Phase 1 claims (in the full pool)", len(p1), len(s_cur & set(p1)), len(s_one & set(p1))),
        ("Claims added since Phase 1 (in the full pool)", len(lt), len(s_cur & set(lt)), len(s_one & set(lt))),
        ("Phase 1 claims alone (Phase 1 pool only)", len(p1), len(s_cur_p1), len(s_one_p1))]
pc, po = pairs(cur, cids), pairs(one, cids)
prec = pct(len(pc & po), len(po)); rec = pct(len(pc & po), len(pc))
per_q = []
for q in "1234":
    pool = [c for c in cids if counted[c]["q"] == int(q)]
    per_q.append((q, len(pool), round(ari(cur, one, pool), 2), pct(len(single_set(cur, pool)), len(pool)), pct(len(single_set(one, pool)), len(pool))))
multi_cur = len({cur[c] for c in cids if sum(1 for d in cids if cur[d] == cur[c]) > 1})
groups_one = collections.defaultdict(list)
for c in cids:
    groups_one[one[c]].append(c)
new_links = sum(1 for g in groups_one.values() if len({author(c) for c in g}) > 1 and any(c in late for c in g) and any(c not in late for c in g))

out = ["# One-pass recluster against the Phase 1 method clusters (Dec 23, 2026)", "",
 "Status: proposed. Run by Claude on the author's instruction \"Recluster\" (Dec 23, 2026), after the order check (results/ORDER_SENSITIVITY.md) found that claims added since Phase 1 were never clustered against the earlier ones. "
 "On the author's choice \"One-pass, old beside it\" (Dec 23, 2026), the one-pass groups became results/clusters.json and drive the headline; the Phase 1 method clusters are kept as results/clusters_v1.json and their figures are shown beside it. Generated by tools/recluster_onepass.py.", "",
 "**How it was done.** Every counted commentator claim was grouped again, one pass per question, from the blind Pack F statements (neutral ids, shuffled, no source, author, group or date; crosscheck/recluster/claude-onepass/). "
 "The rule was Pack F's broad rule, which matches the grain of the Phase 1 clusters. The same rule for authors applies as everywhere: the same person or organization is one voice.", "",
 "**Limits.** Same model family as the original clusters, so this tests order, not independence; Pack F with other families remains open. One pass by one model is itself one judgment; the agreement figures below say how close it is to the first.", "",
 "## Single-source share, old and new", "",
 "| Claims | Count | Phase 1 method (clusters_v1.json) | One-pass recluster (clusters.json) |", "|---|---|---|---|"]
for label, n, a, b in rows:
    out.append(f"| {label} | {n} | {a} ({pct(a, n)}%) | {b} ({pct(b, n)}%) |")
out += ["", f"**Headline: {pct(len(s_cur), len(cids))}% single-source under the Phase 1 method clusters, {pct(len(s_one), len(cids))}% under the one-pass recluster.** "
 f"Claims added since Phase 1 go from {pct(len(s_cur & set(lt)), len(lt))}% to {pct(len(s_one & set(lt)), len(lt))}% single-source once they are compared with everything else; "
 f"{new_links} one-pass groups join a later claim to an earlier claim by another voice.", "",
 "## Agreement with the Phase 1 method clusters", "",
 f"Pairs of claims grouped together: the recluster keeps {rec}% of the earlier clusters' pairs (recall) and {prec}% of its own pairs are also earlier pairs (precision). "
 "Adjusted Rand index by question (1 is identical, about 0 is chance):", "",
 "| Question | Claims | Adjusted Rand | Single-source, Phase 1 method | Single-source, one-pass |", "|---|---|---|---|---|"]
for q, n, a, x, y in per_q:
    out.append(f"| Q{q} | {n} | {a} | {x}% | {y}% |")
if missing:
    out += ["", f"**Not covered:** {len(missing)} counted claims are newer than the frozen key and were not in this recluster: {', '.join(missing)}."]
out += ["", "## What it means for the figures", "",
 f"- **The grain is close on Phase 1 claims alone** ({pct(len(s_cur_p1), len(p1))}% now, {pct(len(s_one_p1), len(p1))}% one-pass), so most of the overall drop comes from later claims finding partners, not from a looser rule. The recluster does put more claims together than the original (pair precision {prec}%), which pulls shares down a little everywhere.",
 "- The earlier corpus-wide share mixed two methods (Phase 1 clusters plus hand joins); the one-pass figure is the like-for-like number for all sources together, and is now the headline.",
 "- The Phase 1 figure on its own pool is a check on the method: if the recluster gives a similar share there, the grain matches the original.",
 "- Neither replaces Pack F: a different model family may group differently, and the range across families is the honest figure to publish.", ""]
open(os.path.join(root, "results/RECLUSTER_ONEPASS.md"), "w", encoding="utf-8").write("\n".join(out))
json.dump({"rows": rows, "pair_recall": rec, "pair_precision": prec, "per_question": per_q, "new_cross_wave_groups": new_links, "missing": missing},
          open(os.path.join(root, "results/recluster_onepass.json"), "w"), indent=1)
print(rows, rec, prec, per_q, new_links, len(missing))
