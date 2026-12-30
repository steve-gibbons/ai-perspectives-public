"""Build the op-ed and essay screen summary from candidates/screen/oped-DATE.json.

Screen only: newspapers, magazines and news sites are outside the approved
streams, so nothing here is collected. Usage: python3 tools/oped_screen.py . 2026-12-23b
"""
import json, sys, os
from urllib.parse import urlsplit

root, date = sys.argv[1], sys.argv[2]
d = json.load(open(os.path.join(root, f"candidates/screen/oped-{date}.json")))
tags = {}
for e in d["earlier_tagged"]:
    t = json.load(open(os.path.join(root, f"candidates/screen/tags-{e['screen']}.json")))
    assert "questions" in t[e["url"]], e
    tags[e["url"]] = t[e["url"]]

# Outlet region by host (the outlet's home, not the author's base, which was not checked).
REGION = {
 "South Asia": ["theprint.in", "business-standard.com", "yourstory.com", "pib.gov.in", "theindiaforum.in", "outlookindia.com",
                "prabhatkhabar.com", "patrika.com", "dawn.com", "geo.tv", "janataweekly.org"],
 "East and Southeast Asia": ["philstar.com", "news.cn", "people.com.cn"],
 "Middle East and North Africa": ["skynewsarabia.com", "aljazeera.net", "ajnet.me", "sa.investing.com", "majalla.com", "annahar.com",
                                  "sabq.org", "ahram.org.eg", "alarabiya.net", "thenationalnews.com"],
 "Latin America": ["excelsior.com.mx", "cambiocolombia.com", "vanguardia.com", "infobae.com", "eldiariodehoy.com", "elpais.com.co",
                   "eldia.com.do", "mercado.com.ar", "laprensani.com", "tecmundo.com.br", "computerweekly.com", "itforum.com.br",
                   "braziljournal.com", "cartacapital.com.br", "opovo.com.br", "diariodepernambuco.com.br", "forbes.com.br",
                   "diariodopara.com.br", "jb.com.br", "exame.com", "cronica.com.mx", "diplomatique.org.br", "drclas.harvard.edu"],
 "Africa south of the Sahara": ["techcabal.com", "allafrica.com", "newsday.co.zw"],
 "Europe": ["legrandcontinent.eu", "geeknetic.es", "dinheirovivo.dn.pt", "dig.watch"],
 "North America": ["upi.com", "thebulletin.org", "fastcompany.com", "bostonglobe.com", "news.mit.edu", "aol.com", "rollingstone.com",
                   "techcrunch.com", "singularityhub.com", "quantamagazine.org", "spectrum.ieee.org", "noemamag.com", "bloomberg.com",
                   "bigthink.com", "issues.org", "asu.edu", "harvarddesignmagazine.org", "nybooks.com", "yalereview.org", "thenation.com",
                   "semafor.com"],
 "No fixed home": ["datacamp.com", "hackernoon.com", "aiweekly.co", "forklog.com"],
}
def region(url):
    h = urlsplit(url).hostname.removeprefix("www.")
    for r, hs in REGION.items():
        if any(h == x or h.endswith("." + x) for x in hs):
            return r
    raise AssertionError(f"no region for {h}")

KINDS = {"oped": "Signed op-ed or essay", "interview": "Interview or conversation", "news": "News report or feature",
         "unsigned": "Unsigned article or explainer", "explainer": "Company blog explainer", "event": "Event or session record",
         "republished": "Republished work by another author", "duplicate": "Duplicate of another page", "not_read": "Not read (site refused)"}
pages = d["pages"]
for p in pages:
    assert p["kind"] in KINDS, p
    p["region"] = region(p["url"])

def in_window(p):
    return p["date"][:4] in ("2025", "2026")
op = [p for p in pages if p["kind"] == "oped"]
op2 = [p for p in op if len(p["questions"]) >= 2 and in_window(p)]
q4 = [p for p in op2 if 4 in p["questions"]]

