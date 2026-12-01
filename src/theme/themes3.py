# F2: Leather Journal, messier and with more contrast on the monster page.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from assets import url, grain, emblem_svg
from assets2 import *
from themes2 import T, LIGHT, paper, RIB
import fonts as make

def wax(sel, extra, size=46, rot=0, color=('#c8402c', '#8e1d12', '#5a0e08')):
    a, b, c = color
    return (f'{sel}{{content:"";position:absolute;width:{size}px;height:{size}px;'
            f'border-radius:48% 52% 50% 46%/50% 46% 54% 50%;transform:rotate({rot}deg);pointer-events:none;z-index:2;'
            f'background:@@SEALMARK@@ center/72% no-repeat,radial-gradient(circle at 38% 34%,{a},{b} 58%,{c});'
            f'box-shadow:0 0 0 3px rgba(142,29,18,.35),inset 0 -3px 6px rgba(0,0,0,.35),inset 0 2px 3px rgba(255,200,180,.35),2px 4px 5px rgba(40,10,4,.35);'
            f'border:0;padding:0;font-size:0;opacity:1;mix-blend-mode:normal;-webkit-mask:none;mask:none;left:auto;right:auto;top:auto;bottom:auto;{extra}}}')

def ink(sel, text, extra, rot=-10, size='.7rem', color='#a3221a', shape='rect'):
    br = {'rect': '2px', 'round': '999px', 'oval': '50%/45%'}[shape]
    pad = {'rect': '2px 8px', 'round': '6px 10px', 'oval': '8px 14px'}[shape]
    return (f'{sel}{{content:"{text}";position:absolute;font-family:"Cinzel",serif;font-weight:700;font-size:{size};letter-spacing:.12em;white-space:nowrap;'
            f'color:{color};border:2px solid currentColor;border-radius:{br};padding:{pad};transform:rotate({rot}deg);opacity:.72;mix-blend-mode:multiply;pointer-events:none;z-index:2;'
            f'-webkit-mask:@@WORN@@ 0 0/110px;mask:@@WORN@@ 0 0/110px;width:auto;height:auto;background:none;box-shadow:none;left:auto;right:auto;top:auto;bottom:auto;{extra}}}')

