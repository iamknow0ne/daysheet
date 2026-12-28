# Small modelling kit for the gear. Metres, Z up, fronts face -Y (so they face forward in Unity). Runs inside the visible Blender window.
import bpy, bmesh, math, os, random
from mathutils import Vector as V, Matrix as M
ROOT = '/Users/hostin/vibecoding/DaySheet' if os.path.isdir('/Users/hostin/vibecoding/DaySheet') else '/home/claude/show/ds'; OUT = ROOT + '/Assets/DS/Art/Show/Gear'; os.makedirs(OUT, exist_ok=True); os.makedirs(ROOT + '/Captures', exist_ok=True); LIVE = '/Users' in ROOT; PI = math.pi

COL = dict(rackface=(.05, .06, .07, 0, .4), laptop=(.3, .3, .31, 1, .4), screen_daw=(.1, .3, .4, 0, .2), keys=(.03, .03, .03, 0, .6), grillecloth=(.03, .03, .032, 0, .6), paint=(.025, .025, .027, 0, .62), gaff=(.02, .02, .02, 0, .7), screen_desk=(.05, .2, .25, 0, .2), panel=(.03, .03, .035, 0, .5), rug=(.09, .025, .02, 0, .95), kickhead=(.03, .03, .032, 0, .45), snarehead=(.8, .79, .75, 0, .6), lam=(.018, .018, .02, 0, .5), alu=(.62, .63, .65, 1, .38), chrome=(.8, .8, .82, 1, .12), black=(.012, .012, .013, 0, .45), blackmetal=(.03, .03, .032, 1, .42), rubber=(.02, .02, .02, 0, .85), ply=(.45, .3, .17, 0, .7), cloth=(.03, .03, .035, 0, .95), felt=(.05, .05, .055, 0, .97),
           brass=(.72, .52, .24, 1, .3), bronze=(.55, .38, .17, 1, .33), head=(.82, .81, .78, 0, .55), clear=(.7, .72, .74, 0, .2), shell=(.03, .035, .05, 0, .18), wood=(.33, .19, .09, 0, .5), maple=(.62, .43, .24, 0, .45), ebony=(.03, .022, .018, 0, .5), burl=(.05, .14, .1, 0, .2), satin=(.02, .02, .022, 0, .38), white=(.75, .75, .73, 0, .6), red=(.5, .03, .02, 0, .5), lens=(.6, .7, .8, 0, .05), glow=(1, .85, .6, 0, .4), screen=(.02, .05, .07, 0, .15), grille=(.03, .03, .03, 1, .5), tape=(.75, .72, .62, 0, .8), steel=(.45, .46, .48, 1, .35), paper=(.85, .83, .78, 0, .9), card=(.42, .3, .19, 0, .9), leather=(.03, .025, .022, 0, .6), print=(.8, .8, .8, 0, .9), stencil=(.8, .8, .8, 0, .7), green=(.02, .2, .06, 0, .5), blue=(.02, .06, .3, 0, .5), sticker=(.7, .6, .2, 0, .5))


def mat(n):
    m = bpy.data.materials.get(n)
    if m: return m
    m = bpy.data.materials.new(n); c = COL.get(n, (.5, .5, .5, 0, .5)); m.use_nodes = True; b = next(x for x in m.node_tree.nodes if x.type == 'BSDF_PRINCIPLED'); b.inputs['Base Color'].default_value = (*c[:3], 1); b.inputs['Metallic'].default_value = c[3]; b.inputs['Roughness'].default_value = c[4]; m.diffuse_color = (*c[:3], 1); m.metallic = c[3]; m.roughness = c[4]
    if n == 'glow': b.inputs['Emission Color'].default_value = (1, .8, .5, 1); b.inputs['Emission Strength'].default_value = 3
    return m


