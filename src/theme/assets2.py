# more original SVG/CSS assets for the "guild document" themes
import os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from assets import url, grain

def wood(dark='#3a2312', light='#6b4426', plank=150):
    # horizontal planks with stretched-noise grain
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="900" height="{plank*4}">'
            f'<filter id="w" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".003 .07" numOctaves="4" seed="4"/>'
            f'<feColorMatrix values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 -1.0 .8"/></filter>'
            f'<rect width="100%" height="100%" fill="{light}"/>'
            f'<rect width="100%" height="100%" fill="{dark}" filter="url(#w)"/>'
            + ''.join(f'<rect y="{i*plank}" width="100%" height="3" fill="#1a0e06" opacity=".75"/><rect y="{i*plank+3}" width="100%" height="1" fill="#fff" opacity=".07"/>' for i in range(4))
            + ''.join(f'<rect x="{x}" y="{i*plank}" width="2" height="{plank}" fill="#1a0e06" opacity=".6"/>' for i, x in enumerate((210, 640, 380, 820)))
            + '</svg>')

def cork():
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="260" height="260">'
            '<filter id="c"><feTurbulence type="fractalNoise" baseFrequency=".55" numOctaves="2" seed="9"/>'
            '<feColorMatrix values="0 0 0 0 .32  0 0 0 0 .19  0 0 0 0 .08  0 0 0 2.2 -.9"/></filter>'
            '<filter id="d"><feTurbulence type="fractalNoise" baseFrequency=".09" numOctaves="2" seed="2"/>'
            '<feColorMatrix values="0 0 0 0 .95  0 0 0 0 .78  0 0 0 0 .52  0 0 0 1.4 -.55"/></filter>'
            '<rect width="100%" height="100%" fill="#b9864f"/><rect width="100%" height="100%" filter="url(#d)"/>'
            '<rect width="100%" height="100%" filter="url(#c)"/></svg>')

def stain_ring(color='#6b3d12', op=.28, size=180):
    c = size / 2
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}">'
            f'<filter id="s"><feTurbulence type="fractalNoise" baseFrequency=".05" numOctaves="2" seed="5"/><feDisplacementMap in="SourceGraphic" scale="9"/></filter>'
            f'<g filter="url(#s)" fill="none" stroke="{color}" opacity="{op}">'
            f'<circle cx="{c}" cy="{c}" r="{size*.38}" stroke-width="5"/><circle cx="{c+2}" cy="{c-1}" r="{size*.36}" stroke-width="1.5" opacity=".6"/>'
            f'<path d="M{c-size*.3} {c+size*.25} q {size*.2} {size*.12} {size*.5} {-size*.06}" stroke-width="2" opacity=".5"/></g></svg>')

def worn_mask():
    # white = keep ink; speckled holes make stamps look worn
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="160" height="160">'
            '<filter id="m"><feTurbulence type="fractalNoise" baseFrequency=".75" numOctaves="2" seed="13"/>'
            '<feColorMatrix values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 -3.2 2.6"/></filter>'
            '<rect width="100%" height="100%" filter="url(#m)"/></svg>')

def paperclip(color='#8a8f96'):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="24" height="64" viewBox="0 0 24 64">'
            f'<path d="M16 22 V50 a6 6 0 0 1 -12 0 V12 a8 8 0 0 1 16 0 V46 a3 3 0 0 1 -6 0 V20" fill="none" stroke="{color}" stroke-width="2.6" stroke-linecap="round"/>'
            f'<path d="M16 22 V50 a6 6 0 0 1 -12 0 V12 a8 8 0 0 1 16 0 V46" fill="none" stroke="#fff" stroke-width=".8" opacity=".6" transform="translate(-.8 -.6)"/></svg>')

def flourish(color='#6b4a26'):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="180" height="16" viewBox="0 0 180 16">'
            f'<g fill="none" stroke="{color}" stroke-width="1.3" stroke-linecap="round">'
            f'<path d="M2 8 H70 M110 8 H178"/><path d="M70 8 c6 -8 14 -8 20 0 c6 8 14 8 20 0"/><path d="M78 8 c4 4 8 4 12 0 c4 -4 8 -4 12 0"/>'
            f'<circle cx="90" cy="8" r="2" fill="{color}"/></g></svg>')

def torn(seed=1, depth=4, n=34):
    # clip-path polygon with ragged top and bottom edges
    r = random.Random(seed)
    top = [f'{i*100/n:.1f}% {r.uniform(0, depth*.5):.1f}px' for i in range(n + 1)]
    bot = [f'{100 - i*100/n:.1f}% calc(100% - {r.uniform(0, depth):.1f}px)' for i in range(n + 1)]
    return 'polygon(' + ','.join(top + bot) + ')'

