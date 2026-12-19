"""Save full-text snapshots of every source, for quote checking.

Run on a machine with ordinary internet access (the pilot's cloud environment
could not download these pages directly):
    python3 tools/snapshot_sources.py .
LORE intake: the raw bytes land in INTAKE/raw/sources/<id>.<ext> and are never
changed afterwards (an existing raw file is skipped, not overwritten). The
plain-text version, which check_quotes.py reads, is derived and goes to
INTAKE/normalized/sources/<id>.txt, with INTAKE/normalized/sources/MANIFEST.csv
(id, url, date fetched, sha256 of the raw bytes, result).
After running, review the new files and freeze them:
    python3 tools/freeze_raw.py .
which records every raw file's SHA-256 in INTAKE/RAW-MANIFEST.sha256 (LORE
validator Check 6). Freezing is an intake act for the author to review.
PDFs are converted with `pdftotext` if it is installed; otherwise only the raw
PDF is saved and check_quotes.py reports those sources as not yet snapshotted.
"""
import csv, datetime, glob, hashlib, html.parser, json, os, subprocess, sys, urllib.request

root = sys.argv[1] if len(sys.argv) > 1 else "."
raw_dir = os.path.join(root, "INTAKE", "raw", "sources"); os.makedirs(raw_dir, exist_ok=True)
out = os.path.join(root, "INTAKE", "normalized", "sources"); os.makedirs(out, exist_ok=True)

class Text(html.parser.HTMLParser):
    SKIP = {"script", "style", "noscript", "nav", "header", "footer"}
    def __init__(self): super().__init__(); self.parts = []; self.skip = 0
    def handle_starttag(self, t, a):
        if t in self.SKIP: self.skip += 1
        if t in ("p", "br", "li", "h1", "h2", "h3", "h4", "div", "tr"): self.parts.append("\n")
    def handle_endtag(self, t):
        if t in self.SKIP and self.skip: self.skip -= 1
    def handle_data(self, d):
        if not self.skip: self.parts.append(d)

rows = []
for f in sorted(glob.glob(os.path.join(root, "extractions", "[A-F].json"))) + sorted(glob.glob(os.path.join(root, "extractions", "S*.json"))):
    for s in json.load(open(f)):
        sid, url = s["id"], s["url"]
        if glob.glob(os.path.join(raw_dir, sid + ".*")):
            print(sid, "raw snapshot already landed; skipped (raw intake is never overwritten)"); continue
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "ai-perspectives-snapshot/0.1"})
            raw = urllib.request.urlopen(req, timeout=60).read()
        except Exception as e:
            print(sid, "FAILED", e); rows.append([sid, url, "", "", f"failed: {e}"]); continue
        is_pdf = raw[:4] == b"%PDF"
        ext = "pdf" if is_pdf else "html"
        open(os.path.join(raw_dir, f"{sid}.{ext}"), "wb").write(raw)
        text = ""
        if is_pdf:
            try:
                text = subprocess.run(["pdftotext", "-layout", os.path.join(raw_dir, f"{sid}.pdf"), "-"], capture_output=True, text=True, check=True).stdout
            except Exception:
                text = ""
        else:
            p = Text(); p.feed(raw.decode("utf-8", "replace")); text = "".join(p.parts)
        if text:
            open(os.path.join(out, f"{sid}.txt"), "w").write(text)
        rows.append([sid, url, datetime.date.today().isoformat(), hashlib.sha256(raw).hexdigest(), "ok" if text else "raw only (no text)"])
        print(sid, rows[-1][-1])
mp = os.path.join(out, "MANIFEST.csv")
new = not os.path.exists(mp)
with open(mp, "a", newline="") as fh:
    w = csv.writer(fh)
    if new: w.writerow(["id", "url", "fetched", "sha256_raw", "result"])
    w.writerows(rows)
