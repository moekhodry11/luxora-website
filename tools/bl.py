"""Small helpers for the LUXORA concept renders (Blender as a Python module: pip install bpy)."""
import bpy, math, random
from mathutils import Vector
C = bpy.context
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s = bpy.context.scene; s.render.engine = 'CYCLES'; s.cycles.device = 'CPU'
    w = bpy.data.worlds.new('w'); s.world = w; w.use_nodes = True; bg(0, (0, 0, 0))
    return s
def bg(st, col):
    n = bpy.context.scene.world.node_tree.nodes['Background']; n.inputs[0].default_value = (*col, 1); n.inputs[1].default_value = st
def hexc(h):
    h = h.lstrip('#'); h = h if len(h) == 6 else ''.join(c*2 for c in h); return tuple(((c/12.92) if c <= .04045 else ((c+.055)/1.055)**2.4) for c in (int(h[i:i+2], 16)/255 for i in (0, 2, 4)))
def mat(name, col='#888888', metal=0, rough=.5, coat=0, trans=0, emit=None, est=0, ior=1.5, aniso=0, bump=None, wood=None, sss=0):
    m = bpy.data.materials.new(name); m.use_nodes = True; t = m.node_tree; b = t.nodes['Principled BSDF']; I = b.inputs
    I['Base Color'].default_value = (*hexc(col), 1); I['Metallic'].default_value = metal; I['Roughness'].default_value = rough
    I['Coat Weight'].default_value = coat; I['Coat Roughness'].default_value = .04; I['Transmission Weight'].default_value = trans; I['IOR'].default_value = ior
    I['Anisotropic'].default_value = aniso
    if emit: I['Emission Color'].default_value = (*hexc(emit), 1); I['Emission Strength'].default_value = est
    co = t.nodes.new('ShaderNodeTexCoord')
    def noise(scale, det=6, stretch=None, dist=0):
        mp = t.nodes.new('ShaderNodeMapping'); t.links.new(co.outputs['Object'], mp.inputs[0])
        if stretch: mp.inputs['Scale'].default_value = stretch
        n = t.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = scale; n.inputs['Detail'].default_value = det; n.inputs['Distortion'].default_value = dist
        t.links.new(mp.outputs[0], n.inputs['Vector']); return n.outputs[0]
    def addbump(src, st, d=.002):
        bp = t.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = st; bp.inputs['Distance'].default_value = d
        t.links.new(src, bp.inputs['Height']); t.links.new(bp.outputs[0], I['Normal'])
    if bump: addbump(noise(bump[0], 8, bump[2] if len(bump) > 2 else None), bump[1])
    if wood:
        n = noise(6, 10, (9, 9, .7), 1.2); r = t.nodes.new('ShaderNodeValToRGB'); t.links.new(n, r.inputs[0])
        r.color_ramp.elements[0].position = .32; r.color_ramp.elements[1].position = .7
        r.color_ramp.elements[0].color = (*hexc(wood[0]), 1); r.color_ramp.elements[1].color = (*hexc(wood[1]), 1)
        t.links.new(r.outputs[0], I['Base Color']); addbump(n, .15)
    return m
def put(o, m, parent=None):
    o.data.materials.append(m)
    if parent: o.parent = parent
    return o
def box(c, s, m, bev=.004, seg=4, rot=None):
    bpy.ops.mesh.primitive_cube_add(size=1, location=c); o = bpy.context.object; o.scale = s
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    if bev:
        b = o.modifiers.new('b', 'BEVEL'); b.width = bev; b.segments = seg; b.limit_method = 'ANGLE'
        for p in o.data.polygons: p.use_smooth = True
        o.modifiers.new('n', 'WEIGHTED_NORMAL')
    if rot: o.rotation_euler = rot
    return put(o, m)
def plate(c, w, h, d, r, m, bev=.003, axis='y', n=16):
    """rounded-corner slab: width w (x), height h (z), depth d (y), corner radius r"""
    import bmesh
    me = bpy.data.meshes.new('plate'); bm = bmesh.new(); pts = []
    r = min(r, w/2-1e-5, h/2-1e-5)
    for (sx, sz, a0) in ((1, 1, 0), (-1, 1, 90), (-1, -1, 180), (1, -1, 270)):
        for i in range(n+1):
            a = math.radians(a0+90*i/n); pts.append((sx*(w/2-r)+r*math.cos(a), sz*(h/2-r)+r*math.sin(a)))
    f = bm.faces.new([bm.verts.new((x, -d/2, z)) for x, z in pts])
    e = bmesh.ops.extrude_face_region(bm, geom=[f]); bmesh.ops.translate(bm, vec=(0, d, 0), verts=[v for v in e['geom'] if isinstance(v, bmesh.types.BMVert)])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new('plate', me); bpy.context.collection.objects.link(o); o.location = c
    b = o.modifiers.new('b', 'BEVEL'); b.width = bev; b.segments = 4; b.limit_method = 'ANGLE'; b.angle_limit = math.radians(50)
    for p in me.polygons: p.use_smooth = True
    o.modifiers.new('n', 'WEIGHTED_NORMAL')
    if axis == 'z': o.rotation_euler = (math.radians(-90), 0, 0)
    return put(o, m)
