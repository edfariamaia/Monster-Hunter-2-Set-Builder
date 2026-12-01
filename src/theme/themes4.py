# E2: Quest Board with all the F2 mess (varied papers, pins, stamps, stains) and a high-contrast monster page.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from assets import url, grain, emblem_svg
from assets2 import *
from themes2 import T, LIGHT, paper
from themes3 import wax, ink
import fonts as make

GREEN = ('#4a6a3a', '#2c4a22', '#16260e')

def pin(color):
    a, b, c = {'red': ('#ffb09f', '#b3261e', '#4a0b07'), 'brass': ('#fff3c4', '#b88a1e', '#4a3207'),
               'blue': ('#b8d4ff', '#2d5fa8', '#0c2147'), 'iron': ('#e9e2d0', '#6b645a', '#2a2620')}[color]
    return f'radial-gradient(circle at 35% 30%,{a},{b} 50%,{c})'

def theme_e2():
    gr = url(grain(.2)); gr2 = url(grain(.12, 1.3))
    rot = [-1.6, .9, -.5, 1.3, -1.0, .4, 1.7]
    dy = [0, 6, -3, 9, 2]
    tones = ['#ead6ab', '#dcc08a', '#f2e3c0', '#d4b47a', '#e6cf9c']
    v = ''.join(f'.mcard:nth-of-type(7n+{i+1}){{--r:{r}deg}}' for i, r in enumerate(rot))
    v += ''.join(f'.mcard:nth-of-type(5n+{i+1}){{--y:{y}px}}' for i, y in enumerate(dy))
    v += ''.join(f'.mcard:nth-of-type(5n+{i+1}){{--pp:{t}}}' for i, t in enumerate(reversed(tones)))
    torn_rules = ''.join(f'.mcard:nth-of-type(4n+{i+1}){{clip-path:{torn(s, d)}}}' for i, (s, d) in enumerate([(3, 4), (8, 6), (11, 3), (17, 7)]))
    # pins: different colours and places; some notices get two pins, some a nail
    pins = (f'.mcard::before{{content:"";position:absolute;top:7px;left:50%;width:12px;height:12px;margin-left:-6px;border-radius:50%;background:{pin("red")};box-shadow:1px 3px 3px rgba(0,0,0,.45);z-index:3}}'
            f'.mcard:nth-of-type(6n+2)::before{{left:14%;background:{pin("brass")}}}'
            f'.mcard:nth-of-type(6n+4)::before{{left:24%;top:9px;background:{pin("blue")}}}'
            f'.mcard:nth-of-type(6n+5)::before{{left:8px;top:8px;margin:0;width:9px;height:9px;background:{pin("iron")};box-shadow:1px 2px 2px rgba(0,0,0,.5)}}'
            f'.mcard:nth-of-type(9n+7)::before{{left:60%;width:16px;height:16px;margin-left:-8px;background:{pin("brass")}}}')
    css = make.CINZEL + make.FELL + T(LIGHT + '''
  --bg:transparent; --panel:#efdcb3; --sunk:#e3cb98; --ink:#2b1a0d; --muted:#6e5232; --line:#c4a676;
  --accent:#8a3a12; --accent-soft:#efd2a6; --accent-ink:#fff4e0; --shadow:0 14px 28px rgba(20,10,4,.5);
  --f-display:"Cinzel",Georgia,serif; --gold:#e3c27e; --dk:#3a2112;
}
html{background:radial-gradient(ellipse at 78% 0%,rgba(255,206,130,.18),transparent 55%),radial-gradient(ellipse at 10% 110%,rgba(0,0,0,.6),transparent 60%),@@WOOD@@ 0 0/900px;background-attachment:fixed}
body{background:transparent}
body::before{background:#1e1108}
/* the sign, a bit crooked, with old notices nailed behind it */
header.top{background:@@WOODD@@ 0 0/900px;border-bottom:0;box-shadow:inset 0 2px 0 rgba(255,255,255,.08),inset 0 -2px 0 rgba(0,0,0,.4),0 6px 0 #1e1108,0 10px 20px rgba(0,0,0,.4)}
header.top::after{content:"";position:absolute;left:0;right:0;bottom:-6px;height:6px;background:radial-gradient(circle at 12px 3px,#c9b27a 2px,#6b5a33 3px,transparent 3.5px) 0 0/61px 6px repeat-x,linear-gradient(#2a2622,#14110f)}
.brand h1{font-family:"Cinzel",serif;font-weight:700;color:var(--gold);letter-spacing:.07em;text-shadow:0 -1px 0 rgba(0,0,0,.8),0 1px 0 rgba(255,220,160,.25);transform:rotate(-.6deg)}
.brand span{color:#c9a978}
.brand .home{border-color:#8a6a3e;color:var(--gold);border-radius:50%}
.mode{border:0;background:rgba(0,0,0,.25);border-radius:3px;box-shadow:inset 0 1px 3px rgba(0,0,0,.6);transform:rotate(.8deg)}
.mode button{font-family:"Cinzel",serif;font-weight:600;color:#d8bd8a}
.mode button[aria-pressed="true"]{background:@@PAPER@@;color:#3a2412;box-shadow:0 2px 4px rgba(0,0,0,.4)}
/* wiki tabs: scraps of different paper, nailed crooked */
nav.tabs{background:transparent;padding:4px 0 4px;gap:8px 9px;flex-wrap:wrap}
nav.tabs button{position:relative;font-family:"Cinzel",serif;font-weight:700;font-size:.8rem;color:#3a2412;background:@@PAPER@@;border-radius:0;padding:8px 13px 7px;box-shadow:0 3px 5px rgba(0,0,0,.45);transform:rotate(var(--tr,-1.5deg)) translateY(var(--ty,0))}
nav.tabs button:nth-child(1){--tr:-2deg}nav.tabs button:nth-child(2){--tr:1.6deg;--ty:2px;background:@@PAPERD@@}nav.tabs button:nth-child(3){--tr:-.4deg;--ty:-1px}
nav.tabs button:nth-child(4){--tr:2.4deg;--ty:3px;background:@@PAPERL@@}nav.tabs button:nth-child(5){--tr:-1.1deg}nav.tabs button:nth-child(6){--tr:.7deg;--ty:-2px;background:@@PAPERD@@}
nav.tabs button:nth-child(7){--tr:-2.6deg;--ty:2px}nav.tabs button:nth-child(8){--tr:1.2deg;background:@@PAPERL@@}
nav.tabs button:nth-child(odd){clip-path:@@TORNT@@}
nav.tabs button::before{content:"";position:absolute;top:2px;left:50%;width:6px;height:6px;margin-left:-3px;border-radius:50%;background:@@PIN_IRON@@}
nav.tabs button:nth-child(3n)::before{left:12px}
nav.tabs button:nth-child(4n+2)::before{left:auto;right:10px}
nav.tabs button[aria-current="true"]{transform:rotate(0) translateY(-3px) scale(1.07);background:@@PAPERL@@;color:#000;box-shadow:0 6px 10px rgba(0,0,0,.5);z-index:2}
nav.tabs button[aria-current="true"]::before{width:9px;height:9px;margin-left:-4.5px;background:@@PIN_RED@@}
/* the board: cork, worn frame, a few leftover scraps and an old notice stuck behind */
main.wrap{position:relative;margin-top:26px;margin-bottom:36px;padding:40px 36px 52px;border-radius:4px;
  background:radial-gradient(ellipse at 80% 10%,rgba(255,220,160,.18),transparent 45%),radial-gradient(ellipse at 15% 95%,rgba(40,20,5,.35),transparent 50%),@@CORK@@ 0 0/260px;
  box-shadow:inset 0 0 0 14px #5a3519,inset 0 0 0 16px #2b170a,inset 0 0 0 17px rgba(255,220,160,.15),inset 0 0 40px 18px rgba(0,0,0,.45),0 18px 40px rgba(0,0,0,.55)}
main.wrap::before{content:"";position:absolute;top:18px;right:52px;width:170px;height:120px;background:@@PAPERD@@;clip-path:@@TORN9@@;transform:rotate(8deg);opacity:.85;box-shadow:0 4px 8px rgba(0,0,0,.35);pointer-events:none}
main.wrap::after{content:"";position:absolute;left:26px;bottom:24px;width:90px;height:56px;background:@@PAPERL@@;clip-path:@@TORN4@@;transform:rotate(-14deg);opacity:.8;pointer-events:none}
main.wrap>*{position:relative}
main.wrap h2{color:#2b1a0d}
main.wrap>section>.row:first-child{width:fit-content;justify-self:start;background:@@PAPERL@@;padding:6px 16px;transform:rotate(-1.2deg);box-shadow:0 3px 6px rgba(0,0,0,.35);margin-bottom:6px}
.panel{background:@@PAPER@@;border:0;border-radius:1px;box-shadow:0 4px 8px rgba(0,0,0,.35)}
.btn{border-radius:2px}
.btn.primary{background:linear-gradient(#9c4a1c,#6e2c0c);border-color:#4e1e06}
.chip{background:#f6ead0}
/* rank headings: strips nailed wherever there was room */
.mgroup{position:relative;justify-self:start;width:max-content;margin:24px 0 6px 14px;padding:8px 30px;border:0;background:@@PAPERL@@;box-shadow:0 4px 8px rgba(0,0,0,.35);transform:rotate(-1.8deg);
  font-family:"Cinzel",serif;font-size:1rem;letter-spacing:.2em;color:#b3261e;clip-path:@@TORNH@@}
h3.mgroup:nth-of-type(2){justify-self:center;transform:rotate(1.4deg)}
h3.mgroup:nth-of-type(3){justify-self:end;margin-right:30px;transform:rotate(-.6deg)}
.mgroup::before,.mgroup::after{content:"";position:absolute;top:50%;width:9px;height:9px;margin-top:-4.5px;border-radius:50%;background:@@PIN_IRON@@;box-shadow:1px 2px 2px rgba(0,0,0,.4)}
.mgroup::before{left:9px;top:38%}.mgroup::after{right:11px;top:62%}
/* the notices */
.mcards{filter:drop-shadow(0 6px 6px rgba(0,0,0,.45));gap:28px 22px;padding-top:8px}
@@VARS@@
.mcard{position:relative;border:0;border-radius:0;padding:26px 76px 20px 18px;background:@@GR2@@,var(--pp,#ead6ab);transform:translateY(var(--y,0)) rotate(var(--r,0deg));transition:transform .15s}
@@TORNS@@
.mcard:nth-of-type(6n+1){background:@@RING@@ 82% 70%/118px no-repeat,@@GR2@@,var(--pp)}
.mcard:nth-of-type(8n+4){background:@@RING@@ 12% -30%/150px no-repeat,@@GR2@@,var(--pp)}
.mcard:nth-of-type(10n+7){background:@@BLOT@@ 6% 92%/40px no-repeat,@@GR2@@,var(--pp)}
.mcard:nth-of-type(11n+9){background:@@FOLD@@,@@GR2@@,var(--pp)}
.mcard:hover{border:0;transform:translateY(calc(var(--y,0px) - 3px)) rotate(0deg) scale(1.02);z-index:2}
@@PINS@@
@@HUNT@@
@@HUNT2@@
@@HUNT3@@
@@SLAY@@
@@SEAL1@@
@@SEAL2@@
@@GUILD@@
.mcard .t b{font-family:"Cinzel",serif;font-weight:700;font-size:1.08rem;color:#2b1a0d}
.mcard .t>.small{font-family:"IM Fell English",Georgia,serif;font-size:.95rem;font-style:italic}
.micon{background:#f4e6c6;border-radius:0;box-shadow:inset 0 0 0 1px #8a6a3e,inset 0 0 0 4px #f4e6c6,inset 0 0 0 5px rgba(138,106,62,.5);transform:rotate(calc(var(--r,0deg) * -1.4))}
.micon img{filter:sepia(.25) saturate(.9)}
/* ── monster page: the contract, now with dark accents ── */
aside.drawer{background:radial-gradient(ellipse at 88% 3%,rgba(255,248,226,.5),transparent 35%),radial-gradient(ellipse at 5% 96%,rgba(90,45,15,.3),transparent 40%),@@GR@@,#e8d3a6;border-left:0;box-shadow:-12px 0 30px rgba(0,0,0,.5)}
.dhead{background:@@WOODD@@ 0 0/900px;border-bottom:3px solid #1e1108;color:#efdcb3}
.dhead .btn{background:rgba(0,0,0,.3);border-color:#8a6a3e;color:#efdcb3}
.dbody{gap:24px}
.mpic{position:relative;background:radial-gradient(circle at 50% 45%,rgba(255,220,160,.12),transparent 60%),@@WOODD@@ 0 0/600px;border-radius:2px;box-shadow:inset 0 0 0 2px #1e1108,inset 0 0 40px rgba(0,0,0,.6),0 6px 14px rgba(40,20,6,.45);transform:rotate(-.6deg)}
.mpic::before{content:"";position:absolute;inset:8px;pointer-events:none;background:
  @@PIN_BRASS@@ 0 0/14px 14px no-repeat,@@PIN_BRASS@@ 100% 0/14px 14px no-repeat,@@PIN_BRASS@@ 0 100%/14px 14px no-repeat,@@PIN_BRASS@@ 100% 100%/14px 14px no-repeat}
.mpic figcaption{color:#d8bd8a}
.dtitle{position:relative}
.dtitle h2{font-family:"Cinzel",serif;font-weight:700;font-size:1.75rem;color:#24140a}
@@STAMP_TITLE@@
@@SEAL_TITLE@@
.statgrid .kv,.mcrowns .kv{background:@@GR2@@,#cfae78;border:1px solid #7a5530;border-radius:0;box-shadow:1px 2px 0 rgba(60,30,10,.25)}
.mcrowns .kv:nth-child(1){transform:rotate(-.7deg)}.mcrowns .kv:nth-child(3){transform:rotate(.9deg) translateY(2px)}
.statgrid .kv span,.mcrowns .kv span{color:#4a2d17}
.mweakbox{position:relative;background:@@GR2@@,#f4e6c6;border:0;border-radius:0;clip-path:@@TORNW@@;filter:drop-shadow(0 4px 4px rgba(40,20,6,.35));transform:rotate(-.5deg);padding-top:18px}
.mweakbox::before{content:"";position:absolute;top:6px;left:30%;width:11px;height:11px;border-radius:50%;background:@@PIN_RED@@}
.mweakbox::after{content:"";position:absolute;top:8px;right:16%;width:9px;height:9px;border-radius:50%;background:@@PIN_IRON@@}
h2.msec{justify-self:start;width:fit-content;padding:7px 22px;background:@@WOODD@@ 0 0/600px;color:var(--gold);letter-spacing:.08em;border-radius:2px;box-shadow:inset 0 1px 0 rgba(255,255,255,.08),0 4px 8px rgba(0,0,0,.35);transform:rotate(-1.2deg)}
.box{position:relative;border:0;border-radius:0;background:@@GR2@@,#efdcb3;box-shadow:0 2px 3px rgba(60,30,10,.25),0 10px 16px -10px rgba(40,20,6,.55);padding-top:18px}
.box:nth-of-type(3n+2){background:@@GR2@@,#e3c995;transform:rotate(.3deg)}
.box:nth-of-type(3n){background:@@RING@@ 97% -6%/130px no-repeat,@@GR2@@,#f3e4c4;transform:rotate(-.35deg)}
.box:nth-of-type(4n+1){background:@@RING@@ 3% 106%/150px no-repeat,@@BLOT@@ 92% 90%/34px no-repeat,@@GR2@@,#efdcb3}
.box::before{content:"";position:absolute;top:-6px;left:22px;width:12px;height:12px;border-radius:50%;background:@@PIN_IRON@@;box-shadow:1px 2px 2px rgba(0,0,0,.4);z-index:2}
.box:nth-of-type(3n)::before{left:auto;right:28%;background:@@PIN_RED@@}
.box:nth-of-type(4n+1)::before{left:48%;background:@@PIN_BRASS@@}
.dbody .box h3{display:inline-block;width:fit-content;margin-left:-24px;padding:5px 16px 6px 20px;background:@@WOODD@@ 0 0/600px;color:#f1dfb8;font-family:"Cinzel",serif;font-weight:700;font-size:.95rem;letter-spacing:.08em;box-shadow:2px 3px 0 rgba(30,15,5,.4);transform:rotate(-1deg)}
.dbody .box:nth-of-type(even) h3{background:@@GR@@,linear-gradient(#8a2a1a,#5e1a0e);transform:rotate(.8deg)}
@@ST_A@@
@@ST_B@@
@@ST_C@@
table.grid thead th{background:#3a2112;color:#f1dfb8;font-family:"Cinzel",serif;border-bottom:0}
table.grid thead th img{filter:drop-shadow(0 0 1px #f1dfb8)}
table.grid td{border-bottom-color:rgba(110,82,50,.35)}
table.grid tbody tr:nth-child(even) td{background-color:rgba(120,80,40,.07)}
.khow>summary::before{color:#b3261e}
footer.credits{background:rgba(0,0,0,.5);color:#c9a978;border-top:0}
footer.credits a{color:var(--gold)}
/* ── home ── */
body>header:not(.top){padding:44px 0 30px}
body>header:not(.top) .wrap{position:relative;max-width:800px;margin-left:max(16px,calc(50% - 470px));background:@@WOODD@@ 0 0/900px;padding:26px 30px 24px;border-radius:4px;box-shadow:inset 0 2px 0 rgba(255,255,255,.08),inset 0 -3px 0 rgba(0,0,0,.4),0 14px 26px rgba(0,0,0,.5);transform:rotate(-1.2deg)}
body>header:not(.top) .wrap::before{content:"";position:absolute;top:12px;left:16px;width:12px;height:12px;border-radius:50%;background:@@PIN_IRON@@}
@@SEAL_HOME@@
body>header:not(.top) .kicker{color:#d8bd8a;font-family:"Cinzel",serif;letter-spacing:.3em}
body>header:not(.top) h1{font-family:"Cinzel",serif;font-weight:700;color:var(--gold);letter-spacing:.05em;font-size:clamp(1.9rem,5.5vw,3.2rem);text-shadow:0 -1px 0 rgba(0,0,0,.8),0 1px 0 rgba(255,220,160,.25)}
body>header:not(.top) .lede{color:#e6cfa2;font-family:"IM Fell English",Georgia,serif;font-size:1.12rem;max-width:600px}
.games{filter:drop-shadow(0 8px 8px rgba(0,0,0,.5));gap:36px 26px;padding-top:24px}
a.game{position:relative;border:0;border-radius:0;background:@@GR2@@,#ead6ab;clip-path:@@TORN@@;padding:38px 26px 28px;transform:rotate(-1.6deg)}
a.game:nth-child(2){transform:rotate(1.3deg) translateY(10px);background:@@RING@@ 90% 78%/150px no-repeat,@@GR2@@,#dcc08a;clip-path:@@TORN2@@}
a.game:nth-child(3){transform:rotate(-.4deg) translateY(-4px);background:@@BLOT@@ 94% 12%/46px no-repeat,@@GR2@@,#f0e0bc}
a.game::before{content:"";position:absolute;top:12px;left:46%;width:14px;height:14px;border-radius:50%;background:@@PIN_RED@@;z-index:2}
a.game:nth-child(2)::before{left:16%;background:@@PIN_BRASS@@}
a.game:nth-child(3)::before{left:auto;right:18%;background:@@PIN_BLUE@@}
@@SEAL_G1@@
@@SEAL_G3@@
@@STAMP_G2@@
a.game:hover{transform:rotate(0) translateY(-3px);border:0}
.game .tag b{background:transparent;color:#b3261e;border:2px solid #b3261e;border-radius:2px;font-family:"Cinzel",serif;letter-spacing:.1em;transform:rotate(-6deg);-webkit-mask:@@WORN@@ 0 0/120px;mask:@@WORN@@ 0 0/120px}
a.game:nth-child(2) .tag b{transform:rotate(5deg)}
.game .tag span{font-family:"Cinzel",serif;color:#6e5232}
.game h2{font-family:"Cinzel",serif;color:#2b1a0d}
.game p{font-family:"IM Fell English",Georgia,serif;font-size:1.05rem;color:#4e3a22}
.game .stats{border-top:1px dashed #8a6a3e;padding-top:8px}
.game .go{font-family:"Cinzel",serif;color:#8a3a12}
.how:not(.src) div{position:relative;background:@@GR2@@,#f2e3c0;border:0;padding:16px 16px 14px;box-shadow:0 6px 10px rgba(0,0,0,.45);transform:rotate(-.9deg)}
.how:not(.src) div:nth-child(2){transform:rotate(1.4deg) translateY(8px);background:@@GR2@@,#dcc08a}
.how:not(.src) div:nth-child(3){transform:rotate(-.2deg) translateY(-2px)}
.how:not(.src) div::before{content:"";position:absolute;top:5px;left:50%;width:9px;height:9px;border-radius:50%;background:@@PIN_IRON@@}
.how:not(.src) div:nth-child(2)::before{left:20px;background:@@PIN_RED@@}
.how:not(.src) h3{font-family:"Cinzel",serif;color:#2b1a0d}
.how:not(.src) p{color:#4e3a22}
body>footer:not(.credits){background:rgba(0,0,0,.5);color:#c9a978;border-top:0}
body>footer:not(.credits) a{color:var(--gold)}
@media (max-width:640px){main.wrap{margin:12px 6px 20px;padding:30px 18px 34px}main.wrap::before{width:110px;height:80px;right:20px}
  body>header:not(.top) .wrap{margin:0 12px;width:auto;padding:22px 20px 28px}body>header:not(.top) .wrap::after{width:54px;height:54px;right:-6px;bottom:-24px}.dtitle::after{right:6px;top:58px;font-size:.62rem}}
''',
        WOOD=url(wood('#2c180b', '#6a4426', 150)), WOODD=url(wood('#24150a', '#4a2d17', 110)), CORK=url(cork()),
        PAPER=paper('#ead6ab', gr2), PAPERL=paper('#f3e5c4', gr2), PAPERD=paper('#dcc08a', gr2),
        GR=gr, GR2=gr2, VARS=v, TORNS=torn_rules, PINS=pins,
        TORN=torn(3), TORN2=torn(8), TORN4=torn(4, 5), TORN9=torn(9, 6), TORNT=torn(21, 3, 14), TORNH=torn(13, 4, 20), TORNW=torn(31, 5),
        RING=url(stain_ring()), BLOT=url(blot()),
        FOLD='linear-gradient(135deg,transparent 46%,rgba(90,50,15,.18) 50%,rgba(255,250,230,.25) 53%,transparent 58%)',
        HUNT=ink('.mcard:has(.mweak)::after', 'HUNT', 'right:9px;top:16px', rot=-14, size='.8rem', color='#b3261e'),
        HUNT2=ink('.mcard:has(.mweak):nth-of-type(3n+2)::after', 'HUNT', 'right:10px;bottom:7px', rot=9, size='.78rem', color='#b3261e'),
        HUNT3=ink('.mcard:has(.mweak):nth-of-type(5n+3)::after', 'HUNT', 'right:11px;top:42%', rot=-5, size='.74rem', color='#9a1e17'),
        SLAY=ink('.mcard:not(:has(.mweak))::after', 'SLAY', 'right:10px;bottom:14px', rot=11, size='.8rem', color='#7a4a12'),
        SEAL1=wax('.mcard:has(.mweak):nth-of-type(8n+6)::after', 'right:12px;top:12px', 44, 18),
        SEAL2=wax('.mcard:has(.mweak):nth-of-type(13n+10)::after', 'right:16px;bottom:12px', 38, -24, GREEN),
        GUILD=ink('.mcard:has(.mweak):nth-of-type(11n+4)::after', 'GUILD', 'right:10px;bottom:12px', rot=-7, size='.64rem', color='#5a2a12', shape='round'),
        STAMP_TITLE=ink('.dtitle::after', 'GUILD APPROVED', 'right:84px;top:-2px', rot=-9, size='.76rem'),
        SEAL_TITLE=wax('.dtitle::before', 'right:8px;top:-10px', 60, 14),
        ST_A=ink('.dbody .box:nth-of-type(2)::after', 'HUNTER\'S GUILD', 'right:200px;top:-14px', rot=5, size='.66rem'),
        ST_B=ink('.dbody .box:nth-of-type(3)::after', '★ VERIFIED ★', 'right:44px;top:-17px', rot=-10, size='.62rem', color='#5a2a12', shape='round'),
        ST_C=wax('.dbody .box:nth-of-type(5)::after', 'right:-12px;top:-14px', 42, 22, GREEN),
        SEAL_HOME=wax('body>header:not(.top) .wrap::after', 'right:-20px;bottom:-24px', 84, 16),
        SEAL_G1=wax('a.game:nth-child(1)::after', 'right:-6px;top:-8px', 56, 12),
        SEAL_G3=wax('a.game:nth-child(3)::after', 'left:14px;bottom:-6px', 48, -22, GREEN),
        STAMP_G2=ink('a.game:nth-child(2)::after', 'QUEST', 'right:24px;top:30px', rot=12, size='.8rem'),
        PIN_RED=pin('red'), PIN_BRASS=pin('brass'), PIN_BLUE=pin('blue'), PIN_IRON=pin('iron'),
        WORN=url(worn_mask()), SEALMARK=url(emblem_svg('#ffd9c4', .55, 120)))
    return T(css, WORN=url(worn_mask()), SEALMARK=url(emblem_svg('#ffd9c4', .55, 120)))

if __name__ == '__main__':
    make.THEMES.clear()
    make.THEMES.update({'e2': ('Quest Board (messier)', theme_e2)})
    make.build()
