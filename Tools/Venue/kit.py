"""Venue: a small modelling kit for Blender. Everything is written in the game's own axes (x right, y up, z forward, metres);
the kit turns it for Blender's window and writes the same meshes out for Unity (.dsm: meshes, .json: what stands where)."""
import bpy, json, math, os, struct, contextlib, random
import numpy as np
from mathutils import Matrix, Vector
from mathutils.geometry import tessellate_polygon
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.realpath(HERE + '/../..'); ART = ROOT + '/Assets/DS/Art/Venue'
if 'LIB' not in globals(): LIB = {}          # part name -> Geo
S = np.array([[1, 0, 0, 0], [0, 0, 1, 0], [0, 1, 0, 0], [0, 0, 0, 1]], float)     # game axes <-> Blender axes
rad = math.radians; R = random.Random(7)

# ---------------------------------------------------------------- state
class St: mod = None; geo = None; M = np.eye(4); nodes = []; extra = {}; own = []; room = ''; uvo = (0, 0)
def T(x=0, y=0, z=0, ry=0, s=1, rx=0, rz=0):
    c, n = math.cos(rad(ry)), math.sin(rad(ry)); Y = np.array([[c, 0, n], [0, 1, 0], [-n, 0, c]])
    c, n = math.cos(rad(rx)), math.sin(rad(rx)); X = np.array([[1, 0, 0], [0, c, -n], [0, n, c]])
    c, n = math.cos(rad(rz)), math.sin(rad(rz)); Z = np.array([[c, -n, 0], [n, c, 0], [0, 0, 1]])
    m = np.eye(4); m[:3, :3] = Y @ X @ Z @ np.diag([s] * 3 if np.isscalar(s) else s); m[:3, 3] = (x, y, z); return m
@contextlib.contextmanager
def at(*a, **k):
    o = St.M; St.M = o @ T(*a, **k)
    try: yield
    finally: St.M = o

class Geo:
    def __init__(s): s.by = {}
    def add(s, mat, V, N, UV, F):
        V = np.asarray(V, float).reshape(-1, 3); N = np.asarray(N, float).reshape(-1, 3); UV = np.asarray(UV, float).reshape(-1, 2); F = np.asarray(F, int).reshape(-1, 3)
        if len(F) == 0: return
        M = St.M; V = V @ M[:3, :3].T + M[:3, 3]; I = np.linalg.inv(M[:3, :3]); N = N @ I; N /= np.maximum(np.linalg.norm(N, axis=1, keepdims=True), 1e-9)
        c = np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]]); keep = np.linalg.norm(c, axis=1) > 1e-12; F = F[keep]; c = c[keep]
        flip = np.einsum('ij,ij->i', c, N[F].mean(1)) < 0; F[flip] = F[flip][:, [0, 2, 1]]
        s.by.setdefault(mat, []).append((V, N, UV + np.array(St.uvo), F))
    def done(s):
        out = {}
        for m, ch in s.by.items():
            o = 0; Fs = []
            for V, N, U, F in ch: Fs.append(F + o); o += len(V)
            out[m] = [np.concatenate([c[k] for c in ch]) for k in range(3)] + [np.concatenate(Fs)]
        return out
    def tris(s): return sum(len(c[3]) for ch in s.by.values() for c in ch)
    def bounds(s):
        V = np.concatenate([c[0] for ch in s.by.values() for c in ch]); return V.min(0), V.max(0)

# ---------------------------------------------------------------- Blender side
MATS = globals().get('MATS', {})
def mats(d): MATS.update(d)
def bmat(name):
    m = bpy.data.materials.get('v_' + name)
    if m: return m
    m = bpy.data.materials.new('v_' + name); m.use_nodes = True; d = MATS.get(name, {}); nt = m.node_tree; b = nt.nodes['Principled BSDF']; t = d.get('tint', [.5, .5, .5]); lin = [c ** 2.2 for c in t]
    m.diffuse_color = (*lin, 1); b.inputs['Base Color'].default_value = (*lin, 1); b.inputs['Metallic'].default_value = d.get('metal', 0); b.inputs['Roughness'].default_value = 1 - (d.get('smooth', [.3, .3])[0] + d.get('smooth', [.3, .3])[1]) / 2
    if name.startswith('L.'):
        g, k = name.split('.')[1:]; c = kelvin_rgb(int(k)) if int(k) > 1000 else [(.1, 1, .2), (1, .1, .05), (1, .6, .05), (.1, .4, 1)][(int(k) - 1) % 4]; m.diffuse_color = (*c, 1); b.inputs['Emission Color'].default_value = (*c, 1); b.inputs['Emission Strength'].default_value = 4; return m
    f = tex_file(d.get('tex'), '_d') if d.get('tex') else None
    if f:
        i = nt.nodes.new('ShaderNodeTexImage'); i.image = bpy.data.images.load(f, check_existing=True); mp = nt.nodes.new('ShaderNodeMapping'); uv = nt.nodes.new('ShaderNodeTexCoord'); q = d.get('size', 1); q = q if isinstance(q, (list, tuple)) else (q, q)
        mp.inputs['Scale'].default_value = (1 / q[0], 1 / q[1], 1); nt.links.new(uv.outputs['UV'], mp.inputs[0]); nt.links.new(mp.outputs[0], i.inputs[0]); mx = nt.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.blend_type = 'MULTIPLY'; mx.inputs[0].default_value = 1
        nt.links.new(i.outputs[0], mx.inputs[6]); mx.inputs[7].default_value = (*lin, 1); nt.links.new(mx.outputs[2], b.inputs['Base Color'])
        if d.get('alpha') == 'clip': nt.links.new(i.outputs[1], b.inputs['Alpha'])
        nt.nodes.active = i
    if d.get('emit'): e = d['emit']; b.inputs['Emission Color'].default_value = (*[c ** 2.2 for c in e[:3]], 1); b.inputs['Emission Strength'].default_value = 3
    if d.get('alpha') == 'glass': b.inputs['Alpha'].default_value = .25
    return m
