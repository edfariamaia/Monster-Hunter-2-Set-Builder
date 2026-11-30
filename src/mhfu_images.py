"""Give MHFU armor the same Fandom set renders the MH2 data already links (same set names);
variant pieces (D, S, U, X, Z...) fall back to their base set's render, marked as such.
usage: python3 -I mhfu_images.py data/mh2.json data/mhfu.json"""
import json, re, sys
m2 = json.load(open(sys.argv[1], encoding='utf-8')); fu = json.load(open(sys.argv[2], encoding='utf-8'))
by = {}
for a in m2['armor']:
    if a.get('img'):
        by.setdefault((a['c'], a['n'].lower()), a)
base = lambda n: re.sub(r'\s+(D|S|U|X|Z|G|R|\+)$', '', n).strip()
hit = fb = 0
for a in fu['armor']:
    for k in ('img', 'imgSet', 'imgSrc', 'imgFb'):
        a.pop(k, None)
    src = by.get((a['c'], a['n'].lower()))
    var = 0
    if not src and base(a['n']) != a['n']:
        src = by.get((a['c'], base(a['n']).lower())); var = 1
    if src:
        a['img'], a['imgSet'], a['imgSrc'] = src['img'], src['imgSet'], src['imgSrc']
        a['imgFb'] = 1 if (var or src.get('imgFb')) else 0
        hit += 1; fb += a['imgFb']
json.dump(fu, open(sys.argv[2], 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print('armor with image', hit, '/', len(fu['armor']), 'of which base-version', fb)
