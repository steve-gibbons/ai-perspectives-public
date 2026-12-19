import os
import json, sys, collections
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__))))
from multi import MULTI
claims = {}
for g in 'ABCDE':
    for s in json.load(open(f'extractions/{g}.json')):
        for c in s['claims']:
            claims[c['cid']] = c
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
json.dump(out, open('results/clusters.json', 'w'), indent=1, ensure_ascii=False)
print(len(out), 'clusters written')
