"""Job board for the other AI tools: what is open, what came back, from which model family.

Jobs come from the pack files in the repo (kit/OTHER_AI_PACKS.md):
  Pack D  crosscheck/batches/extract-<ID>.md   returns INTAKE/raw/other-ai/extraction/<tool>-<ID>.txt
  Pack E  crosscheck/batches/gems-<ID>.md      returns INTAKE/raw/other-ai/gems/<tool>-<ID>.txt
  Pack F  crosscheck/recluster/recluster-Q<n>-<g>.md  returns INTAKE/raw/other-ai/clusters/<tool>-Q<n>-<g>.txt
  Pack P  crosscheck/batches/score-<cid>.md  returns INTAKE/raw/other-ai/scoring/<tool>-<cid>.txt
  Pack R  crosscheck/retrieve/retrieve-<ID>.md (generated here)  reported in crosscheck/RETRIEVALS.csv
A rerun adds -run2, -run3 to the file name. Tool names map to model families in
crosscheck/FAMILIES.csv; Claude never counts as independent, and tools on the same
model count as one family. A reply that only says CAN'T OPEN is listed but counts toward nothing,
and the run log's model_shown overrides the file name where they differ (GitHub Copilot).

  python3 tools/job_board.py .          write crosscheck/JOBS.md and crosscheck/jobs.json
  python3 tools/job_board.py . --check  exit 1 if either is stale or a returned file names an unknown tool
"""
import csv, glob, json, os, re, sys

args = sys.argv[1:]
root = os.path.abspath(next((a for a in args if not a.startswith("--")), "."))
check = "--check" in args
fam = {r["tool"]: r["family"] for r in csv.DictReader(open(os.path.join(root, "crosscheck", "FAMILIES.csv"), encoding="utf-8"))}
PACKS = [
    ("D", "independent extraction", "crosscheck/batches/extract-*.md", r"extract-(.+)\.md$", "INTAKE/raw/other-ai/extraction", 2),
    ("E", "missed gems", "crosscheck/batches/gems-*.md", r"gems-(.+)\.md$", "INTAKE/raw/other-ai/gems", 2),
    ("F", "blind re-clustering", "crosscheck/recluster/recluster-*.md", r"recluster-(.+)\.md$", "INTAKE/raw/other-ai/clusters", 2),
    ("P", "independent scoring of due predictions", "crosscheck/batches/score-*.md", r"score-(.+)\.md$", "INTAKE/raw/other-ai/scoring", 2),
]
ORDER = ["R-D1", "R-D2", "P-C2-06", "P-B1-02", "D-A3", "D-C2"] + [f"F-Q{q}-{g}" for g in ("broad", "fine") for q in (1, 2, 3, 4)] + ["E-B2"]
runlog = {r["saved_as"]: r for r in csv.DictReader(open(os.path.join(root, "crosscheck", "RUN_LOG.csv"), encoding="utf-8"))}
jobs, unknown = [], []
for pack, name, pat, rx, ret, want in PACKS:
    for f in sorted(glob.glob(os.path.join(root, pat))):
        key = re.search(rx, os.path.basename(f)).group(1)
        jid = f"{pack}-{key}"
        returns = []
        for r in sorted(glob.glob(os.path.join(root, ret, f"*-{key}.txt")) + glob.glob(os.path.join(root, ret, f"*-{key}-run*.txt"))):
            rel = os.path.relpath(r, root)
            tool = os.path.basename(r).split("-")[0].lower()
            # The run log can say more than the file name: "copilot" files from GitHub Copilot's agent
            # are not Microsoft 365 Copilot, and their model family is unknown until the model is recorded.
            shown = runlog.get(rel, {}).get("model_shown", "")
            if tool == "copilot" and shown.lower().startswith("github copilot"):
                tool = "github-copilot"
            if tool not in fam:
                unknown.append(rel)
            cant = open(r, encoding="utf-8", errors="replace").read().strip().upper().rstrip(".") in ("CAN'T OPEN", "CANT OPEN", "CAN\u2019T OPEN")
            returns.append({"tool": tool, "family": fam.get(tool, "unknown"), "file": rel, "could_open": not cant})
        # A reply that only says CAN'T OPEN is a result (the tool couldn't reach the page), not a run of the job.
        indep = sorted({x["family"] for x in returns if x["could_open"] and x["family"] not in ("Anthropic", "unknown")})
        ran = [x for x in returns if x["could_open"]]
        status = "done" if len(indep) >= want else ("partial" if ran else "open")
        jobs.append({"job": jid, "pack": pack, "pack_name": name, "batch": os.path.relpath(f, root),
                     "return_as": f"{ret}/<tool>-{key}.txt", "families_wanted": want,
                     "independent_families": indep, "returns": returns, "status": status})
