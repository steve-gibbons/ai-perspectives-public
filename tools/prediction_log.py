"""Write results/PREDICTION_INTERPRETATIONS.md from results/prediction_interpretations.json.

For each checkable prediction whose claim passed the quote check, the log
lists every judgment call made in turning the author's words into a rule:
what the source said, the reading chosen, the main alternative, and which way
the choice leans. It also says, from the dates alone, whether the rule was
written before the deadline (Dec 19, 2026 for every rule so far): a rule
written after its deadline was not blind to the outcome.

Usage: python3 tools/prediction_log.py <repo_root> [--check]
"""
import hashlib, json, os, sys
root = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith("--") else ".")
WRITTEN = "2026-12-19"
J = lambda p: json.load(open(os.path.join(root, p), encoding="utf-8"))
st = J("provenance/claim_status.json")
rules = {r["cid"]: r for r in J("results/prediction_rules.json")}
log = J("results/prediction_interpretations.json")
want = sorted(c for c, r in rules.items() if r["checkable"] == "yes" and st[c]["gate"] == "counted")
have = sorted(e["cid"] for e in log)
problems = [f"no log entry for {c}" for c in want if c not in have] + [f"log entry for {c}, which is not a listed checkable prediction" for c in have if c not in want]
if problems:
    sys.exit("\n".join(problems))
sha = hashlib.sha256(open(os.path.join(root, "results", "prediction_rules.json"), "rb").read()).hexdigest()
order = sorted(log, key=lambda e: (rules[e["cid"]]["deadline"], e["cid"]))
md = ["# Prediction interpretation log", "",
      f"Every judgment call made in turning a checkable prediction into a resolution rule (results/PREDICTION_RULES.md), one line per call. "
      f"The rules were written on {WRITTEN}. results/prediction_rules.json had SHA-256 {sha[:16]}... when this log was built, and the Phase 1 baseline "
      "(baseline/phase1-baseline-2026-12-22.json) records the same file, so a later change to a rule shows. Status: proposed, for the author to accept or change.", "",
      "**Before or after the deadline.** A rule written after its deadline, or after part of it, was not blind: the outcome may already have been known "
      "to whoever wrote it, and an AI writer may know it from training. Those rules are marked, and their scoring should be read with that in mind.", ""]
calls = 0
for e in order:
    r = rules[e["cid"]]
    subs = [s["deadline"] for s in (r.get("sub_deadlines") or [])]
    passed = [d for d in subs + [r["deadline"]] if d < WRITTEN]
    blind = "written before every deadline" if not passed else (
        "written after its deadline, not blind" if r["deadline"] < WRITTEN else f"written after the first part's deadline ({', '.join(passed)}), not blind for that part")
    md += [f"## {e['cid']}: {r['paraphrase']}", "", f"{r['author']}, {r['source_date']}. Deadline {r['deadline']}. {blind[0].upper() + blind[1:]}.", "",
           "| On | The source said | Reading chosen | Main alternative | Leans |", "|---|---|---|---|---|"]
    for c in e["calls"]:
        md.append(f"| {c['on']} | {c['source_said']} | {c['call']} | {c['alternative']} | {c['leans']} |")
        calls += 1
    md.append("")
lean = {}
for e in log:
    for c in e["calls"]:
        k = c["leans"].split(";")[0]
        lean[k] = lean.get(k, 0) + 1
md += ["## Totals", "", f"{calls} calls across {len(log)} predictions. Which way they lean: " +
       "; ".join(f"{k} {n}" for k, n in sorted(lean.items(), key=lambda x: -x[1])) + ".",
       "Most calls make a prediction harder to meet or narrow what is scored, so the log errs toward not crediting a forecast on a loose reading."]
text = "\n".join(md) + "\n"
out = os.path.join(root, "results", "PREDICTION_INTERPRETATIONS.md")
if "--check" in sys.argv:
    if not os.path.exists(out) or open(out, encoding="utf-8").read() != text:
        sys.exit("stale: results/PREDICTION_INTERPRETATIONS.md")
    print("prediction log up to date")
else:
    open(out, "w", encoding="utf-8").write(text)
    print(f"wrote {calls} calls for {len(log)} predictions")
