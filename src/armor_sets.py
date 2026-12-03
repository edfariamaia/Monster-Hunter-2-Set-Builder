"""Group armor pieces into sets, for the Armor tab.

None of the data sources says which set a piece belongs to, so the sets are worked out here:

1. Pieces of one set share rarity, rank, base defense and resistances (true in MH2, MHFU and MH3U).
   Inside such a group, pieces are split by the first part of their name (the "stem": Rathalos, Bone...).
2. Groups that belong together are merged: same rarity, rank and variant letter (S, U, X...),
   related stems (Hornetaur / Hornet), and no part taken twice on the same side. This also joins the
   Blademaster and Gunner halves when their defense differs (MHFU gunner armor has half defense).
3. A headpiece can be worn by both hunter types, so when a set has two (Helm and Cap) each one goes to
   the side whose other pieces share more of its skill trees.
4. Corrections from armor_set_fixes.json are applied last (see that file).

Usage: python3 -I src/armor_sets.py src/data/<game>.json [src/armor_set_fixes.json]
Writes "aSets": [[name, [head, torso, arms, waist, legs] for Blademaster, the same for Gunner or null]]
with -1 for a missing piece; null for Gunner means the pieces fit both hunter types.
"""
import collections
import json
import os
import re
import sys

PARTS = ['Headgear', 'Torso', 'Arms', 'Waist', 'Legs']
VARIANTS = {'S', 'U', 'G', 'X', 'Z', 'D', 'R', 'Prime', 'Haku', 'Ten', 'Kyoku'}


ABBREV = {}


def tidy(n):
    """MHFU names are cut to 20 letters and lose their spaces: RathianHeartGreavesU, Velociprey LeggingsS.
    MH3U shortens some words (Grand H. Koshiate): the fixes file spells them out."""
    for a, b in ABBREV.items():
        n = re.sub(r'(^|\s)' + re.escape(a) + r'(?=\s)', r'\1' + b, n)
    n = re.sub(r'\s*\((B|G)\)$', '', n)   # Training Suit (B): the side is already known
    n = re.sub(r'\s*\(', ' (', n)
    n = re.sub(r'(?<=[a-z])(?=[A-Z])', ' ', n)
    n = re.sub(r'(?<=[a-z])(Haku|Ten|Kyoku)$', r' \1', n)
    return re.sub(r'\s+', ' ', n).strip()


def split_name(n):
    t = tidy(n).split()
    var = []
    while len(t) > 1 and (t[-1] in VARIANTS or t[-1].startswith('(')):
        var.insert(0, t.pop())
    return t, ' '.join(var)


def stem_of(n):
    t, var = split_name(n)
    s = ' '.join(t[:-1]) if len(t) > 1 else t[0]
    return s, var


def key_of(stem):
    """consonant skeleton, so the cut names still match: Rthan Heart = Rathian Heart, Wht Fatalis = White Fatalis"""
    k = stem.lower().replace("'s", '')
    k = re.sub(r'[^a-z]', '', k)
    return re.sub(r'[aeiou]', '', k)


def related(a, b):
    if a == b:
        return 2
    if len(a) >= 3 and len(b) >= 3 and (a.startswith(b) or b.startswith(a) or a.endswith(b) or b.endswith(a)):
        return 1   # Chain / Chainmail, Garuga / Yian Garuga
    return 0


