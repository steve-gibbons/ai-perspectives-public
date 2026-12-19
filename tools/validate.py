import json, collections
cl = json.load(open('results/clusters.json'))
claims = {}
for g in 'ABCDE':
    for s in json.load(open(f'extractions/{g}.json')):
        for c in s['claims']:
            claims[c['cid']] = c['q']
cnt = collections.Counter(m for c in cl for m in c['members'])
missing = set(claims) - set(cnt); extra = set(cnt) - set(claims); dup = [k for k, v in cnt.items() if v > 1]
wrongq = [m for c in cl for m in c['members'] if claims.get(m) != c['q']]
ids = collections.Counter(c['cluster_id'] for c in cl)
print('claims', len(claims), 'assigned', sum(cnt.values()), 'missing', len(missing), 'extra', len(extra), 'dups', dup, 'wrong q', wrongq, 'dup cluster ids', [k for k,v in ids.items() if v>1])
bysrc = collections.Counter(); byq = collections.defaultdict(collections.Counter)
for c in cl:
    k = len({m.split('-')[0] for m in c['members']})
    bysrc[k] += 1; byq[c['q']][k] += 1
print('clusters by number of distinct sources (all):', dict(sorted(bysrc.items())))
for q in sorted(byq): print(f'  Q{q}:', dict(sorted(byq[q].items())), 'total', sum(byq[q].values()))
print('largest clusters:')
for c in sorted(cl, key=lambda c: -len({m.split("-")[0] for m in c['members']}))[:12]:
    print(' ', c['cluster_id'], len({m.split("-")[0] for m in c['members']}), c['label'])
