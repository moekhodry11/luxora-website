"""Draws the LUXORA logo files as SVG. Run: python3 logo.py <output folder> [font.ttf for the tagline]"""
import sys, os, math
out = sys.argv[1]; os.makedirs(out, exist_ok=True)
a = math.radians(19); cx, cy, r = 931, 565, 88
x1, y1 = cx + r*math.sin(a), cy - r*math.cos(a); x2 = cx - r*math.sin(a)
RING = f'M{x1:.1f},{y1:.1f}A{r},{r} 0 1 1 {x2:.1f},{y1:.1f}'
LET = ('M63,465H106V625H260V664H63Z'
 'M290,465H333V588A37,37 0 0 0 370,625H448A37,37 0 0 0 485,588V465H528V594A70,70 0 0 1 458,664H360A70,70 0 0 1 290,594Z'
 'M752,465H808L610,664H555Z M562,465H617L711.8,561.7L684,589.6Z'
 'M1090,465H1243A63,63 0 0 1 1246,591H1234L1316,664H1260L1148,560H1240A30,30 0 0 0 1240,500H1133V664H1090Z'
 'M1478,462L1620,664H1567L1478,537L1392,664H1340Z')
LEG = 'M688,593.6L715.6,565.6L812,664H757Z'
ROOF = ('M786,52L356,351H467V328L786,114L1055,302L1152,320L1076,264V124H994V205Z')
WIN = 'M733,217h43v43h-43zM795,217h43v43h-43zM733,278h43v43h-43zM795,278h43v43h-43z'
SWO = 'M400,473Q620,330 930,328Q1200,328 1455,447Q1200,353 930,353Q640,353 400,473Z'
GOLD = '<linearGradient id="g" gradientUnits="userSpaceOnUse" x1="356" y1="0" x2="1400" y2="500"><stop offset="0" stop-color="#b98a45"/><stop offset=".3" stop-color="#f3d08a"/><stop offset=".55" stop-color="#cfa25a"/><stop offset=".8" stop-color="#f7dca0"/><stop offset="1" stop-color="#b98a45"/></linearGradient>'
SILV = '<linearGradient id="s" gradientUnits="userSpaceOnUse" x1="0" y1="465" x2="0" y2="664"><stop offset="0" stop-color="#f2f2f4"/><stop offset=".55" stop-color="#bcbec4"/><stop offset="1" stop-color="#dcdde1"/></linearGradient>'
def word(l, g):
    return (f'<path fill="{l}" d="{LET}"/><path fill="{g}" d="{LEG}"/>'
            f'<path fill="none" stroke="{g}" stroke-width="28" d="{RING}"/><path fill="none" stroke="{g}" stroke-width="24" stroke-linecap="round" d="M931,452V550"/>')
def house(g): return f'<path fill="{g}" d="{ROOF}{WIN}{SWO}"/>'
def svg(vb, body, defs=''):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" role="img" aria-label="LUXORA">{"<defs>"+defs+"</defs>" if defs else ""}{body}</svg>\n'
def tag(font, text, size, x0, x1, y, fill):
    from fontTools.ttLib import TTFont
    from fontTools.pens.svgPathPen import SVGPathPen
    from fontTools.pens.transformPen import TransformPen
    f = TTFont(font); gs = f.getGlyphSet(); cm = f.getBestCmap(); k = size/f['head'].unitsPerEm
    w = [gs[cm[ord(c)]].width*k for c in text]; gap = (x1-x0-sum(w))/(len(text)-1); x = x0; d = ''
    for c, wi in zip(text, w):
        p = SVGPathPen(gs, lambda v: f'{v:.1f}'); gs[cm[ord(c)]].draw(TransformPen(p, (k,0,0,-k,x,y))); d += p.getCommands(); x += wi+gap
    return f'<path fill="{fill}" d="{d}"/>'
def w(n, s): open(os.path.join(out, n), 'w').write(s)
G, S = 'url(#g)', 'url(#s)'
w('luxora-wordmark.svg', svg('55 430 1573 246', word(S, G), GOLD+SILV))
w('luxora-wordmark-on-light.svg', svg('55 430 1573 246', word('#16171a', '#9a6c26')))
w('luxora-wordmark-mono.svg', svg('55 430 1573 246', word('#fff', '#fff')))
w('luxora-logo.svg', svg('50 40 1580 640', house(G)+word(S, G), GOLD+SILV))
if len(sys.argv) > 2:
    t = tag(sys.argv[2], 'SMART LIVING', 66, 342, 1338, 773, G) + f'<path fill="{G}" d="M64,743h234v5h-234zM1384,743h232v5h-232z"/>'
    t += tag(sys.argv[2], 'Smarter Home. Better Life', 44, 318, 1362, 857, '#c9cbd0')
    w('luxora-logo-full.svg', svg('40 30 1600 850', house(G)+word(S, G)+t, GOLD+SILV))
# icon: the power O under the roof, on black
k = 104; ix, iy = k*math.sin(a), k*math.cos(a)
w('icon.svg', svg('0 0 512 512', '<rect width="512" height="512" rx="112" fill="#0b0c0e"/>'
  '<path fill="none" stroke="#d9dbdf" stroke-width="30" d="M78,232L256,98L434,232"/>'
  f'<path fill="none" stroke="#f0cd88" stroke-width="36" d="M{256+ix:.1f},{330-iy:.1f}A{k},{k} 0 1 1 {256-ix:.1f},{330-iy:.1f}"/>'
  '<path fill="none" stroke="#f0cd88" stroke-width="32" stroke-linecap="round" d="M256,204V312"/>'))
