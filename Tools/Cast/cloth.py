"""Sews clothes: cuts a pattern out of the canonical body, lets it out, drops it as cloth in Blender on that body, adds hems.   cloth.py name ...   -> tmp/cloth_<name>.npz
A garment is a list of layers; each layer is a surface with slots (colours), a weave and seams. wear.py ties the result to the body."""
import os, sys, functools, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mh, kit
from paint import soft
from scipy.spatial import cKDTree
unit = lambda v: v / np.maximum(np.linalg.norm(v, axis=-1, keepdims=True), 1e-9)

@functools.lru_cache(None)
def body(g):
    """Body mesh without the mouth, joints, and for every point: how far down which arm or leg it is (0 shoulder or hip, 1 elbow or knee, 2 wrist or ankle)."""
    V, T, F, FT, G = mh.base(); B = kit.ref(g); f = [list(dict.fromkeys(q)) for q, s in zip(F, G) if s == 'body']; P, tail = mh.joints(B); W = mh.weights(); I = mh.IDX; N = mh.normals(B, f)
    arm = np.zeros(len(B)); leg = np.zeros(len(B)); aw = np.zeros(len(B)); lw = np.zeros(len(B))
    for s in 'LR':
        ids = [i for i, n in enumerate(mh.NAMES) if n[-1] == s and n[:-1].rstrip('123') in ('arm', 'armT', 'fore', 'foreT', 'hand', 'thumb', 'index', 'mid', 'ring', 'pinky')]; w = W[:, ids].sum(1); a, e, h = P[I['arm' + s]], P[I['fore' + s]], P[I['hand' + s]]; u = e - a; v = h - e; t = (B - a) @ u / (u @ u); t2 = 1 + (B - e) @ v / (v @ v); k = np.where(t < 1, t, np.maximum(t2, 1)); arm = np.where(w > aw, k, arm); aw = np.maximum(aw, w)
        w = W[:, [I['thigh' + s], I['shin' + s], I['foot' + s], I['toe' + s]]].sum(1); a, e, h = P[I['thigh' + s]], P[I['shin' + s]], P[I['foot' + s]]; u = e - a; v = h - e; t = (B - a) @ u / (u @ u); t2 = 1 + (B - e) @ v / (v @ v); k = np.where(t < 1, t, np.maximum(t2, 1)); leg = np.where(w > lw, k, leg); lw = np.maximum(lw, w)
    return dict(B=B, F=f, N=N, P=P, arm=arm, aw=aw, leg=leg, lw=lw, y=B[:, 1])

class Sheet:
    """A piece of cloth under construction."""
    def __init__(s, V, F, **a): s.V = np.asarray(V, float); s.F = [list(f) for f in F]; s.a = {k: np.asarray(v, float) for k, v in a.items()}
    def compact(s):
        u = sorted({v for f in s.F for v in f}); m = -np.ones(len(s.V), int); m[u] = np.arange(len(u)); s.V = s.V[u]; s.a = {k: v[u] for k, v in s.a.items()}; s.F = [[int(m[v]) for v in f] for f in s.F]; return s
    def smooth(s):
        S, F, _, _ = kit.smooth(s.F, s.F, len(s.V), len(s.V)); s.V = S @ s.V; s.a = {k: S @ v for k, v in s.a.items()}; s.F = F; return s
    def normals(s): return mh.normals(s.V, s.F)
    def rims(s):
        c = {}
        for f in s.F:
            for a, b in zip(f, f[1:] + f[:1]): c[(a, b)] = 1
        E = [(a, b) for a, b in c if (b, a) not in c]; nx = {a: b for a, b in E}; L = []; seen = set()
        for a in nx:
            if a in seen: continue
            l = [a]; seen.add(a); b = nx[a]
            while b != a and b in nx and b not in seen: l.append(b); seen.add(b); b = nx[b]
            L.append(l)
        return L

