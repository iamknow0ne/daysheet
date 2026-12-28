"""Real cloth for the bus: duvets, pillows, towels, hoodies, jeans, left to fall in Blender while you watch, then kept as files in cloth/.
Run in the visible window: bl.py run Tools/Set/Bus/cloth.py. Set ONLY = [...] first to redo some."""
import importlib, sys, os
sys.path.insert(0, os.path.expanduser('~/vibecoding/DaySheet/Tools/Set/Bus')); import kit; importlib.reload(kit); from kit import *
from mathutils.geometry import delaunay_2d_cdt
from mathutils import Vector
os.makedirs(HERE + 'cloth', exist_ok=True); C = 'cloth'
def raw(name, V, F, mt=None, c=C):
    o = bpy.data.objects.get(name); o and bpy.data.objects.remove(o); me = bpy.data.meshes.new(name); me.from_pydata([tuple(p) for p in tob(V)], [], [tuple(int(i) for i in f[::-1]) for f in F]); me.update(); o = bpy.data.objects.new(name, me); coll(c).objects.link(o)
    for p in me.polygons: p.use_smooth = True
    if mt: me.materials.append(mat(mt))
    return o
def solid(name, V, F, thick=.004, fr=8):
    o = raw(name, V, F, 'lining_dark'); m = o.modifiers.new('c', 'COLLISION'); o.collision.thickness_outer = thick; o.collision.cloth_friction = fr; o.collision.damping = .6; return o
def slab(name, c, d, **k): p = Part('tmp', C); p.box(c, d, 'black', r=.01); V = np.concatenate(p.V); F = np.concatenate(p.L).reshape(-1, 4); return solid(name, V, F, **k)
def blob(name, pts, **k):
    """a body under a duvet: a skin through (x, y, z, half height, half width)"""
    P = A(pts, float); q = np.linspace(0, len(P) - 1, 40); P = np.stack([np.interp(q, np.arange(len(P)), P[:, i]) for i in range(5)], 1); an = np.linspace(0, 2 * math.pi, 20, endpoint=False); R_ = np.stack([np.stack([np.full(20, p[0]), p[1] + p[3] * np.sin(an), p[2] + p[4] * np.cos(an)], -1) for p in P]); V = R_.reshape(-1, 3); F = [(i * 20 + j, i * 20 + (j + 1) % 20, (i + 1) * 20 + (j + 1) % 20, (i + 1) * 20 + j) for i in range(39) for j in range(20)]; return solid(name, V, F, **k)
def bag(nx, nz, f, gap=.008):
    """two sheets sewn together at the edge. f(u, v) -> points; returns V, F, uv in 0..1"""
    U, W = np.meshgrid(np.linspace(0, 1, nx + 1), np.linspace(0, 1, nz + 1), indexing='ij'); P = f(U, W); edge = (U == 0) | (U == 1) | (W == 0) | (W == 1); g = gap * np.minimum(1, np.minimum(np.minimum(U, 1 - U) * nx, np.minimum(W, 1 - W) * nz) / 2)
    top = P + A((0, 1., 0)) * g[..., None]; bot = P - A((0, 1., 0)) * g[..., None]; n = (nx + 1) * (nz + 1); idb = np.full(U.shape, -1); idb[~edge] = n + np.arange((~edge).sum()); idt = np.arange(n).reshape(U.shape); idb[edge] = idt[edge]; V = np.concatenate([top.reshape(-1, 3), bot[~edge]]); uv = np.concatenate([np.stack([U, W], -1).reshape(-1, 2), np.stack([U, W], -1)[~edge]]); F = []
    for i in range(nx):
        for j in range(nz): F.append((idt[i, j], idt[i, j + 1], idt[i + 1, j + 1], idt[i + 1, j])); F.append((idb[i, j], idb[i + 1, j], idb[i + 1, j + 1], idb[i, j + 1]))
    return V, A(F), uv
