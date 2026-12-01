"""Add what the Wiki needs to src/data/mhfu.json, from the MHFU Blacksmith data
(github.com/vallode/mhfu-blacksmith, MIT):
  - `monsters`: every monster with its stats, drops and quests;
  - `itemIcons` + each item's `ic`: the game's item icon (shape tinted with its colour);
  - `combos` + `comboBooks`: the Combination List and the Books of Combos' success bonus.
Weapons, armor and the rest of each item stay exactly as convert_mhfu.py made them. Item references
reuse convert_mhfu.py's item order (game item id order, unnamed items skipped), checked by name.

usage: python3 -I convert_mhfu_wiki.py <mhfu-blacksmith repo> <src/data/mhfu.json> [fandom_images.json]
"""
import base64, glob, io, json, os, re, sys
from PIL import Image

REPO, DATA = sys.argv[1], sys.argv[2]
IMAGES = sys.argv[3] if len(sys.argv) > 3 else None
SRC = os.path.join(REPO, 'data')
ICONS = os.path.join(REPO, 'apps', 'blacksmith', 'public', 'images', 'monsters')
J = lambda p: json.load(open(os.path.join(SRC, p), encoding='utf-8'))
en, ja = J('strings/en.json'), J('strings/ja.json')
name = lambda kind, i: en.get(kind, {}).get(str(i))
jname = lambda kind, i: (ja.get(kind, {}) or {}).get(str(i), '')

def slugify(v):  # same as convert_mhfu.py and the Blacksmith site (lib/slug.ts)
    v = v.lower().strip()
    v = re.sub(r"(?<!\s)(?!\w)'(?=\w)", '-', v)
    v = re.sub(r'\s&\s', ' ', v)
    v = re.sub(r"['\"()]", '', v)
    v = re.sub(r'\.\s', '-', v)
    v = re.sub(r'[\s,.&]', '-', v)
    for a, b in (('ä', 'a'), ('ö', 'o'), ('ü', 'u'), ('á', 'a')):
        v = v.replace(a, b)
    return v.replace('+', '-plus')

data = json.load(open(DATA, encoding='utf-8'))
items = data['items']

# ---- item ids -> indexes, exactly as convert_mhfu.py builds the item list
ITEMS_JSON = J('items.json')
IDX, k = {}, 0
for x in sorted(ITEMS_JSON['items'], key=lambda x: x['id']):
    n = name('item', x['id'])
    if not n:
        continue
    if k >= len(items) or items[k]['n'] != n:
        sys.exit('item list does not match the data file at %d (%r): rerun convert_mhfu.py first' % (k, n))
    IDX[x['id']] = k
    k += 1

