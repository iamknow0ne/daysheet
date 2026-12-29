"""Curls made here: every lock is a flat ribbon wound around the line it falls along, like a paper ribbon drawn over a blade. Painted locks are closed in the middle and frayed at the edges."""
import numpy as np, kit
from hair import Cards, roots, scalp, grow, top, round_, down, unit, soft
from scipy import ndimage as nd

def locks(n=1024, cols=8, seed=3):
    """r: light and dark of the strands, g: open air, a: closed in the middle, frayed towards the edges and the tip. Root at the bottom, tip at the top."""
    r = np.random.RandomState(seed); R = np.full((n, n), .45, np.float32); A = np.zeros((n, n), np.float32); w = n // cols; v = 1 - (np.arange(n) + .5) / n; x = (np.arange(w) + .5) / w * 2 - 1
    for c in range(cols):
        col, al = np.full((n, w), .42, np.float32), np.zeros((n, w), np.float32); al[np.abs(x)[None] < (.66 * (1 - soft(v, .80, .97)))[:, None]] = 1
        for i in r.permutation(46):
            m = -.86 + 1.72 * i / 45 + r.normal(0, .02); tip = r.uniform(.84, 1.0) - .10 * abs(m); gather = 1 - .55 * soft(v, .55, 1.02); path = m * gather + .035 * np.sin(v * r.uniform(5, 11) + r.rand() * 6.28); wd = r.uniform(.022, .050) * (1 - .6 * soft(v, tip - .25, tip)); d = np.abs(x[None] - path[:, None]) / wd[:, None]; on = np.clip(1.5 - d, 0, 1) * (v < tip)[:, None]; tone = np.clip(r.normal(.50, .17), .12, .92)
            col = col * (1 - on) + on * tone * (1.12 - .3 * d ** 2).clip(.5, 1.2); al = np.maximum(al, on)
        R[:, c * w:(c + 1) * w] = col; A[:, c * w:(c + 1) * w] = al
    A[:, ::w] = 0; A[:, w - 1::w] = 0; i = nd.distance_transform_edt(A < .3, return_distances=False, return_indices=True); R = R[i[0], i[1]]; return np.stack([np.clip(R, .02, .98), np.full_like(R, .92), np.zeros_like(R), A], -1)

def ringlets(g, L=(.125, .095), n=330, radius=.0105, pitch=.030, seed=8, lift=(.75, .55), grav=.55, thick=.024, width=.0165):
    """L: length on top and at the sides, radius: of the curl, pitch: how far one turn falls."""
    c = Cards(g); R = roots(g, scalp(), n, seed, sep=.8); a = R[2]; r = np.random.RandomState(seed); t = top(a); m = len(a); Ln = (L[0] * t + L[1] * (1 - t)) * r.uniform(.72, 1.15, m); lay = r.rand(m) ** .8 * thick; seg = 14
    fl = lambda p, nn, s: nn * .35 + round_(p) * .55 + (1 - top(p))[:, None] * (down * .8 + [0, 0, -.15]) + np.stack([np.sign(p[:, 0]) * .35, 0 * p[:, 0], 0 * p[:, 0]], 1) * soft(p[:, 2], .06, .11)[:, None]
    P = grow(g, R, Ln, fl, lift[1] * (1 - t) + lift[0] * t + r.normal(0, .08, m), seg, grav, .9, .55, .003, lay, .05, seed); s0 = np.linspace(0, 1, seg + 1); hand = np.where(r.rand(m) < .5, 1., -1.); ph = r.rand(m) * 6.283; rad = radius * r.uniform(.65, 1.25, m); turns = Ln / (pitch * r.uniform(.85, 1.25, m)); idr = r.rand(m); cell = r.randint(0, 8, m); order = r.permutation(m)
    for l, (keep, per, wide) in enumerate(((1, 7, 1), (.72, 5.5, 1.25), (.42, 4, 1.7), (.24, 3, 2.3))):
        i = np.sort(order[:max(int(m * keep), 1)]); k = int(np.ceil(np.median(turns) * per)) + 1; s = np.linspace(0, 1, k); Q = np.stack([np.stack([np.interp(s, s0, P[j, :, q]) for q in range(3)], 1) for j in i]); ax = unit(np.gradient(Q, axis=1)); u = unit(np.cross(ax, np.array([.31, .12, .94]))); v = np.cross(ax, u); an = (hand[i] * turns[i] * 6.283)[:, None] * s[None] + ph[i][:, None]; grow_ = np.minimum(s * 3.2, 1) * (1 - .30 * s ** 2); o = u * np.cos(an)[..., None] + v * np.sin(an)[..., None]
        mid = Q + o * (rad[i][:, None] * grow_[None])[..., None]; tan = unit(np.gradient(mid, axis=1)); side = unit(ax - tan * (ax * tan).sum(-1, keepdims=True)); w = (width * wide * .5 * (.8 + .4 * idr[i]))[:, None] * (1 - .35 * s[None] ** 2); V = np.stack([mid - side * w[..., None], mid + side * w[..., None]], 2); sh = V.shape[:3]; C = np.array([0, .765, .045]); far = unit(mid - C); N = unit(o * .55 + far * .75)
        uv = np.stack([np.broadcast_to(((cell[i][:, None] + np.array([.02, .98])) / 8)[:, None], sh), np.broadcast_to(s[None, :, None] * .985 + .004, sh)], -1); inner = np.clip(.62 + .45 * (o * far).sum(-1), .3, 1)[:, :, None]; col = np.stack([np.broadcast_to(.2 + .8 * s[None, :, None], sh), np.broadcast_to(idr[i][:, None, None], sh), np.broadcast_to(inner, sh), np.zeros(sh)], -1)
        c.lod[l].append(dict(V=V, N=np.repeat(N[:, :, None], 2, 2), T=np.repeat(tan[:, :, None], 2, 2), uv=uv, col=col, tri=R[0][i], b=R[1][i], hang=True))
    shade = [q['col'].reshape(-1, 4)[:, 2] for l in c.lod for q in l]; d = c.done(); d['col'][:, 2] = np.maximum(d['col'][:, 2] * .35 + .65, .1) * np.concatenate(shade); return d
