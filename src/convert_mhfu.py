"""Convert the MHFU Blacksmith data (github.com/vallode/mhfu-blacksmith, MIT) into the
Set Builder game format (the same shape the MH2 data uses).

usage: python3 -I convert_mhfu.py <path to mhfu-blacksmith/data> <out.json>
"""
import json, re, sys, glob, os
from datetime import datetime, timezone

SRC, OUT = sys.argv[1], sys.argv[2]
J = lambda p: json.load(open(os.path.join(SRC, p), encoding='utf-8'))
en = J('strings/en.json')
ja = J('strings/ja.json')

def name(kind, i):
    return en.get(kind, {}).get(str(i))
def jname(kind, i):
    return (ja.get(kind, {}) or {}).get(str(i), '')

def slugify(v):
    v = v.lower().strip()
    v = re.sub(r"(?<!\s)(?!\w)'(?=\w)", '-', v)
    v = re.sub(r'\s&\s', ' ', v)
    v = re.sub(r"['\"()]", '', v)
    v = re.sub(r'\.\s', '-', v)
    v = re.sub(r'[\s,.&]', '-', v)
    for a, b in (('ä', 'a'), ('ö', 'o'), ('ü', 'u'), ('á', 'a')):
        v = v.replace(a, b)
    return v.replace('+', '-plus')

RANK = {'low-rank': 'LR', 'high-rank': 'HR', 'g-rank': 'G'}
RANK_LABEL = {'low-rank': 'Low Rank', 'high-rank': 'High Rank', 'g-rank': 'G Rank'}
HUBS = [('village', 'village', None), ('low-rank', 'guild', 'low-rank'), ('high-rank', 'guild', 'high-rank'),
        ('g-rank', 'guild', 'g-rank'), ('training-school', 'training-school', None), ('treasure-hunting', 'treasure-hunting', None)]
def hub_slug(hub, rank):
    for s, h, r in HUBS:
        if h == hub and (r is None or r == rank):
            return s
    return hub
hidden = lambda qid: 30001 <= qid <= 30090

# ---------------------------------------------------------------- items
it = J('items.json')['items']
it.sort(key=lambda x: x['id'])
IDX = {}
items = []
for x in it:
    n = name('item', x['id'])
    if not n:
        continue
    IDX[x['id']] = len(items)
    o = {'n': n, 'j': jname('item', x['id']), 'r': x.get('rarity') or 1, 's': (x.get('price') or 0) // 10,   # the disc's item price is the buy value; selling pays a tenth
         
         'mx': x.get('carry'), 'wu': 'items/' + slugify(n) + '/'}
    if n.lower() == 'dummy':
        o['un'] = 1
    items.append(o)

def mats(lst):
    out = []
    for m in lst or []:
        if m['item'] in IDX:
            out.append([IDX[m['item']], m['amount']])
    return out or None

def add(i, key, row):
    if i in IDX:
        items[IDX[i]].setdefault(key, []).append(row)

# ------------------------------------------------------------ quests
quests = []
for f in sorted(glob.glob(os.path.join(SRC, 'quests', '*.json'))):
    quests += json.load(open(f, encoding='utf-8'))['quests']
qby = {q['id']: q for q in quests}
KIND = {'main': 'Main', 'conditional': 'Sub/condition', 'extra': 'Extra'}
for q in quests:
    if hidden(q['id']):
        continue
    hs = hub_slug(q['hub'], q.get('rank'))
    nm = name('quest', q['id']) or ('Quest %d' % q['id'])
    st = q.get('stars') or 0
    if hs == 'g-rank' and st > 8:
        st -= 8
    loc = name('map', q.get('map')) or ''
    seen = set()
    for t in q.get('reward_tables') or []:
        for r in t.get('items') or []:
            key = (r['item'], t['kind'], r['chance'], r['amount'])
            if key in seen:
                continue
            seen.add(key)
            rc = '%s · %s%% ×%s' % (KIND.get(t['kind'], t['kind']), r['chance'], r['amount'])
            add(r['item'], 'q', [hs, loc, st, nm, '', rc, 'quests/%s/%d/' % (hs, q['id'])])
    if any(True for _ in (q.get('supplies') or [])):
        for s in q['supplies']:
            if s['item'] in IDX:
                items[IDX[s['item']]]['su'] = 1

# ------------------------------------------------------------ monsters
MOVED = {('carapaceon', 'plum-daimyo-hermitaur'): 'plum-d-hermitaur',
         ('carapaceon', 'terra-shogun-ceanataur'): 'terra-s-ceanataur'}
