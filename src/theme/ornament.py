# original line-art tile: concentric rings, arcs and ticks, in the spirit of an engraved guild pattern
import math
def ring(cx,cy,r,w=1.2,dash=None,op=1):
    d=f' stroke-dasharray="{dash}"' if dash else ''
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke-width="{w}"{d} opacity="{op}"/>'
def arc(cx,cy,r,a0,a1,w=1.2):
    x0,y0=cx+r*math.cos(math.radians(a0)),cy+r*math.sin(math.radians(a0));x1,y1=cx+r*math.cos(math.radians(a1)),cy+r*math.sin(math.radians(a1))
    large=1 if (a1-a0)%360>180 else 0
    return f'<path d="M{x0:.1f} {y0:.1f}A{r} {r} 0 {large} 1 {x1:.1f} {y1:.1f}" fill="none" stroke-width="{w}"/>'
def ticks(cx,cy,r1,r2,n,w=1):
    s=''
    for k in range(n):
        a=math.radians(360*k/n);s+=f'<line x1="{cx+r1*math.cos(a):.1f}" y1="{cy+r1*math.sin(a):.1f}" x2="{cx+r2*math.cos(a):.1f}" y2="{cy+r2*math.sin(a):.1f}" stroke-width="{w}"/>'
    return s
def emblem(cx,cy,R):
    s=ring(cx,cy,R,1.6)+ring(cx,cy,R*.86,1)+ticks(cx,cy,R*.86,R*.93,48,.8)+arc(cx,cy,R*.7,200,340,2)+arc(cx,cy,R*.7,20,160,2)+ring(cx,cy,R*.5,1,'4 6')+ring(cx,cy,R*.22,1.4)
    s+=arc(cx,cy,R*1.12,250,290,1.2)+arc(cx,cy,R*1.12,70,110,1.2)
    for a in (45,135,225,315):
        x,y=cx+R*.5*math.cos(math.radians(a)),cy+R*.5*math.sin(math.radians(a));s+=ring(x,y,R*.08,1)
    return s
def tile(color,op):
    W=720
    body=emblem(150,160,120)+emblem(560,520,150)+emblem(600,90,60)+emblem(110,560,70)
    # connecting traces
    body+='<path d="M270 160 H380 a20 20 0 0 1 20 20 V300 a20 20 0 0 0 20 20 H420" fill="none" stroke-width="1.2"/>'
    body+='<path d="M150 280 V380 a16 16 0 0 0 16 16 H300" fill="none" stroke-width="1.2"/><circle cx="300" cy="396" r="4" fill="none" stroke-width="1.2"/>'
    body+='<path d="M410 520 H330 a14 14 0 0 1 -14 -14 V460" fill="none" stroke-width="1.2"/><circle cx="316" cy="456" r="4" fill="none" stroke-width="1.2"/>'
    body+='<path d="M600 150 V250 a18 18 0 0 1 -18 18 H500" fill="none" stroke-width="1.2"/>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{W}" viewBox="0 0 {W} {W}"><g stroke="{color}" opacity="{op}">{body}</g></svg>'
if __name__=='__main__':
    import sys,urllib.parse
    print(urllib.parse.quote(tile(sys.argv[1],sys.argv[2])))
