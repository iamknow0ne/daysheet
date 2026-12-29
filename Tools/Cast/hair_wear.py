"""Turns hair modelled by the MakeHuman community (hair_fetch.py) into pieces of our cast: tied to the head like a garment, so it fits every face, with one shared sheet of strands.
  hair_wear.py try <asset> ...      tmp/try_<asset>.npz for hair_view.py
  hair_wear.py make                 Resources/Cast/parts/h_*.bytes and tex/hair2.png, from STYLES below"""
import sys, os, glob, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mh, kit
from PIL import Image
from scipy import ndimage as nd, sparse as sp
from scipy.sparse.csgraph import connected_components
from scipy.spatial import cKDTree
unit = lambda v: v / np.maximum(np.linalg.norm(v, axis=-1, keepdims=True), 1e-9); DL = mh.DL + '/hair/'; TILE = 1024; GRID = 4
soft = lambda x, a, b: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))

def asset(a):
    for p in glob.glob(DL + a + '/*.mhclo') + glob.glob(mh.DL + '/x/makehuman_system_assets_cc0/hair/' + a + '/*.mhclo'): g = mh.Garment(p); break
    else: raise SystemExit('no hair ' + a)
    t = g.tex().get('diffuse') or max(glob.glob(g.dir + '/*.png'), key=os.path.getsize); return g, t

def picture(path):
    try: return Image.open(path).convert('RGBA')
    except Exception:       # a few of them carry a profile that Pillow does not read
        import subprocess; q = kit.TMP + 'x.png'; subprocess.run(['sips', '-s', 'format', 'tiff', path, '--out', q + '.tiff'], capture_output=True); return Image.open(q + '.tiff').convert('RGBA')

def sheet(path, n=TILE, contrast=1.):
    """r: light and dark of the strands around the middle, g: open air, a: where there is hair. Returns the picture and which way the strands run (radians in the picture)."""
    im = picture(path); im = im.resize((n, n), Image.LANCZOS); p = np.asarray(im).astype(np.float32) / 255; al = p[..., 3]; L = (p[..., :3] ** 2.2 @ [.3, .55, .15]) ** (1 / 2.2)
    if al.min() > .98: al = np.ones_like(al)
    w = (al > .35).astype(np.float32); bl = lambda x, s: nd.gaussian_filter(x * w, s) / np.maximum(nd.gaussian_filter(w, s), 1e-4); far = bl(L, 40); fine = L - bl(L, 9); wide = bl(L, 9) - far; m = w > 0; k = lambda x, s: x / max(x[m].std(), 1e-4) * s
    R = np.clip(.5 + (k(fine, .13) + k(wide, .075)) * contrast, .02, .98)
    # colour bleeds outwards, or every edge gets a pale rim when it is seen from far away
    i = nd.distance_transform_edt(w == 0, return_distances=False, return_indices=True); R = R[i[0], i[1]]
    gx, gy = nd.sobel(L * w, 1), nd.sobel(L * w, 0); s = 14; xx, yy, xy = (nd.gaussian_filter(q * m, s) for q in (gx * gx, gy * gy, gx * gy)); ang = .5 * np.arctan2(2 * xy, xx - yy) + np.pi / 2      # along the strands: across the steepest change
    return np.stack([R, np.full_like(R, .92), np.zeros_like(R), al], -1), ang

