"""Export the pilot's data as LORE objects, for LORE's validator.

The pilot keeps its working data as JSON (one file per group); LORE's validator
checks one object per file. This writes a throwaway folder, .lore-build/
(gitignored), with one file per object:

- each source        -> object-ref (OBJECT_REF != OBJECT: the URL points to a
                        page that can change; date read and text status kept)
- each claim         -> assertion, status 'derived' if it passed the quote gate
                        (inputs named, evidence linked) or 'quarantined'
- each quote/span check -> assertion/evidence, status 'evidence-only', with the
                        checker's verdict in 'match'
- each meaning cluster -> relationship ('asserts the same as'), status 'derived'
- the decision records, transformation records and REPORT.md frontmatter

Then run:  python3 lore/TOOLS/lore_validate.py --dir . --path .lore-build
Usage: python3 tools/lore_export.py <repo_root>
"""
import glob, json, os, re, shutil, sys
root = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else ".")
out = os.path.join(root, ".lore-build")
shutil.rmtree(out, ignore_errors=True)
for sub in ("sources", "assertions", "evidence", "relationships", "records"): os.makedirs(os.path.join(out, sub))
def put(sub, name, obj): json.dump(obj, open(os.path.join(out, sub, name + ".json"), "w"), indent=1, ensure_ascii=False)
status = json.load(open(os.path.join(root, "provenance", "claim_status.json")))
checks = []
bq = os.path.join(root, "provenance", "browser_quote_check.json")
for r in json.load(open(bq)): checks.append(("browser-quote", "provenance/browser_quote_check.json", "browser text filter on the live page (quote as extracted)", r.get("probe") or r.get("span") or "", None, r))
for f in sorted(glob.glob(os.path.join(root, "provenance", "spans*.json"))):
    for r in json.load(open(f)): checks.append(("span", os.path.relpath(f, root), "supporting passage found by reading the page, confirmed with the browser text filter", r.get("span") or "", r.get("url"), r))
ev_for = {}
for kind, path, method, text, url, r in checks:
    eid = f"EVID-{r['cid']}-{kind}"
    ev_for.setdefault(r["cid"], []).append((eid, r["match"]))
    put("evidence", eid, {"id": eid, "type": "assertion", "subkind": "evidence", "status": "evidence-only",
                          "claim": text or "(no passage)", "supports": [f"ASSERT-{r['cid']}"], "match": r["match"],
                          "source": url or "", "method": method, "collected": "2026-12-19", "recorded_in": path,
                          "note": r.get("note", "")})
for f in sorted(glob.glob(os.path.join(root, "extractions", "*.json"))):
    rel = os.path.relpath(f, root)
    for s in json.load(open(f)):
        put("sources", f"SRC-{s['id']}", {"id": f"SRC-{s['id']}", "type": "object-ref", "status": "candidate",
            "target_id": s["url"], "author": s.get("author"), "title": s.get("title"), "date": s.get("date"),
            "read_status": s.get("text_status"), "note": "Reference to a live page, not the page itself; see INTAKE/raw/sources for snapshots."})
        for c in s.get("claims", []):
            cid = c["cid"]; st = status.get(cid, {"status": "quarantined", "gate": "set_aside", "evidence": "not gated (speculative stream)"})
            obj = {"id": f"ASSERT-{cid}", "type": "assertion", "status": st["status"], "claim": c["claim"],
                   "question": f"Q{c['q']}", "source": f"SRC-{s['id']}", "attributed_to": s.get("author"),
                   "gate": st.get("gate"), "gate_evidence": st.get("evidence"),
                   "evidence": [e for e, m in ev_for.get(cid, []) if m in ("verbatim", "matched")]}
            if st["status"] == "derived":
                obj["inputs"] = [f"{rel}#{cid}", s["url"]] + obj["evidence"]
                obj["transformation"] = "records/TR-EXTRACTION-001.yaml then records/TR-QUOTE-GATE-001.yaml"
            put("assertions", f"ASSERT-{cid}", obj)
for k in json.load(open(os.path.join(root, "results", "clusters.json"))):
    put("relationships", f"REL-{k['cluster_id']}", {"id": f"REL-{k['cluster_id']}", "type": "relationship", "status": "derived",
        "subject": [f"ASSERT-{m}" for m in k["members"]], "predicate": "asserts-the-same-as", "object": k["label"],
        "inputs": ["results/clusters.json#" + k["cluster_id"]], "transformation": "records/TR-RECLUSTER-ONEPASS-001.yaml" if k.get("method") == "one-pass" else "records/TR-CLUSTERING-001.yaml"})
def frontmatter(path):
    t = open(path, encoding="utf-8").read()
    m = re.match(r"---\n(.*?)\n---\n", t, re.S)
    return m.group(1) if m else None
n = 0
for p in sorted(glob.glob(os.path.join(root, "DECISION-*.md"))) + [os.path.join(root, "REPORT.md")]:
    fm = frontmatter(p)
    if fm: open(os.path.join(out, "records", os.path.basename(p)[:-3] + ".yaml"), "w").write(fm + "\n"); n += 1
for p in sorted(glob.glob(os.path.join(root, "records", "*.yaml"))):
    shutil.copy(p, os.path.join(out, "records", os.path.basename(p))); n += 1
counts = {d: len(os.listdir(os.path.join(out, d))) for d in os.listdir(out)}
print("exported:", counts)
