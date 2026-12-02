# Quest Board theme (preview E5): Quest Board on the Archive (A) background, new cork, sparse one-off imperfections of many kinds,
# per-card random placement (no visible cycles), tidy monster page.
import os, sys, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from assets import url, grain, emblem_svg, ornament
from assets2 import *
from themes2 import T, paper
from themes3 import wax, ink
from themes4 import theme_e2
import fonts as make

GREEN = ('#4a6a3a', '#2c4a22', '#16260e')
COL = {'red': ('#ffb09f', '#b3261e', '#4a0b07'), 'brass': ('#fff3c4', '#b88a1e', '#4a3207'),
       'blue': ('#b8d4ff', '#2d5fa8', '#0c2147'), 'iron': ('#e9e2d0', '#6b645a', '#2a2620')}
PIN = {k: f'radial-gradient(circle at 42% 38%,{a} 0,{b} 3.4px,{c} 6px,transparent 6.6px)' for k, (a, b, c) in COL.items()}
N = 110  # more than the longest monster list

def _png(name):
    import base64
    p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'img', name)
    return 'url(data:image/png;base64,' + base64.b64encode(open(p, 'rb').read()).decode() + ')'

def img_stamp(sel, img, w, h, pos, rot, op=.86):
    return (f'{sel}{{content:"";position:absolute;z-index:2;width:{w}px;height:{h}px;left:auto;right:auto;top:auto;bottom:auto;{pos};'
            f'background:{img} center/contain no-repeat;transform:rotate({rot:.1f}deg);opacity:{op};mix-blend-mode:multiply;'
            f'border:0;outline:0;padding:0;border-radius:0;box-shadow:none;font-size:0;-webkit-mask:none;mask:none;pointer-events:none}}')

