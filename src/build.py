"""Build the site: one page per game from the shared engine (template.html) plus that game's
config (games/<id>.json) and data (data/<id>.json), and the home page with the game picker.

usage: python3 -I build.py <src dir> <out dir>
To add a game: write its data in the same shape as data/mh2.json, add games/<id>.json, rebuild.
"""
import json, os, sys

SRC, OUT = sys.argv[1], sys.argv[2]
tpl = open(os.path.join(SRC, 'template.html'), encoding='utf-8').read()
home = open(os.path.join(SRC, 'home.html'), encoding='utf-8').read()
order = json.load(open(os.path.join(SRC, 'games', 'order.json'), encoding='utf-8'))
dump = lambda o: json.dumps(o, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')

cards = []
for gid in order:
    game = json.load(open(os.path.join(SRC, 'games', gid + '.json'), encoding='utf-8'))
    data = json.load(open(os.path.join(SRC, 'data', gid + '.json'), encoding='utf-8'))
    page = (tpl.replace('__TITLE__', game['short'] + ' · Monster Hunter Set Builder')
               .replace('__GAME__', dump(game))
               .replace('__DATA__', dump(data)))
    os.makedirs(os.path.join(OUT, gid), exist_ok=True)
    open(os.path.join(OUT, gid, 'index.html'), 'w', encoding='utf-8').write(page)
    cards.append({'id': gid, 'name': game['name'], 'short': game['short'], 'sub': game.get('sub', ''),
                  'year': game.get('year', ''), 'blurb': game.get('blurb', ''),
                  'counts': {k: len(data[k]) for k in ('weapons', 'armor', 'items')}})
    print(gid, round(len(page) / 1e6, 2), 'MB')
open(os.path.join(OUT, 'index.html'), 'w', encoding='utf-8').write(home.replace('__GAMES__', dump(cards)))
# shared look for every page (rebuild it with: python3 -I theme/build_theme.py theme.css)
import shutil
shutil.copyfile(os.path.join(SRC, 'theme.css'), os.path.join(OUT, 'theme.css'))