def ribbon_clip():
    return 'polygon(0 0,100% 0,100% 100%,50% calc(100% - 9px),0 100%)'

def folder_tab_clip():
    return 'polygon(10px 0,calc(100% - 10px) 0,100% 100%,0 100%)'

def blot(color='#2a160a'):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="120" height="90" viewBox="0 0 120 90">'
            f'<filter id="b"><feTurbulence type="fractalNoise" baseFrequency=".06" numOctaves="2" seed="21"/><feDisplacementMap in="SourceGraphic" scale="16"/></filter>'
            f'<g fill="{color}" filter="url(#b)" opacity=".8"><ellipse cx="52" cy="46" rx="26" ry="20"/><circle cx="88" cy="30" r="6"/><circle cx="96" cy="58" r="4"/><circle cx="20" cy="66" r="3.5"/><circle cx="74" cy="72" r="2.5"/></g></svg>')

def stone(W=960, seed=7):
    # guild hall wall: irregular stone blocks with mortar, drawn from scratch
    r = random.Random(seed)
    cols = ['#5b4b3d', '#4f4135', '#635345', '#564739', '#4a3d32', '#5f4f40']
    rows, y, out = [], 0, []
    while y < 520:
        h = r.choice([78, 86, 92, 70])
        x = -r.randint(0, 80)
        while x < W:
            w = r.randint(110, 230)
            x2 = min(x + w, W) if W - (x + w) < 60 else x + w
            out.append(f'<rect x="{x+2}" y="{y+2}" width="{x2-x-4}" height="{h-4}" rx="5" fill="{r.choice(cols)}"/>'
                       f'<rect x="{x+3}" y="{y+3}" width="{x2-x-6}" height="2" fill="#fff" opacity=".06"/>'
                       f'<rect x="{x+3}" y="{y+h-5}" width="{x2-x-6}" height="2" fill="#000" opacity=".25"/>')
            x = x2
        y += h
    H = y
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}">'
            f'<filter id="n"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="3"/><feColorMatrix values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 .5 -.05"/></filter>'
            f'<filter id="m"><feTurbulence type="fractalNoise" baseFrequency=".05" numOctaves="3" seed="8"/><feColorMatrix values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 .9 -.35"/></filter>'
            f'<rect width="100%" height="100%" fill="#241a14"/>{"".join(out)}'
            f'<rect width="100%" height="100%" filter="url(#m)"/><rect width="100%" height="100%" filter="url(#n)"/></svg>')

def crumple(seed=3):
    # creases from a lit noise surface: shaded parts become dark, lit parts vanish
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="320" height="320">'
            f'<filter id="c" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".022" numOctaves="4" seed="{seed}" result="t"/>'
            '<feDiffuseLighting in="t" surfaceScale="4" lighting-color="#fff"><feDistantLight azimuth="235" elevation="50"/></feDiffuseLighting>'
            '<feColorMatrix values="0 0 0 0 .24  0 0 0 0 .14  0 0 0 0 .05  -1.3 0 0 0 1.05"/></filter>'
            '<rect width="100%" height="100%" filter="url(#c)"/></svg>')

def faint_stamp(text, rot=10, color='#b3261e', w=150, h=64, op=.32, shape='rect'):
    # a pale stamp drawn in SVG (generic serif), for sitting under a stronger one
    rx = {'rect': 3, 'round': h / 2 - 8}[shape]
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
            f'<filter id="w"><feTurbulence type="fractalNoise" baseFrequency=".8" numOctaves="2" seed="5" result="t"/>'
            f'<feColorMatrix in="t" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 -3 2.4" result="m"/><feComposite in="SourceGraphic" in2="m" operator="in"/></filter>'
            f'<g transform="rotate({rot} {w/2} {h/2})" filter="url(#w)" opacity="{op}" fill="none" stroke="{color}">'
            f'<rect x="{w*.12:.0f}" y="{h*.18:.0f}" width="{w*.76:.0f}" height="{h*.64:.0f}" rx="{rx:.0f}" stroke-width="2.4"/>'
            f'<text x="{w/2}" y="{h/2+6:.0f}" text-anchor="middle" font-family="Georgia,\'Times New Roman\',serif" font-weight="700" font-size="17" letter-spacing="3" fill="{color}" stroke="none">{text}</text></g></svg>')