class Cluster:
    def __init__(self, pieces, A):
        self.p = list(pieces)
        self.A = A

    def side_parts(self):
        """part -> set of sides used ('B', 'G'; heads and both-type pieces count as '*')"""
        out = collections.defaultdict(list)
        for i in self.p:
            x = self.A[i]
            s = {'Blademaster': 'B', 'Gunner': 'G'}.get(x['hc'], '*')
            out[x['c']].append(s)
        return out

    def sides(self):
        s = set()
        for i in self.p:
            h = self.A[i]['hc']
            if h == 'Blademaster':
                s.add('B')
            elif h == 'Gunner':
                s.add('G')
        return s

    def sex(self):
        return {self.A[i].get('sex') for i in self.p} - {None}

    def fits(self, other):
        if len(self.sex() | other.sex()) > 1:
            return False   # male and female versions of a piece stay apart
        a, b = self.side_parts(), other.side_parts()
        sa, sb = self.sides(), other.sides()
        both = sa | sb
        for part in PARTS[1:]:
            for x in a.get(part, []):
                for y in b.get(part, []):
                    xs = {x} if x != '*' else (sa or {'B', 'G'})
                    ys = {y} if y != '*' else (sb or {'B', 'G'})
                    if xs & ys:
                        return False
        # headpieces fit either hunter type: at most one per side
        h = len(a.get('Headgear', [])) + len(b.get('Headgear', []))
        if h > max(1, len(both)):
            return False
        if h == 2 and len(both) == 2 and (len(sa) == 2 or len(sb) == 2) and (a.get('Headgear') and b.get('Headgear')) is not None:
            # one side already has both halves: the second head must come with nothing that collides (checked above)
            pass
        return True


def build(A, fixes=None):
    fixes = fixes or {}
    info = []
    for i, x in enumerate(A):
        stem, var = stem_of(x['n'])
        info.append((stem, key_of(stem), var))
    # 1. signature groups, split by stem
    sig = collections.defaultdict(list)
    for i, x in enumerate(A):
        d0 = x['def'][0] if x.get('def') else None
        sig[(x['r'], x.get('sex'), d0, tuple(x.get('res') or []), x.get('dmax'), info[i][2])].append(i)
    clusters = []
    for L in sig.values():
        by = collections.OrderedDict()
        for i in L:
            by.setdefault(info[i][1], []).append(i)
        cl = []
        for v in by.values():
            # one stem can hold two sets with the same stats (Velociprey Helm and Velociprey Mask):
            # a piece joins the first group with that part still free
            part = []
            for i in v:
                one = Cluster([i], A)
                for c in part:
                    if c.fits(one):
                        c.p.append(i)
                        break
                else:
                    part.append(one)
            cl.extend(part)
        clusters.extend(merge(cl, info, A))
    # 2. merge across signature groups
    groups = collections.defaultdict(list)
    for c in clusters:
        x = A[c.p[0]]
        groups[(x['r'], info[c.p[0]][2])].append(c)
    final = []
    for L in groups.values():
        final.extend(merge(L, info, A))
    final.sort(key=lambda c: min(c.p))
    return name_twins(pair([encode(c, info, A) for c in final], A), A)


def name_twins(sets, A):
    """two sets with one name: male and female versions get (Male) / (Female); otherwise
    the later ones add their head's last word (Velociprey Helm... and Velociprey Mask...)"""
    def sex(s):
        return {A[j].get('sex') for j in s[1] + (s[2] or []) if j >= 0} - {None}
    by = collections.defaultdict(list)
    for s in sets:
        by[s[0]].append(s)
    for name, L in by.items():
        if len(L) < 2:
            continue
        if len({frozenset(sex(s)) for s in L}) > 1:
            for s in L:
                x = sex(s)
                if len(x) == 1:
                    s[0] = name + ' (' + x.pop() + ')'
    by = collections.defaultdict(list)
    for s in sets:
        by[s[0]].append(s)
    for name, L in by.items():
        for s in L[1:]:
            h = s[1][0] if s[1][0] >= 0 else (s[2][0] if s[2] else -1)
            if h < 0:
                continue
            t, _ = split_name(A[h]['n'])
            if len(t) > 1 and t[-1] not in name and ' / ' not in name:
                m = re.match(r'(.*?)( \((Male|Female)\))?$', name)
                base = m.group(1).split()
                var = []
                while len(base) > 1 and base[-1] in VARIANTS:
                    var.insert(0, base.pop())
                s[0] = ' '.join(base + [t[-1]] + var) + (m.group(2) or '')
    return sets


