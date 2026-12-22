"""Compare the human coding sheet with the AI extraction.

Input, saved exactly as pasted (reduced-trust intake, never edited):
    INTAKE/raw/human-coding/<coder>-<ID>.txt  (people)
    INTAKE/raw/other-ai/extraction/<tool>-<ID>.txt  (other AI tools)
Each file looks like:
    A3
    Q1 | <line copied from the page, or none>
    ...
    Q5 | <most original line, optional>

Usage: python3 tools/compare_human_coding.py <repo_root>

Deterministic checks (no model involved):
- Question coverage: questions the coder answered versus questions with at
  least one AI claim for that source (Q1 to Q4).
- On the page: the line, normalized for whitespace, quote marks and dashes,
  must appear in INTAKE/normalized/sources/<ID>.txt; if no snapshot exists, the result
  recorded by a browser text check in human_check/page_checks.json is used.
- In the AI's claims: 'same passage' if the line shares 5 consecutive words
  with an AI claim's quote or verified span (or one contains the other);
  'same idea' if at least half of the line's content words (first five
  letters, stopwords removed) appear in an AI claim's text, quote or span;
  otherwise 'not in AI claims'.
- Q5: whether the matched AI claim sits in a single-source cluster.
- Recall (Part B of the coding guide): per source, the share of the coder's
  Q1 to Q4 lines the AI also has, as a range (same passage only, then with
  same idea added).
"""
import glob, json, os, re, sys
root = sys.argv[1] if len(sys.argv) > 1 else "."
def norm(s):
    s = s.replace("\u2019", "'").replace("\u2018", "'").replace("\u201c", '"').replace("\u201d", '"')
    s = s.replace("\u2014", "-").replace("\u2013", "-").replace("\u00a0", " ")
    return re.sub(r"\s+", " ", s).strip().lower()
def words(s): return re.findall(r"[a-z0-9']+", norm(s))
def ngrams(w, n=5): return {tuple(w[i:i+n]) for i in range(len(w)-n+1)}
STOP = set("the a an and or of to in on for is are be will that this it as at by with from not but can may we our their its have has was were would could should than then there these those which who what about into more most also just only very".split())
def cover(h, a):
    h = {w[:5] for w in h if w not in STOP}; a = {w[:5] for w in a if w not in STOP}
    return len(h & a) / len(h) if h else 0

ai = {}
for f in glob.glob(os.path.join(root, "extractions", "[A-F].json")):
    for s in json.load(open(f)): ai[s["id"]] = s["claims"]
spans = {}
for f in glob.glob(os.path.join(root, "provenance", "spans*.json")):
    for r in json.load(open(f)):
        if r.get("match") == "matched" and r.get("span"): spans[r["cid"]] = r["span"]
size = {}
cp = os.path.join(root, "results", "clusters.json")
if os.path.exists(cp):
    for cl in json.load(open(cp)):
        n = len({m.split("-")[0] for m in cl["members"]})
        for m in cl["members"]: size[m] = n
pc_path = os.path.join(root, "human_check", "page_checks.json")
page_checks = json.load(open(pc_path)) if os.path.exists(pc_path) else {}

def parse(path):
    """Returns (source ID, list of (question, line or None)). Accepts one or
    many lines per question, and 'Qn | text' or 'Qn | own words | quote' (the
    last part is taken as the quote)."""
    sid, lines = None, []
    for raw in open(path, encoding="utf-8"):
        t = raw.strip()
        if not t: continue
        if sid is None and re.fullmatch(r"[A-F]\d+", t): sid = t; continue
        m = re.match(r"Q([1-5])\s*[|:]\s*(.*)$", t, re.I)
        if m:
            txt = m.group(2).split("|")[-1].strip().strip('"\u201c\u201d')
            lines.append((int(m.group(1)), None if txt.lower() in ("", "none", "no", "n/a", "-") else txt))
    return sid, lines

def on_page(coder, sid, qn, line, k=0):
    tp = os.path.join(root, "INTAKE", "normalized", "sources", sid + ".txt")
    if os.path.exists(tp):
        return "yes (saved page)" if norm(line) in norm(open(tp, encoding="utf-8").read()) else "NO (not in saved page)"
    r = page_checks.get(f"{coder}-{sid}-Q{qn}" + (f"-{k}" if k else ""))
    if r: return f"{r['match']} (browser, {r.get('date', '')})"
    return "pending"

