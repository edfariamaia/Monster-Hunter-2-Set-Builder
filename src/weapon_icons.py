"""Add the gear icons to a game's data file: `wIcons` {weapon class: {rarity: data URI}} for the weapon tree and
the Search, and `aIcons` {armor part: {rarity: data URI}} for the Search.

  python3 -I weapon_icons.py mh3u <MonsterHunter3UDatabase/assets> src/data/mh3u.json
  python3 -I weapon_icons.py mhfu <mhfu-blacksmith repo> src/data/mhfu.json
  python3 -I weapon_icons.py mh2  <mhfu-blacksmith repo> src/data/mh2.json

MH3U: the game's own icon for each class and rarity, from the MH3U Database app (MIT).
MHFU: the game's grey class sprite from MHFU Blacksmith (MIT), tinted with its rarity colours the way that site
does (rarities 1-3 untinted). MH2 has no extracted icons: it borrows the MHFU ones (same generation, same style).
Only the rarities the game's weapons use are written.
"""
import base64, io, json, os, sys
from PIL import Image

GAME, SRC, DATA = sys.argv[1], sys.argv[2], sys.argv[3]
data = json.load(open(DATA, encoding='utf-8'))
used, aused = {}, {}
for w in data['weapons']:
    used.setdefault(w['c'], set()).add(w['r'])
for a in data['armor']:
    aused.setdefault(a['c'], set()).add(a['r'])

def uri(im, size):
    im = im.convert('RGBA')
    if size and max(im.size) != size:
        im = im.resize((size, size), Image.LANCZOS)
    im = im.quantize(colors=32, method=Image.Quantize.FASTOCTREE)
    buf = io.BytesIO(); im.save(buf, 'PNG', optimize=True)
    return 'data:image/png;base64,' + base64.b64encode(buf.getvalue()).decode()

FILE = {'Great Sword': 'great_sword', 'Longsword': 'long_sword', 'Sword and Shield': 'sword_and_shield', 'Dual Blades': 'dual_blades',
        'Hammer': 'hammer', 'Hunting Horn': 'hunting_horn', 'Lance': 'lance', 'Gunlance': 'gunlance', 'Switch Axe': 'switch_axe',
        'Light Bowgun': 'light_bowgun', 'Heavy Bowgun': 'heavy_bowgun', 'Bow': 'bow'}
AFILE3 = {'Headgear': 'head', 'Torso': 'body', 'Arms': 'arms', 'Waist': 'waist', 'Legs': 'legs'}     # MH3U Database
AFILEFU = {'Headgear': 'helmet', 'Torso': 'plate', 'Arms': 'gauntlets', 'Waist': 'waist', 'Legs': 'leggings'}   # MHFU Blacksmith
out, aout = {}, {}
if GAME == 'mh3u':
    D = os.path.join(SRC, 'icons_weapons')
    for c, rs in used.items():
        f = FILE[c]
        out[c] = {str(r): uri(Image.open(os.path.join(D, 'icons_' + f, '%s%d.png' % (f, r))), 48) for r in sorted(rs)}
    A = os.path.join(SRC, 'icons_armor')
    for c, rs in aused.items():
        f = AFILE3[c]
        aout[c] = {str(r): uri(Image.open(os.path.join(A, 'icons_' + f, '%s%d.png' % (f, r))), 48) for r in sorted(rs)}
else:
    D = os.path.join(SRC, 'apps', 'blacksmith', 'public', 'images')
    # MHFU Blacksmith's rarity tints (apps/blacksmith/src/app/globals.css); 1-3 stay as the grey sprite
    TINT = {4: '#52f152', 5: '#fd9dc8', 6: '#83c3fc', 7: '#ff9661', 8: '#fd6960', 9: '#ffc762', 10: '#bb84fb'}
    def tinted(base, r):
        im = base.copy()
        if r in TINT:
            t = tuple(int(TINT[r][i:i + 2], 16) for i in (1, 3, 5))
            px = im.load()
            for y in range(im.height):
                for x in range(im.width):
                    R, G, B, A_ = px[x, y]
                    px[x, y] = (R * t[0] // 255, G * t[1] // 255, B * t[2] // 255, A_)
        return uri(im.resize((52, 52), Image.NEAREST), None)
    for c, rs in aused.items():
        base = Image.open(os.path.join(D, AFILEFU[c] + '.png')).convert('RGBA')
        aout[c] = {str(r): tinted(base, r) for r in sorted(rs)}
    for c, rs in used.items():
        base = Image.open(os.path.join(D, FILE[c].replace('_', '-') + '.png')).convert('RGBA')
        out[c] = {}
        for r in sorted(rs):
            im = base.copy()
            if r in TINT:
                t = tuple(int(TINT[r][i:i + 2], 16) for i in (1, 3, 5))
                px = im.load()
                for y in range(im.height):
                    for x in range(im.width):
                        R, G, B, A = px[x, y]
                        px[x, y] = (R * t[0] // 255, G * t[1] // 255, B * t[2] // 255, A)
            out[c][str(r)] = uri(im.resize((52, 52), Image.NEAREST), None)
data['wIcons'] = out
data['aIcons'] = aout
open(DATA, 'w', encoding='utf-8').write(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
print('%s: %d weapon classes, %d armor parts, %d icons, %d KB' % (GAME, len(out), len(aout), sum(len(v) for v in out.values()) + sum(len(v) for v in aout.values()), len(json.dumps([out, aout])) // 1024))
