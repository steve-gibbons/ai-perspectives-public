"""Write results/PREDICTION_VERDICTS.md and the independent scoring jobs (Pack P).

Draft verdicts live in results/prediction_verdicts.json: Claude's reading of each prediction
that is due, or due by the end of 2026, against its written rule (results/prediction_rules.json),
with the sources read. They are agent drafts (status proposed) and are never final: a
verdict stands only once tools from two model families other than Claude have scored the
same rule without seeing the draft (crosscheck/batches/score-<cid>.md, returned as
INTAKE/raw/other-ai/scoring/<tool>-<cid>.txt) and the author has reviewed any split.

  python3 tools/prediction_verdicts.py .          write both
  python3 tools/prediction_verdicts.py . --check  exit 1 if either is stale
"""
import glob, json, os, sys
root = os.path.abspath(next((a for a in sys.argv[1:] if not a.startswith("--")), "."))
WRITTEN = "2026-12-19"
J = lambda p: json.load(open(os.path.join(root, p), encoding="utf-8"))
rules = {r["cid"]: r for r in J("results/prediction_rules.json")}
ver = J("results/prediction_verdicts.json")
files = {}
def blind(r):
    subs = [s["deadline"] for s in (r.get("sub_deadlines") or [])]
    late = [d for d in subs + [r["deadline"]] if d and d < WRITTEN]
    if not late:
        return "yes, written before every deadline"
    return "no: written after its deadline" if r["deadline"] < WRITTEN else f"no for the first part: written after {', '.join(late)}"
md = ["# Draft verdicts on predictions that are due", "",
      "Claude's draft reading of each prediction due by the end of 2026, against the rule written for it in advance (results/PREDICTION_RULES.md). "
      "**These are drafts, not results.** Status: proposed. Claude wrote the rules, read the sources and drafted the verdicts, so none of this is independent. "
      "A verdict stands only once tools from two other model families have scored the same rule without seeing the draft (job board, Pack P) and the author has reviewed any split.", "",
      "**Rules written after their deadline.** Four of these rules were written on Dec 19, 2026, after the deadline or part of it had passed: "
      "the writer could already have known the outcome, and an AI writer may know it from training. Their verdicts below are marked **not blind** and should carry less weight than the others.", "",
      "| prediction | due | rule written before the deadline? | draft verdict | independent scores in |", "|---|---|---|---|---|"]
for v in ver:
    r = rules[v["cid"]]
    n = len(glob.glob(os.path.join(root, "INTAKE", "raw", "other-ai", "scoring", f"*-{v['cid']}.txt")) + glob.glob(os.path.join(root, "INTAKE", "raw", "other-ai", "scoring", f"*-{v['cid']}-run*.txt")))
    due = v.get("part") or r["deadline"]
    b = blind(r)
    md.append(f"| {v['cid']}: {r['paraphrase']} ({r['author'].split(',')[0]}) | {due} | {b if b.startswith('yes') else '**' + b + '**'} | {v['verdict']} | {n} |")
for v in ver:
    r = rules[v["cid"]]
    md += ["", f"## {v['cid']}: {r['paraphrase']}", "",
           f"{r['author']}, {r['source_date']}. Rule: {r['threshold']} Deadline {r['deadline']}. Source the rule names: {r.get('resolution_source') or '-'}. Partial: {r.get('partial_rule') or '-'}.", "",
           f"**Draft verdict (as of {v['as_of']}): {v['verdict']}.** Rule written before the deadline: {blind(r)}.", "", v["reading"]]
    if v.get("evidence"):
        md += ["", "Sources read:", ""] + [f"- {e['what']}: {e['url']} ({e['kind']}{'' if e['opened'] else '; not opened'})" for e in v["evidence"]]
    if v.get("open_questions"):
        md += ["", f"Open: {v['open_questions']}"]
    # The scoring job shows the rule only, never the draft, so the run is independent.
    when = (f"This rule's deadline is {v['check_after']}. Run this job only on or after the day after that date; before then, reply only TOO EARLY.\n\n"
            if v.get("check_after") else "")
    files[os.path.join(root, "crosscheck", "batches", f"score-{v['cid']}.md")] = (
        f"<!-- Pack P: independent scoring of prediction {v['cid']}. Paste everything below the line into the tool, unedited. -->\n\n---\n\n"
        f"{when}A forecast was made and a rule for judging it was fixed in advance. Judge it against the rule exactly as written, using current public sources you can open.\n\n"
        f"Forecast: {r['paraphrase']} ({r['author']}, {r['source_date']})\n"
        f"What is measured: {r.get('measure')}\nThreshold: {r['threshold']}\nDeadline: {r['deadline']}"
        + (f" (parts: {', '.join(s['part'] + ' by ' + s['deadline'] for s in r['sub_deadlines'])})" if r.get("sub_deadlines") else "") +
        f"\nSource to use: {r.get('resolution_source') or 'the most authoritative public source'}\nPartial credit: {r.get('partial_rule') or 'none'}\n\n"
        "Reply in this form:\nVERDICT: MET, PARTIAL, NOT MET or CAN'T TELL (for a forecast with parts, one line per part)\n"
        "EVIDENCE: for each fact you rely on, the source's name, its address, its date, and the figure or words it gives\n"
        "DOUBTS: anything that could change the verdict\n\n"
        "Use only sources you opened yourself. Don't work from memory. If you can't find the source the rule names, say so and say what you used instead.\n")
md += [""]
files[os.path.join(root, "results", "PREDICTION_VERDICTS.md")] = "\n".join(md)
if "--check" in sys.argv:
    stale = [p for p, t in files.items() if not os.path.exists(p) or open(p, encoding="utf-8").read() != t]
    for p in stale: print("stale:", os.path.relpath(p, root))
    sys.exit(1 if stale else 0)
for p, t in files.items():
    open(p, "w", encoding="utf-8").write(t)
print(f"{len(ver)} draft verdicts; {len(files) - 1} scoring jobs")
