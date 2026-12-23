"""Linked voices: shared helpers for tools/linked_voices.py and tools/status_counts.py.

provenance/linked_voices.csv lists sources that may be one voice counted as
several authors (the same person, the same organization, a contributor to
another source, a signatory, the same employer). Each row has a tier:
  1  same person or same organization
  2  contributor, co-chair, signatory or shared panel members
  3  same employer (current or later)
The first source in a row's `sources` is the one the others are linked to; the
others are not linked to each other by that row.

The author rule in tools/single_source.py stays as it is (one exact author
string = one author). These helpers only measure what the single-source figure
would be if linked voices up to a tier were counted as one. Which tier, if any,
should be the rule is the author's decision.
"""
import csv, os


def load(root):
    p = os.path.join(root, "provenance", "linked_voices.csv")
    if not os.path.exists(p):
        return []
    rows = list(csv.DictReader(open(p, newline="", encoding="utf-8")))
    for r in rows:
        r["sources"] = [s.strip() for s in r["sources"].split(";") if s.strip()]
        r["people"] = [s.strip() for s in r["people"].split(";") if s.strip()]
        r["tier"] = int(r["tier"])
    return rows


def edges(rows, max_tier):
    out = set()
    for r in rows:
        if r["tier"] > max_tier:
            continue
        hub = r["sources"][0]
        for s in r["sources"][1:]:
            out.add(frozenset((hub, s)))
    return out


def voices(author_ids, src_of_author, e):
    """Number of voices among a cluster's authors: connected components of the
    authors, two authors being joined when any of their sources share a link."""
    authors = sorted(author_ids)
    parent = {a: a for a in authors}

    def find(a):
        while parent[a] != a:
            parent[a] = parent[parent[a]]
            a = parent[a]
        return a
    for i, a in enumerate(authors):
        for b in authors[i + 1:]:
            if any(frozenset((x, y)) in e for x in src_of_author[a] for y in src_of_author[b]):
                parent[find(a)] = find(b)
    return len({find(a) for a in authors})


# The counting rule (DECISION-LINKED-VOICES-RULE.proposed.md, the author's ruling of
# Dec 22, 2026): one voice is one exact author string OR the same person or
# organization (register tier 1). Tiers 2 and 3 are shown beside it, never merged.
RULE_TIER = 1


def author_ids(src, root, tier=RULE_TIER):
    """Map each source id to its voice id: same exact author string, or linked by a
    register row at or below `tier`. The voice id is the first source id met in
    `src` order, so a commentator keeps a commentator id. tier=0 gives the exact rule."""
    ids = list(src)
    parent = {s: s for s in ids}

    def find(a):
        while parent[a] != a:
            parent[a] = parent[parent[a]]
            a = parent[a]
        return a

    def union(a, b):
        ra, rb = find(a), find(b)
        if ra != rb:
            first = ra if ids.index(ra) < ids.index(rb) else rb
            other = rb if first == ra else ra
            parent[other] = first
    for i, a in enumerate(ids):
        for b in ids[i + 1:]:
            if src[a]["author"] == src[b]["author"]:
                union(a, b)
    if tier:
        for e in edges(load(root), tier):
            a, b = tuple(e)
            if a in parent and b in parent:
                union(a, b)
    return {s: find(s) for s in ids}