def cards(S='.mcards>.mcard.mcard', stamps=True, every=None):
    """notices pinned to the board: rotation, offset, paper tone, torn edge, at most one imperfection, pins and
    (with stamps) a stamp. every=K repeats the K looks for longer lists (nth-of-type(Kn+i))."""
    out = []
    tally = {}
    for i in range(1, (every or N) + 1):
        r = random.Random(7000 + i * 31)
        sel = f'{S}:nth-of-type({every}n+{i})' if every else f'{S}:nth-of-type({i})'
        d = [f'--r:{r.uniform(-2.3, 2.3):.2f}deg', f'--y:{r.uniform(-4, 10):.0f}px', f'--x:{r.uniform(-5, 5):.0f}px',
             f'--pp:{r.choices(["#ead6ab", "#e2c896", "#f1e2bf", "#d9bb84", "#cfaa6e"], [3, 3, 3, 2, 1])[0]}']
        clip = torn(1000 + i, r.uniform(3, 7))
        # one imperfection at most, often none
        kind = r.choices(['none', 'ring', 'blot', 'crumple', 'fold', 'notch', 'water', 'burn', 'foxing', 'crease', 'tape', 'holes', 'finger', 'tick'],
                         [46, 5, 4, 5, 5, 4, 4, 3, 4, 4, 3, 3, 3, 3])[0]
        tally[kind] = tally.get(kind, 0) + 1
        imp = None
        px, py = f'{r.uniform(5, 70):.0f}%', f'{r.uniform(10, 95):.0f}%'
        if kind == 'ring':
            imp = f'{url(ring_v(i, r.choice(["full", "broken", "double", "drip"])))} {px} {py}/{r.randint(90, 160)}px auto no-repeat'
        elif kind == 'blot':
            imp = f'{url(blot_v(i))} {px} {py}/{r.randint(26, 50)}px auto no-repeat'
        elif kind == 'crumple':
            c = r.choice(['br', 'bl'])
            imp = f'{url(crumple_corner(i, c))} {"right" if c[1] == "r" else "left"} bottom/{r.randint(110, 150)}px auto no-repeat'
        elif kind == 'fold':
            c = r.choice(['bl', 'br', 'tl']); sz = r.randint(20, 34)
            clip = torn_cut(1000 + i, 4, 34, c, sz); imp = flap(c, sz)
        elif kind == 'notch':
            clip = torn_notch(1000 + i, 4, 40, r.choice(['top', 'bottom']), r.uniform(20, 80), r.uniform(6, 12), r.uniform(7, 13))
        elif kind == 'water':
            imp = f'{url(water_stain(i))} {px} {py}/{r.randint(150, 230)}px auto no-repeat'
        elif kind == 'burn':
            side = r.choice(['0%', '100%'])
            imp = f'radial-gradient(ellipse 34px {r.randint(40, 70)}% at {side} {r.randint(30, 70)}%,rgba(60,28,8,.55),rgba(110,55,15,.22) 55%,transparent)'
        elif kind == 'foxing':
            imp = f'{url(foxing(i))} {px} {py}/{r.randint(110, 170)}px auto no-repeat'
        elif kind == 'crease':
            a = r.choice([r.uniform(20, 70), r.uniform(110, 160)])
            imp = f'linear-gradient({a:.0f}deg,transparent 49.4%,rgba(90,50,15,.2) 50%,rgba(255,250,230,.35) 50.7%,transparent 52%)'
        elif kind == 'tape':
            imp = f'{url(tape_scrap(i))} {r.choice(["left", "right"])} {r.choice(["top", "bottom"])}/{r.randint(70, 100)}px auto no-repeat'
        elif kind == 'holes':
            imp = f'{url(pinholes(i))} {r.uniform(25, 70):.0f}% 2px/80px auto no-repeat'
        elif kind == 'finger':
            imp = f'{url(fingerprint(i))} {px} {py}/{r.randint(46, 66)}px auto no-repeat'
        elif kind == 'tick':
            imp = f'{url(ink_tick(i))} {r.uniform(4, 30):.0f}% {r.uniform(70, 96):.0f}%/{r.randint(30, 44)}px auto no-repeat'
        if imp:
            d.append(f'--imp:{imp}')
        out.append(f'{sel}{{{";".join(d)};clip-path:{clip}}}')
        # pins: a centred one, or two holding both sides
        a, b = r.choice(list(PIN)), r.choice(list(PIN))
        pt = f'{r.uniform(4, 11):.0f}px'
        if r.random() < .5:
            pc = r.uniform(34, 62)
            out.append(f'{sel}::before{{content:"";position:absolute;z-index:3;top:{pt};left:calc({pc:.0f}% - 6px);right:auto;width:13px;height:13px;margin:0;border-radius:0;background:{PIN[a]} center/13px 13px no-repeat;box-shadow:none;filter:drop-shadow(1px 3px 2px rgba(0,0,0,.45))}}')
        else:
            l, rr = r.uniform(5, 20), r.uniform(5, 22)
            out.append(f'{sel}::before{{content:"";position:absolute;z-index:3;top:{pt};left:{l:.0f}%;right:{rr:.0f}%;width:auto;height:13px;margin:0;border-radius:0;background:{PIN[a]} left center/13px 13px no-repeat,{PIN[b]} right center/13px 13px no-repeat;box-shadow:none;filter:drop-shadow(1px 3px 2px rgba(0,0,0,.45))}}')
        if not stamps:
            continue
        # stamp: often none; kinds and positions vary
        sk = r.choices(['none', 'quest', 'approved', 'complete', 'complete_r', 'guild', 'wax', 'waxg', 'qs', 'failed', 'rosette'], [52, 10, 6, 5, 3, 3, 0, 0, 13, 4, 6])[0]
        top = f'{r.uniform(4, 54):.0f}%'; right = f'{r.uniform(4, 16):.0f}px'; rot = r.uniform(-24, 24); fs = r.choice(['.68rem', '.76rem', '.84rem', '.92rem'])
        pos = f'right:{right};top:{top}'
        if sk == 'quest':
            out.append(ink(f'{sel}:has(.mweak)::after', 'HUNT', pos, rot=rot, size=fs, color='#b3261e'))
            out.append(ink(f'{sel}:not(:has(.mweak))::after', 'SLAY', pos, rot=rot, size=fs, color='#7a4a12'))
            out.append(ink(f'{sel}.qcard::after', 'QUEST', pos, rot=rot, size=fs, color='#b3261e'))   # quest notices (Quests tab)
        elif sk == 'approved':
            out.append(ink(f'{sel}::after', 'APPROVED', pos, rot=rot, size='.6rem', color='#9a1e17', shape='round'))
        elif sk == 'complete':
            out.append(ink(f'{sel}::after', 'COMPLETE', pos, rot=rot, size='.64rem', color='#2f5a2a'))
        elif sk == 'complete_r':
            out.append(ink(f'{sel}::after', '✓ COMPLETE', pos, rot=rot, size='.58rem', color='#2f5a2a', shape='round'))
        elif sk == 'guild':
            out.append(ink(f'{sel}::after', '★ GUILD ★', pos, rot=rot, size='.6rem', color='#5a2a12', shape='round'))
        elif sk in ('wax', 'waxg'):
            out.append(wax(f'{sel}::after', f'right:{right};top:{r.uniform(6, 46):.0f}%', r.randint(36, 50), rot, GREEN if sk == 'waxg' else ('#c8402c', '#8e1d12', '#5a0e08')))
        elif sk == 'qs':
            kind = r.choices(['bars', 'band', 'ring', 'hooks'], [4, 3, 3, 2])[0]
            l2 = r.choices(['COMPLETE', 'CLEAR', 'CLEARED', 'COMPLETED'], [5, 3, 2, 1])[0]
            w = r.randint(96, 118); h = round(w * 160 / 260)
            out.append(img_stamp(f'{sel}::after', url(mh_stamp(kind, 'QUEST', l2, 500 + i, r.choice(['#c4211a', '#ad1d15', '#bf2a18']))), w, h, f'right:{r.uniform(0, 8):.0f}px;top:{r.uniform(4, 44):.0f}%', rot * .7))
        elif sk == 'rosette':
            sz = r.randint(44, 56)
            out.append(img_stamp(f'{sel}::after', 'var(--ro)', sz, sz, f'right:{r.uniform(6, 16):.0f}px;top:{r.uniform(8, 50):.0f}%', r.uniform(0, 90), .85))
        elif sk == 'failed':
            sz = r.randint(54, 66)
            out.append(img_stamp(f'{sel}::after', 'var(--qf)', sz, sz, f'right:{r.uniform(4, 14):.0f}px;top:{r.uniform(6, 46):.0f}%', rot * .6, .82))
        # rarely, a pale older stamp under the strong one
        if sk not in ('none', 'wax', 'waxg', 'qs', 'failed', 'rosette') and r.random() < .18:
            ft = r.choice([('HUNT', '#b3261e'), ('GUILD', '#6b3a14'), ('APPROVED', '#9a1e17'), ('COMPLETE', '#2f5a2a')])
            out.append(f'{sel}{{--fai:{url(faint_stamp(ft[0], r.uniform(-25, 25), ft[1]))} right {r.uniform(0, 12):.0f}px top calc({top} - 10px)/100px auto no-repeat}}')
    print('imperfections:', dict(sorted(tally.items(), key=lambda x: -x[1])))
    return ''.join(out)

