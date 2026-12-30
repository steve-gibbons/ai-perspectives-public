# Cluster extension for sources added after the frozen Phase 1 baseline
# (sources whose extraction record has an "added_in" field).
#
# Phase 1 cluster ids never change: tools/build.py numbers the Phase 1 claims
# exactly as before, then applies JOINS (a new claim added to an existing
# cluster, by that cluster's id) and gives every other new claim its own
# cluster, numbered after the last Phase 1 cluster for its question.
#
# A join is made only where the new claim states the same proposition as the
# cluster label. Drafted by Claude on Dec 22, 2026; a person should check them
# (the re-clustering pack tests exactly this kind of judgment).
JOINS = {
    "D7-06": "Q1-006",  # grown not built; we can test behaviour but cannot verify what was learned
    "C8-01": "Q1-012",  # LLMs mimic people and have no world model (missing an essential component)
    "C8-05": "Q1-014",  # poor generalization out of distribution
    "C8-03": "Q2-023",  # future systems will learn continually from experience
    "B7-01": "Q3-001",  # long global ban on advanced AI development
    "C7-08": "Q3-010",  # policies that help across the whole range of risk estimates
    "B7-06": "Q4-008",  # labs cannot be left to restrain themselves; outside legal limits needed
    "C7-01": "Q4-042",  # x-risk probabilities too unreliable to inform policy (same authors as C1-19)
    "C7-10": "Q4-042",  # expected-utility reasoning about extinction is unsound (same authors as C1-19)
    # Batch 2 (Dec 23, 2026; draft selection rules, unsigned)
    "A8-02": "Q1-014",  # models generalize far worse than people (Sutskever), as in out-of-distribution breakdown
}