def tex_file(t, k):
    for r in ('/Tex/', '/Prop/', '/Cards/', '/Tex/4k/'):
        for e in ('.jpg', '.png'):
            f = ART + r + t + k + e
            if os.path.exists(f): return f
def bmesh_of(name, geo):
    me = bpy.data.meshes.new(name); V = []; N = []; U = []; F = []; mi = []; o = 0
    for k, (m, (v, n, u, f)) in enumerate(geo.done().items()):
        me.materials.append(bmat(m)); V.append(v); N.append(n); U.append(u); F.append(f[:, [0, 2, 1]] + o); mi.append(np.full(len(f), k)); o += len(v)
    if not V: return me
    V = np.concatenate(V)[:, [0, 2, 1]]; N = np.concatenate(N)[:, [0, 2, 1]]; U = np.concatenate(U); F = np.concatenate(F); mi = np.concatenate(mi)
    me.vertices.add(len(V)); me.vertices.foreach_set('co', V.astype(np.float32).ravel()); me.loops.add(len(F) * 3); me.loops.foreach_set('vertex_index', F.ravel().astype(np.int32)); me.polygons.add(len(F)); me.polygons.foreach_set('loop_start', np.arange(0, len(F) * 3, 3, dtype=np.int32))
    me.polygons.foreach_set('material_index', mi.astype(np.int32)); uv = me.uv_layers.new(name='UVMap'); uv.data.foreach_set('uv', U[F.ravel()].astype(np.float32).ravel()); me.update(calc_edges=True); me.validate()
    try: me.normals_split_custom_set_from_vertices(N.astype(np.float32).tolist())
    except Exception: pass
    return me
def col(name, hide=False):
    c = bpy.data.collections.get(name)
    if not c: c = bpy.data.collections.new(name); bpy.context.scene.collection.children.link(c)
    return c
def redraw():
    try: bpy.ops.wm.redraw_timer(type='DRAW_WIN_SWAP', iterations=1)
    except Exception: pass

# ---------------------------------------------------------------- modules, objects, parts
def module(name):
    """Starts a module afresh: whatever it made before goes away."""
    St.mod = name; St.nodes = []; St.extra = {'lights': [], 'spots': [], 'zones': [], 'empties': []}; St.own = []; St.M = np.eye(4); St.uvo = (0, 0); c = col('V_' + name)
    for o in list(c.objects): bpy.data.objects.remove(o, do_unlink=True)
def show(o, m): o.matrix_world = Matrix((S @ m @ S).tolist()); col('V_' + St.mod).objects.link(o)
@contextlib.contextmanager
def obj(name, room=None, col='mesh', layer='Prop', kind='', args=None, pivot=None, shadow=True):
    """One object in the world. pivot: (x, y, z, ry) it turns around, for doors."""
    old, oM = St.geo, St.M; g = St.geo = Geo(); piv = T(*pivot[:3], ry=pivot[3] if len(pivot) > 3 else 0) if pivot else np.eye(4)
    if pivot: St.M = np.eye(4)                          # inside, coordinates are the door's own
    try: yield g
    finally: St.geo, St.M = old, oM
    if not g.by: return
    if pivot: piv = St.M @ piv
    n = '%s_%s' % (St.mod, name); St.own.append((n, g)); node(n, n, piv, room, col, layer, kind, args, shadow); o = bpy.data.objects.new(n, bmesh_of(n, g)); show(o, piv); redraw()
@contextlib.contextmanager
def part(name):
    """A thing that is used many times."""
    old, oM, ou = St.geo, St.M, St.uvo; g = St.geo = Geo(); St.M = np.eye(4); St.uvo = (0, 0)
    try: yield g
    finally: St.geo, St.M, St.uvo = old, oM, ou
    LIB[name] = g; me = bpy.data.meshes.get('p_' + name)
    if me: bpy.data.meshes.remove(me)
def pmesh(name): return bpy.data.meshes.get('p_' + name) or bmesh_of('p_' + name, LIB[name])
def node(n, mesh, m, room, col, layer, kind, args, shadow):
    m = np.asarray(m); s = np.linalg.norm(m[:3, :3], axis=0); r = m[:3, :3] / s; q = Matrix(r.tolist()).to_quaternion()
    St.nodes.append(dict(n=n, m=mesh, p=[round(float(v), 5) for v in m[:3, 3]], r=[round(v, 6) for v in (q.x, q.y, q.z, q.w)], s=[round(float(v), 5) for v in s], room=room or St.room, col=col, layer=layer, kind=kind, args=json.dumps(args) if args else '', shadow=bool(shadow)))
def put(name, x, y, z, ry=0, s=1, room=None, col='box', layer='Prop', kind='', args=None, rx=0, rz=0, shadow=True):
    if name not in LIB: print('no part', name); return
    m = St.M @ T(x, y, z, ry, s, rx, rz); node(name, name, m, room, col, layer, kind, args, shadow); o = bpy.data.objects.new(name, pmesh(name)); show(o, m)
def jit(a): return R.uniform(-a, a)

