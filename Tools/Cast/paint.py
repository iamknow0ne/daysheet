"""Paints the skin, eye and hair sheets into Tools/dl/Cast/tex (CastImport packs them).   paint.py [skin] [region] [detail] [eye] [hair] [lash]
Skin sheets are photographs from MakeHuman (CC0) turned into 'colour relative to the person's own tone', so few sheets make many people."""
import os, sys, glob, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mh, kit
from PIL import Image
from scipy import ndimage as nd
H = os.path.dirname(os.path.abspath(__file__)); X = mh.DL + '/x/'; O = H + '/../dl/Cast/tex/'; os.makedirs(O, exist_ok=True)
BOX = (.63, .13, .37, .70)   # the face's part of the skin sheet: u0 v0 du dv (also in Skin.hlsl)
SKINS = [('m_young', 'young_caucasian_male'), ('m_mid', 'middleage_caucasian_male'), ('m_old', 'old_caucasian_male'), ('f_young', 'young_caucasian_female'), ('f_mid', 'middleage_caucasian_female'), ('f_old', 'old_caucasian_female'),
         ('m_dark', 'middleage_african_male'), ('f_dark', 'young_african_female'), ('m_asian', 'young_asian_male'), ('f_asian', 'young_asian_female')]
lin = lambda c: np.where(c <= .04045, c / 12.92, ((c + .055) / 1.055) ** 2.4); srgb = lambda c: np.where(c <= .0031308, c * 12.92, 1.055 * np.maximum(c, 1e-9) ** (1 / 2.4) - .055)
def blur(a, s):
    """Wide blurs are done small."""
    k = max(int(s // 5), 1)
    if k == 1: return nd.gaussian_filter(a, s)
    import cv2; h, w = a.shape; q = cv2.resize(a.astype(np.float32), (w // k, h // k), interpolation=cv2.INTER_AREA); return cv2.resize(cv2.GaussianBlur(q, (0, 0), s / k, borderType=cv2.BORDER_REFLECT), (w, h), interpolation=cv2.INTER_LINEAR).astype(float)
def soft(x, a, b): t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
def noise(h, w, s, seed): x = nd.gaussian_filter(np.random.RandomState(seed).randn(h, w), s, mode='wrap'); return x / x.std()
def save(n, a): Image.fromarray((np.clip(a, 0, 1) * 255).round().astype(np.uint8), {1: 'L', 3: 'RGB', 4: 'RGBA'}[a.shape[2] if a.ndim > 2 else 1]).save(O + n + '.png')
def load(p, box, w, h):
    a = Image.open(p).convert('RGB'); W, Hh = a.size
    if box: a = a.crop((int(box[0] * W), int((1 - box[1] - box[3]) * Hh), int((box[0] + box[2]) * W), int((1 - box[1]) * Hh)))
    return np.asarray(a.resize((w, h), Image.LANCZOS), float) / 255
def slope(h, k): gy, gx = np.gradient(h); return .5 - gx * k, .5 + gy * k

def skin():
    for i, (n, f) in enumerate(SKINS):
        p = glob.glob(X + f'makehuman_system*/skins/{f}/*.png')[0]; q = lin(load(p, BOX, 512, 1024)); y, x = np.mgrid[0:1024, 0:512]
        face = (np.abs(y - 512) < 210) & (np.abs(x - 330) < 90); mean = np.median(q[face], axis=0); print(i, n, srgb(mean).round(3))
        for part, box, w, h in (('h', BOX, 1024, 2048), ('b', None, 2048, 2048)):
            a = lin(load(p, box, w, h)); L = a @ [.3, .59, .11]; big = blur(L, 70 if part == 'h' else 60)
            r = a / mean; even = (np.median(L[L > .02]) / np.maximum(big, .01)) ** (.35 if part == 'h' else .2); r *= np.clip(even, .7, 1.35)[..., None]     # take out half of the light that was photographed in
            save(f'skin{part}_a_{i:02d}', srgb(r * .25))
            fine = np.log(np.maximum(L, .004)); hgt = nd.gaussian_filter(fine, 1.) - blur(fine, 14); hgt = np.clip(hgt, -.35, .25); nx, ny = slope(hgt, 2.6)
            cav = np.clip(.5 + (nd.gaussian_filter(fine, 1.5) - blur(fine, 9)) * 1.6, 0, 1); gl = .5 + .10 * noise(h, w, 9, i) + (cav - .5) * .25
            save(f'skin{part}_n_{i:02d}', np.stack([nx, ny, cav, gl], 2))

def raster(attr, w, h):
    """Per-point values of the canonical body, drawn into the face's part of the sheet."""
    V, T, F, FT, G = mh.base(); out = np.full((h, w, attr.shape[1]), np.nan); uv = (T - [BOX[0], BOX[1]]) / [BOX[2], BOX[3]] * [w, h]
    for f, t, g in zip(F, FT, G):
        if g != 'body': continue
        c = uv[t]
        if c[:, 0].min() < -8 or c[:, 1].min() < -8 or c[:, 1].max() > h + 8: continue
        for k in range(1, len(f) - 1):
            j = [0, k, k + 1]; p = c[j]; a = attr[[f[z] for z in j]]; lo = np.maximum(np.floor(p.min(0)).astype(int) - 1, 0); hi = np.minimum(np.ceil(p.max(0)).astype(int) + 2, [w, h])
            if (hi <= lo).any(): continue
            yy, xx = np.mgrid[lo[1]:hi[1], lo[0]:hi[0]]; q = np.stack([xx + .5, yy + .5], -1); M = np.array([p[1] - p[0], p[2] - p[0]]).T; D = np.linalg.det(M)
            if abs(D) < 1e-9: continue
            b = (q - p[0]) @ np.linalg.inv(M).T; w0 = 1 - b.sum(-1); ins = (b.min(-1) > -.04) & (w0 > -.04)
            if ins.any(): v = w0[..., None] * a[0] + b[..., :1] * a[1] + b[..., 1:] * a[2]; s = out[lo[1]:hi[1], lo[0]:hi[0]]; s[ins] = v[ins]
    bad = np.isnan(out[..., 0]); i = nd.distance_transform_edt(bad, return_distances=False, return_indices=True); return out[i[0], i[1]][::-1]   # top row first

def hairline(P, high=0.):
    """Signed distance (metres, roughly) inside the hairline of the canonical head. high lifts it at the temples and the front."""
    x, y, z = P.T; a = np.degrees(np.arctan2(np.abs(x), z - .045)); ay = [0, 18, 34, 46, 54, 60, 66, 74, 82, 88, 94, 104, 115, 130, 180]
    ln = np.interp(a, ay, np.array([.811, .813, .8165, .808, .797, .776, .748, .722, .714, .720, .745, .737, .712, .697, .690]) + high * np.interp(ay, [0, 34, 60, 80], [.6, 1.3, .8, 0]))
    return y - ln
def beardzone(P):
    """0..1 where a beard grows: lip, chin, jaw, up to the ear, and the top of the throat."""
    x, y, z = P.T; ax = np.abs(x); up = np.interp(z, [.045, .06, .085, .11, .135, .15], [.735, .728, .700, .690, .689, .690]); up = np.where(ax < .024, np.maximum(up, np.interp(ax, [0, .004, .016, .024], [.697, .699, .698, .692])), up)
    lo = np.interp(z, [.03, .06, .09, .12], [.690, .668, .640, .628]); d = np.minimum(up - y, y - lo); w = soft(d, -.002, .010) * soft(z, .036, .052)
    lips = np.maximum(1 - np.hypot(ax / .0275, (y - .6825) / .0125), 0) > 0; return np.where(lips, 0, w)

def region():
    B = kit.ref(.5); w, h = 1024, 2048; P = raster(B, w // 2, h // 2); P = np.stack([nd.zoom(P[..., k], 2, order=1) for k in range(3)], -1); Q = P.reshape(-1, 3); x, y, z = Q.T; ax = np.abs(x)
    n = noise(h, w, 4, 1).ravel() * .0012 + noise(h, w, 16, 2).ravel() * .0016; d = hairline(Q) + n; b = beardzone(Q + n[:, None] * [0, 1, 0])
    a = lin(load(glob.glob(X + 'makehuman_system*/skins/young_caucasian_male/*.png')[0], BOX, w, h)); red = nd.gaussian_filter(np.log(np.maximum(a[..., 0], .01) / np.maximum(a[..., 1], .01)), 2).ravel(); near = np.hypot(ax / .034, (y - .683) / .019) < 1
    base = np.median(red[near == 0]); lips = soft(red, base + .30, base + .62) * near; lips = nd.gaussian_filter(lips.reshape(h, w), 2.5)
    front = soft(z, .10, .135); g = lambda cx, cy, sx, sy: np.exp(-((ax - cx) / sx) ** 2 - ((y - cy) / sy) ** 2)
    oil = front * np.clip(g(0, .785, .035, .022) + g(0, .722, .014, .024) + .5 * g(.034, .722, .012, .010) + .5 * g(0, .655, .014, .010), 0, 1)
    flush = np.clip(front * (g(0, .713, .017, .010) + .75 * g(.038, .705, .017, .017) + .3 * g(0, .652, .014, .012)) + soft(ax, .064, .072) * soft(z, .02, .03) * soft(-z, -.085, -.075) * soft(y, .69, .71) * soft(-y, -.775, -.765) * .8, 0, 1)
    eye = front * np.clip(g(.030, .729, .017, .0075) * 1.0 + .6 * g(.030, .757, .019, .006), 0, 1); q = lambda v: v.reshape(h, w)
    save('region0', np.stack([q(np.clip(.5 + d / .08, 0, 1)), q(b), lips, q(.4 + .6 * np.clip(oil, 0, 1))], 2))   # never a clear alpha: the packer drops the colour there; save('region1', np.stack([q(flush), q(eye), q(np.clip((z + .05) / .25, 0, 1)), q(1 + 0 * y)], 2)[::2, ::2])

def detail():
    S = 1024; r = np.random.RandomState(3)
    def cells(n, s): 
        y, x = r.randint(0, S, n), r.randint(0, S, n); m = np.ones((3 * S, 3 * S), bool)
        for a in range(3):
            for b in range(3): m[y + a * S, x + b * S] = False
        e, (iy, ix) = nd.distance_transform_edt(m, return_indices=True); k = (iy % S) * S + ix % S; return e[S:2 * S, S:2 * S], k[S:2 * S, S:2 * S]
    e, k = cells(5200, 1); edge = (np.roll(k, 1, 0) != k) | (np.roll(k, 1, 1) != k); fur = nd.gaussian_filter(edge.astype(float), 1.4, mode='wrap'); pore = nd.gaussian_filter(np.exp(-(e / 2.4) ** 2) * (r.rand(S * S)[k] > .6), .8, mode='wrap')
    h = -fur * 1.3 - pore * 2.2 + noise(S, S, 3, 1) * .16 + noise(S, S, 9, 2) * .30; nx, ny = slope(h, .55); save('pore', np.stack([nx, ny, np.clip(.62 - fur * .35 - pore * .5 + noise(S, S, 5, 5) * .05, 0, 1), np.clip(.5 + noise(S, S, 6, 7) * .10 - fur * .25 - pore * .2, 0, 1)], 2))
    def dots(n, L, th, seed):   # short shafts lying in a loose common direction
        q = np.random.RandomState(seed); m = np.zeros((S, S))
        for _ in range(n):
            y, x, a, l = q.rand() * S, q.rand() * S, q.normal(-1.57, .5), L * q.uniform(.5, 1.3)
            for t in np.linspace(0, 1, int(l * 1.5) + 2): yy, xx = int(y + np.sin(a) * l * t) % S, int(x + np.cos(a) * l * t) % S; m[yy, xx] = max(m[yy, xx], 1 - .6 * t)
        return np.clip(nd.gaussian_filter(m, th, mode='wrap') * 2.4 * th, 0, 1)
    save('stubble', np.stack([dots(1500, 13, 1.1, 1), dots(4600, 11, 1.1, 2), nd.gaussian_filter(r.rand(S, S), 1)], 2))

def eye():
    S = 512; y, x = np.mgrid[0:S, 0:S] / (S - 1) * 2 - 1; r = np.hypot(x, y); a = np.arctan2(y, x)
    for n, (inner, outer, ring) in dict(brown=((.30, .15, .06), (.16, .075, .03), .35), hazel=((.36, .20, .07), (.20, .16, .07), .5), blue=((.40, .40, .34), (.20, .30, .42), .45), green=((.36, .30, .14), (.19, .27, .17), .5), grey=((.40, .40, .37), (.27, .32, .36), .45), dark=((.12, .055, .025), (.07, .032, .016), .3)).items():
        q = np.random.RandomState(sum(map(ord, n))); f = np.zeros((S, S))
        for k in range(5): m = int(40 * 1.7 ** k); t = q.rand(m); u = (a / (2 * np.pi) + .5 + .012 * np.sin(r * 9 + k)) * m; i = np.floor(u).astype(int) % m; w = u - np.floor(u); w = w * w * (3 - 2 * w); f += (t[i] * (1 - w) + t[(i + 1) % m] * w - .5) * .8 ** k
        f = f / f.std(); crypt = noise(S, S, 7, 3) * soft(r, .3, .6); c = np.array(inner)[None, None] * (1 - soft(r, .34, .62))[..., None] + np.array(outer)[None, None] * soft(r, .34, .62)[..., None]
        c = c * (1 + .28 * f + .12 * crypt)[..., None] * (1 + .35 * np.exp(-((r - .42) / .06) ** 2))[..., None]; c *= (1 - .80 * soft(r, .76, 1.0))[..., None] * (1 - .55 * soft(-y, .15, .8))[..., None] * .82; c = np.clip(c, .003, 1); save('iris_' + n, srgb(c))
    v = np.zeros((S, S)); q = np.random.RandomState(5)      # vessels creep in from the rim of the white
    for _ in range(46):
        an = q.rand() * 6.28; p = np.array([np.cos(an), np.sin(an)]) * 1.0; d = -p; w = q.uniform(.4, 1)
        for s in range(int(q.uniform(30, 120))):
            d += q.randn(2) * .32; d /= np.linalg.norm(d); p = p + d * .005; i = ((p[::-1] * .5 + .5) * S).astype(int)
            if (i >= 0).all() and (i < S).all(): v[i[0], i[1]] = max(v[i[0], i[1]], w * (1 - s / 130))
    v = np.clip(nd.gaussian_filter(v, .9) * 2.2, 0, 1); c = np.array([.50, .455, .42])[None, None] * (1 - .16 * soft(r, .5, 1.))[..., None] * (1 - .62 * soft(-y, .20, .62) - .22 * soft(y, .45, .9))[..., None]; c = c * (1 - v[..., None] * np.array([.12, .5, .5]) * .55) * (1 - soft(r, .55, 1.)[..., None] * np.array([.02, .16, .18])); save('sclera', srgb(c * (1 + .03 * noise(S, S, 12, 8))[..., None]))

def lash():
    a = Image.open(glob.glob(X + 'makehuman_system*/eyelashes/eyelashes01/*.png')[0]).convert('RGBA').resize((512, 512), Image.LANCZOS); m = np.asarray(a, float)[..., 3] / 255; save('lash', np.stack([m * 0, m * 0, m * 0, np.clip(m * 1.25, 0, 1)], 2))
    t = Image.open(glob.glob(X + 'makehuman_system*/teeth/teeth_base/*.png')[0]).convert('RGB').resize((1024, 1024), Image.LANCZOS); t.save(O + 'teeth.png'); g = mh.find('tongue01').tex(); Image.open(g['diffuse']).convert('RGB').resize((256, 256)).save(O + 'tongue.png')

def hair():
    """Eight columns of hairs, root at the bottom: 0-3 thick locks, 4-5 loose, 6 stray, 7 matted (braids, locs). r tone per hair, g shade between hairs, a cover."""
    import cv2; W, Hh = 2048, 2048; cw = W // 8; out = np.zeros((Hh, W, 4), np.float32); r = np.random.RandomState(11)
    for c in range(8):
        n = (46, 44, 42, 38, 24, 15, 6, 0)[c]; al = np.zeros((Hh, cw), np.float32); tn = np.full((Hh, cw), .5, np.float32); sh = np.full((Hh, cw), .25, np.float32)
        if c == 7:
            y, x = np.mgrid[0:Hh, 0:cw]; k = noise(Hh, cw, 3, 5) * .5 + noise(Hh, cw, 9, 6); tw = np.sin((y * 6 / Hh * 8 + x / cw * 1.0) * 6.283 + k * .8); al[:] = 1; tn[:] = np.clip(.5 + .16 * k, 0, 1); sh[:] = np.clip(.62 + .28 * tw + .1 * k, 0, 1)
        for i in np.argsort(r.rand(n)):
            d = i / max(n - 1, 1); x0 = cw * (.10 + .80 * r.rand()); x1 = x0 + r.normal(0, cw * .12); x1 = np.clip(x1, cw * .05, cw * .95); ln = r.uniform(.72, 1.) if c < 6 else r.uniform(.5, .95); th = r.uniform(1.6, 3.6) if c < 4 else r.uniform(1.3, 2.4); t = np.linspace(0, ln, 60); w = r.uniform(-1, 1) * cw * .035; f = r.uniform(.6, 2.2); ph = r.rand() * 6.28
            x = x0 + (x1 - x0) * (t / ln) ** 1.4 + w * np.sin(t * f * 6.28 + ph) * t; y = Hh * (1 - t); tone = r.uniform(.25, .85)
            for j in range(59):
                a, b = (int(x[j] * 16), int(y[j] * 16)), (int(x[j + 1] * 16), int(y[j + 1] * 16)); k = th * (1 - .75 * max(0, t[j] / ln - .45) / .55); m = max(int(round(k)), 1); cover = min(k, 1.) 
                cv2.line(sh, a, b, .15, m + 5, cv2.LINE_AA, 4) if i > n * .35 and c < 4 and j % 2 == 0 else None; cv2.line(al, a, b, float(cover), m, cv2.LINE_AA, 4); cv2.line(tn, a, b, float(tone), m, cv2.LINE_AA, 4); cv2.line(sh, a, b, float(.55 + .45 * r.rand()), m, cv2.LINE_AA, 4)
        i = nd.distance_transform_edt(al < .3, return_distances=False, return_indices=True); out[:, c * cw:(c + 1) * cw] = np.stack([tn[i[0], i[1]], sh[i[0], i[1]], np.tile(np.linspace(1, 0, Hh)[:, None], (1, cw)), al], 2)
    save('hair', out)

if __name__ == '__main__':
    for w in sys.argv[1:] or ['skin', 'region', 'detail', 'eye', 'lash', 'hair']: print(w, flush=True); globals()[w]()