def pair(sets, A):
    """Blademaster-only and Gunner-only sets that are each other's halves under another name
    (Yamato / Mutsu, Dianthus / Campanile): same rarity, the same parts, next to each other in the game's list."""
    def only(s, side):
        if s[2] is None:
            return False
        a, b = (s[1], s[2]) if side == 'B' else (s[2], s[1])
        return all(j < 0 for j in b) and sum(j >= 0 for j in a) >= 3
    out = []
    used = set()
    for k, s in enumerate(sets):
        if k in used:
            continue
        used.add(k)
        for side, other in (('B', 'G'), ('G', 'B')):
            if not only(s, side):
                continue
            cand = None
            first = min(j for j in (s[1] if side == 'B' else s[2]) if j >= 0)
            for m, t in enumerate(sets):
                if m == k or m in used or not only(t, other):
                    continue
                ta = t[1] if other == 'B' else t[2]
                sa = s[1] if side == 'B' else s[2]
                if [j >= 0 for j in ta] != [j >= 0 for j in sa]:
                    continue
                if A[next(j for j in ta if j >= 0)]['r'] != A[first]['r']:
                    continue
                d = abs(min(j for j in ta if j >= 0) - first)
                if cand is None or d < cand[0]:
                    cand = (d, m, ta)
            if cand and cand[0] <= 6:
                _, m, ta = cand
                used.add(m)
                b, g = (s[1], ta) if side == 'B' else (ta, s[2])
                bn, gn = (s[0], sets[m][0]) if side == 'B' else (sets[m][0], s[0])
                s = [bn + ' / ' + gn, b, g]
            break
        out.append(s)
    return out


def merge(cl, info, A):
    changed = True
    while changed:
        changed = False
        best = None
        for a in range(len(cl)):
            for b in range(a + 1, len(cl)):
                ka = {info[i][1] for i in cl[a].p}
                kb = {info[i][1] for i in cl[b].p}
                r = max(related(x, y) for x in ka for y in kb)
                if not r or not cl[a].fits(cl[b]):
                    continue
                if best is None or r > best[0]:
                    best = (r, a, b)
        if best:
            _, a, b = best
            cl[a] = Cluster(cl[a].p + cl[b].p, A)
            del cl[b]
            changed = True
    return cl


def pts(q):
    try:
        return int(q)
    except (TypeError, ValueError):
        return 0


def overlap(i, js, A):
    t = {n for n, q in A[i]['sk'] if pts(q) > 0}
    s = {n for j in js for n, q in A[j]['sk'] if pts(q) > 0}
    return len(t & s) / (len(t | s) or 1)


def encode(c, info, A):
    B, G = [-1] * 5, [-1] * 5
    sides = c.sides()
    loose = collections.defaultdict(list)   # pieces either hunter type can wear (all heads, some MH2 bodies)
    for i in c.p:
        x = A[i]
        k = PARTS.index(x['c'])
        if x['hc'] == 'Gunner':
            G[k] = i
        elif x['hc'] == 'Blademaster':
            B[k] = i
        else:
            loose[k].append(i)
    for k, L in sorted(loose.items()):
        assert len(L) <= 2, [A[i]['n'] for i in c.p]
        if len(L) == 1 or len(sides) < 2:
            # one piece: it goes to every side the set has (both when no piece names a hunter type)
            if B[k] < 0 and (not sides or 'B' in sides):
                B[k] = L[0]
            if G[k] < 0 and (not sides or 'G' in sides):
                G[k] = L[0]
            if len(L) == 2:            # two and only one side known: the second is the other half
                if sides == {'G'}:
                    B[k] = L[1]
                else:
                    G[k] = L[1]
            continue
        bb = [j for n, j in enumerate(B) if j >= 0 and n != k]
        gg = [j for n, j in enumerate(G) if j >= 0 and n != k]
        h1, h2 = L
        if overlap(h1, bb, A) + overlap(h2, gg, A) >= overlap(h2, bb, A) + overlap(h1, gg, A):
            B[k], G[k] = h1, h2
        else:
            B[k], G[k] = h2, h1
    # display name: the head's stem when there is one, else the most common stem
    first = B[0] if B[0] >= 0 else (G[0] if G[0] >= 0 else None)
    if len(c.p) == 1:
        name = A[c.p[0]]['n']
    else:
        stems = collections.Counter(info[i][0] for i in c.p)
        base = info[first][0] if first is not None else stems.most_common(1)[0][0]
        same = [info[i][0] for i in c.p if info[i][1] == key_of(base)]
        name = max(same, key=len) if same else base
        var = info[c.p[0]][2]
        if var:
            name += ' ' + var
    return [name, B, None if B == G else G]


