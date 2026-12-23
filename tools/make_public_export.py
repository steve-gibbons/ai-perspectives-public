"""Build the curated public export of this repo (one governed transformation).

Modeled on LORE's own public export (lore/PROVENANCE.md, TR-PUBLIC-EXPORT-001):
the private working repo keeps its full history; the public release is a single
commit made from one source commit by this script, with what was withheld and
what was genericized recorded in PROVENANCE.md.

Withheld: the raw outside AI reviews (INTAKE/raw/outside-reviews/*), because
vendors' terms on publishing outputs differ; their SHA-256 hashes are kept in
PROVENANCE.md so their unchanged existence can be checked by anyone with access.
Genericized: working-folder paths, app message IDs, and internal tool names.

Usage: python3 tools/make_public_export.py <repo_root> <out_dir>
"""
import datetime, hashlib, os, re, shutil, subprocess, sys
root, out = os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2])
if os.path.exists(out) and os.listdir(out): sys.exit(f"{out} is not empty")
os.makedirs(out, exist_ok=True)
git = lambda *a: subprocess.run(["git", "-C", root, *a], capture_output=True, text=True, check=True).stdout
commit = git("rev-parse", "HEAD").strip()
tracked = [f for f in git("ls-files").splitlines() if f != "lore"]
WITHHELD_DIR = "INTAKE/raw/outside-reviews/"
# Saved copies of sources (full PDFs and their text) stay private too; the quote-check results
# they produce are kept in provenance/snapshot_results.json, so the public copy reproduces the gate.
COPIES = ("INTAKE/raw/sources/", "INTAKE/raw/retrieved/", "INTAKE/normalized/sources/")
withheld = [f for f in tracked if (f.startswith(WITHHELD_DIR) and not f.endswith("README.md"))
            or (f.startswith(COPIES) and not f.endswith(("README.md", "MANIFEST.csv")))]
# Patterns are assembled from pieces so this file passes through its own replacements unchanged.
WORK = "/mnt/" + "project-files/brin-pilot/"
MSG = "c" + "msg_"
TOOL = "mcp__" + "hearth" + "bot__"
REPL = [
    (re.compile(re.escape(WORK)), ""),
    (re.compile(r",\s*" + MSG + r"[A-Za-z0-9]+"), ""),
    (re.compile(r"\s*\(" + MSG + r"[A-Za-z0-9]+\)"), ""),
    (re.compile(r"Do not call any " + TOOL + r" tool\."), "Do not use the app's messaging tools."),
    (re.compile(r"\b" + MSG + r"[A-Za-z0-9]+"), "(message in the author's chat)"),
]
changed = []
for f in tracked:
    if f in withheld: continue
    src, dst = os.path.join(root, f), os.path.join(out, f)
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    if os.path.islink(src):
        os.symlink(os.readlink(src), dst); continue
    data = open(src, "rb").read()
    try:
        t = data.decode("utf-8")
        t2 = t
        for rx, rep in REPL: t2 = rx.sub(rep, t2)
        if t2 != t: changed.append(f)
        open(dst, "w", encoding="utf-8").write(t2)
    except UnicodeDecodeError:
        open(dst, "wb").write(data)
    shutil.copymode(src, dst)
os.makedirs(os.path.join(out, WITHHELD_DIR), exist_ok=True)
open(os.path.join(out, WITHHELD_DIR, "README.md"), "w").write(
    "The outside AI reviews of the plan are withheld from the public release (vendors' terms on publishing outputs differ). "
    "Their SHA-256 hashes are listed in PROVENANCE.md; the collated points are in review/GROUP-EVAL-INPUT.md.\n")
man_src = os.path.join(root, "INTAKE", "RAW-MANIFEST.sha256")
lines = open(man_src).read().splitlines()
HELD = ("outside-reviews/", "sources/", "retrieved/")
held = lambda l: l.split("  ", 1)[-1].startswith(HELD) and not l.endswith("README.md")
kept = [l for l in lines if not held(l)]
gone = [l for l in lines if held(l)]
open(os.path.join(out, "INTAKE", "RAW-MANIFEST.sha256"), "w").write("\n".join(kept) + "\n")
today = datetime.date.today().isoformat()
prov = [
    "# Provenance: this is a curated public release", "",
    "This repository is a curated public export of a private working repository, made by one governed transformation (`tools/make_public_export.py`), with clean single-commit history. The private working history is not included.", "",
    "| Field | Value |", "|---|---|",
    "| Transformation | TR-PUBLIC-EXPORT-001 |", f"| Source commit (private) | `{commit}` |", f"| Exported | {today} |",
    "| Custody | the private working repository (not publicly resolvable) |", "",
    "## Withheld", "",
    "The raw outside AI reviews of the plan, because vendors' terms on publishing outputs differ. The collated points are in review/GROUP-EVAL-INPUT.md. Also any saved full copies of sources (INTAKE/raw/sources/, INTAKE/raw/retrieved/ and their text in INTAKE/normalized/sources/), because the publishers hold the rights; the quote-check results they produced are in provenance/snapshot_results.json. Hashes, for verification by anyone with access to the private repository:", "",
    "| SHA-256 | File |", "|---|---|"] + [f"| `{l.split('  ',1)[0]}` | {l.split('  ',1)[1]} |" for l in gone if not l.startswith("#")] + [
    "", "## Genericized", "",
    "Working-folder paths were made repo-relative, app message IDs were removed from decision records (the author's words and dates are kept), and an internal tool name in the worker prompts was replaced with a description. Files changed this way:", ""] + [f"- {f}" for f in changed] + [
    "", "The transformation records in records/ were regenerated after these changes, so their hashes describe this release."]
open(os.path.join(out, "PROVENANCE.md"), "w").write("\n".join(prov) + "\n")
open(os.path.join(out, ".gitmodules"), "w").write(open(os.path.join(root, ".gitmodules")).read())
sub = git("ls-tree", "HEAD", "lore").split()[2]
open(os.path.join(out, ".lore-submodule-commit"), "w").write(sub + "\n")
print(f"exported {len(tracked) - len(withheld)} files from {commit[:7]}; withheld {len(withheld)}; genericized {len(changed)}; lore submodule at {sub[:7]}")
