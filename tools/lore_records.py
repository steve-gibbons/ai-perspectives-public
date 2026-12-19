"""Write LORE transformation records (one per pipeline stage) and CORPUS-MANIFEST.yaml.

LORE invariant 4 / validator Check 8: every derived or generated artifact names
its inputs (path + SHA-256) and the transformation. This repo records that per
pipeline stage, not per claim. Rerun after any stage changes; the hashes then
show exactly which inputs and outputs moved.

Usage: python3 tools/lore_records.py <repo_root>
Writes records/TR-*.yaml and CORPUS-MANIFEST.yaml. --check exits 1 if anything
would change (for a pre-commit hook).
"""
import glob, hashlib, os, sys
root = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith("--") else ".")
def sha(p): return hashlib.sha256(open(os.path.join(root, p), "rb").read()).hexdigest()
def files(*pats):
    out = []
    for pat in pats: out += sorted(os.path.relpath(f, root) for f in glob.glob(os.path.join(root, pat)) if os.path.isfile(f))
    return out
STAGES = [
 ("TR-EXTRACTION-001", "Claim extraction from the source pages", "generated",
  ["prompts/00-extractor-brief.md", "prompts/01-extractor-slices.md", "prompts/30-speculative-extractor-brief.md", "sources.csv"],
  ["extractions/*.json"],
  "AI extractors (Claude subagents), one per source group, read each source page (URL in sources.csv) and recorded each author's claims on Q1-Q4 with quotes, hedges, predictions and evidence. Source pages are read live and were not hashed at the time; snapshots go to INTAKE/raw/sources when taken."),
 ("TR-ROLES-001", "Role workers over the extracted claims", "generated",
  ["extractions/*.json", "prompts/10-role-shared-rules.md", "prompts/20-roles.md"],
  ["results/disagreements.md", "results/assumptions.md", "results/history.md", "results/research_vs_commentary.md", "results/speculative_comparison.md", "results/book_candidates.*", "results/predictions.json"],
  "Rebuilt Dec 19 over quote-checked claims only (AI role workers rerun on the gated corpus; tools/mark_set_aside.py guards against unchecked citations; tools/prediction_rules_md.py lists only checked predictions). Quick-search outcome notes in predictions.json were replaced with 'pending formal check'. AI role workers (Claude subagents) with one job each: disagreement mapper and prediction tracker, assumption challenger, historical-parallels finder, research-versus-commentary checker, speculative comparer, book-list builder."),
 ("TR-CLUSTERING-001", "Grouping claims by meaning", "generated",
  ["extractions/[A-E].json", "prompts/20-roles.md", "tools/build.py", "tools/multi.py", "tools/validate.py"],
  ["results/clusters.json"],
  "AI claim clusterer grouped claims asserting the same thing; tools/build.py, multi.py and validate.py assembled and checked the clusters."),
 ("TR-QUOTE-GATE-001", "Quote before counting", "derived",
  ["extractions/*.json", "provenance/browser_quote_check.json", "provenance/spans*.json", "tools/check_quotes.py"],
  ["provenance/claim_status.json", "provenance/SUMMARY.md"],
  "python3 tools/check_quotes.py . (deterministic). A claim is derived and counted only with a quote or span matched on the page; otherwise quarantined and set aside."),
 ("TR-SINGLE-SOURCE-001", "Single-source and shared claim counts", "derived",
  ["extractions/[A-E].json", "results/clusters.json", "provenance/claim_status.json", "tools/single_source.py"],
  ["results/single_source_claims.md", "results/single_source_by_source.md", "results/shared_claims.md"],
  "python3 tools/single_source.py . (deterministic): counts authors per cluster over counted claims only."),
 ("TR-PREDICTION-RULES-001", "Prediction resolution rules", "generated",
  ["results/predictions.json", "extractions/*.json"],
  ["results/prediction_rules.json", "results/PREDICTION_RULES.md", "tools/prediction_rules_md.py"],
  "An AI worker (Claude subagent) wrote a resolution rule per prediction: measure, threshold, deadline (end of window), resolution source; vague ones marked not checkable. No outcome was judged."),
 ("TR-OTHER-AI-PACKS-001", "Copy-paste packs for other AI tools", "derived",
  ["extractions/*.json", "provenance/claim_status.json", "provenance/spans*.json", "tools/make_other_ai_packs.py"],
  ["crosscheck/batches/extract-*.md", "crosscheck/batches/gems-*.md"],
  "python3 tools/make_other_ai_packs.py . (deterministic)."),
 ("TR-REPORT-001", "Write-up", "generated",
  ["results/*.md", "results/*.json", "provenance/SUMMARY.md", "sources.md"],
  ["REPORT.md", "results/REPORT_CHANGES_*.md"],
  "Rebuilt Dec 19 from the quote-checked write-ups. Written by Claude from the results files; status candidate until the author accepts it."),
]
def q(s): return '"' + s.replace('"', "'") + '"'
written = {}
for tid, title, status, ins, outs, how in STAGES:
    lines = [f"id: {tid}", "type: transformation-record", f"status: {status}", f"title: {q(title)}",
             f"transformation: {q(how)}", "inputs:"] + [f"  - {q(p + ' sha256:' + sha(p))}" for p in files(*ins)] + \
            ["outputs:"] + [f"  - {q(p + ' sha256:' + sha(p))}" for p in files(*outs)] + \
            ["provenance:", "  created_by: agent", "  generator: tools/lore_records.py"]
    written[f"records/{tid}.yaml"] = "\n".join(lines) + "\n"
schemas = files("SCHEMAS/*.json")
decisions = files("DECISION-*.md")
capabilities = files("records/CAPABILITY-*.yaml")
man = ["# GENERATED by tools/lore_records.py - do not hand-edit.", "corpus: ai-perspectives", "version: 0.1.0", "status: candidate",
       'description: "Pilot of David Brin\'s proposal: AI-assisted comparison of public writing about AI. LORE deployment; core carried by the lore/ submodule."',
       'lore_core: "lore/ submodule, steve-gibbons/lore-draft"', "schemas:"] + [f"  - {s}" for s in schemas] + \
      ["registries:", "  - REGISTRIES/artifact-statuses.yaml", "  - REGISTRIES/trusted-signers.txt", "records:"] + \
      [f"  - {r}" for r in sorted(written)] + ["capabilities:"] + [f"  - {c}" for c in capabilities] + ["decisions:"] + [f"  - {d}" for d in decisions]
written["CORPUS-MANIFEST.yaml"] = "\n".join(man) + "\n"
changed = [p for p, t in written.items() if not os.path.exists(os.path.join(root, p)) or open(os.path.join(root, p)).read() != t]
if "--check" in sys.argv:
    print("stale:", *changed) if changed else print("records up to date"); sys.exit(1 if changed else 0)
os.makedirs(os.path.join(root, "records"), exist_ok=True)
for p in changed: open(os.path.join(root, p), "w").write(written[p])
print(f"wrote {len(changed)} of {len(written)} files")