def main():
    path = sys.argv[1]
    fx = sys.argv[2] if len(sys.argv) > 2 else os.path.join(os.path.dirname(os.path.abspath(__file__)), 'armor_set_fixes.json')
    D = json.load(open(path, encoding='utf-8'))
    game = os.path.splitext(os.path.basename(path))[0]
    fixes = {}
    if os.path.exists(fx):
        fixes = json.load(open(fx, encoding='utf-8')).get(game, {})
    ABBREV.update(fixes.get('abbrev', {}))
    sets = build(D['armor'], fixes)
    sets = apply_fixes(sets, D['armor'], fixes)
    D['aSets'] = sets
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(D, f, ensure_ascii=False, separators=(',', ':'))
    full = sum(1 for s in sets if all(j >= 0 for j in s[1]) and (s[2] is None or all(j >= 0 for j in s[2])))
    print(f'{game}: {len(sets)} sets, {full} complete')


def apply_fixes(sets, A, fixes):
    """fixes for one game:
    "abbrev": {"H.": "Hyuga"}            short words spelled out before grouping
    "rename": {"old name": "new name"}
    "define": [{"n": name, "B": [5 piece names or null], "G": [...] or null}]   a set made by hand;
              its pieces leave the sets they were in
    "move":   [[piece name, set name, "B" or "G"]]   put one piece in another set's slot
    """
    idx = {x['n']: i for i, x in enumerate(A)}
    for old, new in fixes.get('rename', {}).items():
        nth = 0
        if '#' in old:          # "name#2": the second set with that name
            old, nth = old.split('#')[0], int(old.split('#')[1])
        k = 0
        for s in sets:
            if s[0] == old:
                k += 1
                if not nth or k == nth:
                    s[0] = new

    def take(i):
        for s in sets:
            for side in (1, 2):
                if s[side] is not None:
                    s[side] = [-1 if j == i else j for j in s[side]]

    def pos_of(i):
        return next((k for k, s in enumerate(sets) if i in s[1] or (s[2] and i in s[2])), len(sets))

    for d in fixes.get('define', []):
        B = [idx[n] if n else -1 for n in d['B']]
        G = [idx[n] if n else -1 for n in d['G']] if d.get('G') else None
        at = min(pos_of(i) for i in B + (G or []) if i >= 0)
        for i in B + (G or []):
            if i >= 0:
                take(i)
        sets.insert(at, [d['n'], B, None if G == B else G])
    for n, name, side in fixes.get('move', []):
        i = idx[n]
        take(i)
        s = next(s for s in sets if s[0] == name)
        k = PARTS.index(A[i]['c'])
        if s[2] is None:          # the set fits both hunter types
            s[1][k] = i
        elif side == 'G':
            s[2][k] = i
        else:
            s[1][k] = i
        if s[1] == s[2]:
            s[2] = None
    # sets left empty by the moves go away
    return [s for s in sets if any(j >= 0 for j in s[1]) or (s[2] and any(j >= 0 for j in s[2]))]


if __name__ == '__main__':
    main()
