"""Writes Assets/DS/Resources/Cast/kit.bytes: all that the game needs to make a person out of a Look (Assets/DS/Scripts/Cast/Maker.cs reads it).
A body is linear: base points + sum(slider * offsets). Every visible part is a sparse matrix times those points, plus an offset, so skin, lashes,
hair and clothes all follow any face and any build. Data: MakeHuman (CC0), hair and clothes made here (hair.py, cloth.py)."""
import os, sys, json, struct, functools, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mh, meshoptimizer as mo
from mh import IDX, NAMES
from scipy import sparse as sp
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = HERE + '/../../'; OUT = ROOT + 'Assets/DS/Resources/Cast/'; TMP = HERE + '/../dl/Cast/tmp/'; os.makedirs(TMP, exist_ok=True)
SKIN, CLOTH, HAIR, LASH, MOUTH, SOLID = range(6)

# ---------- the file: named arrays ----------
class Kit:
    def __init__(s): s.a = {}; s.meta = {'parts': []}
    def put(s, name, x, t=None): x = np.asarray(x); s.a[name] = x.astype(t) if t else x
    def save(s, path):
        c = {'f4': 0, 'i4': 1, 'u2': 2, 'i2': 3, 'u1': 4, 'f2': 5, 'i1': 6}
        with open(path, 'wb') as f:
            m = json.dumps(s.meta).encode(); f.write(struct.pack('<4sii', b'DSK1', len(m), len(s.a))); f.write(m)
            for n, x in s.a.items():
                x = np.ascontiguousarray(x); k = x.dtype.str[1:]; b = n.encode(); f.write(struct.pack('<ii', len(b), c[k])); f.write(b); f.write(struct.pack('<ii', x.size, x.shape[1] if x.ndim > 1 else 1)); f.write(x.tobytes())
        print('kit %.1f MB, %d arrays' % (os.path.getsize(path) / 1e6, len(s.a)))

# ---------- shapes everything is measured on ----------
@functools.lru_cache(None)
def ref(g):   # 1 man, 0 woman, .5 between: the canonical body that masks, occlusion and grooms live on
    return mh.shape(mh.macro(gender=g, age=.55, muscle=.5, weight=.5, height=.5))

def smooth(F, FT, nV, nT):
    """One Catmull-Clark step as matrices: new points = S * old points, new uvs = U * old uvs."""
    E, ET = {}, {}; r = []; q = []; F = [list(dict.fromkeys(f)) for f in F]
    vf, ve = [[] for _ in range(nV)], [[] for _ in range(nV)]; ef = {}
    for i, f in enumerate(F):
        for a, b in zip(f, f[1:] + f[:1]): k = (min(a, b), max(a, b)); E.setdefault(k, len(E)); ef.setdefault(k, []).append(i)
        for v in f: vf[v].append(i)
    for k in E: ve[k[0]].append(k); ve[k[1]].append(k)
    n0, nE = nV, len(E); R, C, W = [], [], []
    def add(row, cols, w):
        for c in cols: R.append(row); C.append(c); W.append(w)
    fr = lambda i, row, w: add(row, F[i], w / len(F[i]))
    for v in range(nV):   # old points move to their smooth place
        if not vf[v]: continue
        rim = [k for k in ve[v] if len(ef[k]) == 1]; n = len(ve[v])
        if rim or n != len(vf[v]): add(v, [v], 1.); continue        # rims stay put, so neighbours fit without a gap
        for i in vf[v]: fr(i, v, 1 / (n * n))
        for k in ve[v]: add(v, k, 1 / (n * n))
        add(v, [v], (n - 3) / n + 0.)
        # edge midpoints weigh 2/n in total: 1/n^2 per end above gives 2*sum(mid)/n^2
    for k, e in E.items():
        if len(ef[k]) == 1: add(n0 + e, k, .5)
        else: add(n0 + e, k, .25); [fr(i, n0 + e, .25) for i in ef[k]]
    for i in range(len(F)): fr(i, n0 + nE + i, 1.)
    S = sp.csr_matrix((W, (R, C)), (n0 + nE + len(F), nV))
    R, C, W = [], [], []; [add(t, [t], 1.) for t in range(nT)]; NF, NT, own = [], [], []
    for i, (f, t) in enumerate(zip(F, FT)):
        t = list(t)[:len(f)]; m = len(f); cf = n0 + nE + i; ct = nT + 10 ** 7 + i; em, et = [], []
        for j in range(m):
            a, b = t[j], t[(j + 1) % m]; k = (min(a, b), max(a, b))
            if k not in ET: ET[k] = nT + len(ET); add(ET[k], k, .5)
            et.append(ET[k]); em.append(n0 + E[(min(f[j], f[(j + 1) % m]), max(f[j], f[(j + 1) % m]))])
        for j in range(m): NF.append([f[j], em[j], cf, em[j - 1]]); NT.append([t[j], et[j], ct, et[j - 1]]); own.append(i)
    o = nT + len(ET)
    for i, t in enumerate(FT): add(o + i, list(t)[:len(F[i])], 1 / len(F[i]))
    NT = [[x if x < 10 ** 7 else x - nT - 10 ** 7 + o for x in t] for t in NT]
    return S, NF, NT, sp.csr_matrix((W, (R, C)), (o + len(FT), nT))

