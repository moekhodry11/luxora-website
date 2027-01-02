"""Concept product renders. python3 scene_products.py <lock|cylinder|gate|light|switch|strip> <textures> <out.png> [scale] [samples] [variant]"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bl import *
what, tex, out = sys.argv[1:4]; k = float(sys.argv[4]) if len(sys.argv) > 4 else 1; smp = int(sys.argv[5]) if len(sys.argv) > 5 else 128; var = sys.argv[6] if len(sys.argv) > 6 else ''
T = lambda n: os.path.join(tex, n)
random.seed(2); reset()
glass = mat('glass', '#060607', 0, .07, coat=1); gold = mat('gold', '#dcb06a', 1, .2, aniso=.4); satin = mat('satin', '#d4d6db', 1, .3, aniso=.5)
blk = mat('blk', '#17181a', .0, .38, bump=(900, .04, None), coat=.15); dark = mat('dark', '#030303', 0, .6)
def mark(c, w, rot=FY, col='#e9c27f'): return decal(T('word.png'), c, w, col, 1, .25, 0, rot)
exp = 0; W, H = 1200, 1500
if what in ('lock', 'cylinder'):
    door = mat('door', '#d5d7db', 0, .5, coat=.25, bump=(60, .02, (1, 1, .05)))
    box((0, .03, 0), (6, .06, 6), door, 0)
if what == 'lock':
    # shadow gap lines of the door leaf
    for x in (.118,): box((x, -.0004, 0), (.0035, .004, 6), dark, 0)
    h = .36; plate((0, -.012, 0), .080, h, .024, .022, satin, .004); plate((0, -.0255, 0), .074, h-.006, .006, .019, glass, .0018, n=20)
    mark((0, -.0288, h/2-.022), .040)
    decal(T('pad.png'), (0, -.0288, .062), .058, '#ffffff', 0, .5, 1.2)
    # fingerprint reader
    fz = -.032; torus((0, -.0287, fz), .0138, .0010, gold); decal(T('finger.png'), (0, -.0289, fz), .0185, '#f4d69c', 0, .5, .9)
    # lever handle
    hz = -.090; cyl((0, -.034, hz), .0235, .014, satin, FY, .003); cyl((0, -.05, hz), .0115, .03, satin, FY, .001)
    lev = plate((-.056, -.067, hz), .150, .0235, .0135, .0117, satin, .004); torus((0, -.0415, hz), .0205, .0011, gold)
    plate((-.056, -.0742, hz), .118, .0035, .001, .0017, gold, .0003)
    # key cylinder
    kz = -.148; cyl((0, -.029, kz), .0098, .006, gold, FY, .001); box((0, -.0325, kz), (.0016, .001, .009), dark, 0); cyl((0, -.0323, kz+.003), .0021, .001, dark, FY, 0)
    area((-.7, -.9, .7), (0, 0, 0), .5, 1.0, 13, '#ffffff'); area((.75, -.55, .1), (0, 0, 0), .15, 1.1, 5, '#fff1dc'); area((0, -.5, 1.0), (0, 0, 0), 1, .3, 5); area((-.25, -1.3, -.6), (0, 0, -.1), .8, .3, 2)
    area((.62, -1.45, .25), (0, 0, .05), .07, 1.4, 1.6)
    bg(.35, (.9, .93, 1)); cam((-.36, -1.0, .06), (-.012, -.02, -.006), 82, dof=1.05, f=7); exp = .1
if what == 'cylinder':
    r = .036; cyl((0, -.004, 0), .0275, .008, satin, FY, .002); cyl((0, -.012, 0), .017, .012, satin, FY, .001)
    cyl((0, -.040, 0), r, .046, satin, FY, .003, 160); cyl((0, -.0635, 0), r-.0028, .003, glass, FY, .0012, 160); torus((0, -.0632, 0), r-.0018, .0011, gold)
    for i in range(72):
        a = 2*math.pi*i/72; b = box((r*math.cos(a), -.036, r*math.sin(a)), (.0016, .026, .0012), satin, .0004, 2); b.rotation_euler = (0, -a, 0)
    decal(T('dial.png'), (0, -.0652, 0), .066, '#ffffff', 0, .5, 1.2); decal(T('finger.png'), (0, -.0652, 0), .0175, '#f4d69c', 0, .5, .9); torus((0, -.0651, 0), .0125, .0007, gold)
    cyl((0, -.003, -.075), .013, .006, gold, FY, .0015); box((0, -.0062, -.075), (.002, .001, .011), dark, 0); cyl((0, -.0061, -.071), .0028, .001, dark, FY, 0)
    area((-.5, -.6, .5), (0, 0, 0), .3, .7, 5.5); area((.5, -.3, .1), (0, 0, 0), .08, .7, 2.4, '#fff1dc'); area((0, -.3, .7), (0, 0, 0), .7, .2, 2.6)
    area((.42, -.75, .0), (0, 0, 0), .05, .8, .7)
    bg(.35, (.9, .93, 1)); cam((-.26, -.46, .10), (0, -.03, -.016), 88, dof=.52, f=9); W, H = 1200, 1200; exp = .1
if what == 'gate':
    wall = mat('wall', '#d5d7db', 0, .7); box((0, .62, 0), (8, .06, 8), wall, 0)
    bar = mat('bar', '#1b1c1f', .55, .42, bump=(260, .05), coat=.1)
    for x in (-.36, -.24, -.12, .135, .255, .375): box((x, .03, 0), (.022, .022, 4), bar, .002)
    box((.004, .024, 0), (.118, .034, 4), bar, .003); box((0, .03, .30), (4, .03, .045), bar, .003); box((0, .03, -.34), (4, .03, .045), bar, .003)
    h = .20; plate((0, -.014, 0), .092, h, .042, .016, satin, .004); plate((0, -.0362, -.004), .084, h-.016, .005, .012, glass, .0016, n=20)
    plate((0, -.030, h/2+.001), .102, .010, .076, .005, satin, .002)   # rain hood
    mark((0, -.0389, h/2-.030), .036); decal(T('pad.png'), (0, -.0389, .014), .056, '#ffffff', 0, .5, 1.2)
    fz = -.066; torus((0, -.0388, fz), .0138, .0010, gold); decal(T('finger.png'), (0, -.039, fz), .0185, '#f4d69c', 0, .5, .9)
    cyl((0, -.006, -.150), .0125, .012, gold, FY, .0015); box((0, -.0122, -.152), (.002, .001, .0105), dark, 0); cyl((0, -.0121, -.148), .0027, .001, dark, FY, 0)
    area((-.7, -.9, .7), (0, 0, 0), .5, 1.0, 13, '#ffffff'); area((.75, -.55, .1), (0, 0, 0), .15, 1.1, 5, '#fff1dc'); area((0, -.5, 1.0), (0, 0, 0), 1, .3, 5); area((0, -.2, 1.6), (0, .6, 0), 2, .6, 26)
    area((.62, -1.45, .25), (0, 0, .05), .07, 1.4, 1.6)
    bg(.45, (.9, .93, 1)); cam((-.40, -1.0, .10), (.0, -.01, -.012), 84, dof=1.06, f=4.5); W, H = 1200, 1200; exp = .1
if what == 'light':
    wm = var != 'cool'; c = '#ffc48a' if wm else '#cfe2ff'
    g = mat('floor', '#101113', 0, .18, bump=(4, .02)); box((0, 0, -.01), (6, 6, .02), g, 0); box((0, 1.1, 1), (6, .02, 3), mat('w', '#26272a', 0, .8, bump=(12, .2)), 0)
    op = mat('op', '#ffffff', 0, .5, emit=c, est=5.5 if wm else 5.0)
    def bulb(p, rot, s=1):
        e = bpy.data.objects.new('e', None); bpy.context.collection.objects.link(e)
        prof = [(.0125, .036), (.0145, .045), (.019, .056), (.0255, .068), (.0295, .080), (.0305, .090), (.029, .1005), (.024, .1105), (.0155, .1175), (.006, .1202), (.00001, .1206)]
        d = lathe((0, 0, 0), prof, op); sm = d.modifiers.new('s', 'SUBSURF'); sm.render_levels = 2
        b = lathe((0, 0, 0), [(.0125, .020), (.0135, .0205), (.0225, .048), (.0245, .058), (.0248, .063), (.0243, .064), (.019, .0635)], satin); sm = b.modifiers.new('s', 'SUBSURF'); sm.render_levels = 2
        q = [d, b, torus((0, 0, .0632), .0243, .0008, gold, (0, 0, 0)), cyl((0, 0, .010), .0125, .022, satin), cyl((0, 0, -.0035), .005, .005, dark)]
        for i in range(5): t = torus((0, 0, .003+i*.0038), .0127, .0011, satin, (.05, 0, 0)); q.append(t)
        for o in q: o.parent = e
        e.location = p; e.rotation_euler = rot; e.scale = (s, s, s)
    bulb((0, -.02, .0065), (0, 0, 0), 1.35)
    t = op.node_tree; lw = t.nodes.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value = .35; mr = t.nodes.new('ShaderNodeMapRange')
    t.links.new(lw.outputs['Facing'], mr.inputs[0]); mr.inputs[3].default_value = 3.6; mr.inputs[4].default_value = .75; t.links.new(mr.outputs[0], t.nodes['Principled BSDF'].inputs['Emission Strength'])
    # LED strip looping behind and in front of the bulb
    R = []
    for i in range(64):
        t = i/63; a = math.radians(-215+t*640); rr = .085+.105*t; R.append(Vector((rr*math.cos(a)*1.25, .05+rr*math.sin(a)*.95, .0055)))
    tape = mat('tape', '#e8e8ea', 0, .5); led = mat('led', '#ffffff', 0, .4, emit=c, est=26 if wm else 22)
    V = []; F = []
    for i, p in enumerate(R): V += [p+Vector((0, 0, -.005)), p+Vector((0, 0, .005))]
    for i in range(63): F.append((2*i, 2*i+1, 2*i+3, 2*i+2))
    me = bpy.data.meshes.new('t'); me.from_pydata(V, [], F); o = bpy.data.objects.new('t', me); bpy.context.collection.objects.link(o); so = o.modifiers.new('s', 'SOLIDIFY'); so.thickness = .0012; put(o, tape)
    for p in me.polygons: p.use_smooth = True
    cu = tube([p+Vector((0, 0, 0)) for p in R], .0016, led)
    point((0, -.02, .125), .35 if wm else .3, c, .03)
    area((-.6, -.3, .5), (0, 0, .08), .05, .6, .9, '#ffffff'); area((.6, .2, .4), (0, 0, .08), .05, .6, .7, c)
    bg(.02, (.6, .7, 1)); cam((.0, -.92, .30), (0, .0, .072), 74, dof=.93, f=5.6); W, H = 1600, 1200; exp = .3
if what == 'switch':
    pl = mat('pl', '#cfcfd0', 0, .85, bump=(22, .45)); box((0, .03, 0), (6, .06, 6), pl, 0)
    w, h = .124, .084; plate((0, -.004, 0), w-.004, h-.004, .008, .006, satin, .001); plate((0, -.0105, 0), w, h, .006, .007, glass, .0014)
    ring = mat('ring', '#ffffff', 0, .4, emit='#ffb957', est=1.7); off = mat('off', '#ffffff', 0, .4, emit='#ffffff', est=.55)
    for i, m in ((-1, ring), (0, ring), (1, off)): torus((i*.0375, -.0137, .004), .0088, .00065, m)
    for i in (-.5, .5): box((i*.0375, -.0137, .004), (.0003, .0004, .05), mat('ln', '#3a3b3e', 0, .4), 0)
    mark((0, -.0138, -.031), .02)
    area((-.5, -.35, .45), (0, 0, 0), .12, .5, 3.2, '#ffffff'); area((.5, -.45, .3), (0, 0, 0), .1, .6, 1.4, '#ffdcae'); area((0, -.2, .8), (0, 0, -.05), .8, .1, 2.2, '#ffd9a8')
    area((-.40, -.85, .05), (0, 0, 0), .06, .9, 1.0)
    bg(.22, (.95, .96, 1)); cam((.21, -.40, .06), (0, 0, -.002), 82, dof=.45, f=8); W, H = 1200, 1200; exp = .1
if what == 'strip':
    gb = mat('gb', '#c79a52', 0, .6); box((0, .03, 0), (6, .06, 6), gb, 0)
    hole = mat('hole', '#0b0b0c', 0, .45); face = mat('face', '#2b2c2f', 0, .42); usb = mat('usb', '#050505', .2, .4)
    def strip(cx, cz, rot, kind):
        e = bpy.data.objects.new('e', None); bpy.context.collection.objects.link(e); q = []
        w, L, d = .064, .300, .034; body = plate((0, -d/2, 0), w, L, d, .016, blk, .005, n=48); q.append(body)
        if kind == 'eu':   # flat shading keeps the face clean around the cut-outs
            for p in body.data.polygons: p.use_smooth = False
            body.modifiers['b'].segments = 14; body.modifiers.remove(body.modifiers['n'])
        for i, z in enumerate((.082, .030, -.022)):
            if kind == 'eu':
                c = cyl((0, -d, z), .0198, .030, hole, FY, 0); c.hide_render = True; b = body.modifiers.new('x', 'BOOLEAN'); b.object = c; b.operation = 'DIFFERENCE'; b.solver = 'EXACT'; q.append(c)
                q += [cyl((0, -d+.0145, z), .0192, .001, blk, FY, 0), torus((0, -d-.0001, z), .0204, .0007, gold)]
                for s in (-1, 1): q += [cyl((s*.0095, -d+.0138, z), .0026, .001, dark, FY, 0), box((0, -d+.008, z+s*.0186), (.0045, .012, .0012), satin, .0003, 2)]
            else:
                q += [plate((0, -d-.0002, z), .0475, .0455, .0012, .008, gold, .0004), plate((0, -d-.0006, z), .046, .044, .0016, .007, face, .0006)]; q.append(box((0, -d-.0015, z+.0105), (.0044, .0006, .0082), dark, 0))
                for s in (-1, 1): q.append(box((s*.011, -d-.0015, z-.0085), (.0070, .0006, .0044), dark, 0))
        for z in (-.064, -.078): q += [box((0, -d-.0001, z), (.0145, .0016, .0068), satin, .0012, 3), box((0, -d-.0009, z), (.0122, .0008, .0046), usb, 0)]
        q.append(torus((0, -d-.0001, -.108), .0085, .0007, mat('r', '#fff', emit='#ffb957', est=1.7)))
        q.append(cyl((0, -d-.0004, -.108), .0072, .0016, blk, FY, .0005)); q.append(mark((0, -d-.0003, .127), .034))
        for sgn in (1,): q.append(tube([(0, -.016, -L/2+.002), (0, -.016, -L/2-.05), (.01, -.012, -L/2-.16), (0, -.01, -L/2-.5)], .0042, blk)); q.append(cyl((0, -.016, -L/2-.006), .0065, .016, blk, (0, 0, 0), .001))
        for o in q: o.parent = e
        e.location = (cx, 0, cz); e.rotation_euler = (0, rot, 0)
    strip(-.062, .012, math.radians(-9), 'eu'); strip(.064, -.022, math.radians(-9), 'uk')
    area((-.6, -.6, .6), (0, 0, 0), .3, .8, 8.5, '#ffffff'); area((.7, -.3, .2), (0, 0, 0), .1, .9, 3, '#fff0d8'); area((0, -.4, .9), (0, 0, 0), .9, .2, 4)
    bg(.35, (1, .97, .92)); cam((-.10, -1.05, .10), (.004, -.01, -.004), 88, dof=1.06, f=9); W, H = 1200, 1200; exp = .1
if what == 'lock':   # where each part lands in the picture, in percent (used by the page's highlight)
    from bpy_extras.object_utils import world_to_camera_view as wv
    sc = bpy.context.scene; sc.render.resolution_x, sc.render.resolution_y = W, H; bpy.context.view_layer.update()
    for n, p in (('code', (0, -.029, .062)), ('finger', (0, -.029, -.032)), ('key', (0, -.033, -.148)), ('handle', (-.056, -.074, -.09)), ('top', (0, -.029, .158))):
        q = wv(sc, sc.camera, Vector(p)); print('HOTSPOT', n, round(q.x*100, 1), round(100-q.y*100, 1))
render(out, int(W*k), int(H*k), smp, exposure=exp, look='AgX - Medium High Contrast' if what != 'light' else 'AgX - Base Contrast', clamp=4)
