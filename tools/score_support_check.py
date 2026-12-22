"""Score the human support check (Part A) and write three verification states per claim.

States, kept separate on purpose:
  exists    the passage is on the page. From the quote gate
            (provenance/claim_status.json): "on page (provisional, browser)",
            "on page (local snapshot)", or "not confirmed".
  supports  the passage supports the AI's claim: yes / partly / no, from people
            in Part A; "disputed" when coders disagree; "unchecked" otherwise.
  fidelity  the claim represents the author's position in context: yes / no,
            with the reason when no; "disputed"; "unchecked".
A claim's quote passing the gate says nothing about the other two states.

Input, saved exactly as pasted and frozen (reduced-trust intake):
    INTAKE/raw/human-coding/support/<coder>.txt
one line per claim:
    A4-14 | S partly | F yes | Q ok | optional note
S is yes, partly or no. F is yes, or no followed by a reason
(hypothetical, reported, hedge dropped, overstated, out of context, other).
Q is ok, or the question it belongs under (Q1 to Q4).

Measures (written to human_check/SUPPORT_RESULTS.md):
  support rate   share of coded claims with S yes (partly counted separately)
  fidelity rate  share with F yes
  question agreement  share with Q ok
  agreement between coders on S and F: percent agreement and Cohen's kappa,
  on claims coded by two or more people.

Usage: python3 tools/score_support_check.py <repo_root>
Writes provenance/verification_states.json and human_check/SUPPORT_RESULTS.md.
"""
import collections, glob, json, os, re, sys

root = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else ".")
J = lambda p: json.load(open(os.path.join(root, p), encoding="utf-8"))
status = J("provenance/claim_status.json")
sample = {r["cid"]: r for r in J("human_check/support_sample.json")["claims"]}

LINE = re.compile(r"^\s*([A-F]\d+-\d+)\s*\|\s*S\s*(yes|partly|no)\s*\|\s*F\s*(yes|no)\b\s*:?\s*([^|]*)\|\s*Q\s*(ok|Q?[1-4])\s*(?:\|\s*(.*))?$", re.I)
codes = collections.defaultdict(dict)   # cid -> coder -> (S, F, why, Q, note)
problems = []
for path in sorted(glob.glob(os.path.join(root, "INTAKE", "raw", "human-coding", "support", "*.txt"))):
    coder = os.path.basename(path)[:-4]
    for i, raw in enumerate(open(path, encoding="utf-8"), 1):
        t = raw.strip()
        if not t or t.startswith("#"):
            continue
        m = LINE.match(t)
        if not m:
            problems.append(f"{coder} line {i}: not in the 'cid | S .. | F .. | Q ..' form")
            continue
        cid, S, F, why, Q, note = m.groups()
        if cid not in sample:
            problems.append(f"{coder} line {i}: {cid} is not in the sample")
            continue
        q = "ok" if Q.lower() == "ok" else "Q" + Q[-1]
        codes[cid][coder] = (S.lower(), F.lower(), why.strip(), q, (note or "").strip())

def exists(cid):
    ev = status[cid]["evidence"]
    if status[cid]["gate"] != "counted":
        return "not confirmed"
    return "on page (provisional, browser)" if "provisional" in ev else "on page (local snapshot)"

def merged(vals):
    vals = set(vals)
    return vals.pop() if len(vals) == 1 else "disputed"

states = {}
for cid in sorted(status):
    c = codes.get(cid, {})
    states[cid] = {
        "exists": exists(cid),
        "supports": merged(v[0] for v in c.values()) if c else "unchecked",
        "fidelity": merged(v[1] for v in c.values()) if c else "unchecked",
        "coders": sorted(c),
    }
with open(os.path.join(root, "provenance", "verification_states.json"), "w", encoding="utf-8") as fh:
    json.dump(states, fh, indent=1, sort_keys=True)
    fh.write("\n")

def kappa(pairs):
    if not pairs:
        return None
    n = len(pairs)
    po = sum(a == b for a, b in pairs) / n
    cats = {x for p in pairs for x in p}
    pe = sum((sum(a == k for a, _ in pairs) / n) * (sum(b == k for _, b in pairs) / n) for k in cats)
    return po, (None if pe == 1 else (po - pe) / (1 - pe))

coded = [cid for cid in sample if cid in codes]
first = {cid: next(iter(sorted(codes[cid].items())))[1] for cid in coded}
cnt = lambda i, v: sum(1 for cid in coded if first[cid][i] == v)
pairs_s, pairs_f = [], []
for cid in coded:
    cs = sorted(codes[cid].items())
    for a in range(len(cs)):
        for b in range(a + 1, len(cs)):
            pairs_s.append((cs[a][1][0], cs[b][1][0]))
            pairs_f.append((cs[a][1][1], cs[b][1][1]))
pct = lambda x, n: f"{x} of {n} ({round(100 * x / n)}%)" if n else "none yet"
md = ["# Support check results (Part A)", "",
      f"Sample: {len(sample)} claims (human_check/SUPPORT_SAMPLE.md). Coded so far: {len(coded)}. Coders: {', '.join(sorted({k for c in codes.values() for k in c})) or 'none yet'}.", ""]
if coded:
    md += ["Rates use the first coder (alphabetical) for each claim; agreement uses every pair of coders.", "",
           f"- **Passage supports the claim:** yes {pct(cnt(0, 'yes'), len(coded))}; partly {pct(cnt(0, 'partly'), len(coded))}; no {pct(cnt(0, 'no'), len(coded))}",
           f"- **Faithful to the author in context:** {pct(cnt(1, 'yes'), len(coded))}",
           f"- **Filed under the right question:** {pct(cnt(3, 'ok'), len(coded))}"]
    why = collections.Counter(first[cid][2] or "no reason given" for cid in coded if first[cid][1] == "no")
    if why:
        md.append("- **Why not faithful:** " + "; ".join(f"{k} {v}" for k, v in why.most_common()))
    for name, pairs in (("support", pairs_s), ("fidelity", pairs_f)):
        k = kappa(pairs)
        md.append(f"- **Agreement between coders on {name}:** " + ("no claim coded twice yet" if not k else
                  f"{round(100 * k[0])}% over {len(pairs)} pairs; Cohen's kappa {'n/a' if k[1] is None else round(k[1], 2)}"))
    md += ["", "| claim | supports | fidelity | question | coders | notes |", "|---|---|---|---|---|---|"]
    for cid in coded:
        st = states[cid]
        notes = "; ".join(f"{k}: {v[4]}" for k, v in sorted(codes[cid].items()) if v[4])
        qs = ", ".join(sorted({v[3] for v in codes[cid].values()}))
        md.append(f"| {cid} | {st['supports']} | {st['fidelity']} | {qs} | {', '.join(st['coders'])} | {notes} |")
else:
    md.append("No coding yet. Nothing here measures support or fidelity until people code the sample.")
if problems:
    md += ["", "## Lines that could not be read", ""] + [f"- {p}" for p in problems]
open(os.path.join(root, "human_check", "SUPPORT_RESULTS.md"), "w", encoding="utf-8").write("\n".join(md) + "\n")
print(f"coded {len(coded)} of {len(sample)}; problems {len(problems)}")
