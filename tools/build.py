import os
import json, sys, collections
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__))))
from multi import MULTI
from multi_ext import JOINS
claims = {}
ext = {}  # claims from sources added after the Phase 1 baseline
for g in 'ABCDE':
    for s in json.load(open(f'extractions/{g}.json')):
        for c in s['claims']:
            (ext if s.get('added_in') else claims)[c['cid']] = c
out = []
for q in [1,2,3,4]:
    used = set(); n = 0
    for label, mem in MULTI[q]:
        for m in mem:
            assert m in claims, m
            assert claims[m]['q'] == q, (m, claims[m]['q'], q)
            assert m not in used, m
            used.add(m)
        n += 1
        out.append({"cluster_id": f"Q{q}-{n:03d}", "q": q, "label": label, "members": sorted(mem)})
    for cid in sorted(k for k, v in claims.items() if v['q'] == q and k not in used):
        n += 1
        out.append({"cluster_id": f"Q{q}-{n:03d}", "q": q, "label": claims[cid]['claim'], "members": [cid]})
# Extension: Phase 1 ids above are unchanged; new claims join by id or get new ids after them.
byid = {c['cluster_id']: c for c in out}
for cid, target in JOINS.items():
    assert cid in ext, cid
    assert target in byid, target
    assert byid[target]['q'] == ext[cid]['q'], (cid, target)
    byid[target]['members'] = sorted(byid[target]['members'] + [cid])
for q in [1,2,3,4]:
    n = max(int(c['cluster_id'].split('-')[1]) for c in out if c['q'] == q)
    for cid in sorted(k for k, v in ext.items() if v['q'] == q and k not in JOINS):
        n += 1
        out.append({"cluster_id": f"Q{q}-{n:03d}", "q": q, "label": ext[cid]['claim'], "members": [cid], "added_in": "extension"})
# The Phase 1 method (hand clusters plus hand joins) is kept as results/clusters_v1.json.
json.dump(out, open('results/clusters_v1.json', 'w'), indent=1, ensure_ascii=False)
# Since Dec 23, 2026 ("One-pass, old beside it"), results/clusters.json is Claude's one-pass
# recluster of every counted commentator claim (crosscheck/recluster/claude-onepass/).
# Claims outside it (set aside, or newer than its frozen key) become groups of one, marked.
import re
D = 'crosscheck/recluster/claude-onepass'
allc = dict(claims); allc.update(ext)
key = json.load(open(f'{D}/key.json'))['batches']
one = []
placed = set()
for q in [1,2,3,4]:
    n = 0
    for line in open(f'{D}/Q{q}.txt', encoding='utf-8'):
        m = re.match(r'^G\d+\s*\|\s*([^|]*)\|\s*(.*)$', line.strip())
        if not m:
            continue
        mem = sorted(key[f'Q{q}'][x] for x in re.findall(r'c\d{3}', m.group(1)))
        for x in mem:
            assert allc[x]['q'] == q and x not in placed, x
            placed.add(x)
        n += 1
        label = m.group(2).strip() if len(mem) > 1 else allc[mem[0]]['claim']
        one.append({"cluster_id": f"Q{q}-{n:03d}", "q": q, "label": label, "members": mem, "method": "one-pass"})
    for cid in sorted(k for k, v in allc.items() if v['q'] == q and k not in placed):
        n += 1
        one.append({"cluster_id": f"Q{q}-{n:03d}", "q": q, "label": allc[cid]['claim'], "members": [cid], "method": "outside one-pass (group of one)"})
json.dump(one, open('results/clusters.json', 'w'), indent=1, ensure_ascii=False)
print(len(one), 'clusters written (one-pass);', len(out), 'Phase 1 method clusters kept in clusters_v1.json')