def torn_cut(seed=1, depth=4, n=34, corner='bl', size=30):
    # ragged top/bottom edges plus one corner folded away
    r = random.Random(seed)
    top = [(i*100/n, r.uniform(0, depth*.5)) for i in range(n + 1)]
    bot = [(100 - i*100/n, r.uniform(0, depth)) for i in range(n + 1)]
    pts = []
    for i, (x, y) in enumerate(top):
        if corner == 'tl' and i == 0:
            pts += [f'0% {size}px', f'{size}px 0px']; continue
        if corner == 'tr' and i == n:
            pts += [f'calc(100% - {size}px) 0px', f'100% {size}px']; continue
        pts.append(f'{x:.1f}% {y:.1f}px')
    for i, (x, y) in enumerate(bot):
        if corner == 'br' and i == 0:
            pts += [f'100% calc(100% - {size}px)', f'calc(100% - {size}px) 100%']; continue
        if corner == 'bl' and i == n:
            pts += [f'{size}px 100%', f'0% calc(100% - {size}px)']; continue
        pts.append(f'{x:.1f}% calc(100% - {y:.1f}px)')
    return 'polygon(' + ','.join(pts) + ')'

def flap(corner, size=30, back='#f4e7c8', shade='#c9a86e'):
    ang = {'bl': 45, 'br': 315, 'tl': 135, 'tr': 225}[corner]
    pos = {'bl': 'left bottom', 'br': 'right bottom', 'tl': 'left top', 'tr': 'right top'}[corner]
    return (f'linear-gradient({ang}deg,transparent 50%,rgba(50,25,8,.45) 50%,{back} 55%,{shade} 100%) {pos}/{size}px {size}px no-repeat')

def ring_v(seed, kind='full', color='#6b3d12', op=.3, size=180):
    # coffee marks of different shapes: full ring, broken ring, double ring, ring with a drip
    r = random.Random(seed); c = size / 2; R = size * r.uniform(.32, .4)
    a0 = r.uniform(0, 360)
    def arc(rr, a, b, w, o=1):
        import math
        x0, y0 = c + rr*math.cos(math.radians(a)), c + rr*math.sin(math.radians(a))
        x1, y1 = c + rr*math.cos(math.radians(b)), c + rr*math.sin(math.radians(b))
        large = 1 if (b - a) % 360 > 180 else 0
        return f'<path d="M{x0:.1f} {y0:.1f}A{rr:.1f} {rr:.1f} 0 {large} 1 {x1:.1f} {y1:.1f}" stroke-width="{w}" opacity="{o}"/>'
    if kind == 'full':
        body = f'<circle cx="{c}" cy="{c}" r="{R:.1f}" stroke-width="{r.uniform(3,6):.1f}"/>' + arc(R - 3, a0, a0 + 200, 1.4, .6)
    elif kind == 'broken':
        body = arc(R, a0, a0 + r.uniform(200, 290), r.uniform(3, 6)) + arc(R + 2, a0 + 300, a0 + 330, 2, .7)
    elif kind == 'double':
        d = r.uniform(18, 34)
        body = f'<circle cx="{c}" cy="{c}" r="{R:.1f}" stroke-width="4"/>' + f'<circle cx="{c+d:.1f}" cy="{c-d*.6:.1f}" r="{R*.92:.1f}" stroke-width="2.5" opacity=".6"/>'
    else:  # drip
        body = f'<circle cx="{c}" cy="{c}" r="{R:.1f}" stroke-width="5"/>' + f'<path d="M{c+R*.7:.1f} {c+R*.7:.1f} q 8 14 4 30" stroke-width="3" opacity=".7"/>' + f'<circle cx="{c+R*.75:.1f}" cy="{c+R*1.15:.1f}" r="3" fill="{color}" opacity=".7"/>'
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}">'
            f'<filter id="s"><feTurbulence type="fractalNoise" baseFrequency=".05" numOctaves="2" seed="{seed}"/><feDisplacementMap in="SourceGraphic" scale="{r.uniform(6,12):.0f}"/></filter>'
            f'<g filter="url(#s)" fill="none" stroke="{color}" opacity="{op}">{body}</g></svg>')

def blot_v(seed, color='#2a160a'):
    r = random.Random(seed)
    drops = ''.join(f'<circle cx="{r.uniform(5,115):.0f}" cy="{r.uniform(5,85):.0f}" r="{r.uniform(1.5,6):.1f}"/>' for _ in range(r.randint(3, 7)))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="120" height="90" viewBox="0 0 120 90">'
            f'<filter id="b"><feTurbulence type="fractalNoise" baseFrequency=".06" numOctaves="2" seed="{seed}"/><feDisplacementMap in="SourceGraphic" scale="{r.uniform(10,20):.0f}"/></filter>'
            f'<g fill="{color}" filter="url(#b)" opacity="{r.uniform(.55,.85):.2f}"><ellipse cx="{r.uniform(40,70):.0f}" cy="{r.uniform(35,55):.0f}" rx="{r.uniform(12,28):.0f}" ry="{r.uniform(8,20):.0f}"/>{drops}</g></svg>')