out = [f"# Op-ed and essay screen, {date}", "",
 "Status: proposed. A screen only: nothing on this page is collected. Newspapers, magazines and news sites were outside the approved streams when it ran; "
 "on Dec 23 the author asked for signed op-eds to be added as stream 7 (draft rule 16, unsigned), and the shortlist is in SHORTLIST-2026-12-23c.md. " + d["instruction"] + ".", "",
 f"Each page was opened with a page fetch tool on {d['screened_on']} and asked one short set of questions: what kind of page it is, "
 "the byline, the date, and which of Brin's first four questions the author takes up. "
 "The tool's question tags are generous; a page it tags with Q3 may only relay others' proposals. "
 "Author base and gender were not checked; the region column is the outlet's home.", "",
 "## Counts", "",
 f"The two Dec 23 screens put {len(pages) + len(d['earlier_tagged'])} pages outside the streams. "
 f"{len(d['earlier_tagged'])} were already read and tagged; this screen opened the other {len(pages)}.", "", "| Kind | Pages |", "|---|---|"]
for k, label in KINDS.items():
    out.append(f"| {label} | {sum(1 for p in pages if p['kind'] == k)} |")
out += ["", f"**{len(op)} signed op-eds or essays; {len(op2)} take up two or more questions and fall in 2025 or 2026; "
        f"{len(q4)} of those criticize a named person's or group's view (Q4).**", "",
        "By outlet region, those " + str(len(op2)) + ": " +
        "; ".join(f"{r} {n}" for r, n in sorted({p['region']: sum(1 for q in op2 if q['region'] == p['region']) for p in op2}.items(), key=lambda x: -x[1])) + ".", ""]

lp = sum(1 for p in op2 if p["region"] == "Latin America")
out += ["## What the screen shows", "",
 f"- **Latin America, the region with no voice in the corpus, holds {lp} of the {len(op2)}.** Most are newspaper columns in Spanish or Portuguese.",
 "- **One news cycle shows up often.** One column (g7#16) and three news pages (g5#9, g8#7, g8#9) answer the same September 2026 AFP wire story on extinction risk and one researcher's estimate.",
 f"- **One columnist appears twice** (José Ramón López-Portillo, g7#1 and g7#8), so the {len(op2)} pieces have {len({p['byline'].split(' (')[0] for p in op2})} distinct authors.",
 "- **One essay has a stream-1 first edition.** John Bellamy Foster's essay (w5#1) says it is republished from Monthly Review, which he edits; that first edition, if found on Monthly Review's own site, would be his institution's copy, as with C9. It speaks to the missing anti-monopoly left. It was not opened there.",
 "- **Stream 7 is now drafted.** Each candidate must still pass draft rule 16 on a full reading; the screen tags alone are not enough.", ""]

def table(title, rows):
    out.extend([f"## {title}", "", "| Ref | Title (outlet) | Byline | Date | Questions | Criticizes | Region |", "|---|---|---|---|---|---|---|"])
    for p in rows:
        qs = ", ".join(f"Q{q}" for q in p["questions"]) or "none"
        out.append(f"| {p['ref']} | [{p['title']}]({p['url']}) | {p['byline']} | {p['date']} | {qs} | {p['criticizes']} | {p['region']} |")
    out.append("")
table("Signed op-eds and essays taking up two or more questions (2025-2026)", sorted(op2, key=lambda p: (p["region"], p["ref"])))
table("Other signed op-eds and essays (one question, or outside 2025-2026)", [p for p in op if p not in op2])
table("Interviews and conversations", [p for p in pages if p["kind"] == "interview"])
table("News, features, unsigned pages, events and explainers", [p for p in pages if p["kind"] in ("news", "unsigned", "explainer", "event", "republished")])
out += ["## Duplicates and pages not read", "", "| Ref | Address | Note |", "|---|---|---|"]
for p in pages:
    if p["kind"] in ("duplicate", "not_read"):
        out.append(f"| {p['ref']} | {p['url']} | {p['byline']}{'; ' + p['title'] if p['title'] else ''} |")
out += ["", "## Read on earlier screens", "",
 "These outside-the-streams pages were already opened and tagged on the two earlier Dec 23 screens (tags-*.json):", ""]
out += ["| Ref | Title | Questions | Region |", "|---|---|---|---|"]
for e in d["earlier_tagged"]:
    t = tags[e["url"]]
    out.append(f"| {e['screen']} {e['ref']} | [{t['title']}]({e['url']}) | {', '.join(f'Q{q}' for q in t['questions']) or 'none'} | {region(e['url'])} |")
out.append("")
open(os.path.join(root, f"candidates/screen/OPED-SCREEN-{date}.md"), "w").write("\n".join(out).rstrip() + "\n")
print(len(pages), len(op), len(op2), len(q4))