def garment(out, res, gap=.012):
    """front and back cut from one outline and sewn along it. lies in xy, z across"""
    from mathutils.geometry import intersect_point_tri_2d
    O = A(out, float); L = []
    for a, b in zip(O, np.roll(O, -1, 0)): n = max(1, int(np.linalg.norm(b - a) / res)); L += [a + (b - a) * i / n for i in range(n)]
    L = A(L); lo, hi = L.min(0), L.max(0); G = []; r = res * .87; y = lo[1]; k = 0
    def inside(p): x, y = p; a, b = L, np.roll(L, -1, 0); c = ((a[:, 1] > y) != (b[:, 1] > y)); xx = a[:, 0] + (y - a[:, 1]) / np.where(b[:, 1] == a[:, 1], 1e-9, b[:, 1] - a[:, 1]) * (b[:, 0] - a[:, 0]); return (c & (x < xx)).sum() % 2 == 1
    while y < hi[1]:
        x = lo[0] + (res / 2 if k % 2 else 0)
        while x < hi[0]:
            if inside((x, y)) and np.linalg.norm(L - (x, y), axis=1).min() > res * .6: G.append((x, y))
            x += res
        y += r; k += 1
    P = np.concatenate([L, A(G)]); v, _, f, *_ = delaunay_2d_cdt([Vector(p) for p in P], [], [list(range(len(L)))], 1, 1e-6); v = A([tuple(q) for q in v]); n = len(L); m = len(v); f = A([q for q in f if len(q) == 3]); front = np.concatenate([v, np.where(np.arange(m) < n, 0, gap)[:, None]], 1); back = np.concatenate([v[n:], np.full((m - n, 1), -gap)], 1); F2 = np.where(f < n, f, f + m - n)[:, ::-1]
    return np.concatenate([front, back]), np.concatenate([f, F2]), np.concatenate([v, v[n:] + (2, 0)])
def sim(name, V, F, uv, frames=70, press=0, mass=.3, bend=.5, stiff=15, pins=None, fric=6, view=None, q=6, dist=.006, shrink=0, mt='sheet', air=1, act=None, smooth=1, mid=None):
    if ONLY and name not in ONLY: return
    sc = bpy.context.scene; sc.frame_set(1); o = raw(name, V, F, mt); m = o.modifiers.new('cloth', 'CLOTH'); s = m.settings; s.quality = q; s.mass = mass; s.air_damping = air; s.tension_stiffness = s.compression_stiffness = stiff; s.shear_stiffness = stiff * .4; s.bending_stiffness = bend; s.tension_damping = s.compression_damping = 5; s.shrink_min = shrink
    if press: s.use_pressure = True; s.uniform_pressure_force = press
    c = m.collision_settings; c.collision_quality = 3; c.distance_min = dist; c.use_self_collision = True; c.self_distance_min = dist; c.self_friction = fric; c.friction = fric if hasattr(c, 'friction') else 5
    if pins is not None: g = o.vertex_groups.new(name='pin'); g.add([int(i) for i in pins], 1, 'REPLACE'); s.vertex_group_mass = 'pin'
    m.point_cache.frame_start = 1; m.point_cache.frame_end = frames + 5; sc.frame_end = frames + 5
    if view: look(*view)
    for f in range(1, frames + 1):
        act and act(f); sc.frame_set(f); redraw()
        if mid and f in mid: keep(o, mid[f], uv, smooth, len(F[0]))
    keep(o, name, uv, smooth, len(F[0])); o.hide_viewport = True; print(name, 'settled', flush=True)
def keep(o, name, uv, smooth, k):
    e = o.evaluated_get(bpy.context.evaluated_depsgraph_get()); me = e.data; P = np.zeros(len(me.vertices) * 3, 'f'); me.vertices.foreach_get('co', P); P = tou(P.reshape(-1, 3)); Q = np.zeros(len(me.loops), 'i'); me.loops.foreach_get('vertex_index', Q); Q = Q.reshape(-1, k)[:, ::-1]
    for _ in range(smooth):   # one light pass takes the grid out of the folds
        acc = np.zeros_like(P); cnt = np.zeros(len(P))
        for a in range(k): b = (a + 1) % k; np.add.at(acc, Q[:, a], P[Q[:, b]]); np.add.at(acc, Q[:, b], P[Q[:, a]]); np.add.at(cnt, Q[:, a], 1); np.add.at(cnt, Q[:, b], 1)
        P = P * .6 + acc / np.maximum(cnt, 1)[:, None] * .4
    np.savez_compressed(HERE + 'cloth/' + name, V=P, F=Q, N=smooth_normals(P, Q), uv=uv)
def clear():
    for o in list(coll(C).objects): bpy.data.objects.remove(o)
ONLY = globals().get('ONLY_') or []
shade(); clear()

