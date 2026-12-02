"""Add the wiki's Quests section (`quests`) to a game's data file.

  python3 -I convert_quests.py mhfu <mhfu-blacksmith repo> src/data/mhfu.json
  python3 -I convert_quests.py mh3u <MonsterHunter3UDatabase/assets> src/data/mh3u.json

Run it after the game's convert_*.py and convert_*_wiki.py: it reads their item and monster lists
and only adds or replaces the `quests` key. Each quest:

  id, h (hub key, as in the game config's `hubs`), rk (LR/HR/G or null), st (stars as the game shows them),
  n (name), j (Japanese name), loc (map), tod (Day/Night), goal, cl (client), ds (description), fail,
  t (time limit, minutes), fee, z (reward money), pen (penalty), hrp (HR points), urg (urgent),
  mon: [[monster index, target, quantity, hp, attack, defense, status, [mini, silver, gold]%, intruder]],
  sm: [[monster index, total, endless]] small monsters, sup: [[item index, amount]] supplies,
  rw: [[kind, draws, label, [[item index, amount, chance %]]]] reward tables.
Fields a source doesn't have are left out.
"""
import glob, json, os, re, sqlite3, sys

GAME, SRC, DATA = sys.argv[1], sys.argv[2], sys.argv[3]
data = json.load(open(DATA, encoding='utf-8'))
items, monsters = data['items'], data['monsters']
MON_BY_NAME = {m['n']: k for k, m in enumerate(monsters)}
quests = []