for f in sorted(glob.glob(os.path.join(SRC, 'monsters', '*.json'))):
    cat = os.path.basename(f)[:-5]
    for m in json.load(open(f, encoding='utf-8'))['monsters']:
        mn = name('monster', m['id'])
        if not mn:
            continue
        sl = slugify(mn)
        sl = MOVED.get((cat, sl), sl)
        url = 'monsters/%s/%s/' % (cat, sl)
        for rk, srcs in (m.get('drops') or {}).items():
            for part, drops in srcs.items():
                label = part[:1].upper() + part[1:]
                for d in drops:
                    p = str(d.get('chance', '')).rstrip('%')
                    rkk = rk.strip().lower().replace(' ', '-')
                    add(d['item'], 'c', [mn, url, RANK.get(rkk, rk), label, p])

# ------------------------------------------------------------ gathering
KINDS = {'gather': 'Gathering point', 'mine': 'Mining point', 'bug': 'Bug point'}
groups = {}
for L in J('gathering.json')['layouts']:
    by = {}
    for qid in L.get('quests') or []:
        q = qby.get(qid)
        if not q or hidden(qid):
            continue
        g = RANK.get(q.get('rank')) or hub_slug(q['hub'], q.get('rank'))
        by.setdefault(g, []).append(qid)
    for g, ids in by.items():
        groups.setdefault((g, L['map']), []).append((L, ids))
for (g, mp), uses in groups.items():
    uses.sort(key=lambda u: -len(u[1]))
    L = uses[0][0]          # the layout most quests on this map and rank use
    mname = name('map', mp) or ('Map %s' % mp)
    found = {}
    for a in L['areas']:
        for nd in a['nodes']:
            for x in nd['items']:
                if x['chance'] <= 0:
                    continue
                k = (x['item'], a['area'], nd['kind'])
                found[k] = max(found.get(k, 0), x['chance'])
    for (iid, area, kind), ch in sorted(found.items(), key=lambda z: (z[0][1], z[0][2])):
        add(iid, 'g', [mname, g, 'Camp' if area == 0 else 'Area %d' % area, KINDS.get(kind, kind), '%s%%' % ch])

# farm
for p in J('farm.json')['points']:
    spot = (p.get('spot') or '').capitalize()
    for x in p['items']:
        if x['chance'] > 0:
            add(x['item'], 'g', ['Pokke Farm', 'Farm', spot, 'Gathers %s–%s' % (p.get('gathers'), p.get('most_gathers')), '%s%%' % x['chance']])

# ------------------------------------------------------------ shops / combos / trades
for sh in J('shops.json')['shops']:
    cur = 'pts' if sh.get('currency') == 'points' else 'z'
    for x in sh['items']:
        add(x['item'], 'sh', ['Pokke', sh['name'], x['price']] + ([] if cur == 'z' else ['pts']))
        if cur == 'z' and x['item'] in IDX and isinstance(x.get('price'), (int, float)):
            o = items[IDX[x['item']]]
            o['b'] = min(o.get('b') or 10**9, x['price'])
cb = J('combinations.json')
for c in cb['combinations']:
    ing = [IDX[i] for i in c['ingredients'] if i in IDX]
    if len(ing) != len(c['ingredients']) or c['result'] not in IDX:
        continue
    qty = '/'.join(str(x['amount']) for x in c.get('quantity') or [{'amount': 1}])
    add(c['result'], 'cf', [ing, qty, c.get('success_rate')])
vt = J('veggie-trades.json')
for e in vt['elders']:
    loc = ', '.join(name('map', m) or '' for m in e['maps'])
    for t in e['trades']:
        got = [IDX[t[k]] for k in ('common', 'rare') if t.get(k) in IDX]
        for g in set(got):
            pass
        if t['give'] in IDX:
            for k in ('common', 'rare'):
                if t.get(k) in IDX:
                    add(t[k], 't', [loc + ' (give ' + items[IDX[t['give']]]['n'] + ')', [IDX[t['give']]]])

# tidy: drop duplicate rows
for o in items:
    for k in ('q', 'c', 'g', 'sh', 'cf', 't'):
        if k in o:
            seen, out = set(), []
            for r in o[k]:
                s = json.dumps(r)
                if s not in seen:
                    seen.add(s); out.append(r)
            o[k] = out

# ------------------------------------------------------------ weapons
CLASS = {'great-sword': 'Great Sword', 'long-sword': 'Longsword', 'sword-and-shield': 'Sword and Shield',
         'dual-blades': 'Dual Blades', 'hammer': 'Hammer', 'hunting-horn': 'Hunting Horn', 'lance': 'Lance',
         'gunlance': 'Gunlance', 'light-bowgun': 'Light Bowgun', 'heavy-bowgun': 'Heavy Bowgun', 'bow': 'Bow'}