# ---------------------------------------------------------------- bunk: x along it (head at +), z 0 at the alley .. .76 at the wall, y 0 on the mattress
def bunk(): slab('mattress', (0, -.06, .38), (1.96, .12, .80)); slab('wall', (0, .3, .80), (2, .9, .06)); slab('head', (.99, .3, .38), (.05, .9, .9)); slab('foot', (-.99, .3, .38), (.05, .9, .9)); slab('board', (0, .0, -.035), (2, .10, .04))
bunk(); V0 = ((0, .15, .4), 2.3, 28, 32); g = np.random.default_rng(3)
def wave(U, W, x0, x1, z0, z1, wide, fold, seed, y0=.30):
    """a sheet squeezed into less room than it needs, so it has to make folds"""
    a = noise(np.stack([U * 3 + seed, W * 2], -1), seed); ph = W * fold * 2 * math.pi + a * 5; amp = wide / (fold * 4) * .8; return np.stack([x0 + (x1 - x0) * U + (noise(np.stack([U * 4, W * 5 + 3], -1), seed + 1) - .5) * .10, y0 + amp * np.sin(ph) + .05 * a, z0 + (z1 - z0) * W + .25 * amp * np.cos(ph)], -1)
if not ONLY or any(n.startswith('duvet') for n in ONLY):
    blob('body', [(.60, .10, .38, .02, .04), (.50, .115, .38, .10, .20), (.25, .115, .38, .105, .17), (0, .10, .38, .095, .165), (-.2, .10, .38, .085, .15), (-.5, .08, .38, .065, .13), (-.8, .06, .38, .05, .10), (-.88, .12, .38, .11, .10), (-.94, .10, .38, .05, .08)], thick=.006)
    V, F, uv = bag(84, 60, lambda U, W: wave(U, W, .43, -1.0, .02, .75, .42, 4.6, 1)); sim('duvet_in', V, F, uv * (1.75, 1.25), 90, press=.45, mass=.42, bend=.35, stiff=9, view=V0, dist=.006, mt='duvet')
    bpy.data.objects.remove(bpy.data.objects['body'])
    V, F, uv = bag(84, 60, lambda U, W: (lambda p: np.stack([-.92 + (p[..., 0] + 1.0) * .52 + .10 * W, p[..., 1] + .16 * np.sin(U * 12 + W * 3) + .16, .06 + p[..., 2] * .92], -1))(wave(U, W, .40, -1.0, .03, .74, .30, 2.4, 5))); sim('duvet_out', V, F, uv * (1.75, 1.25), 90, press=.5, mass=.42, bend=.4, stiff=9, view=V0, dist=.006, mt='duvet')
    V, F, uv = bag(58, 42, lambda U, W: wave(U, W, .55, -.97, .02, .75, .22, 2.1, 9, .16)); sim('duvet_flat', V, F, uv * (1.75, 1.25), 60, press=1.0, mass=.4, bend=2.2, stiff=12, view=V0, dist=.008, mt='duvet')
if not ONLY or any(n.startswith('pillow') for n in ONLY):
    blob('headdent', [(.86, .34, .36, .01, .01), (.80, .34, .36, .08, .07), (.72, .34, .36, .10, .085), (.64, .34, .36, .08, .07), (.58, .34, .36, .01, .01)])
    def press_(f): o = bpy.data.objects['headdent']; o.location.z = -.17 * min(1, max(0, (f - 18) / 16)) if f < 42 else -.17 + .5 * min(1, (f - 42) / 6)
    V, F, uv = bag(30, 40, lambda U, W: np.stack([.56 + .40 * U, .07 + 0 * U, .03 + .70 * W], -1), .02); sim('pillow_a', V, F, uv * (.42, .7), 62, press=5, mass=.25, bend=1.2, stiff=12, view=((.7, .1, .4), 1.4, 28, 32), act=press_, dist=.007)
    V, F, uv = bag(30, 40, lambda U, W: np.stack([.52 + .40 * U + .10 * W, .16 + .16 * U, .05 + .66 * W], -1), .02); bpy.data.objects.remove(bpy.data.objects['headdent']); sim('pillow_b', V, F, uv * (.42, .7), 50, press=5.5, mass=.25, bend=1.2, stiff=12, view=((.7, .1, .4), 1.4, 28, 32), dist=.007)
clear()
# ---------------------------------------------------------------- hanging and dropped things, each round its own origin
def rail(): p = Part('tmp', C); p.cyl((-.5, 0, 0), (.5, 0, 0), .012, 'black', seg=12); V = np.concatenate(p.V); return [slab('rail_%d' % i, (0, 0, 0), (1, .022, .022), fr=14) for i in (0,)]
def sheet(nx, nz, f): U, W = np.meshgrid(np.linspace(0, 1, nx + 1), np.linspace(0, 1, nz + 1), indexing='ij'); n = nz + 1; i = (np.arange(nx)[:, None] * n + np.arange(nz)[None]).ravel(); return f(U, W).reshape(-1, 3), np.stack([i, i + 1, i + n + 1, i + n], -1), np.stack([U, W], -1).reshape(-1, 2)
rail()
for nm, w, l, off, sd in (('towel_a', .46, .92, .10, 1), ('towel_b', .42, .80, -.16, 4)):
    V, F, uv = sheet(30, 60, lambda U, W: np.stack([(U - .5) * w + .03 * np.sin(W * 7 + sd), .03 + .02 * noise(np.stack([U * 5, W * 5], -1), sd) + .05 * np.abs(W - .5), (W - .5) * l + off + .06 * (U - .5)], -1)); sim(nm, V, F, uv * (w, l), 60, mass=.5, bend=1.4, stiff=14, view=((0, -.2, 0), 1.6, 30, 12), dist=.008, mt='towel', fric=16)