def split(F, FT):
    """One vertex per (point, uv) pair."""
    P = np.array([(v, t) for f, g in zip(F, FT) for v, t in zip(f, g)]); u, inv = np.unique(P, axis=0, return_inverse=True); inv = inv.ravel(); tri = []; o = 0
    for f in F: tri += [(inv[o], inv[o + i], inv[o + i + 1]) for i in range(1, len(f) - 1)]; o += len(f)
    return u[:, 0], u[:, 1], np.array(tri, np.uint32)

def _lib():
    import ctypes as c; from meshoptimizer import simplifier as m; f = m.lib.meshopt_simplifyWithAttributes; F, U = c.POINTER(c.c_float), c.POINTER(c.c_uint); z = c.c_size_t   # the wrapper declares this one wrongly
    f.argtypes = [U, U, z, F, z, z, F, z, F, z, c.POINTER(c.c_ubyte), z, c.c_float, c.c_uint, F]; f.restype = z; return c, f, F, U
def lods(tri, V, N, ratios=(.34, .12, .04), err=(.02, .06, .15)):
    c, f, Fp, Up = _lib(); out = [tri]; V = np.ascontiguousarray(V, np.float32); N = np.ascontiguousarray(N, np.float32); src = np.ascontiguousarray(tri.ravel(), np.uint32); w = np.full(3, .03, np.float32)
    for r, e in zip(ratios, err):
        d = np.zeros(len(src), np.uint32); n = f(d.ctypes.data_as(Up), src.ctypes.data_as(Up), len(src), V.ctypes.data_as(Fp), len(V), 12, N.ctypes.data_as(Fp), 12, w.ctypes.data_as(Fp), 3, None, int(len(src) * r) // 3 * 3, e, 0, None)
        out.append(d[:n].reshape(-1, 3).copy())
    return out

def occlusion(V, N, soup, far=.25, K=48):
    """How open each point is, by casting rays against the solid parts."""
    import trimesh; m = trimesh.Trimesh(*soup, process=False); r = m.ray; z = np.sqrt((np.arange(K) + .5) / K); a = np.arange(K) * 2.39996; k = np.sqrt(1 - z * z)
    u = np.cross(N, [.13, .97, .21]); u /= np.maximum(np.linalg.norm(u, axis=1, keepdims=True), 1e-9); w = np.cross(N, u); ao = np.zeros(len(N))
    for i in range(K):
        d = u * k[i] * np.cos(a[i]) + w * k[i] * np.sin(a[i]) + N * z[i]; q = V + N * .002; loc, ri, _ = r.intersects_location(q, d, multiple_hits=False); h = np.zeros(len(q)); h[ri] = np.clip(1 - np.linalg.norm(loc - q[ri], axis=1) / far, 0, 1); ao += h
    return np.clip(1 - ao / K, 0, 1)

def top4(W):
    o = np.argsort(-W, 1)[:, :4]; w = np.take_along_axis(W, o, 1); return o.astype('u1'), (w / np.maximum(w.sum(1, keepdims=True), 1e-9)).astype('f4')

def strips(path, name, d, g, **meta):
    """A groom or other loose piece in a small file of its own: four ties per point, half floats."""
    k = Kit(); S = sp.csr_matrix(d['S']); n = len(d['V']); I = np.zeros((n, 4), int); w = np.zeros((n, 4)); r = np.repeat(np.arange(n), np.diff(S.indptr)); c = np.arange(S.nnz) - S.indptr[r]; ok = c < 4; I[r[ok], c[ok]] = S.indices[ok]; w[r[ok], c[ok]] = S.data[ok]
    off = d['V'] - (ref(g)[I] * w[..., None]).sum(1); p = 'p/' + name + '/'; k.put(p + 'idx', I, 'u2'); k.put(p + 'w', w, 'f2'); k.put(p + 'off', off, 'f2'); k.put(p + 'uv', d['uv'], 'f2'); k.put(p + 'n', np.clip(d['N'] * 127, -127, 127).round(), 'i1'); k.put(p + 't', np.clip(d['T'] * 127, -127, 127).round(), 'i1'); k.put(p + 'col', (np.clip(d['col'], 0, 1) * 255).round(), 'u1')
    bi, bw = top4(d['W']); k.put(p + 'bi', bi); k.put(p + 'bw', (bw * 255).round(), 'u1')
    for i, t in enumerate(d['tris']): k.put(p + 'tri%d' % i, t.reshape(-1), 'i4' if n > 65535 else 'u2')
    k.meta['parts'].append(dict(name=name, kind=HAIR, rows=n, verts=n, lods=[len(t) for t in d['tris']], gender=g, loose=True, **meta)); os.makedirs(path, exist_ok=True); k.save(path + name + '.bytes')

def part(kit, name, kind, S, F, FT, T, off=None, scale=None, W=None, face=False, ao=None, extra=None, g=.5, tris=None, col=None, uvz=None, **meta):
    """S: csr rows over base points. off: metres on body g, scaled by the size of the face or body region named in scale."""
    S = sp.csr_matrix(S); B = ref(g); V = S @ B + (off if off is not None else 0); p = 'p/' + name + '/'
    if tris is None: vi, ti, tri = split(F, FT); N = mh.normals(V, F); L = lods(tri, V[vi], N[vi]); uv = T[ti]
    else: vi, uv, L = tris
    kit.put(p + 'ptr', S.indptr, 'i4'); kit.put(p + 'idx', S.indices, 'u2'); kit.put(p + 'w', S.data, 'f4'); kit.put(p + 'vi', vi, 'i4'); kit.put(p + 'uv', uv, 'f4')
    if off is not None: kit.put(p + 'off', off, 'f4')
    for i, t in enumerate(L): kit.put(p + 'tri%d' % i, t.reshape(-1), 'i4')
    if W is None: W = np.asarray(S @ mh.weights()); W = np.clip(W, 0, None)
    bi, bw = top4(W); kit.put(p + 'bi', bi); kit.put(p + 'bw', bw); kit.put(p + 'rest', V[vi], 'f4')
    if ao is not None: kit.put(p + 'ao', (ao[vi] * 255).round(), 'u1')
    if col is not None: kit.put(p + 'col', (np.clip(col, 0, 1) * 255).round(), 'u1')
    if uvz is not None: kit.put(p + 'uvz', uvz, 'f4')
    kit.meta['parts'].append(dict(name=name, kind=kind, face=face, rows=S.shape[0], verts=len(vi), lods=[len(t) for t in L], gender=g, **meta)); print('%-18s %6d pts %6d verts  tris %s' % (name, S.shape[0], len(vi), [len(t) for t in L]), flush=True)
    return V

# ---------- the sliders ----------
RACES = ('caucasian', 'african', 'asian'); FEATURES = '''nose/nose-hump nose/nose-scale-horiz nose/nose-scale-vert nose/nose-volume nose/nose-point-width nose/nose-curve nose/nose-nostrils-width nose/nose-width1 nose/nose-width2 nose/nose-base nose/nose-point nose/nose-scale-depth
mouth/mouth-scale-horiz mouth/mouth-lowerlip-volume mouth/mouth-upperlip-volume mouth/mouth-lowerlip-height mouth/mouth-upperlip-height mouth/mouth-cupidsbow mouth/mouth-philtrum-volume mouth/mouth-trans mouth/mouth-angles mouth/mouth-laugh-lines
chin/chin-width chin/chin-prominent chin/chin-height chin/chin-bones chin/chin-prognathism chin/chin-jaw-drop chin/chin-cleft
cheek/l-cheek-bones cheek/l-cheek-volume cheek/l-cheek-inner forehead/forehead-scale-vert forehead/forehead-temple forehead/forehead-nubian forehead/forehead-trans head/head-scale-horiz head/head-scale-vert head/head-scale-depth head/head-fat head/head-age head/head-angle
eyes/l-eye-scale eyes/l-eye-bag eyes/l-eye-bag-height eyes/l-eye-height1 eyes/l-eye-height2 eyes/l-eye-height3 eyes/l-eye-corner1 eyes/l-eye-corner2 eyes/l-eye-epicanthus eyes/l-eye-eyefold-angle eyes/l-eye-eyefold eyes/l-eye-push1 eyes/l-eye-push2 eyes/l-eye-trans
neck/neck-scale-horiz neck/neck-double neck/neck-scale-depth ears/l-ear-wing ears/l-ear-scale ears/l-ear-lobe ears/l-ear-rot eyebrows/eyebrows-angle eyebrows/eyebrows-trans'''.split()
ENDS = [('-incr', '-decr'), ('-up', '-down'), ('-out', '-in'), ('-convex', '-concave'), ('-forward', '-backward')]

def sliders(kit):
    T = {}; ex = lambda n: os.path.exists(mh.DATA + '/targets/' + n + '.target')
    for g in ('male', 'female'):
        for a in ('young', 'old'):
            for r in RACES: T[f'race/{r}-{g}-{a}'] = f'macrodetails/{r}-{g}-{a}'
            for m in ('min', 'average', 'max'):
                for w in ('min', 'average', 'max'): T[f'body/{g}-{a}-{m}-{w}'] = f'macrodetails/universal-{g}-{a}-{m}muscle-{w}weight'
            for h in ('min', 'max'): T[f'height/{g}-{a}-{h}'] = f'macrodetails/height/{g}-{a}-averagemuscle-averageweight-{h}height'
            T[f'ideal/{g}-{a}'] = f'macrodetails/proportions/{g}-{a}-averagemuscle-averageweight-idealproportions'
        # smaller or fuller chest
    for c in ('min', 'max'): T[f'cup/{c}'] = f'breast/female-young-averagemuscle-averageweight-{c}cup-averagefirmness'
    for f in FEATURES:
        for up, dn in ENDS:
            for e, sg in ((up, '+'), (dn, '-')):
                for s in (('l-', 'r-') if '/l-' in f else ('',)):
                    n = f.replace('/l-', '/' + s) if s else f
                    if ex(n + e): T.setdefault(f'{f.split("/")[1]}{sg}', []).append(n + e)
    for s in ('oval', 'round', 'rectangular', 'square', 'triangular', 'invertedtriangular', 'diamond'): T['shape/' + s] = 'head/head-' + s
    for f in sorted(os.listdir(mh.DATA + '/targets/asym')):
        if f.startswith('asym-') and 'ear' not in f and f.endswith('.target'): T['asym/' + f[5:-7]] = 'asym/' + f[:-7]
    for f in sorted(os.listdir(mh.DATA + '/targets/expression/units/caucasian')): T['x/' + f[:-7]] = 'expression/units/caucasian/' + f[:-7]
    names, at, I, D, K = [], [0], [], [], []
    for n, l in T.items():
        d = np.zeros((19158, 3))
        for q in ([l] if isinstance(l, str) else l):
            if not ex(q): print('no target', q); continue
            i, x = mh.target(q); d[i] += x * .1
        i = np.flatnonzero(np.abs(d).max(1) > 2e-6)
        if not len(i): continue
        k = np.abs(d).max() / 32767; names.append(n); I.append(i); D.append(np.round(d[i] / k)); K.append(k); at.append(at[-1] + len(i))
    kit.meta['sliders'] = names; kit.put('t/at', at, 'i4'); kit.put('t/i', np.concatenate(I), 'u2'); kit.put('t/d', np.concatenate(D), 'i2'); kit.put('t/k', K, 'f4'); print(len(names), 'sliders')

def skeleton(kit):
    """Joints are averages of points; the same for the bone ends that give each bone its direction."""
    R = mh.rigdef(); J = R['joints']; B = R['bones']; H = lambda b, e='head': [(v, 1 / len(J[B[b][e]])) for v in J[B[b][e]]]; mix = lambda *l: [(v, w / len(l)) for x in l for v, w in x]
    P = {'hips': mix(H('upperleg01.L'), H('upperleg01.R')), 'spine': H('spine04'), 'chest': H('spine02'), 'upper': H('spine01'), 'neck': H('neck01'), 'head': H('head'), 'jaw': H('jaw')}; tail = {'head': H('head', 'tail')}
    for s in 'LR':
        e = '.' + s; P['eye' + s] = H('eye' + e); P['clav' + s] = H('clavicle' + e); P['arm' + s] = P['armT' + s] = H('upperarm01' + e); P['fore' + s] = H('lowerarm01' + e); P['hand' + s] = H('wrist' + e); P['foreT' + s] = mix(H('lowerarm01' + e), H('wrist' + e))
        for f, n in enumerate(mh.FING):
            for i in (1, 2, 3): P[f'{n}{i}{s}'] = H(f'finger{f+1}-{i}{e}')
            tail[f'{n}3{s}'] = H(f'finger{f+1}-3{e}', 'tail')
        P['thigh' + s] = H('upperleg01' + e); P['shin' + s] = H('lowerleg01' + e); P['foot' + s] = H('foot' + e); P['toe' + s] = mix(H('toe2-1' + e), H('toe3-1' + e)); tail['toe' + s] = H('toe2-3' + e, 'tail')
    rows = [P[n] for n in NAMES] + [tail[k] for k in tail]; at = np.cumsum([0] + [len(r) for r in rows]); kit.meta['bones'] = NAMES; kit.meta['parents'] = mh.PAR; kit.meta['tails'] = list(tail)
    kit.put('j/at', at, 'i4'); kit.put('j/i', [v for r in rows for v, _ in r], 'u2'); kit.put('j/w', [w for r in rows for _, w in r], 'f4')

def garment_rows(g, nB=19158):
    n = len(g.ref); r = np.repeat(np.arange(n), 3); return sp.csr_matrix((g.w.ravel(), (r, g.ref.ravel())), (n, nB))
def garment_off(g, B): sc = np.array([abs(B[g.scale[i][0], i] - B[g.scale[i][1], i]) / g.scale[i][2] if i in g.scale else .1 for i in range(3)]); return g.off * sc

def body(kit):
    V, T, F, FT, G = mh.base(); k = [i for i in range(len(F)) if G[i] == 'body']; F = [F[i] for i in k]; FT = [FT[i] for i in k]
    S, NF, NT, U = smooth(F, FT, len(V), len(T)); B = ref(.5); P = S @ B; N = mh.normals(P, NF)
    ao = np.ones(len(P)); used = np.unique(np.array(NF)); ao[used] = occlusion(P[used], N[used], (P, mh.tris(NF)))
    hd = np.flatnonzero((B[:13380, 1] > .62)); near = lambda p: int(hd[np.linalg.norm(B[hd] - p, axis=1).argmin()]); b_ = hd[np.abs(B[hd, 1] - .81) < .02]; kit.put('span', [int(b_[B[b_, 0].argmax()]), int(b_[B[b_, 0].argmin()]), int(hd[B[hd, 1].argmax()]), near([0, .713, .169])], 'i4')
    part(kit, 'body', SKIN, S, NF, NT, U @ T, face=True, ao=ao)
    np.savez(TMP + 'body.npz', P=P, N=N, F=np.array(NF), T=U @ T, FT=np.array(NT), ao=ao)

def mouth(kit):
    for nm, it in (('teeth', 'teeth_base'), ('tongue', 'tongue01')):
        g = mh.find(it); off = garment_off(g, ref(.5)); part(kit, nm, MOUTH, garment_rows(g), g.F, g.FT, g.T, off, face=True, tex=nm)
    g = mh.find('eyelashes01'); part(kit, 'lash', LASH, garment_rows(g), g.F, g.FT, g.T, garment_off(g, ref(.5)), face=True, tex='lash')
    # the eyeballs are small separate meshes on the eye bones: only their middle and size are needed here
    g = mh.find('high-poly'); V = g.fit(ref(.5)); print('eye', V[V[:, 0] > 0].min(0).round(4), V[V[:, 0] > 0].max(0).round(4)); E = garment_rows(g); o = garment_off(g, ref(.5)); l = V[:, 0] > 0
    for s, m in (('L', l), ('R', ~l)):
        z = E[np.flatnonzero(m)]; kit.put('eye/ptr' + s, z.indptr, 'i4'); kit.put('eye/idx' + s, z.indices, 'u2'); kit.put('eye/w' + s, z.data, 'f4'); kit.put('eye/off' + s, o[m], 'f4')

def main():
    kit = Kit(); kit.put('base', mh.base()[0] * .1, 'f4'); sliders(kit); skeleton(kit); body(kit); mouth(kit)
    if '--hair' in sys.argv: import hair; hair.into(OUT + 'parts/')
    os.makedirs(OUT, exist_ok=True); kit.save(OUT + 'kit.bytes')
if __name__ == '__main__': main()