def in_ai(sid, line):
    lw, best = words(line), None
    for c in ai.get(sid, []):
        texts = [t for t in (c.get("quote"), spans.get(c["cid"])) if t]
        if any(lw and (ngrams(lw) & ngrams(words(t)) or norm(line) in norm(t) or norm(t) in norm(line)) for t in texts):
            return "same passage", c
        allw = words(" ".join(texts + [c["claim"], (c.get("prediction") or {}).get("statement") or ""]))
        sc = cover(lw, allw)
        if sc >= 0.5 and (best is None or sc > best[0]): best = (sc, c)
    return ("same idea", best[1]) if best else ("not in AI claims", None)

QN = {1: "what's happening", 2: "where it's heading", 3: "what to do", 4: "criticism", 5: "most original"}
out = ["# Independent coding versus the Claude extraction (people and other AI tools)", ""]
todo = []
for path in sorted(glob.glob(os.path.join(root, "INTAKE", "raw", "human-coding", "*.txt")) +
                   glob.glob(os.path.join(root, "INTAKE", "raw", "other-ai", "extraction", "*.txt"))):
    coder = os.path.basename(path)[:-4].rsplit("-", 1)[0]
    sid, lines = parse(path)
    if not sid: out += [f"## {os.path.basename(path)}: no source ID found", ""]; continue
    ai_q = {c["q"] for c in ai.get(sid, []) if c["q"] in (1, 2, 3, 4)}
    hum_q = {q for q, l in lines if l and q <= 4}
    out += [f"## {coder} on {sid}", "",
            f"- Questions both marked: {sorted(hum_q & ai_q) or 'none'}",
            f"- Only the person marked: {sorted(hum_q - ai_q) or 'none'}",
            f"- Only the AI marked: {sorted(ai_q - hum_q) or 'none'}", "",
            "| Q | On the page | In the AI's claims | AI claim | Same question |", "|---|---|---|---|---|"]
    seen, tally = {}, {"same passage": 0, "same idea": 0, "not in AI claims": 0}
    for qn, line in sorted(lines, key=lambda x: x[0]):
        k = seen.get(qn, 0); seen[qn] = k + 1
        if not line: out.append(f"| Q{qn} {QN[qn]} | none given | | | |"); continue
        page = on_page(coder, sid, qn, line, k)
        if page == "pending": todo.append(f"{coder}-{sid}-Q{qn}" + (f"-{k}" if k else ""))
        how, c = in_ai(sid, line)
        if qn == 5:
            same = ("single-source" if size.get(c["cid"]) == 1 else f"shared by {size.get(c['cid'], '?')} sources") if c else ""
        else:
            same = ("yes" if c["q"] == qn else f"no (AI: Q{c['q']})") if c else ""
        out.append(f"| Q{qn} {QN[qn]} | {page} | {how} | {c['cid'] if c else ''} | {same} |")
        if qn <= 4: tally[how] += 1
    n = sum(tally.values())
    if n:
        lo, hi = tally["same passage"], tally["same passage"] + tally["same idea"]
        out += ["", f"Recall (Part B, Q1 to Q4): of {n} lines, the AI has {lo} as the same passage and {tally['same idea']} more as possibly the same idea, "
                f"so between {round(100 * lo / n)}% and {round(100 * hi / n)}% of what the coder found. 'Same idea' is a word-overlap guess: "
                "confirm or reject each one by hand. Lines 'not in AI claims' are candidate misses. Recall means something only when the coder listed "
                f"every claim in the source, as Part B asks. The AI made {len([c for c in ai.get(sid, []) if c['q'] in (1, 2, 3, 4)])} claims on Q1 to Q4 for this source."]
    out.append("")
if todo: out += ["Lines still waiting for a page check: " + ", ".join(todo), ""]
open(os.path.join(root, "human_check", "COMPARISON.md"), "w").write("\n".join(out) + "\n")
print("\n".join(out))