# ---- item icons: the disc's grey sprite for the item's shape, multiplied by its palette colour
SPRITES = os.path.join(REPO, 'apps', 'blacksmith', 'public', 'images')
PALETTE = ITEMS_JSON['colors']
icon_uris = {}
def item_icon(shape, color):
    key = '%d-%d' % (shape, color)
    if key not in icon_uris:
        p = os.path.join(SPRITES, 'item-%d.png' % shape)
        if not os.path.exists(p):
            return None
        im = Image.open(p).convert('RGBA')
        tint = tuple(int(PALETTE[color][i:i + 2], 16) for i in (1, 3, 5))
        r, g, b, a = im.split()
        r = r.point(lambda v: v * tint[0] // 255); g = g.point(lambda v: v * tint[1] // 255); b = b.point(lambda v: v * tint[2] // 255)
        buf = io.BytesIO()
        Image.merge('RGBA', (r, g, b, a)).save(buf, 'PNG', optimize=True)
        icon_uris[key] = 'data:image/png;base64,' + base64.b64encode(buf.getvalue()).decode()
    return key
for x in ITEMS_JSON['items']:
    if x['id'] in IDX and x.get('icon') is not None and x.get('color') is not None:
        key = item_icon(x['icon'], x['color'])
        if key:
            items[IDX[x['id']]]['ic'] = key
data['itemIcons'] = icon_uris
# item category for the wiki's Type filter, from the shape of the game's item icon
ICON_KIND = {24: 'cons', 35: 'cons', 51: 'cons',
             0: 'tool', 1: 'tool', 2: 'tool', 6: 'tool', 7: 'tool', 11: 'tool', 13: 'tool', 16: 'tool', 17: 'tool', 19: 'tool',
             21: 'tool', 29: 'tool', 30: 'tool', 36: 'tool', 38: 'tool', 49: 'tool',
             26: 'ammo', 50: 'ammo',
             9: 'mon', 14: 'mon', 23: 'mon', 31: 'mon', 32: 'mon', 52: 'mon', 54: 'mon',
             10: 'bone', 28: 'bone', 27: 'ore', 25: 'ore', 55: 'ore',
             12: 'plant', 15: 'plant', 18: 'plant', 4: 'bug', 20: 'bug', 5: 'fish', 3: 'meat',
             34: 'coin', 37: 'coin', 43: 'deco'}
# items whose icon is shared with another kind (monster sacs use the potion bottle, charms the pill, and so on)
NAME_KIND = {'Deodorant': 'cons', 'Map': 'cons', 'Portable Spit': 'cons', 'Mini Whetstone': 'cons', 'Ration': 'cons',
             'Powercharm': 'tool', 'Armorcharm': 'tool', 'Powertalon': 'tool', 'Armortalon': 'tool', 'Tranquilizer': 'tool',
             'Dung Bomb': 'tool', 'Net': 'tool', 'Wyvern Stone': 'mon', 'Rathian Ruby': 'mon', 'Rathalos Ruby': 'mon',
             'Huskberry': 'plant', 'Honey': 'plant', 'Screamer': 'mon', 'ShakalakaTreasre': 'other', 'ShakalakaTreasr+': 'other', 'ShakaInheritance': 'other'}
for x in ITEMS_JSON['items']:
    if x['id'] in IDX and x.get('icon') is not None:
        it = items[IDX[x['id']]]
        k = ICON_KIND.get(x['icon'], 'other')
        if k == 'cons' and re.search(r'Sac$|Fluid$|Broth$|Essence$|Extract$|Pwdr$', it['n']):
            k = 'mon'
        it['k'] = NAME_KIND.get(it['n'], k)

# ---- combinations, in the order of the in-game Combination List
CB = J('combinations.json')
combos = []
for c in sorted(CB['combinations'], key=lambda c: c['number']):
    ing = [IDX[i] for i in c['ingredients'] if i in IDX]
    if c['result'] not in IDX or len(ing) != len(c['ingredients']):
        continue
    flag = 'a' if c.get('alchemy') else 'b' if c.get('bomb') else 't' if c.get('trap') else ''
    combos.append([c['number'], ing, IDX[c['result']], c['success_rate'], [[q['amount'], q['chance']] for q in c['quantity']], flag])
data['combos'] = combos
data['comboBooks'] = {'items': [IDX[b] for b in CB['books'] if b in IDX], 'bonus': CB['book_bonus']}

# ---- Felyne Kitchen (the disc's tables, read by mhfu-extract; see its tables/kitchen.ts)
KT = J('kitchen.json')
def kname(n):          # the game's 20-character names, spaced out again: "FelyneMartialArts[H]" -> "Felyne Martial Arts [Hi]"
    n = re.sub(r'\[H\]$', '[Hi]', re.sub(r'\[L\]$', '[Lo]', n))
    n = re.sub(r'(?<=[a-z])(?=[A-Z\[])', ' ', n)
    return n.replace('Knock- Out', 'Knock-Out')
KCAT_FIX = {'Vegetble': 'Vegetable'}
# each category's icon, as an item's (shape, palette colour): Meat, Vegetable, Fish, Bran, Fruit, Milk, Drink
KCAT_ICON = [(3, 1), (15, 2), (5, 3), (18, 4), (18, 7), (24, 0), (24, 7)]
kcats = [KCAT_FIX.get(en['kitchen_category'][str(c['id'])], en['kitchen_category'][str(c['id'])]) for c in KT['categories']]
STATS = {'attack': 'Attack', 'defense': 'Defense', 'health': 'Health', 'stamina': 'Stamina', 'fire_res': 'Fire Res',
         'water_res': 'Water Res', 'thunder_res': 'Thunder Res', 'dragon_res': 'Dragon Res', 'ice_res': 'Ice Res'}
data['kitchen'] = {
    'cats': kcats,
    'catIc': [item_icon(a, b) for a, b in KCAT_ICON],
    # per number of chefs: price, the 16 ingredients [name, category], the 28 meals [catA, catB, [[stat, value]...], tasteIdx]
    'tiers': [{'chefs': t['chefs'], 'price': t['price'],
               'ing': [[en['kitchen_ingredient'][str(i['id'])], i['category']] for i in KT['ingredients'] if i['chefs'] == t['chefs']],
               'meals': [[m['categories'][0], m['categories'][1], [[STATS[e['stat']], e['value']] for e in m['effects']], m['taste']] for m in t['meals']]}
              for t in KT['tiers']],
    'tastes': [en['kitchen_taste'][str(i)] for i in range(len(en['kitchen_taste']))],
    'skills': [[kname(en['kitchen_skill'][str(sk['id'])]), en['kitchen_skill_description'].get(str(sk['id']), '')] for sk in KT['skills']],
    'levels': [[l['level'], l['xp'], l['menu_size'], l['chance_multiplier']] for l in KT['levels']],
    'aff': KT['affinity_chances'],          # base chance by affinity 0-6, out of 10000 before the level multiplier (%)
    'patterns': [p['chances'] for p in KT['skill_patterns']],
}
# ---- skill and Felyne skill descriptions (mhfu_skill_text.json, written from the Fandom MHFU skill pages)
TXT = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'mhfu_skill_text.json'), encoding='utf-8'))
info, nodesc = {}, []
for tree, acts in data['skills'].items():
    t = TXT['skills'].get(tree)
    if not t:
        nodesc.append(tree); continue
    # [full name, what the tree does, {activation name: its effect}] -- kept apart from data['skills'] (the builder reads that)
    info[tree] = [t['name'], t['d'], {a[1]: t['e'][a[1]] for a in acts if a[1] in t['e']}]
