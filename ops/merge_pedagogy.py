"""Merge the pedagogy and priority outputs into data/data.json (one-off, Dec 2026)."""
import json, glob, re, sys

D = json.load(open('data/data.json'))
BY = {i['id']: i for i in D['iniziative']}
DG = {d['id']: d for d in D['dg']}
PR = {p['id']: p for p in D['priorita']}
log = []
acr = dict(D.get('acronimi', {}))

def add_acr(src):
    for k, v in src.items():
        k = k.strip(); v = (v or '').strip()
        if len(k) < 2 or not v or not re.search(r'[A-Z]', k) or k == 'IRINI':
            continue
        if k not in acr:
            acr[k] = v

for f in sorted(glob.glob('ops/pedagogy_*.json')):
    P = json.load(open(f))
    for cid, c in P.get('cards', {}).items():
        i = BY.get(cid)
        if not i:
            log.append(f'{f}: unknown card {cid}'); continue
        old = i.get('target', [])
        new = c.get('target', [])
        if [t['v'] for t in old] == [t['v'] for t in new]:
            i['target'] = [{'v': t['v'], 't': t['t']} for t in new]
        elif new:
            log.append(f'{f}: {cid} target v mismatch, kept old')
        if c.get('background'):
            i['background'] = c['background']
        if c.get('lettura'):
            i['lettura'] = c['lettura']
        va = (c.get('verifica_add') or '').strip()
        if va:
            i['verifica'] = (i.get('verifica', '') + ' ' + va).strip()
    for dg, H in P.get('dg_head', {}).items():
        d = DG.get(dg)
        if d and [h['v'] for h in d['head']] == [h['v'] for h in H]:
            d['head'] = [{'v': h['v'], 't': h['t']} for h in H]
        else:
            log.append(f'{f}: dg_head {dg} mismatch')
    add_acr(P.get('acronyms', {}))

for f in sorted(glob.glob('ops/priorities_*.json')):
    P = json.load(open(f))
    for pid, p in P.get('priorities', {}).items():
        q = PR[pid]
        for k in ('overview', 'target', 'documenti', 'temi', 'verifica'):
            if p.get(k):
                q[k] = p[k]
        tids = {t['id'] for t in p.get('temi', [])}
        for cid, t in p.get('assegna', {}).items():
            if cid in BY and t in tids:
                BY[cid]['tema'] = t
            else:
                log.append(f'{f}: bad assignment {cid}->{t}')
    add_acr(P.get('acronyms', {}))

# dedupe identical targets (merged cards)
for i in D['iniziative']:
    seen, out = set(), []
    for t in i.get('target', []):
        if t['v'] in seen:
            log.append(f"dedup {i['id']} {t['v']}"); continue
        seen.add(t['v']); out.append(t)
    i['target'] = out

D['acronimi'] = dict(sorted(acr.items()))
json.dump(D, open('data/data.json', 'w'), ensure_ascii=False, indent=1)
print('\n'.join(log)); print('acronyms', len(acr))
missing = [i['id'] for i in D['iniziative'] if not i.get('background')]
print('cards without background:', missing)
