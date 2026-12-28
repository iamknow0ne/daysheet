"""Clothes for the game. Ready garments from the MakeHuman community (CC0, a few CC BY: docs/CREDITS.md) smoothed once, stripped of prints, and small things modelled here.
wear.into(path) writes one file per piece to Resources/Cast/parts; `wear.py sheets` paints wear_n_XX.png (relief, shade, cover of each garment) and weave_XX.png (close-up cloth)."""
import os, sys, glob, json, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mh, kit
from paint import soft, blur, save, slope
from PIL import Image
from scipy import ndimage as nd, sparse as sp
from scipy.spatial import cKDTree
W = kit.HERE + '/../dl/Cast/w/'; FAB = kit.HERE + '/../dl/Cast/fabric/'; CLOTH, SOLID = kit.CLOTH, kit.SOLID
JERSEY, DENIM, RIPSTOP, RIB, FLEECE, LEATHER, NYLON, WEB = range(8)
WEAVES = [('cotton_jersey', 1.), ('denim_fabric_03', 1.), ('rough_linen', .7), ('knitted_fleece', 1.), ('knitted_fleece', .6), ('brown_leather', 1.), ('stretch_poplin', .6), ('hessian_380', 1.)]
# piece: source garment, which connected bits (by height of their middle, from floor 0 to crown 1), weave, repeats per metre, grow, colour slots
T = {}
def item(name, src, weave, dens=6., grow=.0, lo=-1, hi=9, kind=CLOTH, smooth=True, slot=0, g=1., cut=9.): T[name] = dict(cut=cut, src=src, weave=weave, dens=dens, grow=grow, lo=lo, hi=hi, kind=kind, smooth=smooth, slot=slot, g=g)
item('tee', 'male_casualsuit06', JERSEY, lo=.60, grow=.004); item('longsleeve', 'male_casualsuit02', JERSEY, lo=.55, grow=.003); item('polo', 'namuhekam_male_polo_shirt', JERSEY, grow=.003); item('shirt', 'male_casualsuit01', NYLON, lo=.625, grow=.003); item('jeans', 'male_casualsuit01', DENIM, hi=.625)
item('jeans2', 'male_casualsuit06', DENIM, hi=.60); item('cargo', 'cortu_cargo_pants', RIPSTOP, grow=.002); item('sweater', 'toigo_fisherman_sweater', RIB, grow=.004); item('gloves', 'toigo_gloves_short', LEATHER, 9, grow=.001); item('shoes', 'shoes01', LEATHER, 9, kind=SOLID); item('glasses', 'frankyaye_glasses_library_male', 0, kind=SOLID, smooth=False)
item('leggings', 'female_sportsuit01', NYLON, hi=.62, g=0.); item('tee_f', 'joepal_crude_t-shirt_female', JERSEY, grow=.005, g=0.); item('newsboy', 'jujube_newsboy_cap', FLEECE)
item('hoodie', 'elvs_hooded_sweat_jacket1', FLEECE, grow=.006); item('tank', 'elvs_male_tankshirt1', JERSEY, grow=.003); item('tank_f', 'elvs_ladies_tank1', JERSEY, grow=.003, g=0.); item('shorts', 'elvs_male_trouser_short_1', RIPSTOP, grow=.002); item('trousers', 'mindfront_male_trousers_1', NYLON, grow=.001); item('skate', 'culturalibre_sneakers', RIPSTOP, 10, kind=SOLID); item('boots', 'mindfront_shoes_biker_boots_male', LEATHER, 9, kind=SOLID, cut=.080); item('beanie', 'mindfront_knitted_hat_01', RIB, grow=.012); item('cap', 'mindfront_patrol_cap', RIPSTOP, grow=.007); item('jeans_f', 'punkduck_female_tight_jeans', DENIM, g=0.)
def path(n): p = glob.glob(W + '**/' + n + '/*.mhclo', recursive=True); return p[0] if p else None
SOURCES = sorted({t['src'] for t in T.values()})

def bits(F, n):
    p = np.arange(n)
    def f(a):
        while p[a] != a: p[a] = p[p[a]]; a = p[a]
        return a
    for q in F:
        for a in q[1:]: p[f(a)] = f(q[0])
    return np.array([f(i) for i in range(n)])