def cork2():
    # granular cork: warm base, soft mottling, packed granules light and dark, tiny dark crevices
    def layer(fid, freq, seed, rgb, a, b, octv=2):
        r, g, bl = rgb
        return (f'<filter id="{fid}" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="{freq}" numOctaves="{octv}" seed="{seed}"/>'
                f'<feColorMatrix values="0 0 0 0 {r}  0 0 0 0 {g}  0 0 0 0 {bl}  0 0 0 {a} {b}"/></filter>')
    f = (layer('m', .008, 4, (.36, .2, .08), 1.6, -.6, 3) +
         layer('o1', .16, 7, (.80, .50, .24), 6, -3.4) +
         layer('d1', .19, 11, (.38, .21, .08), 7, -4.0) +
         layer('l1', .22, 23, (.86, .66, .40), 7, -4.6) +
         layer('d2', .5, 31, (.30, .16, .06), 6, -3.9, 1) +
         layer('c', 1.1, 41, (.16, .08, .03), 6, -4.1, 1))
    rects = ''.join(f'<rect width="100%" height="100%" filter="url(#{k})"/>' for k in ('m', 'o1', 'd1', 'l1', 'd2', 'c'))
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="460" height="460">{f}<rect width="100%" height="100%" fill="#a8743f"/>{rects}</svg>'


def crumple_corner(seed=3, corner='br', size=130):
    # only the tip is crumpled: lit creases masked to fade out from one corner
    cx = size if corner[1] == 'r' else 0; cy = size if corner[0] == 'b' else 0
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}">'
            f'<defs><radialGradient id="g" cx="{cx}" cy="{cy}" r="{size*.95:.0f}" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#fff"/><stop offset=".55" stop-color="#fff" stop-opacity=".7"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>'
            f'<mask id="k"><rect width="100%" height="100%" fill="url(#g)"/></mask></defs>'
            f'<filter id="c" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".05" numOctaves="4" seed="{seed}" result="t"/>'
            '<feDiffuseLighting in="t" surfaceScale="5" lighting-color="#fff"><feDistantLight azimuth="225" elevation="45"/></feDiffuseLighting>'
            '<feColorMatrix values="0 0 0 0 .22  0 0 0 0 .12  0 0 0 0 .04  -1.5 0 0 0 1.2"/></filter>'
            f'<g mask="url(#k)"><rect width="100%" height="100%" filter="url(#c)"/></g></svg>')

def water_stain(seed=1):
    r = random.Random(seed)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="200" height="160">'
            f'<filter id="w"><feTurbulence type="fractalNoise" baseFrequency=".025" numOctaves="3" seed="{seed}"/><feDisplacementMap in="SourceGraphic" scale="34"/></filter>'
            f'<g filter="url(#w)"><ellipse cx="100" cy="80" rx="{r.uniform(55,80):.0f}" ry="{r.uniform(40,60):.0f}" fill="#8a5a24" fill-opacity=".09" stroke="#6b3d12" stroke-opacity=".28" stroke-width="2.5"/></g></svg>')

def foxing(seed=1):
    r = random.Random(seed)
    dots = ''.join(f'<circle cx="{r.uniform(4,156):.0f}" cy="{r.uniform(4,96):.0f}" r="{r.uniform(.8,3.2):.1f}" opacity="{r.uniform(.25,.6):.2f}"/>' for _ in range(r.randint(9, 18)))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="160" height="100"><filter id="b"><feGaussianBlur stdDeviation=".6"/></filter>'
            f'<g fill="#7a4a1c" filter="url(#b)">{dots}</g></svg>')

def fingerprint(seed=1, color='#3a2210'):
    r = random.Random(seed); out = ''
    for k in range(9):
        rx, ry = 6 + k * 3.6, 9 + k * 4.4
        a = r.uniform(0, 40)
        out += f'<ellipse cx="40" cy="48" rx="{rx:.1f}" ry="{ry:.1f}" stroke-dasharray="{r.uniform(8,30):.0f} {r.uniform(2,6):.0f}" stroke-dashoffset="{a:.0f}"/>'
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="80" height="96"><filter id="f"><feTurbulence type="fractalNoise" baseFrequency=".2" seed="{seed}"/><feDisplacementMap in="SourceGraphic" scale="3"/></filter>'
            f'<g fill="none" stroke="{color}" stroke-width="1.6" opacity=".22" filter="url(#f)" transform="rotate({r.uniform(-30,30):.0f} 40 48)">{out}</g></svg>')