def wear(a, g=.5, most=18000, flat=.45, contrast=1., up=0., wide=0., trim=None, shape=None, under=None, own=None):
    if a == 'ringlets': import ringlets; B = kit.ref(g); _, _, BF, _, G = mh.base(); body = [f for f, x in zip(BF, G) if x == 'body']; d = ringlets.ringlets(g, **(own or {})); print(f'{a:32s} {[len(x) for x in d["tris"]]}  {len(d["V"])} points', flush=True); return d, ringlets.locks(), (B, mh.tris(body), mh.normals(B, body))
    c, tex = asset(a); B = kit.ref(g); V = c.fit(B); S = kit.garment_rows(c); C = np.array([0, .775, .035]); pic, ang = sheet(tex, contrast=contrast); r = np.random.RandomState(len(a))
    if shape: V = shape(V)
    if up or wide: V = V + unit(V - C) * wide + np.array([0, up, 0])
    vi, ti, tri = kit.split(c.F, c.FT); tri = tri.astype(int); uv = c.T[ti].copy()
    if uv.min() < -.01 or uv.max() > 1.01: print('  uv', uv.min(0).round(2), uv.max(0).round(2)); uv = uv - np.floor(uv)
    P = V[vi]; N = mh.normals(V, c.F)[vi]; out = unit(P - C)
    if (N * out).sum(1).mean() < 0: N = -N; tri = tri[:, ::-1]
    if trim: tri = tri[trim(P[tri].mean(1))]
    # how the picture lies on the surface, and from it which way each hair runs
    e1, e2 = P[tri[:, 1]] - P[tri[:, 0]], P[tri[:, 2]] - P[tri[:, 0]]; d1, d2 = uv[tri[:, 1]] - uv[tri[:, 0]], uv[tri[:, 2]] - uv[tri[:, 0]]; det = d1[:, 0] * d2[:, 1] - d1[:, 1] * d2[:, 0]; det = np.where(np.abs(det) < 1e-10, 1e-10, det)[:, None]; U, W_ = (e1 * d2[:, 1:] - e2 * d1[:, 1:]) / det, (e2 * d1[:, :1] - e1 * d2[:, :1]) / det
    mid = uv[tri].mean(1); th = ang[np.clip(((1 - mid[:, 1]) * TILE).astype(int), 0, TILE - 1), np.clip((mid[:, 0] * TILE).astype(int), 0, TILE - 1)]; D = unit(unit(U) * np.cos(th)[:, None] - unit(W_) * np.sin(th)[:, None]); cen = P[tri].mean(1); go = unit(unit(cen - [0, .86, -.01]) + [0, -.9, 0]); D *= np.sign((D * go).sum(1, keepdims=True) + 1e-9); T = np.zeros_like(P)
    for i in range(3): np.add.at(T, tri[:, i], D)
    t = cKDTree(P); _, k = t.query(P, k=min(10, len(P))); T = unit(T)[k].mean(1); T = unit(T - N * (T * N).sum(1, keepdims=True)); N2 = unit(N * (1 - flat) + out * flat)
    # pieces of hair each have a tone of their own; a cap in one piece gets broad bands
    q = len(P); wel = {}; w = np.array([wel.setdefault(tuple(x), len(wel)) for x in (P * 20000).round().astype(int)]); E = np.concatenate([tri[:, [0, 1]], tri[:, [1, 2]]]); m, lab = connected_components(sp.coo_matrix((np.ones(len(E)), (w[E[:, 0]], w[E[:, 1]])), (len(wel), len(wel)))); lab = lab[w]; idr = r.rand(m); tone = idr[lab] if m > 12 else .5 + .22 * np.sin(np.arctan2(P[:, 0], P[:, 2] - .03) * 9 + P[:, 1] * 25) * np.sin(np.arctan2(P[:, 0], P[:, 2] - .03) * 23)
    far = np.linalg.norm((P - [0, .86, 0]) * [1, 1, 1], axis=1); along = np.clip(.22 + .78 * far / np.percentile(far, 99), 0, 1)
    BV, BT, BF, _, G = mh.base(); body = [f for f, x in zip(BF, G) if x == 'body']; bt = mh.tris(body); bn = mh.normals(B, body); near = np.unique(bt); near = near[B[near, 1] > .45]; tb = cKDTree(B[near]); j = near[tb.query(P)[1]]; h = ((P - B[j]) * bn[j]).sum(1)
    deep = kit.occlusion(P + N * .001, N, (np.concatenate([B, P]), np.concatenate([bt, tri + len(B)])), far=.06, K=32); deep = np.clip(deep * 1.25 + .05, 0, 1) * np.clip(.35 + h / .012, .35, 1)
    deep = np.maximum(deep[t.query(P, k=min(16, len(P)))[1]].mean(1), .42)      # broad shade: a single dark point looks like a hole
    col = np.stack([along, np.clip(tone, 0, 1), deep, np.zeros(q)], 1); Wb = mh.weights(); hd = np.zeros((q, Wb.shape[1])); hd[:, mh.IDX['head']] = 1; dn = soft(-P[:, 1], -.665, -.585)[:, None] * .75; W = hd * (1 - dn) + Wb[j] * dn
    L0 = tri if len(tri) <= most else kit.lods(tri.astype(np.uint32), P, N, (most / len(tri),), (.03,))[1].astype(int); L = [L0] + [x.astype(int) for x in kit.lods(L0.astype(np.uint32), P, N, (.55, .28, .10), (.02, .05, .14))[1:]]
    used = np.unique(np.concatenate(L)); re = np.zeros(q, int); re[used] = np.arange(len(used)); L = [re[x] for x in L]; print(f'{a:32s} {m:5d} pieces  {len(tri):6d} tris -> {[len(x) for x in L]}  {len(used)} points  under the skin {np.mean(h[used] < -.001)*100:.0f}%', flush=True)
    return dict(S=S[vi[used]], V=P[used], N=N2[used], T=T[used], uv=uv[used], col=col[used], tris=L, W=W[used]), pic, (B, bt, bn)

