"""Quote-before-counting gate.

A claim may enter counts only if it has a verbatim quote that is found in its
source. Evidence, in order of preference:
  1. INTAKE/normalized/sources/<id>.txt exists: the quote must appear in it (normalized for
     whitespace, quote marks and dashes). Mechanical, local, repeatable.
  2. Otherwise provenance/browser_quote_check.json: match 'verbatim' means the
     cloud browser's own text filter matched it on the live page on the date
     recorded. Accepted provisionally until a local snapshot exists.
  3. Otherwise provenance/spans*.json: a supporting passage found on the live
     page and confirmed with the browser's text filter (match 'matched'). Also provisional. With a local snapshot, the span itself
     must appear in INTAKE/normalized/sources/<id>.txt.
LORE statuses (REGISTRIES/artifact-statuses.yaml): every claim is an agent
output, so it can only hold an agent-writable status. A claim that passes the
gate is 'derived' (with its evidence named); one that doesn't is 'quarantined'.
The gate's own verdict is kept separately in 'gate' (counted or set_aside), and
the checker's per-quote result in 'match'. No author-only status (verified,
accepted, canonical...) is ever written here.

Everything else is quarantined: no quote, quote not found, partial match, or
source not checkable here.

Usage: python3 tools/check_quotes.py <repo_root>
Writes provenance/claim_status.json and provenance/SUMMARY.md.
"""
import glob, json, os, re, sys, collections
root = sys.argv[1] if len(sys.argv) > 1 else "."
def norm(s):
    s = s.replace("\u2019", "'").replace("\u2018", "'").replace("\u201c", '"').replace("\u201d", '"')
    s = s.replace("\u2014", "-").replace("\u2013", "-").replace("\u00a0", " ")
    return re.sub(r"\s+", " ", s).strip().lower()
browser = {}
bp = os.path.join(root, "provenance", "browser_quote_check.json")
if os.path.exists(bp):
    for r in json.load(open(bp)): browser[r["cid"]] = r
spans = {}
for sp in sorted(glob.glob(os.path.join(root, "provenance", "spans*.json"))):
    for r in json.load(open(sp)): spans[r["cid"]] = r
rec_path = os.path.join(root, "provenance", "snapshot_results.json")
recorded = json.load(open(rec_path)) if os.path.exists(rec_path) else {}
new_rec = {}
status = {}
for f in sorted(glob.glob(os.path.join(root, "extractions", "[A-F].json"))):
    for s in json.load(open(f)):
        tp = os.path.join(root, "INTAKE", "normalized", "sources", s["id"] + ".txt")
        text = norm(open(tp).read()) if os.path.exists(tp) else None
        for c in s["claims"]:
            q = c.get("quote")
            sp = spans.get(c["cid"])
            if sp and sp["match"] == "matched" and not (q and c["cid"] in browser and browser[c["cid"]]["match"] == "verbatim"):
                if text is not None:
                    ok = norm(sp["span"]) in text
                    st, how = ("counted", "span in local snapshot") if ok else ("quarantined", "span not in local snapshot")
                else:
                    st, how = "counted", "browser-verified span (provisional)"
            elif sp and not q:
                st, how = "quarantined", "span check: " + sp["match"]
            elif not q:
                st, how = "quarantined", "no quote"
            elif text is not None:
                parts = [norm(p) for p in re.split(r"\.\.\.|\u2026", q) if norm(p)]
                ok = all(p in text for p in parts)
                st, how = ("counted", "local snapshot") if ok else ("quarantined", "quote not in local snapshot")
            elif c["cid"] in browser and browser[c["cid"]]["match"] == "verbatim":
                st, how = "counted", "browser text filter (provisional)"
            elif c["cid"] in browser:
                st, how = "quarantined", "browser: " + browser[c["cid"]]["match"]
            else:
                st, how = "quarantined", "not checked"
            if text is not None and how in ("span in local snapshot", "span not in local snapshot", "local snapshot", "quote not in local snapshot"):
                new_rec[c["cid"]] = how
            elif text is None and c["cid"] in recorded:
                # The source text is withheld from this copy (public export); use the result recorded where it was read.
                how = recorded[c["cid"]]
                st = "counted" if how in ("span in local snapshot", "local snapshot") else "quarantined"
                new_rec[c["cid"]] = how
            status[c["cid"]] = {"source": s["id"], "status": "derived" if st == "counted" else "quarantined",
                                "gate": "counted" if st == "counted" else "set_aside", "evidence": how}
json.dump(status, open(os.path.join(root, "provenance", "claim_status.json"), "w"), indent=1)
if new_rec or recorded:
    json.dump(dict(sorted(new_rec.items())), open(rec_path, "w"), indent=1)
tot = collections.Counter(v["gate"] for v in status.values())
why = collections.Counter(v["evidence"] for v in status.values())
com = [v for k, v in status.items() if k[0] in "ABCDE"]
lines = ["# Quote-before-counting gate", "",
         f"Claims: {len(status)}. Counted: {tot['counted']}. Set aside (status quarantined): {tot['set_aside']}.",
         f"Commentator claims (A to E): {len(com)}, of which counted: {sum(v['gate']=='counted' for v in com)}.", "",
         "| Evidence | Claims |", "|---|---|"] + [f"| {k} | {n} |" for k, n in why.most_common()]
per = collections.defaultdict(collections.Counter)
for v in status.values(): per[v["source"]][v["gate"]] += 1
lines += ["", "| Source | Counted | Set aside |", "|---|---|---|"] + [f"| {k} | {c['counted']} | {c['set_aside']} |" for k, c in sorted(per.items())]
open(os.path.join(root, "provenance", "SUMMARY.md"), "w").write("\n".join(lines) + "\n")
print("\n".join(lines[:6]))