def pinholes(seed=1):
    r = random.Random(seed)
    holes = ''.join(f'<g transform="translate({r.uniform(6,74):.0f} {r.uniform(4,16):.0f})"><circle r="2.6" fill="#f6e9c8" opacity=".7"/><circle r="1.5" fill="#2a1508" opacity=".7"/></g>' for _ in range(r.randint(2, 3)))
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="80" height="20">{holes}</svg>'

def tape_scrap(seed=1):
    r = random.Random(seed); rot = r.uniform(-35, 35)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="90" height="60" viewBox="0 0 90 60">'
            f'<g transform="rotate({rot:.0f} 45 30)"><path d="M12 22 L70 18 L74 24 L71 30 L76 36 L16 41 L13 35 L17 30 Z" fill="#e9dcb4" fill-opacity=".75" stroke="#b9a678" stroke-opacity=".4"/></g></svg>')

def ink_tick(seed=1, color='#7a1f1f'):
    r = random.Random(seed)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="60" height="50" viewBox="0 0 60 50"><path d="M8 26 C14 30 18 36 22 42 C30 26 40 14 54 6" fill="none" stroke="{color}" stroke-width="3.4" stroke-linecap="round" opacity="{r.uniform(.55,.75):.2f}" transform="rotate({r.uniform(-12,12):.0f} 30 25)"/></svg>')

def torn_notch(seed, depth=4, n=34, edge='bottom', at=60, width=10, bite=10):
    # ragged edges plus one bigger bite torn out of the top or bottom edge
    r = random.Random(seed)
    def dep(x):
        d = abs(x - at)
        return bite * max(0, 1 - d / (width / 2)) if d < width / 2 else 0
    top = [f'{i*100/n:.1f}% {r.uniform(0, depth*.5) + (dep(i*100/n) if edge=="top" else 0):.1f}px' for i in range(n + 1)]
    bot = [f'{100 - i*100/n:.1f}% calc(100% - {r.uniform(0, depth) + (dep(100 - i*100/n) if edge=="bottom" else 0):.1f}px)' for i in range(n + 1)]
    return 'polygon(' + ','.join(top + bot) + ')'

# ── original "quest stamp" designs: angular carved letters and geometric frames ──
GLYPH = {
    'O': 'M1 2 L2 1 H6 L7 2 V10 L6 11 H2 L1 10 Z',
    'Q': 'M1 2 L2 1 H6 L7 2 V10 L6 11 H2 L1 10 Z M5 9 L8 12.5',
    'U': 'M1 1 V10 L2 11 H6 L7 10 V1',
    'E': 'M7 1 H1 V11 H7 M1 6 H5.5',
    'S': 'M7 1 H2 L1 2 V5 L2 6 H6 L7 7 V10 L6 11 H1',
    'T': 'M0 1 H8 M4 1 V11.5',
    'C': 'M7 1 H2 L1 2 V10 L2 11 H7',
    'M': 'M1 11.5 V1 L4 6.5 L7 1 V11.5',
    'P': 'M1 11.5 V1 H6 L7 2 V5 L6 6 H1',
    'L': 'M1 1 V11 H7',
    'R': 'M1 11.5 V1 H6 L7 2 V5 L6 6 H1 M4 6 L7 11.5',
    'A': 'M1 11.5 V3 L3 1 H5 L7 3 V11.5 M1 7 H7',
    'D': 'M1 1 H5 L7 3 V9 L5 11 H1 Z',
    'I': 'M2 1 H6 M4 1 V11 M2 11 H6',
    'F': 'M7 1 H1 V11.5 M1 6 H5.5',
    '!': 'M4 1 V8 M4 10 V11.5',
}
def carve(text, x, y, h, rnd, spacing=1.25):
    s = h / 12.0; w = 8 * s; out = []; cx = x - (len(text) * w * spacing - (spacing - 1) * w) / 2
    for ch in text:
        if ch == ' ':
            cx += w * spacing; continue
        rot = rnd.uniform(-5, 5); dy = rnd.uniform(-1.2, 1.2)
        out.append(f'<path d="{GLYPH[ch]}" transform="translate({cx:.1f} {y+dy:.1f}) scale({s:.2f}) rotate({rot:.1f} 4 6)" fill="none" stroke-width="2.7" stroke-linejoin="miter" stroke-linecap="square"/>')
        cx += w * spacing
    return ''.join(out)

def _tri_row(x0, x1, y, size, up=True, gap=2):
    out, x = [], x0
    while x + size <= x1:
        tip = y - size if up else y + size
        out.append(f'M{x:.1f} {y:.1f} L{x+size/2:.1f} {tip:.1f} L{x+size:.1f} {y:.1f} Z')
        x += size + gap
    return ' '.join(out)

def _key(x, y, s, flip=1):
    # small meander block
    return (f'M{x} {y} h{3*s*flip} v{3*s} h{-2*s*flip} v{-2*s} h{s*flip} ')