def cut(g, keep, ease, slide=()):
    """The part of the body where keep(info) is true, pushed out by ease(info) metres. slide: (name of measure, value): rims near that measure are pulled exactly onto it."""
    b = body(g); k = keep(b); F = [f for f in b['F'] if all(k[v] for v in f)]; s = Sheet(b['B'], F, arm=b['arm'], aw=b['aw'], leg=b['leg'], lw=b['lw'], N0=b['N'][:, 0], N1=b['N'][:, 1], N2=b['N'][:, 2], id=np.arange(len(b['B'])))
    e = ease(b); s.V = b['B'] + b['N'] * e[:, None]; s.compact()
    for _ in range(3):   # even out the pattern: the body's own anatomy should not show through loose cloth
        s.V = relax(s, .5 * np.clip(s_ease(s, e, b), 0, 1))
    return s
def s_ease(s, e, b): return np.clip(e[s.a['id'].astype(int)] / .02, 0, 1)
def neighbours(s):
    from scipy import sparse as sp; E = np.array([(a, b) for f in s.F for a, b in zip(f, f[1:] + f[:1])]); n = len(s.V); A = sp.coo_matrix((np.ones(len(E)), (E[:, 0], E[:, 1])), (n, n)).tocsr(); A = ((A + A.T) > 0).astype(float); return sp.diags(1 / np.maximum(np.asarray(A.sum(1)).ravel(), 1)) @ A
def relax(s, k, keep_rim=True):
    A = neighbours(s); d = A @ s.V - s.V; r = np.array(sorted({v for l in s.rims() for v in l}), int); k = np.broadcast_to(k, len(s.V)).copy()
    if len(r): k[r] = 0
    return s.V + d * k[:, None]

# ---------- Blender ----------
_ob = None
def simulate(s, g, frames=45, pin=None, mass=.25, stiff=18, bend=.6, shrink=0., gap=.004, selfhit=True, press=0., extra=None, quality=7, damp=6.):
    """Drops the sheet on the body. pin: weights 0..1 of points that hold. extra: more solid (V, F)."""
    import bpy; bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; Z = lambda V: np.stack([V[:, 0], -V[:, 2], V[:, 1]], 1); b = body(g)
    def mesh(n, V, F): m = bpy.data.meshes.new(n); m.from_pydata(Z(V).tolist(), [], [list(f) for f in F]); m.update(); o = bpy.data.objects.new(n, m); bpy.context.collection.objects.link(o); return o
    def solid(V, F): o = mesh('solid', V, F); bpy.context.view_layer.objects.active = o; o.modifiers.new('c', 'COLLISION'); o.collision.thickness_outer = gap; o.collision.cloth_friction = 12; o.collision.damping = .4; return o
    h = b['y'] < (b['P'][mh.IDX['head']][1] + .02); solid(b['B'], [f for f in b['F'] if all(h[v] for v in f)]); [solid(*e) for e in (extra or [])]
    o = mesh('cloth', s.V, s.F); m = o.modifiers.new('cloth', 'CLOTH'); c = m.settings; c.quality = quality; c.mass = mass; c.tension_stiffness = c.compression_stiffness = stiff; c.shear_stiffness = stiff * .4; c.bending_stiffness = bend; c.tension_damping = c.compression_damping = damp; c.shear_damping = damp; c.air_damping = 1.5; c.shrink_min = shrink
    if press: c.use_pressure = True; c.uniform_pressure_force = press
    k = m.collision_settings; k.distance_min = gap * .5; k.use_self_collision = selfhit; k.self_distance_min = .003; k.collision_quality = 3
    if pin is not None:
        vg = o.vertex_groups.new(name='pin'); [vg.add([int(i)], float(pin[i]), 'REPLACE') for i in np.flatnonzero(pin > .01)]; c.vertex_group_mass = 'pin'; c.pin_stiffness = 1
    m.point_cache.frame_end = frames + 1; sc.frame_end = frames + 1
    for f in range(1, frames + 1): sc.frame_set(f)
    e = o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh(); V = np.empty(len(e.vertices) * 3); e.vertices.foreach_get('co', V); V = V.reshape(-1, 3); V = np.stack([V[:, 0], V[:, 2], -V[:, 1]], 1)
    if not np.isfinite(V).all() or np.abs(V - s.V).max() > .6: print('  cloth blew up, kept the pattern'); return s
    s.V = V; return s

