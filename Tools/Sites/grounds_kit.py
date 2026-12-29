"""The workbench of the grounds, on top of the bus builder's kit (Tools/Set/Bus/kit.py: Part and its shapes, same axes: x along the road, y up, z away from it, metres).
A site is made of pieces that stand where they are (P), merged by block, and of things from a shared library (thing), placed many times (put). finish() writes both for GroundsBuild.cs."""
import importlib, os, re, sys
for q in ('~/vibecoding/DaySheet/Tools/Set/Bus', '~/vibecoding/DaySheet/Tools/Sites'):
    q = os.path.expanduser(q); q in sys.path or sys.path.insert(0, q)
import mats, grounds_mats, kit, props
for q in (mats, grounds_mats, kit, props): importlib.reload(q)
from kit import *; import kit
GA = ROOT + '/Assets/DS/Art/Sites/Grounds/'; GT = ROOT + '/Tools/Sites/'; props.PR.update(json.load(open(HERE + 'sprints.json'))); STREET_PR = set(json.load(open(HERE + 'sprints.json'))); OWN_PR = json.load(open(GT + 'grounds_prints.json')); props.PR.update(OWN_PR); OWN2 = json.load(open(GT + 'grounds_prints2.json')); props.PR.update(OWN2)
def _img(name, data=False):
    for d in (ART + 'BusTex/', ART + 'BusTex/4k/', ART + 'StreetTex/', ART + 'StreetTex/4k/', GA + 'Tex/', GA + 'Tex/4k/', GA + 'Cards/', ROOT + '/Assets/DS/Art/Venue/Tex/'):
        for e in ('.jpg', '.png'):
            if os.path.exists(d + name + e): i = bpy.data.images.load(d + name + e, check_existing=True); i.colorspace_settings.name = 'Non-Color' if data else 'sRGB'; return i
kit.img = _img
_box = Part.box
def thin(s, c, d, m, r=None, **k): return _box(s, c, d, m, 0 if r is None or r <= 0 else r, **k)      # sharp unless somebody asks for a rounded edge: most of this is seen from the street
Part.box = thin

# ---------------------------------------------------------------- the site
class G: id = ''; spec = {}; mesh = {}; order = []; lib = {}; nodes = []; solids = []; spots = []; zones = []; lamps = []; lights = []; queue = []; probe = None; movers = []
def begin(id, wipe=True):
    G.id = id; G.spec = json.load(open(GT + 'specs/%s.json' % id)); G.mesh = {}; G.order = []; G.nodes = []; G.solids = []; G.spots = []; G.zones = []; G.lamps = []; G.lights = []; G.queue = []; G.movers = []; G.probe = None; G.hours = []; G.mist = []; kit.rnd.seed(7)
    if wipe:
        for c in list(bpy.data.collections):
            for o in list(c.objects): bpy.data.objects.remove(o)
            bpy.data.collections.remove(c)
        for o in list(bpy.data.objects): bpy.data.objects.remove(o)
        for m in list(bpy.data.meshes):
            if not m.users: bpy.data.meshes.remove(m)
        for m in list(bpy.data.materials): bpy.data.materials.remove(m)
    coll('site'); coll('things'); shade(); [setattr(a.spaces[0], 'clip_end', 1500) for w in bpy.context.window_manager.windows for a in w.screen.areas if a.type == 'VIEW_3D']

def flat(s):
    """a Part as triangles: points, normals, uv, colours, triangles by material"""
    V = np.concatenate(s.V); L = np.concatenate(s.L); N = np.concatenate(s.LN); U = np.concatenate(s.UV); C = np.concatenate(s.C); FS = np.concatenate(s.FS); FM = np.concatenate(s.FM); st = np.concatenate([[0], np.cumsum(FS)[:-1]]); T = np.concatenate([np.stack([st, st + 1, st + 2], -1), np.stack([st, st + 2, st + 3], -1)[FS == 4]]); M = np.concatenate([FM, FM[FS == 4]])
    return dict(V=V[L].astype('f4'), N=N.astype('f4'), U=U.astype('f4'), C=np.clip(np.round(C * 255), 0, 255).astype('u1'), T=T, M=M, mats=list(s.mats))