# Pack R: saving the PDFs whose claims are all set aside, so the quote check can read them.
# Not an AI job: a person on an ordinary computer saves the official file. Status comes only from
# files that stay in the public copy (RETRIEVALS.csv and the snapshot manifest), so it is the same there.
st = json.load(open(os.path.join(root, "provenance", "claim_status.json"), encoding="utf-8"))
counted = {v["source"] for v in st.values() if v["gate"] == "counted"}
srcs = list(csv.DictReader(open(os.path.join(root, "sources.csv"), encoding="utf-8")))
rets = list(csv.DictReader(open(os.path.join(root, "crosscheck", "RETRIEVALS.csv"), encoding="utf-8")))
mp = os.path.join(root, "INTAKE", "normalized", "sources", "MANIFEST.csv")
landed = {r["id"] for r in csv.DictReader(open(mp, encoding="utf-8")) if r["result"] == "ok"} if os.path.exists(mp) else set()
AUTHOR = {"steve"}
rfiles = {}
for s in srcs:
    sid = s["id"]
    if sid in counted or not s["url"].lower().split("?")[0].endswith(".pdf"):
        continue
    mine = [r for r in rets if r["id"] == sid]
    hashes = {}
    for r in mine:
        if r["sha256"]:
            hashes.setdefault(r["sha256"].strip().lower(), set()).add(r["who"].strip().lower())
    agreed = [h for h, w in hashes.items() if len(w) >= 2 or w & AUTHOR]
    status = ("landed" if sid in landed else "agreed" if agreed else "mismatch" if len(hashes) > 1 else
              "reported" if hashes else "cant_open" if mine else "open")
    jid = f"R-{sid}"
    rel = f"crosscheck/retrieve/retrieve-{sid}.md"
    jobs.append({"job": jid, "pack": "R", "pack_name": "save a set-aside PDF", "batch": rel,
                 "return_as": "a row in crosscheck/RETRIEVALS.csv; the file itself privately", "families_wanted": 0,
                 "independent_families": [], "returns": [{"who": r["who"], "sha256": r["sha256"], "file": "crosscheck/RETRIEVALS.csv"} for r in mine],
                 "status": status})
    rfiles[os.path.join(root, rel)] = "\n".join([
        f"# Retrieval job {jid}: save the official PDF", "",
        f"**Source:** {sid}, {s['author']}, \u201c{s['title']}\u201d ({s['date']}).", "",
        f"**Why:** none of this source's claims can be counted yet. The quote check needs a saved copy of the file to confirm each supporting passage, and the pilot's own cloud computer can't download it. Anyone on an ordinary computer can.", "",
        f"**Official address:** {s['url']}", "",
        "## Steps", "",
        "1. Open the official address in an ordinary browser and save the PDF. If it has moved, use only the same publisher's own site. Don't use a copy from any other site, a cache or an archive.",
        "2. Compute its SHA-256. Mac or Linux: `shasum -a 256 file.pdf`. Windows: `certutil -hashfile file.pdf SHA256`.",
        "3. Report it: add a row to `crosscheck/RETRIEVALS.csv` (id, who, date, address_used, sha256, bytes, pages, delivered, notes), or open a \u201cReport a retrieval\u201d issue with the same fields.",
        "4. Deliver the file privately to the maintainer, or, with access to the private repository, commit it as `INTAKE/raw/retrieved/<who>-" + sid + ".pdf`. Never post the file itself publicly: full copies of sources stay out of the public repository.",
        "5. If the address won't open, report that with the error in notes and leave sha256 empty. That is a result too.", "",
        "## When it counts", "",
        "Two saves by different people with the same SHA-256, or one by the author, settle which file is the official one. The maintainer then lands it with `python3 tools/land_retrieval.py . " + sid + " <file>`, freezes the intake and reruns the quote check; each claim comes back only if its passage is found in the file.", ""])
