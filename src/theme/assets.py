# original SVG assets for the theme previews (no game art)
import math, os, urllib.parse, base64, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ornament import tile, emblem

def url(svg):
    return 'url("data:image/svg+xml,' + urllib.parse.quote(svg, safe=' =:/;,') + '")'

def grain(op=.18, freq=.9, size=220):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}">'
            f'<filter id="n"><feTurbulence type="fractalNoise" baseFrequency="{freq}" numOctaves="3" stitchTiles="stitch"/>'
            f'<feColorMatrix values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 {op} 0"/></filter>'
            f'<rect width="100%" height="100%" filter="url(#n)"/></svg>')

def fibers(op=.10):
    # washi fibres: long, thin turbulence streaks
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="320" height="320">'
            '<filter id="f"><feTurbulence type="fractalNoise" baseFrequency=".012 .22" numOctaves="2" seed="7"/>'
            f'<feColorMatrix values="0 0 0 0 .35  0 0 0 0 .28  0 0 0 0 .18  0 0 0 {op*6} -{op*2.4}"/></filter>'
            '<rect width="100%" height="100%" filter="url(#f)"/></svg>')

def ornament(color, op):
    return tile(color, op)

def emblem_svg(color, op, size=520):
    c = size / 2
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" viewBox="0 0 {size} {size}">'
            f'<g stroke="{color}" opacity="{op}" fill="none">{emblem(c, c, size*.38)}</g></svg>')

def seigaiha(fg, bg, op=.35):
    # overlapping wave scales (traditional dyed-fabric pattern), drawn from scratch
    w, h = 80, 40
    arcs = ''
    for (cx, cy) in [(0, 40), (80, 40), (40, 20), (0, 0), (80, 0), (40, 60)]:
        for r in (38, 30, 22, 14):
            arcs += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{bg if r == 38 else "none"}" stroke="{fg}" stroke-width="2.2" opacity="{op}"/>'
    # draw back rows first so scales overlap correctly
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
            f'<rect width="{w}" height="{h}" fill="{bg}"/>{arcs}</svg>')

def enso(color, size=300, op=.85):
    # brush circle: several offset arcs with varied width + rough edge filter
    c = size / 2; R = size * .38
    def arcp(r, a0, a1):
        x0, y0 = c + r*math.cos(math.radians(a0)), c + r*math.sin(math.radians(a0))
        x1, y1 = c + r*math.cos(math.radians(a1)), c + r*math.sin(math.radians(a1))
        return f'M{x0:.1f} {y0:.1f}A{r:.1f} {r:.1f} 0 1 1 {x1:.1f} {y1:.1f}'
    strokes = ''
    for (dr, w, a0, a1, o) in [(0, size*.075, 110, 70, 1), (size*.02, size*.04, 120, 40, .8),
                               (-size*.025, size*.03, 135, 85, .7), (size*.035, size*.012, 150, 20, .5)]:
        strokes += f'<path d="{arcp(R+dr, a0, a1)}" fill="none" stroke="{color}" stroke-width="{w:.1f}" stroke-linecap="round" opacity="{o}"/>'
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" viewBox="0 0 {size} {size}">'
            f'<filter id="r" x="-10%" y="-10%" width="120%" height="120%"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="3"/>'
            f'<feDisplacementMap in="SourceGraphic" scale="{size*.03:.1f}"/></filter>'
            f'<g filter="url(#r)" opacity="{op}">{strokes}</g></svg>')

def brush(color, w=600, h=90, op=1):
    # a single horizontal ink stroke with dry-brush tail
    path = (f'M14 {h*.55:.0f} C{w*.1:.0f} {h*.18:.0f} {w*.35:.0f} {h*.22:.0f} {w*.6:.0f} {h*.2:.0f} '
            f'S{w*.95:.0f} {h*.18:.0f} {w-8} {h*.42:.0f} C{w*.9:.0f} {h*.62:.0f} {w*.7:.0f} {h*.86:.0f} {w*.42:.0f} {h*.8:.0f} '
            f'S{w*.08:.0f} {h*.9:.0f} 14 {h*.55:.0f}Z')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" preserveAspectRatio="none">'
            f'<filter id="b"><feTurbulence type="fractalNoise" baseFrequency=".04 .6" numOctaves="3" seed="11"/>'
            f'<feDisplacementMap in="SourceGraphic" scale="14"/></filter>'
            f'<path d="{path}" fill="{color}" opacity="{op}" filter="url(#b)"/></svg>')

def squiggle(color):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="40" height="8" viewBox="0 0 40 8">'
            f'<path d="M0 5 Q5 0 10 4 T20 4 T30 4 T40 4" fill="none" stroke="{color}" stroke-width="2" stroke-linecap="round"/></svg>')

def circle_scribble(color):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="120" height="44" viewBox="0 0 120 44" preserveAspectRatio="none">'
            f'<path d="M14 8 C40 1 96 2 112 14 C122 26 98 40 58 41 C18 42 2 32 6 20 C9 12 22 7 40 6" fill="none" stroke="{color}" stroke-width="2.4" stroke-linecap="round"/></svg>')

def font_face(family, path, weight):
    b = base64.b64encode(open(path, 'rb').read()).decode()
    return f'@font-face{{font-family:"{family}";font-style:normal;font-weight:{weight};font-display:swap;src:url(data:font/woff2;base64,{b}) format("woff2")}}'

FONT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fonts')
def fonts(*specs):
    out = []
    for fam, pkg, base, ws in specs:
        for w in ws:
            out.append(font_face(fam, os.path.join(FONT_DIR, f'{base}-latin-{w}-normal.woff2'), w))
    return '\n'.join(out)