def cyl(c, r, d, m, rot=(0, 0, 0), bev=.002, v=96, r2=None):
    if r2 is None: bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=d, location=c, rotation=rot, vertices=v)
    else: bpy.ops.mesh.primitive_cone_add(radius1=r, radius2=r2, depth=d, location=c, rotation=rot, vertices=v)
    o = bpy.context.object
    if bev:
        b = o.modifiers.new('b', 'BEVEL'); b.width = bev; b.segments = 4; b.limit_method = 'ANGLE'; b.angle_limit = math.radians(40)
    for p in o.data.polygons: p.use_smooth = True
    o.modifiers.new('n', 'WEIGHTED_NORMAL')
    return put(o, m)
FY = (math.radians(90), 0, 0)   # cylinder axis towards the camera
def ball(c, r, m, s=(1, 1, 1)):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r, location=c, segments=64, ring_count=32); o = bpy.context.object; o.scale = s
    for p in o.data.polygons: p.use_smooth = True
    return put(o, m)
def torus(c, R, r, m, rot=FY):
    bpy.ops.mesh.primitive_torus_add(major_radius=R, minor_radius=r, location=c, rotation=rot, major_segments=128, minor_segments=20); o = bpy.context.object
    for p in o.data.polygons: p.use_smooth = True
    return put(o, m)
def lathe(c, prof, m, v=96):
    me = bpy.data.meshes.new('l'); V = []; F = []; n = len(prof)
    for i in range(v):
        a = 2*math.pi*i/v; V += [(r*math.cos(a), r*math.sin(a), z) for r, z in prof]
    for i in range(v):
        j = (i+1) % v
        for k in range(n-1): F.append((i*n+k, j*n+k, j*n+k+1, i*n+k+1))
    me.from_pydata(V, [], F); me.update(); o = bpy.data.objects.new('l', me); bpy.context.collection.objects.link(o); o.location = c
    for p in me.polygons: p.use_smooth = True
    return put(o, m)
def tube(pts, r, m, cyclic=False):
    cu = bpy.data.curves.new('t', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = r; cu.bevel_resolution = 8; cu.use_fill_caps = True; cu.resolution_u = 24
    s = cu.splines.new('BEZIER'); s.bezier_points.add(len(pts)-1); s.use_cyclic_u = cyclic
    for p, q in zip(s.bezier_points, pts): p.co = q; p.handle_left_type = p.handle_right_type = 'AUTO'
    o = bpy.data.objects.new('t', cu); bpy.context.collection.objects.link(o); return put(o, m)
def decal(img, c, w, col='#e9c27f', metal=1, rough=.3, emit=0, rot=FY):
    """a flat mark cut out by the alpha of a PNG"""
    im = bpy.data.images.load(img, check_existing=True); h = w*im.size[1]/im.size[0]
    bpy.ops.mesh.primitive_plane_add(size=1, location=c, rotation=rot); o = bpy.context.object; o.scale = (w, h, 1)
    m = mat('decal', col, metal, rough, emit=col if emit else None, est=emit); t = m.node_tree
    n = t.nodes.new('ShaderNodeTexImage'); n.image = im; t.links.new(n.outputs['Alpha'], t.nodes['Principled BSDF'].inputs['Alpha']); return put(o, m)
def area(c, target, sx, sy, power, col='#ffffff', spread=180, cam=False):
    l = bpy.data.lights.new('a', 'AREA'); l.shape = 'RECTANGLE'; l.size = sx; l.size_y = sy; l.energy = power; l.color = hexc(col); l.spread = math.radians(spread)
    o = bpy.data.objects.new('a', l); bpy.context.collection.objects.link(o); o.location = c
    o.rotation_euler = (Vector(target)-Vector(c)).to_track_quat('-Z', 'Y').to_euler(); o.visible_camera = cam; return o
def point(c, power, col, r=.03):
    l = bpy.data.lights.new('p', 'POINT'); l.energy = power; l.color = hexc(col); l.shadow_soft_size = r
    o = bpy.data.objects.new('p', l); bpy.context.collection.objects.link(o); o.location = c; o.visible_camera = False; return o
def cam(c, target, lens, shift=(0, 0), dof=None, f=2.8):
    d = bpy.data.cameras.new('c'); d.lens = lens; d.clip_start = .005; d.shift_x, d.shift_y = shift
    if dof: d.dof.use_dof = True; d.dof.focus_distance = dof; d.dof.aperture_fstop = f
    o = bpy.data.objects.new('c', d); bpy.context.collection.objects.link(o); o.location = c
    o.rotation_euler = (Vector(target)-Vector(c)).to_track_quat('-Z', 'Y').to_euler(); bpy.context.scene.camera = o; return o
def render(path, w, h, samples=96, exposure=0, look='AgX - Medium High Contrast', alpha=False, clamp=6):
    s = bpy.context.scene; r = s.render; r.resolution_x, r.resolution_y, r.resolution_percentage = w, h, 100; r.filepath = path
    s.cycles.samples = min(samples, 28); s.cycles.use_adaptive_sampling = True; s.cycles.adaptive_threshold = .04; s.cycles.use_denoising = True; s.cycles.denoiser = 'OPENIMAGEDENOISE'
    s.cycles.sample_clamp_indirect = clamp; s.cycles.max_bounces = 6; s.cycles.caustics_reflective = False; s.cycles.caustics_refractive = False
    s.view_settings.view_transform = 'AgX'
    try: s.view_settings.look = look
    except Exception as e: print('look', e)
    s.view_settings.exposure = exposure; r.film_transparent = alpha; r.image_settings.file_format = 'PNG'; r.image_settings.color_mode = 'RGBA' if alpha else 'RGB'
    bpy.ops.render.render(write_still=True)
