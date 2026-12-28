"""Building blocks for the bus and the street, for scripts that run inside the visible Blender window.
Everything is written in the game's own axes, in metres: x along the street, y up, z towards the venue. The bus is built round its own centre, front at x = -7,
right-hand side (the doors) at z = +1.275, y = 0 on the road. Blender keeps (-x, -z, y); out() turns it back."""
import bpy, json, math, os, random, struct, sys, time
import numpy as np
ROOT = os.path.expanduser('~/vibecoding/DaySheet'); ART = ROOT + '/Assets/DS/Art/Set/'; HERE = ROOT + '/Tools/Set/Bus/'
sys.path.insert(0, HERE)
A = np.array; rnd = random.Random(7)
def tob(v): v = np.asarray(v, float); return np.stack([-v[..., 0], -v[..., 2], v[..., 1]], -1)
def tou(v): v = np.asarray(v, float); return np.stack([-v[..., 0], v[..., 2], -v[..., 1]], -1)

# ------------------------------------------------------------------ materials
from mats import MATS
def img(name, data=False):
    for d in ('BusTex', 'BusTex/4k', 'StreetTex', 'StreetTex/4k'):
        for e in ('.jpg', '.png'):
            f = ART + d + '/' + name + e
            if os.path.exists(f):
                i = bpy.data.images.load(f, check_existing=True); i.colorspace_settings.name = 'Non-Color' if data else 'sRGB'; return i