def ready(name, t, out):
    f = path(t['src'])
    if not f: print('not here:', name, t['src']); return
    g = mh.Garment(f); B = kit.ref(t['g']); V = g.fit(B); lo, hi = B[:13380, 1].min(), B[:13380, 1].max(); c = bits(g.FT, len(g.T)); hs = np.array([V[q][:, 1].mean() for q in g.F]); ci = np.array([c[q[0]] for q in g.FT]); mid = {k: (hs[ci == k].mean() - lo) / (hi - lo) for k in np.unique(ci)}; keep = [i for i in range(len(g.F)) if t['lo'] <= mid[ci[i]] <= t['hi'] and (hs[i] - lo) / (hi - lo) < t['cut']]; F = [list(dict.fromkeys(g.F[i])) for i in keep]; FT = [g.FT[i][:len(dict.fromkeys(g.F[i]))] for i in keep]
    S = kit.garment_rows(g); off = kit.garment_off(g, B); uv = g.T; V = S @ B + off; off = off + mh.normals(V, F) * t['grow']
    if t['smooth'] and len(F) < 5200: M, F, FT, U = kit.smooth(F, FT, len(V), len(uv)); S = M @ S; off = M @ off; uv = U @ uv
    V = S @ B + off; N = mh.normals(V, F); u = np.unique([v for q in F for v in q]); rim = np.array(sorted(rims(F)), int); d = cKDTree(V[rim]).query(V)[0] if len(rim) else np.full(len(V), 9.)
    a3 = sum(np.linalg.norm(np.cross(V[q[1]] - V[q[0]], V[q[2]] - V[q[0]])) for q in F); cr = lambda a, b: a[0] * b[1] - a[1] * b[0]; a2 = sum(abs(cr(uv[w[1]] - uv[w[0]], uv[w[2]] - uv[w[0]])) for w in FT); sc = np.sqrt(a3 / max(a2, 1e-9)); vi, ti, tri = kit.split(F, FT); sl = SOURCES.index(t['src']); k = kit.Kit(); p = 'p/' + name + '/'
    b = cKDTree(kit.mh.base()[0] * 0 + B).query(V[u])[0]; bd = np.load(kit.TMP + 'body.npz'); ao = np.ones(len(V)); ao[u] = kit.occlusion(V[u], N[u], (np.concatenate([V, B + 0]), np.concatenate([mh.tris(F), mh.tris([q for q, z in zip(mh.base()[2], mh.base()[4]) if z == 'body']) + len(V)])), .20, 24)
    kit.part(k, name, t['kind'], S, F, FT, uv, off, face=False, ao=ao, g=t['g'], col=np.stack([soft(-d[vi], -.016, -.011) * soft(d[vi], .006, .010), 0 * vi, soft(-d[vi], -.012, -.002), 0 * vi + 1.], 1)); k.put(p + 'slot', np.tile([sl, t['weave'], t['dens'] * sc, t['slot']], (len(vi), 1)), 'f4')
    if t['kind'] == CLOTH or 'shoe' in name or name in ('skate', 'boots'):   # skin that nobody can see is left out, but not next to the rims
        r0 = V[rim] if len(rim) else V; h = [v for v in g.dele if v < 13380]; dd = cKDTree(r0).query(B[h])[0] if h else []; near = cKDTree(V[u]).query(B[h])[0] if h else []; foot = t['kind'] == SOLID
        if not foot: h, dd, near = covered(V, F, B, r0)
        h = [v for v, x, y in zip(h, dd, near) if (x > .026 or foot) and y < .09]; h = sorted(set(h) | (set(np.flatnonzero(B[:13380, 1] < lo + .062).tolist()) if foot else set())); k.put(p + 'hide', h, 'i4')
    k.save(out + name + '.bytes')
def covered(V, F, B, rim):
    """Skin that looks straight at the inside of this cloth, and is not next to one of its edges."""
    import trimesh; bf = [f for f, q in zip(kit.mh.base()[2], kit.mh.base()[4]) if q == 'body']; N = mh.normals(B, bf)[:13380]; m = trimesh.Trimesh(V, mh.tris(F), process=False); loc, ri, _ = m.ray.intersects_location(B[:13380] - N * .004, N, multiple_hits=False); d = np.full(13380, 9.); d[ri] = np.linalg.norm(loc - B[ri], axis=1); h = np.flatnonzero(d < .11); return h.tolist(), cKDTree(rim).query(B[h])[0], np.zeros(len(h))
def rims(F):
    c = {}
    for f in F:
        for a, b in zip(f, f[1:] + f[:1]): e = (min(a, b), max(a, b)); c[e] = c.get(e, 0) + 1
    return {v for e, n in c.items() if n == 1 for v in e}

