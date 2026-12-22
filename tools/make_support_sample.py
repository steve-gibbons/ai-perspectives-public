"""Draw the stratified sample for the human support check (human_check Part A).

The quote gate shows a passage is on the page. It does not show that the
passage supports the claim, or that the claim is faithful to the author in
context. Part A asks a person to judge those two things on a sample of counted
claims.

Sample: 8 counted claims from each commentator group (A to E) and 5 from the
research papers (F), at most 45. Within a group, claims are split between the
two kinds of evidence (browser-verified span, browser text filter) in
proportion to how many counted claims each kind has, and at most 2 claims come
from one source, so long sources don't dominate. The draw is deterministic:
claims are ordered by SHA-256 of a fixed seed plus the claim id, so anyone can
reproduce it. A group with few sources can give fewer than its quota (group
D has checked claims from only three sources, so it gives 6). The first 15 claims, in sample order, are also given to a second
coder to measure agreement.

Usage: python3 tools/make_support_sample.py <repo_root>
Writes human_check/SUPPORT_SAMPLE.md and human_check/support_sample.json.
"""
import hashlib, json, os, sys

root = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else ".")
SEED = "ai-perspectives support sample v1 2026-12-22"
PER_GROUP = {"A": 8, "B": 8, "C": 8, "D": 8, "E": 8, "F": 5}
PER_SOURCE_MAX = 2
SECOND_CODER = 15

J = lambda p: json.load(open(os.path.join(root, p), encoding="utf-8"))
status = J("provenance/claim_status.json")
spans = {}
for f in sorted(os.listdir(os.path.join(root, "provenance"))):
    if f.startswith("spans") and f.endswith(".json"):
        for r in J(f"provenance/{f}"):
            if r.get("match") == "matched" and r.get("span"):
                spans[r["cid"]] = r["span"]
src, claims = {}, {}
for L in "ABCDEF":
    for s in J(f"extractions/{L}.json"):
        src[s["id"]] = s
        for c in s["claims"]:
            claims[c["cid"]] = (s["id"], c)
key = lambda cid: hashlib.sha256((SEED + cid).encode()).hexdigest()

sample = []
for L, n in PER_GROUP.items():
    pool = sorted((cid for cid, (sid, _) in claims.items() if sid[0] == L and status[cid]["gate"] == "counted"), key=key)
    kinds = {}
    for cid in pool:
        kinds.setdefault(status[cid]["evidence"], []).append(cid)
    # proportional quota per evidence kind, largest remainder
    quota = {k: n * len(v) / len(pool) for k, v in kinds.items()}
    take = {k: int(q) for k, q in quota.items()}
    for k in sorted(quota, key=lambda k: quota[k] - take[k], reverse=True)[: n - sum(take.values())]:
        take[k] += 1
    per_src, picked = {}, []
    for k in sorted(kinds):
        got = 0
        for cid in kinds[k]:
            if got == take[k]:
                break
            sid = claims[cid][0]
            if per_src.get(sid, 0) >= PER_SOURCE_MAX:
                continue
            per_src[sid] = per_src.get(sid, 0) + 1
            picked.append(cid)
            got += 1
    sample += sorted(picked, key=key)

rows = []
for i, cid in enumerate(sample, 1):
    sid, c = claims[cid]
    rows.append({"n": i, "cid": cid, "source": sid, "author": src[sid]["author"], "url": src[sid]["url"],
                 "q": c["q"], "claim": c["claim"], "passage": spans.get(cid) or c.get("quote") or "",
                 "evidence": status[cid]["evidence"], "second_coder": i <= SECOND_CODER})
if os.path.exists(os.path.join(root, "human_check", "support_sample.json")) and "--redraw" not in sys.argv:
    sys.exit("human_check/support_sample.json exists and is frozen (people may be coding it). Pass --redraw to replace it.")
with open(os.path.join(root, "human_check", "support_sample.json"), "w", encoding="utf-8") as fh:
    json.dump({"seed": SEED, "per_group": PER_GROUP, "per_source_max": PER_SOURCE_MAX, "claims": rows}, fh, indent=1, ensure_ascii=False)
    fh.write("\n")

Q = {1: "Q1 what's happening", 2: "Q2 where it's heading", 3: "Q3 what to do", 4: "Q4 criticism"}
md = ["# Support check sample (Part A)", "",
      f"{len(rows)} counted claims, drawn by tools/make_support_sample.py (seed \"{SEED}\"). Claims 1 to {SECOND_CODER} are for the second coder too. How to code them is in CODING_GUIDE.md, Part A.", ""]
for r in rows:
    md += [f"## {r['n']}. {r['cid']}" + (" (second coder too)" if r["second_coder"] else ""), "",
           f"- **Source:** {r['source']}, {r['author']}: {r['url']}",
           f"- **Filed under:** {Q.get(r['q'], 'Q' + str(r['q']))}",
           f"- **Claim (AI paraphrase):** {r['claim']}",
           f"- **Passage on the page:** \"{r['passage']}\"", ""]
open(os.path.join(root, "human_check", "SUPPORT_SAMPLE.md"), "w", encoding="utf-8").write("\n".join(md))
by = {}
for r in rows:
    by[r["source"][0]] = by.get(r["source"][0], 0) + 1
print(f"sample: {len(rows)} claims", by)
