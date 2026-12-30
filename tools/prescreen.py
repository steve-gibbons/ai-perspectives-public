"""Pre-screen search hits for candidate sources, before any collection.

Stage 1 (deterministic, from the address alone):
  duplicate  - same work as an earlier hit (same canonical key)
  not_a_work - a store, library, summary, course, podcast-app, profile or
               catalog page, not something an author wrote about AI
  mirror     - a repost of a page found elsewhere (the original is what counts)
  index      - a tag, archive or listing page with no text of its own
  pointer    - a syllabus or reading list: a lead to other works, not a source
  coverage   - a news report about a letter, statement or talk: a lead to the
               primary document, which is screened instead
  outside_streams - a newspaper, magazine or news-site page: outside the four
               approved streams, listed with any tags read
  not_read   - (set by hand) the page refused or failed the fetch
  work       - everything else: screened in stage 2

Stage 2 (a person's or a model's reading of the title, abstract or first
page, recorded in candidates/screen/tags-<date>.json): which of Brin's
questions the author answers with claims of their own. Q1 what is happening,
Q2 where it is heading, Q3 proposals for least-bad outcomes, Q4 criticism of
others' appraisals or proposals. Q5 (originality) is judged by the comparison
itself, not answered by a source, so it is not tagged.

Then: zero-question works are dropped (the refined filter the author asked
for on Dec 23, 2026), and draft rule 2 (at least two of Q1 to Q4) is applied
to the rest. Works answering exactly one question are counted separately, so
the author can see whether rule 2 is too strict.

Usage: python3 tools/prescreen.py <repo_root> <date>
Writes candidates/screen/SCREEN-<date>.md. Deterministic.
"""
import json, os, re, sys
from urllib.parse import urlsplit

root, date = sys.argv[1], sys.argv[2]
sd = os.path.join(root, "candidates", "screen")
hits = json.load(open(os.path.join(sd, f"hits-{date}.json")))
tagp = os.path.join(sd, f"tags-{date}.json")
tags = json.load(open(tagp)) if os.path.exists(tagp) else {}

NOT_A_WORK = ("blinkist.com", "supersummary.com", "overdrive.com", "netgalley.", "audible.", "simonandschuster.",
              "pocketcasts.com", "podcasts.apple.com", "apple.co", "coursera.org", "linkedin.com", "slideshare.net",
              "oreilly.com", "livebook.manning.com", "dealroom.co",
              # added for the second Dec 23 screen: exam-prep summaries, a course lecture, profile and
              # home pages, a video-summary site
              "visionias.in", "uomustansiriyah.edu.iq", "aiweekly.co/whos-who", "videohighlight.com",
              "hai.stanford.edu/people", "melaniemitchell.me")
MIRROR = ("hopper.webdirections.org",
          # document-sharing copies, language-version reposts of English posts, list and feed reposts
          "academia.edu", "scribd.com", "positivepsychology.com/hi", "unite.ai/hi", "groups.google.com",
          "scribe.disroot.org", "hapticpaper.github.io", "wikidocs.net")
# Newspapers, magazines, news agencies and news sites. Their pages are outside the four approved streams
# (1 author blogs and sites, 2 labeled preprints, 3 host-published transcripts, 5 free book excerpts),
# whether the page is a report or a signed op-ed, so they are set aside here and listed with any tags
# read. Whether to approve signed op-eds as a stream is the author's decision, not the screen's.
NEWS_HOSTS = ("theprint.in", "business-standard.com", "theindiaforum.in", "yourstory.com", "philstar.com",
              "newindiasamachar.pib.gov.in", "outlookindia.com", "thebulletin.org", "upi.com", "news.cn",
              "paper.people.com.cn", "prabhatkhabar.com", "patrika.com", "dawn.com", "geo.tv",
              "skynewsarabia.com", "okaz.com.sa", "aljazeera.net", "ajnet.me", "investing.com", "majalla.com",
              "annahar.com", "sabq.org", "gate.ahram.org.eg", "alarabiya.net", "excelsior.com.mx",
              "legrandcontinent.eu", "geeknetic.es", "cambiocolombia.com", "vanguardia.com", "cronica.com.mx",
              "infobae.com", "eldiariodehoy.com", "elpais.com.co", "eldia.com.do", "mercado.com.ar",
              "laprensani.com", "tecmundo.com.br", "computerweekly.com", "itforum.com.br", "braziljournal.com",
              "cartacapital.com.br", "opovo.com.br", "diariodepernambuco.com.br", "forbes.com.br",
              "diariodopara.com.br", "jb.com.br", "exame.com", "diplomatique.org.br", "dinheirovivo.dn.pt",
              "hackernoon.com", "techcabal.com", "semafor.com", "allafrica.com", "newsday.co.zw",
              "fastcompany.com", "bostonglobe.com", "aol.com", "thenationalnews.com", "rollingstone.com",
              "techcrunch.com", "bloomberg.com", "startupfortune.com", "aiweekly.co", "singularityhub.com",
              "quantamagazine.org", "spectrum.ieee.org", "yalereview.org", "noemamag.com", "janataweekly.org",
              "harvarddesignmagazine.org", "nybooks.com", "forklog.com", "dig.watch", "bigthink.com",
              "issues.org", "news.mit.edu", "datacamp.com", "thenation.com",
              "revista.drclas.harvard.edu", "live-issues-asu.ws.asu.edu")