# ---------------------------------------------------------------- things that are not meshes
def P3(x, y, z): return [round(float(v), 4) for v in (St.M @ np.array([x, y, z, 1]))[:3]]
def yaw(ry): f = St.M[:3, :3] @ np.array([math.sin(rad(ry)), 0, math.cos(rad(ry))]); return round(math.degrees(math.atan2(f[0], f[2])), 2)
def light(name, kind, x, y, z, group, lumen, kelvin=4000, rng=8, aim=(0, -1, 0), size=(.1, .1), angle=60, inner=50, shadow=False, room=None, colour=None):
    d = St.M[:3, :3] @ np.array(aim, float); d /= np.linalg.norm(d)
    St.extra['lights'].append(dict(n=name, kind=kind, p=P3(x, y, z), d=[round(float(v), 4) for v in d], group=group, lumen=lumen, kelvin=kelvin, range=rng, size=list(size), angle=angle, inner=inner, shadow=shadow, room=room or St.room, colour=list(colour) if colour else []))
    L = bpy.data.lights.new(name, 'SPOT' if kind == 'spot' else 'AREA' if kind in ('rect', 'tube') else 'POINT'); L.energy = lumen / 100; L.color = kelvin_rgb(kelvin) if not colour else colour
    if kind == 'spot': L.spot_size = rad(angle)
    if kind in ('rect', 'tube'): L.shape = 'RECTANGLE'; L.size = max(size[0], .02); L.size_y = max(size[1], .02)
    o = bpy.data.objects.new(name, L); p = P3(x, y, z); o.location = (p[0], p[2], p[1]); o.rotation_euler = Vector((d[0], d[2], d[1])).to_track_quat('-Z', 'Y').to_euler(); col('V_' + St.mod).objects.link(o)
def kelvin_rgb(k):
    t = k / 100; r = 1 if t <= 66 else min(1, 1.292 * (t - 60) ** -.1332); g = min(1, .39 * math.log(t) - .632) if t <= 66 else min(1, 1.1299 * (t - 60) ** -.0755); b = 1 if t >= 66 else 0 if t <= 19 else min(1, .5432 * math.log(t - 10) - 1.1963); return (max(r, 0) ** 2.2, max(g, 0) ** 2.2, max(b, 0) ** 2.2)
def spot(place, x, y, z, ry=0, pose='stand', only='', look=None):
    St.extra['spots'].append(dict(place=place, p=P3(x, y, z), ry=yaw(ry), pose=pose, only=only, look=P3(*look) if look else []))
    e = bpy.data.objects.new('spot_' + place, None); e.empty_display_type = 'SINGLE_ARROW'; e.empty_display_size = .4; p = P3(x, y, z); e.location = (p[0], p[2], p[1]); a = yaw(ry); e.rotation_euler = Vector((math.sin(rad(a)), math.cos(rad(a)), 0)).to_track_quat('Z', 'Y').to_euler(); col('V_' + St.mod).objects.link(e)
def zone(place, x0, x1, y0, y1, z0, z1, echo='small', quiet=0): St.extra['zones'].append(dict(place=place, lo=[x0, y0, z0], hi=[x1, y1, z1], echo=echo, quiet=quiet))
def empty(name, x, y, z, ry=0, parent=''): St.extra['empties'].append(dict(n=name, p=P3(x, y, z), ry=yaw(ry), parent=parent))

# ---------------------------------------------------------------- writing out
def write_dsm(path, geos):
    head = []; blob = []; off = 0
    for n, g in geos:
        d = g.done(); V = np.concatenate([v[0] for v in d.values()]); N = np.concatenate([v[1] for v in d.values()]); U = np.concatenate([v[2] for v in d.values()]); subs = []; F = []; o = 0; st = 0
        for m, (v, _, _, f) in d.items(): F.append(f + o); subs.append(dict(mat=m, start=st, count=len(f) * 3)); st += len(f) * 3; o += len(v)
        F = np.concatenate(F).astype('<u4').ravel(); b = V.astype('<f4').tobytes() + N.astype('<f4').tobytes() + U.astype('<f4').tobytes() + F.tobytes(); head.append(dict(name=n, verts=len(V), idx=len(F), at=off, subs=subs)); off += len(b); blob.append(b)
    h = json.dumps(dict(meshes=head)).encode(); os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path + '.tmp', 'wb') as f: f.write(b'DSM1' + struct.pack('<i', len(h)) + h); [f.write(b) for b in blob]
    os.replace(path + '.tmp', path)
def finish(parts=False):
    """Writes the module. parts=True: it is a library, so its things go out as parts."""
    own = [(n, LIB[n]) for n in PARTS_OF.get(St.mod, [])] if parts else St.own
    if own: write_dsm(ART + '/Mesh/%s.dsm' % St.mod, own)
    if not parts: json.dump(dict(nodes=St.nodes, **St.extra), open(ART + '/Mesh/%s.json' % St.mod, 'w'), indent=None)
    print(St.mod, len(own), 'meshes', sum(g.tris() for _, g in own), 'triangles', len(St.nodes), 'nodes')
PARTS_OF = globals().get('PARTS_OF', {})

# ---------------------------------------------------------------- shapes
def boxuv(V, N):
    a = np.abs(N); k = np.argmax(a, axis=1); U = np.empty((len(V), 2)); U[k == 0] = V[k == 0][:, [2, 1]]; U[k == 1] = V[k == 1][:, [0, 2]]; U[k == 2] = V[k == 2][:, [0, 1]]; return U
def quad(mat, a, b, c, d, n=None, uv=None):
    V = np.array([a, b, c, d], float); n = np.cross(V[1] - V[0], V[2] - V[0]) if n is None else np.asarray(n, float); n = n / np.linalg.norm(n); N = np.tile(n, (4, 1)); St.geo.add(mat, V, N, boxuv(V, N) if uv is None else uv, [[0, 1, 2], [0, 2, 3]])
