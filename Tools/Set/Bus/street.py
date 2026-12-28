"""Rue Boyer round the venue: ground, fronts, gate, bakery, lamps, parked cars. In the game's own axes: venue front at z = 0, road z -8..-2, far fronts at z = -10."""
import importlib, sys, os
sys.path.insert(0, os.path.expanduser('~/vibecoding/DaySheet/Tools/Set/Bus')); import kit, props, mats
for q in (mats, kit, props): importlib.reload(q)
from kit import *; import props; from props import sheet as _sheet
G_ = dict(); exec(compile(open(HERE + 'ext.py').read().split("if globals().get('GO'")[0], 'ext', 'exec'), G_); wheel = G_['wheel']; props.PR.update(json.load(open(HERE + 'sprints.json')))      # after ext.py, which loads props afresh
def sheet(p, n, M, k=1, m='sprint', **q): _sheet(p, n, M, k, m, **q)
_box = Part.box
def thin(s, c, d, m, r=.004, **k): return _box(s, c, d, m, 0 if min(d) < .075 and r < .0105 else r, **k)
Part.box = thin       # hundreds of bars and frames: no rounded edges on those
def P_(n, **k): return Part('S_' + n, 'street', **k)
SOL = []            # x0, x1, y0, y1, z0, z1, ground?
def solid(x0, x1, y0, y1, z0, z1, g=0): SOL.append([round(float(v), 3) for v in (min(x0, x1), max(x0, x1), y0, y1, min(z0, z1), max(z0, z1))] + [g])

def ground():
    p = P_('ground')
    def strip(x0, x1, z0, z1, y, m, dx=.8, dz=.35, col=None):
        nx, nz = max(1, int((x1 - x0) / dx)), max(1, int(abs(z1 - z0) / dz)); U, Q = np.meshgrid(np.linspace(x0, x1, nx + 1), np.linspace(z0, z1, nz + 1), indexing='ij'); Y = y(U, Q) if callable(y) else np.full(U.shape, y); V = np.stack([U, Y, Q], -1).reshape(-1, 3); i = (np.arange(nx)[:, None] * (nz + 1) + np.arange(nz)[None]).ravel(); F = np.stack([i, i + 1, i + nz + 2, i + nz + 1], -1); C = np.stack([*(col(U, Q) if col else (0 * U, 0 * U + .2, 0 * U, 0 * U + 1))], -1).reshape(-1, 4); p.add(V, F, m, np.tile((0, 1., 0), (len(V), 1)), V[:, (0, 2)], col=C)
    crown = lambda x, z: -.12 + .035 * (1 - np.clip(np.abs(z + 5) / 3, 0, 1) ** 2) - .012 * noise(np.stack([x * .3, z * .5], -1), 2)
    def rc(x, z): e = np.clip(np.abs(z + 5) - 1.7, 0, 1.3) / 1.3; n = noise(np.stack([x * .22, z * .45], -1), 5); return np.clip(.25 + .75 * e * n * 1.3 + .7 * np.clip(n - .55, 0, 1), 0, 1), np.clip(e ** 3 * .9 + .12, 0, 1), 0 * x, 0 * x + 1
    strip(-62, 62, -7.55, -2.45, crown, 'road', col=rc)
    for a, b in ((-7.85, -7.55), (-2.45, -2.15)): strip(-46, 62, a, b, lambda x, z: 0 * x - .125, 'gutter', 1, .15, lambda x, z: (0 * x + .55 + .4 * noise(np.stack([x * .5, z], -1), 3), 0 * x + .7, 0 * x, 0 * x + .9))
    for a, b, w in ((-10, -8, -8), (-2, 0, 0)): strip(-46, 46, a, b, lambda x, z: 0 * x - .012 * (1 - np.abs(z + (9 if b < -5 else 1))) * 0, 'pave', .8, .4, lambda x, z: (np.clip(noise(np.stack([x * .35, z * .8], -1), 8) * 1.2 - .35, 0, 1), np.clip(1 - np.abs(z - (0 if b == 0 else -10)) * 2.2, 0, 1) * .9 + .1, 0 * x, 1 - .35 * np.clip(1 - np.abs(z - (0 if b == 0 else -10)) * 4, 0, 1)))
    for z, s in ((-2.075, 1), (-7.925, -1)):
        for i in range(92): x = -45.5 + i; p.box((x, -.075, z), (.985, .15, .15), 'kerb', r=.018, seg=2, off=(i * .37, 0), col=(.92 + .12 * rnd.random(),) * 3)
    for x, z in ((-29, -5.2), (5.5, -4.6), (24, -5.6), (-3, -8.9)): y = -.082 if z > -8 else .003; p.lathe([(.36, 0), (.36, .004), (.33, .005), (.001, .005)], 'iron', 36, T(x, y, z)); [p.box((x + dx, y + .007, z + dz), (.05, .004, .05), 'iron', r=.001) for dx in np.arange(-.24, .25, .08) for dz in np.arange(-.24, .25, .08) if dx * dx + dz * dz < .08]
    for x in (4.6, 27.2, -26): p.box((x, -.118, -2.30), (.60, .02, .24), 'iron', r=.004)
    # the cross street at the far end, and what closes the view at both ends
    strip(-62, -46, -26, 16, -.115, 'road', 1.5, 1.5, rc); strip(-46.0, -45.4, -10, 0, -.10, 'road', .3, 1, rc); strip(46, 62, -26, 16, -.115, 'road', 1.5, 1.5, rc)
    # zebra and the bay the bus stands in
    for i in range(7): x0 = -44.4; p.quad((x0, -.078, -7.2 + i * .75), (x0 + 2.6, -.078, -7.2 + i * .75), (x0 + 2.6, -.078, -6.8 + i * .75), (x0, -.078, -6.8 + i * .75), 'line') if False else p.box((x0 + 1.3, -.084, -7.1 + i * .75), (2.6, .008, .40), 'line', r=.001)
    for x in np.arange(-24.5, 28, 1.0): p.box((x, -.0905, -4.72), (.5, .010, .10), 'line', r=.001)
    solid(-62, 62, -.4, -.115, -7.85, -2.15, 1); solid(-46, 46, -.4, 0, -2.15, .05, 1); solid(-46, 46, -.4, 0, -10.05, -7.85, 1); solid(-62, -46, -.4, -.115, -26, 16, 1); solid(46, 62, -.4, -.115, -26, 16, 1); p.done((((-5, 0, -5)), 26, 25, 22))