def clear(s, g, gap=.0035, rounds=3, only=None):
    """Nothing may sink into the skin."""
    b = body(g); u = np.unique([v for f in b['F'] for v in f]); t = cKDTree(b['B'][u])
    for _ in range(rounds):
        d, i = t.query(s.V, k=4); w = 1 / np.maximum(d, 1e-4); w /= w.sum(1, keepdims=True); p = (b['B'][u][i] * w[..., None]).sum(1); n = unit((b['N'][u][i] * w[..., None]).sum(1)); h = ((s.V - p) * n).sum(1); m = np.clip(gap - h, 0, .05) * (d[:, 0] < .07)
        if only is not None: m = m * only
        s.V = s.V + n * m[:, None]
    return s

def hem(s, depth=.014, thick=.0022, mark=.018, rib=None, skip=None):
    """Folds every rim inside, so cloth has an edge you can see, and marks the stitching."""
    N = s.normals(); L = s.rims(); V = [s.V]; a = {k: [v] for k, v in s.a.items()}; n = len(s.V); rim = np.zeros(n) if 'rim' not in s.a else s.a['rim'].copy(); allr = [v for l in L if len(l) > 5 for v in l]
    if allr: d = cKDTree(s.V[allr]).query(s.V)[0]; rim = np.maximum(rim, soft(-np.abs(d - mark), -.0035, -.0008))
    a['rim'] = [rim]; A = neighbours(s)
    for l in L:
        if len(l) < 6 or (skip is not None and skip(s.V[l].mean(0))): continue
        l = np.array(l); inner = A @ s.V; dirn = unit(inner[l] - s.V[l]); dirn = unit(dirn - N[l] * (dirn * N[l]).sum(1, keepdims=True)); r1 = s.V[l] - N[l] * thick + dirn * .0004; r2 = s.V[l] - N[l] * thick * 1.2 + dirn * depth; m = len(l)
        V += [r1, r2]; i1 = np.arange(m) + n; i2 = i1 + m; n += 2 * m
        for k in a: a[k] += [s.a[k][l] if k in s.a else rim[l]] * 2
        for q in range(m): p = (q + 1) % m; s.F += [[int(l[p]), int(l[q]), int(i1[q]), int(i1[p])], [int(i1[p]), int(i1[q]), int(i2[q]), int(i2[p])]]
    s.V = np.concatenate(V); s.a = {k: np.concatenate(v) for k, v in a.items()}; return s

def tube(path, r, sides=6, closed=False, flat=1.):
    """A cord along a path."""
    P = np.asarray(path, float); n = len(P); t = unit(np.gradient(P, axis=0)) if not closed else unit(np.roll(P, -1, 0) - np.roll(P, 1, 0)); x = unit(np.cross(t, [.13, .2, .97])); y = np.cross(t, x); a = np.arange(sides) / sides * 6.2832; r = np.broadcast_to(r, n)
    V = (P[:, None] + (x[:, None] * np.cos(a)[None, :, None] + y[:, None] * np.sin(a)[None, :, None] * flat) * r[:, None, None]).reshape(-1, 3); F = [[i * sides + j, i * sides + (j + 1) % sides, ((i + 1) % n) * sides + (j + 1) % sides, ((i + 1) % n) * sides + j] for i in range(n if closed else n - 1) for j in range(sides)]
    if not closed: F += [list(range(sides))[::-1], [(n - 1) * sides + j for j in range(sides)]]
    return V, F
def onskin(g, pts, gap=.004):
    """Moves points to just outside the body."""
    b = body(g); u = np.unique([v for f in b['F'] for v in f]); d, i = cKDTree(b['B'][u]).query(pts); return b['B'][u][i] + b['N'][u][i] * gap
def grid(fn, nu, nv, closed=False):
    """A surface from fn(u, v) with u, v in 0..1."""
    U, W = np.meshgrid(np.arange(nu) / (nu if closed else nu - 1), np.arange(nv) / (nv - 1), indexing='ij'); V = fn(U.ravel(), W.ravel()); F = [[i * nv + j, ((i + 1) % nu) * nv + j, ((i + 1) % nu) * nv + j + 1, i * nv + j + 1] for i in range(nu if closed else nu - 1) for j in range(nv - 1)]; return V, F

