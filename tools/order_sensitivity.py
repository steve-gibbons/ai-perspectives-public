"""Does the order in which sources came in shape the corpus? (Dec 23, 2026)

Sources were added a batch at a time: Phase 1 hand picks (Dec 19), then
streams and screens on Dec 22 and 23. Group caps (draft rule 6, 8 then 10) and
the no-swap rule (draft rule 14) mean early picks keep their seats, so later
candidates can only land where a seat is open. This script measures that:

1. Each group by entry wave: who came in when, and from where.
2. "First come" (the corpus as it stood under the cap of 8: the first 8 sources
   of each group in entry order) against order-blind draws: 2,000 seeded random
   pools of 8 per group from the same collected sources, so entry time plays
   no part. If order didn't matter, first come should look like a typical draw.
3. Clustering by wave: Phase 1 claims were clustered together; later claims
   join an existing cluster only through a hand join (tools/multi_ext.py), so
   their single-source rate may be higher for that reason alone.

Only collected sources can be redrawn: candidates that were never extracted
have no claims to count. This check uses the Phase 1 method clusters
(results/clusters_v1.json), the ones whose order effect it measured.
Usage: python3 tools/order_sensitivity.py <repo_root>
Writes results/ORDER_SENSITIVITY.md and results/order_sensitivity.json.
"""
import collections, csv, json, os, random, statistics, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import linked

root = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else ".")
SEED = "ai-perspectives order sensitivity v1 2026-12-23"
DRAWS, CAP = 2000, 8
J = lambda p: json.load(open(os.path.join(root, p), encoding="utf-8"))
status = J("provenance/claim_status.json")

WAVES = [("phase 1", "Phase 1 hand picks (Dec 19)"), ("2026-12-22 streams", "Dec 22 streams"),
         ("2026-12-23 batch 2", "Dec 23 batch 2"), ("2026-12-23 search screen", "Dec 23 first screen"),
         ("2026-12-23 second screen", "Dec 23 second screen (cap raised to 10)"), ("2026-12-23 stream-7", "Dec 23 stream 7 (op-eds)")]
def wave(s):
    a = s.get("added_in") or "phase 1"
    for i, (k, _) in enumerate(WAVES):
        if a.startswith(k):
            return i
    raise AssertionError(f"unknown wave for {s['id']}: {a}")

src, order = {}, []
for L in "ABCDE":
    for s in J(f"extractions/{L}.json"):
        src[s["id"]] = s
        order.append(s["id"])
num = lambda sid: int(sid[1:])
order.sort(key=lambda sid: (wave(src[sid]), sid[0], num(sid)))
auth = linked.author_ids(src, root)

rows = list(csv.DictReader(open(os.path.join(root, "provenance/author_attributes.csv"), encoding="utf-8")))
# The public copy of author_attributes.csv has no gender columns (kept in the private working repository).
HAS_GENDER = "gender" in rows[0]
base, she = {}, collections.defaultdict(bool)
for r in rows:
    for sid in r["sources"].split(";"):
        base.setdefault(sid, r["base"])
        she[sid] |= HAS_GENDER and r["gender"] == "she"
NA = ("United States", "Canada", "United States and Israel", "United Kingdom and United States")
WEST = NA + ("United Kingdom", "Europe", "International body", "Holy See", "No fixed base")
region = lambda sid: "US or Canada" if base[sid] in NA else ("Europe or international" if base[sid] in WEST else "rest of world")

cluster = {}
for k in J("results/clusters_v1.json"):
    for m in k["members"]:
        cluster[m] = k["cluster_id"]
claims = [(c["cid"], sid) for sid in src for c in src[sid]["claims"] if status[c["cid"]]["gate"] == "counted"]

def metrics(pool):
    pool = set(pool)
    sel = [(cid, auth[sid]) for cid, sid in claims if sid in pool]
    by = collections.defaultdict(set)
    for cid, a in sel:
        by[cluster[cid]].add(a)
    single = sum(1 for cid, _ in sel if len(by[cluster[cid]]) == 1)
    voices = {}
    for sid in sorted(pool, key=order.index):
        voices.setdefault(auth[sid], []).append(sid)
    vreg = [region(v[0]) for v in voices.values()]
    return {"sources": len(pool), "voices": len(voices),
            "single_pct": round(100 * single / len(sel), 1),
            "us_canada_pct": round(100 * vreg.count("US or Canada") / len(voices), 1),
            "rest_of_world": vreg.count("rest of world"),
            **({"she_voices": sum(1 for v in voices.values() if any(she[s] for s in v))} if HAS_GENDER else {})}