def mat(name):
    m = bpy.data.materials.get(name)
    if m: return m
    d = MATS[name]; m = bpy.data.materials.new(name); t = d['tint']; m.diffuse_color = (*[min(1, c * (.55 if d.get('tex') else 1)) for c in t[:3]], 1); m.roughness = 1 - d['smo'][1]; m.metallic = d.get('metal', 0) or 0
    m.use_nodes = True; T = m.node_tree; T.nodes.clear(); N = lambda k, **p: (lambda n: ([setattr(n, a, b) for a, b in p.items()], n)[1])(T.nodes.new(k)); L = T.links.new
    out = N('ShaderNodeOutputMaterial'); b = N('ShaderNodeBsdfPrincipled'); b.inputs['Metallic'].default_value = d.get('metal', 0) or 0; b.inputs['Roughness'].default_value = 1 - sum(d['smo'][:2]) / 2
    vc = N('ShaderNodeVertexColor', layer_name='Col'); mul = N('ShaderNodeMix', data_type='RGBA', blend_type='MULTIPLY'); mul.inputs[0].default_value = 1; L(vc.outputs[0], mul.inputs[7])
    if d.get('tex') and img(d['tex'] + '_d'):
        uv = N('ShaderNodeUVMap', uv_map='uv0'); mp = N('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (d['tile'],) * 2 + (1,); L(uv.outputs[0], mp.inputs[0])
        i = N('ShaderNodeTexImage', image=img(d['tex'] + '_d')); L(mp.outputs[0], i.inputs[0]); bw = N('ShaderNodeRGBToBW'); L(i.outputs[0], bw.inputs[0]); hs = N('ShaderNodeMix', data_type='RGBA'); hs.inputs[0].default_value = t[3]; L(bw.outputs[0], hs.inputs[6]); L(i.outputs[0], hs.inputs[7])
        tn = N('ShaderNodeMix', data_type='RGBA', blend_type='MULTIPLY'); tn.inputs[0].default_value = 1; tn.inputs[7].default_value = (*t[:3], 1); tn.clamp_result = False; L(hs.outputs[2], tn.inputs[6]); L(tn.outputs[2], mul.inputs[6])
        if img(d['tex'] + '_n', True): ni = N('ShaderNodeTexImage', image=img(d['tex'] + '_n', True)); L(mp.outputs[0], ni.inputs[0]); nm = N('ShaderNodeNormalMap', uv_map='uv0'); nm.inputs[0].default_value = d.get('n', 1); L(ni.outputs[0], nm.inputs[1]); L(nm.outputs[0], b.inputs['Normal'])
        if d.get('cut'): L(i.outputs[1], b.inputs['Alpha'])
    else: mul.inputs[6].default_value = (*t[:3], 1)
    L(mul.outputs[2], b.inputs['Base Color']); s = b.outputs[0]
    if d.get('glow'): g = d['glow']; b.inputs['Emission Color'].default_value = (*g[:3], 1); b.inputs['Emission Strength'].default_value = 1.5
    if d.get('glass'): q = (.34, .36, .37) if name == 'glass' else (.8, .82, .82); tr = N('ShaderNodeBsdfTransparent'); tr.inputs[0].default_value = (*q, 1); gl = N('ShaderNodeBsdfGlossy'); gl.inputs[1].default_value = .02; fr = N('ShaderNodeFresnel'); ms = N('ShaderNodeMixShader'); L(fr.outputs[0], ms.inputs[0]); L(tr.outputs[0], ms.inputs[1]); L(gl.outputs[0], ms.inputs[2]); L(ms.outputs[0], out.inputs[0]); m.diffuse_color = (.1, .12, .14, .35); return m
    if d.get('thin'): tr = N('ShaderNodeBsdfTranslucent'); L(mul.outputs[2], tr.inputs[0]); ms = N('ShaderNodeMixShader'); ms.inputs[0].default_value = d['thin']; L(s, ms.inputs[1]); L(tr.outputs[0], ms.inputs[2]); s = ms.outputs[0]
    L(s, out.inputs[0]); return m

# ------------------------------------------------------------------ the window the owner is watching
def redraw():
    import contextlib, io
    with contextlib.redirect_stdout(io.StringIO()):
        try: bpy.ops.wm.redraw_timer(type='DRAW_WIN_SWAP', iterations=1)
        except Exception: pass
def look(at, dist=6, yaw=35, pitch=25):
    """yaw 0 looks along +z from the street, pitch down"""
    from mathutils import Euler, Vector
    for w in bpy.context.window_manager.windows:
        for a in w.screen.areas:
            if a.type == 'VIEW_3D':
                r = a.spaces[0].region_3d; r.view_perspective = 'PERSP'; r.view_location = Vector(tob(A(at))); r.view_distance = dist
                r.view_rotation = Euler((math.radians(90 - pitch), 0, math.radians(yaw + 180))).to_quaternion()
    redraw()
def shade(kind='SOLID'):
    for w in bpy.context.window_manager.windows:
        for a in w.screen.areas:
            if a.type == 'VIEW_3D':
                s = a.spaces[0]; s.shading.type = kind; s.shading.color_type = 'MATERIAL'; s.shading.light = 'STUDIO'; s.shading.show_cavity = True; s.shading.cavity_type = 'BOTH'; s.shading.show_backface_culling = True; s.shading.show_shadows = False; s.overlay.show_floor = False; s.overlay.show_axis_x = s.overlay.show_axis_y = False; s.overlay.show_cursor = False; s.overlay.show_object_origins = False; s.overlay.show_outline_selected = False; s.overlay.show_extras = False; s.clip_end = 400; s.clip_start = .02; s.lens = 32
def coll(name, wipe=False):
    c = bpy.data.collections.get(name)
    if not c: c = bpy.data.collections.new(name); bpy.context.scene.collection.children.link(c)
    if wipe:
        for o in list(c.objects):
            d = o.data; bpy.data.objects.remove(o)
            if d and not d.users: bpy.data.meshes.remove(d) if isinstance(d, bpy.types.Mesh) else None
    return c

# ------------------------------------------------------------------ transforms: 4x4, row by column
def T(x=0, y=0, z=0): m = np.eye(4); m[:3, 3] = x, y, z; return m
def S(x=1, y=1, z=1): return np.diag([x, y, z, 1.])
def R(ax, deg):
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg)); m = np.eye(4); i, j = {'x': (1, 2), 'y': (2, 0), 'z': (0, 1)}[ax]; m[i, i] = m[j, j] = c; m[i, j] = -s; m[j, i] = s; return m
def frame(o, x, y=None):
    """a frame at o whose x axis points along x and whose y axis is as near as can be to y"""
    x = A(x, float); x /= np.linalg.norm(x); y = A((0, 1, 0) if y is None else y, float)
    if abs(x @ y) > .97: y = A((0, 0, 1.))
    y = y - x * (x @ y); y /= np.linalg.norm(y); m = np.eye(4); m[:3, 0] = x; m[:3, 1] = y; m[:3, 2] = np.cross(x, y); m[:3, 3] = o; return m