# ---------- things modelled here: they hang on the clothes, so they sit a little off the skin ----------
def solid(name, layers, out, g=.5, bone=None, kind=SOLID, lift=.0):
    """layers: (V, F, slot[, weave, repeats])."""
    from cloth import quadded; B = kit.ref(g); V = np.concatenate([l[0] for l in layers]); o = 0; F = []; sl = []
    for l in layers: F += [[int(v) + o for v in f] for f in quadded(l[1])]; o += len(l[0]); sl.append(np.tile([-1, l[3] if len(l) > 3 else 0, l[4] if len(l) > 4 else 1, l[2]], (len(l[0]), 1)))
    sl = np.concatenate(sl); t = cKDTree(B[:13380]); d, i = t.query(V, k=4); w = 1 / (d + .01); w /= w.sum(1, keepdims=True); S = sp.csr_matrix((w.ravel(), (np.repeat(np.arange(len(V)), 4), i.ravel())), (len(V), len(B))); W_ = None
    if bone: W_ = np.zeros((len(V), len(mh.NAMES))); W_[:, mh.IDX[bone]] = 1; c = V.mean(0); _, j = t.query(c, k=4); S = sp.csr_matrix((np.full(len(V) * 4, .25), (np.repeat(np.arange(len(V)), 4), np.tile(j, len(V)))), (len(V), len(B)))   # rigid things keep their shape
    N = mh.normals(V, F); uv = np.stack([V[:, 0] + V[:, 2] * .7, V[:, 1] + V[:, 2] * .3], 1); k = kit.Kit(); kit.part(k, name, kind, S, F, F, uv, V - S @ B, face=False, W=W_, ao=np.ones(len(V)), g=g, col=None); vi = k.a[f'p/{name}/vi']; k.put(f'p/{name}/slot', sl[vi], 'f4'); k.put(f'p/{name}/col', np.tile([0, 0, 40, 255], (len(vi), 1)), 'u1'); k.save(out + name + '.bytes')
def box(c, s, R=None, r=.15):
    """A box with softened edges. c middle, s size."""
    x = np.array([-1, -1 + r, 1 - r, 1.]); V, F = [], []; s = np.array(s) / 2
    for ax in range(3):
        for sg in (-1, 1):
            b = len(V); u, v = [a for a in range(3) if a != ax]
            for i in x:
                for j in x: p = np.zeros(3); m = max(abs(i), abs(j)) > .999; p[ax] = sg * (1 - (r * .6 if m else 0)); p[u] = i; p[v] = j; V.append(p * s)
            for i in range(3):
                for j in range(3): q = [b + i * 4 + j, b + i * 4 + j + 1, b + (i + 1) * 4 + j + 1, b + (i + 1) * 4 + j]; F.append(q if (sg > 0) == (ax != 1) else q[::-1])
    V = np.array(V); V = V if R is None else V @ np.array(R).T; return V + c, F
