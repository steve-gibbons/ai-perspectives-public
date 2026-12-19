"""Tally the missed-gems runs (pack E) from other AI tools.

Input: INTAKE/raw/other-ai/gems/<tool>-<sourceID>.txt, the tool's reply pasted
as is. Lines look like:
    C1-12 | FOUND | exact words | RESTORE yes | reason

Rules (fixed in advance):
- A tool's verdict never restores a claim. A claim comes back into the counts
  only when a quote passes the mechanical check: it must appear in
  INTAKE/normalized/sources/<ID>.txt, or be confirmed by the browser text filter and
  recorded in provenance/spans_gems.json (match 'matched'). Run
  tools/check_quotes.py afterwards; it reads that file like the others.
- Agreement only flags a claim for Steve: at least two independent model
  families say FOUND and RESTORE yes. Tools built on the same model count as
  one family (FAMILY below).

Usage: python3 tools/check_gems.py <repo_root>
Writes crosscheck/GEMS_TALLY.md.
"""
import glob, json, os, re, sys, collections
root = sys.argv[1] if len(sys.argv) > 1 else "."
FAMILY = {"chatgpt": "openai", "duckai": "openai", "copilot": "openai", "m365": "openai", "siri": "openai",
          "gemini": "google", "grok": "xai", "deepseek": "deepseek", "perplexity": "perplexity", "claude": "anthropic"}
def fam(tool):
    t = tool.lower()
    return next((v for k, v in FAMILY.items() if t.startswith(k)), t)
def norm(s):
    s = s.replace("\u2019", "'").replace("\u2018", "'").replace("\u201c", '"').replace("\u201d", '"')
    s = s.replace("\u2014", "-").replace("\u2013", "-").replace("\u00a0", " ")
    return re.sub(r"\s+", " ", s).strip().lower()
rows = collections.defaultdict(list)
for path in sorted(glob.glob(os.path.join(root, "INTAKE", "raw", "other-ai", "gems", "*.txt"))):
    tool = os.path.basename(path)[:-4].rsplit("-", 1)[0]
    for line in open(path, encoding="utf-8"):
        parts = [p.strip().strip('"\u201c\u201d') for p in line.split("|")]
        if len(parts) >= 4 and re.fullmatch(r"[A-F]\d+-\d+", parts[0]):
            verdict = parts[1].upper()
            restore = "YES" in parts[3].upper()
            rows[parts[0]].append({"tool": tool, "family": fam(tool), "verdict": verdict, "quote": parts[2],
                                   "restore": restore, "reason": parts[4] if len(parts) > 4 else ""})
gp = os.path.join(root, "provenance", "spans_gems.json")
verified = {r["cid"] for r in json.load(open(gp)) if r.get("match") == "matched"} if os.path.exists(gp) else set()
out = ["# Missed gems: tally of other AI tools", "",
       "A tool's word never restores a claim. Only a quote that passes the mechanical check does. Agreement between at least two model families flags a claim for Steve.", "",
       "| Claim | Families saying found | Families saying restore | Quote check | Flag for Steve |", "|---|---|---|---|---|"]
todo = []
for cid in sorted(rows, key=lambda c: (c.split("-")[0][0], int(c.split("-")[0][1:]), int(c.split("-")[1]))):
    rs = rows[cid]; sid = cid.split("-")[0]
    found = sorted({r["family"] for r in rs if r["verdict"].startswith("FOUND")})
    rest = sorted({r["family"] for r in rs if r["verdict"].startswith("FOUND") and r["restore"]})
    tp = os.path.join(root, "INTAKE", "normalized", "sources", sid + ".txt")
    if cid in verified: qc = "passed (browser)"
    elif os.path.exists(tp):
        text = norm(open(tp, encoding="utf-8").read())
        qc = "passed (saved page)" if any(r["quote"] and norm(r["quote"]) in text for r in rs) else "failed"
    elif found:
        qc = "pending"; todo.append(cid)
    else: qc = "nothing to check"
    flag = "yes" if len(rest) >= 2 else ""
    out.append(f"| {cid} | {', '.join(found) or 'none'} | {', '.join(rest) or 'none'} | {qc} | {flag} |")
if todo: out += ["", "Quotes waiting for a browser check: " + ", ".join(todo)]
open(os.path.join(root, "crosscheck", "GEMS_TALLY.md"), "w").write("\n".join(out) + "\n")
print("\n".join(out[:12]))