groups = {g: [sid for sid in order if sid[0] == g] for g in "ABCDE"}
first = [sid for g in "ABCDE" for sid in groups[g][:CAP]]
cur = metrics(order)
fc = metrics(first)
p1 = metrics([sid for sid in order if wave(src[sid]) == 0])
rng = random.Random(SEED)
draws = collections.defaultdict(list)
for _ in range(DRAWS):
    pool = [sid for g in "ABCDE" for sid in (groups[g] if len(groups[g]) <= CAP else rng.sample(groups[g], CAP))]
    for k, v in metrics(pool).items():
        draws[k].append(v)
def summ(k):
    v = sorted(draws[k])
    return statistics.median(v), v[int(0.05 * DRAWS)], v[int(0.95 * DRAWS) - 1], round(100 * sum(1 for x in v if x < fc[k]) / DRAWS, 1)

# Clustering by wave: single-source rate of each wave's claims in the full corpus.
by = collections.defaultdict(set)
for cid, sid in claims:
    by[cluster[cid]].add(auth[sid])
wave_single = collections.defaultdict(lambda: [0, 0])
for cid, sid in claims:
    w = wave(src[sid]); wave_single[w][1] += 1
    wave_single[w][0] += len(by[cluster[cid]]) == 1

out = ["# Order sensitivity: did the order sources came in bias the groups? (Dec 23, 2026)", "",
 "Status: proposed. Uses the Phase 1 method clusters (results/clusters_v1.json); the one-pass recluster that answers its clustering finding is results/RECLUSTER_ONEPASS.md. Written by Claude on the author's \"Yes but I think our incremental inclusion has biased some categories based on when they got added\" (Dec 23, 2026). "
 "A sensitivity check only: nothing counted was changed. Generated by tools/order_sensitivity.py.", "",
 "## Entry waves by group", "",
 ("Each cell lists the sources that came in during that wave, with **R** for a base outside North America, Europe and international bodies and **W** for an author described as she on their own or an official page (provenance/author_attributes.csv)." if HAS_GENDER else "Each cell lists the sources that came in during that wave, with **R** for a base outside North America, Europe and international bodies (provenance/author_attributes.csv). Gender marks are kept in the private working repository."), "",
 "| Wave | " + " | ".join(f"Group {g}" for g in "ABCDE") + " |", "|---|" + "---|" * 5]
for i, (_, label) in enumerate(WAVES):
    cells = []
    for g in "ABCDE":
        ss = [sid for sid in groups[g] if wave(src[sid]) == i]
        cells.append(", ".join(sid + ("".join(t for t, f in (("R", region(sid) == "rest of world"), ("W", she[sid])) if f) and " (" + "".join(t for t, f in (("R", region(sid) == "rest of world"), ("W", she[sid])) if f) + ")") for sid in ss) or "")
    out.append(f"| {label} | " + " | ".join(cells) + " |")
seat = {g: [sid for sid in groups[g][CAP:]] for g in "ABCDE"}
early_r = sum(1 for g in "ABCDE" for sid in groups[g][:CAP] if region(sid) == "rest of world")
late_r = sum(1 for g in "ABCDE" for sid in seat[g] if region(sid) == "rest of world")
late_n = sum(len(seat[g]) for g in "ABCDE")
out += ["", f"**Of the first 8 seats in each group (40 seats), {early_r} went to a source based outside North America, Europe and international bodies. "
 f"Of the {late_n} seats opened by raising the cap to 10, {late_r} did.** Every group except A had filled its first 8 seats with Phase 1 and Dec 22 sources "
 "before the screens for non-Western and women's voices ran, so those voices could only take seats 9 and 10.", "",
 "## Where the lock-in showed", "",
 "- **The cap and the no-swap rule held seats for the earliest picks.** Under draft rule 14 a source leaves only if it fails rules 1 to 4, so a full group could change only by raising the cap.",
 "- **Candidates passed over because their group was full** (candidates/SELECTION-LOG.csv and the Dec 23 shortlists): Mitchell's \"Magical Thinking on AI\" (C, Dec 22), Erdil and Besiroglu and Karpathy (A or C), RAND's \"AGI Rideout\" (D) and Gleizer's Brazil Journal column (D). Gleizer is the one non-Western candidate held out this way.",
 "- **Group placement followed open seats as well as fit.** Group E (non-US, pluralist, religious) is defined by geography, while A to D are defined by stance, so a non-Western voice whose stance fits A to D was easier to place in E. Ghosh, Sangal and Toro sit in D or E; whether Toro belongs in E or D is a judgment call.",
 "- **Group A has no later non-Western source at all,** because no lab leader or builder from outside the US and Europe was screened for. That is a search gap more than an order effect.", "",
 "## First come against order-blind draws (8 per group)", "",
 f"\"First come\" is the corpus under the cap of 8: the first 8 sources of each group in entry order ({fc['sources']} sources). The draws take 8 sources per group at random from the {cur['sources']} collected now, {DRAWS} times (seeded). Group A has only 8 and is always whole.", "",
 "| Measure | Current corpus (cap 10) | First come (cap 8) | Order-blind draws: median (5th to 95th) | Draws below first come | Phase 1 only |", "|---|---|---|---|---|---|"]