def theme_f2():
    gr = url(grain(.22)); gr2 = url(grain(.13, 1.3))
    leather = paper('#4a2c18', gr)
    rot = [-1.3, .6, -.4, 1.1, -.8, .3, 1.4]
    dy = [0, 3, -2, 5, 1]
    cards = ''.join(f'.mcard:nth-of-type(7n+{i+1}){{--r:{r}deg}}' for i, r in enumerate(rot))
    cards += ''.join(f'.mcard:nth-of-type(5n+{i+1}){{--y:{y}px}}' for i, y in enumerate(dy))
    tones = ['#e8d6ae', '#dcc391', '#efe0bd', '#d2b47e']
    cards += ''.join(f'.mcard:nth-of-type(4n+{i+1}){{--pp:{t}}}' for i, t in enumerate(tones))
    ribs = ''.join(f'nav.tabs button:nth-child({i+1}){{background:linear-gradient(90deg,rgba(0,0,0,.28),transparent 30%,transparent 70%,rgba(0,0,0,.28)),{c};--rb:{rb}px;--rr:{rr}deg}}'
                   for i, (c, rb, rr) in enumerate(zip(['#6e1c1a', '#2c4a2f', '#24365a', '#8c6a1e', '#52284f', '#7a2a1a', '#3a4f2a', '#2a3b52'],
                                                       [64, 52, 70, 46, 60, 74, 50, 66], [-1.2, .8, -.4, 1.4, -.9, .5, 1.1, -.6])))
    css = make.CINZEL + make.FELL + T(LIGHT + '''
  --bg:transparent; --panel:#e2cda2; --sunk:#d4ba88; --ink:#33200f; --muted:#6b4f30; --line:#b8976a;
  --accent:#7a1f1f; --accent-soft:#e8c9b0; --accent-ink:#fff1e0; --shadow:0 16px 34px rgba(20,10,4,.5);
  --f-display:"Cinzel",Georgia,serif; --gold:#d9b877; --dk:#3d2414; --dk2:#5a3519;
}
/* the desk under the journal, lit from one side */
html{background:radial-gradient(ellipse at 18% 8%,rgba(255,214,150,.22),transparent 55%),radial-gradient(ellipse at 90% 100%,rgba(0,0,0,.55),transparent 60%),@@WOOD@@ 0 0/900px;background-attachment:fixed}
body{background:transparent}
body::before{background:#22130a}
html::before{content:"";position:fixed;left:-60px;bottom:-40px;width:380px;height:260px;background:@@LOOSE@@;transform:rotate(14deg);box-shadow:0 10px 24px rgba(0,0,0,.45);pointer-events:none}
html::after{content:"";position:fixed;right:-30px;top:30%;width:180px;height:180px;background:@@RINGD@@ center/contain no-repeat;opacity:.55;pointer-events:none}
/* strap */
header.top{background:@@GR@@,linear-gradient(176deg,#2a170c,#3c2414 60%,#2e1a0d);border-bottom:0;box-shadow:0 8px 18px rgba(0,0,0,.45);overflow:visible}
header.top::after{content:"";position:absolute;left:14px;right:40px;bottom:6px;border-top:2px dashed rgba(217,184,119,.5);transform:rotate(-.15deg)}
.brand h1{font-family:"Cinzel",serif;font-weight:700;color:var(--gold);letter-spacing:.07em;text-shadow:0 1px 0 #000}
.brand span{color:#b99d6e}
.brand .home{border-color:#8a6a3e;color:var(--gold);border-radius:50%}
.mode{border:1px solid #8a6a3e;background:rgba(0,0,0,.25);border-radius:3px}
.mode button{font-family:"Cinzel",serif;font-weight:600;color:#cdb68a}
.mode button[aria-pressed="true"]{background:linear-gradient(#e6c98b,#b8904f);color:#2a1a0c}
/* worn ribbons of uneven length */
nav.tabs{background:transparent;padding:0;gap:6px;align-self:flex-start;margin-bottom:-74px;position:relative;z-index:3;flex-wrap:wrap}
nav.tabs button{font-family:"Cinzel",serif;font-weight:700;font-size:.74rem;letter-spacing:.04em;color:#f1e1c2;border-radius:0;padding:10px 10px var(--rb,60px);min-width:60px;clip-path:@@RIB@@;box-shadow:none;text-shadow:0 1px 1px rgba(0,0,0,.5);transform:rotate(var(--rr,0deg));transform-origin:top center;transition:padding .15s;filter:saturate(.8)}
nav.tabs button:hover{padding-bottom:calc(var(--rb,60px) + 6px)}
nav.tabs button[aria-current="true"]{padding-bottom:96px;color:#fff;box-shadow:none;filter:saturate(1.1) brightness(1.12)}
@@RIBS@@
/* the open journal lying on the desk: leather cover behind, page edges, uneven light */
main#main.wrap,main.wrap{position:relative;margin-top:34px;margin-bottom:46px;padding:40px 34px 52px 52px;border-radius:2px 8px 6px 2px;
  background:radial-gradient(ellipse at 12% 6%,rgba(255,246,220,.5),transparent 40%),radial-gradient(ellipse at 96% 92%,rgba(90,45,15,.32),transparent 45%),radial-gradient(ellipse at 60% 40%,rgba(120,70,25,.10),transparent 30%),@@GR2@@,#d8c093;
  box-shadow:inset 26px 0 30px -18px rgba(60,30,10,.6),inset 0 0 80px rgba(110,60,20,.3),3px 1px 0 #cdb27f,6px 2px 0 #b99c69,9px 4px 0 #a88a58,0 0 0 1px #4a2d17}
main.wrap::before{content:"";position:absolute;z-index:-1;inset:-14px -22px -18px -16px;border-radius:6px 12px 10px 6px;background:@@LEATHER@@;transform:rotate(-.5deg);box-shadow:0 24px 40px rgba(0,0,0,.6),inset 0 0 0 2px rgba(217,184,119,.18)}
main#main.wrap::after{content:"";position:absolute;top:-22px;right:118px;width:24px;height:96px;background:linear-gradient(90deg,rgba(0,0,0,.25),transparent 30%,transparent 70%,rgba(0,0,0,.25)),#6e1c1a;clip-path:@@RIB@@;transform:rotate(4deg);box-shadow:0 2px 4px rgba(0,0,0,.4)}
.panel{background:rgba(245,232,204,.45);border:1px solid rgba(107,79,48,.45);border-radius:2px}
.btn{border-radius:2px}
.chip{background:#efdfbd}
/* chapter headings: off-centre, slightly crooked */
.mgroup{position:relative;justify-self:start;display:block;border:0;padding:0 0 18px 6px;margin:26px 0 2px;font-family:"IM Fell English",Georgia,serif;font-style:italic;font-size:1.55rem;letter-spacing:.01em;text-transform:none;color:#3d2414;transform:rotate(-1.4deg);
  background:@@FLOUR@@ 0 100%/170px 14px no-repeat}
h3.mgroup:nth-of-type(2){transform:rotate(.8deg) translateX(30px)}
h3.mgroup:nth-of-type(3){transform:rotate(-.5deg) translateX(10px)}
.mgroup::after{content:"";position:absolute;left:calc(100% + 14px);top:6px;width:34px;height:26px;background:@@BLOT@@ center/contain no-repeat;opacity:.7}
/* entries: notes of different papers, crooked, taped or cornered, with stamps and stains here and there */
.mcards{gap:24px 20px}
@@CARDS@@
.mcard{position:relative;border:0;border-radius:1px;background:@@GR2@@,var(--pp,#e8d6ae);box-shadow:0 1px 2px rgba(60,30,10,.35),0 7px 12px -6px rgba(40,20,6,.5);transform:translateY(var(--y,0)) rotate(var(--r,0deg));transition:transform .15s,box-shadow .15s}
.mcard:nth-of-type(6n+1){background:@@RING@@ 84% 22%/112px no-repeat,@@GR2@@,var(--pp)}
.mcard:nth-of-type(8n+5){background:@@RING@@ 18% 115%/150px no-repeat,@@GR2@@,var(--pp)}
.mcard:nth-of-type(10n+7){background:@@BLOT@@ 92% 85%/38px no-repeat,@@GR2@@,var(--pp)}
.mcard:nth-of-type(9n+3){border-radius:0;clip-path:@@TORN@@}
.mcard:hover{border:0;transform:translateY(calc(var(--y,0px) - 3px)) rotate(0deg);box-shadow:0 14px 20px -8px rgba(40,20,6,.6)}
.mcard:nth-of-type(3n+2)::before{content:"";position:absolute;top:-9px;left:38%;width:70px;height:20px;background:rgba(232,218,180,.72);transform:rotate(-4deg);box-shadow:0 1px 2px rgba(0,0,0,.15);clip-path:polygon(0 10%,8% 0,16% 12%,24% 0,100% 6%,96% 50%,100% 100%,0 92%,4% 50%)}
.mcard:nth-of-type(6n+5)::before{content:"";position:absolute;top:-8px;right:16px;width:58px;height:18px;background:rgba(232,218,180,.72);transform:rotate(7deg)}
@@S1@@
@@S2@@
@@S3@@
@@S4@@
@@S5@@
.mcard .t b{font-family:"Cinzel",serif;font-weight:700;font-size:1.06rem;color:#2e1b0c}
.mcard .t>.small{font-family:"IM Fell English",Georgia,serif;font-style:italic;font-size:.95rem}
.micon{position:relative;background:#f1e2c0;border-radius:0;box-shadow:0 1px 3px rgba(60,30,10,.35);transform:rotate(calc(var(--r,0deg) * -1.6))}
.mcard:nth-of-type(3n+1) .micon::before{content:"";position:absolute;inset:-4px;background:
  linear-gradient(135deg,var(--dk) 50%,transparent 50%) 0 0/14px 14px no-repeat,linear-gradient(225deg,var(--dk) 50%,transparent 50%) 100% 0/14px 14px no-repeat,
  linear-gradient(45deg,var(--dk) 50%,transparent 50%) 0 100%/14px 14px no-repeat,linear-gradient(315deg,var(--dk) 50%,transparent 50%) 100% 100%/14px 14px no-repeat}
.micon img{filter:sepia(.3) saturate(.85)}
/* ── monster page: same paper, stronger contrast ── */
aside.drawer{background:radial-gradient(ellipse at 85% 4%,rgba(255,246,220,.45),transparent 35%),radial-gradient(ellipse at 10% 95%,rgba(90,45,15,.3),transparent 40%),@@GR@@,#dcc597;border-left:0;box-shadow:inset 22px 0 26px -16px rgba(60,30,10,.6),-12px 0 30px rgba(0,0,0,.5)}
aside.drawer::after{content:"";position:absolute;top:0;right:170px;width:22px;height:70px;background:linear-gradient(90deg,rgba(0,0,0,.25),transparent 30%,transparent 70%,rgba(0,0,0,.25)),#2c4a2f;clip-path:@@RIB@@;transform:rotate(-3deg);transform-origin:top;pointer-events:none;z-index:3}
.dhead{background:@@GR@@,linear-gradient(#2a170c,#3c2414);border-bottom:3px solid #1d0f06;color:#efdcb3}
.dhead .btn{background:rgba(0,0,0,.25);border-color:#8a6a3e;color:#efdcb3}
.dbody{gap:22px}
/* picture on a dark leather mat with gold corners */
.mpic{position:relative;background:radial-gradient(circle at 50% 45%,#5a3519,#2e1a0d 75%);border-radius:2px;box-shadow:inset 0 0 0 1px #1d0f06,inset 0 0 30px rgba(0,0,0,.55),0 6px 14px rgba(40,20,6,.45);transform:rotate(-.7deg)}
.mpic::before{content:"";position:absolute;inset:-5px;pointer-events:none;background:
  linear-gradient(135deg,#c9a04e 50%,transparent 50%) 0 0/24px 24px no-repeat,linear-gradient(225deg,#c9a04e 50%,transparent 50%) 100% 0/24px 24px no-repeat,
  linear-gradient(45deg,#c9a04e 50%,transparent 50%) 0 100%/24px 24px no-repeat,linear-gradient(315deg,#c9a04e 50%,transparent 50%) 100% 100%/24px 24px no-repeat}
.mpic figcaption{color:#d8bd8a}
.dtitle{position:relative}
.dtitle h2{font-family:"Cinzel",serif;font-weight:700;font-size:1.8rem;color:#2a170b}
.dtitle h2::after{content:"";display:block;width:150px;height:14px;margin-top:3px;background:@@FLOUR@@ left center/contain no-repeat;transform:rotate(-1deg)}
@@SEAL_TITLE@@
.statgrid .kv,.mcrowns .kv{background:@@GR2@@,#c9a873;border:1px solid #7a5530;border-radius:1px;box-shadow:1px 2px 0 rgba(60,30,10,.25)}
.mcrowns .kv:nth-child(2){transform:rotate(.6deg)}.mcrowns .kv:nth-child(3){transform:rotate(-.5deg)}
.statgrid .kv span,.mcrowns .kv span{color:#4a2d17}
.mweakbox{position:relative;background:@@GR2@@,#f2e4c3;border:0;border-radius:1px;box-shadow:0 1px 2px rgba(60,30,10,.3),0 8px 12px -8px rgba(40,20,6,.45);transform:rotate(.4deg)}
.mweakbox::before{content:"";position:absolute;top:-9px;left:26px;width:66px;height:18px;background:rgba(232,218,180,.8);transform:rotate(-5deg)}
.mweakbox::after{content:"";position:absolute;top:-8px;right:30px;width:50px;height:18px;background:rgba(232,218,180,.8);transform:rotate(6deg)}
h2.msec{display:inline-block;justify-self:start;width:fit-content;padding:6px 34px 7px 16px;background:@@GR@@,linear-gradient(#3d2414,#2a170c);color:var(--gold);letter-spacing:.08em;clip-path:polygon(0 0,100% 0,calc(100% - 14px) 50%,100% 100%,0 100%);transform:rotate(-1deg);margin-left:-8px}
/* boxes: different papers, dark tab labels, stains and stamps */
.box{position:relative;border:1px solid rgba(90,55,25,.4);border-radius:1px;background:@@GR2@@,#ecdcb6;box-shadow:0 1px 2px rgba(60,30,10,.25),0 8px 14px -10px rgba(40,20,6,.5);padding-top:16px}
.box:nth-of-type(3n+2){background:@@GR2@@,#e0c899;transform:rotate(.25deg)}
.box:nth-of-type(3n){background:@@RING@@ 96% 8%/120px no-repeat,@@GR2@@,#f0e2c0;transform:rotate(-.3deg)}
.box:nth-of-type(4n+1){background:@@RING@@ 4% 104%/150px no-repeat,@@GR2@@,#ecdcb6}
.dbody .box h3{display:inline-block;width:fit-content;margin-left:-22px;padding:4px 16px 5px 18px;background:@@GR@@,linear-gradient(#4a2d17,#33200f);color:#f1e1c2;font-family:"Cinzel",serif;font-style:normal;font-weight:700;font-size:.95rem;letter-spacing:.08em;box-shadow:2px 2px 0 rgba(30,15,5,.35)}
.dbody .box:nth-of-type(even) h3{background:@@GR@@,linear-gradient(#6e1c1a,#4e1210)}
@@ST_A@@
@@ST_B@@
@@ST_C@@
table.grid thead th{background:#4a2d17;color:#f1e1c2;font-family:"Cinzel",serif;border-bottom:0}
table.grid thead th:first-child{border-radius:1px 0 0 0}
table.grid thead th img{filter:drop-shadow(0 0 1px #f1e1c2)}
table.grid td{border-bottom-color:rgba(107,79,48,.35)}
table.grid tbody tr:nth-child(even) td{background-color:rgba(120,80,40,.07)}
.khow>summary::before{color:#7a1f1f}
footer.credits{background:rgba(20,10,4,.55);color:#b99d6e;border-top:0}
footer.credits a{color:var(--gold)}
/* home: the cover plate, off-centre, with a wax seal like the Archive */
body>header:not(.top){padding:56px 0 30px}
body>header:not(.top) .wrap{position:relative;max-width:780px;margin-left:max(16px,calc(50% - 430px));padding:30px 30px 26px;border-radius:6px 10px 8px 4px;background:@@EMB@@ calc(100% + 90px) -70px/380px no-repeat,@@LEATHER@@;box-shadow:inset 0 0 0 2px rgba(217,184,119,.35),inset 0 0 0 8px transparent,inset 0 0 0 9px rgba(217,184,119,.2),0 20px 36px rgba(0,0,0,.55);transform:rotate(-.8deg)}
@@SEAL_HOME@@
body>header:not(.top) .kicker{color:var(--gold);font-family:"Cinzel",serif;letter-spacing:.3em}
body>header:not(.top) h1{font-family:"Cinzel",serif;font-weight:700;color:var(--gold);letter-spacing:.05em;font-size:clamp(1.9rem,5.5vw,3.3rem);text-shadow:0 2px 0 #1b0f07}
body>header:not(.top) .lede{color:#e0cba0;font-family:"IM Fell English",Georgia,serif;font-size:1.15rem}
.games{gap:30px 24px;padding-top:6px}
a.game{position:relative;border:0;border-radius:2px 8px 6px 2px;background:@@GR2@@,#dcc391;box-shadow:inset 16px 0 20px -14px rgba(60,30,10,.55),3px 1px 0 #cdb27f,6px 2px 0 #b99c69,0 14px 26px rgba(0,0,0,.45);padding:30px 26px 24px 32px;transform:rotate(-1.2deg)}
a.game:nth-child(2){background:@@RING@@ 88% 78%/150px no-repeat,@@GR2@@,#e6d2a6;transform:rotate(.9deg) translateY(8px)}
a.game:nth-child(3){background:@@GR2@@,#d6ba86;transform:rotate(-.3deg) translateY(-4px)}
@@SEAL_G1@@
@@SEAL_G2@@
@@SEAL_G3@@
a.game:hover{border:0;transform:rotate(0) translateY(-3px)}
.game .tag b{background:#6e1c1a;color:#f5e6c8;border-radius:2px;font-family:"Cinzel",serif}
.game .tag span{font-family:"Cinzel",serif;color:#6b4f30}
.game h2{font-family:"Cinzel",serif;color:#2e1b0c;padding-right:40px}
.game p{font-family:"IM Fell English",Georgia,serif;font-size:1.05rem;color:#4e3820}
.game .stats{border-top:1px solid #6b4f30;border-bottom:1px solid #6b4f30;padding:8px 0}
.game .go{font-family:"Cinzel",serif;color:#7a1f1f}
.how div{position:relative;background:@@GR2@@,#e8d6ae;border:0;padding:14px 16px;box-shadow:0 8px 12px -6px rgba(0,0,0,.5);transform:rotate(.7deg)}
.how div:nth-child(2){transform:rotate(-1.1deg) translateY(6px);background:@@GR2@@,#dcc391}
.how div:nth-child(3){transform:rotate(.3deg) translateY(-3px)}
.how h3{font-family:"Cinzel",serif;color:#2e1b0c}
.how p{color:#4e3820}
body>footer:not(.credits){background:rgba(20,10,4,.55);color:#b99d6e;border-top:0}
body>footer:not(.credits) a{color:var(--gold)}
@media (max-width:640px){main.wrap{margin:30px 10px 24px;padding:26px 14px 30px 22px}main.wrap::before{inset:-8px -8px -10px -6px}
  nav.tabs{margin-bottom:-14px}nav.tabs button{padding:8px 8px 16px}nav.tabs button:hover{padding-bottom:16px}nav.tabs button[aria-current="true"]{padding-bottom:24px}
  html::before{width:220px;height:160px}html::after{display:none}body>header:not(.top) .wrap{margin:0 12px;width:auto;padding:24px 20px 30px}body>header:not(.top) .wrap::after{width:54px;height:54px;right:-6px;bottom:-26px}}
''',
        WOOD=url(wood('#2c180b', '#6a4426', 170)), LOOSE=paper('#e3cf9f', gr2), RINGD=url(stain_ring('#1a0c04', .5, 200)),
        GR=gr, GR2=gr2, LEATHER=leather, RIB=ribbon_clip(), RIBS=ribs, CARDS=cards,
        FLOUR=url(flourish('#4a2d17')), BLOT=url(blot()), RING=url(stain_ring('#5a3010', .32)), TORN=torn(5, 5),
        S1=wax('.mcard:nth-of-type(9n+2)::after', 'right:-10px;top:-12px', 44, 14),
        S2=ink('.mcard:nth-of-type(7n+4)::after', '★ GUILD ★', 'right:14px;bottom:10px', rot=-8, shape='round'),
        S3=ink('.mcard:nth-of-type(11n+6)::after', 'RECORDED', 'right:26px;top:14px', rot=7),
        S4=ink('.mcard:nth-of-type(13n+9)::after', "HUNTER'S NOTES", 'right:12px;top:12px', rot=-4, size='.6rem', color='#5a2a12', shape='oval'),
        S5=wax('.mcard:nth-of-type(17n+12)::after', 'left:-12px;bottom:-10px', 38, -20, ('#4a6a3a', '#2c4a22', '#16260e')),
        SEAL_TITLE=wax('.dtitle::after', 'right:18px;top:-6px', 62, -12),
        ST_A=ink('.dbody .box:nth-of-type(2)::after', "HUNTER'S GUILD", 'right:190px;top:-13px', rot=4, size='.66rem'),
        ST_B=ink('.dbody .box:nth-of-type(3)::after', '★ VERIFIED ★', 'right:36px;top:-16px', rot=-9, size='.62rem', color='#5a2a12', shape='round'),
        ST_C=wax('.dbody .box:nth-of-type(5)::after', 'right:-12px;top:-14px', 42, 22, ('#4a6a3a', '#2c4a22', '#16260e')),
        SEAL_HOME=wax('body>header:not(.top) .wrap::after', 'right:-18px;bottom:-22px', 84, 16),
        SEAL_G1=wax('a.game:nth-child(1)::after', 'right:-12px;top:-14px', 58, 12),
        SEAL_G2=wax('a.game:nth-child(2)::after', 'left:-14px;bottom:-12px', 50, -18, ('#4a6a3a', '#2c4a22', '#16260e')),
        SEAL_G3=wax('a.game:nth-child(3)::after', 'right:40px;bottom:-16px', 54, 30),
        EMB=url(emblem_svg('#d9b877', .28)), WORN=url(worn_mask()), SEALMARK=url(emblem_svg('#ffd9c4', .55, 120)))
    return T(css, WORN=url(worn_mask()), SEALMARK=url(emblem_svg('#ffd9c4', .55, 120)))

if __name__ == '__main__':
    make.THEMES.clear()
    make.THEMES.update({'f2': ('Leather Journal (messier)', theme_f2)})
    make.build()