class Front:
    """one wall of a building. o: left foot as seen from the street, r: along the wall, n: out to the street"""
    def __init__(s, p, o, r, n): s.p, s.M = p, np.eye(4); s.M[:3, 0] = r; s.M[:3, 1] = (0, 1, 0); s.M[:3, 2] = n; s.M[:3, 3] = o
    def wall(s, x0, x1, y0, y1, m, holes=(), z=0):
        xs = sorted({x0, x1, *[h[0] for h in holes], *[h[1] for h in holes]}); ys = sorted({y0, y1, *[h[2] for h in holes], *[h[3] for h in holes]})
        with s.p.at(s.M):
            for a, b in zip(xs, xs[1:]):
                run = None
                for c, d in list(zip(ys, ys[1:])) + [(None, None)]:
                    solid_ = c is not None and not any(h[0] <= a and b <= h[1] and h[2] <= c and d <= h[3] for h in holes)
                    if solid_: run = (run[0], d) if run else (c, d)
                    elif run: s.p.quad((a, run[0], z), (b, run[0], z), (b, run[1], z), (a, run[1], z), m, off=(0, 0), long=0, nv=max(1, int((run[1] - run[0]) / 3))); run = None
    def window(s, xc, y, w=1.05, h=1.95, frame='joinery', sill='stone', rail=True, shut=None, deep=.20, seed=0, arch=False):
        p = s.p; rn = random.Random(seed * 7919 + int(xc * 100) + int(y * 31)); rc = (rn.random(), rn.random(), 0, 1)
        with p.at(s.M @ T(xc, y, 0)):
            a, b = -w / 2, w / 2
            for q in (((a, 0, 0), (a, 0, -deep), (a, h, -deep), (a, h, 0)), ((b, 0, -deep), (b, 0, 0), (b, h, 0), (b, h, -deep)), ((a, h, -deep), (b, h, -deep), (b, h, 0), (a, h, 0))): p.quad(*q, 'render_w')
            z = -deep + .02; p.box((0, .03, z), (w, .07, .07), frame, r=.006); p.box((0, h - .035, z), (w, .07, .07), frame, r=.006); [p.box((x, h / 2, z), (.065, h, .07), frame, r=.006) for x in (a + .03, b - .03)]; p.box((0, h / 2, z + .012), (.085, h, .06), frame, r=.008); [p.box((sx * w / 4, h * q, z + .004), (w / 2 - .06, .028, .04), frame, r=.004) for sx in (-1, 1) for q in ((.36, .68) if h > 1.4 else (.5,))]
            V = A([(a, 0, z - .012), (b, 0, z - .012), (b, h, z - .012), (a, h, z - .012)]); p.add(V, [(0, 1, 2, 3)], 'pane', [(0, 0, 1)] * 4, [(-a, 0), (-b, 0), (-b, h), (-a, h)] if False else [(a, 0), (b, 0), (b, h), (a, h)], col=[rc] * 4); p.box((0, -.045, .035), (w + .22, .09, .30), sill, r=.012, seg=2)
            if rail:
                y0, y1 = .10, .98 if h > 1.7 else .55
                for yy in (y0, y1): p.box((0, yy, .06), (w + .04, .022, .030), 'ironwork', r=.004)
                for i in range(9): x = a + w * (i + .5) / 9; p.box((x, (y0 + y1) / 2, .06), (.013, y1 - y0, .013), 'ironwork', r=.002)
                for i in range(4): p.lathe([(.075, -.005), (.088, -.005), (.088, .005), (.075, .005), (.075, -.005)], 'ironwork', 10, T(a + w * (i + .5) / 4, y1 - .13, .06) @ R('x', 90), hard=True)
            if shut:
                for sd in (-1, 1):
                    ang = 0 if rn.random() < .8 else 70; M = T(sd * (w / 2 + .02), 0, .02) @ R('y', -sd * ang) @ T(sd * w / 4, h / 2, .014); q4 = [(-w / 4, -h / 2, .018), (w / 4, -h / 2, .018), (w / 4, h / 2, .018), (-w / 4, h / 2, .018)]
                    with p.at(M): p.box((0, 0, 0), (w / 2, h, .034), 'joinery', r=.004); p.quad(*q4, shut, uv=(0, 0, 1, 1)); p.quad(*[(-x, y_, -z_) for x, y_, z_ in q4], shut, uv=(0, 0, 1, 1))
    def band(s, x0, x1, y, h, d, m='stone'):
        with s.p.at(s.M): s.p.box(((x0 + x1) / 2, y, d / 2 - .02), (x1 - x0, h, d + .04), m, r=min(h, d) * .25, seg=2, long=0)
    def door(s, xc, w=1.25, h=2.55, m='door_a'):
        with s.p.at(s.M @ T(xc, 0, -.16)): p = s.p; p.box((0, h / 2, 0), (w, h, .07), m, r=.008); [p.box((sx * w / 4, y, .04), (w / 2 - .16, hh, .03), m, r=.012, seg=2) for sx in (-1, 1) for y, hh in ((.55, .72), (1.55, 1.0))]; p.box((0, h / 2, .045), (.03, h, .03), m, r=.006); p.lathe([(.001, .06), (.03, .055), (.032, .04), (.012, .03), (.012, 0)], 'brass', 14, T(.09, 1.02, .04) @ R('x', 90)); [p.quad((x, 0, 0), (x, 0, .16), (x, h, .16), (x, h, 0), 'render_w', both=True) for x in (-w / 2, w / 2)]; p.quad((-w / 2, h, 0), (w / 2, h, 0), (w / 2, h, .16), (-w / 2, h, .16), 'render_w', both=True); p.box((0, -.0, .14), (w + .1, .10, .34), 'stone', r=.01)
        with s.p.at(s.M): s.p.box((xc + w / 2 + .22, 1.35, .015), (.10, .17, .03), 'steel', r=.004)
    def pipe(s, x, h):
        with s.p.at(s.M): s.p.cyl((x, .1, .07), (x, h, .07), .05, 'zincw', seg=12); s.p.cyl((x, .0, .07), (x, 1.7, .07), .058, 'iron', seg=12); [s.p.box((x, y, .05), (.15, .03, .10), 'zincw', r=.005) for y in np.arange(2.2, h, 2.4)]