ORDER = list(CLASS)
MULT = {'great-sword': 4.8, 'long-sword': 4.8, 'sword-and-shield': 1.4, 'dual-blades': 1.4, 'hammer': 5.2,
        'hunting-horn': 5.2, 'lance': 2.3, 'gunlance': 2.3, 'light-bowgun': 1.2, 'heavy-bowgun': 1.2, 'bow': 1.2}
NOTE = {'w': 'white', 'r': 'red', 'b': 'blue', 'g': 'green', 'y': 'yellow', 'p': 'purple', 'c': 'cyan', 'o': 'orange'}
AMMO = {'Normal S': 'normal', 'Pierce S': 'pierce', 'Pellet S': 'pellet', 'Crag S': 'crag', 'Clust S': 'clust',
        'RecovS': 'recover', 'PoisnS': 'poison', 'Para S': 'para', 'SleepS': 'sleep', 'Flame S': 'flame',
        'Water S': 'water', 'ThunderS': 'thunder', 'Freeze S': 'freeze', 'Dragon S': 'dragon', 'Tranq S': 'tranq',
        'Paint S': 'paint', 'Demon S': 'demon', 'Armor S': 'armor'}
SHOT = {'Rapd': 'Rapid', 'Sctr': 'Scatter', 'Prce': 'Pierce'}
COAT = {'closerng': 'close range', 'paralysis': 'para', 'poison': 'poison', 'sleep': 'sleep', 'power': 'power', 'paint': 'paint'}
ELEM_OK = {'Fire', 'Water', 'Thunder', 'Ice', 'Dragon', 'Poison', 'Paralysis', 'Sleep'}

def cum(arr):
    out, t = [], 0
    for v in arr:
        t += v; out.append(t)
    return out

rows = []
for t in ORDER:
    table = 'ranged' if t in ('bow', 'light-bowgun', 'heavy-bowgun') else 'melee'
    for w in J('weapons/%s.json' % t)['weapons']:
        rows.append((t, table, w))
WIDX = {}
for k, (t, table, w) in enumerate(rows):
    WIDX[(table, w['id'])] = k
weapons = []
for t, table, w in rows:
    n = name(table, w['id']) or '?'
    s = {'atk': w.get('attack'), 'dmg': round((w.get('attack') or 0) / MULT[t]), 'sl': w.get('slots') or 0}
    aff = str(w.get('affinity') or '0').rstrip('%')
    try:
        s['aff'] = int(aff)
    except ValueError:
        s['aff'] = 0
    if isinstance(w.get('bonus'), (int, float)) and w['bonus']:
        s['def'] = w['bonus']
    els = [e for e in (w.get('elements') or []) if e.get('name') in ELEM_OK and isinstance(e.get('attack'), (int, float))]
    if els:
        s['el'], s['ev'] = els[0]['name'], els[0]['attack']
        if len(els) > 1:
            s['el2'], s['ev2'] = els[1]['name'], els[1]['attack']
    if w.get('sharpness'):
        s['sh'] = [cum(w['sharpness']), cum(w.get('sharpness_plus') or w['sharpness'])]
    if w.get('notes'):
        s['notes'] = [NOTE.get(x, x) for x in w['notes']]
    if w.get('shelling'):
        s['shell'] = '%s Lv%s' % (w['shelling']['type'], w['shelling']['level'])
    if t.endswith('bowgun'):
        s['reload'], s['recoil'] = w.get('reload'), w.get('recoil')
        am = {}
        for grp in ('ammo', 'status_ammo', 'element_ammo', 'misc_ammo'):
            for a in w.get(grp) or []:
                key = AMMO.get(a['name'], a['name'].lower())
                am[key] = [c if c else '-' for c in a['capacity']]
        s['ammo'] = am
        if w.get('rapid_fire'):
            rf = w['rapid_fire']
            s['rapid'] = ', '.join(rf) if isinstance(rf, list) else str(rf)
        if w.get('max_attack'):
            s['maxatk'] = w['max_attack']
    if t == 'bow':
        s['charge'] = ['%s %s' % (SHOT.get(x['name'], x['name']), x['level']) for x in w.get('shots') or []]
        s['coat'] = [COAT.get(c, c) for c in w.get('coatings') or []]
    imp = w.get('improve_from')
    parents = [p for p in (imp if isinstance(imp, list) else [imp]) if p is not None]
    # a weapon with several parents keeps the first as its tree parent (as the Blacksmith tree does)
    frm = WIDX.get((table, parents[0])) if parents else None
    other_parents = [WIDX[(table, p)] for p in parents[1:] if (table, p) in WIDX]
    o = {'c': CLASS[t], 'n': n, 'j': jname(table, w['id']), 'r': w.get('rarity') or 1,
         'p': (w.get('improve_cost') if frm is not None and w.get('improve_cost') else w.get('create_cost')) or 0,
         'f': mats(w.get('create_mats')), 'u': mats(w.get('improve_mats')), 'from': frm, 's': s,
         'wu': 'blacksmith/%s/%s/' % (t, slugify(n))}
    if w.get('create_mats') and frm is not None and w.get('create_cost'):
        o['fp'] = w['create_cost']
    if n.lower().startswith('dummy'):
        o['dev'] = 1          # unused debug entries on the disc
    if other_parents:
        o['from2'] = other_parents
    alt = mats(w.get('alternative_create_mats'))
    if alt:
        o['fa'] = alt
    weapons.append(o)

