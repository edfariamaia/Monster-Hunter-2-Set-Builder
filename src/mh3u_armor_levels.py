"""Armor upgrade levels for MH3U.

The MH3U database (dbooga/MonsterHunter3UDatabase) has only each piece's defense at level 1 and at its
highest level. The level-by-level table (defense, the Armor Sphere each level takes and its zenny cost)
comes from MH3G@Wiki (https://w.atwiki.jp/mh3g/), the Japanese wiki for Monster Hunter 3G, the Japanese
release of MH3U: the tables of each armor series page, saved in mh3u_armor_levels.json as
[page id, page title, [[part, Japanese piece name]], [[defense from Lv2 up, sphere per level, zenny per level]]].

Pieces are matched by their Japanese name (from the database). A table is used only when its first and last
defense agree with the database (level 1 and highest level); the others are listed and left without levels.

Writes into each matched piece of data/mh3u.json:
  def: defense at every level (Lv1 first), sl: the slots repeated for every level,
  lv:  [[level, zenny, [[sphere item, 1]]]] for Lv2 up, the format MH2 already uses.

Usage: python3 -I src/mh3u_armor_levels.py src/data/mh3u.json <mh3u.sqlite> [src/mh3u_armor_levels.json]
"""
import json
import os
import sqlite3
import sys
import unicodedata

SPHERES = {'鎧玉': 'Armor Sphere', '上鎧玉': 'Armor Sphere+', '尖鎧玉': 'Adv Armor Sphere',
           '堅鎧玉': 'Hrd Armor Sphere', '重鎧玉': 'Hvy Armor Sphere', '真鎧玉': 'Tru Armor Sphere'}


def main():
    data_path, db_path = sys.argv[1], sys.argv[2]
    lv_path = sys.argv[3] if len(sys.argv) > 3 else os.path.join(os.path.dirname(os.path.abspath(__file__)), 'mh3u_armor_levels.json')
    D = json.load(open(data_path, encoding='utf-8'))
    A, I = D['armor'], D['items']
    item = {x['n']: k for k, x in enumerate(I)}
    sphere = {jp: item[en] for jp, en in SPHERES.items()}
    db = sqlite3.connect(db_path)
    def nk(x):   # the wiki and the database differ in full-width letters (ヘリオスＺ / ヘリオスZ) and spaces
        return unicodedata.normalize('NFKC', x or '').replace(' ', '').replace('　', '')
    jp = {}
    for n, j in db.execute("select name, jpn_name from items where type='Armor'"):
        jp.setdefault(nk(j), []).append(n)
    by_name = {}
    for k, a in enumerate(A):
        by_name.setdefault(a['n'], []).append(k)
    tables = json.load(open(lv_path, encoding='utf-8'))['series']
    done, bad, missing = set(), [], []
    for pid, title, pieces, ups in tables:
        for part, name in pieces:
            name = nk(name)
            if not jp.get(name):
                missing.append((title, name))
            for en in jp.get(name, []):
                for k in by_name.get(en, []):
                    if k in done:
                        continue
                    a = A[k]
                    base, top = a['def'][0], a.get('dmax')
                    # a page can hold more than one table: take the one that ends at this piece's highest defense
                    fit = []
                    for u in ups:
                        if u[0] and int(u[0][0]) == base:     # some pages start their table at Lv1
                            u = [u[0][1:], u[1][1:], u[2][1:]]
                        if u[0] and int(u[0][-1]) == top and int(u[0][0]) > base:
                            fit.append(u)
                    if not fit:
                        bad.append((title, name, en, base, top, [u[0][-1] if u[0] else None for u in ups]))
                        continue
                    defs, sph, cost = fit[0]
                    full = [base] + [int(x) for x in defs]
                    a['def'] = full
                    a['sl'] = [a['sl'][0] if a.get('sl') else 0] * len(full)
                    a['lv'] = [[n + 2, int(cost[n]), [[sphere[sph[n]], 1]]] for n in range(len(defs))]
                    done.add(k)
    # a piece the wiki misspells (グリーブ for グリーヴ) or leaves out takes the table of a piece of its own set
    # (see armor_sets.py) with the same rarity, price and defense at Lv1 and at the top
    borrowed = []
    for name, b, g in D.get('aSets', []):
        P = [j for j in b + (g or []) if j >= 0]
        for k in P:
            a = A[k]
            if k in done or not (a.get('dmax') or 0) > a['def'][0]:
                continue
            src = next((j for j in P if j in done and A[j]['r'] == a['r'] and A[j].get('p') == a.get('p')
                        and A[j]['def'][0] == a['def'][0] and A[j]['def'][-1] == a['dmax']), None)
            if src is None:
                continue
            a['def'] = list(A[src]['def'])
            a['sl'] = [a['sl'][0] if a.get('sl') else 0] * len(a['def'])
            a['lv'] = json.loads(json.dumps(A[src]['lv']))
            done.add(k)
            borrowed.append((a['n'], A[src]['n']))
    print(f'{len(borrowed)} pieces took the table of a piece of their set')
    D['armor'] = A
    json.dump(D, open(data_path, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    left = [a['n'] for k, a in enumerate(A) if k not in done and (a.get('dmax') or 0) > a['def'][0]]
    print(f'{len(done)} pieces with levels; {len(left)} upgradable pieces without a table')
    for b in bad:
        print('  defense does not match, skipped:', b)
    for m in missing[:30]:
        print('  wiki piece not in the database:', m)
    if left:
        print('  no table:', ', '.join(left[:60]))


if __name__ == '__main__':
    main()