AX = [(np.array(n, float), np.array(u, float), np.array(v, float)) for n, u, v in (((1, 0, 0), (0, 0, 1), (0, 1, 0)), ((-1, 0, 0), (0, 0, 1), (0, 1, 0)), ((0, 1, 0), (1, 0, 0), (0, 0, 1)), ((0, -1, 0), (1, 0, 0), (0, 0, 1)), ((0, 0, 1), (1, 0, 0), (0, 1, 0)), ((0, 0, -1), (1, 0, 0), (0, 1, 0)))]
def box(mat, x, y, z, w, h, d, b=.004, top=None, ry=0, front=None, skip=''):
    """x, z: middle; y: underside. b: chamfer. top, front (-z): other materials there. skip: faces to leave out, from 'xXyYzZ' (small = minus side)."""
    if ry:
        with at(x, y, z, ry): return box(mat, 0, 0, 0, w, h, d, b, top, 0, front, skip)
    H = np.array([w, h, d]) / 2; C = np.array([x, y + h / 2, z]); b = min(b, H.min() * .49); V = []; N = []; idx = {}
    for fi, (n, u, v) in enumerate(AX):
        for su, sv in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
            p = n * H.dot(np.abs(n)) + u * su * (H.dot(u) - b) + v * sv * (H.dot(v) - b); idx[(fi, tuple(np.sign(np.round(p, 9)).astype(int)))] = len(V); V.append(C + p); N.append(n)
    V = np.array(V); N = np.array(N); U = boxuv(V, N); names = 'XxYyZz'; m = lambda fi: top if fi == 2 and top else front if fi == 5 and front else mat
    for fi in range(6):
        if names[fi] in skip: continue
        i = [fi * 4, fi * 4 + 1, fi * 4 + 2, fi * 4 + 3]; St.geo.add(m(fi), V[i], N[i], U[i], [[0, 1, 2], [0, 2, 3]])
    if b < 1e-4 or skip == 'xXyYzZ': return
    ev, en, eu, ef = [], [], [], []
    for a in range(3):                                   # 12 edges: between faces on axes j and k, running along a
        j, k = [q for q in range(3) if q != a]
        for sj in (1, -1):
            for sk in (1, -1):
                fj = j * 2 + (0 if sj > 0 else 1); fk = k * 2 + (0 if sk > 0 else 1)
                if names[fj] in skip or names[fk] in skip: continue
                o = len(ev)
                for sa in (-1, 1):
                    g = [0, 0, 0]; g[a] = sa; g[j] = sj; g[k] = sk; g = tuple(g)
                    for f in (fj, fk): i = idx[(f, g)]; ev.append(V[i]); en.append(N[i]); eu.append(boxuv(V[i:i + 1], N[fj * 4:fj * 4 + 1])[0])
                ef += [[o, o + 1, o + 3], [o, o + 3, o + 2]]
    for sx in (1, -1):
        for sy in (1, -1):
            for sz in (1, -1):
                fs = [0 if sx > 0 else 1, 2 if sy > 0 else 3, 4 if sz > 0 else 5]
                if any(names[f] in skip for f in fs): continue
                o = len(ev)
                for f in fs: i = idx[(f, (sx, sy, sz))]; ev.append(V[i]); en.append(N[i]); eu.append(U[i])
                ef.append([o, o + 1, o + 2])
    if ef: St.geo.add(mat, ev, en, eu, ef)
def rbox(mat, x, y, z, w, h, d, r=.03, k=3, puff=0, ry=0):
    """A box with round edges: plastic, porcelain, cushions (puff swells the faces)."""
    if ry:
        with at(x, y, z, ry): return rbox(mat, 0, 0, 0, w, h, d, r, k, puff)
    H = np.array([w, h, d]) / 2; r = min(r, H.min() * .999); C = np.array([x, y + h / 2, z]); I = H - r
    for n, u, v in AX:
        def line(L):
            t = [-L - r + r * (1 - math.cos(q / k * math.pi / 2)) if q <= k else 0 for q in range(k + 1)]; t[-1] = -L; mid = list(np.linspace(-L, L, 5 if puff else 2))[1:-1]; return np.array(t + mid + [-q for q in reversed(t)])
        lu, lv = line(I.dot(u)), line(I.dot(v)); A, B = np.meshgrid(lu, lv, indexing='ij'); A = A.ravel()[:, None]; B = B.ravel()[:, None]; hn = H.dot(np.abs(n)); p = n * hn + u * A + v * B
        q = np.clip(p, -I, I); e = p - q; L = np.linalg.norm(e, axis=1, keepdims=True); N = np.where(L > 1e-9, e / np.maximum(L, 1e-9), n); V = q + N * r
        if puff: t = np.cos(np.clip(A / H.dot(u), -1, 1) * math.pi / 2) * np.cos(np.clip(B / H.dot(v), -1, 1) * math.pi / 2); V = V + n * puff * t; N = N - (u * -np.sin(np.clip(A / H.dot(u), -1, 1) * math.pi / 2) + v * -np.sin(np.clip(B / H.dot(v), -1, 1) * math.pi / 2)) * puff * 4; N /= np.linalg.norm(N, axis=1, keepdims=True)
        nu, nv = len(lu), len(lv); F = [[i * nv + j, (i + 1) * nv + j, (i + 1) * nv + j + 1] for i in range(nu - 1) for j in range(nv - 1)] + [[i * nv + j, (i + 1) * nv + j + 1, i * nv + j + 1] for i in range(nu - 1) for j in range(nv - 1)]
        St.geo.add(mat, V + C, N, np.hstack([A, B]) + np.array([C.dot(u), C.dot(v)]), F)