# ------------------------------------------------------------------ a part: one object, many materials
class Part:
    def __init__(s, name, c='bus', move=None):
        s.name = name; s.c = c; s.m = np.eye(4) if move is None else move; s.stack = []; s.V = []; s.N = []; s.L = []; s.LN = []; s.UV = []; s.C = []; s.FS = []; s.FM = []; s.mats = []; s.n = 0; s.tag = {}
    # nesting: with p.at(T(...) @ R(...)):
    def at(s, m):
        class W:
            def __enter__(w): s.stack.append(s.m); s.m = s.m @ m
            def __exit__(w, *a): s.m = s.stack.pop()
        return W()
    def mi(s, m):
        if m not in s.mats: s.mats.append(m)
        return s.mats.index(m)
    def add(s, V, F, m, N=None, uv=None, col=(1, 1, 1, 1), off=None, smooth=True, both=False, long=None):
        """V points, F faces (same length each), N normals at the points (else flat), uv at the points or 'box' in metres"""
        V = np.asarray(V, float); F = np.asarray(F, int); k = F.shape[1]; W = V @ s.m[:3, :3].T + s.m[:3, 3]; det = np.linalg.det(s.m[:3, :3]); im = np.linalg.inv(s.m[:3, :3])
        P = V[F]; fn = np.cross(P[:, 1] - P[:, 0], P[:, 2] - P[:, 0])
        if k == 4: fn += np.cross(P[:, 2] - P[:, 0], P[:, 3] - P[:, 0])
        l = np.linalg.norm(fn, axis=1); ok = l > 1e-12; F, P, fn, l = F[ok], P[ok], fn[ok], l[ok]; fn = fn / l[:, None]
        if N is not None:
            N = np.asarray(N, float); flip = (N[F].mean(1) * fn).sum(1) < 0; F[flip] = F[flip][:, ::-1]; fn[flip] *= -1; P = V[F]; LN = N[F]
        else: LN = np.repeat(fn[:, None], k, 1)
        if uv is None or isinstance(uv, str):
            ax = np.abs(fn).argmax(1); I = {0: (2, 1), 1: (0, 2), 2: (0, 1)}; UV = np.zeros(P.shape[:2] + (2,)); ext = np.ptp(V, axis=0) if len(V) else A((1, 1, 1))
            for a in range(3):
                q = ax == a; i, j = I[a]
                if long is not None:
                    if long == j: i, j = j, i
                elif uv != 'up' and ext[j] > ext[i] * 1.05: i, j = j, i
                UV[q] = P[q][..., (i, j)]
            UV += A(off if off is not None else (rnd.random() * 7, rnd.random() * 7))
        else: UV = np.asarray(uv, float)[F]
        col = np.asarray(col, float); C = col[F] if col.ndim == 2 and len(col) == len(V) and len(V) != 4 or col.ndim == 2 and col.shape[0] == len(V) else np.broadcast_to(np.append(col, 1)[:4], P.shape[:2] + (4,))
        LN = LN @ im; LN = LN / np.maximum(np.linalg.norm(LN, axis=-1, keepdims=True), 1e-9)
        if det < 0: F = F[:, ::-1]; LN = LN[:, ::-1]; UV = UV[:, ::-1]; C = C[:, ::-1]
        for q in ((0, 1) if both else (0,)):
            f, n, u, c = (F, LN, UV, C) if q == 0 else (F[:, ::-1], -LN[:, ::-1], UV[:, ::-1], C[:, ::-1])
            s.L.append((f + s.n).ravel()); s.LN.append(n.reshape(-1, 3)); s.UV.append(u.reshape(-1, 2)); s.C.append(np.asarray(c, float).reshape(-1, 4)); s.FS.append(np.full(len(f), k)); s.FM.append(np.full(len(f), s.mi(m)))
        s.V.append(W); s.n += len(W); return s

    # --------------------------- shapes
    def box(s, c, d, m, r=.004, seg=1, rot=None, sub=None, puff=0, **k):
        """rounded box: centre, size, material, edge radius. sub: extra cuts along each side, puff: how far the middle of the faces swells"""
        if r <= 0:      # six plain faces, for thin bars seen from the street
            h = A(d, float) / 2; q = A([(-1, -1, -1), (1, -1, -1), (1, 1, -1), (-1, 1, -1), (-1, -1, 1), (1, -1, 1), (1, 1, 1), (-1, 1, 1)]) * h; F = A([(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (3, 7, 6, 2), (0, 4, 7, 3), (1, 2, 6, 5)]); M = T(*c) @ (rot if rot is not None else np.eye(4))
            with s.at(M): s.add(q[F].reshape(-1, 3), np.arange(24).reshape(6, 4), m, None, **k)
            return s
        h = A(d, float) / 2; r = min(r, h.min() * .98); th = [math.tan(math.radians(45 * (seg - i) / seg)) for i in range(seg + 1)]; V = []; N = []; F = []; n = 0
        for a in range(3):
            b, e = (a + 1) % 3, (a + 2) % 3
            def line(q):
                e0 = [(-(h[q] - r), -t) for t in th]; cuts = (sub or (1, 1, 1))[q]; mid = [((-1 + 2 * i / cuts) * (h[q] - r), 0) for i in range(1, cuts)]; return e0 + mid + [(-x, -t) for x, t in e0[::-1]]
            lb, le = A(line(b)), A(line(e)); B, E = np.meshgrid(np.arange(len(lb)), np.arange(len(le)), indexing='ij')
            for sg in (-1, 1):
                D = np.zeros(B.shape + (3,)); I = np.zeros(B.shape + (3,)); D[..., a] = sg; D[..., b] = lb[B, 1]; D[..., e] = le[E, 1]; I[..., a] = sg * (h[a] - r); I[..., b] = lb[B, 0]; I[..., e] = le[E, 0]
                D /= np.linalg.norm(D, axis=-1, keepdims=True); p = I + D * r
                if puff:
                    f = np.clip(1 - (I[..., b] / max(h[b] - r, 1e-6)) ** 2, 0, 1) * np.clip(1 - (I[..., e] / max(h[e] - r, 1e-6)) ** 2, 0, 1); p[..., a] += sg * (puff if np.isscalar(puff) else puff[a]) * f ** .5 * (D[..., a] * sg > .99)
                V.append(p.reshape(-1, 3)); N.append(D.reshape(-1, 3)); nb, ne = B.shape; i = (np.arange(nb - 1)[:, None] * ne + np.arange(ne - 1)[None]).ravel() + n; F.append(np.stack([i, i + 1, i + ne + 1, i + ne], -1)); n += nb * ne
        V, N, F = np.concatenate(V), np.concatenate(N), np.concatenate(F); M = T(*c) @ (rot if rot is not None else np.eye(4))
        if puff:   # honest normals for a swollen cushion
            N = smooth_normals(V, F, N)
        with s.at(M): s.add(V, F, m, N, **k)
        return s
    def quad(s, a, b, c, d, m, uv=None, nu=1, nv=1, **k):
        a, b, c, d = map(lambda q: A(q, float), (a, b, c, d)); U, W = np.meshgrid(np.linspace(0, 1, nu + 1), np.linspace(0, 1, nv + 1), indexing='ij'); u, w = U.ravel()[:, None], W.ravel()[:, None]
        V = a * (1 - u) * (1 - w) + b * u * (1 - w) + c * u * w + d * (1 - u) * w; ne = nv + 1; i = (np.arange(nu)[:, None] * ne + np.arange(nv)[None]).ravel(); F = np.stack([i, i + ne, i + ne + 1, i + 1], -1)
        if uv is not None and not isinstance(uv, str): r = uv; uv = np.stack([r[0] + (r[2] - r[0]) * u[:, 0], r[1] + (r[3] - r[1]) * w[:, 0]], -1)
        s.add(V, F, m, None, uv, **k); return s
    def ring(s, C, m, close=True, caps=(True, True), hard=False, tile=1, **k):
        """skin through a list of rings (each n x 3), same number of points in each"""
        C = np.asarray(C, float); r, n = C.shape[:2]; q = n + 1 if close else n; D = np.concatenate([C, C[:, :1]], 1) if close else C
        d = np.linalg.norm(np.diff(D, axis=1), axis=2); u = np.concatenate([np.zeros((r, 1)), np.cumsum(d, 1)], 1).mean(0); v = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(D, axis=0), axis=2).mean(1))])
        V = D.reshape(-1, 3); uv = np.stack([np.tile(u, r), np.repeat(v, q)], -1) + A((rnd.random() * 5, rnd.random() * 5)); i = (np.arange(r - 1)[:, None] * q + np.arange(q - 1)[None]).ravel(); F = np.stack([i, i + 1, i + q + 1, i + q], -1)
        N = None
        if not hard:
            N = smooth_normals(V, F)
            if close: N = N.reshape(r, q, 3); e = N[:, 0] + N[:, -1]; e /= np.maximum(np.linalg.norm(e, axis=1, keepdims=True), 1e-9); N[:, 0] = N[:, -1] = e; N = N.reshape(-1, 3)
            ctr = D[:, :-1].mean(1) if close else D.mean(1); o = (V.reshape(r, q, 3) - ctr[:, None]).reshape(-1, 3)
            if (N * o).sum() < 0 and close: N = -N
        s.add(V, F, m, N, uv, **k)
        if close:
            for e, on in ((0, caps[0]), (r - 1, caps[1])):
                if on: c = C[e].mean(0); W = np.concatenate([C[e], c[None]]); f = np.stack([np.arange(n), (np.arange(n) + 1) % n, np.full(n, n)], -1); ax = c - C[1 if e == 0 else r - 2].mean(0); s.add(W, f, m, np.tile(ax / max(np.linalg.norm(ax), 1e-9), (n + 1, 1)), **{x: y for x, y in k.items() if x == 'col'})
        return s
    def tube(s, P, rad, m, seg=8, smooth=0, **k):
        """round bar or cable along points"""
        P = np.asarray(P, float)
        if smooth: P = curve(P, smooth)
        t = np.gradient(P, axis=0); t /= np.maximum(np.linalg.norm(t, axis=1, keepdims=True), 1e-9); n = np.cross(t[0], (0, 1, 0) if abs(t[0][1]) < .9 else (1, 0, 0)); n /= np.linalg.norm(n); C = []; rr = np.broadcast_to(rad, len(P)); an = np.linspace(0, 2 * math.pi, seg, endpoint=False)
        for i in range(len(P)): n = n - t[i] * (n @ t[i]); n /= np.linalg.norm(n); b = np.cross(t[i], n); C.append(P[i] + rr[i] * (np.cos(an)[:, None] * n + np.sin(an)[:, None] * b))
        return s.ring(C, m, **k)
    def cyl(s, a, b, r, m, r2=None, seg=20, bev=.0, **k):
        a, b = A(a, float), A(b, float); d = b - a; L = np.linalg.norm(d); d /= L; r2 = r if r2 is None else r2; h = [(0, r), (L, r2)] if not bev else [(0, r - bev), (bev, r), (L - bev, r2), (L, r2 - bev)]; return s.lathe([(q, y) for y, q in h], m, seg, frame_y(a, d), hard=not bev, ends=True, **k)
    def lathe(s, prof, m, seg=24, M=None, hard=False, ends=False, arc=360, **k):
        """profile (radius, height) turned round y"""
        prof = A(prof, float); full = arc == 360; an = np.radians(np.linspace(0, arc, seg, endpoint=not full)); C = np.stack([np.stack([np.cos(an) * r, np.full(len(an), y), np.sin(an) * r], -1) for r, y in prof])
        with s.at(np.eye(4) if M is None else M):
            if hard:   # keep every edge of the profile crisp
                for i in range(len(C) - 1): s.ring(C[i:i + 2], m, close=full, caps=(ends and i == 0 and prof[0][0] > 1e-4, ends and i == len(C) - 2 and prof[-1][0] > 1e-4), **k)
            else: s.ring(C, m, close=full, caps=(ends and prof[0][0] > 1e-4, ends and prof[-1][0] > 1e-4), **k)
        return s
    def prism(s, poly, a, b, m, plane='xy', holes=(), side=None, back=True, bev=0, **k):
        """flat outline in a plane, thick from a to b along the third axis. holes: more outlines"""
        from mathutils.geometry import tessellate_polygon
        ix = {'xy': (0, 1, 2), 'zy': (2, 1, 0), 'xz': (0, 2, 1)}[plane]; loops = [A(poly, float)] + [A(h, float) for h in holes]; pts = np.concatenate(loops); tri = A(tessellate_polygon([[(x, y, 0) for x, y in l] for l in loops]))
        def lay(t): V = np.zeros((len(pts), 3)); V[:, ix[0]] = pts[:, 0]; V[:, ix[1]] = pts[:, 1]; V[:, ix[2]] = t; return V
        for t, sg in ((a, -1), (b, 1)):
            if t == a and not back: continue
            N = np.zeros((len(pts), 3)); N[:, ix[2]] = sg * (1 if b > a else -1); s.add(lay(t), tri, m, N, 'up', **k)
        off = 0
        for q, l in enumerate(loops):
            n = len(l); V0, V1 = lay(a)[off:off + n], lay(b)[off:off + n]; off += n; i = np.arange(n); j = (i + 1) % n; V = np.concatenate([V0[i], V0[j], V1[j], V1[i]]); F = np.stack([i, i + n, i + 2 * n, i + 3 * n], -1); area = (l[i, 0] * l[j, 1] - l[j, 0] * l[i, 1]).sum(); e = l[j] - l[i]; nn = np.stack([e[:, 1], -e[:, 0]], -1) * (1 if area > 0 else -1) * (-1 if q else 1); N = np.zeros((n, 3)); N[:, ix[0]] = nn[:, 0]; N[:, ix[1]] = nn[:, 1]; N /= np.maximum(np.linalg.norm(N, axis=1, keepdims=True), 1e-9); s.add(V, F, side or m, np.tile(N, (4, 1)), **k)
        return s
    def print_(s, c, x, y, rect, m='print', lift=.0012, col=(1, 1, 1, 1), curl=0, n=1):
        """a sticker or a sheet: centre, half vectors to its LEFT edge (as read) and its top, rectangle in the picture (u0, v0, u1, v1). faces x cross y"""
        c, x, y = A(c, float), A(x, float), A(y, float); nn = np.cross(x, y); nn /= np.linalg.norm(nn); U, W = np.meshgrid(np.linspace(-1, 1, n + 1), np.linspace(-1, 1, n + 1), indexing='ij'); V = c + U[..., None] * x + W[..., None] * y + nn * (lift + curl * (np.clip(np.abs(U) * np.abs(W) - .3, 0, 1) ** 2)[..., None]); u0, v0, u1, v1 = rect
        g = 1 if np.linalg.det(s.m[:3, :3]) < 0 else -1; uv = np.stack([u0 + (g * U * .5 + .5) * (u1 - u0), v0 + (W * .5 + .5) * (v1 - v0)], -1).reshape(-1, 2); i = (np.arange(n)[:, None] * (n + 1) + np.arange(n)[None]).ravel(); F = np.stack([i, i + n + 1, i + n + 2, i + 1], -1); V = V.reshape(-1, 3); s.add(V, F, m, smooth_normals(V, F, np.tile(nn, (len(V), 1))) if n > 1 else np.tile(nn, (len(V), 1)), uv, col=col); return s
    def mesh(s, d, m, M=None, **k):
        """a saved shape (V, F, N, uv), for instance a piece of cloth that was simulated"""
        with s.at(np.eye(4) if M is None else M): s.add(d['V'], d['F'], m, d['N'], d['uv'], **k)
        return s
    def done(s, view=None, draw=True):
        me = bpy.data.meshes.get(s.name)
        if me: bpy.data.meshes.remove(me)
        me = bpy.data.meshes.new(s.name); V = tob(np.concatenate(s.V)); L = np.concatenate(s.L); FS = np.concatenate(s.FS); start = np.concatenate([[0], np.cumsum(FS)[:-1]])
        # Blender's axes are mirrored against the game's: walk every face backwards
        rev = np.concatenate([np.arange(a + n - 1, a - 1, -1) for a, n in zip(start, FS)]) if len(set(FS)) > 1 else (np.arange(len(L)).reshape(-1, FS[0])[:, ::-1]).ravel()
        me.vertices.add(len(V)); me.vertices.foreach_set('co', V.astype('f').ravel()); me.loops.add(len(L)); me.loops.foreach_set('vertex_index', L[rev].astype('i')); me.polygons.add(len(FS)); me.polygons.foreach_set('loop_start', start.astype('i')); me.polygons.foreach_set('loop_total', FS.astype('i')); me.polygons.foreach_set('material_index', np.concatenate(s.FM).astype('i')); me.polygons.foreach_set('use_smooth', np.ones(len(FS), bool))
        for q in s.mats: me.materials.append(mat(q))
        me.uv_layers.new(name='uv0').data.foreach_set('uv', np.concatenate(s.UV)[rev].astype('f').ravel()); me.color_attributes.new('Col', 'FLOAT_COLOR', 'CORNER').data.foreach_set('color', np.concatenate(s.C)[rev].astype('f').ravel()); me.update(calc_edges=True)
        me.normals_split_custom_set(tob(np.concatenate(s.LN))[rev].astype('f').tolist()); c = coll(s.c); o = bpy.data.objects.get(s.name)
        if o: bpy.data.objects.remove(o)
        o = bpy.data.objects.new(s.name, me); c.objects.link(o)
        for k_, v in s.tag.items(): o[k_] = v
        if view: look(*view)
        elif draw: redraw()
        return o