# ------------------------------------------------------------ skills
sk_names = {}
skills = {}
for sk in J('skills.json')['skills']:
    tree = name('skill', sk['id'])
    if not tree:
        continue
    sk_names[sk['id']] = tree
    acts = []
    for a in sk['skills']:
        nm = en['skill_activation'].get('%s:%s' % (sk['id'], a['points']))
        if nm:
            acts.append([a['points'], nm, ''])
    if acts:
        skills[tree] = sorted(acts, key=lambda x: -x[0])
for k, v in en['skill'].items():
    sk_names.setdefault(int(k), v)

# ------------------------------------------------------------ armor
SLOT = [('helmet', 'Headgear'), ('plate', 'Torso'), ('gauntlets', 'Arms'), ('waist', 'Waist'), ('leggings', 'Legs')]
armor = []
for f, c in SLOT:
    A = J('armor/%s.json' % f)['armor']
    # slugs follow the Blacksmith rule: same-name pieces in a slot+rank get their sex appended
    cnt = {}
    for a in A:
        k = (a.get('rank'), slugify(name(f, a['id']) or ''))
        cnt[k] = cnt.get(k, 0) + 1
    for a in A:
        n = name(f, a['id'])
        if not n:
            continue
        sl = slugify(n)
        sex = (a.get('sex') or '').strip()
        if cnt[(a.get('rank'), sl)] > 1 and sex.lower() in ('male', 'female'):
            sl += '-' + sex.lower()
        hc = a.get('hunter_type') or ''
        o = {'c': c, 'n': n, 'j': jname(f, a['id']), 'r': a.get('rarity') or 1, 'p': a.get('create_cost') or 0,
             'f': mats(a.get('create_mats')), 'lv': None, 'ul': None,
             'sex': sex if sex in ('Male', 'Female') else None,
             'hc': hc if hc in ('Blademaster', 'Gunner') else None,
             'from': None, 'def': [a.get('defence') or 0], 'dmax': a.get('max_defence'),
             'sl': [a.get('slots') or 0],
             'res': [a.get('fire_res', 0), a.get('water_res', 0), a.get('thunder_res', 0), a.get('ice_res', 0), a.get('dragon_res', 0)],
             'sk': [[sk_names.get(x['skill'], '?'), x['amount']] for x in a.get('skills') or []],
             'rk': RANK.get(a.get('rank'), a.get('rank')),
             'wu': 'armorsmith/%s/%s/%s/' % (f, a.get('rank'), sl)}
        armor.append(o)

# ------------------------------------------------------------ decorations
decos = []
for d in J('decorations.json')['decorations']:
    n = name('item', d['id']) or name('decoration', d['id'])
    if not n:
        continue
    decos.append({'n': n, 'j': jname('item', d['id']), 'r': d.get('rarity') or 1, 'p': d.get('create_cost') or 0,
                  'sl': d.get('slots') or 1,
                  'sk': [[sk_names.get(x['skill'], '?'), ('+' if x['points'] > 0 else '') + str(x['points'])] for x in d['skills']],
                  'f': mats(d.get('create_mats')), 'fa': mats(d.get('alternative_create_mats')),
                  'wu': 'decorations/' + slugify(n) + '/'})

data = {'items': items, 'weapons': weapons, 'armor': armor, 'decos': decos, 'skills': skills,
        'meta': {'source': 'https://github.com/vallode/mhfu-blacksmith', 'extracted': datetime.now(timezone.utc).isoformat()}}
json.dump(data, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print({k: len(v) for k, v in data.items() if isinstance(v, (list, dict))})
