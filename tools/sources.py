"""Write sources.csv and sources.md from the extractions, keeping hand-kept columns.

Columns that come from the extractions (id, group, author, title, date, type,
url, viewpoint, why_picked, text_status, claims) are regenerated. Any other
column already in sources.csv, such as the hand-kept ASTRA source class
(astra_source_class, class_note), is read first and written back by source id,
so a rerun never drops it. A new source gets blank hand-kept columns and is
listed as "(not yet classed)" in sources.md until someone fills them in.

sources.md is built from sources.csv after that merge, plus the speculative
stream in extractions/S*.json, so the two files always agree.

Usage: python3 tools/sources.py <repo_root> [--check]
--check exits 1 if either file would change.
"""
import csv, io, json, os, sys

base = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith("--") else ".")
G = {"A": "Lab leaders and accelerationists", "B": "Safety and existential-risk voices",
     "C": "Skeptics and 'normal technology'", "D": "Economics, labor and US policy",
     "E": "Non-US, pluralist, religious, and Brin", "F": "Research papers"}
GENERATED = ["id", "group", "author", "title", "date", "type", "url", "viewpoint", "why_picked", "text_status", "claims"]

rows = []
for L in "ABCDEF":
    for s in json.load(open(f"{base}/extractions/{L}.json", encoding="utf-8")):
        rows.append((L, s))

# hand-kept columns from the current sources.csv, by source id
old_csv = os.path.join(base, "sources.csv")
kept_cols, kept = [], {}
if os.path.exists(old_csv):
    with open(old_csv, newline="", encoding="utf-8") as f:
        r = csv.DictReader(f)
        kept_cols = [c for c in (r.fieldnames or []) if c not in GENERATED]
        for row in r:
            kept[row["id"]] = {c: row.get(c, "") for c in kept_cols}
dropped = sorted(set(kept) - {s["id"] for _, s in rows})
if dropped:
    print("note: sources no longer in extractions, hand-kept values not carried:", ", ".join(dropped))

buf = io.StringIO()
w = csv.writer(buf)  # csv default line ending (\r\n), as the file has always had
w.writerow(GENERATED + kept_cols)
for L, s in rows:
    extra = kept.get(s["id"], {})
    w.writerow([s["id"], G[L], s["author"], s["title"], s["date"], s.get("type", ""), s["url"], s.get("viewpoint", ""),
                s.get("why_picked", ""), s.get("text_status", ""), len(s["claims"])] + [extra.get(c, "") for c in kept_cols])
csv_text = buf.getvalue()

cls = {s["id"]: kept.get(s["id"], {}).get("astra_source_class", "").strip() for _, s in rows}
ref = [i for i, c in cls.items() if c.startswith("reference")]
mon = [i for i, c in cls.items() if c.startswith("monitored")]
unclassed = [i for i, c in cls.items() if not c]
spec = []
for f in sorted(p for p in os.listdir(f"{base}/extractions") if p.startswith("S") and p.endswith(".json")):
    spec += json.load(open(f"{base}/extractions/{f}", encoding="utf-8"))
spec.sort(key=lambda s: int(s["id"][1:]))
n_comm = sum(1 for L, _ in rows if L != "F")
n_f = sum(1 for L, _ in rows if L == "F")

md = ["# Sources", "",
      f"{len(rows)} public sources ({n_comm} commentators in groups A to E, plus {n_f} research papers in group F), and a separate speculative stream of {len(spec)} works of fiction and speculative essay in group S. Each was read from the public link shown on 2026-12-19. 'Text read' says whether the whole text was read; see sources.csv for full notes and the reason each was picked.",
      "", "",
      "Source classes follow the data-source inventory step of the ASTRA framework (steve-gibbons/astra-threat-modeling-framework):",
      f"- **Reference / read-only:** a fixed publication. Read once; re-read only if a correction is issued. ({len(ref)} sources)",
      f"- **Monitored / event-driven:** the text changes over time (revisions, new editions, growing signatory lists, edited blog posts). Re-check before each release and record the version read. ({len(mon)} sources: {', '.join(mon)}; reasons in sources.csv)",
      "- **Live / on-demand:** none of the analyzed sources. The tools used to check predictions (market data, trackers, search) are in this class, which is why their results are dated and must be re-verified."]
if unclassed:
    md.append(f"- **Not yet classed:** {', '.join(unclassed)}. Fill in astra_source_class and class_note in sources.csv, then rerun this script.")
cur = None
for L, s in rows:
    if L != cur:
        md += ["", f"## {L}. {G[L]}", "", "| id | author | title | date | text read | source class |", "|---|---|---|---|---|---|"]
        cur = L
    st = s.get("text_status", "").split(" ")[0].split(":")[0].split("(")[0].strip(";,")
    c = cls[s["id"]].split(" ")[0] if cls[s["id"]] else "(not yet classed)"
    md.append(f"| {s['id']} | {s['author'][:70]} | [{s['title'].replace(' \u2014 ', ': ')[:80]}]({s['url']}) | {s['date']} | {st} | {c} |")
md += ["", "## S. Fiction and speculative work (not scored as forecasts)", "", "| id | author | title | year | access |", "|---|---|---|---|---|"]
for s in spec:
    acc = s.get("access", "").split(" (")[0].split(":")[0].strip()
    md.append(f"| {s['id']} | {s['author']} | [{s['title']}]({s['url']}) | {s['year']} | {acc} |")
md += ["", "Full access notes (what was read for each work) are in extractions/S1.json and S2.json. Copyrighted fiction was read only through public material (author essays, interviews, synopses, reviews), never the text beyond quotes of 25 words or fewer."]
md_text = "\n".join(md) + "\n"

out = {"sources.csv": csv_text, "sources.md": md_text}
changed = [p for p, t in out.items() if not os.path.exists(os.path.join(base, p)) or open(os.path.join(base, p), newline="", encoding="utf-8").read() != t]
if "--check" in sys.argv:
    print("stale:", *changed) if changed else print("sources up to date")
    sys.exit(1 if changed else 0)
for p in changed:
    open(os.path.join(base, p), "w", newline="", encoding="utf-8").write(out[p])
print(f"{len(rows)} sources ({len(spec)} speculative); kept columns: {', '.join(kept_cols) or 'none'}; wrote {len(changed)} file(s)")