def house(name, side, x0, x1, floors, wall, seed, ground_='flat', shutter=None, frame='joinery', fh=2.95, gf=3.4, roof='zinc'):
    """side 1: venue side, looking to -z. side -1: the far side"""
    p = P_('house_' + name); rn = random.Random(seed); L = x1 - x0; f = Front(p, (x1, 0, 0) if side > 0 else (x0, 0, -10), (-1, 0, 0) if side > 0 else (1, 0, 0), (0, 0, -1) if side > 0 else (0, 0, 1)); n = max(2, int(round((L - .8) / 2.35))); xs = [L * (i + .5) / n for i in range(n)]; holes = []; top = gf + floors * fh
    dcol = rn.randrange(n) if ground_ != 'shop' else (0 if rn.random() < .5 else n - 1)
    for k in range(floors): y = gf + k * fh + .62; h = 2.0 if k < 2 else 1.75; holes += [(x - .525, x + .525, y, y + h) for x in xs]
    gh = []
    if ground_ == 'shop': a, b = (xs[0] + .95, L - .35) if dcol == 0 else (.35, xs[-1] - .95); gh = [(a, b, .0, 2.75), (xs[dcol] - .625, xs[dcol] + .625, 0, 2.55)]
    elif ground_ == 'garage': gh = [(L * .5 - 1.35, L * .5 + 1.35, 0, 2.6)] + [(x - .525, x + .525, 1.1, 2.7) for x in xs if abs(x - L / 2) > 2.0]
    else: gh = [(x - .525, x + .525, 1.05, 2.75) if i != dcol else (x - .625, x + .625, 0, 2.55) for i, x in enumerate(xs)]
    f.wall(0, L, gf, top, wall, holes); f.wall(0, L, 0, gf, wall + '_g' if wall + '_g' in MATS else wall, gh); f.band(0, L, gf - .05, .20, .10); f.band(0, L, top + .10, .26, .34); f.band(0, L, top - .12, .14, .18)
    [h[2] > .5 and f.band(max(0, h[0] - .7), h[0], .28, .56, .045, 'plinth') for h in gh] and None; prev = 0
    for h in sorted([h for h in gh if h[2] < .5]) + [(L, L, 0, 0)]: h[0] - prev > .05 and f.band(prev, h[0], .30, .60, .05, 'plinth'); prev = h[1]
    for i, (a, b, y, y1) in enumerate(holes): f.window((a + b) / 2, y, 1.05, y1 - y, frame, seed=seed * 100 + i, shut=shutter)
    if ground_ == 'shop':
        a, b, _, h = gh[0]; f.door(xs[dcol], m=rn.choice(('door_a', 'door_b', 'door_c'))); nm = rn.choice(('s_laverie', 's_tabac', 's_epi', 's_serru', 's_coif'))
        with p.at(f.M): p.box(((a + b) / 2, h + .28, .06), (b - a + .1, .56, .14), 'shopwood', r=.015, seg=2); r = props.pr(nm); p.print_(((a + b) / 2, h + .28, .13), (min(b - a, 4.6) * .42, 0, 0), (0, min(b - a, 4.6) * .42 * r[5] / r[4], 0), r[:4], 'sprint', .004); k = 3; w = (b - a) / k; [p.box((a + w * i, h / 2, -.03), (.09, h, .12), 'shopwood', r=.01) for i in range(k + 1)]; p.box(((a + b) / 2, .30, -.02), (b - a, .60, .12), 'shopwood', r=.012); shut_ = rn.random() < .45
        for i in range(k):
            xa, xb = a + w * i, a + w * (i + 1); q = (rn.random(), rn.random(), 0, 1)
            with p.at(f.M):
                if shut_: p.quad((xa, .6, -.05), (xb, .6, -.05), (xb, h, -.05), (xa, h, -.05), 'shutter_roll', long=1, nv=1); i == 1 and sheet(p, rn.choice(('t_a', 't_c')), T((xa + xb) / 2, 1.5, -.045), 1.1)
                else: m = (a + b) / 2; p.add([(xa, .6, -.05), (xb, .6, -.05), (xb, h, -.05), (xa, h, -.05)], [(0, 1, 2, 3)], 'pane_shop', [(0, 0, 1)] * 4, [(xa - m, 0), (xb - m, 0), (xb - m, h - .6), (xa - m, h - .6)], col=[(seed * .137 % 1, .4, 0, 1)] * 4)
    elif ground_ == 'garage':
        with p.at(f.M): p.quad((L * .5 - 1.35, 0, -.12), (L * .5 + 1.35, 0, -.12), (L * .5 + 1.35, 2.6, -.12), (L * .5 - 1.35, 2.6, -.12), 'shutter_roll', long=1); sheet(p, 't_b', T(L * .5 + .2, 1.3, -.115), 1.2)
        for h in gh[1:]: f.window((h[0] + h[1]) / 2, h[2], 1.05, h[3] - h[2], frame, seed=seed)
    else:
        for i, h in enumerate(gh):
            if h[2] < .5: f.door((h[0] + h[1]) / 2, m=rn.choice(('door_a', 'door_b', 'door_c')))
            else: f.window((h[0] + h[1]) / 2, h[2], 1.05, h[3] - h[2], frame, rail=False, seed=seed * 31 + i, shut=shutter)
    f.pipe(.18, top); rn.random() < .5 and sheet_on(p, f, rn.choice(('t_a', 't_b', 't_d')), rn.uniform(1, L - 1), 1.3)
    # roof: steep zinc with dormers, or a flat edge with chimneys behind
    with p.at(f.M):
        if roof == 'zinc':
            p.quad((0, top + .2, -.10), (L, top + .2, -.10), (L, top + 2.5, -1.25), (0, top + 2.5, -1.25), 'zincw', nu=max(1, int(L / 2))); p.quad((0, top + 2.5, -1.25), (L, top + 2.5, -1.25), (L, top + 3.1, -5), (0, top + 3.1, -5), 'zincw'); [p.box((x, top + 1.35, -.62), (.035, 2.55, .03), 'zincw', r=.006, rot=R('x', -26.5)) for x in np.arange(.4, L, .62)]
            for x in xs[::1 if L < 9 else 2]: p.box((x, top + 1.25, -.66), (1.15, 1.75, .95), 'zincw', r=.02); q = (rn.random(), rn.random(), 0, 1); p.add([(x - .42, top + .6, -.175), (x + .42, top + .6, -.175), (x + .42, top + 1.95, -.175), (x - .42, top + 1.95, -.175)], [(0, 1, 2, 3)], 'pane', [(0, 0, 1)] * 4, [(-.42, 0), (.42, 0), (.42, 1.35), (-.42, 1.35)], col=[q] * 4); [p.box((x + d, top + 1.27, -.165), (.05, 1.4, .04), frame, r=.004) for d in (-.42, 0, .42)]
        for x in (.4, L - .4): p.box((x, top + 2.4, -2.6), (.55, 3.2, 1.5), 'brickw', r=.02); [p.cyl((x, top + 3.9, -2.1 - .35 * i), (x, top + 4.35, -2.1 - .35 * i), .10, 'claypot', seg=10) for i in range(4)]
    gables(p, f, L, top); w = f.M; z = 0 if side > 0 else -10; solid(x0, x1, 0, 4, z, z + side * .6); p.done(draw=rn.random() < .5)