INDEX_RE = re.compile(r"/tag/|/page/\d+|/docs/.*/index$|/articles$|getcoai\.com|"
                      r"/archive$|/author/|/articles/authors/|/topic/|/cause/|\?page=\d+|/news\?page=")
POINTER_RE = re.compile(r"syllabus|_\d{3,4}-s\.pdf|PAPM-\d|/class/|foundations-legal-practice|reading-list|must-read|"
                        r"best-pieces|great-articles|ai-archive|10-books|/p/essays|curated-reading|curated-ai", re.I)
COVERAGE_HOSTS = ("abc7", "abc13", "6abc", "aljazeera.com", "nbcnewyork", "nbcchicago", "nbclosangeles",
                  "siliconangle.com", "fortune.com")

def canon(u):
    p = urlsplit(u)
    host = p.netloc.lower().removeprefix("www.")
    path = p.path.rstrip("/")
    m = re.search(r"(\d{4}\.\d{4,5})", path)
    if "arxiv.org" in host and m:
        return "arxiv:" + m.group(1)
    if host in ("aljazeera.com",):
        path = re.sub(r"^/(economy|news)/", "/", path)
    if re.search(r"/story/.+/(\d+)$", path):
        return "story:" + path.split("/")[-1]
    if "/economists-ai-economic-impact" in path:
        return "story:economists-ai-economic-impact"
    path = re.sub(r"^/(en|de)/", "/", path)
    if host == "rand.org":
        path = re.sub(r"^/content/rand", "", path).removesuffix(".html")
    if host == "80000hours.org" and p.query == "p=94288":
        return "80000hours.org/podcast/episodes/agi-timelines-in-2025"
    return host + path

def stage1(u, seen):
    host = urlsplit(u).netloc.lower()
    hp = host.removeprefix("www.") + urlsplit(u).path
    k = canon(u)
    if k in seen:
        return "duplicate", seen[k]
    if any(h in hp for h in NOT_A_WORK):
        return "not_a_work", None
    if any(h in hp for h in MIRROR):
        return "mirror", None
    if INDEX_RE.search(u):
        return "index", None
    if POINTER_RE.search(u):
        return "pointer", None
    if any(h in host for h in COVERAGE_HOSTS):
        return "coverage", None
    if any(host == h or host.endswith("." + h) for h in NEWS_HOSTS):
        return "outside_streams", None
    return "work", None

rows = []
seen = {}
for q in hits["queries"]:
    for h in q["hits"]:
        cls, dup_of = stage1(h["url"], seen)
        seen.setdefault(canon(h["url"]), f'{q["id"]}#{h["rank"]}')
        t = tags.get(h["url"], {})
        if cls == "work" and t.get("class_override"):
            cls = t["class_override"]
        rows.append(dict(q=q["id"], rank=h["rank"], url=h["url"], cls=cls, dup_of=dup_of, tag=t))

def qs(r):
    return [int(x) for x in r["tag"].get("questions", [])]