data['skillInfo'] = info
for x in data['kitchen']['skills']:
    x.append(TXT['felyne'].get(re.sub(r' \[(Hi|Lo)\]$', '', x[0]), ''))
print('skill trees without text: %s; Felyne skills without an effect line: %s' % (', '.join(nodesc) or 'none',
      ', '.join(x[0] for x in data['kitchen']['skills'] if not x[2]) or 'none'))
print('kitchen: %d categories, %d tiers, %d skills (%d without text)' % (len(kcats), len(KT['tiers']), len(KT['skills']),
      sum(1 for x in data['kitchen']['skills'] if not x[1])))

TYPE = {'flying-wyvern': 'Flying Wyvern', 'bird-wyvern': 'Bird Wyvern', 'piscine-wyvern': 'Piscine Wyvern',
        'elder-dragon': 'Elder Dragon', 'carapaceon': 'Carapaceon', 'pelagus': 'Pelagus', 'herbivore': 'Herbivore',
        'lynian': 'Lynian', 'neopteron': 'Neopteron'}
HUBS = [('village', 'village', None), ('low-rank', 'guild', 'low-rank'), ('high-rank', 'guild', 'high-rank'),
        ('g-rank', 'guild', 'g-rank'), ('training-school', 'training-school', None),
        ('treasure-hunting', 'treasure-hunting', None)]
def hub_slug(hub, rank):
    for s, h, r in HUBS:
        if h == hub and (r is None or r == rank):
            return s
    return hub