if GAME == 'mhfu':
    D = os.path.join(SRC, 'data')
    J = lambda p: json.load(open(os.path.join(D, p), encoding='utf-8'))
    en, ja = J('strings/en.json'), J('strings/ja.json')
    name = lambda kind, i: (en.get(kind) or {}).get(str(i))
    jname = lambda kind, i: (ja.get(kind) or {}).get(str(i), '')
    # item ids -> indexes, as convert_mhfu.py builds the item list (game id order, unnamed items skipped)
    IDX, k = {}, 0
    for x in sorted(J('items.json')['items'], key=lambda x: x['id']):
        n = name('item', x['id'])
        if not n:
            continue
        assert items[k]['n'] == n, 'item list does not match the data file: rerun convert_mhfu.py first'
        IDX[x['id']] = k
        k += 1
    MON = {int(m['id']): k for k, m in enumerate(monsters)}
    HUBS = [('village', 'village', None), ('low-rank', 'guild', 'low-rank'), ('high-rank', 'guild', 'high-rank'),
            ('g-rank', 'guild', 'g-rank')]
    def hub_key(hub, rank):
        for s, h, r in HUBS:
            if h == hub and (r is None or r == rank):
                return s
        return hub
    clean = lambda s: re.sub(r'[ \t]*\n[ \t]*', ' ', s or '').strip()
    # conditional tables: what triggers them isn't in the quest files (see mhfu-extract's README, "Reward tables")
    def cond_label(c, q):
        if c == 1:
            return 'Extra reward: probably for slaying the elder dragon instead of repelling it (not confirmed)'
        if 0x28 <= c <= 0x32:
            return 'Extra reward: probably for a fast clear time (not confirmed)'
        if 0xf9 <= c <= 0x101:
            return 'Extra reward %d of 5: probably depends on how many monsters were slain (not confirmed)' % ((0x101 - c) // 2 + 1)
        if 0x10c <= c <= 0x119:
            return 'Points tier %d of 14: probably the reward for that many points (not confirmed)' % (0x119 - c + 1)
        return 'Extra reward (condition not known)'
    Q = []
    for f in sorted(glob.glob(os.path.join(D, 'quests', '*.json'))):
        Q += json.load(open(f, encoding='utf-8'))['quests']
    for q in Q:
        if 30001 <= q['id'] <= 30090:          # hidden quests, as convert_mhfu.py skips them
            continue
        h = hub_key(q['hub'], q.get('rank'))
        st = q.get('stars') or 0
        rk = {'low-rank': 'LR', 'high-rank': 'HR', 'g-rank': 'G'}.get(q.get('rank'))
        if h == 'village' and rk == 'G':        # the Village's one 'g-rank' quest is a 9★ village quest
            rk = 'HR'
        if rk == 'G' and h != 'village' and st > 8:   # G Rank stars are stored as 9-11; the game shows G★1-3
            st -= 8
        o = {'id': q['id'], 'h': h, 'rk': rk, 'st': st, 'n': name('quest', q['id']) or 'Quest %d' % q['id'],
             'j': jname('quest', q['id']), 'loc': name('map', q.get('map')) or '',
             'goal': clean(name('quest_goal', q['id'])), 'cl': clean(name('quest_client', q['id'])),
             'ds': clean(name('quest_details', q['id'])), 'fail': ' or '.join(x.strip() for x in (name('quest_fail', q['id']) or '').split('\n') if x.strip()),
             't': q.get('time_limit_minutes'), 'fee': q.get('fee'), 'z': q.get('reward'), 'pen': q.get('penalty'),
             'hrp': q.get('clear_points')}
        if q.get('urgent'):
            o['urg'] = 1
        tg = (q.get('target') or {}).get('monster')
        mon = []
        for lm in q.get('large_monsters') or []:
            if lm['monster'] not in MON:
                continue
            mu, cc = lm.get('multipliers') or {}, lm.get('crown_chances') or {}
            row = [MON[lm['monster']], 1 if lm['monster'] == tg else 0, lm.get('quantity') or 1,
                   mu.get('hp'), mu.get('attack'), mu.get('defense'), mu.get('status'),
                   [cc.get('mini', 0), cc.get('silver', 0), cc.get('gold', 0)] if cc else None, 0]
            if not any(r[0] == row[0] and r[3:7] == row[3:7] for r in mon):
                mon.append(row)
        # a quest whose goal names a monster the target field doesn't (e.g. "Hunt all large monsters") still marks it
        for r in mon:
            if monsters[r[0]]['n'].lower() in o['goal'].lower() or 'all large' in o['goal'].lower():
                r[1] = 1
        if mon:
            o['mon'] = mon
        sm = [[MON[s['monster']], s.get('total_quantity') or 0, 1 if s.get('endless') else 0]
              for s in q.get('small_monsters') or [] if s['monster'] in MON]
        if sm:
            o['sm'] = sm
        sup = {}
        for s in q.get('supplies') or []:      # the box lists some items once per stack: add them up
            if s['item'] in IDX:
                sup[IDX[s['item']]] = sup.get(IDX[s['item']], 0) + (s.get('amount') or 1)
        if sup:
            o['sup'] = [[i, a] for i, a in sup.items()]
        rw = []
        for t in q.get('reward_tables') or []:
            lst = [[IDX[x['item']], x.get('amount') or 1, x.get('chance') or 0] for x in t['items'] if x['item'] in IDX]
            if not lst:
                continue
            if t['kind'] == 'main':
                rw.append(['main', t.get('draws'), 'Main reward', lst])
            elif t['kind'] == 'extra':
                rw.append(['extra', 1, 'Extra reward (always given)', lst])
            else:
                rw.append(['cond', None, cond_label(t.get('condition'), q), lst])
        if rw:
            o['rw'] = rw
        quests.append(o)
    credit = 'MHFU Blacksmith'

elif GAME == 'mh3u':
    db = sqlite3.connect(os.path.join(SRC, 'mh3u.sqlite'))
    db.row_factory = sqlite3.Row
    Q = lambda sql: db.execute(sql).fetchall()
    # item ids -> indexes, as convert_mh3u.py writes them (checked by name)
    IDX = {}
    for k, r in enumerate(Q("select _id,name from items where type not in ('Weapon','Armor','Decoration') order by _id")):
        assert items[k]['n'] == r['name'], 'item list does not match the data file: rerun convert_mh3u.py first'
        IDX[r['_id']] = k
    MON = {r['_id']: MON_BY_NAME[r['name']] for r in Q("select _id, name from monsters") if r['name'] in MON_BY_NAME}
    LOC = {r['_id']: r['name'] for r in Q("select * from locations")}
    HUB = {'Village': 'Village', 'Port': 'Port', 'DLC': 'Event'}
    def qrank(hub, st):          # same as convert_mh3u_wiki.py
        if hub == 'Village':
            return 'LR' if st <= 5 else 'HR'
        return 'LR' if st <= 2 else 'HR' if st <= 5 else 'G'
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import mh3u_quest_fixes as QFIX                   # source corrections, shared with convert_mh3u.py
    QMAP = QFIX.quests(Q("select * from quests order by _id"))
    rewards, appear = {}, {}
    for r in QFIX.rewards(Q("select * from quest_rewards order by _id"), QMAP, {x['name']: x['_id'] for x in Q("select _id,name from items")}):
        rewards.setdefault(r['quest_id'], []).append(r)
    for r in Q("select * from monster_to_quest order by _id"):
        appear.setdefault(r['quest_id'], []).append(r)
    for q in QMAP.values():
        st = int(q['stars']) if str(q['stars']).isdigit() else 0
        goal = q['goal'] or ''
        tg = set(re.findall(r'\[([^\]]+)\]', goal))
        o = {'id': q['_id'], 'h': HUB.get(q['hub'], q['hub']), 'rk': qrank(q['hub'], st), 'st': st, 'n': q['name'],
             'loc': LOC.get(q['location_id'], ''), 'goal': goal.replace('[', '').replace(']', ''),
             't': q['time_limit'], 'fee': q['fee'], 'z': q['reward'], 'hrp': q['hrp']}
        if q['location_time']:
            o['tod'] = q['location_time']
        if q['type'] in ('Key', 'Urgent'):
            o['key' if q['type'] == 'Key' else 'urg'] = 1
        mon = []
        for r in appear.get(q['_id'], []):
            if r['monster_id'] not in MON:
                continue
            k = MON[r['monster_id']]
            if any(x[0] == k for x in mon):
                continue
            n = monsters[k]['n']
            mon.append([k, 1 if n in tg or 'all large' in goal.lower() else 0, 1, None, None, None, None, None,
                        1 if r['unstable'] == 'yes' else 0])
        if mon:
            o['mon'] = mon
        main, sub = [], []
        for r in rewards.get(q['_id'], []):
            if r['item_id'] in IDX:
                (main if r['reward_slot'] == 'Main' else sub).append([IDX[r['item_id']], r['stack_size'], r['percentage']])
        rw = []
        # the database's 'Main' and 'Secondary' lists are Kiranico's "Main Reward A" and "Main Reward B"
        if main:
            rw.append(['main', None, 'Main reward A', main])
        if sub:
            rw.append(['mainb', None, 'Main reward B', sub])
        if rw:
            o['rw'] = rw
        quests.append(o)
    credit = 'MH3U Database'
else:
    sys.exit('game must be mhfu or mh3u')

data['quests'] = quests
open(DATA, 'w', encoding='utf-8').write(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
print('%s: %d quests from %s, %d with rewards, %d reward rows' % (
    GAME, len(quests), credit, sum(1 for q in quests if q.get('rw')), sum(len(t[3]) for q in quests for t in q.get('rw', []))))