def tones():
    """wiki item and skill cards and the Search results: each a slightly different paper tone (never too light or too dark), repeating every 60"""
    pal = ['#e6cfa0', '#dcc28d', '#e9d5aa', '#d6ba86', '#e0c794', '#e3cb9b', '#d9bf8b', '#ebd8b0']
    out = []
    for sel in ('.icards:not(.notices)>.icard', '.skcards:not(.notices)>.skcard', '#results .cards:not(.notices)>.card:not(.bad)'):
        for i in range(1, 61):
            r = random.Random(9100 + i * 17)
            out.append(f'{sel}:nth-of-type(60n+{i}){{background:@@GR2@@,{r.choice(pal)}}}')
    return ''.join(out)

# card lists drawn as notices pinned to the board, like the monsters but without stamps; a list becomes one
# when the page gives its container the class "notices" (NOTICES in template.html)
NOTE_LISTS = ['.icards.notices>.icard', '.skcards.notices>.skcard', '.fcards.notices>.fcard',
              '#results .cards.notices>.card:not(.bad)']
def notice_css():
    """the per-card looks are written once, each rule for every list at the same time"""
    raw = cards('@@S@@', stamps=False, every=60)
    out = []
    for piece in raw.split('@@S@@')[1:]:
        k = piece.index('{')
        out.append(','.join(c + piece[:k] for c in NOTE_LISTS) + piece[k:])
    every = lambda tail: ','.join(c + tail for c in NOTE_LISTS)
    conts = ','.join(c.split('>')[0] for c in NOTE_LISTS)
    base = (f'{conts}{{filter:drop-shadow(0 6px 6px rgba(0,0,0,.45));gap:26px 20px;padding-top:8px}}'
            f'{every("")}{{position:relative;border:0;border-radius:0;padding:24px 16px 18px;background:var(--fai,none),var(--imp,none),@@GR2@@,var(--pp,#ead6ab);transform:translate(var(--x,0px),var(--y,0px)) rotate(var(--r,0deg));transition:transform .15s}}'
            f'{every(":hover")}{{border:0;transform:translate(var(--x,0px),calc(var(--y,0px) - 3px)) rotate(0deg) scale(1.02);z-index:2}}'
            f'{every(" .t b")},{every(" .skh b")}{{font-family:"Cinzel",serif;font-weight:700;font-size:1rem;color:#2b1a0d}}'
            f'{every(" .t>.small")}{{font-family:"IM Fell English",Georgia,serif;font-size:.92rem;font-style:italic}}')
    # wide notices (the Search results) tilt less, or the long edge swings too far
    wide = (('#results .cards.notices>.card:not(.bad)', .55),)
    base += ''.join(f'{c}{{transform:translate(var(--x,0px),var(--y,0px)) rotate(calc(var(--r,0deg) * {k}))}}' for c, k in wide)
    return base + ''.join(out)

