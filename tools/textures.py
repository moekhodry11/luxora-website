"""PNG marks used on the 3D products. python3 textures.py <folder> <Roboto .ttf or .woff2>"""
import sys, io, os, math
from PIL import Image, ImageDraw, ImageFont
from fontTools.ttLib import TTFont
import cairosvg
out, font = sys.argv[1:3]; os.makedirs(out, exist_ok=True)
f = TTFont(font); f.flavor = None
from fontTools.varLib.instancer import instantiateVariableFont
f = instantiateVariableFont(f, {'wght': 400, 'wdth': 100}); p = os.path.join(out, 'r.ttf'); f.save(p); F = ImageFont.truetype(p, 130)
pad = Image.new('RGBA', (900, 1200), (255, 255, 255, 0)); d = ImageDraw.Draw(pad)
for i, c in enumerate('123456789*0#'): d.text((150+300*(i % 3), 150+300*(i//3)), c, font=F, fill=(255, 255, 255, 255), anchor='mm')
pad.save(os.path.join(out, 'pad.png'))
R = Image.new('RGBA', (1400, 1400), (255, 255, 255, 0)); d = ImageDraw.Draw(R)
for i, c in enumerate('1234567890'):
    a = math.radians(-90+36*i); d.text((700+540*math.cos(a), 700+540*math.sin(a)), c, font=F, fill=(255, 255, 255, 255), anchor='mm')
R.save(os.path.join(out, 'dial.png'))
here = os.path.dirname(os.path.abspath(__file__)); L = os.path.join(here, '..', 'assets', 'logo')
cairosvg.svg2png(url=os.path.join(L, 'luxora-wordmark-mono.svg'), write_to=os.path.join(out, 'word.png'), output_width=1600)
fp = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" fill="none" stroke="#fff" stroke-width="3.4" stroke-linecap="round">'
for r, a, b in ((7, 74, 66), (17, 78, 80), (27, 74, 82), (37, 64, 72)): fp += f'<path d="M{50-r},{a}V50A{r},{r} 0 0 1 {50+r},50V{b}"/>'
cairosvg.svg2png(bytestring=(fp+'</svg>').encode(), write_to=os.path.join(out, 'finger.png'), output_width=800)
