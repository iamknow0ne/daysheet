"""Grows hair, beards and brows as cards on the canonical head: roots inside a painted hairline, combed by a flow, bent by gravity, kept off the skin.
Each card point is tied to the body points under its root, so a groom fits every face.   hair.py [style ...] saves tmp/hair_<style>.npz for preview.py"""
import os, sys, functools, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mh, kit
from paint import hairline, beardzone, soft
from scipy.spatial import cKDTree
from scipy import sparse as sp
C = np.array([0, .765, .045]); WHORL = np.array([.008, .85, -.004])
unit = lambda v: v / np.maximum(np.linalg.norm(v, axis=-1, keepdims=True), 1e-9)

@functools.lru_cache(None)
def skull(g):
    """The body near the head: points, normals, search tree."""
    V, T, F, FT, G = mh.base(); B = kit.ref(g); bf = [f for f, q in zip(F, G) if q == 'body']; N = mh.normals(B, bf); u = np.unique(np.array([list(f) for f in bf])); A = kit.ref(.5); u = u[(A[u][:, 1] > .42)]
    inside = (np.hypot(A[u][:, 0], A[u][:, 1] - .683) < .03) & (A[u][:, 2] < .135) & (A[u][:, 2] > .02); u = u[~inside]; tri = np.array([t for t in mh.tris(bf) if A[t][:, 1].min() > .60]); return B, N, u, cKDTree(B[u]), tri

@functools.lru_cache(None)
def ears():
    e = np.zeros(19158)
    for t in ('ears/l-ear-trans-forward', 'ears/r-ear-trans-forward'): i, d = mh.target(t); m = np.linalg.norm(d, axis=1); e[i] = np.maximum(e[i], m / m.max())
    return e
def roots(g, dens, n, seed, sep=.5):
    """n points spread evenly where dens(canonical point) > 0. Returns (triangle corners, corner weights, canonical points)."""
    r = np.random.RandomState(seed); B, N, u, tr, tri = skull(g); A = kit.ref(.5); a = A[tri]; w = (np.maximum(dens(a.mean(1)), dens(a[:, 0])) > 0) & (ears()[tri].mean(1) < .62); tri = tri[w]; a = a[w]; ar = np.linalg.norm(np.cross(a[:, 1] - a[:, 0], a[:, 2] - a[:, 0]), axis=1)
    m = n * 14; k = r.choice(len(tri), m, p=ar / ar.sum()); b = r.rand(m, 2); f = b.sum(1) > 1; b[f] = 1 - b[f]; b = np.concatenate([1 - b.sum(1, keepdims=True), b], 1); p = (A[tri[k]] * b[..., None]).sum(1); d = dens(p); ok = r.rand(m) < d; k, b, p = k[ok], b[ok], p[ok]
    # throw out points that crowd a neighbour
    sp_ = sep * np.sqrt(ar.sum() / 2 / n); t = cKDTree(p); dead = np.zeros(len(p), bool)
    for i, nb in enumerate(t.query_ball_point(p, sp_)):
        if not dead[i]: dead[[j for j in nb if j > i]] = True
    i = np.flatnonzero(~dead)[:n]; return tri[k[i]], b[i], p[i]

