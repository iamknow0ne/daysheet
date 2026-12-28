"""The wardrobe of a tour, as patterns (cloth.py does the sewing)."""
import numpy as np, kit, mh
from cloth import *
I = mh.IDX; CLOTH, SOLID = kit.CLOTH, kit.SOLID
JERSEY, DENIM, RIPSTOP, RIB, FLEECE, LEATHER, NYLON, POPLIN, WEB = range(9)
ALL = {}
def make(f): ALL[f.__name__] = f; return f

def even(s, plane=.9, rounds=6):
    """Rims cut along the body's grid are ragged: lay each on its plane and iron it."""
    for l in s.rims():
        l = np.array(l); p = s.V[l]; c = p.mean(0); n = np.linalg.svd(p - c)[2][2]; p = p - ((p - c) @ n)[:, None] * n * plane
        for _ in range(rounds): p = p * .4 + (np.roll(p, 1, 0) + np.roll(p, -1, 0)) * .3
        s.V[l] = p
    return s
def neckline(b, front, back, side=.0):
    """True below a neck opening that dips in front."""
    n = b['P'][I['neck']]; z = (b['B'][:, 2] - n[2]) / .07; x = np.abs(b['B'][:, 0]) / .06; return b['B'][:, 1] < n[1] + np.where(z > 0, -front * np.minimum(z, 1.5), back * -z) + .012 * np.minimum(x, 1.5) + side
def torso(b): return (b['aw'] < .5) & (b['lw'] < .75)
def band(s, loop, width, rise, inn, thick=.004, rows=3, seam=.0):
    """A ribbed strip sewn to a rim. rise, inn: which way it runs from the rim (unit directions per point)."""
    p = s.V[loop]; m = len(loop); d = unit(rise); o = unit(inn); R = [p - o * .001]; R += [p + d * width * (k + 1) / rows + o * thick * .6 for k in range(rows)]; R += [R[-1] - o * thick, p + d * width * .1 - o * thick]; V = np.concatenate(R); F = [[r * m + j, r * m + (j + 1) % m, (r + 1) * m + (j + 1) % m, (r + 1) * m + j] for r in range(len(R) - 1) for j in range(m)]
    b = Sheet(V, F); n = np.cross(V[F[0][1]] - V[F[0][0]], V[F[0][3]] - V[F[0][0]])
    if n @ o[0] < 0: b.F = [f[::-1] for f in b.F]
    rm = np.zeros(len(V)); rm[:m] = .8; b.a['rim'] = rm; return b
def loop_near(s, p): L = [l for l in s.rims() if len(l) > 7]; return min(L, key=lambda l: np.linalg.norm(s.V[l].mean(0) - p))

def top(g, sleeve, hemy, ease, sleeve_ease, front=.045, back=.0, narrow=0., frames=42, mass=.22, bend=.5, levels=2, arms=True, thick=.0022, stiff=15, shoulder=.006, armhole=None):
    """Shirts of every kind: ease grows from the shoulders down."""
    B = body(g); P = B['P']; hip = P[I['hips']][1]; sh = P[I['armL']][1]
    def keep(b):
        t = (b['aw'] < .5) & (b['y'] > hip + hemy) & neckline(b, front, back)
        if armhole is not None: t &= np.abs(b['B'][:, 0]) < np.interp(b['y'], [sh - .16, sh - .08, sh + .02], armhole)
        return t | (arms & (b['aw'] >= .5) & (b['arm'] < sleeve))
    def let(b):
        down = soft(-b['y'], -sh + .02, -hip - .05); e = shoulder + (ease - shoulder) * np.clip(down * 1.25 + .15 * (b['B'][:, 2] > 0), 0, 1); a = np.clip(b['arm'] / max(sleeve, .01), 0, 1); e2 = sleeve_ease * (.45 + .55 * a); w = soft(b['aw'], .35, .65); return e * (1 - w) + e2 * w
    s = cut(g, keep, let); even(s); hemz = s.V[:, 1] < hip + hemy + .03; s.V[hemz & (s.a['aw'] < .5), 1] -= .015
    for _ in range(levels): s.smooth()
    s = simulate(s, g, frames, mass=mass, bend=bend, stiff=stiff); clear(s, g, .004); return s

