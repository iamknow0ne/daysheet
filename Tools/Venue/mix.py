#!/usr/bin/env python3
"""Venue: surfaces made from the downloaded ones or drawn from nothing: black paint that has been kicked for years, the stage floor, the pit, tiles, steel.
Colour _d.jpg, normal _n.jpg, mask _m.png (metal, occlusion, height, smoothness) in Assets/DS/Art/Venue/Tex."""
import os, sys, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFilter, ImageFont
H = os.path.dirname(os.path.abspath(__file__)); T = H + '/../../Assets/DS/Art/Venue/Tex/'; os.makedirs(T + '4k', exist_ok=True); q = np.random.RandomState(11)
def src(n, k='_d'): f = n + k + ('.png' if k == '_m' else '.jpg'); return cv2.imread(T + f if os.path.exists(T + f) else H + '/dl/src/' + f, cv2.IMREAD_UNCHANGED).astype(np.float32)[..., [2, 1, 0] + ([3] if k == '_m' else [])] / 255
def lum(a): return a[..., :3].mean(2)
def noise(h, w, cy, cx=None):
    """Repeats at the edges."""
    cx = cx or cy; ny, nx = max(1, h // cy), max(1, w // cx); g = q.rand(ny, nx).astype(np.float32); g = np.pad(g, 2, mode='wrap'); b = cv2.resize(g, ((nx + 4) * cx, (ny + 4) * cy), interpolation=cv2.INTER_CUBIC); return cv2.resize(b[2 * cy:2 * cy + ny * cy, 2 * cx:2 * cx + nx * cx], (w, h))
def fr(h, w, c, p=.6, n=6): return sum(noise(h, w, max(1, c >> i)) * p ** i for i in range(n)) / sum(p ** i for i in range(n))
def step(a, lo, hi): t = np.clip((a - lo) / (hi - lo), 0, 1); return t * t * (3 - 2 * t)
def mix(a, b, m): m = m[..., None] if m.ndim < max(np.ndim(a), np.ndim(b)) else m; return a * (1 - m) + b * m
def nrm(hh, k):
    gx = (np.roll(hh, -1, 1) - np.roll(hh, 1, 1)) * k; gy = (np.roll(hh, -1, 0) - np.roll(hh, 1, 0)) * k; n = np.dstack([-gx, gy, np.ones_like(hh)]); n /= np.linalg.norm(n, axis=2, keepdims=True); return n * .5 + .5
def save(n, d, nm=None, ao=1., height=.5, smooth=.3, metal=0., k4=False):
    p = T + ('4k/' if k4 else '') + n; h, w = d.shape[:2]; F = lambda v: np.broadcast_to(np.asarray(v, np.float32), (h, w)); im = lambda a: (np.clip(a, 0, 1) * 255 + .5).astype(np.uint8)
    Image.fromarray(im(d)).save(p + '_d.jpg', quality=94); nm is not None and Image.fromarray(im(nm)).save(p + '_n.jpg', quality=95); Image.fromarray(im(np.dstack([F(metal), F(ao), F(height), F(smooth)])), 'RGBA').save(p + '_m.png', compress_level=4); print(n, 'mean', d.mean().round(3), flush=True)
def scratches(h, w, n, l, wd=1, curve=.3, seed=0):
    im = Image.new('L', (w, h), 0); d = ImageDraw.Draw(im); z = np.random.RandomState(seed)
    for _ in range(n):
        x, y, a, L = z.rand() * w, z.rand() * h, z.rand() * 6.28, z.rand() ** 2 * l + l * .1; c = (z.rand() - .5) * curve * 2; pts = []
        for i in range(9): pts.append((x, y)); x += np.cos(a) * L / 8; y += np.sin(a) * L / 8; a += c / 8
        d.line(pts, fill=int(60 + 195 * z.rand() ** 2), width=max(1, int(wd * (.5 + z.rand()))))
    return np.asarray(im).astype(np.float32) / 255

def bricks():
    a = src('painted_brick'); l = lum(a); l = l / l.mean(); m = src('painted_brick', '_m'); n = src('painted_brick', '_n'); h, w = l.shape; f = fr(h, w, 256); g = fr(h, w, 64); hh = m[..., 2]
    chip = step(g * .55 + f * .25 + fr(h, w, 24) * .2 + (hh - .5) * .10, .70, .73); dust = step(f, .45, .75); c = np.array([.215, .21, .215]); d = c * (np.clip(l, .5, 1.35) ** .8)[..., None] * (.85 + .35 * f)[..., None]; d = mix(d, d + .06, dust * .5); d = mix(d, np.array([.46, .43, .40]) * l[..., None], chip * .8)
    save('blk_brick', d, n, m[..., 1], hh, np.clip(.42 - .2 * dust + .1 * (g - .5) - .2 * chip, 0, 1))
    grime = step(f * .6 + g * .4, .5, .74); d = np.array([.80, .775, .70]) * (np.clip(l, .55, 1.2) ** .9)[..., None]; d = mix(d, np.array([.55, .49, .40]) * l[..., None], grime * .55); save('cream_brick', d, n, m[..., 1], hh, np.clip(.45 - .2 * grime, 0, 1))
def plasters():
    a = src('painted_plaster_wall'); l = lum(a) / lum(a).mean(); m = src('painted_plaster_wall', '_m'); n = src('painted_plaster_wall', '_n'); h, w = l.shape; f = fr(h, w, 300); g = fr(h, w, 80); s = scratches(h, w, 240, 260, 2, .5, 3)
    d = np.array([.205, .20, .205]) * (l ** 1.4 * (.8 + .4 * f))[..., None] + s[..., None] * .1; save('blk_plaster', d, n, m[..., 1], m[..., 2], np.clip(.36 + .14 * (g - .5) - .1 * s, 0, 1))
    grime = step(f * .55 + g * .45, .52, .72); d = np.array([.84, .82, .765]) * (l ** 1.3)[..., None]; d = mix(d, np.array([.62, .56, .46]), grime * .4) - s[..., None] * .16; save('cream_plaster', d, n, m[..., 1], m[..., 2], np.clip(.38 - .12 * grime, 0, 1))
def plywork():
    a = src('plywood'); l = a / lum(a).mean() * .42; m = src('plywood', '_m'); n = src('plywood', '_n'); h, w = a.shape[:2]; f = fr(h, w, 256); g = fr(h, w, 48); s = scratches(h, w, 900, 300, 3, .8, 5); s2 = scratches(h, w, 260, 700, 7, .4, 6); s2 = cv2.GaussianBlur(s2, (0, 0), 2)
    bare = step(g * .5 + f * .5 + s * .1, .66, .73); d = np.array([.175, .172, .175]) * (.8 + .45 * f)[..., None] * (lum(l) / lum(l).mean())[..., None] ** .35; d = d + s[..., None] * .035 + s2[..., None] * .05 * np.array([1, .98, .94]); d = mix(d, l * .8, bare * .65); save('blk_ply', d, n, m[..., 1], m[..., 2], np.clip(.40 - .22 * f + .1 * s - .15 * bare, .05, 1))
    h, w = 256, 2048; f = fr(h, w, 128); g = fr(h, w, 32); y = np.linspace(1, 0, h)[:, None]; worn = step(.5 * f + .5 * g + .22 * (1 - np.abs(y - .5) * 2), .52, .66); d = mix(np.array([.17, .168, .17]), np.array([.50, .45, .39]) * (.7 + .6 * g)[..., None], worn); d = mix(d, np.array([.62, .61, .60]), step(noise(h, w, 8, 32) * .7 + g * .3, .78, .84) * .6); save('worn_edge', np.asarray(d), nrm(g * .4 + worn * .3, 1.4), 1, .5, np.clip(.45 + .1 * worn, 0, 1))

def font(k, s): return ImageFont.truetype(H + '/dl/fonts/%s.ttf' % k, s)
def stage():
    """8.4 x 5.4 m, seen from above: x to the right, the crowd at the bottom."""
    W, HH = 4096, 2633; px = W / 8.4; a = src('plywood'); t = np.tile(np.rot90(a), (2, 2, 1))[:HH, :W]; l = lum(t) / lum(t).mean(); f = fr(HH, W, 512); g = fr(HH, W, 64); tr = np.exp(-(((np.mgrid[0:HH, 0:W][1] / px - 4.2) / 2.6) ** 2 + ((np.mgrid[0:HH, 0:W][0] / px - 4.1) / 1.3) ** 2))        # where singers stand
    s = scratches(HH, W, 5200, 420, 3, .9, 8); sw = cv2.GaussianBlur(scratches(HH, W, 900, 500, 12, .8, 9), (0, 0), 3); drag = scratches(HH, W, 120, 2200, 6, .15, 10)
    d = np.array([.17, .168, .172]) * (.78 + .5 * f)[..., None] * (l ** .3)[..., None]; d += s[..., None] * .10 * (.5 + tr)[..., None] + sw[..., None] * .10 + drag[..., None] * .12; bare = step(f * .45 + g * .4 + tr * .16 + s * .05, .69, .77); d = mix(d, t / lum(t).mean() * .36, bare * .7); sm = np.clip(.44 - .24 * f - .08 * tr + .12 * s, .05, 1) * (1 - bare * .5); hh = np.full((HH, W), .5, np.float32) - bare * .05
    for x in np.arange(0, 8.5, 2.1):                                             # joints between the boards
        for off in (0,): i = int(np.clip(x * px, 2, W - 3)); d[:, i - 2:i + 2] *= .25; hh[:, i - 2:i + 2] -= .4
    for y in np.arange(0, 5.5, 1.35): i = int(np.clip(y * px, 2, HH - 3)); d[i - 2:i + 2] *= .25; hh[i - 2:i + 2] -= .4
    z = np.random.RandomState(4)
    for x in np.arange(.08, 8.4, 2.1 / 4):
        for y in np.arange(.08, 5.4, 1.35 / 2): cx, cy = int(x * px), int(y * px); cv2.circle(d, (cx, cy), 5, (.3, .29, .28), -1, cv2.LINE_AA); cv2.circle(hh, (cx, cy), 5, .3, -1)
    im = Image.new('RGBA', (W, HH), (0, 0, 0, 0)); dr = ImageDraw.Draw(im); P = lambda x, y: (x * px, HH - y * px)       # y: metres from the front edge
    def strip(x0, y0, x1, y1, w, c): a, b = np.array(P(x0, y0)), np.array(P(x1, y1)); v = (b - a) / np.linalg.norm(b - a); n = np.array([-v[1], v[0]]) * w * px / 2; dr.polygon([tuple(a + n), tuple(b + n), tuple(b - n), tuple(a - n)], fill=c)
    old = [(120, 122, 118, 90), (70, 66, 60, 120), (38, 38, 40, 200)]
    for _ in range(46): x, y, an, L = z.rand() * 8.4, z.rand() * 5.4, z.choice([0, 1.57, z.rand() * 3]), z.rand() ** 2 * 1.6 + .12; strip(x, y, x + np.cos(an) * L, y + np.sin(an) * L, .048, old[z.randint(3)])
    for c, x, y in [((232, 90, 150, 235), 4.2, .95), ((240, 220, 50, 235), 1.7, 1.2), ((240, 220, 50, 235), 6.7, 1.2), ((90, 220, 120, 235), 2.3, 2.7), ((240, 240, 235, 235), 6.1, 2.8), ((240, 120, 40, 235), 4.25, 1.02), ((90, 170, 240, 235), 1.2, 1.9)]:            # where things go, every tour another colour
        k = z.rand() * .3; [strip(x - np.cos(k + e) * .11, y - np.sin(k + e) * .11, x + np.cos(k + e) * .11, y + np.sin(k + e) * .11, .024, c) for e in (0, 1.57)]
    for x, y, sx, sy in [(3.1, 3.2, 1, 1), (5.3, 3.2, -1, 1), (3.1, 5.05, 1, -1), (5.3, 5.05, -1, -1)]: strip(x, y, x + .2 * sx, y, .024, (240, 240, 235, 235)); strip(x, y, x, y + .2 * sy, .024, (240, 240, 235, 235))       # corners of the drum riser
    strip(4.2, .5, 4.2, 1.6, .05, (30, 30, 32, 235)); strip(1.1, .25, 7.3, .28, .05, (26, 26, 28, 235)); strip(7.9, .3, 7.9, 5.1, .05, (26, 26, 28, 235)); f1 = font('marker', 46); dr.text(P(4.35, 1.3), 'VOX', font=f1, fill=(240, 236, 220, 210)); strip(6.75, 1.62, 7.05, 1.62, .05, (236, 232, 214, 240)); dr.text(P(6.77, 1.66), 'GTR 2', font=font('marker', 34), fill=(20, 20, 30, 255))
    tp = np.asarray(im).astype(np.float32) / 255; m = tp[..., 3] * np.clip(1.25 - 1.1 * step(g * .6 + s * .5, .5, .72), 0, 1); d = mix(d, tp[..., :3] ** 1.15 * (.8 + .3 * g)[..., None], m); sm = mix(sm[..., None], .32, m)[..., 0]; hh += m * .12
    b = cv2.GaussianBlur(hh, (0, 0), .8); save('stage_top', d, nrm(b + g * .10 + l * .03, 2.6), 1, .5, sm, k4=True)
def pit():
    """12 x 10.5 m of floor that never quite dries."""
    W, HH = 4096, 3584; a = cv2.resize(np.tile(src('hangar_concrete_floor'), (3, 3, 1)), (W, HH), interpolation=cv2.INTER_AREA); l = lum(a) / lum(a).mean(); f = fr(HH, W, 512); g = fr(HH, W, 96); z = np.random.RandomState(6)
    d = np.array([.235, .228, .222]) * (l ** 1.1 * (.72 + .55 * f))[..., None]; s = scratches(HH, W, 5200, 260, 2, .7, 12); sw = cv2.GaussianBlur(scratches(HH, W, 1100, 420, 14, .9, 13), (0, 0), 4); d += s[..., None] * .07 + sw[..., None] * .055; spill = np.zeros((HH, W), np.float32)
    for _ in range(130):
        x, y, r0 = z.randint(W), z.randint(HH), z.rand() ** 3 * 230 + 16; e = np.array([[x + r0 * (1 + .3 * z.randn() * .5) * np.cos(t), y + r0 * (.7 + .3 * z.rand()) * np.sin(t)] for t in np.linspace(0, 6.28, 14)[:-1]], np.int32); k = np.zeros((HH, W), np.uint8); cv2.fillPoly(k, [e], 255); y0, y1, x0, x1 = max(0, y - 400), y + 400, max(0, x - 400), x + 400; c = cv2.GaussianBlur(k[y0:y1, x0:x1].astype(np.float32) / 255, (0, 0), 9); c = step(c + (g[y0:y1, x0:x1] - .5) * .9, .45, .6); spill[y0:y1, x0:x1] = np.maximum(spill[y0:y1, x0:x1], c * (.35 + .65 * z.rand()))
    ring = np.clip(spill - cv2.GaussianBlur(spill, (0, 0), 10), 0, 1); d = d * (1 - .38 * spill)[..., None] - ring[..., None] * .06; gum = np.zeros((HH, W), np.float32)
    for _ in range(420): cv2.circle(gum, (z.randint(W), z.randint(HH)), z.randint(3, 8), float(.4 + .6 * z.rand()), -1, cv2.LINE_AA)
    d = mix(d, np.array([.10, .098, .095]), gum * .8); pol = step(f, .35, .7); sm = np.clip(.30 + .22 * pol + .34 * spill - .2 * sw + (g - .5) * .2 + (l - 1) * .15, .04, .92); save('pit_floor', d, nrm(l * .10 + g * .06 + cv2.GaussianBlur(gum, (0, 0), 1) * .25, 2.2), 1, .5, sm, k4=True)

def tiles(name, tw, th, S, off, col, grout, gw, gloss, var, px=2048, pattern=None, dirt=.3, seed=1):
    """S: metres the picture covers; tw, th: one tile; off: shift of every second row."""
    z = np.random.RandomState(seed); yy, xx = np.mgrid[0:px, 0:px].astype(np.float32) / px * S; ny = np.floor(yy / th).astype(int); x2 = xx + (ny % 2) * off * tw; nx = np.floor(x2 / tw).astype(int); fx = (x2 / tw - nx) * tw; fy = (yy / th - ny) * th; e = np.minimum(np.minimum(fx, tw - fx), np.minimum(fy, th - fy)); g = step(e, gw * .5, gw * .5 + .0022); idx = (nx % round(S / tw)) * 131 + (ny % round(S / th)) * 977; tab = z.rand(200000); v = tab[idx]; f = fr(px, px, 256); h2 = fr(px, px, 32)
    c = np.ones((px, px, 3)) * np.array(col) if pattern is None else pattern(fx / tw, fy / th, nx, ny); c = c * (1 - var + 2 * var * v)[..., None] * (.96 + .08 * h2)[..., None]; gr = np.array(grout) * (.55 + .7 * f)[..., None]; d = mix(gr, c, g); di = step(f * .6 + h2 * .4, .5, .75) * dirt; d = d * (1 - di * .45)[..., None]; crk = scratches(px, px, 5, 500, 2, .3, seed + 40); d -= crk[..., None] * .22
    tilt = (tab[idx + 7] - .5) * (fx - tw / 2) * 3 + (tab[idx + 19] - .5) * (fy - th / 2) * 3; save(name, d, nrm(cv2.GaussianBlur(g, (0, 0), 1.2) * .5 + tilt * 2 + h2 * .012, 2.2), .6 + .4 * g, g, np.clip(g * (gloss - di * .5 - .1 * h2) + .1, 0, 1))
def cement(u, v, nx, ny):
    """Cement tiles, as in half the restaurants of the 20th."""
    a, b, c = np.array([.80, .765, .68]), np.array([.17, .24, .27]), np.array([.62, .36, .25]); x, y = np.abs(u - .5) * 2, np.abs(v - .5) * 2; d = np.ones((*u.shape, 3)) * a; d[(x + y) > 1.28] = b; k = np.hypot(x, y); d[(k < .42)] = c; d[(k < .30)] = a; d[(np.minimum(x, y) < .10) & (np.maximum(x, y) < .85) & (k > .42)] = b; return d
def alltiles():
    tiles('tile_metro', .20, .10, 1.6, .5, (.86, .85, .80), (.42, .40, .36), .003, .86, .05, dirt=.35); tiles('tile_white', .15, .15, 1.5, 0, (.84, .84, .81), (.40, .37, .33), .003, .84, .05, dirt=.45, seed=2); tiles('tile_floor', .20, .20, 1.6, 0, (.40, .385, .36), (.17, .16, .15), .004, .5, .09, dirt=.7, seed=3); tiles('tile_green', .20, .065, 1.3 * 1.2, .5, (.10, .24, .19), (.52, .50, .44), .003, .88, .16, dirt=.2, seed=5)
    tiles('tile_cement', .20, .20, 1.6, 0, (1, 1, 1), (.42, .39, .35), .0015, .5, .05, pattern=cement, dirt=.55, seed=4); tiles('tile_red', .16, .16, 1.6, 0, (.44, .20, .13), (.27, .24, .21), .004, .42, .12, dirt=.6, seed=6)
    px = 2048; yy, xx = np.mgrid[0:px, 0:px] / px * 1.2; u, v = xx % .6, yy % .6; e = np.minimum(np.minimum(u, .6 - u), np.minimum(v, .6 - v)); bar = 1 - step(e, .011, .0125); holes = (noise(px, px, 3) * .6 + noise(px, px, 6) * .4); hh = 1 - step(holes, .66, .74) * .6; st = step(fr(px, px, 400), .60, .72); d = np.ones((px, px, 3)) * np.array([.80, .79, .755]) * (.9 + .1 * hh)[..., None]; d = mix(d, np.array([.60, .50, .36]), st * .55); d *= (1 - .35 * (1 - hh))[..., None]; d = mix(d, np.array([.83, .83, .81]), bar); save('ceil_tile', d, nrm(cv2.GaussianBlur(hh * .3 + bar * .6, (0, 0), 1), 2), 1, .5, .12 + .3 * bar)
def metals():
    px = 2048; br = noise(px, px, 1, 256) * .6 + noise(px, px, 1, 64) * .4; f = fr(px, px, 256); g = fr(px, px, 40); s = scratches(px, px, 700, 300, 1, .5, 21); pr = step(fr(px, px, 90), .52, .72)
    save('steel', np.ones((px, px, 3)) * np.array([.60, .60, .59]) * (.92 + .14 * br)[..., None] + s[..., None] * .06, nrm(br * .05, 1), 1, .5, np.clip(.72 + .1 * (br - .5) - .2 * pr - .15 * s, 0, 1), 1.); z = np.random.RandomState(9); P = z.rand(700, 2) * px; P = np.concatenate([P + np.array([i, j]) * px for i in (-1, 0, 1) for j in (-1, 0, 1)]); k = cv2.flann_Index(P.astype(np.float32), dict(algorithm=1, trees=1)); yy, xx = np.mgrid[0:px:4, 0:px:4]; i, _ = k.knnSearch(np.stack([xx.ravel(), yy.ravel()], 1).astype(np.float32), 1, params=dict(checks=32)); v = np.random.RandomState(2).rand(700)[i[:, 0] % 700].reshape(px // 4, px // 4).astype(np.float32); v = cv2.resize(v, (px, px)); save('galva', np.ones((px, px, 3)) * np.array([.50, .51, .52]) * (.82 + .3 * v)[..., None] * (.85 + .25 * f)[..., None], nrm(g * .1, 1), 1, .5, np.clip(.42 + .16 * v - .2 * f, 0, 1), 1.)
    b = step(noise(px, px, 7) * .5 + noise(px, px, 4) * .5, .45, .6); d = np.array([.155, .155, .16]) * (.85 + .3 * f)[..., None] + s[..., None] * .22 + scratches(px, px, 60, 500, 5, .2, 22)[..., None] * .10; save('case', d, nrm(cv2.GaussianBlur(b, (0, 0), 1), .8), 1, .5, np.clip(.42 - .15 * f, 0, 1)); worn = step(g * .6 + f * .4, .60, .68); d = mix(np.array([.16, .158, .16]) * (.85 + .3 * f)[..., None], np.array([.46, .45, .44]), worn); d = mix(d, np.array([.34, .19, .11]), step(g, .66, .74) * .5); save('blk_metal', d, nrm(worn * -.2 + g * .15, 1.2), 1, .5, .42 + .12 * worn, worn * .8)
def floors():
    a = src('linoleum_brown'); l = lum(a) / lum(a).mean(); n = src('linoleum_brown', '_n'); m = src('linoleum_brown', '_m'); h, w = l.shape; f = fr(h, w, 400); g = fr(h, w, 64); s = scratches(h, w, 420, 260, 2, .6, 31); sc = cv2.GaussianBlur(scratches(h, w, 90, 260, 9, .9, 32), (0, 0), 2); d = np.array([.42, .435, .41]) * (l ** 1.5 * (.75 + .45 * f))[..., None] - sc[..., None] * .20 - s[..., None] * .06; save('lino_grey', d, n, m[..., 1], .5, np.clip(.56 - .28 * f - .2 * sc, .1, 1))
    a = src('terry_cloth'); l = lum(a) / lum(a).mean(); save('towel', np.repeat((.82 * l ** 2)[..., None], 3, 2), src('terry_cloth', '_n'), 1, .5, .08); a = src('velour_velvet'); a = a[:int(a.shape[0] * .96)]; l = lum(a) / lum(a).mean(); f = fr(*l.shape, 300); d = np.repeat((.55 * l ** 1.6 * (.8 + .4 * f))[..., None], 3, 2); cv2.imwrite(T + 'velvet_d.jpg', (np.clip(d, 0, 1) * 255).astype(np.uint8)); save('velvet', d, src('velour_velvet', '_n')[:l.shape[0]], 1, .5, .12)
    px = 1024; c = noise(px, px, 5) * .5 + noise(px, px, 3) * .5; save('cork', np.array([.66, .47, .30]) * (.62 + .7 * c)[..., None], nrm(c * .2, 1), 1, .5, .15); n1 = fr(px, px, 128); pp = np.array([.70, .69, .66]) * (.95 + .08 * n1)[..., None]; save('paint', pp / pp.mean() * .8, nrm(fr(px, px, 12, .8, 3) * .12, 1), 1, .5, np.clip(.5 + .2 * (n1 - .5), 0, 1))
if __name__ == '__main__':
    for f in (bricks, plasters, plywork, stage, pit, alltiles, metals, floors):
        if len(sys.argv) < 2 or f.__name__ in sys.argv[1:]: f()