for k, label in ((("voices", "Voices"), ("single_pct", "Single-source share (%)"), ("us_canada_pct", "Voices based in the US or Canada (%)"),
                 ("rest_of_world", "Voices based outside North America, Europe and international bodies"))
                 + ((("she_voices", "Voices with an author described as she"),) if HAS_GENDER else ())):
    m, lo, hi, below = summ(k)
    out.append(f"| {label} | {cur[k]} | {fc[k]} | {m} ({lo} to {hi}) | {below}% | {p1[k]} |")
m_r, lo_r, hi_r, below_r = summ("rest_of_world")
m_u, lo_u, hi_u, below_u = summ("us_canada_pct")
m_s, lo_s, hi_s, below_s = summ("single_pct")
out += ["", "Reading the table:", "",
 f"- **Geography moved with order.** First come has {fc['rest_of_world']} voices from outside North America, Europe and international bodies; order-blind draws of the same size give a median of {m_r}, and {below_r}% of draws have fewer. "
 f"US and Canada voices: {fc['us_canada_pct']}% under first come against a median of {m_u}% in the draws ({below_u}% of draws lower).",
 f"- **The headline share is confounded by clustering.** Single-source share is {fc['single_pct']}% under first come against a median of {m_s}% ({lo_s} to {hi_s}); {below_s}% of draws are lower. That gap is mostly not about who was picked: the later sources' claims were never clustered against the rest (next section), so any pool that includes them looks more singular.",
 "- **The draws can only reshuffle what was collected.** A candidate that was never extracted can't be drawn, so this understates the effect: the screens that found non-Western and women's voices ran only after the groups were full.", "",
 "## Clustering by wave", "",
 "Phase 1 claims were clustered together in one pass. A later claim shares a cluster only if a hand join in tools/multi_ext.py puts it there, so later sources can look more singular for that reason alone.", "",
 "| Wave | Counted claims | Single-source | Share |", "|---|---|---|---|"]
for i, (_, label) in enumerate(WAVES):
    s, n = wave_single[i]
    if n:
        out.append(f"| {label} | {n} | {s} | {round(100 * s / n)}% |")
ph = wave_single[0]; late = [sum(wave_single[i][j] for i in wave_single if i) for j in (0, 1)]
out += ["", f"**Phase 1 claims are single-source {round(100 * ph[0] / ph[1])}% of the time; claims added since are single-source {round(100 * late[0] / late[1])}% of the time.** "
 "Very few later claims were hand-joined to an existing cluster, and none since the first Dec 23 screen. So the corpus-wide share now in STATUS.json mixes a one-pass figure with a figure that is close to 100% by construction. "
 "Pack F (crosscheck/recluster/) reclusters every counted claim in one pass with no wave information, and is the direct test of this part.", "",
 "## Proposed fixes (not applied)", "",
 "1. **Recluster every counted claim in one pass** before quoting a corpus-wide single-source share, with the same instructions as Phase 1 and no wave or source order; keep Pack F for other model families. Until then, report the Phase 1 share as the headline and mark the all-source figure as not comparable.",
 "2. **Select in one pass at each release, not seat by seat.** Pool every candidate that passes draft rules 1 to 5 and 16, including those held out by full groups (listed above), and fill each group under a fixed, order-blind rule, for example a seeded draw within each group after a floor for rule 8 geography. Replace draft rule 14's freeze with a logged reselection at release.",
 "3. **Place by stance, count geography separately.** Keep group E for pluralist and religious voices, assign every other source to A to D by its stance, and apply rule 8's quarter inside each group, so a non-Western voice is not steered to E because E had seats.",
 "4. **Search where the gap is.** No screen has looked for lab leaders and builders outside the US and Europe (group A), so group A can't change under any rule until one does.", ""]
open(os.path.join(root, "results/ORDER_SENSITIVITY.md"), "w", encoding="utf-8").write("\n".join(out))
json.dump({"seed": SEED, "draws": DRAWS, "cap": CAP, "current": cur, "first_come": fc, "phase1": p1,
           "draws_summary": {k: summ(k) for k in draws}, "wave_single": {WAVES[i][1]: v for i, v in sorted(wave_single.items())}},
          open(os.path.join(root, "results/order_sensitivity.json"), "w"), indent=1)
print(cur, fc, {k: summ(k) for k in ("rest_of_world", "us_canada_pct", "single_pct") + (("she_voices",) if HAS_GENDER else ())})
