"""Build the audit sheet for the contested propositions, and check it mechanically.

results/disagreements.md, Part 1, places checked claims For, Against or In
between on each contested proposition. Those placements are one AI's
judgment. This tool:

1. Checks every placement mechanically: the claim ID exists, it passed the
   quote check, and the author REPORT.md's disagreements table names for that
   side actually has a placed claim there (and the other way round).
2. Writes human_check/CONTESTED_AUDIT.md, a sheet a person or another AI can
   use to judge each placement against the claim and its confirmed passage.
   Answer lines: `P<n> | <cid> | ok|wrong-side|between|off-topic | note`.
3. With answers in INTAKE/raw/contested-audit/<coder>.txt, reports agreement
   with the AI's placements per proposition (--score).

Usage: python3 tools/make_contested_audit.py <repo_root> [--score]
Writes human_check/CONTESTED_AUDIT.md and results/CONTESTED_CHECK.md.
"""
import glob, json, os, re, sys, collections
root = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith("--") else ".")
J = lambda p: json.load(open(os.path.join(root, p), encoding="utf-8"))
CID = re.compile(r"\b[A-F]\d{1,2}-\d{2}\b")
status = J("provenance/claim_status.json")
claims, src = {}, {}
for f in sorted(glob.glob(os.path.join(root, "extractions", "[A-F].json"))):
    for s in json.load(open(f, encoding="utf-8")):
        src[s["id"]] = s
        for c in s["claims"]:
            claims[c["cid"]] = c
passage = {}
for r in J("provenance/browser_quote_check.json"):
    if r.get("match") == "verbatim":
        passage[r["cid"]] = r["span"]
for p in sorted(glob.glob(os.path.join(root, "provenance", "spans*.json"))):
    for r in json.load(open(p, encoding="utf-8")):
        if r.get("match") == "matched":
            passage[r["cid"]] = r["span"]

text = open(os.path.join(root, "results", "disagreements.md"), encoding="utf-8").read()
part1 = text.split("## Part 1.")[1].split("## Part 2.")[0]
props = []
for m in re.finditer(r"\n### (\d+)\. (.+?)\n(.*?)(?=\n### \d+\. |\Z)", part1, re.S):
    n, title, body = int(m.group(1)), m.group(2).strip(), m.group(3)
    sides, cur = collections.OrderedDict(), None
    for line in body.split("\n"):
        h = line.strip().rstrip(":")
        if line.strip().endswith(":") and h in ("For", "Against", "Against or conditional", "In between"):
            cur = "Against" if h.startswith("Against") else h
            sides.setdefault(cur, [])
            continue
        if not line.startswith("- "):
            if line.strip():
                cur = None
            continue
        if cur:
            head = line[2:].split(":")[0]
            ids = CID.findall(head) or CID.findall(line)
            sides[cur].append((ids, line[2:].strip()))
    props.append((n, title, sides))

# REPORT.md table: proposition rows in the same order
rep = open(os.path.join(root, "REPORT.md"), encoding="utf-8").read()
tab = rep.split("## The disagreements map")[1].split("\n\n")[2].split("\n")[2:]
rows = [[c.strip() for c in r.strip("|").split("|")] for r in tab if r.startswith("|")]

# Short names the report uses for sources whose author line reads differently.
ALIAS = {"AI 2027": "B1", "FLI": "B6", "Vatican": "E1", "METR": "F4", "Apple": "F8", "China": "E3", "Georgieva": "D5", "AFL-CIO": "D6"}
problems, mech = [], []
for (n, title, sides), row in zip(props, rows):
    for side, items in sides.items():
        for ids, _ in items:
            for cid in ids:
                if cid not in claims:
                    problems.append(f"P{n} {side}: {cid} does not exist")
                elif status[cid]["gate"] != "counted":
                    problems.append(f"P{n} {side}: {cid} has not passed the quote check")
    for side, col in (("For", 1), ("Against", 2)):
        named = [x.strip() for x in re.split(r",|;| and ", re.sub(r"\(.*?\)", "", row[col])) if x.strip()]
        placed_src = {cid.split("-")[0] for ids, _ in sides.get(side, []) for cid in ids if cid in claims}
        placed = {src[s]["author"] + " " + src[s].get("title", "") for s in placed_src}
        for name in named:
            alias = [sid for k, sid in ALIAS.items() if k.lower() in name.lower()]
            if alias:
                if not any(a in placed_src for a in alias):
                    mech.append(f"P{n} {side}: the report names {name!r}, but no claim from {', '.join(alias)} is placed {side.lower()} in the disagreements file")
                continue
            key = name.replace("the ", "").replace("The ", "").split()[-1].lower()
            if not any(key in a.lower() for a in placed):
                mech.append(f"P{n} {side}: the report names {name!r}, but no claim by a matching author is placed {side.lower()} in the disagreements file")
