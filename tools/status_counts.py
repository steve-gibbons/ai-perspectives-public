"""Status counts from one source, so documents can't drift.

Every headline count (claims checked, set aside, single-source, predictions and
so on) is computed here from the pipeline's own outputs and written to
results/STATUS.json. Documents carry the number inside a marker:

    <!--n:claims_counted-->453<!--/n-->

which renders as plain "453". `--write` refreshes every marked number from
STATUS.json; `--check` fails if any marked number differs, if a marker names an
unknown key, or if a live status document states an "N of 571" or "N of 488"
count outside a marker (the pattern that drifted before: THREAT-MODEL.md and
DECISION-REVIEW-FIXES said 394 after the gate moved to 453).

Dated logs (results/REPORT_CHANGES_*.md), intake, reviews and the briefs sent
to reviewers are records of a moment and are left alone on purpose.

Usage: python3 tools/status_counts.py <repo_root> [--write | --check]
Inputs: provenance/claim_status.json, provenance/verification_states.json,
        extractions/A-F.json, results/clusters.json, results/predictions.json,
        results/prediction_rules.json
Output: results/STATUS.json
"""
import csv, json, os, re, sys, glob

root = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith("--") else ".")
J = lambda p: json.load(open(os.path.join(root, p), encoding="utf-8"))

LIVE_DOCS = ["README.md", "REPORT.md", "METHODS.md", "THREAT-MODEL.md", "ROADMAP.md", "TODO.md"] + \
    sorted(os.path.relpath(p, root) for p in glob.glob(os.path.join(root, "DECISION-*.md")))
MARK = re.compile(r"<!--n:([a-z0-9_]+)-->(.*?)<!--/n-->")
BARE = re.compile(r"\b\d{1,3} of (571|488)\b")