def lathe(mat, prof, x=0, y=0, z=0, n=20, axis='y', sharp=40, a0=0, a1=360):
    """prof: (radius, height) from bottom to top along the outside."""
    p = np.array(prof, float); d = np.diff(p, axis=0); L = np.linalg.norm(d, axis=1); keep = np.append(L > 1e-7, True); p = p[keep]; d = np.diff(p, axis=0); L = np.linalg.norm(d, axis=1); nn = np.stack([d[:, 1], -d[:, 0]], 1) / L[:, None]; rows = []; ln = np.append(0, np.cumsum(L))
    for i in range(len(d)):
        a = nn[i]; s = nn[i] + nn[i - 1] if i and nn[i].dot(nn[i - 1]) > math.cos(rad(sharp)) else a; e = nn[i] + nn[i + 1] if i + 1 < len(d) and nn[i].dot(nn[i + 1]) > math.cos(rad(sharp)) else a; rows.append(((p[i], s / np.linalg.norm(s), ln[i]), (p[i + 1], e / np.linalg.norm(e), ln[i + 1])))
    an = np.radians(np.linspace(a0, a1, n + 1)); c, s = np.cos(an), np.sin(an); V, N, U, F = [], [], [], []; rm = max(p[:, 0].max(), .01)
    for r in rows:
        o = len(V) * (n + 1)
        for (q, m, l) in r: V.append(np.stack([q[0] * c, np.full(n + 1, q[1]), q[0] * s], 1)); N.append(np.stack([m[0] * c, np.full(n + 1, m[1]), m[0] * s], 1)); U.append(np.stack([an * rm, np.full(n + 1, l)], 1))
        for k in range(n): F += [[o + k, o + k + 1, o + n + 1 + k + 1], [o + k, o + n + 1 + k + 1, o + n + 1 + k]]
    V, N, U = np.concatenate(V), np.concatenate(N), np.concatenate(U)
    if axis == 'x': V, N = V[:, [1, 0, 2]], N[:, [1, 0, 2]]
    if axis == 'z': V, N = V[:, [0, 2, 1]], N[:, [0, 2, 1]]
    St.geo.add(mat, V + np.array([x, y, z]), N, U, F)
def cyl(mat, x, y, z, r, h, n=20, b=.003, axis='y', r2=None):
    r2 = r if r2 is None else r2; b = min(b, h * .45, r * .9); lathe(mat, [(0, 0), (r - b, 0), (r, b), (r2, h - b), (max(r2 - b, 0), h), (0, h)], x, y, z, n, axis, 50)
def fillet(pts, r, k=5):
    pts = [np.array(p, float) for p in pts]; out = [pts[0]]
    for i in range(1, len(pts) - 1):
        a, b, c = pts[i - 1], pts[i], pts[i + 1]; u = a - b; v = c - b; lu, lv = np.linalg.norm(u), np.linalg.norm(v)
        if lu < 1e-6 or lv < 1e-6: continue
        u /= lu; v /= lv; q = min(r, lu * .49, lv * .49)
        if u.dot(v) < -.999 or q < 1e-4: out.append(b); continue
        for t in np.linspace(0, 1, k + 1): out.append((1 - t) ** 2 * (b + u * q) + 2 * t * (1 - t) * b + t * t * (b + v * q))
    out.append(pts[-1]); return out
def tube(mat, pts, r, n=10, bend=.05, caps=True, k=5):
    p = np.array(fillet(pts, bend, k) if len(pts) > 2 and bend else [np.array(q, float) for q in pts]); d = np.gradient(p, axis=0); d /= np.maximum(np.linalg.norm(d, axis=1, keepdims=True), 1e-9); up = np.array([0, 1, 0]) if abs(d[0][1]) < .9 else np.array([1, 0, 0]); a = np.cross(up, d[0]); a /= np.linalg.norm(a); V, N, U = [], [], []; l = 0; an = np.linspace(0, 2 * math.pi, n + 1)
    for i in range(len(p)):
        if i: l += np.linalg.norm(p[i] - p[i - 1]); a = a - d[i] * a.dot(d[i]); a /= np.linalg.norm(a)
        b = np.cross(d[i], a); q = np.cos(an)[:, None] * a + np.sin(an)[:, None] * b; V.append(p[i] + q * r); N.append(q); U.append(np.stack([an * r, np.full(n + 1, l)], 1))
    F = [[i * (n + 1) + j, i * (n + 1) + j + 1, (i + 1) * (n + 1) + j + 1] for i in range(len(p) - 1) for j in range(n)] + [[i * (n + 1) + j, (i + 1) * (n + 1) + j + 1, (i + 1) * (n + 1) + j] for i in range(len(p) - 1) for j in range(n)]
    St.geo.add(mat, np.concatenate(V), np.concatenate(N), np.concatenate(U), F)
    if caps:
        for i, s in ((0, -1), (-1, 1)): St.geo.add(mat, V[i], np.tile(d[i] * s, (n + 1, 1)), np.stack([np.cos(an) * r, np.sin(an) * r], 1), [[0, j, j + 1] for j in range(1, n - 1)])
def plate(mat, poly, y, up=True, holes=(), uvs=1):
    """A flat floor or ceiling from an outline of (x, z)."""
    rings = [poly] + list(holes); pts = [q for r in rings for q in r]; tri = tessellate_polygon([[Vector((q[0], q[1], 0)) for q in r] for r in rings]); V = np.array([[q[0], y, q[1]] for q in pts]); N = np.tile([0, 1 if up else -1, 0], (len(V), 1)); St.geo.add(mat, V, N, V[:, [0, 2]] * uvs, [list(t) for t in tri])
def slab(mat, poly, y0, y1, side=None, bottom=True):
    plate(mat, poly, y1)
    if bottom: plate(side or mat, poly, y0, False)
    for i in range(len(poly)):
        a, b = poly[i], poly[(i + 1) % len(poly)]; c = np.mean(poly, axis=0); n = np.array([b[1] - a[1], 0, a[0] - b[0]]); m = np.array([(a[0] + b[0]) / 2 - c[0], 0, (a[1] + b[1]) / 2 - c[1]]); n = n if n.dot(m) > 0 else -n; quad(side or mat, (a[0], y0, a[1]), (b[0], y0, b[1]), (b[0], y1, b[1]), (a[0], y1, a[1]), n)