if len(rows) != len(props):
    problems.append(f"REPORT table has {len(rows)} rows, disagreements file has {len(props)} propositions")

total = sum(len(ids) for _, _, s in props for items in s.values() for ids, _ in items)
out = ["# Contested propositions: mechanical check", "",
       f"{len(props)} propositions, {total} placements of claims. Generated by tools/make_contested_audit.py.", "",
       "## Claim IDs", ""] + ([f"- {p}" for p in problems] or ["Every placed claim exists and passed the quote check."]) + \
      ["", "## Report table against the placements", "",
       "Names in REPORT.md's disagreements table, matched by surname against the authors of claims placed on that side. A line here is a lead to check, not proof of an error: the table can name an author whose position the file puts in a different side's note.", ""] + \
      ([f"- {m}" for m in mech] or ["Every name in the table has a placed claim on that side."])
open(os.path.join(root, "results", "CONTESTED_CHECK.md"), "w", encoding="utf-8").write("\n".join(out) + "\n")

sheet = ["# Audit sheet: the contested propositions", "",
         "Version 1, December 22, 2026. One AI (Claude) placed each claim For, Against or In between on each proposition. This sheet asks a person, or a tool from another model family, to judge each placement. You need about two to four hours for all of it; one proposition takes about ten minutes.", "",
         "## How to answer", "",
         "For each line below, read the proposition, the claim and the passage confirmed on the source page (open the source if the passage isn't enough). Then write one answer line:", "",
         "```", "P<number> | <claim id> | ok | <note, optional>", "```", "",
         "Use **ok** if the placement is right, **wrong-side** if the claim belongs on the opposite side, **between** if it belongs In between (or, for an In between claim, on a side), and **off-topic** if it doesn't bear on the proposition. Add a few words for anything but ok. Also write one line per proposition for a claim the file missed: `P<number> | missing | <source id or claim id> | <side>`.", "",
         "Send the lines back as a single block, starting with your name or the tool's name. They are saved unchanged in INTAKE/raw/contested-audit/ and compared with the AI's placements.", ""]
for n, title, sides in props:
    sheet += [f"## P{n}. {title}", ""]
    for side, items in sides.items():
        for ids, line in items:
            for cid in ids:
                if cid not in claims:
                    continue
                c = claims[cid]
                who = src[cid.split("-")[0]]["author"]
                sp = passage.get(cid) or c.get("quote") or "(no passage on file)"
                sheet.append(f"- **{cid}** ({who}), placed **{side}**. Claim: {c['claim']} Passage: \"{sp}\"")
    sheet.append("")
open(os.path.join(root, "human_check", "CONTESTED_AUDIT.md"), "w", encoding="utf-8").write("\n".join(sheet) + "\n")

if "--score" in sys.argv:
    placed = {(n, cid) for n, _, s in props for items in s.values() for ids, _ in items for cid in ids}
    for f in sorted(glob.glob(os.path.join(root, "INTAKE", "raw", "contested-audit", "*.txt"))):
        per = collections.defaultdict(collections.Counter)
        for line in open(f, encoding="utf-8"):
            parts = [x.strip() for x in line.split("|")]
            if len(parts) >= 3 and parts[0].upper().startswith("P") and (int(parts[0][1:]), parts[1]) in placed:
                per[int(parts[0][1:])][parts[2].lower()] += 1
        coder = os.path.splitext(os.path.basename(f))[0]
        allc = sum(per.values(), collections.Counter())
        n = sum(allc.values())
        print(f"{coder}: {n} placements judged, {allc['ok']} ok ({round(100 * allc['ok'] / n) if n else 0}%)")
        for p in sorted(per):
            print(f"  P{p}: " + ", ".join(f"{k} {v}" for k, v in per[p].most_common()))
print(f"{len(props)} propositions, {total} placements; {len(problems)} ID problems, {len(mech)} table leads")