def theme():
    gr = url(grain(.2)); gr2 = url(grain(.12, 1.3)); gr22 = url(grain(.22))
    orn = url(ornament('#d9b877', .16))
    over = T('''
/* ── E5 overrides ── */
:root{--ro:@@ROSETTE@@;--qf:@@FAILED@@}
html{min-height:100%;background:radial-gradient(ellipse 1400px 900px at 50% 0%,rgba(255,214,150,.10),transparent 70%) 0 0/100% 1200px no-repeat,@@ORN@@ center 0/720px repeat,@@GR22@@ 0 0/220px repeat,#3a2416;background-attachment:scroll}
body{min-height:100vh}
header.top{background:linear-gradient(#24150c,#33200f);box-shadow:0 2px 0 #a8834a,0 5px 0 #24150c,0 6px 0 #a8834a,0 12px 24px rgba(0,0,0,.35)}
header.top::after{content:none}
.dhead{background:linear-gradient(#2e1b0f,#3b2416);border-bottom:2px solid #a8834a}
main.wrap{background:radial-gradient(ellipse at 80% 8%,rgba(255,225,170,.16),transparent 45%),radial-gradient(ellipse at 12% 96%,rgba(40,20,5,.3),transparent 50%),@@CORK@@ 0 0/460px;
  box-shadow:inset 0 0 0 13px #4a2b15,inset 0 0 0 15px #24130a,inset 0 0 0 16px rgba(217,184,119,.25),inset 0 0 36px 16px rgba(0,0,0,.4),0 22px 44px rgba(0,0,0,.6)}
.mcards>.mcard.mcard{background:var(--fai,none),var(--imp,none),@@GR2@@,var(--pp,#ead6ab);transform:translate(var(--x,0px),var(--y,0px)) rotate(var(--r,0deg))}
.mcards>.mcard.mcard:hover{transform:translate(var(--x,0px),calc(var(--y,0px) - 3px)) rotate(0deg) scale(1.02)}
.mcards>.mcard.mcard::after{content:none}
@@CARDS@@
h3.mgroup:nth-of-type(1){transform:rotate(-2.1deg) translate(6px,2px)}
h3.mgroup:nth-of-type(2){justify-self:center;transform:rotate(1.4deg) translateX(-50px)}
h3.mgroup:nth-of-type(3){justify-self:end;transform:rotate(-.7deg) translate(-16px,4px)}
/* builder: blocks that sit straight on the board get paper */
.decobox{background:@@GR2@@,#efdcb3;padding:12px 16px;box-shadow:0 4px 8px rgba(0,0,0,.35);border-radius:1px}
main.wrap .row:has(>#set-title),main.wrap .row:has(>#bag-title){width:fit-content;justify-self:start;background:@@GR2@@,#f3e5c4;padding:6px 16px;transform:rotate(-1deg);box-shadow:0 3px 6px rgba(0,0,0,.35)}
/* ── monster page: tidy, straight, a few marks only ── */
/* boxes are positioned (for their pins): keep the tables' hidden labels inside their own scroller */
.tscroll{position:relative}
.dbody{gap:20px}
.mpic{transform:none;background:radial-gradient(circle at 50% 45%,#56341b,#26150a 78%)}
.mcrowns .kv,.statgrid .kv{transform:none!important}
.mweakbox{transform:none;clip-path:none;filter:none;background:@@GR2@@,#f4e6c6;border:1px solid rgba(110,82,50,.35);box-shadow:0 2px 4px rgba(60,30,10,.2)}
.mweakbox::before{left:18px;top:-5px}.mweakbox::after{right:18px;top:-5px}
h2.msec{transform:none;background:linear-gradient(#4a2c18,#2e1a0d)}
.dbody .box,.dbody .box:nth-of-type(n){transform:none;background:@@GR2@@,#efdcb3;clip-path:none}
.dbody .box:nth-of-type(odd){background:@@GR2@@,#ecd5a6}
.dbody .box::before,.dbody .box:nth-of-type(n)::before{left:22px;right:auto;background:@@PIN_IRON@@}
.dbody .box::after,.dbody .box:nth-of-type(n)::after{content:none}
.dbody .box h3,.dbody .box:nth-of-type(n) h3{transform:none;margin-left:-14px;background:linear-gradient(#4a2c18,#2e1a0d)}
.dbody .box:nth-of-type(5){background:@@RING@@ 98% 108%/130px auto no-repeat,@@GR2@@,#ecd5a6}
.dbody .box:nth-of-type(4){background:@@CRUMC@@ right bottom/140px auto no-repeat,@@GR2@@,#efdcb3}
.dtitle{background:none}
.dtitle::after{content:none}
@@ST_TITLE@@
.dbody .mfacts{position:relative}
.dtitle::before{content:none!important}
.dbody .mfacts::after{content:"";position:absolute;right:10px;top:-8px;width:60px;height:60px;background:var(--ro) center/contain no-repeat;transform:rotate(18deg);opacity:.85;mix-blend-mode:multiply;pointer-events:none}
@media (max-width:640px){.dbody .mfacts::after{right:8px;top:-4px;width:48px;height:48px}}
/* ── wiki items and skills: varied paper; Sets slots and the ingredient picker a little darker ── */
@@TONES@@
.slots>.card{background:@@GR2@@,#d9bf8c;border-color:rgba(107,79,48,.55)}
.slots>.card:hover{background:@@GR2@@,#d2b682}
.slots>.card.add{background:@@GR2@@,#d4b985}
.kpick{background:@@GR2@@,#cfb07b!important;box-shadow:0 4px 8px rgba(0,0,0,.35)}
.kpick .king{background:#e8d4a8}
/* ── card lists (wiki items, skills, food, Search results) as notices on the board, like the monsters, without stamps ── */
@@NOTICES@@
/* ── home ── */
body>header:not(.top) .wrap{background:linear-gradient(#24150c,#33200f);box-shadow:0 2px 0 #a8834a,0 5px 0 #24150c,0 6px 0 #a8834a,0 18px 30px rgba(0,0,0,.5)}
a.game:nth-child(1){background:@@GR2@@,#ead6ab}
a.game:nth-child(2){background:@@RINGH@@ 92% 82%/150px auto no-repeat,@@GR2@@,#dcc08a}
a.game:nth-child(3){background:@@CRUMH@@ right bottom/150px auto no-repeat,@@GR2@@,#f0e0bc}
@@COMPLETE_G2@@
@@QS_G3@@
@@QS_G1@@
body>header:not(.top) .wrap::after{content:none!important}
''',
        ROSETTE=_png('rosette.png'), FAILED=_png('quest-failed.png'),
        TONES=tones(), NOTICES=notice_css(), ORN=orn, GR22=gr22, GR2=gr2, CORK=url(cork2()), CARDS=cards(),
        PIN_IRON=PIN['iron'], RING=url(ring_v(5, 'broken')), CRUMC=url(crumple_corner(8, 'br')),
        RINGH=url(ring_v(12, 'drip')), CRUMH=url(crumple_corner(14, 'br')),
        ST_TITLE=ink('.mfacts .dtitle::after', 'APPROVED', 'right:6px;top:66px', rot=-11, size='.66rem', color='#9a1e17', shape='round'),
        QS_G1=img_stamp('a.game:nth-child(1)::after', 'var(--ro)', 74, 74, 'right:26px;bottom:22px', 16, .88),
        QS_G3=img_stamp('a.game:nth-child(3)::after', 'var(--ro)', 62, 62, 'right:30px;bottom:58px', -22, .88),
        COMPLETE_G2=ink('a.game:nth-child(2)::after', 'COMPLETE', 'right:22px;top:34px', rot=13, size='.74rem', color='#2f5a2a'),
        WORN=url(worn_mask()), SEALMARK=url(emblem_svg('#ffd9c4', .55, 120)))
    css = theme_e2()
    i = css.rindex('@media (max-width:640px)')
    return css[:i] + over + css[i:]