def wall(A, B, p0, p1, y0, y1, t=.16, holes=(), reveal=None, ends=False, top=False):
    """A straight wall around the line p0-p1. A: material on the left of the line (seen from above, z away from you), B: on the right (None: not made). holes: (u0, u1, v0, v1) in metres along the line and in height."""
    p0, p1 = np.array(p0, float), np.array(p1, float); L = np.linalg.norm(p1 - p0); d = (p1 - p0) / L; n = np.array([-d[1], d[0]]); us = sorted({0, L, *[h[i] for h in holes for i in (0, 1)]}); vs = sorted({y0, y1, *[h[i] for h in holes for i in (2, 3)]}); us = [u for u in us if 0 <= u <= L]; vs = [v for v in vs if y0 <= v <= y1]
    pt = lambda u, v, s: (p0[0] + d[0] * u + n[0] * s, v, p0[1] + d[1] * u + n[1] * s)
    for i in range(len(us) - 1):
        for j in range(len(vs) - 1):
            cu, cv = (us[i] + us[i + 1]) / 2, (vs[j] + vs[j + 1]) / 2
            if any(h[0] < cu < h[1] and h[2] < cv < h[3] for h in holes): continue
            uv = [(us[i], vs[j]), (us[i + 1], vs[j]), (us[i + 1], vs[j + 1]), (us[i], vs[j + 1])]
            for m, s in ((A, 1), (B, -1)):
                if m: quad(m, pt(us[i], vs[j], s * t / 2), pt(us[i + 1], vs[j], s * t / 2), pt(us[i + 1], vs[j + 1], s * t / 2), pt(us[i], vs[j + 1], s * t / 2), (n[0] * s, 0, n[1] * s), uv)
    rm = reveal or A or B; D = np.array([d[0], 0, d[1]])
    for u0, u1, v0, v1 in holes:
        quad(rm, pt(u0, v0, -t / 2), pt(u0, v0, t / 2), pt(u0, v1, t / 2), pt(u0, v1, -t / 2), D); quad(rm, pt(u1, v0, -t / 2), pt(u1, v0, t / 2), pt(u1, v1, t / 2), pt(u1, v1, -t / 2), -D)
        quad(rm, pt(u0, v1, -t / 2), pt(u1, v1, -t / 2), pt(u1, v1, t / 2), pt(u0, v1, t / 2), (0, -1, 0)); quad(rm, pt(u0, v0, -t / 2), pt(u1, v0, -t / 2), pt(u1, v0, t / 2), pt(u0, v0, t / 2), (0, 1, 0))
    if ends: quad(rm, pt(0, y0, -t / 2), pt(0, y0, t / 2), pt(0, y1, t / 2), pt(0, y1, -t / 2), -D); quad(rm, pt(L, y0, -t / 2), pt(L, y0, t / 2), pt(L, y1, t / 2), pt(L, y1, -t / 2), D)
    if top: quad(rm, pt(0, y1, -t / 2), pt(L, y1, -t / 2), pt(L, y1, t / 2), pt(0, y1, t / 2), (0, 1, 0))
# --- round things: angles in degrees, 0 = +x, 90 = +z
CX, CZ = 1.0, 29.0
def pol(r, a, y=None): p = (CX + r * math.cos(rad(a)), CZ + r * math.sin(rad(a))); return p if y is None else (p[0], y, p[1])
def cwall(mat, r, a0, a1, y0, y1, holes=(), step=3, inward=True, thick=.2, reveal=None):
    an = sorted({*np.arange(a0, a1, step), a1, *[h[i] for h in holes for i in (0, 1)]}); vs = sorted({y0, y1, *[h[i] for h in holes for i in (2, 3)]}); s = -1 if inward else 1
    for i in range(len(an) - 1):
        for j in range(len(vs) - 1):
            ca, cv = (an[i] + an[i + 1]) / 2, (vs[j] + vs[j + 1]) / 2
            if any(h[0] < ca < h[1] and h[2] < cv < h[3] for h in holes): continue
            V = [pol(r, an[i], vs[j]), pol(r, an[i + 1], vs[j]), pol(r, an[i + 1], vs[j + 1]), pol(r, an[i], vs[j + 1])]; N = [(s * math.cos(rad(a)), 0, s * math.sin(rad(a))) for a in (an[i], an[i + 1], an[i + 1], an[i])]; St.geo.add(mat, V, N, [(rad(an[i]) * r, vs[j]), (rad(an[i + 1]) * r, vs[j]), (rad(an[i + 1]) * r, vs[j + 1]), (rad(an[i]) * r, vs[j + 1])], [[0, 1, 2], [0, 2, 3]])
    r2 = r + thick * (1 if inward else -1)
    for h in holes:
        for a, q in ((h[0], 1), (h[1], -1)): quad(reveal or mat, pol(r, a, h[2]), pol(r2, a, h[2]), pol(r2, a, h[3]), pol(r, a, h[3]), (-math.sin(rad(a)) * q, 0, math.cos(rad(a)) * q))
        quad(reveal or mat, pol(r, h[0], h[3]), pol(r, h[1], h[3]), pol(r2, h[1], h[3]), pol(r2, h[0], h[3]), (0, -1, 0))
def ring(mat, r0, r1, a0, a1, y, up=True, step=3):
    an = np.append(np.arange(a0, a1, step), a1); V, N, U, F = [], [], [], []; rm = (r0 + r1) / 2
    for i, a in enumerate(an):
        for r in (r0, r1): V.append(pol(r, a, y)); N.append((0, 1 if up else -1, 0)); U.append((rad(a) * rm, r))
        if i: o = i * 2; F += [[o - 2, o - 1, o + 1], [o - 2, o + 1, o]]
    St.geo.add(mat, V, N, U, F)