def quest_stamp(kind='cartouche', line1='QUEST', line2='COMPLETE', seed=1, color='#c0261b'):
    r = random.Random(seed)
    W, H = 240, 140
    g = []
    if kind == 'cartouche':
        g.append(f'<path d="M30 22 L210 22 L222 34 L222 106 L210 118 L30 118 L18 106 L18 34 Z" stroke-width="5" fill="none"/>')
        g.append(f'<path d="M36 32 H204 V108 H36 Z" stroke-width="1.6" fill="none"/>')
        g.append(f'<path d="{_tri_row(50, 190, 20, 9)} {_tri_row(50, 190, 120, 9, up=False)}" stroke="none"/>')
        for sx in (1, -1):
            x = 10 if sx == 1 else 230
            g.append(f'<path d="M{x} 40 L{x+12*sx} 52 L{x} 64 L{x+12*sx} 76 L{x} 88 L{x+12*sx} 100" stroke-width="4" fill="none"/>')
            g.append(f'<path d="M{x-4*sx} 70 L{x-10*sx} 62 L{x-10*sx} 78 Z" stroke="none"/>')
    elif kind == 'plain':
        g.append('<path d="M22 24 H218 V116 H22 Z" stroke-width="6" fill="none"/><path d="M32 34 H208 V106 H32 Z" stroke-width="2" fill="none"/>')
    elif kind == 'ring':
        g.append('<ellipse cx="120" cy="70" rx="98" ry="52" stroke-width="6" fill="none"/><ellipse cx="120" cy="70" rx="86" ry="42" stroke-width="1.8" fill="none"/>')
        import math
        n = 26
        for k in range(n):
            a = 2 * math.pi * k / n
            if abs(math.sin(a)) < .25: continue
            x1, y1 = 120 + 100 * math.cos(a), 70 + 54 * math.sin(a)
            x2, y2 = 120 + 114 * math.cos(a), 70 + 64 * math.sin(a)
            nx, ny = -math.sin(a) * 4, math.cos(a) * 2.5
            g.append(f'<path d="M{x1+nx:.1f} {y1+ny:.1f} L{x2:.1f} {y2:.1f} L{x1-nx:.1f} {y1-ny:.1f} Z" stroke="none"/>')
        g.append('<path d="M120 112 L130 124 L120 136 L110 124 Z M120 4 L128 14 L112 14 Z" stroke="none"/>')
        g.append('<path d="M16 70 L4 62 L4 78 Z M224 70 L236 62 L236 78 Z" stroke="none"/>')
    elif kind == 'wings':
        g.append('<path d="M66 28 H174 L186 40 V100 L174 112 H66 L54 100 V40 Z" stroke-width="5" fill="none"/>')
        for sx in (1, -1):
            for k in range(4):
                x0 = 120 - sx * (70 + k * 13); y0 = 36 + k * 9
                x1 = x0 - sx * 22; 
                g.append(f'<path d="M{x0} {y0} L{x1} {y0-10+k*2} L{x1-sx*3} {y0+6} L{x0} {y0+14} Z" stroke="none"/>')
        g.append(f'<path d="{_tri_row(96, 146, 26, 10)}" stroke="none"/><path d="M110 112 L120 128 L130 112 Z" stroke="none"/>')
    elif kind == 'cross':
        for (a, b) in [((14, 8), (226, 132)), ((226, 8), (14, 132))]:
            g.append(f'<path d="M{a[0]} {a[1]} L{b[0]} {b[1]}" stroke-width="16" stroke-linecap="butt" opacity=".9"/>')
        g.append('<path d="M60 40 H180 V100 H60 Z" fill="#fff" stroke="none"/>')
        g.append('<path d="M60 40 H180 V100 H60 Z" stroke-width="3" fill="none"/>')
        for (x, y) in [(6, 2), (234, 2), (6, 138), (234, 138)]:
            g.append(f'<path d="M{x} {y} l{8 if x<100 else -8} {12 if y<100 else -12} l{-14 if x<100 else 14} {2} Z" stroke="none"/>')
    l1h, l2h = (26, 20) if line2 else (30, 0)
    if kind == 'cross':
        txt = carve(line1, 120, 46, 20, r) + (carve(line2, 120, 70, 18, r, 1.18) if line2 else '')
    else:
        txt = carve(line1, 120, 38, l1h, r) + (carve(line2, 120, 70, l2h, r, 1.15 if len(line2) > 6 else 1.3) if line2 else '')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
            f'<defs><filter id="e"><feTurbulence type="fractalNoise" baseFrequency=".28" numOctaves="3" seed="{seed}" result="t"/>'
            f'<feColorMatrix in="t" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 -2.8 2.3" result="m"/>'
            f'<feComposite in="SourceGraphic" in2="m" operator="in"/></filter></defs>'
            f'<g filter="url(#e)" fill="{color}" stroke="{color}">{"".join(g)}<g fill="none">{txt}</g></g></svg>')