hidden = lambda qid: 30001 <= qid <= 30090      # same hidden quests convert_mhfu.py skips
# the source writes ranks as 'low rank' (large monsters) or 'low-rank' (small ones); the early-quest tables as '1-2 star' (+ ' guild'/' rank')
RANK = {'low rank': 'LR', 'high rank': 'HR', 'g rank': 'G', '1 2 star': '1-2★', '1 2 star guild': '1-2★', '1 2 star rank': '1-2★'}
rank_key = lambda rk: RANK.get(re.sub(r'[-\s]+', ' ', rk.strip().lower()), rk)
HZ = ['cut', 'bash', 'shot', 'fir', 'wtr', 'thn', 'ice', 'drg', 'ko']
num = lambda v: int(float(v)) if str(v).strip() not in ('', '-', 'None') else 0

def icon_uri(slug, mtype):
    for f in (slug, mtype):
        p = os.path.join(ICONS, f + '.png')
        if os.path.exists(p):
            return 'data:image/png;base64,' + base64.b64encode(open(p, 'rb').read()).decode()
    return None

images = json.load(open(IMAGES, encoding='utf-8')) if IMAGES else {}

# ---- quests: where each large monster appears, with that quest's multipliers
quests = []
for f in sorted(glob.glob(os.path.join(SRC, 'quests', '*.json'))):
    quests += json.load(open(f, encoding='utf-8'))['quests']
appear = {}
for q in quests:
    if hidden(q['id']):
        continue
    hs = hub_slug(q['hub'], q.get('rank'))
    st = q.get('stars') or 0
    # the quest's rank as the game files give it; the Village has no G Rank (its one 'g-rank' quest is a 9★ village quest)
    rc = {'low-rank': 'LR', 'high-rank': 'HR', 'g-rank': 'G'}.get(q.get('rank'))
    if hs == 'village' and rc == 'G':
        rc = 'HR'
    if rc == 'G' and hs != 'village' and st > 8:   # G Rank stars are stored as 9-11; the game shows G★1-3
        st -= 8
    qn = name('quest', q['id']) or ('Quest %d' % q['id'])
    loc = name('map', q.get('map')) or ''
    tgt = q.get('target') or {}
    for lm in q.get('large_monsters') or []:
        m = lm.get('monster')
        mu = lm.get('multipliers') or {}
        cc = lm.get('crown_chances') or {}
        row = [hs, st, qn, loc, mu.get('hp'), mu.get('attack'), mu.get('defense'), mu.get('status'),
               [cc.get('mini', 0), cc.get('silver', 0), cc.get('gold', 0)], q['id'],
               1 if tgt.get('monster') == m else 0, lm.get('quantity') or 1, rc,
               re.sub(r'\s+', ' ', name('quest_goal', q['id']) or '').strip()]
        lst = appear.setdefault(m, [])
        if not any(r[9] == q['id'] for r in lst):   # one row per quest
            lst.append(row)

# ---- monsters
MOVED = {('carapaceon', 'plum-daimyo-hermitaur'): 'plum-d-hermitaur',
         ('carapaceon', 'terra-shogun-ceanataur'): 'terra-s-ceanataur'}
def tol(t, poison=False):
    if not t:
        return None
    keys = ['initial', 'increase', 'recovery', 'recovery_time'] + (['damage', 'damage_interval', 'total_time'] if poison else ['duration'])
    return [t.get(x) or 0 for x in keys]