def shirt_layers(s, g, col=(0, 0), collar=.017, cuffs=None, weave=JERSEY, scale=7., tilt=.55, thick=.0045):
    """Neck rib and hems for a jersey top."""
    P = body(g)['P']; n = P[I['neck']]; l = loop_near(s, n + [0, .01, .01]); l = np.array(l); p = s.V[l]; c = p.mean(0); inward = c - p; inward[:, 1] = 0; up = np.array([0, 1., 0]) * tilt + unit(inward) * (1 - tilt); lay = []
    r = band(s, l, collar, up, -unit(inward) + [0, .35, 0], thick); nk = c
    hem(s, skip=lambda q: np.linalg.norm(q - nk) < .03); lay = [(s, col[0], weave, scale, CLOTH), (r, col[1], RIB, scale * 1.6, CLOTH)]; return lay

@make
def tee(g=1.): s = top(g, .66, -.075, .032, .026); finish('tee', shirt_layers(s, g), g)
@make
def tee_f(g=0.): s = top(g, .46, -.035, .018, .016, front=.055); finish('tee_f', shirt_layers(s, g), g)

def legs(g, length, waist, thigh, calf, frames=45, mass=.35, bend=2.5, stiff=25, extra=0., levels=1, hold=.03, crotch=.012):
    B = body(g); P = B['P']; hip = P[I['hips']][1]
    def keep(b): return ((b['lw'] >= .5) & (b['leg'] < length)) | ((b['lw'] < .5) & (b['aw'] < .3) & (b['y'] < hip + waist))
    def let(b):
        t = np.clip(b['leg'], 0, 2); e = np.interp(t, [0, .35, 1, 1.5, 2], [thigh * .6, thigh, (thigh + calf) / 2, calf, calf]); inner = soft(-np.abs(b['B'][:, 0]), -.055, -.02) * soft(-t, -.5, -.15); e = e * (1 - inner) + np.minimum(e, crotch) * inner; w = soft(b['y'], hip - .06, hip + waist - .015); return e * (1 - w) + .005 * w
    s = cut(g, keep, let); even(s)
    if extra:   # longer than the leg, so it stacks on the shoe
        t = soft(s.a['leg'], 1.1, length); s.V[:, 1] -= t * extra
    for _ in range(levels): s.smooth()
    top_ = s.V[:, 1]; pin = soft(top_, hip + waist - hold, hip + waist - hold * .3) * (s.a['lw'] < .6)
    foot = [f for f in B['F'] if all(B['leg'][v] > 1.7 and B['lw'][v] > .5 for v in f)]; u = sorted({v for f in foot for v in f}); m = {v: i for i, v in enumerate(u)}; shoe = (B['B'][u] + B['N'][u] * .012, [[m[v] for v in f] for f in foot])
    s = simulate(s, g, frames, pin=pin, mass=mass, bend=bend, stiff=stiff, extra=[shoe]); clear(s, g, .004); return s
def waistband(s, g, width=.038, thick=.004, seg=1):
    P = body(g)['P']; l = np.array(loop_near(s, P[I['hips']] + [0, .1, 0])); p = s.V[l]; c = p.mean(0); o = p - c; o[:, 1] = 0; o = unit(o); r = band(s, l, width, np.array([0, 1., 0]) - o * .10, o, thick, 3); return r, l, c
@make
def jeans(g=1.):
    s = legs(g, 2.02, .055, .013, .020, extra=.045, levels=2); r, l, c = waistband(s, g); hem(s, .018, .0028, .014, skip=lambda q: np.linalg.norm(q - c) < .05); trims = pockets(s, g, c); finish('jeans', [(s, 0, DENIM, 6., CLOTH), (r, 0, DENIM, 6., CLOTH)] + trims, g)
def raised(s, inside, h, slot, weave, scale, drop=None):
    """A patch lifted off a surface: pockets, flaps."""
    N = s.normals(); k = inside(s.V, N); F = [f for f in s.F if all(k[v] for v in f)]
    if not F: return []
    q = Sheet(s.V + N * h, F, **{a: v for a, v in s.a.items() if a != 'rim'}); q.compact(); q = hem(q, .004, h * 1.05, .006); return [(q, slot, weave, scale, CLOTH)]