def tier(top, face, edge, r0, r1, a0, a1, y0, y1, step=3, b=.012, ends=True):
    """One step of the hall: tread, riser towards the middle, and a worn nosing between them."""
    ring(top, r0 + b, r1, a0, a1, y1, True, step); an = np.append(np.arange(a0, a1, step), a1); V, N, U, F = [], [], [], []
    for i, a in enumerate(an):
        c, s = math.cos(rad(a)), math.sin(rad(a)); l = rad(a) * r0
        for r, y, n, v in ((r0, y1 - b, (-c, 0, -s), 0), (r0 + b, y1, (0, 1, 0), .05)): V.append(pol(r, a, y)); N.append(n); U.append((l, v))
        if i: o = i * 2; F += [[o - 2, o - 1, o + 1], [o - 2, o + 1, o]]
    St.geo.add(edge, V, N, U, F); cwall(face, r0, a0, a1, y0, y1 - b, (), step)
    if ends:
        for a, q in ((a0, -1), (a1, 1)): quad(face, pol(r0, a, y0), pol(r1, a, y0), pol(r1, a, y1), pol(r0, a, y1), (-math.sin(rad(a)) * q, 0, math.cos(rad(a)) * q))
def curtain(mat, p0, p1, y0, y1, fold=.17, depth=.05, seed=1, rows=6):
    """Hanging cloth between two points (x, z): deep folds that open towards the floor."""
    q = np.random.RandomState(seed); p0, p1 = np.array(p0, float), np.array(p1, float); L = np.linalg.norm(p1 - p0); d = (p1 - p0) / L; n = np.array([-d[1], d[0]]); m = max(int(L / .022), 8); u = np.linspace(0, L, m + 1); ph = np.cumsum(q.uniform(.75, 1.3, m + 1)) / m * L / fold * 2 * math.pi; ys = np.linspace(y1, y0, rows + 1); V = []; U = []
    w = depth * (1 + .35 * np.sin(u * 1.7 + seed)); arc = np.append(0, np.cumsum(np.hypot(np.diff(u), np.diff(w * np.sin(ph)))))
    for y in ys: t = (y1 - y) / (y1 - y0); o = w * (.55 + .55 * t) * np.sin(ph + .35 * t * np.sin(u * 2.1)) + .02 * t * np.sin(u * .9 + seed); V.append(np.stack([p0[0] + d[0] * u + n[0] * o, np.full(m + 1, y), p0[1] + d[1] * u + n[1] * o], 1)); U.append(np.stack([arc, np.full(m + 1, y)], 1))
    G = np.array(V); du = np.gradient(G, axis=1); dv = np.gradient(G, axis=0); N = np.cross(du, dv); N /= np.linalg.norm(N, axis=2, keepdims=True); w = m + 1; F = [[i * w + j, i * w + j + 1, (i + 1) * w + j + 1] for i in range(rows) for j in range(m)] + [[i * w + j, (i + 1) * w + j + 1, (i + 1) * w + j] for i in range(rows) for j in range(m)]; St.geo.add(mat, G.reshape(-1, 3), N.reshape(-1, 3), np.array(U).reshape(-1, 2), F)
# --- printed paper, stickers, signs: rectangles out of one picture
ATLAS = {}
def atlas(name, f): ATLAS[name] = json.load(open(f))
def card(book, item, c, n, w, roll=0, h=None, lift=.0015, curl=0):
    """c: middle; n: the way it faces; w: width in metres; the height follows the picture."""
    q = ATLAS[book]; u0, v0, u1, v1, asp = q[item]; h = h or w / asp; n = np.array(n, float); n /= np.linalg.norm(n); up = np.array([0, 1, 0]) if abs(n[1]) < .9 else np.array([0, 0, 1]); r = np.cross(up, n); r /= np.linalg.norm(r); r = -r; up = np.cross(r, n); up = up if up.dot(np.array([0, 1, 0]) if abs(n[1]) < .9 else np.array([0, 0, 1])) > 0 else -up
    a = rad(roll); x = r * math.cos(a) + up * math.sin(a); y = -r * math.sin(a) + up * math.cos(a); c = np.array(c, float) + n * lift
    if not curl: quad(book, c - x * w / 2 - y * h / 2, c + x * w / 2 - y * h / 2, c + x * w / 2 + y * h / 2, c - x * w / 2 + y * h / 2, n, [(u0, v0), (u1, v0), (u1, v1), (u0, v1)]); return
    k = 5
    for i in range(k):
        t0, t1 = i / k, (i + 1) / k; f = lambda t: c - y * h / 2 + y * h * t + n * curl * (1 - t) ** 2.5; quad(book, f(t0) - x * w / 2, f(t0) + x * w / 2, f(t1) + x * w / 2, f(t1) - x * w / 2, n, [(u0, v0 + (v1 - v0) * t0), (u1, v0 + (v1 - v0) * t0), (u1, v0 + (v1 - v0) * t1), (u0, v0 + (v1 - v0) * t1)])