out, missing_icon = [], []
for f in sorted(glob.glob(os.path.join(SRC, 'monsters', '*.json'))):
    cat = os.path.basename(f)[:-5]
    for m in json.load(open(f, encoding='utf-8'))['monsters']:
        mn = name('monster', m['id'])
        if not mn:
            continue
        sl = MOVED.get((cat, slugify(mn)), slugify(mn))
        ic = icon_uri(sl, cat)
        if not os.path.exists(os.path.join(ICONS, sl + '.png')):
            missing_icon.append(mn)
        o = {'id': m['id'], 'n': mn, 'j': jname('monster', m['id']), 'd': name('monster_description', m['id']) or '',
             't': TYPE.get(cat, cat.replace('-', ' ').title()), 'slug': sl, 'ic': ic, 'hp': m.get('base_hp') or 0}
        if m.get('small'):
            o['sm'] = 1
        if m.get('base_size'):
            o['sz'] = m['base_size']
        if m.get('crowns'):
            c = m['crowns']
            o['cr'] = [c['mini'], c['silver'], c['gold']]
        o['hz'] = [[p[:1].upper() + p[1:]] + [num(v.get(x)) for x in HZ] for p, v in (m.get('hitzones') or {}).items()]
        if m.get('flinch_thresholds'):
            o['fl'] = m['flinch_thresholds']
        if m.get('breaks'):
            o['br'] = [[b['name'][:1].upper() + b['name'][1:], b.get('flinches'), b.get('damage'),
                        1 if b.get('all_parts') else 0, b.get('below_hp')] for b in m['breaks']]
        t = m.get('tolerances') or {}
        o['tol'] = {'poison': tol(t.get('poison'), True), 'paralysis': tol(t.get('paralysis')),
                    'sleep': tol(t.get('sleep')), 'ko': tol(t.get('ko'))}
        for x in ('roar', 'wind', 'tremor'):
            if m.get(x):
                o[x] = m[x]
        dr = {}
        for rk, srcs in (m.get('drops') or {}).items():
            rows = []
            for part, drops in srcs.items():
                lst = [[IDX[d['item']], num(str(d.get('chance', '0')).rstrip('%')), d.get('amount') or 1]
                       for d in drops if d['item'] in IDX]
                if lst:
                    rows.append([part[:1].upper() + part[1:], lst])
            if rows:
                dr.setdefault(rank_key(rk), []).extend(rows)
        if dr:
            o['dr'] = dr
        if m['id'] in appear:
            o['q'] = appear[m['id']]
        # ranks it can be hunted in, for the wiki's rank filter: from its drop tables and the rank of every quest it appears in
        rks = {'LR' if k == '1-2★' else k for k in dr} & {'LR', 'HR', 'G'}
        rks |= {q[12] for q in o.get('q', []) if q[12]}
        o['rk'] = [r for r in ('LR', 'HR', 'G') if r in rks]
        im = images.get(mn)
        if im:
            o['img'] = im          # [fandom file path, game label]
        out.append(o)

out.sort(key=lambda o: (o.get('sm', 0), o['n']))
data['monsters'] = out

# ---- each breakable part's hitzone rows (src/break_hitzones.json lists the ones whose names differ)
def link_breaks(monsters, game):
    bh = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'break_hitzones.json'), encoding='utf-8'))[game]
    key = lambda s: re.sub(r'[^a-z0-9]', '', s.lower())
    for m in monsters:
        if not m.get('br'):
            continue
        rows = []
        for st in ([h[1] for h in m['hzs']] if m.get('hzs') else [m.get('hz') or []]):
            for r in st:
                if r[0] not in rows:
                    rows.append(r[0])
        over = bh.get(m['n'], {})
        for b in m['br']:
            if b[0] in over:
                got = over[b[0]]
                bad = [x for x in got if x not in rows]
                if bad:
                    raise SystemExit('%s: break %s points at missing hitzone %s' % (m['n'], b[0], bad))
            else:
                k = key(b[0])
                got = [r for r in rows if key(r) in (k, k.rstrip('s'), k + 's') or r.lower().startswith((b[0].lower() + '-', b[0].lower() + ' ('))]
            b[5:] = [got]
        unmatched = [b[0] for b in m['br'] if not b[5]]
        if unmatched:
            print('no hitzone row for', m['n'], unmatched)
link_breaks(data['monsters'], 'mhfu')
s = json.dumps(data, ensure_ascii=False, separators=(',', ':'))
open(DATA, 'w', encoding='utf-8').write(s)
print('%d monsters (%d large), %d with quests, %d with images; icon fell back to the type icon for: %s; %d items with icons (%d icons)'
      % (len(out), sum(1 for o in out if not o.get('sm')), sum(1 for o in out if o.get('q')),
         sum(1 for o in out if o.get('img')), ', '.join(missing_icon) or 'none', sum(1 for i in items if i.get('ic')), len(icon_uris)))