def gables(p, f, L, top, deep=9.0):
    """bare side walls, seen wherever the neighbour is lower"""
    with p.at(f.M):
        for x, sg in ((-.0, -1), (L, 1)):
            for q in (((x, 0, 0), (x, 0, -deep), (x, top + .1, -deep), (x, top + .1, 0)), ((x, top + .1, -.12), (x, top + .1, -deep), (x, top + 3.1, -5), (x, top + 2.5, -1.25))): p.quad(*q, 'gable_w', both=True, off=(0, 0), long=2)
        p.quad((0, top + 3.1, -5), (L, top + 3.1, -5), (L, top + .1, -deep), (0, top + .1, -deep), 'zincw', both=True); p.quad((0, 0, -deep), (L, 0, -deep), (L, top + .1, -deep), (0, top + .1, -deep), 'gable_w', both=True, off=(0, 0), long=0)
def sheet_on(p, f, n, x, y, k=1, z=.004):
    with p.at(f.M): sheet(p, n, T(x, y, z) @ R('y', 0), k)

def venue():
    """a former leather workshop: plain render, tall steel windows, a wide gate that stands open"""
    p = P_('venue_front'); x0, x1, H = -4.0, 26.0, 6.6; f = Front(p, (x1, 0, 0), (-1, 0, 0), (0, 0, -1)); X = lambda x: x1 - x; big = [(X(c) - 1.15, X(c) + 1.15, 3.75, 5.75) for c in (-2.2, 6.5, 10.5, 14.5, 18.5, 22.5)]; gate = (X(3.0), X(0.0), 0, 3.15); side = (X(24.6), X(23.5), 0, 2.4); low = [(X(c) - .9, X(c) + .9, 1.55, 2.75) for c in (11.5, 16.5, 20.5)]
    f.wall(0, 30, 3.35, H, 'venue_wall', big); f.wall(0, 30, 0, 3.35, 'venue_low', [gate, side] + low); f.band(0, 30, H + .06, .16, .26, 'stone'); f.band(0, 30, 3.38, .14, .06, 'stone'); [f.band(a, b, .25, .50, .05, 'plinth') for a, b in ((0, X(24.6)), (X(23.5), X(3.0) - .08), (X(0) + .08, 30))]; f.door(X(24.05), 1.1, 2.4, 'door_b')
    with p.at(f.M):
        for k, (a, b, y0, y1) in enumerate(big + low):
            q = (.13 * k % 1, .4, 0, 1); p.add([(a, y0, -.14), (b, y0, -.14), (b, y1, -.14), (a, y1, -.14)], [(0, 1, 2, 3)], 'pane_work', [(0, 0, 1)] * 4, [(a - (a + b) / 2, 0), (b - (a + b) / 2, 0), (b - (a + b) / 2, y1 - y0), (a - (a + b) / 2, y1 - y0)], col=[q] * 4); nx, ny = 6 if k < 6 else 5, 4 if k < 6 else 3
            for i in range(nx + 1): p.box((a + (b - a) * i / nx, (y0 + y1) / 2, -.12), (.028 if i % nx else .05, y1 - y0, .045), 'steel_black', r=.003)
            for j in range(ny + 1): p.box(((a + b) / 2, y0 + (y1 - y0) * j / ny, -.12), (b - a, .028 if j % ny else .05, .045), 'steel_black', r=.003)
            p.box(((a + b) / 2, y0 - .05, .02), (b - a + .16, .09, .22), 'stone', r=.012); [p.quad((x, y0, -.14), (x, y0, 0), (x, y1, 0), (x, y1, -.14), 'venue_wall', both=True) for x in (a, b)]; p.quad((a, y1, -.14), (b, y1, -.14), (b, y1, 0), (a, y1, 0), 'venue_wall', both=True)
            if k >= 6: [p.box((a + (b - a) * i / 14, (y0 + y1) / 2, .03), (.016, y1 - y0, .016), 'ironwork', r=.003) for i in range(1, 14)]
        # gate: steel beam, jambs, two leaves folded back into the passage
        a, b, _, h = gate; p.box(((a + b) / 2, h + .10, -.12), (b - a + .5, .24, .34), 'steel_black', r=.01); [p.box((x, h / 2, -.16), (.14, h, .40), 'stone', r=.02, seg=2) for x in (a - .05, b + .05)]; [p.box((x, 1.5, -.95), (.05, 2.85, 1.35), 'gate', r=.008) for x in (a + .07, b - .07)]; [p.box((x, y, -.95), (.075, .06, 1.35), 'gate', r=.006) for x in (a + .07, b - .07) for y in (.25, 1.5, 2.75)]
        # name over the gate, lit from above by two swan necks
        r = props.pr('sign_maroq'); p.box(((a + b) / 2, 3.62, .03), (3.9, .52, .06), 'signboard', r=.012); p.print_(((a + b) / 2, 3.62, .061), (1.70, 0, 0), (0, 1.70 * r[5] / r[4], 0), r[:4], 'sprint', .002)
        for dx in (-1.1, 1.1): x = (a + b) / 2 + dx; p.tube([(x, 4.05, 0), (x, 4.32, .10), (x, 4.36, .34), (x, 4.24, .46)], .014, 'steel_black', 8, 6); p.lathe([(.02, .05), (.05, .02), (.13, -.06), (.125, -.06), (.02, .03)], 'gate', 20, T(x, 4.20, .47)); p.lathe([(.05, 0), (.001, .012)], 'lampw', 12, T(x, 4.14, .47) @ S(1, -1, 1))
        # programme board, glazed and lit; a row of posters
        x = X(-1.55); p.box((x, 1.72, .05), (1.22, 1.62, .10), 'signboard', r=.012, seg=2); r = props.pr('board'); p.print_((x, 1.72, .101), (.52, 0, 0), (0, .728, 0), r[:4], 'board_lit', .001); p.box((x, 2.50, .10), (1.10, .03, .06), 'lampw', r=.005); q = X(-3.1); sheet(p, 'p_cendre', T(q, 1.65, .004) @ R('z', .6), 1.1)
        for i, (n_, xx) in enumerate((('p_cendre', 3.75), ('p_cendre', 4.45), ('p_salt', 5.15), ('p_tide', 5.9), ('p_oma', 6.6), ('p_dogs', 7.3), ('p_plastik', 8.0), ('p_cendre', 8.7), ('p_salt', 13.4), ('p_tide', 14.1), ('p_dogs', 18.4))): sheet(p, n_, T(X(xx), 1.62 + .02 * (i % 3), .004 + .001 * i) @ R('z', (i * 37 % 5 - 2) * .5), 1.08)
        sheet(p, 'n23', T(X(-.42), 2.45, .006), 1); sheet(p, 'n_boyer', T(X(9.9), 2.95, .006), 1); sheet(p, 't_a', T(X(21.9), .95, .003), 1); sheet(p, 't_d', T(X(9.7), 1.1, .003), 1); p.box((X(3.35), 1.45, .03), (.12, .20, .05), 'steel', r=.006); p.box((X(4.2), 3.05, .10), (.30, .16, .20), 'steel_black', r=.02, seg=2)
    f.pipe(X(25.7), H); f.pipe(X(-3.8), H)
    with p.at(f.M): p.quad((0, H + .1, -.05), (30, H + .1, -.05), (30, H + 1.5, -3.2), (0, H + 1.5, -3.2), 'zincw', nu=10)
    solid(-4, -.05, 0, 6.6, 0, .35); solid(3.05, 26, 0, 6.6, 0, .35); solid(-.05, 3.05, 3.15, 6.6, 0, .35); p.done((((1.5, 2.5, -1)), 15, 0, 6))