class Part:
    """Collects pieces into one mesh with several materials. A Part can hold child Parts (things that turn) and marks (empties)."""
    def __init__(s, name): s.name = name; s.bm = bmesh.new(); s.uv = s.bm.loops.layers.uv.new('UVMap'); s.mats = []; s.kids = []; s.marks = []; s.at = V((0, 0, 0)); s.stack = [M.Identity(4)]
    def mi(s, m):
        if m not in s.mats: s.mats.append(m)
        return s.mats.index(m)
    # placing
    def push(s, loc=(0, 0, 0), rot=(0, 0, 0), scale=1): s.stack.append(s.stack[-1] @ M.Translation(loc) @ M.Rotation(rot[2], 4, 'Z') @ M.Rotation(rot[1], 4, 'Y') @ M.Rotation(rot[0], 4, 'X') @ M.Scale(scale, 4)); return s
    def pop(s): s.stack.pop(); return s
    def __enter__(s): return s
    def __exit__(s, *a): s.pop()
    def mark(s, n, loc, rot=(0, 0, 0)): s.marks.append((n, s.stack[-1] @ V(loc), rot)); return s

    def take(s, geom_faces, m, smooth=None, uv='box', scale=1.):
        i = s.mi(m); T = s.stack[-1]; vs = {v for f in geom_faces for v in f.verts}
        if uv == 'box':
            for f in geom_faces:
                f.normal_update(); n = f.normal; a = max(range(3), key=lambda k: abs(n[k]))
                for l in f.loops: c = l.vert.co; l[s.uv].uv = ((c.y, c.z) if a == 0 else (c.x, c.z) if a == 1 else (c.x, c.y)); l[s.uv].uv *= scale
        for v in vs: v.co = T @ v.co
        for f in geom_faces:
            f.material_index = i
            if smooth is not None: f.smooth = smooth
        return geom_faces

    def box(s, size, loc=(0, 0, 0), m='black', bevel=0., seg=2, rot=(0, 0, 0), uv='box'):
        old = set(s.bm.faces); r = bmesh.ops.create_cube(s.bm, size=1); vs = r['verts']; R = M.Translation(loc) @ M.Rotation(rot[2], 4, 'Z') @ M.Rotation(rot[1], 4, 'Y') @ M.Rotation(rot[0], 4, 'X')
        for v in vs: v.co = V((v.co.x * size[0], v.co.y * size[1], v.co.z * size[2]))
        fs = list({f for v in vs for f in v.link_faces})
        if bevel > 0:
            es = list({e for f in fs for e in f.edges}); bmesh.ops.bevel(s.bm, geom=es, offset=min(bevel, min(size) * .49), segments=seg, affect='EDGES', profile=.5); fs = [f for f in s.bm.faces if f not in old]
        s.take(fs, m, bevel > 0, uv)
        T = s.stack[-1]; I = T @ R @ T.inverted()
        for v in {v for f in fs for v in f.verts}: v.co = I @ v.co
        return fs

    def island(s, f):
        seen = {f}; q = [f]
        while q:
            a = q.pop()
            for e in a.edges:
                for b in e.link_faces:
                    if b not in seen: seen.add(b); q.append(b)
        return list(seen)

    def lathe(s, prof, loc=(0, 0, 0), m='black', seg=24, axis='Z', smooth=True, caps=True, sharp=.6, uvs=(1, 1), arc=1.):
        """prof: (radius, height) from bottom to top."""
        n = seg if arc >= 1 else seg + 1; rings = []
        A = {'Z': lambda x, y, z: V((x, y, z)), 'X': lambda x, y, z: V((z, x, y)), 'Y': lambda x, y, z: V((x, z, y))}[axis]
        for (r, z) in prof:
            if r < 1e-6: rings.append([s.bm.verts.new(A(0, 0, z) + V(loc))]); continue
            rings.append([s.bm.verts.new(A(math.cos(2 * PI * arc * k / seg) * r, math.sin(2 * PI * arc * k / seg) * r, z) + V(loc)) for k in range(n)])
        fs = []; d = [0]
        for a, b in zip(prof, prof[1:]): d.append(d[-1] + math.hypot(a[0] - b[0], a[1] - b[1]))
        for j, (a, b) in enumerate(zip(rings, rings[1:])):
            for k in range(seg if arc >= 1 else seg):
                k2 = (k + 1) % n if arc >= 1 else k + 1; v = [a[k % len(a)], a[k2 % len(a)], b[k2 % len(b)], b[k % len(b)]]; u = []; [u.append(x) for x in v if x not in u]
                if len(u) < 3: continue
                try: f = s.bm.faces.new(u)
                except ValueError: continue
                fs.append(f); f.smooth = smooth
                for l in f.loops: ina = l.vert in a; kk = k if l.vert in (a[k % len(a)], b[k % len(b)]) else k + 1; l[s.uv].uv = (kk / seg * uvs[0], d[j if ina else j + 1] * uvs[1])
        if caps:
            for ring, up in ((rings[0], False), (rings[-1], True)):
                if len(ring) > 2 and arc >= 1:
                    f = s.bm.faces.new(ring if up else ring[::-1]); fs.append(f); f.smooth = False
                    for l in f.loops: c = l.vert.co - V(loc); l[s.uv].uv = (c.x, c.y) if axis == 'Z' else (c.y, c.z) if axis == 'X' else (c.x, c.z)
        s.take(fs, m, None, uv=None); bmesh.ops.recalc_face_normals(s.bm, faces=fs); return fs

    def disc(s, r, loc, m, seg=32, axis='Z', dish=0., rings=4, uvs=1.):
        """A disc with radial texture from 0 to 1 across, for heads, cones, cymbals."""
        A = {'Z': lambda x, y, z: V((x, y, z)), 'Y': lambda x, y, z: V((x, -z, y)), 'X': lambda x, y, z: V((z, x, y))}[axis]; R = [[s.bm.verts.new(A(0, 0, dish) + V(loc))]]
        for j in range(1, rings + 1): q = j / rings; R.append([s.bm.verts.new(A(math.cos(2 * PI * k / seg) * r * q, math.sin(2 * PI * k / seg) * r * q, dish * (1 - q * q)) + V(loc)) for k in range(seg)])
        fs = []
        for a, b in zip(R, R[1:]):
            for k in range(seg):
                v = [a[k % len(a)], b[k], b[(k + 1) % seg], a[(k + 1) % len(a)]]; u = []; [u.append(x) for x in v if x not in u]; f = s.bm.faces.new(u); fs.append(f)
                for l in f.loops:
                    c = l.vert.co - V(loc); p = (c.x, c.y) if axis == 'Z' else (c.x, c.z) if axis == 'Y' else (c.y, c.z); l[s.uv].uv = (.5 + p[0] / r / 2 * uvs, .5 + p[1] / r / 2 * uvs)
        s.take(fs, m, True, uv=None); return fs

    def cyl(s, r, h, loc=(0, 0, 0), m='black', seg=20, axis='Z', bevel=0., r2=None):
        r2 = r if r2 is None else r2; p = [(r, -h / 2), (r2, h / 2)] if bevel <= 0 else [(r - bevel, -h / 2), (r, -h / 2 + bevel), (r2, h / 2 - bevel), (r2 - bevel, h / 2)]; return s.lathe(p, loc, m, seg, axis, smooth=True)

    def rod(s, a, b, r, m='chrome', seg=10, r2=None):
        a, b = V(a), V(b); d = b - a; q = d.to_track_quat('Z', 'Y').to_matrix().to_4x4(); s.stack.append(s.stack[-1] @ M.Translation(a) @ q); s.lathe([(r, 0), (r2 or r, d.length)], (0, 0, 0), m, seg); s.stack.pop()

    def tube(s, pts, r, m='rubber', seg=8, closed=False, smooth=3, caps=True):
        P = [V(p) for p in pts]
        if smooth > 1 and len(P) > 2:
            Q = []; n = len(P)
            for i in range(n if closed else n - 1):
                p0, p1, p2, p3 = (P[(i - 1) % n], P[i], P[(i + 1) % n], P[(i + 2) % n]) if closed else (P[max(i - 1, 0)], P[i], P[i + 1], P[min(i + 2, n - 1)])
                for k in range(smooth): t = k / smooth; Q.append(.5 * ((2 * p1) + (p2 - p0) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t + (3 * p1 - p0 - 3 * p2 + p3) * t ** 3))
            if not closed: Q.append(P[-1])
            P = Q
        n = len(P); up = V((0, 0, 1)); rings = []; fs = []; L = 0
        for i, p in enumerate(P):
            d = ((P[(i + 1) % n] - P[i - 1]) if closed else (P[min(i + 1, n - 1)] - P[max(i - 1, 0)])).normalized(); a = d.cross(up)
            if a.length < .05: a = d.cross(V((1, 0, 0)))
            a.normalize(); b = d.cross(a); up = -b if b.length > 0 else up; rr = r(i / (n - 1)) if callable(r) else r; rings.append([s.bm.verts.new(p + (a * math.cos(2 * PI * k / seg) + b * math.sin(2 * PI * k / seg)) * rr) for k in range(seg)])
        for i in range(n if closed else n - 1):
            a, b = rings[i], rings[(i + 1) % n]; l2 = L + (P[(i + 1) % n] - P[i]).length
            for k in range(seg):
                f = s.bm.faces.new([a[k], a[(k + 1) % seg], b[(k + 1) % seg], b[k]]); fs.append(f)
                for l, uv in zip(f.loops, ((k / seg, L), ((k + 1) / seg, L), ((k + 1) / seg, l2), (k / seg, l2))): l[s.uv].uv = uv
            L = l2
        if not closed and caps: fs += [s.bm.faces.new(rings[0][::-1]), s.bm.faces.new(rings[-1])]
        s.take(fs, m, True, uv=None); bmesh.ops.recalc_face_normals(s.bm, faces=fs); return fs

    def plate(s, outline, depth, m='satin', bevel=.0, seg=3, z=0., m2=None, top=None, uvs=1.):
        """A flat shape cut from an outline in the XZ plane, thickness along Y (front at -Y), edges rounded. top: material of the front face."""
        old = set(s.bm.faces); vs = [s.bm.verts.new((x, 0, y + z)) for x, y in outline]; f = s.bm.faces.new(vs); f.normal_update()
        if f.normal.y > 0: f.normal_flip()
        r = bmesh.ops.extrude_face_region(s.bm, geom=[f]); nv = [g for g in r['geom'] if isinstance(g, bmesh.types.BMVert)]
        for v in vs: v.co.y = depth / 2
        for v in nv: v.co.y = -depth / 2
        if not f.is_valid: f = None
        fs = [f for f in s.bm.faces if f not in old]; bmesh.ops.recalc_face_normals(s.bm, faces=fs)
        if bevel > 0:
            es = [e for e in {e for f in fs for e in f.edges} if abs(e.verts[0].co.y - e.verts[1].co.y) < 1e-6 and len(e.link_faces) == 2 and abs(e.link_faces[0].normal.dot(e.link_faces[1].normal)) < .7]; bmesh.ops.bevel(s.bm, geom=es, offset=bevel, segments=seg, affect='EDGES', profile=.5, clamp_overlap=True)
        fs = [f for f in s.bm.faces if f not in old]; s.take(fs, m, True, 'box', uvs)
        for f in fs:
            f.normal_update()
            if len(f.verts) > 8: f.smooth = False
            if top and f.normal.y < -.6: f.material_index = s.mi(top)
        return fs

    def ngon(s, pts, m, uv=((0, 0), (1, 0), (1, 1), (0, 1))):
        """A single flat face with its own picture coordinates (labels, screens, prints)."""
        f = s.bm.faces.new([s.bm.verts.new(p) for p in pts])
        for l, q in zip(f.loops, uv): l[s.uv].uv = q
        s.take([f], m, False, uv=None); return f

    def label(s, w, h, loc, m='stencil', face='-Y', uv=(0, 0, 1, 1), tilt=0.):
        a, b, c, d = uv; x, y, z = loc; q = ((a, b), (c, b), (c, d), (a, d)); ct, st = math.cos(tilt), math.sin(tilt); R = lambda p, r: (p * ct - r * st, p * st + r * ct); C = [R(-w / 2, -h / 2), R(w / 2, -h / 2), R(w / 2, h / 2), R(-w / 2, h / 2)]
        if face == '-Y': P = [(x + p, y, z + r) for p, r in C]
        elif face == 'Y': P = [(x - p, y, z + r) for p, r in C]
        elif face == 'X': P = [(x, y + p, z + r) for p, r in C]
        elif face == '-X': P = [(x, y - p, z + r) for p, r in C]
        else: P = [(x + p, y + r, z) for p, r in C]
        return s.ngon(P, m, q)

    def build(s, coll=None, parent=None, sharp=.7):
        me = bpy.data.meshes.new(s.name); s.bm.normal_update()
        for e in s.bm.edges:
            if len(e.link_faces) == 2 and e.calc_face_angle(0) > sharp: e.smooth = False
        s.bm.to_mesh(me); s.bm.free(); [me.materials.append(mat(m)) for m in s.mats]; o = bpy.data.objects.new(s.name, me); (coll or bpy.context.scene.collection).objects.link(o); o.location = s.at
        if parent: o.parent = parent
        for n, p, r in s.marks: e = bpy.data.objects.new(s.name + '.' + n if bpy.data.objects.get(n) else n, None); e.empty_display_size = .05; e['mark'] = n; (coll or bpy.context.scene.collection).objects.link(e); e.location = p; e.rotation_euler = r; e.parent = o
        for k in s.kids: k.build(coll, o, sharp)
        return o


