# E/F/G: guild-document themes (quest board, leather journal, guild dossier).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from assets import url, grain, ornament, emblem_svg, fonts
from assets2 import *
import fonts as make

ELITE = ''  # only used by an unused preview theme

def T(css, **kw):
    for k, v in kw.items():
        css = css.replace('@@' + k + '@@', v)
    assert '@@' not in css, css[css.index('@@'):css.index('@@') + 40]
    return css

LIGHT = ':root:root:root{color-scheme:light;'
# aged paper backgrounds (layered radial stains + grain)
def paper(base, gr):
    return (f'radial-gradient(ellipse at 15% 20%,rgba(255,250,230,.55),transparent 45%),'
            f'radial-gradient(ellipse at 90% 85%,rgba(120,70,20,.22),transparent 50%),'
            f'radial-gradient(ellipse at 70% 10%,rgba(140,90,30,.12),transparent 35%),'
            f'{gr},{base}')

def stamp_css(sel, text, color='#b3261e', rot=-12, size='.8rem', extra=''):
    return (f'{sel}{{content:"{text}";position:absolute;font-family:"Cinzel",serif;font-weight:700;font-size:{size};letter-spacing:.12em;'
            f'color:{color};border:2px solid currentColor;outline:1px solid currentColor;outline-offset:2px;padding:2px 8px;border-radius:3px;'
            f'transform:rotate({rot}deg);opacity:.78;mix-blend-mode:multiply;pointer-events:none;'
            f'-webkit-mask:@@WORN@@ 0 0/120px;mask:@@WORN@@ 0 0/120px;{extra}}}')