def bakery():
    """number 25: a small shop you can walk into, counter first"""
    p = P_('bakery'); x0, x1 = 26.0, 36.0; f = Front(p, (x1, 0, 0), (-1, 0, 0), (0, 0, -1)); X = lambda x: x1 - x; L = 10.; gf, fh, fl = 3.5, 2.95, 4; top = gf + fl * fh; xs = [1.3, 3.75, 6.25, 8.7]; holes = [(x - .525, x + .525, gf + k * fh + .62, gf + k * fh + .62 + (2.0 if k < 2 else 1.75)) for k in range(fl) for x in xs]; f.wall(0, L, gf, top, 'wall_c', holes); [f.window((a + b) / 2, y, 1.05, y1 - y, 'joinery', seed=900 + i, shut='shutter_w' if i % 4 != 2 else None) for i, (a, b, y, y1) in enumerate(holes)]; shop = (X(33.4), X(27.6), 0, 2.85); door = (X(35.4), X(34.2), 0, 2.55); f.wall(0, L, 0, gf, 'wall_c', [shop, door]); f.door(X(34.8), 1.2, 2.55, 'door_c'); f.band(0, L, gf - .04, .20, .12); f.band(0, L, top + .1, .26, .34); f.band(0, X(35.4), .3, .6, .05, 'plinth'); f.band(X(27.6), L, .3, .6, .05, 'plinth')
    with p.at(f.M):
        a, b, _, h = shop; p.box(((a + b) / 2, h + .30, .07), (b - a + .2, .58, .16), 'shopred', r=.02, seg=2); r = props.pr('sign_boul'); p.print_(((a + b) / 2, h + .30, .151), (1.75, 0, 0), (0, 1.75 * r[5] / r[4], 0), r[:4], 'sprint', .002); dr = (b - 1.35, b - .25)      # doorway at the end next to the venue
        for x in (a, a + 1.42, a + 2.84, dr[0] - .10, dr[1] + .16): p.box((x, h / 2, -.05), (.11, h, .16), 'shopred', r=.012)
        p.box(((a + dr[0]) / 2, .34, -.04), (dr[0] - a, .68, .14), 'shopred', r=.015); p.box(((a + b) / 2, h - .06, -.05), (b - a, .12, .16), 'shopred', r=.012); p.quad((a, .68, -.07), (dr[0], .68, -.07), (dr[0], h - .1, -.07), (a, h - .1, -.07), 'glass_clear'); p.box((dr[1] + .05, 1.25, -.62), (.045, 2.5, 1.05), 'shopred', r=.008) if False else None
        # striped awning
        n = 22; xa, xb = a - .1, b + .1
        for i in range(n): u, v = xa + (xb - xa) * i / n, xa + (xb - xa) * (i + 1) / n; m = 'awning_r' if i % 2 else 'awning_w'; p.quad((u, 3.02, .10), (v, 3.02, .10), (v, 2.55, 1.15), (u, 2.55, 1.15), m, both=True); p.quad((u, 2.55, 1.15), (v, 2.55, 1.15), (v, 2.36, 1.16), (u, 2.36, 1.16), m, both=True)
        # the room: tiles, shelves of bread, a glass counter, a till, warm lamps
        z1 = -3.0; p.quad((a, .01, -.1), (b, .01, -.1), (b, .01, z1), (a, .01, z1), 'shopfloor', nu=4, nv=2); p.quad((a, 0, z1), (b, 0, z1), (b, h, z1), (a, h, z1), 'shoptile'); [p.quad((x, 0, z1), (x, 0, -.1), (x, h, -.1), (x, h, z1), 'shopwall', both=True) for x in (a, b)]; p.quad((a, h, z1), (b, h, z1), (b, h, -.1), (a, h, -.1), 'shopwall', both=True); cz = -1.55
        p.box(((a + dr[0]) / 2 + .1, .48, cz), (dr[0] - a - .5, .92, .62), 'shopwood', r=.01); p.box(((a + dr[0]) / 2 + .1, .955, cz), (dr[0] - a - .46, .04, .66), 'marble', r=.008); p.box(((a + dr[0]) / 2 - .3, 1.16, cz - .02), (dr[0] - a - 1.6, .36, .02), 'glass_clear', r=.003) if False else p.quad((a + .3, .98, cz + .30), (dr[0] - .9, .98, cz + .30), (dr[0] - .9, 1.34, cz + .22), (a + .3, 1.34, cz + .22), 'glass_clear'); rn = random.Random(4)
        for i in range(26): x = a + .45 + (i % 13) * .20; p.ring([[(x + .055 * q, 1.0 + .030 * math.sin(t) * (1 - q * q) + .02, cz + .10 - (i // 13) * .20 + .030 * math.cos(t) * (1.02 - q * q) + .03 * q * q) for t in np.linspace(0, 6.283, 8, endpoint=False)] for q in (-1, -.6, -.2, .2, .6, 1)], 'crust', col=(1, .92 + .1 * rn.random(), .9))
        for sy in (1.15, 1.55, 1.95): p.box(((a + b) / 2, sy, z1 + .20), (b - a - .4, .035, .36), 'shopwood', r=.006)
        for i in range(44): x = a + .5 + i * .10; p.ring([[(x + .033 * math.cos(t) * k, 1.18 + .62 * q * .55, z1 + .16 + .10 * q + .033 * math.sin(t) * k) for t in np.linspace(0, 6.283, 7, endpoint=False)] for q, k in ((0, .4), (.06, 1), (.5, 1.08), (.94, 1), (1, .4))], 'crust', col=(1, .85 + .2 * rn.random(), .8)) if x < b - .4 else None
        for i in range(9): x = a + .6 + i * .52; p.box((x, 1.64, z1 + .2), (.30, .15, .24), 'crust', r=.06, seg=3, puff=.01, col=(.9, .75, .65))
        for x in (a + 1.0, a + 2.6, a + 4.2, b - .7): p.cyl((x, h, -1.2), (x, 2.36, -1.2), .004, 'steel_black', seg=6); p.lathe([(.02, .10), (.05, .08), (.13, 0), (.12, 0), (.02, .06)], 'steel_black', 20, T(x, 2.28, -1.2)); p.lathe([(.05, .0), (.001, -.03)], 'lampw', 12, T(x, 2.30, -1.2))
        p.box((dr[0] - .45, 1.08, cz), (.30, .22, .24), 'steel_black', r=.02, seg=2); sheet(p, 'chalk', T(b - .012, 1.55, -1.7) @ R('y', -90), 1); sheet(p, 'n25', T(X(33.85), 2.45, .006), 1)
        p.quad((0, top + .2, -.10), (L, top + .2, -.10), (L, top + 2.5, -1.25), (0, top + 2.5, -1.25), 'zincw', nu=5); p.quad((0, top + 2.5, -1.25), (L, top + 2.5, -1.25), (L, top + 3.1, -5), (0, top + 3.1, -5), 'zincw')
    gables(p, f, L, top); wx = lambda v: x1 - v; solid(wx(b), wx(b) - 1.7, 0, 4, 0, .3); solid(wx(dr[0] - .05), wx(a), 0, 1.4, 0, .15); solid(wx(a), 36, 0, 4, 0, .3); solid(wx(a) + .02, wx(a) + .1, 0, 3, 0, 3); solid(wx(b) - .1, wx(b), 0, 3, 0, 3); solid(27, 34, 0, 3, 3.0, 3.1); solid(wx(dr[0] - .15), wx(a + .35), 0, 1.0, 1.22, 1.88); solid(27.5, 33.6, -.3, .01, 0, 3.05, 1); p.done((((30.5, 2, -1)), 11, 0, 5))

def ends():
    p = P_('ends'); rn = random.Random(8)
    for o, r, n, L in (((-62, 0, -26), (0, 0, 1), (1, 0, 0), 42), ((62, 0, 16), (0, 0, -1), (-1, 0, 0), 42), ((-46, 0, -10), (0, 0, -1), (-1, 0, 0), 16), ((-46, 0, 16), (0, 0, -1), (-1, 0, 0), 16), ((46, 0, -26), (0, 0, 1), (1, 0, 0), 16), ((46, 0, 0), (0, 0, 1), (1, 0, 0), 16)):
        f = Front(p, o, r, n); x = 0; k = 0
        while x < L - 1:
            w = min(L - x, rn.uniform(9, 12)); w = L - x if L - x - w < 5 else w; fl = rn.randint(4, 6); top = 3.4 + fl * 2.95; m = rn.choice(('wall_a', 'wall_b', 'wall_c', 'wall_s')); c = max(2, int(w / 2.4)); xs = [x + w * (i + .5) / c for i in range(c)]; holes = [(q - .525, q + .525, 3.4 + j * 2.95 + .6, 3.4 + j * 2.95 + 2.45) for q in xs for j in range(fl)]; f.wall(x, x + w, 0, top, m, holes); [f.window((h[0] + h[1]) / 2, h[2], 1.05, 1.85, seed=int(x * 10) + i, rail=False) for i, h in enumerate(holes)]; f.band(x, x + w, 3.3, .2, .1); f.band(x, x + w, top + .1, .26, .34)
            with p.at(f.M): p.quad((x, top + .2, -.1), (x + w, top + .2, -.1), (x + w, top + 2.5, -1.3), (x, top + 2.5, -1.3), 'zincw')
            x += w
    solid(-62.5, -62, 0, 5, -26, 16); solid(62, 62.5, 0, 5, -26, 16); solid(-62, 62, 0, 5, -26.5, -26); solid(-62, 62, 0, 5, 16, 16.5) if False else None; solid(-62, -46, 0, 5, 15.5, 16); solid(46, 62, 0, 5, 15.5, 16)
    f = Front(p, (-46, 0, -10), (0, 0, -1), (-1, 0, 0)); sheet_on(p, f, 'n_menil', 1.1, 2.9); p.done()

def car(name, x, z, col, kind='hatch', flip=False, plate=0):
    """lofted along its length: x of the part is the length, front at -x"""
    p = P_('car_' + name); L, W2, H = (4.0, .87, 1.46) if kind == 'hatch' else (4.9, .97, 1.92) if kind == 'van' else (4.45, .90, 1.44); van = kind == 'van'
    # station: along, half width low, belt height, top height, half width of the top
    st_ = {'hatch': [(0, .60, .52, .56, .56), (.02, .76, .62, .70, .66), (.10, .84, .72, .80, .72), (.24, .87, .84, .93, .74), (.27, .87, .86, .98, .74), (.44, .87, .92, 1.40, .60), (.55, .87, .93, 1.46, .60), (.75, .87, .96, 1.43, .59), (.90, .86, .99, 1.32, .58), (.965, .84, .98, 1.06, .66), (.99, .78, .80, .86, .66), (1, .70, .60, .62, .60)],
           'sedan': [(0, .60, .50, .54, .56), (.02, .78, .60, .68, .68), (.10, .87, .70, .78, .74), (.27, .90, .82, .90, .76), (.30, .90, .84, .95, .76), (.46, .90, .90, 1.38, .60), (.58, .90, .92, 1.44, .60), (.74, .90, .94, 1.38, .59), (.90, .89, .97, 1.08, .68), (.97, .86, .95, 1.02, .70), (.99, .80, .78, .84, .70), (1, .72, .58, .60, .62)],
           'van': [(0, .70, .60, .66, .66), (.02, .86, .74, .84, .78), (.09, .95, .92, 1.02, .82), (.17, .97, 1.02, 1.12, .84), (.19, .97, 1.04, 1.18, .84), (.31, .97, 1.10, 1.86, .78), (.42, .97, 1.12, 1.93, .78), (.70, .97, 1.12, 1.93, .78), (.95, .97, 1.12, 1.90, .78), (.985, .96, 1.10, 1.84, .78), (1, .92, 1.0, 1.70, .76)]}[kind]
    M = T(x, -.12, z) @ (R('y', 180) if flip else np.eye(4)) @ T(-L / 2, 0, 0); q = np.linspace(0, 1, 49); S0 = A(st_); S1 = np.stack([np.interp(q, S0[:, 0], S0[:, i]) for i in range(5)], 1); rows = []
    for u, w, bl, tp, tw in S1: rows.append([(u * L, yy, zz) for yy, zz in ((.24, w * .90), (.34, w * .98), (.52, w), (bl - .10, w * .995), (bl, w * .965), (bl + (tp - bl) * .55, w * .965 + (tw - w * .965) * .52), (tp - .035, tw), (tp, tw - .07), (tp + .018, tw * .5), (tp + .024, 0))])
    C = A(rows); n, k = C.shape[:2]; C = np.concatenate([C, (C * (1, 1, -1))[:, ::-1][:, 1:]], 1); kk = C.shape[1]; V = C.reshape(-1, 3); idx = lambda i, j: i * kk + j; paint, glass = [], []
    cab = (.445, .905) if kind == 'hatch' else (.465, .74) if kind == 'sedan' else (.315, .46); ws = (.29, .435) if kind == 'hatch' else (.32, .455) if kind == 'sedan' else (.20, .305); rw = (.905, .955) if kind == 'hatch' else (.75, .885) if kind == 'sedan' else (2, 2)
    for i in range(n - 1):
        u = (q[i] + q[i + 1]) / 2
        for j in range(kk - 1):
            jj = j if j < k - 1 else kk - 2 - j; side_ = jj in (4, 5); roof_ = jj >= 6; pillar = abs(u - (cab[0] + cab[1]) / 2) < .012; g = (side_ and cab[0] < u < cab[1] and not pillar) or (roof_ and (ws[0] < u < ws[1] or rw[0] < u < rw[1])); (glass if g else paint).append((idx(i, j), idx(i, j + 1), idx(i + 1, j + 1), idx(i + 1, j)))
    ctr = A((L / 2, .7, 0)); NN = smooth_normals(V, A(paint + glass), (V - ctr) * (.3, 1, 1.2))
    with p.at(M):
        p.add(V, A(paint), 'carpaint', NN, 'box', col=col, off=(0, 0)); p.add(V, A(glass), 'glass_dark', NN, 'box', off=(0, 0)); p.quad((.1, .25, -W2 + .1), (L - .1, .25, -W2 + .1), (L - .1, .25, W2 - .1), (.1, .25, W2 - .1), 'black_ex', both=True); wx = (.185 * L, .80 * L)
        for a in wx:
            for s in (-1, 1): an = np.linspace(-.35, math.pi + .35, 20); p.prism([(a + .355 * math.cos(t), .31 + .355 * math.sin(t)) for t in an], s * (W2 - .02), s * (W2 + .006), 'black_ex', 'xy'); wheel(p, T(a, .31, s * (W2 - .085)) @ (np.eye(4) if s > 0 else R('y', 180)) @ S(.62, .62, .66))
        for s in (-1, 1): p.box((.09, .66 if not van else .84, s * (W2 - .22)), (.14, .13, .30), 'lens', r=.04, seg=3); p.box((L - .06, .84 if not van else 1.05, s * (W2 - .10)), (.09, .22 if not van else .42, .16), 'lens_red', r=.03, seg=3); p.box((cab[0] * L - .06, .98 if not van else 1.18, s * (W2 + .06)), (.10, .11, .17), 'carpaint', r=.035, seg=3, col=col); p.box((L / 2, .30, s * (W2 - .02)), (L * .46, .10, .05), 'black_ex', r=.02); p.box((L * .56, .80 if not van else 1.0, s * (W2 + .002)), (.16, .022, .014), 'black_ex', r=.005); [p.box((L * v, .62, s * (W2 + .0005)), (.005, .62, .002), 'black_ex', r=.0005) for v in ((.44, .68, .86) if not van else (.33, .50))]
        p.box((.02, .42, 0), (.10, .16, W2 * 1.3), 'black_ex', r=.03, seg=2); p.box((L - .02, .40, 0), (.10, .18, W2 * 1.5), 'black_ex', r=.03, seg=2); sheet(p, 'fp%d' % plate, T(-.032, .42, 0) @ R('y', -90), 1); sheet(p, 'fp%d' % plate, T(L + .032, .52, 0) @ R('y', 90), 1)
    solid(x - L / 2, x + L / 2, -.12, H - .1, z - W2, z + W2); p.done(draw=False)

def furniture():
    p = P_('furniture')
    for x in list(np.arange(4.6, 25.5, 1.5)) + list(np.arange(-44, -26, 1.5)): p.cyl((x, 0, -1.78), (x, .95, -1.78), .038, 'potelet', seg=14); p.lathe([(.038, .95), (.046, .96), (.046, 1.0), (.025, 1.04), (.001, 1.05)], 'potelet', 14, T(x, 0, -1.78)); solid(x - .05, x + .05, 0, 1, -1.83, -1.73)
    # wheelie bins, a hoop with its bag, a parking meter, a utility box
    for x, z, c, a in ((-5.2, -.42, (.02, .07, .035), 4), (-5.95, -.40, (.02, .07, .035), -6), (-6.7, -.43, (.30, .24, .02), 3), (22.2, -.42, (.02, .07, .035), 2), (-31, -9.5, (.02, .07, .035), 178), (12, -9.5, (.30, .24, .02), 183)):
        with p.at(T(x, 0, z) @ R('y', a)): p.box((0, .55, 0), (.56, .88, .62), 'binp', r=.03, seg=2, col=(.05, .06, .06)); p.box((0, 1.02, -.01), (.60, .06, .70), 'binp', r=.02, seg=2, col=c); p.cyl((-.27, .10, .26), (.27, .10, .26), .10, 'tyre', seg=18); p.cyl((-.24, 1.0, .36), (.24, 1.0, .36), .016, 'binp', seg=10, col=(.05, .06, .06))
        solid(x - .32, x + .32, 0, 1.05, z - .36, z + .36)
    for x, z in ((3.75, -1.70), (-27, -1.7), (9, -8.35)): p.cyl((x, 0, z), (x, 1.05, z), .035, 'potelet', seg=12); p.lathe([(.23, 0), (.23, .03), (.21, .03), (.21, 0), (.23, 0)], 'potelet', 24, T(x + .0, .98, z), hard=True); p.lathe([(.205, .99), (.215, .7), (.20, .42), (.13, .22), (.001, .20)], 'binbag', 20, T(x, 0, z), both=True); solid(x - .2, x + .2, 0, 1, z - .2, z + .2)
    p.box((-8.4, .62, -.22), (.95, 1.24, .36), 'utility', r=.015, seg=2); p.box((-8.4, 1.26, -.22), (1.0, .05, .42), 'utility', r=.01); sheet(p, 't_b', T(-8.45, .75, -.402) @ R('y', 180), .6); sheet(p, 'p_oma', T(-8.75, .7, -.4015) @ R('y', 180) @ R('z', 3), .55); solid(-8.9, -7.9, 0, 1.3, -.42, 0)
    p.done()
    for i, (x, z, s) in enumerate(((-34, -10, 1), (-18, -10, 1), (-1, -10, 1), (15, -10, 1), (32, -10, 1), (-43.5, 0, -1), (45, -10, 1))):    # sodium lanterns on brackets
        q = P_('lamp_%d' % i); q.tag = dict(kind='lamp', at=[x, 6.05, z + s * 1.42]); y = 6.2; q.tube([(x, y - .55, z + s * .03), (x, y - .10, z + s * .35), (x, y + .12, z + s * .9), (x, y + .06, z + s * 1.25)], .032, 'ironwork', 10, 6); q.box((x, y - .2, z + s * .02), (.12, .95, .05), 'ironwork', r=.01); q.box((x, y + .03, z + s * 1.42), (.24, .12, .62), 'lampbody', r=.05, seg=3); q.box((x, y - .045, z + s * 1.44), (.17, .05, .42), 'sodium', r=.02, seg=2); q.done(draw=False)

if globals().get('GO', 1):
  try:
    coll('street', True); shade(); look((-2, 3, -5), 34, 20, 18); ground(); venue(); bakery()
    house('a1', 1, -16.5, -4, 5, 'wall_a', 11, 'flat', 'shutter_g'); house('a2', 1, -28, -16.5, 4, 'wall_s', 12, 'shop', None); house('a3', 1, -36.5, -28, 6, 'wall_b', 13, 'flat', None); house('a4', 1, -46, -36.5, 3, 'wall_c', 14, 'garage', 'shutter_w'); house('a5', 1, 36, 46, 5, 'wall_b', 15, 'flat', None)
    for i, (x0, x1, fl, w, g, sh) in enumerate(((-46, -35.5, 5, 'wall_s', 'shop', None), (-35.5, -25, 4, 'wall_c', 'flat', 'shutter_w'), (-25, -13.5, 6, 'wall_a', 'flat', None), (-13.5, -3.5, 3, 'wall_brick', 'garage', None), (-3.5, 8.5, 5, 'wall_b', 'shop', None), (8.5, 17.5, 4, 'wall_c', 'flat', 'shutter_g'), (17.5, 29, 6, 'wall_s', 'shop', None), (29, 37.5, 3, 'wall_a', 'flat', 'shutter_w'), (37.5, 46, 5, 'wall_b', 'flat', None))): house('b%d' % i, -1, x0, x1, fl, w, 40 + i, g, sh)
    ends(); furniture()
    for a in (('a', 9.4, -3.15, (.10, .11, .12), 'hatch', False, 0), ('b', 14.6, -3.12, (.33, .33, .32), 'van', False, 1), ('c', 20.4, -3.16, (.16, .02, .025), 'sedan', True, 2), ('d', -27.2, -3.14, (.05, .08, .14), 'hatch', False, 3), ('e', -32.2, -3.1, (.42, .42, .41), 'van', False, 0), ('f', -37.6, -3.15, (.03, .03, .032), 'sedan', False, 1), ('g', 37.5, -3.15, (.24, .25, .25), 'hatch', False, 2)): car(*a)
    json.dump(dict(rows=[dict(v=r) for r in SOL]), open(ART + 'BusMesh/street_solid.json', 'w')); look((-4, 3, -4), 26, 18, 10); print('street', sum(len(o.data.polygons) for o in coll('street').objects), 'faces', len(SOL), 'solids')
  finally: Part.box = _box