def orient(s, c):
    """Faces look outwards."""
    if ((s.V - c) * s.normals()).sum(1).mean() < 0: s.F = [f[::-1] for f in s.F]
    return s

# ---------- finishing ----------
def finish(name, layers, g, **meta):
    """layers: (Sheet, slot, weave, scale, kind). Box-maps the weave, writes the npz that wear.py ties to the body."""
    out = dict(V=[], F=[], uv=[], ft=[], slot=[], col=[], kind=[]); nv = nt = 0
    for s, slot, weave, scale, kind in layers:
        N = s.normals(); A = neighbours(s); curv = ((A @ s.V - s.V) * N).sum(1); fold = np.clip(curv / .0012, 0, 1); edge = np.clip(-curv / .0012, 0, 1); rim = s.a.get('rim', np.zeros(len(s.V))); cv = np.stack([rim, fold, edge, np.ones(len(s.V))], 1); uv, ft = [], []; o = 0; key = {}
        arm = s.a.get('aw', np.zeros(len(s.V))); leg = s.a.get('lw', np.zeros(len(s.V)))
        for f in s.F:   # each face looks along its own axis; sleeves are turned so the threads run down the arm
            p = s.V[f]; n = np.cross(p[1] - p[0], p[-1] - p[0]); q = []; sleeve = arm[f].mean() > .5
            if sleeve: sx = np.sign(p[:, 0].mean()); c, si = .766, .643; p = np.stack([p[:, 0] * sx * si - p[:, 1] * c, p[:, 0] * sx * c + p[:, 1] * si, p[:, 2]], 1); n = np.array([n[0] * sx * si - n[1] * c, n[0] * sx * c + n[1] * si, n[2]])
            ax = 0 if abs(n[0]) > abs(n[2]) else 1; t = np.stack([p[:, 2] if ax == 0 else p[:, 0], p[:, 1] if not sleeve else p[:, 0] if ax == 1 else p[:, 0]], 1) if not sleeve else np.stack([p[:, 2] if abs(n[1]) > abs(n[2]) else p[:, 1], p[:, 0]], 1); k0 = (ax + 2 * sleeve + 4 * (n[2] > 0))
            for v, uvw in zip(f, t):
                k = (v, k0)
                if k not in key: key[k] = len(uv); uv.append(uvw)
                q.append(key[k])
            ft.append(q)
        if 'uv' in s.a or hasattr(s, 'uv'): uv, ft = s.uv
        out['V'].append(s.V); out['F'] += [[v + nv for v in f] for f in s.F]; out['ft'] += [[v + nt for v in f] for f in ft]; out['uv'].append(np.array(uv)); out['slot'].append(np.tile([0, weave, scale, slot], (len(s.V), 1))); out['col'].append(cv); out['kind'] += [kind] * len(s.F); nv += len(s.V); nt += len(uv)
    F = np.array([f + [-1] * (4 - len(f)) if len(f) <= 4 else f[:4] for f in quadded(out['F'])]); FT = np.array([f + [-1] * (4 - len(f)) for f in quadded(out['ft'])]); K = np.array([k for f, k in zip(out['F'], out['kind']) for _ in range(max(1, (len(f) - 1) // 2 if len(f) > 4 else 1))])
    V = np.concatenate(out['V']); np.savez_compressed(kit.TMP + f'cloth_{name}.npz', V=V, F=F, FT=FT, T=np.concatenate(out['uv']), slot=np.concatenate(out['slot']), col=np.concatenate(out['col']), kind=K, g=g, meta=repr(meta)); print('%-14s %6d points %6d faces' % (name, len(V), len(F)), flush=True)
def quadded(F):
    r = []
    for f in F:
        if len(f) <= 4: r.append(list(f)); continue
        i = 1
        while i < len(f) - 1: r.append([f[0], f[i], f[i + 1]] + ([f[i + 2]] if i + 2 < len(f) else [])); i += 2
    return r
if __name__ == '__main__':
    import tailor
    for n in sys.argv[1:] or tailor.ALL: tailor.ALL[n]()