def rune_rosette(seed=1, color='#c0261b'):
    # geometric rosette: kite petals and small triangles around a diamond (original design)
    import math
    r = random.Random(seed); g = []
    for k in range(8):
        a = math.radians(k * 45 + 22.5)
        L = 46 if k % 2 == 0 else 34
        tip = (60 + L * math.cos(a), 60 + L * math.sin(a))
        l = (60 + 14 * math.cos(a - .5), 60 + 14 * math.sin(a - .5)); rr = (60 + 14 * math.cos(a + .5), 60 + 14 * math.sin(a + .5))
        g.append(f'<path d="M60 60 L{l[0]:.1f} {l[1]:.1f} L{tip[0]:.1f} {tip[1]:.1f} L{rr[0]:.1f} {rr[1]:.1f} Z"/>')
        if k % 2 == 0:
            b = math.radians(k * 45 + 22.5 + 22.5)
            p = (60 + 40 * math.cos(b), 60 + 40 * math.sin(b))
            g.append(f'<path d="M{p[0]-4:.1f} {p[1]-4:.1f} l8 0 l-4 -7 Z" transform="rotate({k*45} {p[0]:.1f} {p[1]:.1f})"/>')
    g.append('<path d="M60 50 L68 60 L60 70 L52 60 Z" fill="#fff"/>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="120" height="120" viewBox="0 0 120 120">'
            f'<filter id="e"><feTurbulence type="fractalNoise" baseFrequency=".28" numOctaves="3" seed="{seed}" result="t"/>'
            f'<feColorMatrix in="t" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 -2.8 2.3" result="m"/><feComposite in="SourceGraphic" in2="m" operator="in"/></filter>'
            f'<g filter="url(#e)" fill="{color}" transform="rotate({r.uniform(0,45):.0f} 60 60)">{"".join(g)}</g></svg>')

# ── second take: solid, bold quest stamps in the tribal-geometric style (original drawings) ──
def _spiral(x, y, s, d=1, up=1):
    # square spiral drawn as a thick polyline, d = 1 opens right, -1 opens left
    pts = [(0, 0), (4, 0), (4, 4), (1, 4), (1, 2), (2.6, 2)]
    return 'M' + ' L'.join(f'{x + px * s * d:.1f} {y + py * s * up:.1f}' for px, py in pts)

def _teeth(x0, x1, y, h, step, up=True):
    out, x = [], x0
    while x + step <= x1 + .1:
        out.append(f'M{x:.1f} {y:.1f} L{x+step/2:.1f} {y-h if up else y+h:.1f} L{x+step:.1f} {y:.1f} Z')
        x += step
    return ' '.join(out)

def _bold_text(text, cx, y, h, rnd, spacing=1.18, sw=3.3):
    s = h / 12.0; w = 8 * s; out = []; x = cx - (len(text) * w * spacing - (spacing - 1) * w) / 2
    for ch in text:
        if ch != ' ':
            out.append(f'<path d="{GLYPH[ch]}" transform="translate({x:.1f} {y + rnd.uniform(-.8, .8):.1f}) scale({s:.2f}) rotate({rnd.uniform(-3, 3):.1f} 4 6)" '
                       f'fill="none" stroke-width="{sw}" stroke-linejoin="miter" stroke-miterlimit="8" stroke-linecap="square"/>')
        x += w * spacing
    return ''.join(out)