def fresh(name):
    """Removes the last version of a model."""
    c = bpy.data.collections.get(name)
    if c:
        for o in list(c.objects): bpy.data.objects.remove(o, do_unlink=True)
        bpy.data.collections.remove(c)
    c = bpy.data.collections.new(name); bpy.context.scene.collection.children.link(c); return c


def frame(o, dist=2.2, az=-35, el=18):
    """Turns the view of the visible window to what was just made."""
    if not LIVE: return
    for a in bpy.context.screen.areas:
        if a.type == 'VIEW_3D':
            sp = a.spaces.active; sp.shading.type = 'MATERIAL' if sp.shading.type != 'MATERIAL' else sp.shading.type; r = sp.region_3d; B = [o.matrix_world @ V(b) for b in o.bound_box]; c = sum(B, V()) / 8; d = max((b - c).length for b in B); r.view_location = c; r.view_distance = d * dist; r.view_rotation = (M.Rotation(math.radians(az), 4, 'Z') @ M.Rotation(math.radians(90 - el), 4, 'X')).to_quaternion(); r.view_perspective = 'PERSP'
    bpy.context.view_layer.update()


def out(name, coll):
    """Writes one model for Unity. Names of marks come back without the numbers Blender adds."""
    bpy.ops.object.select_all(action='DESELECT')
    for o in coll.objects: o.select_set(True)
    ren = []
    for o in coll.objects:
        if 'mark' in o: ren.append((o, o.name));
    for o, _ in ren:
        other = bpy.data.objects.get(o['mark'])
        if other and other is not o: other.name = other.name + '_x'
        o.name = o['mark']
    bpy.ops.export_scene.fbx(filepath=f'{OUT}/{name}.fbx', use_selection=True, object_types={'MESH', 'EMPTY'}, apply_unit_scale=True, apply_scale_options='FBX_SCALE_ALL', bake_space_transform=True, axis_forward='-Z', axis_up='Y', mesh_smooth_type='EDGE', use_tspace=False, add_leaf_bones=False, bake_anim=False)
    n = sum(len(p.vertices) - 2 for o in coll.objects if o.type == 'MESH' for p in o.data.polygons); print(name, 'triangles', n, 'materials', len({m.name for o in coll.objects if o.type == 'MESH' for m in o.data.materials}))
    for o, was in ren: o.name = name + '.' + o['mark']


