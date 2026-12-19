"""Build paste-ready cross-check batches from the extractions.

Usage: python3 tools/make_batches.py <repo_root> [seed]
Writes crosscheck/batches/. Fixed default seed so anyone gets the same sample.
"""
import json, glob, random, sys, os

root = sys.argv[1]
seed = int(sys.argv[2]) if len(sys.argv) > 2 else 2026
rng = random.Random(seed)
out = os.path.join(root, "crosscheck", "batches")
os.makedirs(out, exist_ok=True)

src, claims = {}, []
for f in sorted(glob.glob(os.path.join(root, "extractions", "*.json"))):
    for s in json.load(open(f)):
        src[s["id"]] = s
        for c in s["claims"]:
            claims.append((s["id"], c))

def fmt(sid, c):
    s = src[sid]
    lines = [f"ID: {c['cid']}", f"Source: {s['author']}, \"{s['title']}\" ({s['date']}) {s['url']}",
             f"Claim (paraphrase): {c['claim']}"]
    if c.get("quote"):
        lines.append(f"Quote: \"{c['quote']}\"")
    return "\n".join(lines)

def write(name, header, items, size=10):
    n = 0
    for i in range(0, len(items), size):
        n += 1
        body = "\n\n".join(fmt(sid, c) for sid, c in items[i:i + size])
        with open(os.path.join(out, f"{name}-{n:02d}.md"), "w") as fh:
            fh.write(f"<!-- {header} | seed {seed} | batch {n} -->\n\n{body}\n")
    return n

# A: random sample of 60 commentator claims (groups A-E)
pool = [x for x in claims if x[0][0] in "ABCDE"]
sample = rng.sample(pool, 60)
na = write("attribution", "Check A sample of 60 claims", sample)

# B: single-source claims, random sample of 40
clusters = json.load(open(os.path.join(root, "results", "clusters.json")))
single = set()
for k in clusters:
    if len({m.split('-')[0] for m in k["members"]}) == 1:
        single.update(k["members"])
spool = [x for x in pool if x[1]["cid"] in single]
ss = rng.sample(spool, 40)
nb = write("single-source", "Check B sample of 40 single-source claims", ss)
lst = "\n".join(f"- {s['id']} {s['author']}, \"{s['title']}\"" for k, s in src.items() if k[0] in "ABCDE")
for i in range(1, nb + 1):
    p = os.path.join(out, f"single-source-{i:02d}.md")
    open(p, "a").write("\n\nThe 31 sources:\n" + lst + "\n")

# C: predictions with horizons in 2026 or earlier
preds = json.load(open(os.path.join(root, "results", "predictions.json")))
due = [p for p in preds if p.get("year_max") and p["year_max"] <= 2026 or (p.get("year_min") and p["year_min"] <= 2026 and not p.get("year_max"))]
with open(os.path.join(out, "predictions-due.md"), "w") as fh:
    fh.write(f"<!-- Check C: {len(due)} predictions due by end of 2026 -->\n\n")
    for p in due:
        fh.write(f"ID: {p['cid']}\nSource: {p['source']}\nPrediction: {p['prediction']}\nHorizon: {p['horizon']}\nSuggested check: {p['check']}\n\n")
print(f"attribution batches {na}, single-source batches {nb}, predictions due {len(due)}")
