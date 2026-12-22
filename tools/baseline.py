"""Freeze, or compare against, the labeled Phase 1 baseline.

The baseline is a fixed point that later runs (other model families, human
checks, Phase 2 sources) compare against. It records every headline count
from results/STATUS.json and the SHA-256 of the data files those counts come
from. It does not freeze the prose (REPORT.md and the write-ups can improve
without moving the baseline).

  python3 tools/baseline.py . --freeze LABEL   write baseline/<LABEL>.json (refuses to overwrite)
  python3 tools/baseline.py . --compare LABEL  print what moved since the baseline

The git tag of the same name is the author's to make.
"""
import datetime, glob, hashlib, json, os, sys

args = [a for a in sys.argv[1:]]
root = os.path.abspath(args[0] if args and not args[0].startswith("--") else ".")
DATA = ["sources.csv", "extractions/*.json", "results/clusters.json", "provenance/claim_status.json",
        "provenance/spans*.json", "provenance/browser_quote_check.json", "results/predictions.json",
        "results/prediction_rules.json", "human_check/support_sample.json", "crosscheck/recluster/key.json",
        "INTAKE/RAW-MANIFEST.sha256"]


def files():
    out = []
    for pat in DATA:
        out += sorted(os.path.relpath(f, root) for f in glob.glob(os.path.join(root, pat)) if os.path.isfile(f))
    return out


def sha(p):
    return hashlib.sha256(open(os.path.join(root, p), "rb").read()).hexdigest()


def label():
    i = args.index(mode)
    if i + 1 >= len(args):
        sys.exit("give a label, for example phase1-baseline-2026-12-22")
    return args[i + 1]


mode = "--freeze" if "--freeze" in args else ("--compare" if "--compare" in args else None)
if not mode:
    sys.exit(__doc__)
name = label()
path = os.path.join(root, "baseline", name + ".json")
status = json.load(open(os.path.join(root, "results", "STATUS.json"), encoding="utf-8"))
if mode == "--freeze":
    if os.path.exists(path):
        sys.exit(f"{path} exists; a baseline is never overwritten")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    rec = {"label": name, "frozen_on": datetime.date.today().isoformat(), "status": "generated",
           "note": "Phase 1 baseline: counts and data-file hashes as of this date. Prose is not frozen.",
           "counts": status, "files": {p: sha(p) for p in files()}}
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(rec, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print(f"froze {name}: {len(rec['files'])} files, {len(status)} counts")
else:
    base = json.load(open(path, encoding="utf-8"))
    moved = [(k, base["counts"].get(k), v) for k, v in status.items() if base["counts"].get(k) != v]
    now = {p: sha(p) for p in files()}
    changed = [p for p in now if p in base["files"] and base["files"][p] != now[p]]
    added = [p for p in now if p not in base["files"]]
    gone = [p for p in base["files"] if p not in now]
    print(f"Compared with {name} (frozen {base['frozen_on']}).")
    print("Counts moved:" if moved else "Counts: none moved.")
    for k, a, b in moved:
        print(f"  {k}: {a} -> {b}")
    for title, lst in (("Data files changed", changed), ("Data files added", added), ("Data files removed", gone)):
        if lst:
            print(title + ":", ", ".join(lst))
    if not (moved or changed or added or gone):
        print("Nothing moved.")