out = [f"# Search screen, {date}", "",
       "Status: proposed. A screen of search hits for candidate sources. Nothing here is collected or extracted. "
       "Picks would still be judged against the draft selection rules (SOURCE-SELECTION.proposed.md, unsigned) "
       "and the linked-voices register before any collection.", "",
       f"Run: {hits['run']}. Engine: {hits['engine']}. Generated by tools/prescreen.py from "
       f"candidates/screen/hits-{date}.json (the hits) and tags-{date}.json (which questions each work answers, "
       "read from its title, abstract or first page).", "",
       "## Counts by query", "",
       "| query | hits | duplicate | not a work | mirror | index | pointer | coverage | outside the streams | not read | works screened | answer none (dropped) | answer one | pass rule 2 (two or more) |",
       "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
tot = {}
for q in hits["queries"]:
    rs = [r for r in rows if r["q"] == q["id"]]
    c = {k: sum(1 for r in rs if r["cls"] == k) for k in ("duplicate", "not_a_work", "mirror", "index", "pointer", "coverage", "outside_streams", "not_read", "work")}
    works = [r for r in rs if r["cls"] == "work"]
    untagged = [r for r in works if "questions" not in r["tag"]]
    assert not untagged, [r["url"] for r in untagged]
    n0 = sum(1 for r in works if len(qs(r)) == 0)
    n1 = sum(1 for r in works if len(qs(r)) == 1)
    n2 = sum(1 for r in works if len(qs(r)) >= 2)
    vals = [len(rs), c["duplicate"], c["not_a_work"], c["mirror"], c["index"], c["pointer"], c["coverage"], c["outside_streams"], c["not_read"], c["work"], n0, n1, n2]
    for i, v in enumerate(vals):
        tot[i] = tot.get(i, 0) + v
    label = f"`{q['query']}`" + (" (seeded)" if q.get("seeded") else "")
    out.append(f"| {label} | " + " | ".join(str(v) for v in vals) + " |")
out.append("| **total** | " + " | ".join(f"**{tot[i]}**" for i in range(len(tot))) + " |")
out.extend(["", f"Of {tot[0]} hits, {tot[1] + tot[2] + tot[3] + tot[4]} were set aside from the address alone (duplicates, store and catalog pages, mirrors, index pages), "
            f"{tot[5]} are pointers (syllabi and reading lists), {tot[6]} are news reports about a letter, statement or talk, "
            f"{tot[7]} are newspaper, magazine or news-site pages outside the four approved streams "
            f"and {tot[8]} could not be read. "
            f"Of the {tot[9]} works read, the refined filter dropped {tot[10]} that answer none of the questions, {tot[11]} answer exactly one, "
            f"and {tot[12]} pass draft rule 2."])
seeded = [q for q in hits["queries"] if q.get("seeded")]
if seeded:
    out.extend(["", "Seeded queries: " + "; ".join(f"`{q['query']}`" for q in seeded) + f". {seeded[0]['seeded']}."])
notes = [q for q in hits["queries"] if q.get("note")]
if notes:
    out.extend([""] + [f"- `{q['query']}`: {q['note']}." for q in notes])

def table(title, sel, note=""):
    out.extend(["", f"## {title}", ""])
    if note:
        out.extend([note, ""])
    rs = [r for r in rows if sel(r)]
    if not rs:
        out.append("None.")
        return
    out.extend(["| hit | work | Q | in the corpus or register | note |", "|---|---|---|---|---|"])
    for r in rs:
        t = r["tag"]
        out.append(f"| {r['q']}#{r['rank']} | [{t.get('title', r['url'])}]({r['url']}) | {','.join(map(str, qs(r))) or '-'} | "
                   f"{t.get('linked', '')} | {t.get('note', '')} |")

table("Pass draft rule 2 (two or more questions)", lambda r: r["cls"] == "work" and len(qs(r)) >= 2,
      "Candidates only. Each still needs the other draft rules checked (free full text, attributable and dated, in the window, one edition) and a group placement.")
table("Answer exactly one question", lambda r: r["cls"] == "work" and len(qs(r)) == 1,
      "These fail draft rule 2 as drafted. They are listed so the author can judge whether the rule is too strict.")
table("Answer none (dropped by the refined filter)", lambda r: r["cls"] == "work" and len(qs(r)) == 0)
table("Coverage: leads to a primary document", lambda r: r["cls"] == "coverage",
      "News reports about a letter, statement or talk. The report is not a source; what it describes would be screened on its own text.")
table("Not read", lambda r: r["cls"] == "not_read",
      "The page refused or failed the fetch. It was not retried by another route (no caches, mirrors or archives).")
table("Outside the approved streams: newspapers, magazines and news sites", lambda r: r["cls"] == "outside_streams",
      "Set aside from the address. Where a page was read before this class existed, its tags are shown; they decide nothing until "
      "the author approves signed op-eds or magazine pieces as a stream.")
table("Pointers: syllabi and reading lists", lambda r: r["cls"] == "pointer",
      "Leads to other works, not sources. Expanding them is a separate step.")
out.extend(["", "## Set aside from the address alone", "",
            "| hit | class | address |", "|---|---|---|"])
for r in rows:
    if r["cls"] in ("duplicate", "not_a_work", "mirror", "index"):
        extra = f" (same as {r['dup_of']})" if r["dup_of"] else (f" ({r['tag']['note']})" if r["tag"].get("note") else "")
        out.append(f"| {r['q']}#{r['rank']} | {r['cls'].replace('_', ' ')}{extra} | {r['url']} |")
open(os.path.join(sd, f"SCREEN-{date}.md"), "w").write("\n".join(out) + "\n")
print("works:", sum(1 for r in rows if r["cls"] == "work"), "totals:", tot)
