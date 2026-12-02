"""Corrections to the MH3U Database's quests, used by convert_mh3u.py (item sources) and convert_quests.py (Quests).

Checked against Kiranico (kiranico.com/en/mh3u/quest) and the Monster Hunter Wiki's MH3U Event Quests list
(monsterhunterwiki.org/wiki/MH3U/Quests/Event_Quests); each fix is one where the source disagrees with them.
"""
NAMES = {'Motlet Crew': 'Motley Crew'}                          # typo in the source
VALUES = {'Gathering of Songbirds': {'fee': 770, 'reward': 8800}}   # Kiranico and the Monster Hunter Wiki agree
# rewards the source leaves out (quest, slot, item name, amount, chance %)
ADD_REWARDS = [('Island Egg Hunt', 'Main', 'Exquisite Meat', 1, 100)]


def quests(rows):
    """quest rows (sqlite) -> {_id: dict} with the names and values fixed"""
    out = {}
    for r in rows:
        q = dict(r)
        q['name'] = NAMES.get(q['name'], q['name'])
        q.update(VALUES.get(q['name'], {}))
        out[q['_id']] = q
    return out


def rewards(rows, qmap, item_id_by_name):
    """quest_rewards rows -> list of dicts, fixed:
    - six Event quests have a 'Secondary' (Main Reward B) list of one 100% item that repeats one of their 'Main'
      items; Kiranico gives those quests no B list, so it is dropped
    - ADD_REWARDS are added"""
    rows = [dict(r) for r in rows]
    by_q = {}
    for r in rows:
        by_q.setdefault(r['quest_id'], []).append(r)
    drop = set()
    for qid, L in by_q.items():
        A = [r for r in L if r['reward_slot'] == 'Main']
        B = [r for r in L if r['reward_slot'] != 'Main']
        if len(B) == 1 and B[0]['percentage'] == 100 and any(a['item_id'] == B[0]['item_id'] and a['stack_size'] == B[0]['stack_size'] for a in A):
            drop.add(id(B[0]))
    out = [r for r in rows if id(r) not in drop]
    names = {q['name']: k for k, q in qmap.items()}
    for qn, slot, item, amount, pct in ADD_REWARDS:
        if qn in names and item in item_id_by_name:
            out.append({'quest_id': names[qn], 'item_id': item_id_by_name[item], 'reward_slot': slot, 'stack_size': amount, 'percentage': pct})
    return out