def frame_y(o, d):
    d = A(d, float); a = A((1., 0, 0)) if abs(d[0]) < .9 else A((0, 0, 1.)); x = np.cross(a, d); x /= np.linalg.norm(x); m = np.eye(4); m[:3, 0] = x; m[:3, 1] = d; m[:3, 2] = np.cross(x, d); m[:3, 3] = o; return m
def smooth_normals(V, F, guide=None):
    P = V[F]; fn = np.cross(P[:, 1] - P[:, 0], P[:, 2] - P[:, 0])
    if F.shape[1] == 4: fn += np.cross(P[:, 2] - P[:, 0], P[:, 3] - P[:, 0])
    if guide is not None: f = (guide[F].mean(1) * fn).sum(1) < 0; fn[f] *= -1
    # points at the same place share their normal
    key = np.round(V * 20000).astype(np.int64); _, inv = np.unique(key, axis=0, return_inverse=True); inv = inv.ravel(); N = np.zeros((inv.max() + 1, 3))
    for c in range(F.shape[1]): np.add.at(N, inv[F[:, c]], fn)
    N = N[inv]; return N / np.maximum(np.linalg.norm(N, axis=1, keepdims=True), 1e-12)
def curve(P, n):
    """Catmull-Rom through the points, n steps each"""
    P = np.asarray(P, float); Q = np.concatenate([[2 * P[0] - P[1]], P, [2 * P[-1] - P[-2]]]); o = []
    for i in range(1, len(Q) - 2):
        for t in np.linspace(0, 1, n, endpoint=False): a, b, c, d = Q[i - 1:i + 3]; o.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    o.append(P[-1]); return A(o)