def compute():
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import linked
    status = J("provenance/claim_status.json")
    src, claims, kinds = {}, {}, {}
    for L in "ABCDEF":
        for s in J(f"extractions/{L}.json"):
            src[s["id"]] = s
            for c in s["claims"]:
                claims[c["cid"]] = s["id"]
                kinds[c["cid"]] = c["kind"]
    # sources added after the frozen Phase 1 baseline (tools/multi_ext.py)
    ext_src = sorted((sid for sid, s in src.items() if s.get("added_in")), key=lambda x: (x[0], int(x[1:])))
    ext_cids = {cid for cid, sid in claims.items() if sid in ext_src}
    ok = {cid for cid, v in status.items() if v["gate"] == "counted"}
    comm = {cid for cid, sid in claims.items() if sid[0] in "ABCDE"}
    # single-source, same rule as tools/single_source.py (one author = one source)
    auth = linked.author_ids(src, root)  # the counting rule: one voice per person or organization
    auth_exact = linked.author_ids(src, root, tier=0)
    single = groups = shared3 = shared3_g3 = 0
    by_authors = {}
    for k in J("results/clusters.json"):
        mem = [m for m in k["members"] if m in ok and m in comm]
        if not mem:
            continue
        groups += 1
        authors = {auth[m.split("-")[0]] for m in mem}
        by_authors[len(authors)] = by_authors.get(len(authors), 0) + 1
        if len(authors) == 1:
            single += len(mem)
        if len(authors) >= 3:
            shared3 += 1
            shared3_g3 += len({m[0] for m in mem}) >= 3
    comm_ok = len(comm & ok)
    # the same count under the Phase 1 method clusters, shown beside the one-pass headline
    single_v1 = 0
    if os.path.exists(os.path.join(root, "results", "clusters_v1.json")):
        for k in J("results/clusters_v1.json"):
            mem = [m for m in k["members"] if m in ok and m in comm]
            if mem and len({auth[m.split("-")[0]] for m in mem}) == 1:
                single_v1 += len(mem)
    # the same single-source count on the Phase 1 sources alone (extension claims left out)
    single_p1 = 0
    for k in J("results/clusters.json"):
        mem = [m for m in k["members"] if m in ok and m in comm and m not in ext_cids]
        if mem and len({auth[m.split("-")[0]] for m in mem}) == 1:
            single_p1 += len(mem)
    comm_ok_p1 = len((comm & ok) - ext_cids)
    crit = [cid for cid in ok if kinds[cid] == "criticism"]
    # the same count if linked voices (provenance/linked_voices.csv) up to a tier were one author
    links = linked.load(root)
    # measured from the exact-author rule, so all four measures are shown side by side
    src_of_author = {}
    for sid, a in auth_exact.items():
        src_of_author.setdefault(a, set()).add(sid)
    single_tier = {}
    for tier in (0, 1, 2, 3):
        e = linked.edges(links, tier) if tier else set()
        n = 0
        for k in J("results/clusters.json"):
            mem = [m for m in k["members"] if m in ok and m in comm]
            if mem and linked.voices({auth_exact[m.split("-")[0]] for m in mem}, src_of_author, e) == 1:
                n += len(mem)
        single_tier[tier] = n
    ev = {}
    for cid in ok:
        ev[status[cid]["evidence"]] = ev.get(status[cid]["evidence"], 0) + 1
    no_checked = sorted(sid for sid in src if not any(claims[c] == sid and c in ok for c in claims))
    vs_path = os.path.join(root, "provenance", "verification_states.json")
    vs = J("provenance/verification_states.json") if os.path.exists(vs_path) else {}
    rules = J("results/prediction_rules.json")
    listed = [r for r in rules if r["cid"] in ok]  # same rule as tools/prediction_rules_md.py
    return {
        "claims_total": len(claims),
        "claims_counted": len(ok),
        "claims_set_aside": len(claims) - len(ok),
        "commentator_total": len(comm),
        "commentator_counted": comm_ok,
        "single_source": single,
        "single_source_v1": single_v1,
        "single_source_pct_v1": round(100 * single_v1 / comm_ok) if comm_ok else 0,
        "single_source_pct_v1_1dp": round(100 * single_v1 / comm_ok, 1) if comm_ok else 0,
        "single_source_pct_1dp": round(100 * single / comm_ok, 1) if comm_ok else 0,
        "clusters_1_author": by_authors.get(1, 0),
        "clusters_2_authors": by_authors.get(2, 0),
        "clusters_3_authors": by_authors.get(3, 0),
        "clusters_4plus_authors": sum(n for k, n in by_authors.items() if k >= 4),
        "shared_3plus": shared3,
        "shared_3plus_3groups": shared3_g3,
        "single_source_pct": round(100 * single / comm_ok) if comm_ok else 0,
        "commentator_counted_phase1": comm_ok_p1,
        "single_source_phase1": single_p1,
        "single_source_pct_phase1": round(100 * single_p1 / comm_ok_p1) if comm_ok_p1 else 0,
        "linked_voice_links": len(links),
        "linked_voice_links_commentator": sum(1 for r in links if "research" not in r["kind"]),
        "single_source_exact": single_tier[0],
        "single_source_pct_exact": round(100 * single_tier[0] / comm_ok) if comm_ok else 0,
        "voices_commentator": len({auth[s] for s in src if s[0] in "ABCDE"}),
        "authors_exact_commentator": len({auth_exact[s] for s in src if s[0] in "ABCDE"}),
        "single_source_linked_t1": single_tier[1],
        "single_source_pct_linked_t1": round(100 * single_tier[1] / comm_ok) if comm_ok else 0,
        "single_source_linked_t2": single_tier[2],
        "single_source_pct_linked_t2": round(100 * single_tier[2] / comm_ok) if comm_ok else 0,
        "single_source_linked_t3": single_tier[3],
        "single_source_pct_linked_t3": round(100 * single_tier[3] / comm_ok) if comm_ok else 0,
        "sources_added_ext": len(ext_src),
        "sources_added_ext_ids": ", ".join(ext_src),
        "claims_added_ext": len(ext_cids),
        "criticisms_counted": len(crit),
        "criticisms_sources": len({claims[c] for c in crit}),
        "evidence_browser_span": ev.get("browser-verified span (provisional)", 0),
        "evidence_browser_filter": ev.get("browser text filter (provisional)", 0),
        "evidence_local_snapshot": sum(n for e, n in ev.items() if "provisional" not in e),
        "sources_total": len(src),
        "sources_commentator": sum(1 for sid in src if sid[0] in "ABCDE"),
        "sources_research": sum(1 for sid in src if sid[0] == "F"),
        "sources_reference": sum(1 for r in csv.DictReader(open(os.path.join(root, "sources.csv"), encoding="utf-8")) if r["astra_source_class"].startswith("reference")),
        "sources_monitored": sum(1 for r in csv.DictReader(open(os.path.join(root, "sources.csv"), encoding="utf-8")) if r["astra_source_class"].startswith("monitored")),
        "sources_monitored_ids": ", ".join(r["id"] for r in csv.DictReader(open(os.path.join(root, "sources.csv"), encoding="utf-8")) if r["astra_source_class"].startswith("monitored")),
        "sources_no_checked": len(no_checked),
        "sources_no_checked_ids": ", ".join(no_checked),
        "support_checked": sum(1 for v in vs.values() if v["supports"] != "unchecked"),
        "support_yes": sum(1 for v in vs.values() if v["supports"] == "yes"),
        "fidelity_checked": sum(1 for v in vs.values() if v["fidelity"] != "unchecked"),
        "fidelity_yes": sum(1 for v in vs.values() if v["fidelity"] == "yes"),
        "predictions_total": len(J("results/predictions.json")),
        "predictions_listed": len(listed),
        "predictions_held_out": len(rules) - len(listed),
        "predictions_checkable": sum(1 for r in listed if r["checkable"] == "yes"),
    }


def main():
    st = compute()
    out = os.path.join(root, "results", "STATUS.json")
    mode = "--check" if "--check" in sys.argv else ("--write" if "--write" in sys.argv else "")
    if mode != "--check":
        with open(out, "w", encoding="utf-8") as fh:
            json.dump(st, fh, indent=1, sort_keys=True)
            fh.write("\n")
    elif not os.path.exists(out) or J("results/STATUS.json") != st:
        print("stale: results/STATUS.json (run tools/status_counts.py . --write)")
        sys.exit(1)
    problems = []
    for rel in LIVE_DOCS:
        p = os.path.join(root, rel)
        if not os.path.exists(p):
            continue
        text = open(p, encoding="utf-8").read()
        for m in MARK.finditer(text):
            if m.group(1) not in st:
                problems.append(f"{rel}: unknown status key '{m.group(1)}'")
        new = MARK.sub(lambda m: f"<!--n:{m.group(1)}-->{st.get(m.group(1), m.group(2))}<!--/n-->", text)
        for i, line in enumerate(MARK.sub("", text).splitlines(), 1):
            for b in BARE.finditer(line):
                problems.append(f"{rel}:{i}: count '{b.group(0)}' is not in a status marker")
        if new != text:
            if mode == "--write":
                open(p, "w", encoding="utf-8").write(new)
                print(f"updated {rel}")
            else:
                problems.append(f"{rel}: marked counts differ from results/STATUS.json")
    if problems:
        print(*problems, sep="\n")
        sys.exit(1)
    if mode == "--check":
        print("status counts consistent")


if __name__ == "__main__":
    main()