def own(out):
    from cloth import tube, grid, body, onskin as skin0, unit
    b = body(.5); B, P, I = b['B'], b['P'], mh.IDX; hip = P[I['hips']]; nk = P[I['neck']]; fr = lambda x, y, z=.0: skin0(.5, np.array([[x, y, .25]]), .0)[0] + [0, 0, z]
    trunk = np.flatnonzero((b['aw'][:13380] < .25)); tt = cKDTree(B[trunk])
    def onskin(g, pts, gap=.004): d, i = tt.query(pts); return B[trunk][i] + b['N'][trunk][i] * gap   # the trunk only, never the hands
    def necklace(low, half, off, n=40):   # a strap round the neck, meeting on the chest
        a = np.linspace(0, 2 * np.pi, n, endpoint=False); q = []
        for t in a: back = (1 + np.cos(t)) / 2; x = np.sin(t) * (.062 + .012 * np.sin(back * np.pi)); y = low + (nk[1] + .030 - low) * soft(back, 0, 1) ** .9; q.append([x if back > .15 else x * back / .15 * 1., y, .20 if back < .62 else -.12 if back > .86 else nk[2] + .02])
        p = np.array(q); s = onskin(.5, p, off); return s
    s = necklace(fr(0, hip[1] + .30)[1], .06, .036); V, F = tube(s, .0052, 6, True, .35); at = s[len(s) // 2] + [0, -.052, .004]; c, cf = box(at, (.062, .092, .0022), None, .06); cl, clf = box(at + [0, .053, 0], (.012, .018, .006)); solid('laminate', [(V, F, 0, WEB, 60), (c, cf, 1), (cl, clf, 2)], out)
    def belt(x, z, y=.075): p = onskin(.5, np.array([[x, hip[1] + y, z]]), .034)[0]; return p
    q = belt(-.30, .02); R = [[.2, 0, 1], [0, 1, 0], [-1, 0, .2]]; r, rf = box(q, (.052, .105, .032), R); a, af = tube([q + [0, .05, .008], q + [0, .15, .010]], .0052, 7); kn, kf = tube([q + [0, .05, -.010], q + [0, .066, -.010]], .007, 8); w = [q + [.0, .045, .01], q + [.03, .16, .03], q + [.06, .28, .03], onskin(.5, np.array([[-.10, nk[1] - .06, .2]]), .034)[0]]; w = np.array([np.array(w)[int(i)] * (1 - i % 1) + np.array(w)[min(int(i) + 1, 3)] * (i % 1) for i in np.linspace(0, 2.999, 22)]); w = onskin(.5, w, .034); cv, cf_ = tube(w, .0022, 5); sp_, spf = box(w[-1] + [0, -.012, .006], (.030, .042, .016)); solid('radio', [(r, rf, 0), (a, af, 0), (kn, kf, 2), (cv, cf_, 0), (sp_, spf, 0)], out)
    q = belt(.30, .05); t1, f1 = tube([q + [0, .03, 0], q + [0, .02, 0], q + [0, -.06, 0], q + [0, -.075, 0]], [.014, .013, .011, .011], 10); p1, pf = box(q + [0, -.012, 0], (.034, .07, .032)); solid('torch', [(t1, f1, 0), (p1, pf, 1)], out)
    q = belt(.27, .11); L = []; a = np.arange(14) / 14 * 6.283; V, F = tube(q + np.stack([.016 * np.cos(a), .018 * np.sin(a) - .01, 0 * a], 1), .0018, 5, True); L.append((V, F, 2)); 
    for i, x in enumerate((-.012, -.003, .007, .014)): V, F = box(q + [x, -.055 - .004 * (i % 2), .002 * i], (.011, .050, .0022)); L.append((V, F, 2))
    solid('keys', L, out)
    e = P[I['head']]; ear = np.array([-.078, .724, .040]); w = [ear + [.004, -.005, .010], ear + [-.004, .022, -.006], ear + [.004, .010, -.026], [-.062, .66, -.012], [-.052, nk[1] + .00, -.045], [-.05, nk[1] - .05, -.075]]; w = np.array([np.array(w)[int(i)] * (1 - i % 1) + np.array(w)[min(int(i) + 1, 5)] * (i % 1) for i in np.linspace(0, 4.999, 120)]); co = np.arange(120) * .95; m = soft(np.linspace(0, 1, 120), .35, .5)[:, None]; w = w + np.stack([np.cos(co) * .0032, 0 * co, np.sin(co) * .0032], 1) * m; V, F = tube(w, .0016, 5); solid('earpiece', [(V, F, 1)], out)
    s = necklace(fr(0, hip[1] + .19)[1], .07, .034); V, F = tube(s, .0085, 6, True, .25); at = s[len(s) // 2] + [0, -.03, .042]; L = [(V, F, 0, WEB, 60)]; V, F = box(at, (.136, .092, .062)); L.append((V, F, 1)); V, F = box(at + [0, .056, .0], (.054, .030, .045)); L.append((V, F, 1)); V, F = tube([at + [0, 0, .03], at + [0, 0, .055], at + [0, 0, .11], at + [0, 0, .118]], [.036, .038, .038, .035], 20); L.append((V, F, 1)); V, F = tube([at + [0, 0, .117], at + [0, 0, .119]], [.030, .030], 20); L.append((V, F, 2)); solid('camera', L, out)
    # the headscarf: a tight wrap over the skull, a roll at the front, a knot behind
    from paint import hairline
    H = b['B'][:13380]; def_ = hairline(H); from hair import ears; E_ = ears(); f = [q for q in b['F'] if all(v < 13380 and def_[v] > -.012 and H[v, 1] > .70 and E_[v] < .35 for v in q)]; from cloth import Sheet, hem, orient
    s = Sheet(b['B'] + b['N'] * .013, f, y=b['B'][:, 1]); s.compact(); s.smooth(); N = s.normals(); th = np.arctan2(s.V[:, 0], s.V[:, 2] - .04); s.V = s.V + N * (.0035 * np.sin(s.V[:, 1] * 190 + np.sin(th * 2) * 3.0) + .003 * np.sin(s.V[:, 1] * 80 + th * 3))[:, None]; hem(s, .02, .004); L = [(s.V, s.F, 0, JERSEY, 8)]
    a = np.arange(48) / 48 * 6.283; ring = np.stack([np.sin(a) * .1, np.interp(np.abs((a + np.pi) % 6.283 - np.pi), [0, .6, 1.25, 1.75, 2.2, 3.15], [.822, .818, .792, .772, .735, .715]), .045 + np.cos(a) * .12], 1); ring = onskin(.5, ring, .018); V, F = tube(ring, .0125 + .002 * np.sin(a * 7), 9, True, .75); L.append((V, F, 0, JERSEY, 8)); kn = ring[24] + [0, .0, -.012]; V, F = tube([kn + [-.028, .010, 0], kn + [-.012, .004, -.008], kn + [.012, -.004, -.008], kn + [.028, -.012, 0]], [.006, .017, .017, .006], 10); L.append((V, F, 0, JERSEY, 8)); solid('scarf', L, out, kind=CLOTH)
    # the kitchen apron: a bib, a skirt, strings
    def ap(u, v): y = hip[1] + .30 - v * .72; w = np.interp(v, [0, .30, .42, 1], [.11, .14, .22, .25]); x = (u * 2 - 1) * w; p = np.stack([x, y, 0 * x + .26], 1); q = onskin(.5, p, .054); q[:, 0] = x; low = v > .52; z0 = q[~low][:, 2].max() if (~low).any() else .1; k = soft(v, .45, .62); q[:, 1] = y; q[:, 2] = q[:, 2] * (1 - k) + (.200 - np.abs(x) ** 2 * 1.9 + .006 * np.sin(x * 60) * k) * k; return q
    V, F = grid(ap, 25, 41); s = Sheet(V, F); s = orient(s, np.array([0, .1, -.1])); hem(s, .016, .003); L = [(s.V, s.F, 0, RIPSTOP, 7)]; a = np.linspace(-.30, .30, 30) * np.pi; back = np.stack([np.sin(a * 1.0 + np.pi) * .24, 0 * a + hip[1] + .085, np.cos(a + np.pi) * .24], 1); V, F = tube(onskin(.5, back, .022), .007, 6, False, .3); L.append((V, F, 0, WEB, 60)); s2 = necklace(hip[1] + .30, .1, .020); s2 = s2[np.argsort(-s2[:, 1])][:0]; solid('apron', L, out, kind=CLOTH)

def into(out):
    os.makedirs(out, exist_ok=True)
    for n, t in T.items(): ready(n, t, out)
    own(out)

def sheets():
    S = 1024
    for i, n in enumerate(SOURCES):
        f = path(n); a = np.zeros((S, S, 4)); a[..., :2] = .5; a[..., 2] = .5; a[..., 3] = 1
        if f:
            t = mh.Garment(f).tex()
            if 'diffuse' in t:
                c = np.asarray(Image.open(t['diffuse']).convert('RGBA').resize((S, S), Image.LANCZOS), float) / 255; L = np.log(np.maximum(c[..., :3] @ [.3, .59, .11], .02)); ok = c[..., 3] > .5; big = blur(np.where(ok, L, L[ok].mean() if ok.any() else 0), 26); r = np.clip(L - big, -.28, .20); sat = c[..., :3].max(2) - c[..., :3].min(2)
                if n == 'male_casualsuit06': r[:int(S * .575)] = 0; r[int(S * .95):] = 0   # the tee has logos
                if n == 'male_casualsuit02': r = r * 0
                a[..., 2] = np.clip(.5 * np.exp(r), 0, 1); a[..., 3] = c[..., 3]; h = nd.gaussian_filter(r, 1.6); nx, ny = slope(h, 1.6); a[..., 0], a[..., 1] = nx, ny
            if 'normalmap' in t: q = np.asarray(Image.open(t['normalmap']).convert('RGB').resize((S, S), Image.LANCZOS), float) / 255; a[..., :2] = q[..., :2]
        save(f'wear_n_{i:02d}', a)
    for i, (n, k) in enumerate(WEAVES):
        L = lambda s: np.asarray(Image.open(glob.glob(FAB + f'{n}_{s}*')[0]).convert('RGB').resize((512, 512), Image.LANCZOS), float) / 255; no, d, r = L('nor'), L('diff').mean(2), L('rough').mean(2); fl = lambda x: x - blur(x, 30); d = fl(d); r = fl(r); save(f'weave_{i:02d}', np.stack([.5 + fl(no[..., 0]) * k, .5 + fl(no[..., 1]) * k, np.clip(.5 + d / max(d.std() * 5, .02) * .5 * min(1, d.std() / .03 + .3), 0, 1), np.clip(.5 - r, 0, 1)], 2))
    print('sheets', len(SOURCES), len(WEAVES))
if __name__ == '__main__': sheets() if 'sheets' in sys.argv else into(kit.OUT + 'parts/')