def mh_stamp(kind='band', line1='QUEST', line2='COMPLETE', seed=1, color='#c4211a'):
    r = random.Random(seed); W, H = 260, 160; g = []; fill = []
    if kind == 'band':
        # thick octagonal band, spirals at both ends, teeth above and below, diamond under
        fill.append('M40 30 H220 L236 46 V114 L220 130 H40 L24 114 V46 Z M48 42 H212 L222 52 V108 L212 118 H48 L38 108 V52 Z')
        fill.append(_teeth(60, 200, 28, 11, 10) + ' ' + _teeth(60, 200, 132, 11, 10, up=False))
        fill.append('M130 132 L142 146 L130 158 L118 146 Z M100 16 L108 6 L116 16 Z M144 16 L152 6 L160 16 Z')
        g.append(f'<path d="{_spiral(8, 58, 9, 1)}" fill="none" stroke-width="6"/><path d="{_spiral(252, 58, 9, -1)}" fill="none" stroke-width="6"/>')
        g.append(f'<path d="{_spiral(8, 102, 9, 1, -1)}" fill="none" stroke-width="6"/><path d="{_spiral(252, 102, 9, -1, -1)}" fill="none" stroke-width="6"/>')
    elif kind == 'hooks':
        # frame whose top corners curl into hooks, a crest of spikes on top, chevrons below
        fill.append('M34 44 H226 V124 H34 Z M44 54 H216 V114 H44 Z')
        g.append('<path d="M34 50 C34 22 6 22 8 42 C10 56 24 52 22 44" fill="none" stroke-width="9" stroke-linecap="square"/>')
        g.append('<path d="M226 50 C226 22 254 22 252 42 C250 56 236 52 238 44" fill="none" stroke-width="9" stroke-linecap="square"/>')
        fill.append('M112 44 L120 18 L128 44 Z M128 44 L140 26 L142 44 Z M118 44 L100 26 L98 44 Z')
        fill.append('M96 128 L110 138 L124 128 L130 134 L136 128 L150 138 L164 128 L164 136 L130 156 L96 136 Z')
        fill.append(_teeth(48, 92, 128, 8, 11, up=False) + ' ' + _teeth(168, 212, 128, 8, 11, up=False))
    elif kind == 'ring':
        # thick oval band with square cut-outs, teeth all round, arrow tips at the sides
        import math
        fill.append('M130 26 A104 56 0 1 0 130.1 26 Z M130 40 A88 42 0 1 1 129.9 40 Z')
        for k in range(28):
            a = 2 * math.pi * k / 28
            if abs(math.cos(a)) > .93: continue
            x1, y1 = 130 + 104 * math.cos(a), 82 + 56 * math.sin(a)
            x2, y2 = 130 + 116 * math.cos(a), 82 + 66 * math.sin(a)
            nx, ny = -math.sin(a) * 5, math.cos(a) * 3
            fill.append(f'M{x1+nx:.1f} {y1+ny:.1f} L{x2:.1f} {y2:.1f} L{x1-nx:.1f} {y1-ny:.1f} Z')
        fill.append('M12 82 L28 70 L28 94 Z M248 82 L232 70 L232 94 Z')
        holes = ''.join(f'<rect x="{130 + 96*math.cos(a) - 3:.1f}" y="{82 + 49*math.sin(a) - 3:.1f}" width="6" height="6" fill="#fff" transform="rotate({math.degrees(a):.0f} {130 + 96*math.cos(a):.1f} {82 + 49*math.sin(a):.1f})"/>'
                        for a in [2 * math.pi * k / 16 for k in range(16)])
        g.append(f'<mask id="h{seed}"><rect width="100%" height="100%" fill="#fff"/>{holes.replace("#fff", "#000")}</mask>')
    elif kind == 'bars':
        # simplest: heavy bars above and below with fringe and square end caps
        fill.append('M30 30 H230 V42 H30 Z M30 122 H230 V134 H30 Z')
        fill.append(_teeth(44, 216, 30, 9, 12) + ' ' + _teeth(44, 216, 134, 9, 12, up=False))
        fill.append('M14 22 H34 V50 H14 Z M226 22 H246 V50 H226 Z M14 114 H34 V142 H14 Z M226 114 H246 V142 H226 Z')
        fill.append('M20 28 H28 V44 H20 Z M232 28 H240 V44 H232 Z M20 120 H28 V136 H20 Z M232 120 H240 V136 H232 Z'.replace('M', 'M').replace(' Z', ' Z'))
        fill.append('M122 42 L130 54 L138 42 Z M122 122 L130 110 L138 122 Z')
    txt = _bold_text(line1, 130, 46 if kind != 'ring' else 50, 30, r) + (_bold_text(line2, 130, 82 if kind != 'ring' else 84, 24 if len(line2) > 5 else 28, r, 1.12 if len(line2) > 6 else 1.25) if line2 else '')
    ring_mask = f' mask="url(#h{seed})"' if kind == 'ring' else ''
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
            f'<defs><filter id="e"><feTurbulence type="fractalNoise" baseFrequency=".22" numOctaves="3" seed="{seed}" result="t"/>'
            f'<feColorMatrix in="t" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 -2.2 2.05" result="m"/>'
            f'<feComposite in="SourceGraphic" in2="m" operator="in"/></filter>{"".join(x for x in g if x.startswith("<mask"))}</defs>'
            f'<g filter="url(#e)" fill="{color}" stroke="{color}">'
            f'<path d="{" ".join(fill)}" fill-rule="evenodd" stroke="none"{ring_mask}/>{"".join(x for x in g if not x.startswith("<mask"))}'
            f'<g fill="none">{txt}</g></g></svg>')
