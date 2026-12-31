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
 ("TR-SUPPORT-SAMPLE-001", "Sample for the human support check", "derived",
  ["extractions/*.json", "tools/make_support_sample.py"],
  ["human_check/support_sample.json", "human_check/SUPPORT_SAMPLE.md"],
  "python3 tools/make_support_sample.py . --redraw (deterministic): stratified by group and evidence kind, at most 2 claims per source, ordered by SHA-256 of a fixed seed plus claim id. Frozen: drawn Dec 22, 2026 from the gate status at commit 593b3b4 (453 counted claims), before the International AI Safety Report's 15 claims passed. Not redrawn when the gate changes, because people may already be coding it; the tool refuses to overwrite without --redraw."),
 ("TR-SUPPORT-CHECK-001", "Three verification states per claim", "derived",
  ["provenance/claim_status.json", "human_check/support_sample.json", "INTAKE/raw/human-coding/support/*.txt", "tools/score_support_check.py"],
  ["provenance/verification_states.json", "human_check/SUPPORT_RESULTS.md"],
  "python3 tools/score_support_check.py . (deterministic): exists from the quote gate; supports and fidelity only from people's Part A coding, unchecked otherwise, disputed when coders disagree."),
 ("TR-RECLUSTER-PACK-001", "Pack F: blind re-clustering batches", "derived",
  ["provenance/claim_status.json", "extractions/[A-E].json", "tools/make_recluster_pack.py"],
  ["crosscheck/recluster/recluster-*.md", "crosscheck/recluster/key.json"],
  "python3 tools/make_recluster_pack.py . (deterministic): counted commentator claims per question under neutral ids in a seeded shuffled order; fine and broad prompts."),
 ("TR-RECLUSTER-COMPARE-001", "Re-clustering comparison and single-source range", "derived",
  ["INTAKE/raw/other-ai/clusters/*.txt", "crosscheck/recluster/key.json", "results/clusters.json", "provenance/claim_status.json", "extractions/[A-E].json", "tools/compare_clusters.py"],
  ["crosscheck/recluster/COMPARISON.md"],
  "python3 tools/compare_clusters.py . (deterministic): single-source share under each other family's grouping, pair precision and recall and adjusted Rand index against Claude's clusters."),
 ("TR-BASELINE-001", "Phase 1 baseline", "generated",
  ["tools/baseline.py"],
  ["baseline/phase1-baseline-2026-12-22.json"],
  "python3 tools/baseline.py . --freeze phase1-baseline-2026-12-22, run once on Dec 22, 2026. Never overwritten; the baseline file itself carries the frozen counts and the data-file hashes it was made from."),
 ("TR-PREDICTION-LOG-001", "Prediction interpretation log", "derived",
  ["results/prediction_interpretations.json", "results/prediction_rules.json", "provenance/claim_status.json", "tools/prediction_log.py"],
  ["results/PREDICTION_INTERPRETATIONS.md"],
  "python3 tools/prediction_log.py . (deterministic). The calls in prediction_interpretations.json were written by Claude on Dec 22, 2026 from the rules of Dec 19; status proposed until the author accepts them. The tool fails if a listed checkable prediction has no entry."),
 ("TR-CONTESTED-AUDIT-001", "Audit sheet and mechanical check for the contested propositions", "derived",
  ["results/disagreements.md", "REPORT.md", "extractions/*.json", "provenance/claim_status.json", "provenance/spans*.json", "provenance/browser_quote_check.json", "tools/make_contested_audit.py"],
  ["human_check/CONTESTED_AUDIT.md", "results/CONTESTED_CHECK.md"],
  "python3 tools/make_contested_audit.py . (deterministic): checks every placed claim ID exists and passed the gate, checks the names in REPORT's disagreements table against the placed claims' authors, and writes the audit sheet."),
 ("TR-CANDIDATES-001", "Labor and economics candidate list", "candidate",
  ["SOURCE-SELECTION.proposed.md"],
  ["candidates/LABOR-ECON-CANDIDATES.md", "candidates/SELECTION-LOG.csv"],
  "Written by Claude on Dec 22, 2026 after web searches and opening each candidate page; proposed for the author, none in the corpus."),
 ("TR-STREAMS-001", "New fair-use streams, first batch, and the cluster extension", "candidate",
  ["SOURCE-SELECTION.proposed.md", "provenance/spans_batch7.json"],
  ["candidates/STREAMS-2026-12-22.md", "candidates/BATCH2-CANDIDATES.md", "tools/multi_ext.py"],
  "Written by Claude on Dec 22, 2026 on the author's instruction: six sources from streams 1, 2, 3 and 5, every passage confirmed on the page with the browser text filter; cluster joins are Claude's judgment, status candidate until a person checks them."),
 ("TR-BATCH2-001", "Second batch from the approved streams, marked as picked under the unsigned selection rules", "candidate",
  ["SOURCE-SELECTION.proposed.md", "provenance/spans_batch8.json", "provenance/spans_batch9.json", "provenance/linked_voices.csv"],
  ["candidates/BATCH2-COLLECTED-2026-12-23.md", "candidates/SELECTION-LOG.csv"],
  "Written by Claude on Dec 23, 2026 on the author's instruction ('Collect now, marked'): three sources from streams 1 and 3, every passage confirmed on the page; two book excerpts rejected under draft rule 2; then B8 Wiblin and E8 RAND Europe from the search shortlist ('Collect both'). Picks are under rules the author has not yet signed and are to be rechecked once signed; status candidate until then."),
 ("TR-SCREEN-001", "Search screen for candidate sources (pre-screen by Brin's questions)", "derived",
  ["candidates/screen/hits-*.json", "candidates/screen/tags-*.json", "tools/prescreen.py"],
  ["candidates/screen/SCREEN-*.md", "candidates/screen/SHORTLIST-*.md"],
  "python3 tools/prescreen.py . <date> (deterministic): address rules, then the zero-question drop and draft rule 2 from the tags. Searches run and tags drafted by Claude on Dec 23, 2026 on the author's instruction (yes to screening, collecting nothing; drop hits that answer none of the questions; 2026 as the year term); tags come from Claude's reading of each title, abstract or first page, status proposed. The shortlist, with the search and exclusion settings, was written by Claude on Dec 23 on the author's instruction ('Yes along with the search and exclusion parameters'). A second screen (hits-2026-12-23b: other languages, Global South and women's voices, four seeded queries) and its shortlist were added on the author's 'Count and screen', with a stage-1 stream check applied to both screens."),
 ("TR-RECLUSTER-ONEPASS-001", "Claude's one-pass recluster of every counted commentator claim, against the Phase 1 method clusters", "derived",
  ["crosscheck/recluster/claude-onepass/Q1.txt", "crosscheck/recluster/claude-onepass/Q2.txt", "crosscheck/recluster/claude-onepass/Q3.txt", "crosscheck/recluster/claude-onepass/Q4.txt", "crosscheck/recluster/claude-onepass/key.json", "results/clusters_v1.json", "tools/recluster_onepass.py"],
  ["results/RECLUSTER_ONEPASS.md", "results/recluster_onepass.json"],
  "Run by Claude on Dec 23, 2026 on the author's instruction 'Recluster': one pass per question from the blind Pack F statements; on the author's choice 'One-pass, old beside it' (Dec 23, 2026), tools/build.py writes these groups as results/clusters.json, which drives the headline, and keeps the Phase 1 method clusters as results/clusters_v1.json, shown beside it. Same model family, so it tests order, not independence. Status candidate until a person checks it."),
 ("TR-SIMILARITY-001", "Deterministic TF-IDF similarity grouping of counted commentator claims, against both Claude groupings", "derived",
  ["extractions/A.json", "extractions/B.json", "extractions/C.json", "extractions/D.json", "extractions/E.json", "provenance/claim_status.json", "results/clusters.json", "results/clusters_v1.json", "tools/similarity_groups.py"],
  ["results/SIMILARITY_GROUPS.md", "results/similarity_groups.json"],
  "Built by Claude on Dec 23, 2026 on the author's instruction 'Build it'. A sentence-embedding model was asked for but its download host was unreachable, so TF-IDF stands in. The cutoff fixed beforehand (0.30) left every claim alone; lower cutoffs were added afterwards and are labeled post hoc. Agreement with both Claude groupings is near chance, so it is not used for any count. Needs scikit-learn, so it is not in ci_check. Status candidate until a person checks it."),
 ("TR-SIMILARITY-002", "Sentence-embedding similarity grouping of counted commentator claims, against both Claude groupings", "derived",
  ["extractions/A.json", "extractions/B.json", "extractions/C.json", "extractions/D.json", "extractions/E.json", "provenance/claim_status.json", "results/clusters.json", "results/clusters_v1.json", "tools/similarity_groups.py"],
  ["results/SIMILARITY_GROUPS_EMBED.md", "results/similarity_groups_embed.json"],
  "Run by Claude on Dec 23, 2026 after the author allowed huggingface.co ('I've allowed it'): tools/similarity_groups.py --embed with sentence-transformers/all-mpnet-base-v2 at revision e8c3b32edf5434bc2275fc9bab85f82640a19130 on CPU; cutoffs 0.60 (groups) and 0.45 (themes) fixed before the run was seen. Two runs gave identical output. Groups by subject rather than assertion, so it is not used for any count. Needs sentence-transformers and the model download, so it is not in ci_check. Status candidate until a person checks it."),
 ("TR-ENTAILMENT-001", "Claim-level inference check: which counted claims say the same thing", "derived",
  ["extractions/A.json", "extractions/B.json", "extractions/C.json", "extractions/D.json", "extractions/E.json", "provenance/claim_status.json", "results/clusters.json", "results/clusters_v1.json", "results/claim_entailment_scores.json", "tools/claim_entailment.py"],
  ["results/CLAIM_ENTAILMENT.md", "results/claim_entailment.json"],
  "Run by Claude on Dec 23, 2026 on the author's instruction 'Add the check': candidate pairs from all-mpnet-base-v2 (cosine >= 0.45, 11,120 pairs), each scored both ways by cross-encoder/nli-deberta-v3-base at revision 6c749ce3425cd33b46d187e45b92bbf96ee12ec7; rule fixed beforehand (mutual implication >= 0.5). No pair passed, and the model calls 1,655 pairs contradictions, many on different matters, so it is not used for any count. Scores saved so the groups rebuild without the models. Status candidate until a person checks it."),
 ("TR-ATOMIC-TRIAL-001", "Atomic-claims trial: group D split into single assertions and scored with the pinned inference model", "derived",
  ["trials/atomic/RULE.md", "trials/atomic/pieces_src.py", "trials/atomic/scores.json", "extractions/A.json", "extractions/B.json", "extractions/C.json", "extractions/D.json", "extractions/E.json", "provenance/claim_status.json", "results/clusters.json", "results/claim_entailment_scores.json", "tools/atomic_trial.py"],
  ["trials/atomic/RESULT.md", "trials/atomic/result.json"],
  "Run by Claude on Dec 23, 2026 on the author's instruction 'Run the trial'. Rule and test committed before splitting (3d048cc), pieces committed before scoring (b17a40c). Splitting and the in-passage marks are Claude's judgment; the pair reading in RESULT.md is Claude's judgment after the run. Nothing counted changes. Status candidate until a person checks it."),
 ("TR-ORDER-SENSITIVITY-001", "Order sensitivity: entry waves, first come against order-blind draws, clustering by wave", "derived",
  ["extractions/A.json", "extractions/B.json", "extractions/C.json", "extractions/D.json", "extractions/E.json", "provenance/author_attributes.csv", "results/clusters.json", "tools/order_sensitivity.py"],
  ["results/ORDER_SENSITIVITY.md", "results/order_sensitivity.json"],
  "Written by Claude on Dec 23, 2026 on the author's concern that 'our incremental inclusion has biased some categories based on when they got added': sensitivity check only, nothing counted changed; fixes proposed, not applied. Status candidate until a person checks it."),
 ("TR-BATCH4-001", "Fourth batch: three stream-7 columns", "candidate",
  ["candidates/screen/SHORTLIST-2026-12-23c.md", "provenance/spans_batch11.json", "SOURCE-SELECTION.proposed.md"],
  ["extractions/B.json", "extractions/C.json", "extractions/E.json", "candidates/BATCH4-COLLECTED-2026-12-23.md", "provenance/linked_voices.csv"],
  "Collected by Claude on Dec 23, 2026 on the author's reply 'Yes but I think our incremental inclusion has biased some categories based on when they got added': E10 Toro, B10 López-Portillo, C10 Rodriguez, 40 claims, passages copied from page text in the browser, Spanish passages kept with Claude's translations; register L20 added. Picked under unsigned draft rules; status candidate until a person checks it."),
 ("TR-STREAM7-001", "Stream 7 (signed op-eds) drafted and three columns shortlisted", "candidate",
  ["candidates/screen/OPED-SCREEN-2026-12-23b.md", "candidates/screen/oped-2026-12-23b.json"],
  ["SOURCE-SELECTION.proposed.md", "candidates/screen/SHORTLIST-2026-12-23c.md", "candidates/SELECTION-LOG.csv"],
  "Drafted by Claude on Dec 23, 2026 on the author's instruction ('Add the stream'): draft rule 16 admits signed op-eds and essays under conditions; five columns read in full, three shortlisted (Toro, López-Portillo, Rodriguez), none collected. Status candidate until a person checks it."),
 ("TR-OPED-SCREEN-001", "Op-ed and essay screen of the pages outside the streams", "candidate",
  ["candidates/screen/hits-2026-12-23b.json", "candidates/screen/oped-2026-12-23b.json", "tools/oped_screen.py"],
  ["candidates/screen/OPED-SCREEN-2026-12-23b.md"],
  "Screened by Claude on Dec 23, 2026 on the author's instruction ('1 and screen the op Ed's and essays'): 88 untagged pages outside the approved streams opened with a page fetch tool and sorted by kind and by Brin's questions; nothing collected, since op-eds are not an approved stream. Status candidate until a person checks it."),
 ("TR-BATCH3-001", "Third batch: five sources from the second Dec 23 screen", "candidate",
  ["candidates/screen/SHORTLIST-2026-12-23b.md", "provenance/spans_batch10.json", "SOURCE-SELECTION.proposed.md"],
  ["extractions/B.json", "extractions/C.json", "extractions/D.json", "extractions/E.json", "candidates/BATCH3-COLLECTED-2026-12-23.md"],
  "Collected by Claude on Dec 23, 2026 on the author's instruction ('1 and screen the op Ed's and essays'): group cap raised to 10 in the proposed rules; B9, C9, D9, D10 and E9 added, 66 claims, passages copied from page text in the browser; Mitchell's newsletter post failed draft rule 2. Picked under unsigned draft rules; status candidate until a person checks it."),
 ("TR-DEMOGRAPHIC-SPREAD-001", "Base, language and gender of the commentator sources", "candidate",
  ["provenance/author_attributes.csv", "provenance/claim_status.json", "sources.csv", "tools/demographic_spread.py"],
  ["results/DEMOGRAPHIC_SPREAD.md"],
  "python3 tools/demographic_spread.py . (deterministic). Attributes compiled by Claude on Dec 23, 2026 on the author's 'Count and screen': base from the source or public record; gender only from the person's own page, publisher's page or employer's official profile, cited per entry, otherwise unknown, never inferred from a name. Status candidate until a person checks it."),
 ("TR-POLITICAL-SPREAD-001", "Political and AI-policy spread of the commentator sources", "candidate",
  ["extractions/[A-E].json", "provenance/claim_status.json"],
  ["results/POLITICAL_SPREAD.md"],
  "Written by Claude on Dec 23, 2026 on the author's question ('Is there enough diversity across the political spectrum where known or inferrable?'). AI-policy positions cite counted claims only; left or right only where stated or inferred from the source's own claims; candidates named, none collected. Status candidate until a person checks it."),
 ("TR-LINKED-VOICES-001", "Linked-voices register, check and sensitivity", "derived",
  ["provenance/linked_voices.csv", "provenance/claim_status.json", "extractions/*.json", "results/clusters.json", "tools/linked.py", "tools/linked_voices.py"],
  ["results/LINKED_VOICES.md"],
  "Register drafted by Claude on Dec 22, 2026 from public pages named in each row (status proposed). python3 tools/linked_voices.py . (deterministic) writes the report; --check, run on every commit and in CI, fails on any unregistered shared name or registered person outside their row."),
 ("TR-JOB-BOARD-001", "Job board for the other AI tools", "derived",
  ["crosscheck/FAMILIES.csv", "crosscheck/batches/*.md", "crosscheck/recluster/recluster-*.md", "INTAKE/raw/other-ai/*/*.txt", "crosscheck/RETRIEVALS.csv", "sources.csv", "provenance/claim_status.json", "tools/job_board.py"],
  ["crosscheck/JOBS.md", "crosscheck/jobs.json", "crosscheck/retrieve/retrieve-*.md"],
  "python3 tools/job_board.py . (deterministic): lists Pack D, E, F and P jobs from the pack files, the replies returned under INTAKE/raw/other-ai/ and the model families they come from, and writes the Pack R retrieval jobs for PDF sources with no counted claims, with their status from crosscheck/RETRIEVALS.csv and the snapshot manifest. crosscheck/HANDOFF.md, written by Claude on Dec 22 and 23, 2026 on the author's instruction, says how to take and return a job."),
 ("TR-PREDICTION-VERDICTS-001", "Draft verdicts on due predictions, and their blind scoring jobs", "derived",
  ["results/prediction_verdicts.json", "results/prediction_rules.json", "INTAKE/raw/other-ai/scoring/*.txt", "tools/prediction_verdicts.py"],
  ["results/PREDICTION_VERDICTS.md", "crosscheck/batches/score-*.md"],
  "python3 tools/prediction_verdicts.py . (deterministic). The verdicts in prediction_verdicts.json were drafted by Claude on Dec 23, 2026 from web sources it opened (named per verdict); status proposed. The scoring jobs show each rule without the draft, so another model family can score it blind."),
 ("TR-POOL-SENSITIVITY-001", "Source-pool sensitivity of the single-source share", "derived",
  ["provenance/claim_status.json", "extractions/[A-E].json", "results/clusters.json", "tools/pool_sensitivity.py"],
  ["results/POOL_SENSITIVITY.md", "results/pool_sensitivity.json"],
  "python3 tools/pool_sensitivity.py . (deterministic, seeded): leave-one-author-out, leave-one-group-out and random pools of 8 to 20 authors, clusters held fixed."),
 ("TR-STATUS-001", "Headline status counts", "derived",
  ["provenance/claim_status.json", "provenance/verification_states.json", "extractions/*.json", "results/clusters.json", "results/predictions.json", "results/prediction_rules.json", "tools/status_counts.py"],
  ["results/STATUS.json"],
  "python3 tools/status_counts.py . --write (deterministic). Documents carry each count in a status marker; --check fails on any marked count that differs and on unmarked 'N of 571' or 'N of 488' counts in live status documents."),
 ("TR-DIGEST-001", "Single-file digest for any chat AI", "derived",
  ["REPORT.md", "results/STATUS.json", "sources.csv", "tools/make_digest.py"],
  ["DIGEST.md", "llms.txt"],
  "python3 tools/make_digest.py . (deterministic): REPORT.md minus four sections, headline numbers from STATUS.json and the source table, under rules for the answering AI; llms.txt points AI tools to it. Reads only files the public export carries. Added Dec 31, 2026 on the author's instruction 'Build the digest'."),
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