by = {j["job"]: j for j in jobs}
nxt = [j for j in ORDER if j in by and by[j]["status"] not in ("done", "landed")][:5]
md = ["# Job board for the other AI tools", "",
      "GENERATED by tools/job_board.py from the pack files and the returned replies in INTAKE/raw/other-ai/. Do not edit by hand. How to take a job and return it: crosscheck/HANDOFF.md.", "",
      f"{sum(j['status'] in ('done', 'landed') for j in jobs)} of {len(jobs)} jobs done, {sum(j['status'] in ('partial', 'reported', 'agreed', 'mismatch') for j in jobs)} partial, {sum(j['status'] in ('open', "cant_open") for j in jobs)} open. An AI job is done when replies from two model families other than Claude are in; a retrieval job (Pack R) is done when its file has landed.", "",
      "## Next up", ""]
md += [f"{i}. **{j}**: `{by[j]['batch']}`, return as `{by[j]['return_as']}`" for i, j in enumerate(nxt, 1)] or ["Nothing open."]
for pack, name, *_ in PACKS + [("R", "save a set-aside PDF (people, not AI tools)")]:
    if pack == "R":
        md += ["", "## Pack R: save a set-aside PDF (people, not AI tools)", "",
               "A job is agreed when two people's saves have the same SHA-256 (or the author saved it), and landed once the maintainer has put the file in the private intake.", "",
               "| job | instructions | saves reported | status |", "|---|---|---|---|"]
        md += [f"| {j['job']} | `{j['batch']}` | {sum(1 for r in j['returns'] if r['sha256'])} | {j['status']} |" for j in jobs if j["pack"] == "R"]
        continue
    md += ["", f"## Pack {pack}: {name}", "", "| job | batch | return as | families in | status | couldn't open the page |", "|---|---|---|---|---|---|"]
    for j in jobs:
        if j["pack"] == pack:
            cant = ", ".join(x["tool"] for x in j["returns"] if not x["could_open"]) or "-"
            md.append(f"| {j['job']} | `{j['batch']}` | `{j['return_as']}` | {', '.join(j['independent_families']) or 'none'} | {j['status']} | {cant} |")
if unknown:
    md += ["", "## Returned files with a tool name not in crosscheck/FAMILIES.csv", ""] + [f"- `{u}`" for u in unknown]
md += [""]
text = "\n".join(md)
js = json.dumps(jobs, indent=1, ensure_ascii=False) + "\n"
paths = {os.path.join(root, "crosscheck", "JOBS.md"): text, os.path.join(root, "crosscheck", "jobs.json"): js, **rfiles}
os.makedirs(os.path.join(root, "crosscheck", "retrieve"), exist_ok=True)
if check:
    stale = [p for p, t in paths.items() if not os.path.exists(p) or open(p, encoding="utf-8").read() != t]
    for p in stale:
        print("job board stale:", os.path.relpath(p, root))
    for u in unknown:
        print("job board: unknown tool in", u)
    sys.exit(1 if stale or unknown else 0)
for p, t in paths.items():
    open(p, "w", encoding="utf-8").write(t)
print(f"{len(jobs)} jobs; next: {', '.join(nxt)}")
