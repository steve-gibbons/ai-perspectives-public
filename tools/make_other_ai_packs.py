"""Build the copy-paste packs for other AI tools (Phase 1, step 4).

Pack D, independent extraction: one prompt per people-check source.
Pack E, missed gems: one batch per source, listing every claim the gate set
aside (provenance/claim_status.json gate 'set_aside').

Usage: python3 tools/make_other_ai_packs.py <repo_root>
Writes crosscheck/batches/extract-<ID>.md and crosscheck/batches/gems-<ID>.md.
"""
import glob, json, os, sys
root = sys.argv[1] if len(sys.argv) > 1 else "."
src, claims = {}, {}
for f in sorted(glob.glob(os.path.join(root, "extractions", "[A-F].json"))):
    for s in json.load(open(f)):
        src[s["id"]] = s
        for c in s["claims"]: claims[c["cid"]] = c
span_url = {}
for f in glob.glob(os.path.join(root, "provenance", "spans*.json")):
    for r in json.load(open(f)):
        if r.get("url"): span_url[r["cid"]] = r["url"]
status = json.load(open(os.path.join(root, "provenance", "claim_status.json")))
out = os.path.join(root, "crosscheck", "batches")
for f in glob.glob(os.path.join(out, "extract-*.md")) + glob.glob(os.path.join(out, "gems-*.md")): os.remove(f)

EXTRACT = """Open this page and read the whole piece: {url}
({author}, "{title}", {date})

List the author's own assertions that answer each question below. Skip views the author only reports from others without endorsing them.
Q1 What's happening now
Q2 Where it's heading (forecasts)
Q3 What should be done (proposals)
Q4 Criticism of other people's views or proposals
Q5 The single most original idea in the piece, in your judgment (one line only)

For each assertion, copy the author's exact words from the page: one or two sentences, word for word, no paraphrase and no added words inside the quote. Up to 8 assertions per question. If a question isn't answered, write "Qn | none".
If you cannot open the page, reply only CAN'T OPEN. Do not work from memory or from summaries elsewhere.

Reply only with lines in this format, starting with the source ID on its own line:
{sid}
Q1 | exact words from the page
Q1 | exact words from the page
Q2 | exact words from the page
"""
for sid in ["A3", "B3", "C2", "D4", "E6"]:
    s = src[sid]
    open(os.path.join(out, f"extract-{sid}.md"), "w").write(EXTRACT.format(url=s["url"], author=s["author"], title=s["title"], date=s["date"], sid=sid))

GEMS = """Below are claims an AI attributed to one source, which could not yet be backed by a passage from the page. Open the source and look for each one.
Source: {url}
({author}, "{title}", {date})

For each claim, reply with one line in this format:
ID | FOUND or NOT FOUND or CAN'T OPEN | the author's exact words from the page that make the claim (one or two sentences, word for word, at most 40 words) | RESTORE yes or no | reason in 15 words or fewer

FOUND means the author makes this claim in their own voice. NOT FOUND means you looked and it is not there, or the page says something different (say what in the reason). RESTORE yes means the claim would add something real to a comparison of writing about AI. Do not guess and do not quote from memory: use CAN'T OPEN if you cannot read the page. Answer every ID.

{items}
"""
n = 0
for sid in sorted(src, key=lambda x: (x[0], int(x[1:]))):
    q = [cid for cid, v in status.items() if v["source"] == sid and v["gate"] == "set_aside"]
    if not q: continue
    q.sort(key=lambda c: int(c.split("-")[1]))
    s = src[sid]
    urls = {span_url[c] for c in q if c in span_url}
    url = urls.pop() if len(urls) == 1 else s["url"]
    items = "\n".join(f"{cid} (Q{claims[cid]['q']}): {claims[cid]['claim']}" for cid in q)
    open(os.path.join(out, f"gems-{sid}.md"), "w").write(GEMS.format(url=url, author=s["author"], title=s["title"], date=s["date"], items=items))
    n += 1
print("extract packs: 5; gem batches:", n)
