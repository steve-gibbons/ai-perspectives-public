"""Single-source and shared claims, counted mechanically (Brin's question 5).

A claim is 'single-source' when its meaning cluster (results/clusters.json)
holds claims from only one source. Sources by the same author (Amodei's two
essays, A1 and A2) count as one source here, so an author does not echo
themselves into a "shared" claim. This measures rarity within this corpus.
It says nothing about whether a claim is new to the world, true, or useful:
novelty and usefulness are separate judgments, made by people with a rubric.

Only claims that pass the quote-before-counting gate
(provenance/claim_status.json, gate 'counted') enter the counts. Run
tools/check_quotes.py first.

Usage: python3 tools/single_source.py <repo_root>
Writes results/single_source_claims.md, results/shared_claims.md and
results/single_source_by_source.md.
"""
import json, sys, collections, os
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import linked
base = sys.argv[1] if len(sys.argv) > 1 else "."
src, claims = {}, {}
for L in "ABCDE":
    for s in json.load(open(f"{base}/extractions/{L}.json")):
        src[s["id"]] = s
        for c in s["claims"]: claims[c["cid"]] = (s["id"], c)
# one voice: same exact author string or same person or organization (tools/linked.py RULE_TIER)
AUTH = linked.author_ids(src, base)
status = json.load(open(f"{base}/provenance/claim_status.json"))
ok = {cid for cid, v in status.items() if v["gate"] == "counted"}
rows = []
for k in json.load(open(f"{base}/results/clusters.json")):
    mem = [m for m in k["members"] if m in ok and m in claims]
    if not mem: continue
    ss = sorted({AUTH[m.split("-")[0]] for m in mem})
    rows.append((k, mem, ss, sorted({x[0] for x in ss})))
total = sum(len(r[1]) for r in rows)
single = sum(len(r[1]) for r in rows if len(r[2]) == 1)
dist = collections.Counter(len(r[2]) for r in rows)
gated_out = sum(1 for cid in claims if cid not in ok)
head = (f"Counted claims (passed the quote gate): {total} of {len(claims)} commentator claims; {gated_out} are set aside until a supporting passage is confirmed. "
        f"Single-source claims: {single} of {total} ({single/total:.0%}). Clusters by number of sources: "
        + ", ".join(f"{n} source{'s' if n > 1 else ''}: {c}" for n, c in sorted(dist.items())) + ".")
print(head)
per = collections.defaultdict(lambda: [0, 0])
for k, mem, ss, g in rows:
    for m in mem:
        per[m.split("-")[0]][1] += 1
        if len(ss) == 1: per[m.split("-")[0]][0] += 1
with open(f"{base}/results/single_source_by_source.md", "w") as out:
    out.write("# Share of each source's counted claims that no other source makes\n\n" + head + "\n\nRarity within this corpus, not truth, novelty or quality. Short sources and sources from groups with few members score high for that reason alone.\n\n| source | author | title | single-source claims | counted claims | share |\n|---|---|---|---|---|---|\n")
    for sid in sorted(per, key=lambda s: (-per[s][0] / per[s][1], s)):
        a, t = per[sid]; s = src[sid]
        out.write(f"| {sid} | {s['author']} | {s['title'][:60]} | {a} | {t} | {a/t:.0%} |\n")
with open(f"{base}/results/shared_claims.md", "w") as out:
    out.write("# Most widely shared claims (the 'sea of sameness')\n\n" + head + "\n\nClusters whose counted claims come from 3 or more sources, most-shared first.\n\n")
    for k, mem, ss, g in sorted(rows, key=lambda r: -len(r[2])):
        if len(ss) < 3: break
        out.write(f"- **{k['cluster_id']}** ({len(ss)} sources, groups {''.join(g)}): {k['label']} Sources: {', '.join(src[x]['author'] for x in ss)}. Claims: {', '.join(mem)}\n")
with open(f"{base}/results/single_source_claims.md", "w") as out:
    out.write("# Single-source claims (Brin's question 5)\n\n" + head + "\n\nEvery counted claim whose cluster contains only one source. 'Single-source' means no other source in this 31-source corpus makes the same claim. It does not mean the claim is new to the world, correct, or important: those are separate judgments for people to make.\n")
    for q in (1, 2, 3, 4):
        out.write(f"\n## Question {q}\n\n")
        for k, mem, ss, g in rows:
            if k["q"] == q and len(ss) == 1:
                for m in mem:
                    sid, c = claims[m]
                    out.write(f"- {m} ({src[sid]['author'].split(',')[0]}): {c['claim']}\n")