def shot(path, w=1400, h=1000, objs=None, az=-35, el=15, dist=2.4, lens=50):
    """A quick picture to judge the model by (in the cloud, where nobody waits for the window)."""
    if LIVE: return
    sc = bpy.context.scene; cam = bpy.data.objects.get('eye') or bpy.data.objects.new('eye', bpy.data.cameras.new('eye'))
    if cam.name not in sc.collection.objects: sc.collection.objects.link(cam)
    B = [o.matrix_world @ V(b) for o in objs if o.type == 'MESH' for b in o.bound_box]; lo = V(map(min, zip(*B))); hi = V(map(max, zip(*B))); c = (lo + hi) / 2; d = (hi - lo).length / 2; a, e = math.radians(az), math.radians(el); cam.location = c + V((math.sin(a) * math.cos(e), -math.cos(a) * math.cos(e), math.sin(e))) * d * dist * lens / 35; cam.rotation_euler = (c - cam.location).to_track_quat('-Z', 'Y').to_euler(); cam.data.lens = lens; sc.camera = cam
    for n, l, p, s in (('key', (3, -4, 5), 420, 2.5), ('rim', (-4, 3, 3.5), 380, 1.5), ('fill', (-4, -4, 1.5), 90, 4)):
        L = bpy.data.objects.get(n)
        if not L: L = bpy.data.objects.new(n, bpy.data.lights.new(n, 'AREA')); sc.collection.objects.link(L)
        L.data.energy = p * d * d; L.data.size = s * d; L.location = c + V(l) * d * .8; L.rotation_euler = (c - L.location).to_track_quat('-Z', 'Y').to_euler()
    w0 = sc.world or bpy.data.worlds.new('w'); sc.world = w0; w0.use_nodes = True; bg = next((x for x in w0.node_tree.nodes if x.type == 'BACKGROUND'), None)
    if bg: bg.inputs[0].default_value = (.16, .17, .19, 1); bg.inputs[1].default_value = .6
    hidden = [o for o in sc.objects if o.type in ('MESH',) and o not in objs and not o.hide_render]; [setattr(o, 'hide_render', True) for o in hidden]
    sc.render.engine = 'CYCLES' if not LIVE else 'BLENDER_EEVEE' if 'BLENDER_EEVEE' in [e.identifier for e in bpy.types.RenderSettings.bl_rna.properties['engine'].enum_items] else 'BLENDER_EEVEE_NEXT'; sc.cycles.samples = 24; sc.cycles.use_denoising = True; sc.render.resolution_x = w; sc.render.resolution_y = h; sc.render.image_settings.file_format = 'JPEG'; sc.render.filepath = path; sc.view_settings.view_transform = 'AgX'; bpy.ops.render.render(write_still=True); [setattr(o, 'hide_render', False) for o in hidden]


for n in ('Cube', 'Light', 'Camera'):
    if bpy.data.objects.get(n): bpy.data.objects.remove(bpy.data.objects[n], do_unlink=True)