def pockets(s, g, c):
    B = body(g); hip = B['P'][I['hips']][1]; x0 = .062; y0 = hip - .045
    return raised(s, lambda V, N: (np.abs(np.abs(V[:, 0]) - x0) < .043) & (np.abs(V[:, 1] - y0) < .055) & (N[:, 2] < -.3), .0024, 0, DENIM, 6.)

def last(g, sole_h=.030, grow=.007, toe=.010, high=0.):
    """A shoe shape around the foot: a smooth shell, wider at the toe, with a straight sole."""
    b = body(g); res = []
    for sx in (1, -1):
        f = [q for q in b['F'] if all(b['leg'][v] > 1.72 and b['lw'][v] > .5 and b['B'][v, 0] * sx > 0 for v in q)]; u = np.unique([v for q in f for v in q]); V = b['B'][u]; a = b['P'][I['foot' + ('L' if sx > 0 else 'R')]]; t = b['P'][I['toe' + ('L' if sx > 0 else 'R')]]; d = t - a; d[1] = 0; d = unit(d); r = np.array([d[2], 0, -d[0]]); q = V - a; L = q @ d; W = q @ r; low = V[:, 1].min(); lo, hi = L.min() - .010, L.max() + toe + .004; n = 40; m = 36
        prof = []   # width left and right, and height, along the foot
        for i in range(n):
            x = lo + (hi - lo) * i / (n - 1); k = np.abs(L - x) < .016; k2 = k & (V[:, 1] < low + .055); w = W[k2] if k2.any() else W[np.argsort(np.abs(L - x))[:6]]; h = V[k, 1].max() - low if k.any() else .02; prof.append((w.min(), w.max(), h))
        P = np.array(prof); P = np.stack([np.convolve(np.pad(P[:, j], 3, 'edge'), np.ones(7) / 7, 'valid') for j in range(3)], 1); res.append(dict(a=a, d=d, r=r, low=low, lo=lo, hi=hi, P=P, n=n, sx=sx))
    return res
