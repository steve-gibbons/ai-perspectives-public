"""Land a saved copy of a set-aside PDF (job board Pack R) in the private intake.

  python3 tools/land_retrieval.py <repo_root> <source id> <path to the saved file>

The file's SHA-256 must be an agreed hash in crosscheck/RETRIEVALS.csv: reported by two
different people, or by the author. The raw bytes go to INTAKE/raw/sources/<id>.pdf
(never overwritten), the text from `pdftotext -layout` to INTAKE/normalized/sources/<id>.txt,
and a row to INTAKE/normalized/sources/MANIFEST.csv. Then, as with any intake:
  python3 tools/freeze_raw.py .      (records the new raw file's hash)
  python3 tools/check_quotes.py .    (each claim counts only if its passage is in the text)
Both copies stay in the private repository; tools/make_public_export.py withholds them.
"""
import csv, datetime, hashlib, os, shutil, subprocess, sys
root, sid, path = os.path.abspath(sys.argv[1]), sys.argv[2], sys.argv[3]
AUTHOR = {"steve"}
data = open(path, "rb").read()
if data[:4] != b"%PDF":
    sys.exit(f"{path} is not a PDF")
h = hashlib.sha256(data).hexdigest()
who = {r["who"].strip().lower() for r in csv.DictReader(open(os.path.join(root, "crosscheck", "RETRIEVALS.csv"), encoding="utf-8"))
       if r["id"] == sid and r["sha256"].strip().lower() == h}
if not (len(who) >= 2 or who & AUTHOR):
    sys.exit(f"SHA-256 {h[:16]}... is not agreed for {sid} in crosscheck/RETRIEVALS.csv (reported by: {', '.join(sorted(who)) or 'nobody'})")
raw = os.path.join(root, "INTAKE", "raw", "sources", f"{sid}.pdf")
if os.path.exists(raw):
    sys.exit(f"{os.path.relpath(raw, root)} already landed; raw intake is never overwritten")
conv = subprocess.run(["pdftotext", "-layout", path, "-"], capture_output=True, text=True)
if conv.returncode != 0:
    sys.exit(f"pdftotext could not read {path}; nothing landed: {conv.stderr.strip()[:200]}")
txt = conv.stdout
shutil.copyfile(path, raw)
out = os.path.join(root, "INTAKE", "normalized", "sources"); os.makedirs(out, exist_ok=True)
open(os.path.join(out, f"{sid}.txt"), "w", encoding="utf-8").write(txt)
url = next(s["url"] for s in csv.DictReader(open(os.path.join(root, "sources.csv"), encoding="utf-8")) if s["id"] == sid)
mp = os.path.join(out, "MANIFEST.csv"); new = not os.path.exists(mp)
with open(mp, "a", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    if new: w.writerow(["id", "url", "fetched", "sha256_raw", "result"])
    w.writerow([sid, url, datetime.date.today().isoformat(), h, "ok" if txt.strip() else "raw only (no text)"])
print(f"landed {sid}: {len(data)} bytes, sha256 {h[:16]}..., {len(txt.split())} words of text; agreed by {', '.join(sorted(who))}")
