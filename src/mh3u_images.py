"""Attach Fandom render paths (found with the wiki's own API, saved in mh3u_fandom_images.json)
to MH3U armor and weapons. Armor: the set's MH3U render for the same variant and hunter type,
else the base set's (marked), else the same set's MHGU render. Weapons: the weapon page's image.
usage: python3 -I mh3u_images.py mh3u_fandom_images.json data/mh3u.json"""
import json, re, sys
from urllib.parse import unquote
F = json.load(open(sys.argv[1], encoding='utf-8')); D = json.load(open(sys.argv[2], encoding='utf-8'))
# checked in a browser: these do not load, or are the wiki's logo placeholder rather than a render
BAD = {'0/01/MH3U-Sword_and_Shield_Render_052.png', 'b/bc/Wiki.png'}
F['wp'] = {k: v for k, v in F['wp'].items() if v not in BAD}
F['ap'] = {k: v for k, v in F['ap'].items() if v not in BAD}
norm = lambda s: re.sub(r'[^a-z0-9]', '', s.lower())
VAR = r'(S|X|U|Z|G)'
def parse(label):
    """'Arzuros S Armor (Blademaster)' / 'MH3U_Agnaktor_X_Armor_Gunner' -> (set, variant, hunter)"""
    t = unquote(label).replace('_', ' ')
    t = re.sub(r'\.(png|jpg|jpeg)$', '', t, flags=re.I)
    t = re.sub(r'^(MH3U|MHGU|MH3)[ :-]+', '', t).replace('(MH3U)', '').strip()
    hc = 'Gunner' if re.search(r'gunner', t, re.I) else 'Blademaster' if re.search(r'blade', t, re.I) else None
    m = re.match(r'(.+?)\s+(?:' + VAR + r'\s+)?Arm(?:o|ou)r', t)
    if not m:
        return None
    return norm(m.group(1)), m.group(2) or '', hc
cands = {}
def put(path, label, src):
    p = parse(label)
    if p:
        cands.setdefault((p[0], p[1]), []).append((p[2], path, src))
for t, path in F['ap'].items():
    put(path, t, 'MH3U')
for path in F['u'] + F['ar']:
    put(path, path.split('/')[-1], 'MH3U')
for path in F['g']:
    put(path, path.split('/')[-1], 'MHGU')
def pick(setk, var, hc, src):
    best = None
    for h, path, s in cands.get((setk, var), []):
        if s != src:
            continue
        score = 2 if h == hc else 1 if h is None or hc is None else 0
        if best is None or score > best[0]:
            best = (score, path)
    return best[1] if best and best[0] > 0 else None
hit = fb = gu = 0
for a in D['armor']:
    for k in ('img', 'imgSet', 'imgSrc', 'imgFb'):
        a.pop(k, None)
    n = a['n']
    m = re.match(r'(.+?)\s+\S+(?:\s+' + VAR + r')?$', n)
    if not m:
        continue
    setname, var = m.group(1), m.group(2) or ''
    hc = a['hc'] or 'Blademaster'
    for src, v, mark in (('MH3U', var, 0), ('MH3U', '', 1), ('MHGU', var, 0), ('MHGU', '', 1)):
        if mark and not var:
            continue
        path = pick(norm(setname), v, hc, src)
        if path:
            a['img'], a['imgSet'], a['imgSrc'], a['imgFb'] = path, (setname + (' ' + v if v else '') + ' Armor'), src, mark
            hit += 1; fb += mark; gu += src == 'MHGU'
            break
wn = 0
for w in D['weapons']:
    w.pop('img', None)
    path = F['wp'].get(w['n'])
    if path:
        w['img'] = path; w['imgSrc'] = 'MH3U' if 'MH3U' in path else path.split('/')[-1].split('-')[0]; wn += 1
json.dump(D, open(sys.argv[2], 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print('armor with image', hit, '/', len(D['armor']), '(base version', fb, ', MHGU art', gu, ') weapons with image', wn, '/', len(D['weapons']))