# ─────────────────────────── E · Quest Board ───────────────────────────
def theme_e():
    gr = url(grain(.2)); gr2 = url(grain(.12, 1.3))
    css = make.CINZEL + make.FELL + T(LIGHT + '''
  --bg:#3a2312; --panel:#efdcb3; --sunk:#e3cb98; --ink:#2b1a0d; --muted:#6e5232; --line:#c4a676;
  --accent:#8a3a12; --accent-soft:#efd2a6; --accent-ink:#fff4e0; --shadow:0 14px 28px rgba(20,10,4,.5);
  --f-display:"Cinzel",Georgia,serif; --gold:#e3c27e;
}
html{background:#2c1a0d}
body{background:radial-gradient(ellipse at 50% 0%,rgba(255,200,120,.12),transparent 60%),radial-gradient(ellipse at 50% 110%,rgba(0,0,0,.55),transparent 60%),@@WOOD@@ 0 0/900px;background-attachment:fixed}
body::before{background:#1e1108}
/* carved sign */
header.top{background:@@WOODD@@ 0 0/900px;border-bottom:0;box-shadow:inset 0 2px 0 rgba(255,255,255,.08),inset 0 -2px 0 rgba(0,0,0,.4),0 6px 0 #1e1108,0 10px 20px rgba(0,0,0,.4)}
header.top::after{content:"";position:absolute;left:0;right:0;bottom:-6px;height:6px;background:radial-gradient(circle at 12px 3px,#c9b27a 2px,#6b5a33 3px,transparent 3.5px) 0 0/48px 6px repeat-x,linear-gradient(#2a2622,#14110f)}
.brand h1{font-family:"Cinzel",serif;font-weight:700;color:var(--gold);letter-spacing:.07em;text-shadow:0 -1px 0 rgba(0,0,0,.8),0 1px 0 rgba(255,220,160,.25)}
.brand span{color:#c9a978}
.brand .home{border-color:#8a6a3e;color:var(--gold);border-radius:50%}
.mode{border:0;background:rgba(0,0,0,.25);border-radius:3px;box-shadow:inset 0 1px 3px rgba(0,0,0,.6)}
.mode button{font-family:"Cinzel",serif;font-weight:600;color:#d8bd8a}
.mode button[aria-pressed="true"]{background:@@PAPER@@;color:#3a2412;box-shadow:0 2px 4px rgba(0,0,0,.4)}
/* wiki tabs: notices nailed to the sign */
nav.tabs{background:transparent;padding:4px 0 2px;gap:7px;flex-wrap:wrap}
nav.tabs button{position:relative;font-family:"Cinzel",serif;font-weight:700;font-size:.8rem;color:#3a2412;background:@@PAPER@@;border-radius:1px;padding:7px 12px 6px;box-shadow:0 3px 5px rgba(0,0,0,.45);transform:rotate(-1.5deg)}
nav.tabs button:nth-child(even){transform:rotate(1.2deg)}
nav.tabs button::before{content:"";position:absolute;top:2px;left:50%;width:6px;height:6px;margin-left:-3px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#d8d0c0,#5c554c 70%)}
nav.tabs button[aria-current="true"]{transform:rotate(0) translateY(-2px) scale(1.06);background:@@PAPERL@@;color:#000;box-shadow:0 6px 10px rgba(0,0,0,.5)}
nav.tabs button[aria-current="true"]::before{width:9px;height:9px;margin-left:-4.5px;background:radial-gradient(circle at 35% 30%,#ff8a7a,#b3261e 55%,#5e0f0a)}
/* the board */
main.wrap{position:relative;margin-top:26px;margin-bottom:34px;padding:38px 36px 48px;background:@@CORK@@ 0 0/260px;border-radius:4px;
  box-shadow:inset 0 0 0 14px #5a3519,inset 0 0 0 16px #2b170a,inset 0 0 0 17px rgba(255,220,160,.15),inset 0 0 40px 18px rgba(0,0,0,.45),0 18px 40px rgba(0,0,0,.55)}
main.wrap>section>.row:first-child h2,main.wrap h2{color:#2b1a0d}
.panel{background:@@PAPER@@;border:0;border-radius:1px;box-shadow:0 4px 8px rgba(0,0,0,.35)}
.btn{border-radius:2px}
.btn.primary{background:linear-gradient(#9c4a1c,#6e2c0c);border-color:#4e1e06}
.chip{background:#f6ead0}
/* rank headings: paper strip with a red stamp */
.mgroup{position:relative;width:max-content;margin:22px auto 4px;padding:8px 28px;border:0;background:@@PAPERL@@;box-shadow:0 4px 8px rgba(0,0,0,.35);transform:rotate(-1deg);
  font-family:"Cinzel",serif;font-size:1rem;letter-spacing:.2em;color:#b3261e}
.mgroup::before,.mgroup::after{content:"";position:absolute;top:50%;width:9px;height:9px;margin-top:-4.5px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#e9e2d0,#6b645a 70%);box-shadow:1px 2px 2px rgba(0,0,0,.4)}
.mgroup::before{left:8px}.mgroup::after{right:8px}
.mcards{filter:drop-shadow(0 6px 6px rgba(0,0,0,.45));gap:26px 20px;padding-top:6px}
.mcard{position:relative;border:0;border-radius:0;padding:24px 18px 18px;background:@@PAPER@@;clip-path:@@TORN@@;transform:rotate(-.8deg);transition:transform .15s}
.mcard:nth-of-type(even){transform:rotate(.7deg);clip-path:@@TORN2@@}
.mcard:nth-of-type(3n){transform:rotate(-.2deg);background:@@PAPERD@@}
.mcard:nth-of-type(5n+2){background:@@RING@@ 85% 30%/120px no-repeat,@@PAPER@@}
.mcard:hover{transform:rotate(0) scale(1.02);border:0}
.mcard::before{content:"";position:absolute;top:7px;left:50%;width:12px;height:12px;margin-left:-6px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#ffb09f,#b3261e 50%,#4a0b07);box-shadow:1px 3px 3px rgba(0,0,0,.45)}
.mcard:nth-of-type(4n+2)::before{background:radial-gradient(circle at 35% 30%,#fff3c4,#b88a1e 50%,#4a3207)}
@@STAMP_HUNT@@
@@STAMP_SLAY@@
.mcard .t b{font-family:"Cinzel",serif;font-weight:700;font-size:1.08rem;color:#2b1a0d}
.mcard .t>.small{font-family:"IM Fell English",Georgia,serif;font-size:.95rem;font-style:italic}
.micon{background:#f4e6c6;border-radius:0;box-shadow:inset 0 0 0 1px #8a6a3e,inset 0 0 0 4px #f4e6c6,inset 0 0 0 5px rgba(138,106,62,.5)}
.micon img{filter:sepia(.25) saturate(.9)}
/* drawer: the quest contract */
aside.drawer{background:@@PAPERBIG@@;border-left:0;box-shadow:-12px 0 30px rgba(0,0,0,.5)}
.dhead{background:@@WOODD@@ 0 0/900px;border-bottom:3px solid #1e1108;color:#efdcb3}
.dhead .btn{background:rgba(0,0,0,.3);border-color:#8a6a3e;color:#efdcb3}
.dtitle{position:relative}
.dtitle h2{font-family:"Cinzel",serif;font-weight:700;font-size:1.7rem;color:#2b1a0d}
@@STAMP_GUILD@@
.dbody h3{font-family:"Cinzel",serif;color:#5a2a0c;letter-spacing:.06em}
.box{border:1px solid rgba(110,82,50,.45);border-radius:1px;background:rgba(255,248,228,.45);box-shadow:none;position:relative}
.box::before{content:"";position:absolute;top:-5px;left:14px;width:10px;height:10px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#e9e2d0,#6b645a 70%);box-shadow:1px 2px 2px rgba(0,0,0,.35)}
.mpic{background:#f4e6c6;border-radius:0;box-shadow:inset 0 0 0 1px #6e5232,inset 0 0 0 6px #f4e6c6,inset 0 0 0 7px rgba(110,82,50,.5),0 4px 10px rgba(0,0,0,.25)}
table.grid thead th{font-family:"Cinzel",serif;color:#5a2a0c;border-bottom:2px solid #6e5232}
.khow>summary::before{color:#b3261e}
footer.credits{background:rgba(0,0,0,.45);color:#c9a978;border-top:0}
footer.credits a{color:var(--gold)}
/* home */
body>header:not(.top){text-align:center;padding:40px 0 30px}
body>header:not(.top) .wrap{background:@@WOODD@@ 0 0/900px;padding:26px 24px 22px;border-radius:4px;box-shadow:inset 0 2px 0 rgba(255,255,255,.08),inset 0 -3px 0 rgba(0,0,0,.4),0 14px 26px rgba(0,0,0,.5);max-width:820px;position:relative}
body>header:not(.top) .wrap::before,body>header:not(.top) .wrap::after{content:"";position:absolute;top:14px;width:12px;height:12px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#c9c2b2,#3a342c 70%)}
body>header:not(.top) .wrap::before{left:14px}body>header:not(.top) .wrap::after{right:14px}
body>header:not(.top) .kicker{color:#d8bd8a;font-family:"Cinzel",serif;letter-spacing:.3em}
body>header:not(.top) h1{font-family:"Cinzel",serif;font-weight:700;color:var(--gold);letter-spacing:.06em;font-size:clamp(1.9rem,5.5vw,3.2rem);text-shadow:0 -1px 0 rgba(0,0,0,.8),0 1px 0 rgba(255,220,160,.25)}
body>header:not(.top) .lede{margin:0 auto;color:#e6cfa2;font-family:"IM Fell English",Georgia,serif;font-size:1.12rem}
.games{filter:drop-shadow(0 8px 8px rgba(0,0,0,.5));gap:34px 26px;padding-top:26px}
a.game{border:0;border-radius:0;background:@@PAPER@@;clip-path:@@TORN@@;padding:36px 26px 26px;transform:rotate(-1deg)}
a.game:nth-child(2){transform:rotate(1.2deg);background:@@RING@@ 90% 75%/150px no-repeat,@@PAPERD@@}
a.game:nth-child(3){transform:rotate(-.4deg)}
a.game::before{content:"";position:absolute;top:10px;left:50%;width:14px;height:14px;margin-left:-7px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#ffb09f,#b3261e 50%,#4a0b07)}
a.game:hover{transform:rotate(0) translateY(-3px);border:0}
.game .tag b{background:transparent;color:#b3261e;border:2px solid #b3261e;border-radius:2px;font-family:"Cinzel",serif;letter-spacing:.1em;transform:rotate(-6deg);-webkit-mask:@@WORN@@ 0 0/120px;mask:@@WORN@@ 0 0/120px}
.game .tag span{font-family:"Cinzel",serif;color:#6e5232}
.game h2{font-family:"Cinzel",serif;color:#2b1a0d}
.game p{font-family:"IM Fell English",Georgia,serif;font-size:1.05rem;color:#4e3a22}
.game .stats{border-top:1px dashed #8a6a3e;padding-top:8px}
.game .go{font-family:"Cinzel",serif;color:#8a3a12}
.how div{background:@@PAPERL@@;border:0;padding:14px 16px;box-shadow:0 6px 10px rgba(0,0,0,.45);transform:rotate(-.6deg)}
.how div:nth-child(even){transform:rotate(.8deg)}
.how h3{font-family:"Cinzel",serif;color:#2b1a0d}
body>footer:not(.credits){background:rgba(0,0,0,.45);color:#c9a978;border-top:0}
body>footer:not(.credits) a{color:var(--gold)}
@media (max-width:640px){main.wrap{margin:12px 6px 20px;padding:28px 18px 32px}}
''',
        WOOD=url(wood()), WOODD=url(wood('#24150a', '#4a2d17', 110)), CORK=url(cork()),
        PAPER=paper('#ead6ab', gr2), PAPERL=paper('#f3e5c4', gr2), PAPERD=paper('#dcc08a', gr2), PAPERBIG=paper('#ecdab2', gr),
        RING=url(stain_ring()), TORN=torn(3), TORN2=torn(8),
        STAMP_HUNT=stamp_css('.mcard:has(.mweak)::after', 'HUNT', rot=-14, extra='right:12px;top:12px'),
        STAMP_SLAY=stamp_css('.mcard:not(:has(.mweak))::after', 'SLAY', color='#7a4a12', rot=10, extra='right:12px;top:12px'),
        STAMP_GUILD=stamp_css('.dtitle::after', 'GUILD APPROVED', rot=-9, size='.78rem', extra='right:6px;top:4px'),
        WORN=url(worn_mask()))
    return T(css, WORN=url(worn_mask()))