def grow(g, R, L, flow, lift, seg=6, grav=0., stiff=1., comb=.5, gap=.0015, layer=None, rough=.0, seed=0, stop=None, wave=(0, 0), curl=(0, 0), clump=0):
    r = np.random.RandomState(seed); B, N, u, tr, _ = skull(g); tri, b, A0 = R; n = len(tri); p = (B[tri] * b[..., None]).sum(1); nr = unit((N[tri] * b[..., None]).sum(1)); layer = np.zeros(n) if layer is None else layer
    P = np.zeros((n, seg + 1, 3)); P[:, 0] = p; f = flow(p, nr, 0.); d = unit(unit(f - nr * (f * nr).sum(1, keepdims=True)) + nr * lift[:, None]); st = (L / seg)[:, None]; alive = np.ones(n)
    jit = unit(r.randn(n, 3))
    for i in range(1, seg + 1):
        d = unit(d + rough * (jit * .6 + r.randn(n, 3) * .5)); q = p + d * st * alive[:, None]; _, k = tr.query(q); k = u[k]; h = ((q - B[k]) * N[k]).sum(1); need = gap + layer * min(1, i / seg * 2.2); q = q + N[k] * np.maximum(need - h, 0)[:, None]; d = unit(q - p + d * 1e-5); p = q; P[:, i] = p
        near = np.exp(-np.maximum(h - need, 0) / .02)[:, None]; f = flow(p, N[k], i / seg); t = unit(f - N[k] * np.minimum((f * N[k]).sum(1, keepdims=True), 0)); d = unit(d * stiff + t * comb * near + np.array([0, -1., 0]) * grav * (i / seg + .3))
        if stop is not None: alive = alive * (1 - stop(p))
    if clump:   # locks: tips gather around a few leaders
        k = r.choice(n, max(n // clump, 1), replace=False); _, j = cKDTree(P[k, seg // 2]).query(P[:, seg // 2]); s = (np.arange(seg + 1) / seg)[None, :, None] ** 1.5 * .55; P = P * (1 - s) + (P[k][j] + (P[:, :1] - P[k][j][:, :1]) * .45) * s
    if wave[0] or curl[0]:
        t = unit(np.gradient(P, axis=1)); s = unit(np.cross(t, np.array([.3, .1, .95]))); v = np.cross(t, s); a = np.arange(seg + 1)[None] / seg; ph = r.rand(n)[:, None] * 6.28; ramp = np.minimum(a * 2.5, 1)[..., None]
        if curl[0]: w = a * curl[1] * 6.28 * r.uniform(.7, 1.3, (n, 1)) + ph; P = P + ramp * curl[0] * r.uniform(.6, 1.3, (n, 1, 1)) * (s * np.cos(w)[..., None] + v * np.sin(w)[..., None])
        if wave[0]: w = a * wave[1] * 6.28 + ph * .35 + P[:, :1, 0] * 30; P = P + ramp * wave[0] * (s * np.sin(w)[..., None] + v * .5 * np.cos(w * 1.3)[..., None])
    return P

class Cards:
    """Everything a groom has: strips of quads with their ties to the body."""
    def __init__(s, g): s.g = g; s.lod = [[], [], [], []]
    def add(s, P, R, w, cell, roll=.35, seed=0, taper=.35, keep=(1, .45, .18, .07), wide=(1, 1.65, 2.7, 4.2), shade=None, hang=True, out=None):
        """P: strands (n, k, 3), w: widths, cell: columns of the atlas to use."""
        r = np.random.RandomState(seed + 99); n, m = P.shape[:2]; cell = np.asarray(cell); cc = cell[r.randint(0, len(cell), n)]; ro = r.normal(0, roll, n); idr = r.rand(n); order = r.permutation(n); flip = r.rand(n) < .5; w = np.broadcast_to(w, n)
        for l in range(4):
            i = np.sort(order[:max(int(n * keep[l]), 1 if n else 0)]); k = np.unique(np.linspace(0, m - 1, max(m if l == 0 else int(np.ceil((m - 1) / (1.6, 2.4, 3.5)[l - 1])) + 1, 2)).round().astype(int)); Q = P[i][:, k]; t = unit(np.gradient(Q, axis=1)); o = unit(Q - (C if out is None else out)) if out is None or not callable(out) else out(Q)
            sd = unit(np.cross(t, o)); nn = np.cross(sd, t); c, si = np.cos(ro[i])[:, None, None], np.sin(ro[i])[:, None, None]; sd2 = sd * c + nn * si; nv = unit(unit(np.cross(sd2, t)) * .45 + o * .75); a = (k / (m - 1))[None, :, None]; ww = (w[i] * wide[l])[:, None, None] * .5 * (1 - taper * a ** 2)
            V = np.stack([Q - sd2 * ww, Q + sd2 * ww], 2); e = .06; u = np.stack([np.where(flip[i], 1 - e, e), np.where(flip[i], e, 1 - e)], 1)   # (n, k, 2, 3)
            uv = np.stack([np.broadcast_to(((cc[i][:, None] + u) / 8)[:, None], V.shape[:3]), np.broadcast_to(a, V.shape[:3])], -1); col = np.stack([np.broadcast_to(a, V.shape[:3]), np.broadcast_to(idr[i][:, None, None], V.shape[:3]), np.ones(V.shape[:3]), np.zeros(V.shape[:3])], -1)
            s.lod[l].append(dict(V=V, N=np.repeat(nv[:, :, None], 2, 2), T=np.repeat(t[:, :, None], 2, 2), uv=uv, col=col, tri=R[0][i], b=R[1][i], hang=hang))
    def tubes(s, P, R, rad, cell=7, sides=5, seed=0, reps=6, keep=(1, 1, .6, .4), hang=True):
        r = np.random.RandomState(seed + 5); n, m = P.shape[:2]; idr = r.rand(n); t = unit(np.gradient(P, axis=1)); x = unit(np.cross(t, [.2, .3, .9])); y = np.cross(t, x); rad = np.broadcast_to(rad, n)
        for l in range(4):
            i = np.arange(int(np.ceil(n * keep[l]))); sd = (sides, 4, 3, 3)[l]; k = np.unique(np.linspace(0, m - 1, max(int((m - 1) / (1, 2, 3, 4)[l]) + 1, 2)).round().astype(int)); a = np.arange(sd + 1) / sd * 6.2832; q = P[i][:, k]; av = k / (m - 1); prof = np.sqrt(np.clip((1.02 - av) * 9, 0, 1)) * np.clip(.75 + av * 3, 0, 1)
            nv = x[i][:, k][:, :, None] * np.cos(a)[None, None, :, None] + y[i][:, k][:, :, None] * np.sin(a)[None, None, :, None]; V = q[:, :, None] + nv * (rad[i][:, None] * prof[None])[..., None, None]; sh = V.shape[:3]
            uv = np.stack([np.broadcast_to((cell + .04 + .92 * np.arange(sd + 1) / sd) / 8, sh), np.broadcast_to((av * reps)[None, :, None], sh)], -1); col = np.stack([np.broadcast_to(av[None, :, None], sh), np.broadcast_to(idr[i][:, None, None], sh), np.ones(sh), np.zeros(sh)], -1)
            s.lod[l].append(dict(V=V, N=nv, T=np.repeat(t[i][:, k][:, :, None], sd + 1, 2), uv=uv, col=col, tri=R[0][i], b=R[1][i], hang=hang))
    def done(s):
        """Flattens to vertices, triangles per LOD, ties, weights, and how deep in the hair each point lies."""
        B, N, u, tr, _ = skull(s.g); V, Nn, Tt, uv, col, rows, tris, W = [], [], [], [], [], [], [], []; o = 0; Wb = mh.weights(); A = kit.ref(.5)
        for l in range(4):
            I = []
            for q in s.lod[l]:
                n, k, m = q['V'].shape[:3]; v = q['V'].reshape(-1, 3); c = np.arange(n * k * m).reshape(n, k, m) + o; a, b, d, e = c[:, :-1, :-1], c[:, :-1, 1:], c[:, 1:, 1:], c[:, 1:, :-1]; I.append(np.stack([np.stack([a, b, d], -1), np.stack([a, d, e], -1)], -2).reshape(-1, 3)); o += n * k * m
                rt = np.repeat(q['tri'], k * m, 0); rb = np.repeat(q['b'], k * m, 0); dn = soft(-v[:, 1], -.665, -.585) if q['hang'] else np.zeros(len(v)); _, j = tr.query(v); j = u[j]   # below the chin it lies on the shoulders
                rows.append((np.concatenate([rt, j[:, None]], 1), np.concatenate([rb * (1 - dn[:, None]), dn[:, None]], 1))); w = (Wb[rt] * rb[..., None]).sum(1); w = w * (1 - .75 * dn[:, None]) + Wb[j] * .75 * dn[:, None]; W.append(w)
                V.append(v); Nn.append(q['N'].reshape(-1, 3)); Tt.append(q['T'].reshape(-1, 3)); uv.append(q['uv'].reshape(-1, 2)); col.append(q['col'].reshape(-1, 4))
            tris.append(np.concatenate(I) if I else np.zeros((0, 3), int))
        V, Nn, Tt, uv, col = map(np.concatenate, (V, Nn, Tt, uv, col)); I = np.concatenate([r[0] for r in rows]); w = np.concatenate([r[1] for r in rows]); W = np.concatenate(W); S = sp.csr_matrix((w.ravel(), (np.repeat(np.arange(len(V)), 4), I.ravel())), (len(V), len(B))); S.sum_duplicates(); S.eliminate_zeros(); off = V - S @ B
        # depth: how much hair lies outside each point, looking away from the head
        n0 = tris[0].max() + 1; t = cKDTree(V[:n0]); o = unit(V - C); a = np.zeros(len(V))
        for d in (.004, .010, .018): a += np.minimum(np.array([len(x) for x in t.query_ball_point(V + o * d, .0045)]) / 26., 1)
        col[:, 2] = np.clip(1 - a / 3 * .85, .12, 1); return dict(S=S, off=off, V=V, N=Nn, T=Tt, uv=uv, col=col, tris=tris, W=W)

# ---------- styles ----------
def top(p): return soft(p[:, 1] + .25 * (p[:, 2] - .045), .800, .835)          # 1 on the top of the head, 0 on the sides
def scalp(high=0., lo=-1, hi=9): return lambda p: soft(hairline(p, high), 0, .007) * (p[:, 1] > lo) * (p[:, 1] < hi)
def round_(p): return unit((p - WHORL) * [1, .2, 1])
def side(p): return np.sign(p[:, :1] + 1e-4)
down = np.array([0, -1., 0])
def field(p, s, k=22.): return np.stack([np.sin(p[:, 1] * k + s) + np.sin(p[:, 2] * k * 1.7 + 2 * s), np.sin(p[:, 2] * k + 1.3 * s) + np.sin(p[:, 0] * k * 1.4 + s), np.sin(p[:, 0] * k + 2.1 * s) + np.sin(p[:, 1] * k * 1.8)], 1) * .5

def cropped(g, tl, sl, n=2600, sweep=(.55, 0, .35), lift=(.55, .12), rough=.10, w=.0062, seed=1, back=.25, high=0., grav=.1, cut=-1, clump=6, thick=(.010, .004), seg=5, comb=.35, stiff=1.2, cells=(0, 1, 2, 3, 4, 5)):
    """Short hair: length on top, length at the sides, and which way the top is swept."""
    c = Cards(g); R = roots(g, scalp(high, cut), n, seed); a = R[2]; r = np.random.RandomState(seed); t = top(a); m = len(a); L = (sl * (1 - t) + tl * t) * r.uniform(.72, 1.12, m) * np.clip(.35 + hairline(a, high) / .03, .35, 1); lay = r.rand(m) ** .8 * (thick[1] * (1 - t) + thick[0] * t); sw = np.array(sweep)
    fl = lambda p, nn, s: top(p)[:, None] * (round_(p) * .55 + sw) + (1 - top(p))[:, None] * (down + [0, 0, -back]) + rough * 2.2 * field(p, seed)
    P = grow(g, R, L, fl, lift[1] * (1 - t) + lift[0] * t + r.normal(0, .06, m), seg, grav, stiff, comb, .0012, lay, rough, seed, clump=clump); c.add(P, R, w * r.uniform(.7, 1.3, m), list(cells), .35, seed); return c

def fine_edge(c, g, high=0., L=.012, n=420, seed=50, flow=None, w=.0035):
    """Thin baby hairs along the hairline, so it does not look cut out."""
    R = roots(g, lambda p: soft(hairline(p, high), -.004, .001) * soft(-hairline(p, high), -.010, -.003), n, seed); r = np.random.RandomState(seed); m = len(R[2])
    if m: P = grow(g, R, L * r.uniform(.6, 1.3, m), flow or (lambda p, nn, s: top(p)[:, None] * round_(p) * [1, 1, -1] + (1 - top(p))[:, None] * (down + [0, 0, -.3])), r.uniform(.1, .5, m), 3, .1, 1, .4, .0006, None, .12, seed); c.add(P, R, w, [5, 6], .5, seed, keep=(1, .3, 0, 0))
    return c

def buzz(g=1.): c = cropped(g, .0065, .0045, 5200, (0, 0, .8), (.7, .45), .08, .0075, 2, clump=0, thick=(.0006, .0006), seg=2, cells=(5, 6, 6)); return c
def fade(g=1.): c = cropped(g, .028, .008, 4600, (0, 0, .9), (.85, .4), .12, .0070, 3, cut=.768, clump=0, thick=(.007, .001), seg=3, cells=(3, 4, 4, 5, 5)); return c
def short(g=1.): return fine_edge(cropped(g, .066, .026, 3900, (1.1, 0, -.15), (.42, .05), .05, seed=4, grav=.35, comb=.8, stiff=.8, thick=(.012, .003), clump=5), g, L=.018)
def short_f(g=0.): return fine_edge(cropped(g, .080, .042, 3900, (.8, 0, .75), (.35, .05), .06, seed=5, thick=(.013, .006), grav=.45, comb=.8, stiff=.8), g, L=.022, seed=51)
def grey_short(g=1.): return fine_edge(cropped(g, .046, .020, 3100, (.45, 0, -.75), (.25, .05), .04, seed=6, high=.012, thick=(.007, .003), grav=.2, comb=.8, stiff=.8), g, .012, .012)
def messy(g=1.): return fine_edge(cropped(g, .088, .044, 3600, (.35, 0, .65), (.50, .14), .16, .0068, 7, clump=9, thick=(.020, .009), grav=.45, seg=6, comb=.6, stiff=.8), g, L=.02, seed=52)
def curly(g=1.):
    c = Cards(g); R = roots(g, scalp(), 3400, 8); a = R[2]; r = np.random.RandomState(8); t = top(a); m = len(a); L = (.075 * (1 - t) + .125 * t) * r.uniform(.6, 1.15, m) * np.clip(.4 + hairline(a) / .03, .4, 1); lay = r.rand(m) * (.016 * (1 - t) + .028 * t)
    P = grow(g, R, L, lambda p, nn, s: nn * .4 + round_(p) * .5 + (1 - top(p))[:, None] * down * .5, .9 + .5 * r.rand(m), 11, .35, 1, .3, .001, lay, .12, 8, curl=(.0062, 2.6), clump=0); c.add(P, R, .0080 * r.uniform(.8, 1.3, m), [3, 4, 4, 5], .8, 8, taper=.2); return fine_edge(c, g, L=.02, seed=53)

def hang(g, L, cut=None, seed=9, n=1500, part=0., wave=(.004, 1.6), fringe=0., keepaway=1., thick=.016, back=0., seg=13, w=.0105):
    """Long hair falling from a parting."""
    c = Cards(g); R = roots(g, scalp(), n, seed); a = R[2]; r = np.random.RandomState(seed); m = len(a); lay = r.rand(m) ** .7 * thick; az = np.degrees(np.arctan2(np.abs(a[:, 0]), a[:, 2] - .045)); fr = (az < 40) & (a[:, 1] > .795) & (r.rand(m) < fringe); Ln = np.where(fr, .062, L * r.uniform(.80, 1.06, m))
    s0 = np.sign(a[:, 0] - part + r.normal(0, .002, m))
    def fl(p, nn, s):
        f = np.stack([s0 * .9, np.full(m, -.35), np.full(m, -.22 - back)], 1) * top(p)[:, None] + (1 - top(p))[:, None] * (down + [0, 0, -.12]); face = soft(p[:, 2], .085, .11) * soft(-p[:, 1], -.835, -.79) * keepaway; f = f + np.stack([s0 * 1.5, 0 * face, -1.1 + 0 * face], 1) * face[:, None]
        return np.where(fr[:, None], np.array([[0, -.35, 1.]]) * np.array([[1, 1, 1]]) + down * soft(p[:, 2], .12, .135)[:, None] * 1.6, f)
    P = grow(g, R, Ln, fl, np.where(fr, .25, .30 + .15 * r.rand(m)), seg, .85, .9, .75, .0025, lay, .025, seed, wave=wave, clump=7)
    if cut is not None:   # one blunt line: shorten what falls below it
        for i in range(m):
            if fr[i]: continue
            y = P[i, :, 1]; k = np.flatnonzero(y < cut + r.normal(0, .004))
            if len(k) and k[0] > 0: s = (k[0] - 1 + (y[k[0] - 1] - cut) / max(y[k[0] - 1] - y[k[0]], 1e-5)) / (seg); q = np.linspace(0, np.clip(s, .1, 1), seg + 1) * seg; P[i] = np.stack([np.interp(q, np.arange(seg + 1), P[i, :, j]) for j in range(3)], 1)
    x, y, z = P[..., 0], P[..., 1], P[..., 2]; near_ = soft(z, .070, .100) * ~fr[:, None]; hold = np.interp(y, [.70, .745, .775, .795, .812, .822], [.060, .066, .062, .046, .018, 0]) * near_; P[..., 0] = np.where(hold > np.abs(x), s0[:, None] * hold, x); P[..., 2] -= near_ * soft(-y, -.80, -.77) * np.maximum(z - .092, 0)   # it parts like a curtain around the face
    bad = (P[:, :, 1] < .60).any(1) & (cut is not None); P = P[~bad]; R = tuple(x[~bad] for x in R); m = len(P)
    c.add(P, R, w * r.uniform(.7, 1.3, m), [0, 1, 2, 3, 4], .22, seed, taper=.45 if cut is None else .1)
    k = r.choice(m, m // 8, replace=False); Rk = (R[0][k], R[1][k], R[2][k]); c.add(P[k] + r.normal(0, .0035, (len(k), 1, 3)), Rk, .009, [5, 6], .6, seed + 1, keep=(1, .3, 0, 0)); return fine_edge(c, g, L=.03, seed=54, flow=lambda p, nn, s: np.stack([np.sign(p[:, 0]) * 1., -.2 + 0 * p[:, 0], -.8 + 0 * p[:, 0]], 1))
def long(g=0.): return hang(g, .36, seed=10)
def long_m(g=1.): return hang(g, .33, seed=11, wave=(.006, 2.2), back=.3, thick=.013)
def bob(g=0.): return hang(g, .27, cut=.652, seed=12, fringe=1., wave=(.0015, 1.), thick=.017)
def bob2(g=0.): return hang(g, .27, cut=.640, seed=13, part=.028, wave=(.004, 1.3), thick=.018)
def undercut(g=0.):
    c = cropped(g, .012, .007, 3600, (0, 0, .5), (.6, .45), .08, .0070, 14, clump=0, thick=(.0008, .0008), seg=2, cells=(5, 6, 6)); R = roots(g, lambda p: soft(hairline(p), 0, .006) * soft(top(p), .25, .6), 1100, 15); r = np.random.RandomState(15); m = len(R[2])
    fl = lambda p, nn, s: np.stack([np.full(m, 1.), np.full(m, -.25), .15 - .9 * soft(p[:, 2], .09, .12)], 1) + .25 * field(p, 3); P = grow(g, R, .19 * r.uniform(.7, 1.1, m), fl, .55 + .3 * r.rand(m), 11, .75, 1, .55, .003, r.rand(m) * .022, .05, 15, wave=(.004, 1.4), clump=7); c.add(P, R, .0095 * r.uniform(.7, 1.3, m), [0, 1, 2, 3, 4], .25, 15); return fine_edge(c, g, L=.02, seed=55)

def gathered(g, anchor, seed, n=1500, thick=.007, tight=.95):
    """Hair pulled back to one point."""
    A = np.array(anchor); B = kit.ref(g); A = A + (B[skull(g)[2]].max(0)[1] - .857) * np.array([0, 1., 0]) * 0; c = Cards(g); R = roots(g, scalp(), n, seed); r = np.random.RandomState(seed); m = len(R[2]); p0 = (B[R[0]] * R[1][..., None]).sum(1); L = np.linalg.norm(p0 - A, axis=1) * 1.22
    P = grow(g, R, L, lambda p, nn, s: (A - p) * 30, r.uniform(.05, .22, m), 10, .0, .5, tight * 2, .0018, r.rand(m) * thick, .012, seed, stop=lambda p: (np.linalg.norm(p - A, axis=1) < .013).astype(float)); s = (np.linspace(0, 1, 11) ** 3)[None, :, None]; P = P * (1 - s) + (A + (P[:, -1:] - A) * .45) * s
    c.add(P, R, .0085 * r.uniform(.7, 1.3, m), [0, 1, 2, 3], .12, seed, taper=.45); fine_edge(c, g, L=.028, seed=56 + seed, flow=lambda p, nn, s: (A - p) * 20 + field(p, 2) * .5, n=520); return c, A, near(g, A)
def near(g, A): B, N, u, tr, tri = skull(g); c = B[tri].mean(1); k = np.linalg.norm(c - A, axis=1).argmin(); return tri[k]
def tied(c, t, n): return (np.repeat(t[None], n, 0), np.full((n, 3), 1 / 3), None)
def tail(c, g, A, t, L, seed, n=260, out=(0, .25, -1.), wave=(.006, 1.5), spread=.013, seg=11, r0=.011):
    r = np.random.RandomState(seed); R = tied(c, t, n); a = r.rand(n) * 6.28; q = np.sqrt(r.rand(n)) * r0; o = unit(np.array(out)); x = unit(np.cross(o, [1, 0, 0])); y = np.cross(o, x); P = np.zeros((n, seg + 1, 3)); p = A + (x[None] * np.cos(a)[:, None] + y[None] * np.sin(a)[:, None]) * q[:, None]; P[:, 0] = p; d = unit(o[None] + (p - A) * 18 + r.randn(n, 3) * .08); st = L * r.uniform(.75, 1.05, n)[:, None] / seg; B, N, u, tr, _ = skull(g); lay = r.rand(n) * spread
    for i in range(1, seg + 1): p = p + d * st; _, k = tr.query(p); k = u[k]; h = ((p - B[k]) * N[k]).sum(1); p = p + N[k] * np.maximum(.004 + lay - h, 0)[:, None]; P[:, i] = p; d = unit(d + down * .55 + r.randn(n, 3) * .03)
    a = np.linspace(0, 1, seg + 1)[None, :, None]; P = P + wave[0] * np.sin(a * wave[1] * 6.28 + r.rand(n)[:, None, None]) * a * np.array([1, 0, .3]); c.add(P, R, .010, [0, 1, 2, 3, 4], .5, seed, out=lambda Q: unit(Q - Q.mean(0, keepdims=True) + 1e-6)); return P
def ponytail(g=1.): c, A, t = gathered(g, (0, .775, -.052), 16); tail(c, g, A, t, .20, 17); return c
def bun(g=0.):
    c, A, t = gathered(g, (0, .838, -.046), 18); r = np.random.RandomState(18); n = 230; R = tied(c, t, n); o = unit(np.array([0, .75, -.8])); cen = A + o * .021; ax = unit(o[None] * .9 + r.randn(n, 3) * .55); x = unit(np.cross(ax, r.randn(n, 3))); y = np.cross(ax, x); a = np.linspace(0, 1, 10)[None] * r.uniform(2.2, 4.2, (n, 1)); rad = .029 * r.uniform(.72, 1.05, (n, 1, 1)) * np.array([1, .86, .95])
    P = cen + (x[:, None] * np.cos(a)[..., None] + y[:, None] * np.sin(a)[..., None]) * rad + r.normal(0, .0012, (n, 1, 3)); c.add(P, R, .010, [0, 1, 2, 3, 4], .2, 19, out=lambda Q: unit(Q - cen), hang=False); c.add(P[:40] * 1.0 + r.normal(0, .004, (40, 1, 3)), tied(c, t, 40), .008, [6], .8, 20, out=lambda Q: unit(Q - cen), keep=(1, 0, 0, 0), hang=False); return c
def braid(g=0.):
    c, A, t = gathered(g, (0, .715, -.040), 21); r = np.random.RandomState(21); B, N, u, tr, _ = skull(g); n, seg = 46, 34; s = np.linspace(0, 1, seg + 1); mid = np.zeros((seg + 1, 3)); p = A + [0, 0, -.010]; d = unit(np.array([0, -.8, -.6]))
    for i in range(seg + 1): mid[i] = p; p = p + d * .30 / seg; _, k = tr.query(p); k = u[k]; h = (p - B[k]) @ N[k]; p = p + N[k] * max(.016 - h, 0); d = unit(d + down * .35)
    f = unit(np.gradient(mid, axis=0)); bk = unit(np.cross(f, [1, 0, 0])); bk *= np.sign(-(bk[:, 2:3]) + 1e-9)
    for j in range(3):
        ph = s * 5.2 * 6.283 + j * 2.0944; a = r.rand(n) * 6.28; q = np.sqrt(r.rand(n)) * .0085; fat = 1 - .45 * s ** 2; cx = np.sin(ph) * .0105 * fat; cz = np.sin(2 * ph) * .0052 * fat
        P = mid[None] + (cx[None, :] + (np.cos(a) * q)[:, None] * fat)[..., None] * np.array([1., 0, 0]) + ((cz[None, :] + (np.sin(a) * q)[:, None] * fat)[..., None] * bk[None]); c.add(P, tied(c, t, n), .0072, [0, 1, 2, 3], .3, 22 + j, taper=.2, out=lambda Q: unit(Q - (Q.mean(0, keepdims=True) - bk[0] * .004)))
    tail(c, g, mid[-1], t, .05, 26, 70, (0, -1, -.1), (.002, 1), .006, 5, .005); return c
def locs(g=1.):
    c = Cards(g); R = roots(g, scalp(), 210, 27, sep=.75); a = R[2]; r = np.random.RandomState(27); m = len(a); fl = lambda p, nn, s: np.stack([np.sign(p[:, 0]) * .75, 0 * p[:, 0] - .1, 0 * p[:, 0] - .95], 1) * top(p)[:, None] + (1 - top(p))[:, None] * (down + [0, 0, -.55]) + np.stack([np.sign(p[:, 0]) * 1.2, 0 * p[:, 0], -2.2 + 0 * p[:, 0]], 1) * soft(p[:, 2], .055, .085)[:, None]
    P = grow(g, R, .175 * r.uniform(.75, 1.1, m), fl, .45 + .2 * r.rand(m), 14, .8, 1., .7, .0048, r.rand(m) * .022, .04, 27, wave=(.0025, 1.7)); ok = ~((P[:, :, 2] > .10) & (np.abs(P[:, :, 0]) < .06) & (P[:, :, 1] < .795)).any(1); P = P[ok]; R = tuple(x[ok] for x in R); m = len(P); c.tubes(P, R, .0043 * r.uniform(.8, 1.2, m), 7, 6, 27); q = cropped(g, .006, .005, 2600, (0, 0, .5), (.5, .5), .2, .007, 28, clump=0, thick=(.001, .001), seg=2, cells=(5, 6))
    for l in range(4): c.lod[l] += q.lod[l]
    return c

def whiskers(g, dens, L, n, seed, flow, lift=.45, w=.0045, seg=4, thick=.004, cells=(1, 2, 3, 4, 5), clump=4, rough=.12, grav=.15):
    c = Cards(g); R = roots(g, dens, n, seed); r = np.random.RandomState(seed); a = R[2]; m = len(a); P = grow(g, R, L(a) * r.uniform(.7, 1.15, m), flow, lift * r.uniform(.6, 1.3, m), seg, grav, 1.1, .4, .0006, r.rand(m) * thick, rough, seed, clump=clump); c.add(P, R, w * r.uniform(.7, 1.3, m), list(cells), .5, seed, hang=False, out=np.array([0, .70, .06])); return c
def lipz(p): return (np.abs(p[:, 0]) < .036) & (p[:, 1] > .684) & (p[:, 2] > .118)
def bflow(p, nn, s): u = lipz(p)[:, None]; sx = np.sign(p[:, :1] + 1e-5); return np.where(u, np.concatenate([sx * np.minimum(np.abs(p[:, :1]) / .010, 1), 0 * sx - .75, 0 * sx + .1], 1), np.concatenate([sx * -.10, 0 * sx - 1, 0 * sx + .12], 1))
chin = lambda p: soft(-np.abs(p[:, 0]), -.031, -.022) * soft(p[:, 2], .095, .110)
def b_short(g=1.): return whiskers(g, beardzone, lambda a: .0085 + 0 * a[:, 0], 4600, 30, bflow, .40, .0070, 2, .0012, clump=0, cells=(4, 5, 5, 6))
def b_full(g=1.): return whiskers(g, beardzone, lambda a: np.where(lipz(a), .017, .022 + .022 * soft(-a[:, 1], -.685, -.645) * soft(a[:, 2], .07, .12)), 3800, 31, bflow, .45, .0070, 5, .010, clump=6, grav=.35, cells=(2, 3, 4, 4, 5))
def b_goatee(g=1.): return whiskers(g, lambda p: beardzone(p) * np.maximum(chin(p), lipz(p)), lambda a: np.where(lipz(a), .012, .021), 1500, 32, bflow, .40, .0062, 4, .005, grav=.35, cells=(3, 4, 4, 5))
def b_moustache(g=1.): return whiskers(g, lambda p: beardzone(p) * lipz(p), lambda a: .0165 + 0 * a[:, 0], 950, 33, bflow, .35, .0060, 5, .004, clump=5, cells=(3, 4, 4, 5))
def browline(ax): return np.interp(ax, [.008, .016, .028, .040, .050, .058], [.7605, .7625, .7655, .7670, .7630, .7560])
def brow(g, thick, n, seed, L):
    def dens(p): ax = np.abs(p[:, 0]); h = np.interp(ax, [.008, .012, .028, .045, .058], [.0030, .0046, .0050, .0036, .0010]) * thick; return soft(-(np.abs(p[:, 1] - browline(ax)) / h), -1.15, -.5) * (p[:, 2] > .09) * soft(ax, .0075, .012) * (ax < .059)
    def fl(p, nn, s): ax = np.abs(p[:, 0]); sx = np.sign(p[:, 0]); k = soft(ax, .010, .030); below = np.clip((browline(ax) - p[:, 1]) / .004, -1, 1); return np.stack([sx * (.35 + .65 * k), .95 * (1 - k) + .45 * below * k - .28 * soft(ax, .042, .055), 0 * ax], 1)
    return whiskers(g, dens, lambda a: L * np.interp(np.abs(a[:, 0]), [.008, .02, .05, .058], [.7, 1, .95, .7]), n, seed, fl, .16, .0031, 3, .0010, (4, 5, 6), 0, .07, 0)
def brow_m(g=1.): return brow(g, 1.12, 620, 40, .0105)
def brow_f(g=0.): return brow(g, .80, 520, 41, .0090)
STYLES = dict(buzz=buzz, fade=fade, short=short, short_f=short_f, grey_short=grey_short, messy=messy, curly=curly, long=long, long_m=long_m, bob=bob, bob2=bob2, undercut=undercut, ponytail=ponytail, bun=bun, braid=braid, locs=locs, b_short=b_short, b_full=b_full, b_goatee=b_goatee, b_moustache=b_moustache, brow_m=brow_m, brow_f=brow_f)

def into(path):
    for n, f in STYLES.items(): c = f(.5); kit.strips(path, ('h_' if n[1] != '_' and n[:4] != 'brow' else '') + n, c.done(), c.g, face=n[:2] == 'b_' or n[:4] == 'brow')

if __name__ == '__main__':
    for n in sys.argv[1:] or STYLES:
        c = STYLES[n](.5); d = c.done(); np.savez(kit.TMP + f'hair_{n}.npz', V=d['V'], N=d['N'], T=d['T'], uv=d['uv'], col=d['col'], g=c.g, **{f'tri{i}': t for i, t in enumerate(d['tris'])}); print(n, len(d['V']), [len(t) for t in d['tris']], flush=True)