def arc(c, r, a0, a1, n, plane='xy'): t = np.radians(np.linspace(a0, a1, n)); return [(c[0] + r * math.cos(q), c[1] + r * math.sin(q)) for q in t]
def rrect(x0, y0, x1, y1, r, n=5):
    return arc((x1 - r, y0 + r), r, -90, 0, n) + arc((x1 - r, y1 - r), r, 0, 90, n) + arc((x0 + r, y1 - r), r, 90, 180, n) + arc((x0 + r, y0 + r), r, 180, 270, n)
def noise(p, seed=0):
    """smooth value noise in 2D, 0..1"""
    p = np.asarray(p, float); i = np.floor(p); f = p - i; f = f * f * (3 - 2 * f); h = lambda a, b: np.modf(np.abs(np.sin(a * 127.1 + b * 311.7 + seed * 17.3) * 43758.5453))[0]; x, y = i[..., 0], i[..., 1]
    return (h(x, y) * (1 - f[..., 0]) + h(x + 1, y) * f[..., 0]) * (1 - f[..., 1]) + (h(x, y + 1) * (1 - f[..., 0]) + h(x + 1, y + 1) * f[..., 0]) * f[..., 1]
def cloth(name): d = np.load(HERE + 'cloth/' + name + '.npz'); return {k: d[k] for k in d.files}