def join(L):
    mats = []; V, N, U, C, T, M = [], [], [], [], [], []; o = 0
    for d in L:
        ix = A([(mats.append(m) or len(mats) - 1) if m not in mats else mats.index(m) for m in d['mats']]); V.append(d['V']); N.append(d['N']); U.append(d['U']); C.append(d['C']); T.append(d['T'] + o); M.append(ix[d['M']]); o += len(d['V'])
    return dict(V=np.concatenate(V), N=np.concatenate(N), U=np.concatenate(U), C=np.concatenate(C), T=np.concatenate(T), M=np.concatenate(M), mats=mats)
def weld(d):
    K = np.concatenate([np.round(d['V'] * 4000).astype('i4'), np.round(d['N'] * 400).astype('i4'), np.round(d['U'] * 4000).astype('i4'), d['C'].astype('i4')], 1); K = np.ascontiguousarray(K); _, f, inv = np.unique(K.view(np.dtype((np.void, K.dtype.itemsize * K.shape[1]))).ravel(), return_index=True, return_inverse=True); return dict(d, V=d['V'][f], N=d['N'][f], U=d['U'][f], C=d['C'][f], T=inv.ravel()[d['T']])
def write_gnd(path, items):
    """GND1, length of the list, the list (json), then per mesh: points f4 x3, normals i1 x4, uv f4 x2, colours u1 x4, triangles u2 or u4 by material"""
    head, blob, at = [], [], 0
    for n, d in items:
        d = weld(d); o = np.argsort(d['M'], kind='stable'); T, M = d['T'][o], d['M'][o]; big = len(d['V']) > 65000; subs = [dict(mat=m, start=int((M < i).sum()) * 3, count=int((M == i).sum()) * 3) for i, m in enumerate(d['mats'])]; N8 = np.zeros((len(d['V']), 4), 'i1'); N8[:, :3] = np.round(d['N'] * 127)
        b = d['V'].astype('<f4').tobytes() + N8.tobytes() + d['U'].astype('<f4').tobytes() + d['C'].tobytes() + T.astype('<u4' if big else '<u2').tobytes(); b += b'\0' * (-len(b) % 4); head.append(dict(name=n, verts=len(d['V']), idx=T.size, big=big, at=at, subs=[q for q in subs if q['count']])); blob.append(b); at += len(b)
    h = json.dumps(dict(meshes=head)).encode(); h += b' ' * (-len(h) % 4); os.makedirs(os.path.dirname(path), exist_ok=True); new = b'GND1' + struct.pack('<i', len(h)) + h + b''.join(blob)
    if os.path.exists(path) and open(path, 'rb').read() == new: return len(new)          # nothing new: Unity need not read it again
    open(path + '.tmp', 'wb').write(new); os.replace(path + '.tmp', path); return len(new)

class GP(Part):
    """a piece of this one site. block: pieces of the same block become one mesh"""
    def __init__(s, name, block=None, layer='Prop', shadow=True): Part.__init__(s, 'G_' + name, 'site'); s.block = block or name; s.layer = layer; s.shadow = shadow
    def done(s, view=None, draw=True):
        if not s.V: return
        o = Part.done(s, view, draw); q = G.mesh.setdefault(s.block, dict(L=[], layer=s.layer, shadow=s.shadow)); q['L'].append(flat(s)); return o