clear(); slab('back', (0, -.4, -.05), (1.2, 1.6, .06))
HOOD = [(-.25, 0), (.25, 0), (.26, .42), (.33, .10), (.43, .13), (.36, .60), (.20, .68), (.13, .70), (.15, .93), (0, .99), (-.15, .93), (-.13, .70), (-.20, .68), (-.36, .60), (-.43, .13), (-.33, .10), (-.26, .42)]
V, F, uv = garment(HOOD, .024); V = V - A((0, .72, -.03)); V[:, 2] += .02 * np.sin(V[:, 0] * 14) + .01; pin = np.argsort(np.linalg.norm(V - A((0.02, .02, -.01)), axis=1))[:7]; sim('hoodie_hung', V, F, uv, 70, press=.15, mass=.45, bend=1.2, stiff=14, pins=pin, view=((0, -.35, 0), 1.9, 20, 8), dist=.006, mt='jersey')
JKT = [(-.27, 0), (.27, 0), (.27, .44), (.35, .08), (.46, .11), (.38, .62), (.20, .71), (.10, .73), (.09, .79), (-.09, .79), (-.10, .73), (-.20, .71), (-.38, .62), (-.46, .11), (-.35, .08), (-.27, .44)]
V, F, uv = garment(JKT, .026); V = V - A((0, .74, -.03)); V[:, 2] += .025 * np.cos(V[:, 0] * 9) + .01; pin = np.argsort(np.linalg.norm(V - A((0, .02, -.01)), axis=1))[:7]; sim('jacket_hung', V, F, uv, 70, press=.5, mass=.7, bend=5, stiff=20, pins=pin, view=((0, -.35, 0), 1.9, 20, 8), dist=.007, mt='nylon')
clear(); slab('ground', (0, -.03, 0), (2, .06, 2), fr=20)
Rr = R('x', -90)[:3, :3]
V, F, uv = garment(HOOD, .024); V = (V - A((0, .45, 0))) @ (R('y', 20)[:3, :3] @ Rr).T; V[:, 0] *= .72; V[:, 1] += .12 + .07 * np.sin(V[:, 0] * 17) + .10 * np.abs(V[:, 2]); sim('hoodie_pile', V, F, uv, 70, press=.15, mass=.45, bend=1.0, stiff=12, view=((0, .05, 0), 1.6, 30, 40), dist=.006, mt='jersey', fric=12)
JEAN = [(-.20, 0), (-.05, 0), (.0, .70), (.05, 0), (.20, 0), (.21, .96), (-.21, .96)]
V, F, uv = garment(JEAN, .024); V = (V - A((0, .5, 0))) @ (R('y', -35)[:3, :3] @ Rr).T; V[:, 0] *= .8; V[:, 2] *= .62; V[:, 1] += .10 + .08 * np.sin(V[:, 2] * 15 + V[:, 0] * 4); sim('jeans_pile', V, F, uv, 66, press=.1, mass=.6, bend=2.0, stiff=16, view=((0, .05, 0), 1.6, 30, 40), dist=.006, mt='denim', fric=12)
V, F, uv = sheet(46, 60, lambda U, W: np.stack([(U - .5) * .9 + .05 * np.sin(W * 13), .10 + .09 * np.sin(U * 13 + W * 4) + .06 * np.sin(W * 19), (W - .5) * .8 + .05 * np.sin(U * 9)], -1)); sim('blanket_pile', V, F, uv * (1.3, 1.6), 70, mass=.5, bend=1.6, stiff=12, view=((0, .05, 0), 1.8, 30, 35), dist=.009, mt='fleece', fric=14)
V, F, uv = sheet(26, 26, lambda U, W: np.stack([(U - .5) * .20 + .02 * np.sin(W * 9), .06 + .05 * np.sin(U * 9 + W * 6), (W - .5) * .20], -1)); sim('rag', V, F, uv * .34, 50, mass=.3, bend=.4, stiff=10, view=((0, .02, 0), .6, 30, 35), dist=.004, mt='towel', fric=14)
clear(); print('cloth done')