# ─────────────────────────── F · Leather Journal ───────────────────────────
RIB = ['#7a1f1f', '#2f5233', '#22385e', '#9a7420', '#5b2a59', '#7a1f1f', '#2f5233', '#22385e']
def theme_f():
    gr = url(grain(.22)); gr2 = url(grain(.13, 1.3))
    orn = url(ornament('#c9a46a', .10))
    ribs = ''.join(f'nav.tabs button:nth-child({i+1}){{background:linear-gradient(90deg,rgba(0,0,0,.25),transparent 30%,transparent 70%,rgba(0,0,0,.25)),{c}}}' for i, c in enumerate(RIB))
    css = make.CINZEL + make.FELL + T(LIGHT + '''
  --bg:#3b2416; --panel:#e2cda2; --sunk:#d4ba88; --ink:#33200f; --muted:#6b4f30; --line:#b8976a;
  --accent:#7a1f1f; --accent-soft:#e8c9b0; --accent-ink:#fff1e0; --shadow:0 16px 34px rgba(20,10,4,.5);
  --f-display:"Cinzel",Georgia,serif; --gold:#d9b877;
}
html{background:#2e1a0e}
body{background:radial-gradient(ellipse at 50% 40%,rgba(255,200,140,.10),transparent 60%),radial-gradient(ellipse at 50% 120%,rgba(0,0,0,.6),transparent 60%),@@ORN@@ center 0/720px,@@GR@@,linear-gradient(160deg,#4d2e1a,#2a170c);background-attachment:fixed}
body::before{background:#22130a}
/* strap with gold stitching */
header.top{background:@@GR@@,linear-gradient(#2a170c,#3c2414);border-bottom:0;box-shadow:0 8px 18px rgba(0,0,0,.4);overflow:visible}
header.top::before{content:"";position:absolute;left:8px;right:8px;top:5px;border-top:2px dashed rgba(217,184,119,.55)}
header.top::after{content:"";position:absolute;left:8px;right:8px;bottom:5px;border-top:2px dashed rgba(217,184,119,.55)}
.brand h1{font-family:"Cinzel",serif;font-weight:700;color:var(--gold);letter-spacing:.07em;text-shadow:0 1px 0 #000,0 -1px 0 rgba(255,230,180,.2)}
.brand span{color:#b99d6e}
.brand .home{border-color:#8a6a3e;color:var(--gold);border-radius:50%}
.mode{border:1px solid #8a6a3e;background:rgba(0,0,0,.25);border-radius:3px}
.mode button{font-family:"Cinzel",serif;font-weight:600;color:#cdb68a}
.mode button[aria-pressed="true"]{background:linear-gradient(#e6c98b,#b8904f);color:#2a1a0c}
/* ribbon bookmarks hanging from the strap */
nav.tabs{background:transparent;padding:0;gap:5px;align-self:flex-start;margin-bottom:-74px;position:relative;z-index:2;flex-wrap:wrap}
nav.tabs button{font-family:"Cinzel",serif;font-weight:700;font-size:.74rem;letter-spacing:.04em;color:#f5e6c8;border-radius:0;padding:10px 10px 74px;min-width:62px;clip-path:@@RIB@@;box-shadow:none;text-shadow:0 1px 1px rgba(0,0,0,.5);transition:padding .15s}
nav.tabs button:hover{padding-bottom:80px}
nav.tabs button[aria-current="true"]{padding-bottom:90px;color:#fff;box-shadow:none;filter:brightness(1.15)}
@@RIBS@@
/* the open journal: brown aged page */
main.wrap{position:relative;margin-top:30px;margin-bottom:36px;padding:38px 34px 48px 50px;background:@@PAGE@@;border-radius:2px 8px 8px 2px;
  box-shadow:inset 26px 0 30px -18px rgba(60,30,10,.55),inset 0 0 70px rgba(110,60,20,.28),3px 0 0 #cdb27f,6px 1px 0 #b99c69,9px 2px 0 #a88a58,0 0 0 1px #4a2d17,var(--shadow)}
main#main.wrap::after{content:"";position:absolute;top:-18px;right:60px;width:26px;height:120px;background:linear-gradient(90deg,rgba(0,0,0,.25),transparent 30%,transparent 70%,rgba(0,0,0,.25)),#7a1f1f;clip-path:@@RIB@@;box-shadow:0 2px 4px rgba(0,0,0,.4)}
.panel{background:rgba(245,232,204,.45);border:1px solid rgba(107,79,48,.45);border-radius:2px}
.btn{border-radius:2px}
.chip{background:#efdfbd}
/* chapter headings */
.mgroup{display:grid;justify-items:center;gap:4px;border:0;padding:0;margin-top:20px;font-family:"IM Fell English",Georgia,serif;font-style:italic;font-size:1.45rem;letter-spacing:.02em;text-transform:none;color:#4a2d17}
.mgroup::after{content:"";width:180px;height:16px;background:@@FLOUR@@ center/contain no-repeat}
/* entries: pasted notes with photo corners */
.mcard{position:relative;border:0;border-radius:1px;background:@@PAGEL@@;box-shadow:0 1px 2px rgba(60,30,10,.35),0 6px 10px -6px rgba(60,30,10,.45);transform:rotate(-.4deg)}
.mcard:nth-of-type(even){transform:rotate(.35deg)}
.mcard:nth-of-type(4n+3){background:@@RING@@ 92% 18%/110px no-repeat,@@PAGEL@@}
.mcard:hover{border:0;transform:rotate(0) translateY(-2px);box-shadow:0 12px 18px -8px rgba(60,30,10,.55)}
.mcard .t b{font-family:"Cinzel",serif;font-weight:700;font-size:1.06rem;color:#33200f}
.mcard .t>.small{font-family:"IM Fell English",Georgia,serif;font-style:italic;font-size:.95rem}
.micon{position:relative;background:#f1e2c0;border-radius:0;box-shadow:0 1px 3px rgba(60,30,10,.35)}
.micon::before{content:"";position:absolute;inset:-4px;background:
  linear-gradient(135deg,#3b2416 50%,transparent 50%) 0 0/14px 14px no-repeat,
  linear-gradient(225deg,#3b2416 50%,transparent 50%) 100% 0/14px 14px no-repeat,
  linear-gradient(45deg,#3b2416 50%,transparent 50%) 0 100%/14px 14px no-repeat,
  linear-gradient(315deg,#3b2416 50%,transparent 50%) 100% 100%/14px 14px no-repeat}
.micon img{filter:sepia(.3) saturate(.85)}
/* drawer: the facing page */
aside.drawer{background:@@PAGEBIG@@;border-left:0;box-shadow:inset 22px 0 26px -16px rgba(60,30,10,.6),-12px 0 30px rgba(0,0,0,.45)}
aside.drawer::after{content:"";position:absolute;top:0;right:150px;width:24px;height:92px;background:linear-gradient(90deg,rgba(0,0,0,.25),transparent 30%,transparent 70%,rgba(0,0,0,.25)),#2f5233;clip-path:@@RIB@@;pointer-events:none;z-index:3}
.dhead{background:@@GR@@,linear-gradient(#2a170c,#3c2414);border-bottom:2px solid #8a6a3e;color:#efdcb3}
.dhead .btn{background:rgba(0,0,0,.25);border-color:#8a6a3e;color:#efdcb3}
.dtitle h2{font-family:"Cinzel",serif;font-weight:700;font-size:1.75rem;color:#33200f}
.dtitle h2::after{content:"";display:block;width:180px;height:16px;margin-top:4px;background:@@FLOUR@@ left center/contain no-repeat}
.dbody h3{font-family:"IM Fell English",Georgia,serif;font-style:italic;font-weight:400;font-size:1.35rem;color:#4a2d17}
.box{border:0;border-top:1px solid #6b4f30;border-bottom:1px solid #6b4f30;border-radius:0;background:transparent;box-shadow:inset 0 3px 0 -2px #6b4f30,inset 0 -3px 0 -2px #6b4f30}
.mpic{position:relative;background:#f1e2c0;border-radius:0;box-shadow:0 2px 6px rgba(60,30,10,.35)}
.mpic::before{content:"";position:absolute;inset:-5px;pointer-events:none;background:
  linear-gradient(135deg,#3b2416 50%,transparent 50%) 0 0/22px 22px no-repeat,
  linear-gradient(225deg,#3b2416 50%,transparent 50%) 100% 0/22px 22px no-repeat,
  linear-gradient(45deg,#3b2416 50%,transparent 50%) 0 100%/22px 22px no-repeat,
  linear-gradient(315deg,#3b2416 50%,transparent 50%) 100% 100%/22px 22px no-repeat}
table.grid thead th{font-family:"Cinzel",serif;color:#4a2d17;border-bottom:1px solid #4a2d17}
table.grid td{border-bottom-color:rgba(107,79,48,.35)}
.khow>summary::before{color:#7a1f1f}
footer.credits{background:rgba(0,0,0,.4);color:#b99d6e;border-top:0}
footer.credits a{color:var(--gold)}
/* home: the cover */
body>header:not(.top){text-align:center;padding:60px 0 34px}
body>header:not(.top) .wrap{max-width:760px;border:2px solid rgba(217,184,119,.55);outline:1px solid rgba(217,184,119,.35);outline-offset:6px;padding:30px 24px 26px;border-radius:4px;background:@@EMB@@ center/300px no-repeat}
body>header:not(.top) .kicker{color:var(--gold);font-family:"Cinzel",serif;letter-spacing:.3em}
body>header:not(.top) h1{font-family:"Cinzel",serif;font-weight:700;color:var(--gold);letter-spacing:.06em;font-size:clamp(1.9rem,5.5vw,3.3rem);text-shadow:0 2px 0 #1b0f07}
body>header:not(.top) .lede{margin:0 auto;color:#e0cba0;font-family:"IM Fell English",Georgia,serif;font-size:1.15rem}
.games{gap:26px}
a.game{border:0;border-radius:2px 8px 8px 2px;background:@@PAGE@@;box-shadow:inset 18px 0 22px -14px rgba(60,30,10,.55),3px 0 0 #cdb27f,6px 1px 0 #b99c69,0 14px 26px rgba(0,0,0,.45);padding:30px 26px 24px 32px}
a.game::after{content:"";position:absolute;top:-8px;right:26px;width:22px;height:70px;background:linear-gradient(90deg,rgba(0,0,0,.25),transparent 30%,transparent 70%,rgba(0,0,0,.25)),#7a1f1f;clip-path:@@RIB@@}
a.game:nth-child(2)::after{background:linear-gradient(90deg,rgba(0,0,0,.25),transparent 30%,transparent 70%,rgba(0,0,0,.25)),#2f5233}
a.game:nth-child(3)::after{background:linear-gradient(90deg,rgba(0,0,0,.25),transparent 30%,transparent 70%,rgba(0,0,0,.25)),#22385e}
a.game:hover{border:0;transform:translateY(-3px)}
.game .tag b{background:#7a1f1f;color:#f5e6c8;border-radius:2px;font-family:"Cinzel",serif}
.game .tag span{font-family:"Cinzel",serif;color:#6b4f30}
.game h2{font-family:"Cinzel",serif;color:#33200f;padding-right:30px}
.game p{font-family:"IM Fell English",Georgia,serif;font-size:1.05rem;color:#4e3820}
.game .stats{border-top:1px solid #6b4f30;border-bottom:1px solid #6b4f30;padding:8px 0}
.game .go{font-family:"Cinzel",serif;color:#7a1f1f}
.how h3{font-family:"Cinzel",serif;color:var(--gold)}
.how p{color:#d4bf96}
.how div{border-top:1px dashed rgba(217,184,119,.55)}
body>footer:not(.credits){background:rgba(0,0,0,.4);color:#b99d6e;border-top:0}
body>footer:not(.credits) a{color:var(--gold)}
@media (max-width:640px){main.wrap{margin:40px 8px 20px;padding:26px 14px 30px 22px}nav.tabs{margin-bottom:-14px}nav.tabs button{padding:8px 8px 18px}nav.tabs button:hover{padding-bottom:18px}nav.tabs button[aria-current="true"]{padding-bottom:26px}}
''',
        ORN=orn, GR=gr, RIB=ribbon_clip(), RIBS=ribs, PAGE=paper('#d8c093', gr2), PAGEL=paper('#e8d6ae', gr2), PAGEBIG=paper('#dcc597', gr),
        RING=url(stain_ring('#5a3010', .3)), FLOUR=url(flourish('#5a3a1c')), EMB=url(emblem_svg('#d9b877', .22)))
    return css