P = GP
MAKERS = {}
def maker(f): MAKERS[f.__name__] = f; return f
def thing(name):
    """a library thing, made when it is first asked for. In its words 1_6 means 1.6"""
    if name in G.lib: return G.lib[name]
    f, _, a = name.partition('.'); p = Part('T_' + name, 'things'); p.sol = []; MAKERS[f](p, *[re.sub(r'^(\d+)_(\d+)$', r'\1.\2', q) for q in a.split('.')] if a else ()); d = flat(p); G.lib[name] = dict(d=d, sol=p.sol); me = bpy.data.meshes.get('T_' + name)
    o = p.done(draw=False); G.lib[name]['me'] = o.data; bpy.data.objects.remove(o); write_gnd(GA + 'Mesh/lib/%s.gnd' % name, [(name, d)]); return G.lib[name]
CB = np.array([[-1, 0, 0, 0], [0, 0, -1, 0], [0, 1, 0, 0], [0, 0, 0, 1.]])
def put(name, x, y, z, ry=0, s=1, rx=0, rz=0, swap=None, solid=True, shadow=True, kind='', args=None, layer='Prop', M=None, group=''):
    """name: one of ours; 'v:name' a thing of La Maroquinerie; 's:name' a piece of rue Boyer (it is moved from where it stands there). Returns the number of the node"""
    from mathutils import Matrix
    m = (np.eye(4) if M is None else M) @ T(x, y, z) @ R('y', ry) @ R('x', rx) @ R('z', rz) @ (S(s, s, s) if np.isscalar(s) else S(*s)); k = np.linalg.norm(m[:3, :3], axis=0); r = m[:3, :3] / k; q = Matrix(r.tolist()).to_quaternion()
    G.nodes.append(dict(m=name, p=[round(float(v), 4) for v in m[:3, 3]], r=[round(v, 6) for v in (q.x, q.y, q.z, q.w)], s=[round(float(v), 4) for v in k], swap=['%s=%s' % i for i in (swap or {}).items()], shadow=bool(shadow), kind=kind, args=json.dumps(args) if args else '', layer=layer, group=group))
    if ':' not in name:
        d = thing(name); o = bpy.data.objects.new(name, d['me']); o.matrix_world = Matrix((CB @ m @ CB.T).tolist()); coll('things').objects.link(o)
        if solid and not group:
            for x0, x1, y0, y1, z0, z1 in d['sol']: c = m @ A(((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2, 1)); G.solids.append(dict(c=[round(float(v), 3) for v in c[:3]], s=[round(float(v), 3) for v in A((x1 - x0, y1 - y0, z1 - z0)) * k], ry=round(math.degrees(math.atan2(r[0, 2], r[2, 2])), 2), g=0))
    return len(G.nodes) - 1
def solid(x0, x1, y0, y1, z0, z1, g=0, ry=0):
    """a box one cannot walk through. g: ground to walk on. Ground stops at the walls of the building: floors and cellar stairs in there have their own colliders (Rooms)"""
    x0, x1, z0, z1 = min(x0, x1), max(x0, x1), min(z0, z1), max(z0, z1)
    for a, b, c, d in cut(x0, x1, z0, z1) if g and not ry else [(x0, x1, z0, z1)]: G.solids.append(dict(c=[round(float(p + q) / 2, 3) for p, q in ((a, b), (y0, y1), (c, d))], s=[round(abs(float(q - p)), 3) for p, q in ((a, b), (y0, y1), (c, d))], ry=ry, g=int(g)))
def wall_solid(a, b, h, d=.2, y=0):
    """a thin upright box from a to b (x, z)"""
    a, b = A(a, float), A(b, float); e = b - a; c = (a + b) / 2; G.solids.append(dict(c=[round(float(c[0]), 3), y + h / 2, round(float(c[1]), 3)], s=[round(float(np.hypot(*e)), 3), h, d], ry=round(-math.degrees(math.atan2(e[1], e[0])), 2), g=0))
def spot(place, x, z, yaw=0, pose='stand', only='', look=None, y=0): G.spots.append(dict(place=place, p=[round(float(v), 3) for v in (x, y, z)], ry=round(float(yaw), 1), pose=pose, only=only, look=list(map(float, look)) if look else []))
def zone(place, x0, x1, z0, z1, y0=-.4, y1=9, room='street', quiet=0): G.zones.append(dict(place=place, lo=[x0, y0, z0], hi=[x1, y1, z1], room=room, quiet=quiet))
def light(name, x, y, z, lumen, colour=(1, .74, .46), rng=6, aim=None, angle=120, inner=50, night=False, **into):
    """into: indoors=True, cd=candela, and from/to in minutes: a light with shadows that falls through a window into a room"""
    G.lights.append(dict(into, n=name, p=[x, y, z], lumen=lumen, colour=list(colour), range=rng, aim=list(aim) if aim else [], angle=angle, inner=inner, night=night))
SODIUM, LEDW = (1, .54, .20), (1, .80, .60)
def lamp(kind, x, z, ry=0, y=0, lumen=7500, colour=SODIUM, rng=24, shadow=False, led=False):
    """a street lamp of the library. Its maker leaves the place of the bulb in LAMPS. ry 0: the arm points to +z"""
    bulb, lit = ('g_led', 'g_led_lit') if led else ('sodium', 'sodium_lit'); colour = LEDW if led else colour; i = put(kind, x, y, z, ry, shadow=False, swap={'sodium': 'g_led'} if led else None); b = LAMPS[kind]; m = T(x, y, z) @ R('y', ry); q = m @ A((*b, 1.)); G.lamps.append(dict(node=i, p=[round(float(v), 3) for v in q[:3]], ry=ry, lumen=lumen, colour=list(colour), range=rng, shadow=shadow, bulb=bulb, lit=lit))
def mover(name, kind, at=(0, 0, 0), ry=0, way=(), **k):
    """things put with group=name move together. kind: turn (Spinner), drift (Drifter: way, a round of points), pass (Passer: way = from, to). k: the numbers of the component"""
    G.movers.append(dict(n=name, kind=kind, p=list(map(float, at)), ry=float(ry), way=[dict(v=list(map(float, q))) for q in way], k=[dict(n=a, x=float(b)) for a, b in k.items()]))
LAMPS = {}
def line_up(path, n=34, gap=.72):
    """the queue: two by two along a path of (x, z), the first pair at its start, everybody looking towards it"""
    P_ = A(path, float); d = np.hypot(*np.diff(P_, axis=0).T); at = np.concatenate([[0], np.cumsum(d)]); rn = random.Random(5)
    for i in range(n):
        u = (i // 2) * gap + (i % 2) * .12 + .1; u = min(u, at[-1] - .01); k = max(0, np.searchsorted(at, u, 'right') - 1); f = (u - at[k]) / d[k]; c = P_[k] * (1 - f) + P_[k + 1] * f; e = (P_[k] - P_[k + 1]) / d[k]; sd = A((-e[1], e[0])) * (.27 if i % 2 else -.27); q = c + sd; yaw = math.degrees(math.atan2(e[0], e[1])); G.queue.append([round(float(q[0]), 3), 0, round(float(q[1]), 3), round(yaw, 1)]); spot('queue', q[0], q[1], yaw + rn.uniform(-25, 25))
    lo, hi = P_.min(0) - .6, P_.max(0) + .6; zone('queue', lo[0], hi[0], lo[1], hi[1], -.3, 6)

# ---------------------------------------------------------------- the ground
def nz(x, z, a, b, s): return noise(np.stack([x * a, z * b], -1), s)
def grid(p, x0, x1, z0, z1, y, m, dx=.8, dz=.4, col=None, bend=None):
    """a flat piece of ground with a fine enough net for puddles and dirt. y: height or function; col(x, z): water, dirt, wear, occlusion"""
    nx, nz_ = max(1, int(round((x1 - x0) / dx))), max(1, int(round(abs(z1 - z0) / dz))); U, Q = np.meshgrid(np.linspace(x0, x1, nx + 1), np.linspace(z0, z1, nz_ + 1), indexing='ij'); Y = y(U, Q) if callable(y) else np.full(U.shape, float(y)); C = np.stack(list(col(U, Q)) if col else [0 * U, 0 * U + .2, 0 * U, 0 * U + 1], -1).reshape(-1, 4); V = np.stack([U, Y, Q], -1).reshape(-1, 3); uv = V[:, (0, 2)].copy()
    if bend is not None: V = bend(V)
    i = (np.arange(nx)[:, None] * (nz_ + 1) + np.arange(nz_)[None]).ravel(); F = np.stack([i, i + 1, i + nz_ + 2, i + nz_ + 1], -1); p.add(V, F, m, np.tile((0, 1., 0), (len(V), 1)), uv, col=C)
def wet(edge=None, much=1., dirt=.25, seed=5):
    """where water stands: hollows, and along an edge (z of the gutters)"""
    def f(x, z):
        n = nz(x, z, .22, .45, seed); e = 0 * x
        for g in edge or (): e = np.maximum(e, np.clip(1 - np.abs(z - g) / 1.3, 0, 1))
        return np.clip((.22 + .75 * e * n * 1.3 + .7 * np.clip(n - .55, 0, 1)) * much, 0, 1), np.clip(e ** 3 * .8 + dirt, 0, 1), 0 * x, 0 * x + 1
    return f
def foot(walls, much=.9):
    """a pavement: dirt gathers at the foot of walls (z values), a few shallow puddles"""
    def f(x, z):
        d = np.min([np.abs(z - w) for w in walls], 0); e = np.clip(1 - d * 2.2, 0, 1); return np.clip(nz(x, z, .35, .8, 8) * 1.2 - .35, 0, 1), e * much + .1, 0 * x, 1 - .35 * np.clip(1 - d * 4, 0, 1)
    return f
def road(x0=-62, x1=62, z0=-7.5, z1=-2, m='road', centre=None, kerb=True, gut='gutter', far=None):
    """the road in front of every site. far: how far it goes on where nobody walks"""
    p = P('road', 'ground', 'Ground', False); w = z1 - z0; c = (z0 + z1) / 2; h = w / 2 - .4; Y = lambda x, z: -.12 + .03 * (1 - np.clip(np.abs(z - c) / h, 0, 1) ** 2) - .012 * nz(x, z, .3, .5, 2); grid(p, x0, x1, z0 + .3, z1 - .3, Y, m, .8, .35, wet((z0, z1)))
    for a, b in ((z0, z0 + .3), (z1 - .3, z1)): grid(p, x0, x1, a, b, -.123, gut, 1, .15, lambda x, z: (.5 + .4 * nz(x, z, .5, 1, 3), 0 * x + .7, 0 * x, 0 * x + .9))
    if far:
        for a, b in ((far[0], x0), (x1, far[1])): grid(p, a, b, z0, z1, -.10, m, 4, 1.4, wet((z0, z1)))
    solid(x0 - 1, x1 + 1, -.5, -.115, z0 - .02, z1 + .02, 1); p.done(); kerb and kerbs(x0, x1, z1 + .001, 1); kerb and kerbs(x0, x1, z0 - .001, -1)
def kerbs(x0, x1, z, s, m='kerb', h=.0, w=.14, drop=()):
    """kerb stones along x. s: the side the pavement is on. drop: (x0, x1) where it is lowered for wheels"""
    p = P('kerb%d' % (z * 10), 'ground', 'Ground', False); solid(x0, x1, -.5, h, z, z + s * (w + .02), 1)
    for x in np.arange(x0 + .5, x1, 1.0):
        lo = any(a < x < b for a, b in drop); p.box((x, -.075 + h - (.09 if lo else 0), z + s * w / 2), (.988, .16, w), m, r=.016, seg=1, off=(x * .37, 0), col=(.90 + .16 * rnd.random(),) * 3)
    p.done(draw=False)
def cut(x0, x1, z0, z1, holes=None):
    """this rectangle without the footprints of the building, which has floors of its own. holes: (x0, x1, z0, z1) of your own instead"""
    L = [(x0, x1, z0, z1)]
    for r_ in ([b['r'] for b in (G.spec.get('building') or [])] if holes is None else holes):
        a0, a1, c0, c1 = r_; N = []
        for p0, p1, q0, q1 in L:
            if a1 <= p0 + .02 or a0 >= p1 - .02 or c1 <= q0 + .02 or c0 >= q1 - .02: N.append((p0, p1, q0, q1)); continue
            m0, m1 = max(p0, a0), min(p1, a1); N += [q for q in ((p0, m0, q0, q1), (m1, p1, q0, q1), (m0, m1, q0, c0), (m0, m1, c1, q1)) if q[1] - q[0] > .02 and q[3] - q[2] > .02]
        L = N
    return L
def pavement(x0, x1, z0, z1, m='pave', y=0, walls=None, name=None, col=None, dx=.8, dz=.4):
    p = P(name or 'pave%d_%d' % (x0, z0 * 10), 'ground', 'Ground', False); [grid(p, *q, y, m, dx, dz, col or foot(walls if walls is not None else (z1,))) for q in cut(x0, x1, z0, z1)]; solid(x0, x1, -.5, y, z0, z1, 1); p.done(draw=False)

def calm():
    """boxes indoors where the renderer looks for no reflections in its own picture: in small rooms it finds the lamp or nothing, and every tap, tile and latch gets white edges and sparks"""
    b = [(q['r'], q['h']) for q in G.spec.get('building', [])]; return [dict(lo=[r[0] + .05, -.2, r[2] + .05], hi=[r[1] - .05, h, r[3] - .05], free=0) for r, h in b] if G.id == 'home' else [dict(lo=[r[0] + .05, 3.15, r[2] + .05], hi=[r[1] - .05, h, r[3] - .05], free=0) for r, h in b[:1]] if G.id.endswith('_hotel') else []
def finish(size=True):
    items = [(n, join(q['L'])) for n, q in G.mesh.items()]; b = write_gnd(GA + 'Mesh/%s.gnd' % G.id, items); grounds_mats.write(GA + 'Mesh/mats.json')
    blocks = [dict(m=n, layer=G.mesh[n]['layer'], shadow=G.mesh[n]['shadow']) for n, _ in items]; json.dump(dict(id=G.id, blocks=blocks, nodes=G.nodes, solids=G.solids, spots=G.spots, zones=G.zones, lamps=G.lamps, lights=G.lights, queue=[dict(v=q) for q in G.queue], movers=G.movers, hours=G.hours, mist=G.mist, calm=calm(), probe=G.probe or [0, 2.2, -4, 110, 30, 90]), open(GA + 'Mesh/%s.json' % G.id, 'w'))
    t = sum(len(d['T']) for _, d in items); u = sum(len(G.lib[n['m']]['d']['T']) for n in G.nodes if ':' not in n['m']); print('%s: %d blocks %dk triangles %.1f MB, %d things %dk triangles, %d solids, %d spots, %d lamps' % (G.id, len(items), t / 1000, b / 1e6, len(G.nodes), u / 1000, len(G.solids), len(G.spots), len(G.lamps)))
def sign(p, n, M, k=1, lit=False, lift=.004, col=(1, 1, 1)):
    """a print of our own sheet or of rue Boyer's, lying in the xy plane of M"""
    props.sheet(p, n, M, k, 'sprint' if n in STREET_PR and n not in OWN2 else ('g_print2' if n in OWN2 else 'g_print') + ('lit' if lit else ''), lift=lift, col=col)