# name in the game: asset, body it is fitted on, options.   Who made it: docs/CREDITS.md
STYLES = {}
if os.path.exists(os.path.dirname(os.path.abspath(__file__)) + '/hair_styles.py'): from hair_styles import STYLES

if __name__ == '__main__':
    if sys.argv[1] == 'try':
        for x in sys.argv[2:]:
          try:
            a, _, g = x.partition('@'); a, g, o = STYLES[a] if a in STYLES else (a, float(g or .5), {}); o = {k: v for k, v in o.items() if k != 'under'}; d, pic, (B, bt, bn) = wear(a, g, **o); a = x; f = kit.TMP + f'try_{a}'; Image.fromarray((pic * 255).astype('u1')).save(f + '.png'); hb = B[bt].mean(1)[:, 1] > .50; np.savez(f + '.npz', V=d['V'], N=d['N'], T=d['T'], uv=d['uv'], col=d['col'], tri0=d['tris'][0], tri2=d['tris'][2], BV=B, BT=bt[hb], BN=bn, tex=os.path.abspath(f + '.png'))
          except Exception as e: print(x, 'FAILED', repr(e)[:200], flush=True)
    else:
        def tile(a, d): y, x = divmod(done[a], GRID); m = .004; u = np.clip(d['uv'], 0, 1) * (1 - 2 * m) + m; d['uv'] = np.stack([(x + u[:, 0]) / GRID, 1 - (y + 1 - u[:, 1]) / GRID], 1)
        def both(a, b): n = len(a['V']); return dict(S=sp.vstack([sp.csr_matrix(a['S']), sp.csr_matrix(b['S'])]).tocsr(), tris=[np.concatenate([x, y + n]) for x, y in zip(a['tris'], b['tris'])], **{k: np.concatenate([a[k], b[k]]) for k in ('V', 'N', 'T', 'uv', 'col', 'W')})
        big = np.zeros((TILE * GRID, TILE * GRID, 4), np.float32); big[..., :2] = .5; done = {}
        for name, (a, g, o) in STYLES.items():
            all_ = []
            for k, (q, op) in enumerate([(a, o)] + ([(o['under'], dict(shape=lambda V: np.array([0, .785, .03]) + (V - [0, .785, .03]) * .985))] if o.get('under') else [])):
                d, pic, _ = wear(q, g, **op)
                if q not in done: done[q] = len(done); assert done[q] < GRID * GRID - 1; y, x = divmod(done[q], GRID); big[y * TILE:(y + 1) * TILE, x * TILE:(x + 1) * TILE] = pic
                tile(q, d); all_.append(d)
            kit.strips(kit.OUT + 'parts/', name, all_[0] if len(all_) == 1 else both(*all_), g)
        big[-TILE:, -TILE:] = np.asarray(Image.open(mh.DL + '/tex/hair.png').convert('RGBA').resize((TILE, TILE), Image.LANCZOS)).astype(np.float32) / 255      # the loose cards, for the brows and beards of the crowd
        Image.fromarray((np.clip(big, 0, 1) * 255).astype('u1')).save(mh.DL + '/tex/hair2.png'); print(len(done), 'sheets')
