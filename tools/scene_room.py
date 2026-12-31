"""Hero room. Usage: python3 scene_room.py <layer> <land|port> <out.png> [scale] [samples]
Each light is rendered alone (base, strip, pendant, lamp); the page adds them together."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bl import *
layer, shape, out = sys.argv[1:4]; k = float(sys.argv[4]) if len(sys.argv) > 4 else 1; smp = int(sys.argv[5]) if len(sys.argv) > 5 else 128
random.seed(4); reset()
on = lambda n: n == layer or layer == 'all'
WARM = '#ffd2a1'
wall = mat('wall', '#6a6764', rough=.85, bump=(14, .25)); ceil = mat('ceil', '#5a5856', rough=.9)
floor = mat('floor', '#2c2927', rough=.22, bump=(3, .02)); black = mat('black', '#0c0c0d', 0, .35)
wood = mat('wood', wood=('#4a3324', '#8a6444'), rough=.42); dwood = mat('dwood', wood=('#33241a', '#5a4130'), rough=.38)
gold = mat('gold', '#d9a85c', 1, .24); glass = mat('bglass', '#08080a', 0, .06, coat=1); sil = mat('sil', '#c9cbd0', 1, .28)
leaf = mat('leaf', '#2f4a2a', rough=.45); clay = mat('clay', '#1b1a1a', rough=.6)
def lit(n, st, col=WARM): return mat('e'+n, '#ffe6c4' if n != 'strip' else '#8a8378', rough=.4, emit=col, est=st*.45 if on(n) else 0)
# shell
box((0, .1, 1.5), (9, .2, 3), wall, 0); box((0, -3, -.05), (9, 6.4, .1), floor, 0); box((0, -3.2, 2.95), (9, 5.6, .1), ceil, 0)
box((-3.55, -3, 1.5), (.1, 6.4, 3), wall, 0); box((0, -.02, .045), (9, .02, .09), black, .002)
# ceiling cove: the slab stops short of the wall and hides a strip
box((0, -.42, 2.86), (9, .06, .12), ceil, .003); box((0, -.36, 2.93), (8.8, .03, .012), lit('strip', 34), 0)
# door
dx = -2.35
box((dx, -.01, 1.16), (1.16, .10, 2.36), black, .004); box((dx, -.05, 1.14), (1.02, .06, 2.24), dwood, .004)
for i in range(1, 6): box((dx-.51+i*.17, -.081, 1.14), (.006, .004, 2.2), black, 0)
lx = dx+.43
plate((lx, -.092, 1.08), .072, .33, .024, .02, glass); plate((lx, -.0915, 1.08), .078, .336, .02, .022, gold)
cyl((lx, -.125, 1.0), .021, .05, gold, FY); box((lx-.062, -.147, 1.0), (.15, .018, .024), gold, .008)
torus((lx, -.105, 1.17), .017, .0018, mat('ring', '#fff', emit='#ffdf9e', est=1.6))
# switch
plate((-1.5, -.012, 1.18), .13, .088, .012, .008, glass)
for i in (-1, 0, 1): torus((-1.5+i*.036, -.0185, 1.18), .009, .0012, mat('ring2', '#fff', emit='#ffdf9e', est=.9))
# slatted panel with a strip at each edge
px0, px1 = -1.22, .92
box(((px0+px1)/2, -.03, 1.42), (px1-px0, .03, 2.7), black, 0)
x = px0+.02
while x < px1-.01: box((x+.0, -.065, 1.42), (.032, .045, 2.7), wood, .003, 2); x += .052
for e in (px0-.012, px1+.012): box((e, -.022, 1.42), (.012, .012, 2.7), lit('strip', 26), 0)
# console, strip under it
cx = -.15
box((cx, -.27, .74), (1.75, .36, .15), dwood, .004); box((cx, -.452, .74), (1.75, .004, .004), gold, 0); box((cx, -.2, .655), (1.65, .012, .008), lit('strip', 40), 0)
# lamp
lp = (.42, -.27, .815)
cyl((lp[0], lp[1], .825), .075, .02, gold); cyl((lp[0], lp[1], .93), .008, .2, gold); ball((lp[0], lp[1], 1.12), .115, lit('lamp', 9)); torus((lp[0], lp[1], 1.035), .05, .006, gold, (0, 0, 0))
if on('lamp'): point((lp[0], lp[1]-.02, 1.12), 26, WARM, .11)
# vase with branches, books
lathe((-.78, -.28, .815), [(0, 0), (.06, 0), (.085, .05), (.088, .12), (.06, .2), (.03, .25), (.034, .28), (.026, .28), (.022, .25)], clay)
for i in range(7):
    a = random.uniform(-1, 1); b = random.uniform(-.5, .4); h = random.uniform(.38, .62); tip = Vector((-.78+a*.24, -.28+b*.2, 1.08+h))
    base = Vector((-.78, -.28, 1.06)); mid = (base+tip)/2+Vector((a*-.03, 0, .06)); tube([base, mid, tip], .0022, dwood)
    for j in range(9):
        t = .35+.65*j/8; p = base.lerp(tip, t)+Vector((0, 0, .06*math.sin(t*3.1))); o = ball(p+Vector((random.uniform(-.02, .02), random.uniform(-.02, .02), 0)), .022, leaf, (.35, .12, 1)); o.rotation_euler = (random.uniform(-.8, .8), random.uniform(-1.2, 1.2), random.uniform(0, 6))
box((-.18, -.27, .827), (.24, .17, .024), sil, .003); box((-.17, -.27, .848), (.21, .15, .018), black, .003)
# pendants
for x, z in ((-.62, 1.98), (-.30, 1.76), (.02, 2.08)):
    y = -.42; cyl((x, y, (z+.16+2.9)/2), .0025, 2.9-z-.16, black, bev=0); cyl((x, y, z+.06), .032, .26, gold, bev=.004); cyl((x, y, z-.085), .029, .05, lit('pendant', 30), bev=.01)
    if on('pendant'): point((x, y, z-.14), 13, WARM, .03)
# big plant
g = Vector((1.55, -.55, 0)); lathe(g, [(0, 0), (.15, 0), (.19, .02), (.2, .42), (.185, .42), (.18, .36), (0, .36)], clay)
for i in range(26):
    a = i*2.4+random.uniform(-.2, .2); L = random.uniform(.55, 1.0); lean = random.uniform(.25, .75); n = 14; V = []; F = []
    d = Vector((math.cos(a), math.sin(a)*.6, 0)); sd = Vector((-d.y, d.x, 0)).normalized()
    for j in range(n+1):
        t = j/n; p = g+Vector((0, 0, .38))+d*(lean*L*t**1.4)+Vector((0, 0, L*(t-.55*lean*t**3))); wd = .052*math.sin(math.pi*min(1, .08+t*.95))**.8*(1 if j < n else .02)
        V += [p-sd*wd+Vector((0, 0, .012)), p, p+sd*wd+Vector((0, 0, .012))]
        if j: b = 3*(j-1); F += [(b, b+1, b+4, b+3), (b+1, b+2, b+5, b+4)]
    me = bpy.data.meshes.new('lf'); me.from_pydata(V, [], F); o = bpy.data.objects.new('lf', me); bpy.context.collection.objects.link(o)
    for p in me.polygons: p.use_smooth = True
    s = o.modifiers.new('s', 'SUBSURF'); s.render_levels = 1; put(o, leaf)
# moonlight through a window behind the camera
if on('base'):
    bg(.05, (.4, .55, .9))
    l = bpy.data.lights.new('sun', 'SUN'); l.energy = .4; l.angle = .012; l.color = (.5, .68, 1); o = bpy.data.objects.new('sun', l); bpy.context.collection.objects.link(o)
    d = Vector((-.62, 1, -.42)); o.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
    # window frame that shapes it
    wy = -3.3
    def hole(x0, x1, z0, z1):
        for c, s in (((x0-6, wy, 2), (12, .02, 14)), ((x1+6, wy, 2), (12, .02, 14)), (((x0+x1)/2, wy, z1+5), (x1-x0, .02, 10)), (((x0+x1)/2, wy, z0-5), (x1-x0, .02, 10))):
            q = box(c, s, black, 0); q.visible_camera = q.visible_diffuse = q.visible_glossy = False
        for i in range(1, 3): q = box((x0+(x1-x0)*i/3, wy, (z0+z1)/2), (.05, .05, z1-z0), black, 0); q.visible_camera = q.visible_diffuse = q.visible_glossy = False
        q = box(((x0+x1)/2, wy, z0+(z1-z0)*.62), (x1-x0, .05, .05), black, 0); q.visible_camera = q.visible_diffuse = q.visible_glossy = False
    hole(2.5, 5.0, 1.9, 4.1)
    area((3.2, -4.6, 2.2), (0, 0, 1.2), 2, 2, 22, '#8fb2ff')
if shape == 'land': cam((.42, -5.75, 1.3), (.42, 0, 1.24), 30); W, H = 1840, 1035
else: cam((-.52, -5.6, 1.35), (-.52, 0, 1.5), 38); W, H = 880, 1600
render(out, int(W*k), int(H*k), smp, exposure=1.7, look='AgX - Base Contrast')