# ─────────────────────────── G · Guild Dossier ───────────────────────────
def theme_g():
    gr = url(grain(.16)); gr2 = url(grain(.1, 1.3))
    css = make.CINZEL + make.FELL + ELITE + T(LIGHT + '''
  --bg:#2f1d10; --panel:#f1e6cc; --sunk:#e2d2ae; --ink:#2a2118; --muted:#665640; --line:#c9b48c;
  --accent:#b3261e; --accent-soft:#f1d0c4; --accent-ink:#fff; --shadow:0 14px 30px rgba(20,10,4,.45);
  --f-display:"Cinzel",Georgia,serif; --type:"Special Elite","Courier New",monospace; --manila:#d9b979;
}
html{background:#241509}
body{background:radial-gradient(ellipse at 50% 30%,rgba(255,210,150,.10),transparent 60%),@@WOOD@@ 0 0/900px;background-attachment:fixed}
body::before{background:#1c1007}
/* folder label strip */
header.top{background:@@WOODD@@ 0 0/900px;border-bottom:0;box-shadow:0 8px 18px rgba(0,0,0,.45)}
.brand h1{font-family:var(--type);font-weight:400;font-size:1.25rem;letter-spacing:.04em;color:#2a2118;background:@@LABEL@@;padding:6px 14px 5px;transform:rotate(-1deg);box-shadow:0 2px 4px rgba(0,0,0,.5)}
.brand h1 span{font-family:inherit}
.brand span{color:#cbb28a;font-family:var(--type)}
.brand .home{border-color:#8a6a3e;color:#e6d3ad;border-radius:50%}
.mode{border:1px solid #8a6a3e;background:rgba(0,0,0,.25);border-radius:2px}
.mode button{font-family:var(--type);color:#d8c39a}
.mode button[aria-pressed="true"]{background:#b3261e;color:#fff}
/* manila folder tabs */
nav.tabs{background:transparent;padding:0;gap:2px;align-self:flex-end;margin-bottom:-10px;flex-wrap:wrap}
nav.tabs button{font-family:var(--type);font-size:.9rem;color:#3a2e20;border-radius:0;padding:7px 18px 6px;background:#c8a865;clip-path:@@TAB@@;box-shadow:none}
nav.tabs button:nth-child(3n+2){background:#b8a77e}
nav.tabs button:nth-child(3n){background:#d2b676}
nav.tabs button[aria-current="true"]{background:var(--manila);color:#000;padding-bottom:10px;box-shadow:none;font-weight:700}
/* folder body with sheets peeking out */
main.wrap{position:relative;margin-top:10px;margin-bottom:36px;padding:34px 30px 46px;background:@@MANILA@@;border-radius:0 6px 6px 6px;box-shadow:0 18px 36px rgba(0,0,0,.55)}
main.wrap::before,main.wrap::after{content:"";position:absolute;z-index:-1;inset:10px -8px -6px 14px;background:#efe4c8;transform:rotate(1.2deg);box-shadow:0 6px 14px rgba(0,0,0,.35)}
main.wrap::after{inset:20px 10px -10px -6px;background:#e6d8b6;transform:rotate(-1.6deg)}
main.wrap{isolation:isolate}
main.wrap h2{font-family:var(--type);font-weight:400;letter-spacing:.03em}
.panel{background:@@SHEET@@;border:0;border-radius:0;box-shadow:0 3px 6px rgba(0,0,0,.25)}
.btn{border-radius:2px}
.chip{background:#fbf4e2}
/* red rubber stamp rank headings */
.mgroup{width:max-content;margin:24px 0 6px 6px;padding:4px 16px;border:3px double #b3261e;border-radius:3px;font-family:"Cinzel",serif;font-size:1.2rem;font-weight:700;letter-spacing:.22em;color:#b3261e;transform:rotate(-2.5deg);-webkit-mask:@@WORN@@ 0 0/140px;mask:@@WORN@@ 0 0/140px;opacity:.85}
/* file sheets, clipped, stamped, a little messy */
.mcards{gap:26px 20px;padding-top:8px}
.mcard{position:relative;border:0;border-radius:0;background:@@SHEET@@;box-shadow:0 1px 2px rgba(0,0,0,.25),0 8px 12px -6px rgba(0,0,0,.4);transform:rotate(-1deg);counter-increment:mfile}
.mcards{counter-reset:mfile}
.mcard:nth-of-type(even){transform:rotate(.8deg)}
.mcard:nth-of-type(5n){transform:rotate(-.2deg) translateY(4px)}
.mcard:nth-of-type(4n+2){background:@@RING@@ 88% 70%/130px no-repeat,@@SHEET@@}
.mcard:nth-of-type(7n+3){background:@@SHEETD@@}
.mcard::before{content:"";position:absolute;top:-14px;left:22px;width:16px;height:44px;background:@@CLIP@@ center/contain no-repeat;transform:rotate(-8deg)}
.mcard:nth-of-type(3n)::before{left:auto;right:30px;transform:rotate(6deg)}
@@STAMP_FILE@@
@@STAMP_SEAL@@
.mcard:hover{border:0;transform:rotate(0) translateY(-3px);box-shadow:0 14px 20px -8px rgba(0,0,0,.5)}
.mcard .t b{font-family:var(--type);font-weight:400;font-size:1.15rem;color:#1f1912;letter-spacing:.02em}
.mcard .t>.small::before{content:"File No. " counter(mfile,decimal-leading-zero) " · ";font-family:var(--type);color:#8a2018}
.micon{background:#fbf6ea;border-radius:0;padding:4px;box-shadow:0 2px 4px rgba(0,0,0,.3);transform:rotate(-2deg)}
.micon img{filter:sepia(.15)}
/* drawer: the case file */
aside.drawer{background:@@SHEETBIG@@;border-left:0;box-shadow:-12px 0 30px rgba(0,0,0,.45)}
aside.drawer::before{content:"";position:absolute;left:12px;top:120px;bottom:120px;width:14px;pointer-events:none;background:radial-gradient(circle at 7px 7px,#2f1d10 5px,rgba(0,0,0,.15) 6px,transparent 7px) 0 0/14px 160px repeat-y}
.dhead{background:@@MANILA@@;border-bottom:2px solid #a8884c;color:#2a2118}
.dhead::before{content:"HUNTER'S GUILD · MONSTER FILE";font-family:var(--type);font-size:.85rem;letter-spacing:.06em;color:#5a4a32;margin-right:auto;padding-left:20px}
.dhead .btn{background:#f1e6cc;border-color:#a8884c;color:#2a2118}
.dbody{padding-left:40px}
.dtitle{position:relative}
.dtitle h2{font-family:var(--type);font-weight:400;font-size:1.8rem;color:#1f1912}
@@STAMP_DRAWER@@
.dbody h3{font-family:var(--type);font-weight:400;font-size:1.15rem;letter-spacing:.04em;color:#1f1912;text-decoration:underline;text-decoration-thickness:1px;text-underline-offset:4px}
.box{border:1px solid rgba(102,86,64,.35);border-radius:0;background:rgba(255,252,242,.5);box-shadow:none}
.mpic{position:relative;background:#fbf6ea;border-radius:0;padding:14px;box-shadow:0 3px 8px rgba(0,0,0,.3);transform:rotate(-.8deg)}
.mpic::before{content:"";position:absolute;top:-16px;right:40px;width:20px;height:54px;background:@@CLIP@@ center/contain no-repeat;transform:rotate(10deg);z-index:2}
table.grid thead th{font-family:var(--type);font-weight:400;letter-spacing:.04em;text-transform:none;font-size:.82rem;color:#3a2e20;border-bottom:2px solid #3a2e20}
.khow>summary::before{color:#b3261e}
footer.credits{background:rgba(0,0,0,.45);color:#cbb28a;border-top:0}
footer.credits a{color:#f1e6cc}
/* home: folders on the desk */
body>header:not(.top){text-align:center;padding:52px 0 30px}
body>header:not(.top) .kicker{display:inline-block;color:#e2584a;border:3px double #e2584a;padding:2px 12px;font-family:"Cinzel",serif;letter-spacing:.25em;transform:rotate(-3deg);-webkit-mask:@@WORN@@ 0 0/140px;mask:@@WORN@@ 0 0/140px;background:rgba(241,230,204,.0)}
body>header:not(.top) h1{display:inline-block;font-family:var(--type);font-weight:400;color:#1f1912;background:@@LABEL@@;padding:12px 26px;font-size:clamp(1.6rem,5vw,2.8rem);transform:rotate(-1deg);box-shadow:0 6px 14px rgba(0,0,0,.5)}
body>header:not(.top) .lede{margin:14px auto 0;color:#e6d3ad;font-family:"IM Fell English",Georgia,serif;font-size:1.12rem}
.games{gap:40px 26px;padding-top:30px}
a.game{border:0;border-radius:0 6px 6px 6px;background:@@MANILA@@;box-shadow:0 14px 26px rgba(0,0,0,.5);padding:28px 24px 22px;overflow:visible}
a.game::before{content:"";position:absolute;top:-24px;left:0;width:46%;height:26px;background:var(--manila);clip-path:polygon(0 0,calc(100% - 14px) 0,100% 100%,0 100%);border-radius:6px 0 0 0}
a.game:hover{border:0;transform:translateY(-3px)}
.game .tag{position:absolute;top:-19px;left:14px}
.game .tag b{background:transparent;color:#2a2118;font-family:var(--type);font-weight:400;padding:0}
.game .tag span{font-family:var(--type);color:#5a4a32}
.game h2{font-family:var(--type);font-weight:400;color:#1f1912;background:@@LABEL@@;padding:6px 10px;width:fit-content;max-width:100%;transform:rotate(-.8deg);box-shadow:0 1px 2px rgba(0,0,0,.3)}
.game p{font-family:"IM Fell English",Georgia,serif;font-size:1.05rem;color:#3a2e20}
.game .stats span b{font-family:var(--type);font-weight:400}
.game .go{font-family:var(--type);color:#b3261e}
.how div{background:@@SHEET@@;border:0;padding:14px 16px;box-shadow:0 8px 12px -6px rgba(0,0,0,.5);transform:rotate(-.7deg)}
.how div:nth-child(even){transform:rotate(.9deg)}
.how h3{font-family:var(--type);font-weight:400}
body>footer:not(.credits){background:rgba(0,0,0,.45);color:#cbb28a;border-top:0}
body>footer:not(.credits) a{color:#f1e6cc}
@media (max-width:640px){main.wrap{margin:10px 8px 20px;padding:26px 16px 32px}.dhead::before{font-size:.7rem}}
''',
        WOOD=url(wood('#2a1709', '#5a3a20', 160)), WOODD=url(wood('#1f1107', '#3c2412', 110)),
        LABEL='linear-gradient(#fbf6e6,#efe4c6)', MANILA=paper('#d9b979', gr2), SHEET=paper('#f1e6cc', gr2), SHEETD=paper('#e3d1a6', gr2), SHEETBIG=paper('#f0e4c8', gr),
        TAB=folder_tab_clip(), RING=url(stain_ring('#6b3d12', .32)), CLIP=url(paperclip()),
        STAMP_FILE=stamp_css('.mcard:nth-of-type(3n+1)::after', 'ON FILE', rot=-11, size='.7rem', extra='right:12px;bottom:10px'),
        STAMP_SEAL=stamp_css('.mcard:nth-of-type(5n+3)::after', '★ GUILD ★', color='#8a2018', rot=8, size='.68rem', extra='right:14px;top:12px;border-radius:999px'),
        STAMP_DRAWER=stamp_css('.dtitle::after', 'GUILD ARCHIVES', rot=-8, size='.85rem', extra='right:4px;top:0'),
        WORN=url(worn_mask()))
    return T(css, WORN=url(worn_mask()))

if __name__ == '__main__':
    make.THEMES.clear()
    make.THEMES.update({'e': ('Quest Board', theme_e), 'f': ('Leather Journal', theme_f), 'g': ('Guild Dossier', theme_g)})
    make.build()
