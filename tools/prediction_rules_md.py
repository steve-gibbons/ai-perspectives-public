"""Write results/PREDICTION_RULES.md from results/prediction_rules.json.

Only predictions whose claim passed the quote check (provenance/claim_status.json,
gate 'counted') are listed in the tables; the others are held out and named, and
are scored only once their claim passes. The explanatory section at the top is
kept from the existing file.

Usage: python3 tools/prediction_rules_md.py <repo_root>
"""
import collections, json, os, sys
root = sys.argv[1] if len(sys.argv) > 1 else "."
md = os.path.join(root, "results", "PREDICTION_RULES.md")
old = open(md, encoding="utf-8").read()
intro = old[old.index("## How the rules work"):old.index("## Counts")]
rules = json.load(open(os.path.join(root, "results", "prediction_rules.json")))
st = json.load(open(os.path.join(root, "provenance", "claim_status.json")))
ok = [r for r in rules if st.get(r["cid"], {}).get("gate") == "counted"]
held = [r for r in rules if r not in ok]
def reason(r):
    nr = r.get("not_checkable_reason")
    return nr["reason"] if isinstance(nr, dict) else (nr or "")
chk = [r for r in ok if r["checkable"] == "yes"]
why = collections.Counter(reason(r) for r in ok if r["checkable"] != "yes")
due = [r for r in ok if r.get("already_due")]
cell = lambda v: "-" if v in (None, "") else str(v).replace("|", "/").replace("\n", " ")
out = ["# Prediction resolution rules", "",
       "These rules fix, before any outcome is checked, how each tracked prediction will be judged. Nothing here scores or judges a prediction. Only predictions whose claim passed the quote check are listed; the rest are held out until their claim passes.", "",
       intro.rstrip(), "", "## Counts", "",
       f"- Predictions tracked: {len(rules)}; listed here (claim passed the quote check): {len(ok)}; held out: {len(held)}",
       f"- Checkable: {len(chk)}; not checkable: {len(ok) - len(chk)}"] + \
      [f"  - {k}: {n}" for k, n in why.most_common()] + \
      [f"- Already due (deadline on or before 2026-12-19): {len(due)} ({sum(r['checkable']=='yes' for r in due)} checkable, pending formal check; {sum(r['checkable']!='yes' for r in due)} not checkable)", "",
       "## Rules, sorted by deadline", "", "Undated predictions come last. Full detail (wording, confidence, partial rules, notes) is in prediction_rules.json.", "",
       "| cid | author | paraphrase | measure | threshold | deadline | resolution source | checkable |", "|---|---|---|---|---|---|---|---|"]
for r in sorted(ok, key=lambda r: (r["deadline"] is None, r["deadline"] or "", r["cid"])):
    c = "yes" if r["checkable"] == "yes" else "no: " + reason(r)
    out.append("| " + " | ".join(cell(x) for x in (r["cid"], r["author"], r["paraphrase"], r.get("measure"), r.get("threshold"), r["deadline"] or "none", r.get("resolution_source"), c)) + " |")
out += ["", "## Held out until their claim passes the quote check", "", "Mostly from PDF sources awaiting a saved copy. Their rules are in prediction_rules.json.", "",
        ", ".join(f"{r['cid']} ({r['author'].split(',')[0]})" for r in sorted(held, key=lambda r: r["cid"])), ""]
open(md, "w", encoding="utf-8").write("\n".join(out))
print(f"listed {len(ok)}, held out {len(held)}, checkable {len(chk)}, due {len(due)}")