# ---------------------------------------------------------------- props that others made (CC0)
def load(i, tris=6000, split=False, scale=1, turn=0, name=None):
    """Brings a downloaded model in, thins it out if it is heavy, and keeps it as a part (or several)."""
    f = HERE + '/dl/%s/%s.fbx' % (i, i)
    if not os.path.exists(f): print('missing', i); return []
    was = set(bpy.data.objects); bpy.ops.import_scene.fbx(filepath=f); new = [o for o in bpy.data.objects if o not in was]; ms = [o for o in new if o.type == 'MESH' and '_LOD' not in o.name.upper().replace('_LOD0', '')]; bases = json.load(open(HERE + '/dl/%s/done' % i)); out = []; total = sum(len(o.data.polygons) * 2 for o in ms) or 1
    groups = [[o] for o in sorted(ms, key=lambda o: o.name)] if split else [ms]
    for k, g in enumerate(groups):
        geo = Geo(); lo = None; St.M = np.eye(4)
        for o in g:
            budget = tris if split else tris * len(o.data.polygons) * 2 / total
            if len(o.data.polygons) * 2 > budget * 1.15: m = o.modifiers.new('thin', 'DECIMATE'); m.ratio = max(.02, budget / (len(o.data.polygons) * 2)); m.use_collapse_triangulate = True
            e = o.evaluated_get(bpy.context.evaluated_depsgraph_get()); me = e.to_mesh(); me.calc_loop_triangles(); W = np.array(o.matrix_world); nl = len(me.loops)
            if nl == 0: continue
            co = np.empty(len(me.vertices) * 3, np.float32); me.vertices.foreach_get('co', co); co = co.reshape(-1, 3); li = np.empty(nl, np.int32); me.loops.foreach_get('vertex_index', li); cn = np.empty(nl * 3, np.float32); me.corner_normals.foreach_get('vector', cn); cn = cn.reshape(-1, 3); uv = np.zeros(nl * 2, np.float32)
            if me.uv_layers: me.uv_layers[0].data.foreach_get('uv', uv)
            uv = uv.reshape(-1, 2); tr = np.empty(len(me.loop_triangles) * 3, np.int32); me.loop_triangles.foreach_get('loops', tr); tr = tr.reshape(-1, 3); mi = np.empty(len(me.loop_triangles), np.int32); me.loop_triangles.foreach_get('material_index', mi)
            V = (co[li] @ W[:3, :3].T + W[:3, 3])[:, [0, 2, 1]] * scale; N = (cn @ np.linalg.inv(W[:3, :3]))[:, [0, 2, 1]]
            if turn: q = T(ry=turn)[:3, :3]; V = V @ q.T; N = N @ q.T
            for m in np.unique(mi):
                nm = o.material_slots[m].material.name if m < len(o.material_slots) and o.material_slots[m].material else i; nm = nm.split('.')[0]; b = nm if nm in bases else min(bases, key=lambda q: (nm.lower() not in q.lower() and q.lower() not in nm.lower(), abs(len(q) - len(nm)))) if bases else i
                t = tr[mi == m]; key = np.round(np.hstack([V, N, uv]), 5); w, first, inv = np.unique(key, axis=0, return_index=True, return_inverse=True); inv = inv.ravel(); used = np.unique(inv[t]); rm = np.full(len(w), -1); rm[used] = np.arange(len(used)); f0 = first[used]; geo.add('ph_' + b, V[f0], N[f0], uv[f0], rm[inv[t]]); MATS.setdefault('ph_' + b, dict(tex=b, size=1, tint=[1, 1, 1], smooth=[0, 1], maps=True, alpha='clip' if (tex_file(b, '_d') or '').endswith('.png') else ''))
            e.to_mesh_clear()
        if not geo.by: continue
        lo, hi = geo.bounds(); sh = np.array([-(lo[0] + hi[0]) / 2, -lo[1], -(lo[2] + hi[2]) / 2]); g2 = Geo(); g2.by = {m: [(v + sh, n, u, f) for v, n, u, f in ch] for m, ch in geo.by.items()}; nm = name or i; nm = nm if not split else '%s_%d' % (nm, k); LIB[nm] = g2; out.append((nm, [round(float(v), 2) for v in hi - lo], g2.tris()))
        old = bpy.data.meshes.get('p_' + nm)
        if old: bpy.data.meshes.remove(old)
    for o in new: bpy.data.objects.remove(o, do_unlink=True)
    return out

# ---------------------------------------------------------------- looking
def view(eye, target, lens=24):
    a = next(x for x in bpy.context.window.screen.areas if x.type == 'VIEW_3D'); r = a.spaces.active.region_3d; r.view_perspective = 'PERSP'; e = Vector((eye[0], eye[2], eye[1])); t = Vector((target[0], target[2], target[1])); r.view_rotation = (t - e).to_track_quat('-Z', 'Y'); r.view_distance = (t - e).length; r.view_location = t; a.spaces.active.lens = lens; a.spaces.active.clip_start = .05; redraw()
def look(kind='SOLID'):
    s = next(x for x in bpy.context.window.screen.areas if x.type == 'VIEW_3D').spaces.active; s.shading.type = kind; s.shading.color_type = 'TEXTURE'; s.shading.light = 'STUDIO'; s.shading.show_cavity = True; s.shading.show_shadows = False; s.overlay.show_floor = False; s.overlay.show_axis_x = s.overlay.show_axis_y = False; s.shading.show_backface_culling = True
def snap(name, eye, target, lens=20, w=1280, h=720, engine='BLENDER_WORKBENCH'):
    sc = bpy.context.scene; c = bpy.data.objects.get('snapcam') or bpy.data.objects.new('snapcam', bpy.data.cameras.new('snapcam'))
    if c.name not in sc.collection.objects: sc.collection.objects.link(c)
    c.location = (eye[0], eye[2], eye[1]); c.rotation_euler = Vector((target[0] - eye[0], target[2] - eye[2], target[1] - eye[1])).to_track_quat('-Z', 'Y').to_euler(); c.data.lens = lens; c.data.clip_start = .03; sc.camera = c; sc.render.engine = engine; sc.render.resolution_x = w; sc.render.resolution_y = h; sc.render.resolution_percentage = 100; sc.render.image_settings.file_format = 'JPEG'; sc.render.image_settings.quality = 85
    s = sc.display.shading; s.light = 'STUDIO'; s.color_type = 'TEXTURE'; s.show_cavity = True; s.cavity_type = 'BOTH'; s.show_shadows = False; s.show_backface_culling = True; sc.render.filepath = ROOT + '/Captures/venue_%s.jpg' % name; bpy.ops.render.render(write_still=True)