def shoe_layers(g, sole_h, grow, collar_y, style):
    lay = []
    for q in last(g):
        n, m = q['n'], 40; P = q['P']; ends = lambda i: np.sqrt(np.clip(1 - np.abs((i / (n - 1) - .5) * 2) ** 5, 0, 1)); mid = lambda i: (P[i, 0] + P[i, 1]) / 2; half = lambda i: (P[i, 1] - P[i, 0]) / 2 + grow
        xs = np.linspace(q['lo'], q['hi'], n); toW = lambda l, w, y: q['a'] * [1, 0, 1] + q['d'] * l[..., None] + q['r'] * w[..., None] + np.array([0, 1., 0]) * (q['low'] + y)[..., None]
        I_ = np.arange(n)
        def ring(k, y):   # outline of the sole at height y, widened by k
            th = np.arange(72) / 72 * 6.2832; l = (q['lo'] + q['hi']) / 2 + np.cos(th) * (q['hi'] - q['lo'] + k * 2) / 2 * np.where(np.abs(np.cos(th)) > 0, 1, 1); fi = np.clip((l - q['lo']) / (q['hi'] - q['lo']) * (n - 1), 0, n - 1); lo_, hi_ = np.interp(fi, I_, P[:, 0]) - grow - k, np.interp(fi, I_, P[:, 1]) + grow + k; c = (lo_ + hi_) / 2; h = (hi_ - lo_) / 2; e = np.sign(np.sin(th)) * np.abs(np.sin(th)) ** .55; return toW(l, c + h * e, np.full(72, y))
        t = .007 if style == 'boot' else .0055; rows = [ring(-.004, -sole_h), ring(t - .001, -sole_h + .003), ring(t, -sole_h * .5), ring(t, -.002), ring(t - .002, .004), ring(-.002, .005)]; V = np.concatenate(rows); F = [[r * 72 + j, (r + 1) * 72 + j, (r + 1) * 72 + (j + 1) % 72, r * 72 + (j + 1) % 72] for r in range(len(rows) - 1) for j in range(72)]; c0 = len(V); V = np.concatenate([V, rows[0].mean(0)[None]]); F += [[(j + 1) % 72, c0, j] for j in range(72)]; sole = orient(Sheet(V, F), V.mean(0)); mk = np.zeros(len(V)); mk[72 * 3:72 * 4] = 1; sole.a['rim'] = mk; lay.append((sole, 1, 0, 1, SOLID))
        # upper: arches over the foot from sole edge to sole edge, open at the ankle
        nu, nv = 44, 33; u = np.linspace(0, 1, nu); fi = u * (n - 1); lo_, hi_ = np.interp(fi, I_, P[:, 0]), np.interp(fi, I_, P[:, 1]); e = np.power(np.clip(1 - np.abs(u * 2 - 1) ** 6, .0, 1), .5); c = (lo_ + hi_) / 2; h = (hi_ - lo_) / 2 + grow; top_ = np.interp(u, [0, .06, .30, .42, .60, .80, .93, 1], [.052, .066, .078, .080, .066, .046, .034, .012]) * (1.0 if style != 'boot' else 1.05); V = []
        for i in range(nu):
            a = np.linspace(-1, 1, nv); w = np.sign(a) * np.abs(np.sin(a * np.pi / 2)) ** .62; y = np.cos(a * np.pi / 2) ** .55 * top_[i]; V.append(toW(np.full(nv, xs[0] + (xs[-1] - xs[0]) * u[i]) + (np.cos(a * np.pi / 2) * (.006 if u[i] < .1 else -.004 if u[i] > .9 else 0)), c[i] + h[i] * w * max(e[i], .05), y))
        V = np.concatenate(V); ank = q['a']; F = []
        hole = lambda v: ((v - ank) @ q['d'] / .050) ** 2 + ((v - ank) @ q['r'] / .036) ** 2 < 1
        for i in range(nu - 1):
            for j in range(nv - 1):
                f = [i * nv + j, i * nv + j + 1, (i + 1) * nv + j + 1, (i + 1) * nv + j]
                if not all(hole(V[k]) and V[k][1] > q['low'] + .055 for k in f): F.append(f)
        up = orient(Sheet(V, F), V.mean(0)); up.compact(); R = max(up.rims(), key=lambda l: up.V[l][:, 1].mean()); p = up.V[R]; cc = p.mean(0); d = p - cc; d[:, 1] = 0; d = unit(d); hgt = collar_y; col = band(up, np.array(R), hgt, np.array([0, 1., 0]) + d * (-.10 if style != 'boot' else -.02), d, .007, 3 if style != 'boot' else 6); up.a['rim'] = np.zeros(len(up.V)); lay += [(up, 0, RIPSTOP if style == 'skate' else LEATHER, 9, SOLID), (col, 0, RIPSTOP if style == 'skate' else LEATHER, 9, SOLID)]
        # tongue and laces
        lx = np.linspace(.50, .70, 6) if style == 'skate' else np.linspace(.46, .72, 7)
        for k, uu in enumerate(lx):
            i = uu * (nu - 1); r = np.linspace(-.42, .42, 9); a = r; f2 = uu * (n - 1); cw = np.interp(f2, I_, (P[:, 0] + P[:, 1]) / 2); hw = np.interp(f2, I_, (P[:, 1] - P[:, 0]) / 2) + grow; w = np.sign(a) * np.abs(np.sin(a * np.pi / 2)) ** .62; y = np.cos(a * np.pi / 2) ** .55 * np.interp(uu, u, top_) + .0035; l = np.full(9, xs[0] + (xs[-1] - xs[0]) * uu) + np.sign(a) * 0 + (a * .010 if k % 2 else -a * .010); V, F = tube(toW(l, cw + hw * w * .92, y), .0024, 5, flat=.6); lay.append((orient(Sheet(V, F), V.mean(0)), 2, WEB, 30, SOLID))
    return lay
def orient(s, c):
    """Faces look outwards."""
    N = s.normals()
    if ((s.V - c) * N).sum(1).mean() < 0: s.F = [f[::-1] for f in s.F]
    return s
@make
def skate(g=.5): finish('skate', shoe_layers(g, .022, .006, .012, 'skate'), g)
@make
def boots(g=.5): finish('boots', shoe_layers(g, .030, .009, .085, 'boot'), g)
