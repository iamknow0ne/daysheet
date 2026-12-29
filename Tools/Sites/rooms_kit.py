"""Rooms: the kit for the other houses of the tour. It stands on La Maroquinerie's kit (Tools/Venue/kit.py): same axes, same parts, same materials.
New here: a plan of rooms and openings that cuts its own walls, facades, roofs, vaults, trusses, galleries, mouldings, and the numbers a Site needs."""
import bpy, json, math, os, random, struct, importlib, contextlib
import numpy as np
SITES = os.path.dirname(os.path.abspath(__file__)); VENUE = os.path.realpath(SITES + '/../Venue'); OUT = os.path.realpath(SITES + '/../..') + '/Assets/DS/Art/Sites/Rooms'
def bring(f):
    """Runs a script as if it stood here."""
    globals()['__file__'] = f; exec(compile(open(f, encoding='utf8').read(), f, 'exec'), globals())
bring(VENUE + '/kit.py')

# ---------------------------------------------------------------- La Maroquinerie's things, from the files Unity reads
def read_dsm(f):
    b = open(f, 'rb').read(); n = struct.unpack('<i', b[4:8])[0]; head = json.loads(b[8:8 + n])['meshes']; base = 8 + n
    for m in head:
        o = base + m['at']; k = m['verts']; V = np.frombuffer(b, '<f4', k * 3, o).reshape(-1, 3).astype(float); N = np.frombuffer(b, '<f4', k * 3, o + k * 12).reshape(-1, 3).astype(float); U = np.frombuffer(b, '<f4', k * 2, o + k * 24).reshape(-1, 2).astype(float); F = np.frombuffer(b, '<u4', m['idx'], o + k * 32).reshape(-1, 3).astype(int); g = Geo()
        for s in m['subs']:
            f3 = F[s['start'] // 3:(s['start'] + s['count']) // 3]; u, inv = np.unique(f3, return_inverse=True); g.by.setdefault(s['mat'], []).append((V[u], N[u], U[u], inv.reshape(-1, 3)))
        yield m['name'], g
def library():
    for n in ('parts', 'ph', 'up_parts'):
        for k, g in read_dsm(ART + '/Mesh/%s.dsm' % n): LIB[k] = g
if 'case_long' not in LIB: library(); print(len(LIB), 'things from La Maroquinerie')
OLD = globals().get('OLD') or set(LIB)
def more():
    """The second box of borrowed things (rooms_more.py): only what a house uses goes into its own file."""
    f = OUT + '/Mesh/more.dsm'
    if not os.path.exists(f): return set()
    names = {m['name'] for m in json.load(open(OUT + '/Mesh/more_mats.json'))['meshes']}
    if not names <= set(LIB):
        for k, g in read_dsm(f): LIB[k] = g
    return names
SIZE = {}
def size(n):
    if n not in SIZE: lo, hi = LIB[n].bounds(); SIZE[n] = hi - lo
    return SIZE[n]

bring(VENUE + '/mats.py'); KNOWN = globals().get('KNOWN') or set(MATS)
_tex_file = tex_file
STREET = ROOT + '/Assets/DS/Art/Set/StreetTex'
def tex_file(t, k):
    for r in (OUT + '/Tex/', OUT + '/Prop/', OUT + '/Cards/4k/', STREET + '/'):
        for e in ('.jpg', '.png'):
            if os.path.exists(r + t + k + e): return r + t + k + e
    return _tex_file(t, k)
bring(VENUE + '/site.py'); __file__ = SITES + '/rooms_kit.py'

_card = card
def card(*a, **k):
    if St.geo is not None: return _card(*a, **k)
    with obj('card', col='none', shadow=False): _card(*a, **k)
def redraw():
    for a in bpy.context.window.screen.areas: a.tag_redraw() if a.type == 'VIEW_3D' else None
    Plan.drawn = getattr(Plan, 'drawn', 0) + 1
    if Plan.drawn % 12 == 0:
        try: bpy.ops.wm.redraw_timer(type='DRAW_WIN_SWAP', iterations=1)
        except Exception: pass
def L(g, k=4000): return 'L.%s.%d' % (g, k)
def St_put(g, x, y, z, ry=0, s=1, rx=0, rz=0):
    if St.geo is None and isinstance(g, str): return put(g, x, y, z, ry, s, rx=rx, rz=rz, col='none')
    g = LIB[g] if isinstance(g, str) else g
    with at(x, y, z, ry, s, rx, rz): [St.geo.add(m, *c) for m, ch in g.by.items() for c in ch]
def rowof(items, w, z, y, step, seed):
    q = random.Random(seed); x = -w / 2 + step / 2
    while x < w / 2 - step / 3: St_put(q.choice(items), x, y, z + q.uniform(-.008, .008), q.uniform(-40, 40)); x += step

# ---------------------------------------------------------------- a site
class Rm:
    def __init__(s, **k): s.__dict__.update(k)
    @property
    def cx(s): return (s.x0 + s.x1) / 2
    @property
    def cz(s): return (s.z0 + s.z1) / 2
class Plan: rooms = []; ops = []; faces = []; panes = []; site = {}; spec = {}; made = []; names = {}; sees = {}; solid = []; deep = 0
def begin(spec):
    Plan.rooms = []; Plan.ops = []; Plan.faces = []; Plan.panes = []; Plan.site = {}; Plan.spec = spec; Plan.made = []; Plan.names = {}; Plan.sees = {}; Plan.solid = []; Plan.deep = 0
    for o in list(bpy.data.objects):
        if o.name != 'snapcam': bpy.data.objects.remove(o, do_unlink=True)
    for m in list(bpy.data.meshes):
        if m.users == 0: bpy.data.meshes.remove(m)
    for l in list(bpy.data.lights): bpy.data.lights.remove(l) if l.users == 0 else None
    module(spec['id'])
_obj = obj
def obj(name, *a, **k):
    n = Plan.names.get(name, 0); Plan.names[name] = n + 1; return _obj(name if n == 0 else '%s_%d' % (name, n), *a, **k)
_part = part
@contextlib.contextmanager
def part(name):
    with _part(name) as g: yield g
    SIZE.pop(name, None); Plan.made.append(name) if name not in Plan.made else None
def relit(p, circuit, k=None):
    """The same lamp on another circuit or in another colour."""
    n = '%s~%s%s' % (p, circuit, k or '')
    if n in LIB and n in Plan.made: return n
    g = Geo()
    for m, ch in LIB[p].by.items():
        if m.startswith('L.'): q = m.split('.'); m = 'L.%s.%s' % (circuit, k or q[2])
        g.by.setdefault(m, []).extend(ch)
    LIB[n] = g; old = bpy.data.meshes.get('p_' + n); Plan.made.append(n)
    if old: bpy.data.meshes.remove(old)
    return n
def dyed(p, **to):
    """The same thing in another material: dyed('baffle', p_x='p_red')."""
    n = p + '~' + '_'.join('%s' % v for v in to.values())
    if n in LIB and n in Plan.made: return n
    g = Geo(); [g.by.setdefault(to.get(m, m), []).extend(ch) for m, ch in LIB[p].by.items()]; LIB[n] = g; old = bpy.data.meshes.get('p_' + n); old and bpy.data.meshes.remove(old); Plan.made.append(n); return n

# ---------------------------------------------------------------- rooms and the holes in their walls
SIDE = dict(W=('x', 1), E=('x', -1), S=('z', 1), N=('z', -1))
def room(id, x0, x1, z0, z1, y0=0, y1=2.7, wall='white_plaster', floor='lino_grey', ceil='ceil_white', base=None, dado=None, tone=.5, place='', echo='small', quiet=0, reveal=None, ev=.1, name=None, shut=True, top=None, air=True):
    """A box of air. wall: one material or a dict by side W E S N (None: no wall there). tone: how much light the walls throw back. place: id of the zone. top: draws its own ceiling."""
    r = Rm(id=id, name=name or id, x0=x0, x1=x1, z0=z0, z1=z1, y0=y0, y1=y1, wall=wall if isinstance(wall, dict) else dict.fromkeys('WESN', wall), floor=floor, ceil=ceil, base=base, dado=dado, tone=tone, place=place, echo=echo, quiet=quiet, reveal=reveal, ev=ev, shut=shut, top=top, air=air); Plan.rooms.append(r)
    for s, (ax, sg) in SIDE.items():
        if r.wall.get(s): Plan.faces.append(dict(ax=ax, c=x0 if s == 'W' else x1 if s == 'E' else z0 if s == 'S' else z1, s=sg, u0=z0 if ax == 'x' else x0, u1=z1 if ax == 'x' else x1, v0=y0, v1=y1, room=id))
    if place: zone(place, x0, x1, y0 - .15, y1, z0, z1, echo, quiet)
    return r
def shell(mat, r, y0, y1, sides='WESN', name='shell', skip=(), top=None):
    """The outside of a rectangle of walls. skip: (side, u0, u1, v0, v1) where another building stands against it."""
    for s in sides:
        ax, sg = SIDE[s]; c = dict(W=r[0], E=r[1], S=r[2], N=r[3])[s]; Plan.faces.append(dict(ax=ax, c=c, s=-sg, u0=r[2] if ax == 'x' else r[0], u1=r[3] if ax == 'x' else r[1], v0=y0, v1=y1, room='outside', mat=mat if isinstance(mat, str) else mat.get(s, mat.get('')), name=name, skip=[k[1:] for k in skip if k[0] == s]))
def outer(mat, ax, c, u0, u1, y0, y1, s, name='shell'):
    """One piece of outside wall. s: the way it looks."""
    Plan.faces.append(dict(ax=ax, c=c, s=s, u0=u0, u1=u1, v0=y0, v1=y1, room='outside', mat=mat, name=name))
def panel(mat, ax, c, u0, u1, y0, y1, s, room, name='panels'):
    """A wall inside a room that belongs to no box of its own, for example the outside of a cabin standing in a hall. Doors cut it like any other wall."""
    Plan.faces.append(dict(ax=ax, c=c, s=s, u0=u0, u1=u1, v0=y0, v1=y1, room=room, mat=mat, name=name, free=True))
def line_on_floor(mat, pts, w=.05, y=.0022):
    """Paint or tape on a floor along (x, z)."""
    for (a, b), (c, d) in zip(pts, pts[1:]): L_ = math.hypot(c - a, d - b); nx, nz = -(d - b) / L_ * w / 2, (c - a) / L_ * w / 2; quad(mat, (a + nx, y, b + nz), (c + nx, y, d + nz), (c - nx, y, d - nz), (a - nx, y, b - nz), (0, 1, 0))
def face(mat, ax, c, u0, u1, v0, v1, s, holes=(), off=0):
    """Flat wall. ax 'x': stands at x = c and runs along z. s: the way it looks along that axis."""
    c = c + s * off; hs = [h for h in holes if h[1] > u0 and h[0] < u1 and h[3] > v0 and h[2] < v1]; us = sorted({u0, u1, *[min(max(h[i], u0), u1) for h in hs for i in (0, 1)]}); vs = sorted({v0, v1, *[min(max(h[i], v0), v1) for h in hs for i in (2, 3)]})
    P = (lambda u, v: (c, v, u)) if ax == 'x' else (lambda u, v: (u, v, c)); n = (s, 0, 0) if ax == 'x' else (0, 0, s)
    for i in range(len(us) - 1):
        for j in range(len(vs) - 1):
            a, b, d, e = us[i], us[i + 1], vs[j], vs[j + 1]
            if b - a < 1e-5 or e - d < 1e-5 or any(h[0] < (a + b) / 2 < h[1] and h[2] < (d + e) / 2 < h[3] for h in hs): continue
            quad(mat, P(a, d), P(b, d), P(b, e), P(a, e), n, [(a, d), (b, d), (b, e), (a, e)])
def hole(ax, c, u, w, v0, v1, kind='hole', reveal=None, arch=0, **k):
    """An opening in every wall that stands within half a metre of c. arch: how far the top is curved."""
    o = dict(ax=ax, c=c, u0=u - w / 2, u1=u + w / 2, v0=v0, v1=v1, kind=kind, reveal=reveal, arch=arch, **k); Plan.ops.append(o); return o
def of_face(o, f): return f['ax'] == o['ax'] and abs(f['c'] - o['c']) < .5 and f['u0'] < (o['u0'] + o['u1']) / 2 < f['u1'] and f['v0'] - .3 < (o['v0'] + o['v1']) / 2 < f['v1'] + .3
def sides_of(o):
    """The two faces of the wall it goes through, and the rooms behind them."""
    lo = [f for f in Plan.faces if of_face(o, f) and f['s'] < 0 and f['c'] <= o['c'] + .02]; hi = [f for f in Plan.faces if of_face(o, f) and f['s'] > 0 and f['c'] >= o['c'] - .02]; lo = max(lo, key=lambda f: f['c'], default=None); hi = min(hi, key=lambda f: f['c'], default=None)
    return (lo['c'] if lo else o['c'] - .08, hi['c'] if hi else o['c'] + .08, lo['room'] if lo else None, hi['room'] if hi else None)
def holes_in(f): return [(o['u0'], o['u1'], o['v0'], o['v1']) for o in Plan.ops if of_face(o, f) and not (o.get('fake') and f['room'] != 'outside')] + [tuple(k) for k in f.get('skip', ())]
def arch_over(mat, ax, c, s, a, b, ys, yc, yt, k=12, uv=None):
    """The wall above a curved opening from a to b: the curve starts at ys, its middle is at yc, the wall goes on to yt."""
    P = (lambda u, v: (c, v, u)) if ax == 'x' else (lambda u, v: (u, v, c)); n = (s, 0, 0) if ax == 'x' else (0, 0, s); q = curve(a, b, ys, yc, k)
    for (u0, y0), (u1, y1) in zip(q, q[1:]): quad(mat, P(u0, y0), P(u1, y1), P(u1, yt), P(u0, yt), n, [(u0, y0), (u1, y1), (u1, yt), (u0, yt)])
def curve(a, b, ys, yc, k=12):
    w = (b - a) / 2; h = max(yc - ys, 1e-4); R_ = (w * w + h * h) / (2 * h); m = (a + b) / 2; t = math.asin(min(1, w / R_)); t = math.pi - t if h > w else t; return [(m + R_ * math.sin(x), yc - R_ + R_ * math.cos(x)) for x in np.linspace(-t, t, k + 1)]
def soffit(mat, ax, c0, c1, a, b, ys, yc, k=12, up=False, uv=1):
    """The underside of a curve between two planes: an arch, or a whole vault when the planes are far apart."""
    P = (lambda u, v, c: (c, v, u)) if ax == 'x' else (lambda u, v, c: (u, v, c)); q = curve(a, b, ys, yc, k); m = (a + b) / 2; w = (b - a) / 2; h = max(yc - ys, 1e-4); cy = yc - (w * w + h * h) / (2 * h); l = 0; V, N, U, F = [], [], [], []
    for i, (u, y) in enumerate(q):
        if i: l += math.hypot(u - q[i - 1][0], y - q[i - 1][1])
        d = np.array([m - u, cy - y]); d /= np.linalg.norm(d); d = -d if up else d
        for c in (c0, c1): V.append(P(u, y, c)); N.append(P(d[0], d[1], 0) if ax == 'z' else (0, d[1], d[0])); U.append((c, l))
        if i: j = i * 2; F += [[j - 2, j - 1, j + 1], [j - 2, j + 1, j]]
    St.geo.add(mat, V, N, U, F)

def raise_walls():
    """Draws every room and every facade that was planned, with all the holes, and lines the holes."""
    for r in Plan.rooms:
        o0 = St.room; St.room = r.id
        with obj('room_' + r.name, room=r.id, layer='Ground'):
            if r.floor: plate(r.floor, [(r.x0, r.z0), (r.x1, r.z0), (r.x1, r.z1), (r.x0, r.z1)], r.y0)
            if r.ceil and not r.top: plate(r.ceil, [(r.x0, r.z0), (r.x1, r.z0), (r.x1, r.z1), (r.x0, r.z1)], r.y1, False)
            for f in [f for f in Plan.faces if f['room'] == r.id and not f.get('free') and any(abs(f['c'] - q) < 1e-6 for q in ((r.x0, r.x1) if f['ax'] == 'x' else (r.z0, r.z1))) and (abs(f['u0'] - (r.z0 if f['ax'] == 'x' else r.x0)) < 1e-6) and f['v0'] == r.y0]:
                sd = ('W' if f['s'] > 0 else 'E') if f['ax'] == 'x' else ('S' if f['s'] > 0 else 'N'); hs = holes_in(f); face(r.wall[sd], f['ax'], f['c'], f['u0'], f['u1'], f['v0'], f['v1'], f['s'], hs)
                for o in [o for o in Plan.ops if o['arch'] and of_face(o, f) and not o.get('fake')]: arch_over(r.wall[sd], f['ax'], f['c'], f['s'], o['u0'], o['u1'], o['v1'] - o['arch'], o['v1'], o['v1'])
                low = [h for h in hs if h[2] < r.y0 + .08]
                if r.dado: face(r.dado[0], f['ax'], f['c'], f['u0'], f['u1'], f['v0'], f['v0'] + r.dado[1], f['s'], [(h[0] - .06, h[1] + .06, h[2], h[3]) for h in hs], .0015)
                if r.base: strip(r.base, f, r.y0, .1, low)
        St.room = o0
    for rn in sorted({f['room'] for f in Plan.faces if f.get('free')}):
        with obj('panels_' + rn, room=rn, layer='Ground'): [(face(f['mat'], f['ax'], f['c'], f['u0'], f['u1'], f['v0'], f['v1'], f['s'], holes_in(f)), [arch_over(f['mat'], f['ax'], f['c'], f['s'], o['u0'], o['u1'], o['v1'] - o['arch'], o['v1'], o['v1']) for o in Plan.ops if o['arch'] and of_face(o, f)]) for f in Plan.faces if f.get('free') and f['room'] == rn]
    for nm in sorted({f['name'] for f in Plan.faces if f['room'] == 'outside'}):
        with obj(nm, room='outside', layer='Ground'):
            for f in [f for f in Plan.faces if f['room'] == 'outside' and f['name'] == nm]:
                face(f['mat'], f['ax'], f['c'], f['u0'], f['u1'], f['v0'], f['v1'], f['s'], holes_in(f))
                for o in [o for o in Plan.ops if o['arch'] and of_face(o, f)]: arch_over(f['mat'], f['ax'], f['c'], f['s'], o['u0'], o['u1'], o['v1'] - o['arch'], o['v1'], o['v1'])
    for o in Plan.ops:
        lo, hi, a, b = sides_of(o); o['lo'], o['hi'], o['a'], o['b'] = lo, hi, a, b
        if o.get('fake') or o.get('bare'): continue
        ra = next((r for r in Plan.rooms if r.id in (a, b) and r.wall), None); m = o['reveal'] or (ra and (ra.reveal or next(v for v in ra.wall.values() if v))) or 'white_paint'; out = 'outside' in (a, b)
        with obj('reveal', room=[q for q in (a, b) if q and q != 'outside'][0] if any(q and q != 'outside' for q in (a, b)) else 'outside', layer='Ground', col='mesh'): lining(m, o, lo, hi, o.get('step'))
def lining(m, o, lo, hi, step=None):
    P = (lambda c, v, u: (c, v, u)) if o['ax'] == 'x' else (lambda c, v, u: (u, v, c)); Q = lambda d: P(d[0], d[1], d[2]); u0, u1, v0, v1 = o['u0'], o['u1'], o['v0'], o['v1']; ys = v1 - o['arch']
    for u, s in ((u0, 1), (u1, -1)): quad(m, P(lo, v0, u), P(hi, v0, u), P(hi, ys, u), P(lo, ys, u), Q((0, 0, s)))
    if o['arch']: soffit(m, o['ax'], lo, hi, u0, u1, ys, v1)
    else: quad(m, P(lo, v1, u0), P(hi, v1, u0), P(hi, v1, u1), P(lo, v1, u1), (0, -1, 0))
    fl = step or ('steel' if o['kind'] == 'door' else m); quad(fl, P(lo, v0 + (.003 if o['kind'] == 'door' else 0), u0), P(hi, v0 + (.003 if o['kind'] == 'door' else 0), u0), P(hi, v0 + (.003 if o['kind'] == 'door' else 0), u1), P(lo, v0 + (.003 if o['kind'] == 'door' else 0), u1), (0, 1, 0))
def strip(mat, f, y, h, holes, t=.016):
    """A skirting board along a wall, broken at the doors."""
    u = f['u0']
    for a, b in sorted([(q[0] - .05, q[1] + .05) for q in holes]) + [(f['u1'], f['u1'])]:
        if a - u > .04:
            m, l = (u + a) / 2, a - u
            box(mat, *((f['c'] + f['s'] * t / 2, y, m, t, h, l) if f['ax'] == 'x' else (m, y, f['c'] + f['s'] * t / 2, l, h, t)), .003)
        u = max(u, b)

# ---------------------------------------------------------------- doors and windows
def door(name, ax, c, u, w=.9, h=2.06, y=0, mat='white_paint', back=None, style='flush', into=1, hinge=0, room=None, en='', fr='', auto=True, start=0, lock='', double=False, trim='cream_paint', turn=92, extra=None, reveal=None, maker=None):
    """A door that works, in a hole of its own. into: which way along the axis it swings; hinge 0: at the lower end of the hole."""
    hole(ax, c, u, w, y, y + h, 'door', reveal); ry = 0 if ax == 'z' else -90; at_ = lambda q: (q, y, c) if ax == 'z' else (c, y, q); ends = ((u - w / 2 + .005, 1), (u + w / 2 - .005, -1)); use = ends if double else [ends[1 if hinge else 0]]; lw = (w - .02) / 2 if double else w - .02
    for i, (q, d) in enumerate(use):
        sg = d * into * (1 if ax == 'x' else -1) * turn; k = dict(open=sg, room=room, en=en, fr=fr, auto=auto, start=start, lock=lock); n = name + ('_%d' % (i + 1) if double else '')
        (maker or leaf)(n, *at_(q), ry, d * lw, h - .01, mat, style, back=back, extra=extra if i == 0 or not double else (lambda s, a, b: None), **k)
    if trim: Plan.ops[-1]['trim'] = (trim, y, h)
def trims():
    """Frames, once the walls know how thick they are."""
    for o in [o for o in Plan.ops if o.get('trim')]:
        m, y, h = o['trim']; c = (o['lo'] + o['hi']) / 2; t = o['hi'] - o['lo']; p, q = ((o['u0'], c), (o['u1'], c)) if o['ax'] == 'z' else ((c, o['u0']), (c, o['u1'])); r = next((q for q in (o['a'], o['b']) if q and q != 'outside'), 'outside')
        with obj('trim', room=r, col='none'): frame(m, p, q, y, h, min(t, .34) + .004)
def gleaf(name, x, y, z, ry, w, h, mat, style='', back=None, room=None, extra=None, **k):
    """A glazed door: a frame with panes."""
    s = 1 if w > 0 else -1; w = abs(w)
    with obj('door_' + name, room=room, col='mesh', layer='Use', kind='door', args=dict(open=k['open'], en=k['en'], fr=k['fr'], auto=k['auto'], start=k['start'], lock=k['lock']), pivot=(x, y, z, ry)):
        for a in (.05, w - .05): box(mat, s * a, .006, 0, .10, h - .012, .045, .004)
        for b, hh in ((.006, .24), (h - .13, .12), (1.02, .06)): box(mat, s * w / 2, b, 0, w - .19, hh, .045, .004)
        for sz in (-1, 1):
            quad('glass', (s * .1, .24, sz * .004), (s * (w - .1), .24, sz * .004), (s * (w - .1), h - .12, sz * .004), (s * .1, h - .12, sz * .004), (0, 0, sz)); tube('steel', [(s * (w - .05), .92, sz * .022), (s * (w - .05), .92, sz * .07), (s * (w - .05), 1.34, sz * .07), (s * (w - .05), 1.34, sz * .022)], .011, 10, .02)
        if extra: extra(s, w, h)
def pleaf(name, x, y, z, ry, w, h, mat, style='', back=None, room=None, extra=None, **k):
    """A door of boards with a frame and ledges."""
    s = 1 if w > 0 else -1; w = abs(w); n = max(3, round(w / .14)); b = (w - .008) / n
    with obj('door_' + name, room=room, col='mesh', layer='Use', kind='door', args=dict(open=k['open'], en=k['en'], fr=k['fr'], auto=k['auto'], start=k['start'], lock=k['lock']), pivot=(x, y, z, ry)):
        for i in range(n): box(mat, s * (.004 + b * (i + .5)), .008, 0, b - .004, h - .016, .034, .004)
        for q in (.22, h - .34, h / 2 - .06): box(back or mat, s * w / 2, q, .03, w - .06, .13, .026, .004)
        with at(s * w / 2, h * .32, .03, 0, 1, 0, s * 38): box(back or mat, 0, 0, 0, w * .95, .10, .024, .004)
        for sz in (-1, 1): tube('iron', [(s * (w - .09), .95, sz * .02), (s * (w - .09), .95, sz * .075), (s * (w - .09), 1.25, sz * .075), (s * (w - .09), 1.25, sz * .02)], .010, 8, .02)
        for q in (.28, h - .28): box('iron', s * .22, q, -.021, .42, .045, .008, .002)
        if extra: extra(s, w, h)
def window(ax, c, u, w, v0, v1, mat='white_paint', nx=2, ny=2, glass='glass_dirty', lit=1.0, room=None, arch=0, sill='conc', fake=False, blind=None, bar=.045, deep=None, reveal=None):
    """A window with a frame. lit: how much daylight it lets in. fake: nobody ever stands behind it, so there is only a dark room painted black, and perhaps a curtain."""
    o = hole(ax, c, u, w, v0, v1, 'window', reveal, arch, fake=fake); o['win'] = dict(mat=mat, nx=nx, ny=ny, glass=glass, lit=lit, room=room, sill=sill, blind=blind, bar=bar, deep=deep); return o
def windows():
    for i, o in enumerate([o for o in Plan.ops if o.get('win')]):
        q = o['win']; out = [s for s, r in ((-1, o['a']), (1, o['b'])) if r == 'outside']; s = out[0] if out else -1; ce = (o['lo'] if s < 0 else o['hi']); c = ce - s * (q['deep'] or .12) if out else (o['lo'] + o['hi']) / 2; ax = o['ax']; W = o['u1'] - o['u0']; H = o['v1'] - o['v0']; um = (o['u0'] + o['u1']) / 2; b = q['bar']; r = 'outside' if o.get('fake') else next((x for x in (o['a'], o['b']) if x and x != 'outside'), 'outside')
        with obj('window', room=r, col='none' if o.get('fake') else 'box'):
            M = T(um, o['v0'], c, 0) if ax == 'z' else T(c, o['v0'], um, 90); keep = St.M; St.M = St.M @ M; f = -s if ax == 'z' else -s                      # local x along the wall, +z towards... both faces are drawn, so it does not matter
            ys = H - o['arch']; dp = .055
            for x in (-W / 2 + b / 2, W / 2 - b / 2): box(q['mat'], x, 0, 0, b, ys, dp, .004)
            box(q['mat'], 0, 0, 0, W - 2 * b, b, dp, .004); 
            if not o['arch']: box(q['mat'], 0, H - b, 0, W - 2 * b, b, dp, .004)
            else: tube(q['mat'], [(x, y, 0) for x, y in curve(-W / 2 + b / 2, W / 2 - b / 2, ys, H - b / 2, 12)], b * .55, 8, 0)
            for i_ in range(1, q['nx']): x = -W / 2 + W * i_ / q['nx']; box(q['mat'], x, b, 0, b * .8, (H if o['arch'] else H - b) - b - (o['arch'] * (abs(x) / (W / 2)) ** 2), dp * .8, .003)
            for j in range(1, q['ny']): box(q['mat'], 0, H * j / q['ny'] - b * .4, 0, W - 2 * b, b * .8, dp * .8, .003)
            for sg in (-1, 1):
                if o['arch']: St.geo.add(q['glass'], [(x, y, sg * .005) for x, y in [(-W / 2, 0), (W / 2, 0)] + curve(-W / 2, W / 2, ys, H, 12)[::-1]], [(0, 0, sg)] * 15, [(x, y) for x, y in [(-W / 2, 0), (W / 2, 0)] + curve(-W / 2, W / 2, ys, H, 12)[::-1]], [[0, j, j + 1] for j in range(1, 14)])
                else: quad(q['glass'], (-W / 2, 0, sg * .005), (W / 2, 0, sg * .005), (W / 2, H, sg * .005), (-W / 2, H, sg * .005), (0, 0, sg))
            St.M = keep
        P = (lambda u, v, d: (u, v, d)) if ax == 'z' else (lambda u, v, d: (d, v, u)); n = P(0, 0, s)
        if o.get('fake'):
            with obj('behind', room='outside', col='none'):
                d = ce - s * .30; a, b_, y0, y1 = o['u0'], o['u1'], o['v0'], o['v1']; quad(q['blind'] or 'void', P(a, y0, d), P(b_, y0, d), P(b_, y1, d), P(a, y1, d), n)
                m = q['reveal'] if q.get('reveal') else o['reveal'] or 'white_paint'
                for u, sg in ((a, 1), (b_, -1)): quad(m, P(u, y0, ce), P(u, y0, d), P(u, y1 - o['arch'], d), P(u, y1 - o['arch'], ce), P(sg, 0, 0))
                quad(m, P(a, y0, ce), P(b_, y0, ce), P(b_, y0, d), P(a, y0, d), (0, 1, 0))
                if o['arch']: soffit(m, ax, min(ce, d), max(ce, d), a, b_, y1 - o['arch'], y1)
                else: quad(m, P(a, y1, ce), P(b_, y1, ce), P(b_, y1, d), P(a, y1, d), (0, -1, 0))
        if out and q['sill']:
            with obj('sill', room='outside', col='none'): p = P(um, o['v0'] - .06, ce + s * .02); box(q['sill'], *p, *((W + .14, .06, .16) if ax == 'z' else (.16, .06, W + .14)), .006)
        if out and q['lit'] and not o.get('fake'):
            rm = o['a'] if o['b'] == 'outside' else o['b']; Plan.panes.append(dict(p=[round(float(v), 3) for v in P(um, (o['v0'] + o['v1']) / 2, ce - s * .42)], d=[-float(v) for v in n], size=[round(W * .92, 3), round(H * .92, 3)], share=q['lit'], room=rm, area=W * H, see=not q['glass'].startswith('L.')))

# ---------------------------------------------------------------- long things
def beam(mat, p, q, w, h, b=.004, skip=''):
    """A straight bar with a rectangular section between two points (its middle line)."""
    p, q = np.array(p, float), np.array(q, float); L_ = np.linalg.norm(q - p); d = (q - p) / L_; up = np.array([0, 1, 0]) if abs(d[1]) < .99 else np.array([0, 0, 1]); z = np.cross(d, up); z /= np.linalg.norm(z); y = np.cross(z, d); M = np.eye(4); M[:3, 0] = d; M[:3, 1] = y; M[:3, 2] = z; M[:3, 3] = (p + q) / 2
    if np.linalg.det(M[:3, :3]) < 0: M[:3, 2] *= -1
    o = St.M; St.M = o @ M; box(mat, 0, -h / 2, 0, L_, h, w, b, skip=skip); St.M = o
def moulding(mat, prof, path, y=0, closed=False, side=1, uv=1):
    """A profile drawn along a line on the wall. prof: (out from the wall, up); path: (x, z); side 1: out is to the left of the way."""
    P = np.array(path, float); n = len(P); m = n if closed else n - 1; seg = [P[(i + 1) % n] - P[i] for i in range(m)]; seg = [s / np.linalg.norm(s) for s in seg]; nor = [np.array([-s[1], s[0]]) * side for s in seg]; mit = []
    for i in range(n):
        a = nor[(i - 1) % m] if closed or i > 0 else nor[0]; b = nor[i % m] if closed or i < m else nor[-1]; k = a + b; mit.append(k / max(1 + a.dot(b), .25))
    pr = np.array(prof, float); ln = np.append(0, np.cumsum(np.hypot(*np.diff(pr, axis=0).T))); l = 0
    for i in range(m):
        j = (i + 1) % n; L_ = np.linalg.norm(P[j] - P[i])
        for k in range(len(pr) - 1):
            (o0, u0), (o1, u1) = pr[k], pr[k + 1]; d = np.array([u1 - u0, -(o1 - o0)]); d /= max(np.linalg.norm(d), 1e-9); nn = (nor[i][0] * d[0], d[1], nor[i][1] * d[0]); q = lambda e, o, u: (P[e][0] + mit[e][0] * o, y + u, P[e][1] + mit[e][1] * o)
            quad(mat, q(i, o0, u0), q(j, o0, u0), q(j, o1, u1), q(i, o1, u1), nn, [(l * uv, ln[k]), ((l + L_) * uv, ln[k]), ((l + L_) * uv, ln[k + 1]), (l * uv, ln[k + 1])])
        l += L_
def railing(mat, path, y, h=1.05, kind='bars', step=1.5, r=.021, gap=.12, fill=None, col='mesh'):
    """A rail along a line of (x, z). kind: bars, rails, mesh, boards."""
    P = [np.array(p, float) for p in path]
    for p, q in zip(P, P[1:]):
        L_ = np.linalg.norm(q - p); d = (q - p) / L_; n = max(1, round(L_ / step)); tube(mat, [(p[0], y + h, p[1]), (q[0], y + h, q[1])], r, 12, 0)
        for i in range(n + 1): c = p + d * L_ * i / n; tube(mat, [(c[0], y, c[1]), (c[0], y + h, c[1])], r * .9, 10, 0)
        if kind == 'bars':
            tube(mat, [(p[0], y + .1, p[1]), (q[0], y + .1, q[1])], r * .7, 8, 0); k = int(L_ / gap); [box(mat, *(p + d * L_ * (i + .5) / k)[[0]], y + .1, (p + d * L_ * (i + .5) / k)[1], .012, h - .1, .012, 0) for i in range(k)]
        elif kind == 'rails': [tube(mat, [(p[0], y + h * f, p[1]), (q[0], y + h * f, q[1])], r * .55, 8, 0) for f in (.22, .48, .74)]
        elif kind in ('mesh', 'boards'):
            m = (p + q) / 2
            with at(m[0], y + .08, m[1], along(p, q)): box(fill or 'blk_metal', 0, 0, 0, L_ - .02, h - .16, .012 if kind == 'mesh' else .024, .002)
def stair(w, n, rise, run, mat='conc_floor', side=None, nose='alu', rails=(), rail='blk_metal', closed=True, under=0, tape=None):
    """Goes up along local +z from (0, 0, 0). rails: -1 and/or 1. under: how deep below the start the sides go."""
    side = side or mat
    for i in range(n):
        z0, z1, y0, y1 = i * run, (i + 1) * run, i * rise, (i + 1) * rise; quad(mat, (-w / 2, y0, z0), (w / 2, y0, z0), (w / 2, y1, z0), (-w / 2, y1, z0), (0, 0, -1)); quad(mat, (-w / 2, y1, z0), (w / 2, y1, z0), (w / 2, y1, z1), (-w / 2, y1, z1), (0, 1, 0))
        if nose: box(nose, 0, y1 - .0125, z0 + .022, w - .02, .0145, .045, .001)
        if closed: [quad(side, (s * w / 2, -under, z0), (s * w / 2, -under, z1), (s * w / 2, y1, z1), (s * w / 2, y1, z0), (s, 0, 0)) for s in (-1, 1)]
    if closed: quad(side, (-w / 2, -under, n * run), (w / 2, -under, n * run), (w / 2, n * rise, n * run), (-w / 2, n * rise, n * run), (0, 0, 1))
    for s in rails:
        x = s * (w / 2 - .05); a = .95; k = max(2, int(n * run / 1.3) + 1); tube(rail, [(x, 0, .02), (x, a, .02), (x, n * rise + a, n * run), (x, n * rise + a, n * run + .25)], .021, 12, .06); [tube(rail, [(x, n * rise * t, n * run * t), (x, n * rise * t + a, n * run * t)], .017, 8, 0) for t in np.linspace(.15, .98, k)]; tube(rail, [(x, .5, .05), (x, n * rise + .5, n * run)], .012, 8, 0)
def ramp(w, rise, run, mat='blk_ply', side=None, rails=(), rail='blk_metal', under=0):
    side = side or mat; n = np.array([0, run, -rise]) / math.hypot(run, rise); quad(mat, (-w / 2, 0, 0), (w / 2, 0, 0), (w / 2, rise, run), (-w / 2, rise, run), n)
    for s in (-1, 1): St.geo.add(side, [(s * w / 2, -under, 0), (s * w / 2, 0, 0), (s * w / 2, rise, run), (s * w / 2, -under, run)], [(s, 0, 0)] * 4, [(0, -under), (0, 0), (run, rise), (run, -under)], [[0, 1, 2], [0, 2, 3]])
    quad(side, (-w / 2, -under, run), (w / 2, -under, run), (w / 2, rise, run), (-w / 2, rise, run), (0, 0, 1)); k = int(run / .3)
    for i in range(1, k): t = i / k; beam('blk_paint', (-w / 2 + .1, rise * t + .004, run * t), (w / 2 - .1, rise * t + .004, run * t), .03, .008, .001)
    for s in rails: x = s * (w / 2 - .04); tube(rail, [(x, 0, .05), (x, .95, .05), (x, rise + .95, run)], .021, 12, .06); [tube(rail, [(x, rise * t, run * t), (x, rise * t + .95, run * t)], .017, 8, 0) for t in (.33, .66, .99)]

# ---------------------------------------------------------------- roofs
def flat_roof(r, y, wall='conc', roof='slate', up=.35, t=.3, cap='zinc'):
    """r: the outside of the walls; y: top of the roof; the parapet stands higher by up."""
    x0, x1, z0, z1 = r
    with obj('roof', room='outside', layer='Ground', col='none'):
        plate(roof, [(x0, z0), (x1, z0), (x1, z1), (x0, z1)], y)
        if up:
            for a, b, sd in (((x0 + t, z0 + t), (x1 - t, z0 + t), 1), ((x1 - t, z0 + t), (x1 - t, z1 - t), 1), ((x1 - t, z1 - t), (x0 + t, z1 - t), 1), ((x0 + t, z1 - t), (x0 + t, z0 + t), 1)): d = np.array(b) - np.array(a); n = np.array([-d[1], d[0]]) / np.linalg.norm(d); quad(wall, (a[0], y, a[1]), (b[0], y, b[1]), (b[0], y + up, b[1]), (a[0], y + up, a[1]), (n[0], 0, n[1]))
            moulding(cap, [(-.03, -.05), (-.03, .03), (t + .03, .045), (t + .03, -.05)], [(x0, z0), (x1, z0), (x1, z1), (x0, z1)], y + up, True, 1)
def pitched_roof(r, eave, ridge, mat='slate', over=.35, ax='z', gable=None, under='wood_dark', t=.12, ends=(1, 1), gutter='zinc'):
    """A roof with two slopes; the ridge runs along ax. gable: material of the two triangles above the walls."""
    x0, x1, z0, z1 = r; P = (lambda a, y, b: (a, y, b)) if ax == 'z' else (lambda a, y, b: (b, y, a)); a0, a1, b0, b1 = (x0, x1, z0, z1) if ax == 'z' else (z0, z1, x0, x1); m = (a0 + a1) / 2; h = ridge - eave; k = over * h / (m - a0)
    with obj('roof', room='outside', layer='Ground', col='none'):
        for s, a in ((-1, a0 - over), (1, a1 + over)):
            n = np.array([s * h, (m - a0), 0]); n = n / np.linalg.norm(n); q0, q1 = b0 - over * ends[0], b1 + over * ends[1]; L_ = math.hypot(m - a, h + k); uv = [(q0, 0), (q1, 0), (q1, L_), (q0, L_)]; quad(mat, P(a, eave - k + t, q0), P(a, eave - k + t, q1), P(m, ridge + t, q1), P(m, ridge + t, q0), P(n[0], n[1], 0), uv); quad(under, P(a, eave - k, q0), P(a, eave - k, q1), P(m, ridge, q1), P(m, ridge, q0), P(-n[0], -n[1], 0), uv); quad(under, P(a, eave - k, q0), P(a, eave - k, q1), P(a, eave - k + t, q1), P(a, eave - k + t, q0), P(s, 0, 0))
            for q, sg in ((q0, -1), (q1, 1)): quad(under, P(a, eave - k, q), P(m, ridge, q), P(m, ridge + t, q), P(a, eave - k + t, q), P(0, 0, sg))
            if gutter: tube(gutter, [P(a + s * .06, eave - k + .03, q0), P(a + s * .06, eave - k + .03, q1)], .065, 10, 0)
        beam(mat, P(m, ridge + t + .03, b0 - over * ends[0]), P(m, ridge + t + .03, b1 + over * ends[1]), .24, .09, .02)
        if gable:
            for b, sg in ((b0, -1), (b1, 1)): St.geo.add(gable, [P(a0, eave, b), P(a1, eave, b), P(m, ridge, b)], [P(0, 0, sg)] * 3, [(a0, eave), (a1, eave), (m, ridge)], [[0, 1, 2]])
def inner_roof(x0, x1, z0, z1, eave, ridge, mat, ends=None, light=None, bands=(), ax='z', panes=0, room=None):
    """What one sees of a pitched roof from below. bands: (from, to) along the ridge where the sheets are clear, between the shares light = (low, high) of the slope."""
    P = (lambda a, y, b: (a, y, b)) if ax == 'z' else (lambda a, y, b: (b, y, a)); a0, a1, b0, b1 = (x0, x1, z0, z1) if ax == 'z' else (z0, z1, x0, x1); m = (a0 + a1) / 2; L_ = math.hypot(m - a0, ridge - eave); lo, hi = light or (0, 0); cuts = sorted({b0, b1, *[b for k in bands for b in k]})
    for s, a in ((1, a0), (-1, a1)):
        n = P(s * (ridge - eave) / L_, -(m - a0) / L_, 0); at_ = lambda t, b: P(a + (m - a) * t, eave + (ridge - eave) * t, b)
        for b, e in zip(cuts, cuts[1:]):
            clear = any(k[0] <= (b + e) / 2 <= k[1] for k in bands)
            for t0, t1 in (((0, lo), (hi, 1)) if clear else ((0, 1),)): quad(mat, at_(t0, b), at_(t0, e), at_(t1, e), at_(t1, b), n, [(b, t0 * L_), (e, t0 * L_), (e, t1 * L_), (b, t1 * L_)])
            if clear:
                Plan.sky = getattr(Plan, 'sky', []); q = [at_(lo, b), at_(lo, e), at_(hi, e), at_(hi, b)]; Plan.sky.append((q, n))
                if panes: c = np.mean(q, axis=0) + np.array(n) * .35; Plan.panes.append(dict(p=[round(float(v), 3) for v in c], d=[round(float(v), 3) for v in n], size=[round(e - b, 2), round((hi - lo) * L_, 2)], share=panes, room=room, area=(e - b) * (hi - lo) * L_))
    if ends:
        for b, sg in ((b0, 1), (b1, -1)): St.geo.add(ends, [P(a0, eave, b), P(a1, eave, b), P(m, ridge, b)], [P(0, 0, sg)] * 3, [(a0, eave), (a1, eave), (m, ridge)], [[0, 1, 2]])
def rooflights(mat='poly'):
    """The clear sheets that inner_roof left out: they belong to the sky, so they are bright by day."""
    with obj('rooflight', room='outside', col='none', shadow=False):
        for q, n in getattr(Plan, 'sky', []): quad(mat, *q, n)
    Plan.sky = []
def steel_truss(x0, x1, z, eave, ridge, mat='blk_metal', n=6, low=None, w=.09, plates=True):
    """A roof truss across the hall: two rafters, a tie, and the zigzag between. low: height of the tie."""
    low = eave if low is None else low; m = (x0 + x1) / 2; f = lambda x: eave + (ridge - eave) * (1 - abs(x - m) / (m - x0)); xs = np.linspace(x0, x1, 2 * n + 1)
    beam(mat, (x0, eave, z), (m, ridge, z), w * 1.3, w * 1.3); beam(mat, (x1, eave, z), (m, ridge, z), w * 1.3, w * 1.3); beam(mat, (x0, low, z), (x1, low, z), w * 1.2, w)
    for i in range(1, 2 * n):
        x = xs[i]; beam(mat, (x, low, z), (x, f(x), z), w * .7, w * .7) if f(x) - low > .15 else None
        j = i - 1 if x <= m else i + 1
        if f(x) - low > .15: beam(mat, (x, f(x), z), (xs[j], low, z), w * .55, w * .55)
        if plates: box(mat, x, low - .01, z, .22, .16, .012, .001); box(mat, x, f(x) - .12, z, .2, .16, .012, .001)
def hang(mat, x, z, y0, y1, r=.005): tube(mat, [(x, y0, z), (x, y1, z)], r, 5, 0, False)

# ---------------------------------------------------------------- letters with thickness
FONTS = '/private/tmp/ds_rooms/fonts'
def letters(text, font, h, mat, deep=.05, side=None, track=1.0, bevel=0):
    """Real letters: they stand on local y = 0, their middle is at x = 0, they look to -z, their back is at z = 0. Gives back the width."""
    c = bpy.data.curves.new('txt', 'FONT'); c.body = text; c.font = bpy.data.fonts.load(FONTS + '/%s.ttf' % font, check_existing=True); c.align_x = 'CENTER'; c.size = 1; c.extrude = .5; c.space_character = track; c.resolution_u = 3; c.bevel_depth = 0
    o = bpy.data.objects.new('txt', c); bpy.context.scene.collection.objects.link(o); e = o.evaluated_get(bpy.context.evaluated_depsgraph_get()); me = e.to_mesh(); me.calc_loop_triangles(); V = np.array([v.co[:] for v in me.vertices]); T3 = [t.vertices[:] for t in me.loop_triangles]; Nn = [t.normal[:] for t in me.loop_triangles]; cap = V[:, 1].max(); s = h / cap
    front, edge = [], []
    for t, n in zip(T3, Nn): (front if abs(n[2]) > .9 else edge).append((t, n))
    for group, m in ((front, mat), (edge, side or mat)):
        P, N, F = [], [], []
        for t, n in group:
            if abs(n[2]) > .9 and n[2] < 0: continue                            # the back against the wall
            i = len(P); P += [(V[k][0] * s, V[k][1] * s, -(V[k][2] + .5) * deep) for k in t]; N += [(n[0], n[1], -n[2])] * 3; F.append([i, i + 1, i + 2])
        if P: St.geo.add(m, P, N, [(p[0], p[1]) for p in P], F)
    w = (V[:, 0].max() - V[:, 0].min()) * s; e.to_mesh_clear(); bpy.data.objects.remove(o, do_unlink=True); bpy.data.curves.remove(c); return w

# ---------------------------------------------------------------- where things stand against a wall
@contextlib.contextmanager
def on(r, side, u, y=0, off=0):
    """Local axes at a wall of a room: origin on the floor at the wall, the front looks into the room (-z), x runs along the wall."""
    r = next(q for q in Plan.rooms if q.name == r) if isinstance(r, str) else r; x, z, ry = dict(N=(u, r.z1 - off, 0), S=(u, r.z0 + off, 180), W=(r.x0 + off, u, -90), E=(r.x1 - off, u, 90))[side]; o = St.room; St.room = r.id
    try:
        with at(x, r.y0 + y, z, ry): yield r
    finally: St.room = o
def R_(name): return next(q for q in Plan.rooms if q.name == name)
def things(items, y=0, col='none', room=None, **k):
    """(name, x, z, turn[, y][, scale]) one after another in the axes that are set."""
    for t in items:
        n, x, z, ry = t[:4]; yy = t[4] if len(t) > 4 else 0; s = t[5] if len(t) > 5 else 1
        if n not in LIB: print('no part', n); continue
        put(n, x, y + yy, z, ry, s, col=col, room=room, **k)

# ---------------------------------------------------------------- writing out
def outside_of(rects, x0, x1, z0, z1):
    """The ground around the buildings, in rectangles."""
    xs = sorted({x0, x1, *[v for r in rects for v in r[:2] if x0 < v < x1]}); zs = sorted({z0, z1, *[v for r in rects for v in r[2:4] if z0 < v < z1]}); out = []
    for a, b in zip(zs, zs[1:]):
        run = None
        for c, d in zip(xs, xs[1:]):
            full = any(r[0] <= (c + d) / 2 <= r[1] and r[2] <= (a + b) / 2 <= r[3] for r in rects)
            if full: run and out.append(run); run = None
            else: run = [run[0], d, a, b] if run else [c, d, a, b]
        if run: out.append(run)
    return out
def finish_site():
    """Works out what each room throws back, who sees whose lamps, and writes the meshes and the list of things."""
    true_shapes(); sp = Plan.spec; ex = St.extra; lum = {}; airs = []; sights = []; ids = []
    for l in ex['lights']: lum.setdefault(l['room'], {}).setdefault(l['group'], 0); lum[l['room']][l['group']] += l['lumen']
    for r in Plan.rooms:
        if r.id not in ids: ids.append(r.id)
    link = {i: {i} for i in ids}; wide = {i: set() for i in ids}; openly = set()
    for o in Plan.ops:
        a, b = o.get('a'), o.get('b')
        if a in link and b in link and a != b: link[a].add(b); link[b].add(a); (wide[a].add(b), wide[b].add(a)) if o['kind'] == 'hole' else None
        for p, q in ((a, b), (b, a)):
            if p == 'outside' and q in link and not o.get('fake'): openly.add(q)
    alias = {}
    for l in ex['lights']:
        if l['room'] not in ids:
            for r in Plan.rooms:
                if r.x0 - .3 <= l['p'][0] <= r.x1 + .3 and r.y0 - .3 <= l['p'][1] <= r.y1 + 2.5 and r.z0 - .3 <= l['p'][2] <= r.z1 + .3: alias.setdefault(l['room'], set()).add(r.id)
    for i in ids: link[i] |= {k for j in wide[i] for k in link[j]} | {k for j in link[i] for k in wide[j]} | set(Plan.sees.get(i, ()))
    for i in ids: link[i] |= {n for n, where in alias.items() if where & link[i]}
    for i in ids:
        rs = [r for r in Plan.rooms if r.id == i]; A = sum(2 * ((r.x1 - r.x0) * (r.z1 - r.z0) + (r.x1 - r.x0) * (r.y1 - r.y0) + (r.z1 - r.z0) * (r.y1 - r.y0)) for r in rs); ro = min(rs[0].tone, .75); c = {}
        for j in [i] + [k for k in wide[i] if k != i]:
            for g, v in lum.get(j, {}).items(): c[g] = c.get(g, 0) + v * (1 if j == i else .15)
        see = any(p.get('see') for p in Plan.panes if p['room'] == i); own_l = [l for l in ex['lights'] if l['room'] == i and not l.get('soft')]
        if see:                                                                  # through a window one sees the real sky, so the bounce cannot have a colour of its own there: a soft lamp in the middle of the room does it
            for r in rs:
                for g in {l['group'] for l in own_l}:
                    ls = [l for l in own_l if l['group'] == g and r.x0 <= l['p'][0] <= r.x1 and r.z0 <= l['p'][2] <= r.z1]; f = sum(l['lumen'] for l in ls)
                    if f > 200 and g not in ('gear', 'fridge', 'neon', 'sky'): ex['lights'].append(dict(n='bounce_' + g, kind='point', p=[round((r.cx + sum(l['p'][0] * l['lumen'] for l in ls) / f) / 2, 3), round(r.y0 + min(1.7, (r.y1 - r.y0) * .55), 3), round((r.cz + sum(l['p'][2] * l['lumen'] for l in ls) / f) / 2, 3)], d=[0, -1, 0], group=g, lumen=round(f * ro / (1 - ro) * .85), kelvin=round(sum(l['kelvin'] * l['lumen'] for l in ls) / f), range=round(max(r.x1 - r.x0, r.z1 - r.z0) * .8 + 2, 1), size=[.1, .1], angle=60, inner=50, shadow=False, room=i, colour=[], soft=True))
        c = {g: v * ro / (A * (1 - ro)) / math.pi * (.5 if see else 2.6) for g, v in c.items()}; top = max(c.values(), default=1); win = sum(p['area'] * p['share'] for p in Plan.panes if p['room'] == i); order = sorted(c, key=lambda g: (g != 'hall_work', -c[g]))
        for r in rs:
            if r.air: airs.append(dict(n=r.name, ev=round(r.ev + .25, 2), nits=round(top, 2), day=round(min(.2, win * .42 * ro / (A * (1 - ro))), 4), rooms=' '.join('%s:%.3f' % (g, c[g] / top) for g in order if c[g] / top > .004) or 'none:0', lo=[r.x0 - .09, r.y0 - .2, r.z0 - .09], hi=[r.x1 + .09, r.y1 + .05, r.z1 + .09], shut=bool(r.shut and not see), hall=order[:1] == ['hall_work']))
            sights.append(dict(lo=[r.x0 - .3, r.y0 - .3, r.z0 - .3], hi=[r.x1 + .3, r.y1 + .3, r.z1 + .3], rooms=' '.join(sorted(link[i] | {'mess', 'outside'} if i in openly else link[i] | {'mess'}))))
    rects = [b['r'] for b in sp['building']] + ([sp['front_house']['r']] if 'front_house' in sp else []); see = ' '.join(sorted(openly | {'outside', 'court', 'sign'}))
    for k, q in enumerate(outside_of(rects, -30, 36, -9, 62)): airs.append(dict(n='outside%d' % k, ev=.85, nits=6, day=1, rooms='court:1', lo=[q[0], -1, q[2]], hi=[q[1], 14, q[3]], shut=False, hall=False)); sights.append(dict(lo=[q[0], -1, q[2]], hi=[q[1], 30, q[3]], rooms=see))
    site = dict(id=sp['id'], venue=sp['venue'], city=sp['city'], indoor=[dict(lo=[r[0], min(-.3, sp.get('floor', 0) - .3, Plan.deep), r[2]], hi=[r[1], h, r[3]]) for r, h in [(b['r'], b['h']) for b in sp['building']] + ([(sp['front_house']['r'], sp['front_house']['h'])] if 'front_house' in sp else [])], **Plan.site)
    used = {x['m'] for x in St.nodes}; own = St.own + [(n, LIB[n]) for n in Plan.made if n in used]; own += [(n, LIB[n]) for n in sorted(used & MORE_) if n not in Plan.made]; write_dsm(OUT + '/Mesh/%s.dsm' % sp['id'], own)
    json.dump(dict(nodes=St.nodes, **ex, airs=airs, sights=sights, panes=Plan.panes, site=site), open(OUT + '/Mesh/%s.json' % sp['id'], 'w')); write_own_mats()
    print(sp['id'], len(own), 'meshes', sum(g.tris() for _, g in own), 'own triangles', len(St.nodes), 'things', len(ex['lights']), 'lamps', round(os.path.getsize(OUT + '/Mesh/%s.dsm' % sp['id']) / 1e6, 1), 'MB'); verify()
def write_own_mats():
    rows = {k: v for k, v in MATS.items() if k not in KNOWN}; f = OUT + '/Mesh/mats.json'; keep = [m for m in (json.load(open(f))['mats'] if os.path.exists(f) else []) if m['name'] not in rows]      # what another house added stays
    json.dump(dict(mats=keep + [dict(name=k, tex=v.get('tex', ''), size=list(v['size']) if isinstance(v.get('size'), (list, tuple)) else [v.get('size', 1)] * 2, tint=v['tint'], smooth=v['smooth'], metal=v.get('metal', 0), alpha=v.get('alpha', ''), opacity=v.get('opacity', 1), emit=v.get('emit', []), emit_tex=v.get('emit_tex', False), dbl=v.get('double', False), bump=v.get('bump', 1)) for k, v in rows.items()]), open(OUT + '/Mesh/mats.json', 'w'))
LEAST = dict(stage=11, wings=5, mons=2, pit=20, tiers=15, foh=3, hallbar=6, bar=4, resto=14, kitchen=2, merch=4, corridor=6, dressing=9, dressing2=6, office=3, shower=1, wc_back=2, wc_public=5, stairs=5, box=2, door=4)
def true_shapes():
    """One box round several posts would be a wall: what fills less than .6 of its bounds collides by its own shape."""
    out = []
    for n, g in St.own:
        for x in St.nodes:
            if x['m'] != n or x['col'] != 'box' or x['kind'] or '_window' in n: continue
            lo, hi = g.bounds(); full = float(np.prod(np.maximum(hi - lo, .02))); v = 0.
            for ch in g.by.values():
                for V, _, _, F in ch: a, b, c = V[F[:, 0]] - lo, V[F[:, 1]] - lo, V[F[:, 2]] - lo; v += float(np.einsum('ij,ij->i', a, np.cross(b, c)).sum()) / 6
            if abs(v) / full < .6: x['col'] = 'mesh'; out.append(n.split('_', 1)[-1])
    if out: print('TRUE SHAPES', len(out), ', '.join(sorted(set(k.rstrip('0123456789_') for k in out))))
def seats():
    """Looks down in front of everybody who sits: there should be a seat under them and, where there is a table, its edge .25 to .45 m ahead."""
    dg = bpy.context.evaluated_depsgraph_get(); sc = bpy.context.scene; bad = []; n = 0
    def top(x, y, z, up): ok, loc, *_ = sc.ray_cast(dg, Vector((x, z, y + up)), Vector((0, 0, -1)), distance=up + .2); return loc[2] - y if ok else -9
    for s in St.extra['spots']:
        if s['pose'] != 'sit': continue
        n += 1; x, y, z = s['p']; a = math.radians(s['ry']); fx, fz = math.sin(a), math.cos(a); own = top(x, y, z, .72); edge = next((d for d in np.arange(.02, .84, .02) if .58 < top(x + fx * d, y, z + fz * d, 1.15) < .95), None)
        if not .28 < own < .66: bad.append('%s seat %.2f at %.1f %.1f' % (s['place'], own, x, z))
        elif edge is not None and not .22 <= edge <= .48: bad.append('%s edge %.2f at %.1f %.1f' % (s['place'], edge, x, z))
    print('SEATS %d, not right %d' % (n, len(bad)), '| ' + '; '.join(bad[:14]) if bad else '')
def verify():
    """Counts places, and looks for people who would stand inside a table."""
    n = {}
    for s in St.extra['spots']: n[s['place']] = n.get(s['place'], 0) + 1
    zs = {z['place'] for z in St.extra['zones']}; few = ['%s %d/%d' % (k, n.get(k, 0), v) for k, v in LEAST.items() if n.get(k, 0) < v]; print('SPOTS', 'too few: ' + ', '.join(few) if few else 'all there', '| no zone:', [k for k in LEAST if k not in zs] or 'none')
    seats()
    boxes = []
    for x in St.nodes:
        if x['col'] != 'box' or x['m'] not in LIB: continue
        lo, hi = LIB[x['m']].bounds(); q = x['r']; m = np.array(Matrix.LocRotScale(Vector(x['p']), __import__('mathutils').Quaternion((q[3], q[0], q[1], q[2])), Vector(x['s']))); boxes.append((x['n'], np.linalg.inv(m), lo, hi))
    for s in St.extra['spots']:
        if s['pose'] not in ('stand', 'work', 'lean', 'play'): continue
        p = np.array([s['p'][0], s['p'][1] + .5, s['p'][2], 1])
        for nm, im, lo, hi in boxes:
            q = (im @ p)[:3]
            if all(lo[i] - .12 < q[i] < hi[i] + .12 for i in (0, 2)) and hi[1] > .25 and lo[1] - .5 < q[1] < hi[1] + .5: print('  %s %s stands in %s at %.1f %.1f' % (s['place'], s['pose'], nm, s['p'][0], s['p'][2]))
    for z in St.extra['spots']:
        if not any(q['place'] == z['place'] and all(q['lo'][i] - .3 <= z['p'][i] + (.2 if i == 1 else 0) <= q['hi'][i] + .3 for i in range(3)) for q in St.extra['zones']): print('  outside its zone:', z['place'], z['p'])
def shots(name, views, lens=17):
    """Quick looks without light, from the height of somebody's eyes. views: (eye, target[, lens]). Tools/Sites/rooms_sheet.py puts them on one sheet."""
    sc = bpy.context.scene; c = bpy.data.objects.get('snapcam') or bpy.data.objects.new('snapcam', bpy.data.cameras.new('snapcam')); c.name in sc.collection.objects or sc.collection.objects.link(c); sc.camera = c; c.data.clip_start = .03; sc.render.engine = 'BLENDER_WORKBENCH'; sc.render.resolution_x, sc.render.resolution_y, sc.render.resolution_percentage = 800, 450, 100; sc.render.image_settings.file_format = 'JPEG'; sc.render.image_settings.quality = 85
    s = sc.display.shading; s.light = 'STUDIO'; s.color_type = 'TEXTURE'; s.show_cavity = True; s.cavity_type = 'BOTH'; s.show_shadows = False; s.show_backface_culling = True; os.makedirs(ROOT + '/Captures/rooms', exist_ok=True)
    for i, v in enumerate(views):
        e, t = v[0], v[1]; c.location = (e[0], e[2], e[1]); c.rotation_euler = Vector((t[0] - e[0], t[2] - e[2], t[1] - e[1])).to_track_quat('-Z', 'Y').to_euler(); c.data.lens = v[2] if len(v) > 2 else lens; sc.render.filepath = ROOT + '/Captures/rooms/%s_%d.jpg' % (name, i); bpy.ops.render.render(write_still=True)

def looks(*L_):
    """The pictures Unity takes: (state, minute of the day, eye, target[, fov])."""
    os.makedirs(ROOT + '/Captures/rooms', exist_ok=True); json.dump(dict(looks=[dict(state=a[0], minute=a[1], at=list(a[2]), to=list(a[3]), fov=a[4] if len(a) > 4 else 76) for a in L_]), open(ROOT + '/Captures/rooms/%s_looks.json' % SPEC['id'], 'w'))
def alone(f, col='none', layer='Prop'):
    """Called on its own, such a shape becomes an object of its own."""
    def g(*a, **k):
        if St.geo is not None: return f(*a, **k)
        with obj(f.__name__.strip('_'), col=col, layer=layer): return f(*a, **k)
    g.__name__ = f.__name__; return g
stair, ramp = alone(stair, 'mesh', 'Ground'), alone(ramp, 'mesh', 'Ground'); railing = alone(railing, 'mesh')
for f_ in 'quad face box tube rbox cyl lathe plate wall soffit arch_over festoon line_on_floor steel_truss inner_roof frame hang'.split(): globals()[f_] = alone(globals()[f_]) if f_ in globals() else None
for f_ in 'ibeam conduit stick_wall curtain moulding beam letters cable taped'.split(): globals()[f_] = alone(globals()[f_])
