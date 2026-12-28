#!/usr/bin/env python3
"""Pictures for the gear: wood, laminate, cymbals, drum heads, stencils, stickers, screens. All drawn here."""
import os, glob, math, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from scipy.ndimage import gaussian_filter as G, map_coordinates
O = os.environ.get('DS_TEX', '/home/claude/show/pack/Assets/DS/Art/Show/Tex'); os.makedirs(O, exist_ok=True); r = np.random.default_rng(5)
F = [f for f in glob.glob('/usr/share/fonts/**/*.ttf', recursive=True) + glob.glob('/usr/share/fonts/**/*.otf', recursive=True)]
def font(k, size):
    for w in k: 
        for f in F:
            if w in os.path.basename(f): return ImageFont.truetype(f, size)
    return ImageFont.truetype(F[0], size)
BOLD = ['LiberationSansNarrow-Bold.', 'DejaVuSansCondensed-Bold.', 'LiberationSans-Bold.', 'DejaVuSans-Bold.']; SER = ['LiberationSerif-Bold.', 'DejaVuSerif-Bold.']; MONO = ['LiberationMono-Bold.', 'DejaVuSansMono-Bold.']; HAND = ['Caveat', 'Chilanka', 'DejaVuSans-Oblique', 'LiberationSans-Italic']
def noise(n, *s, w=None): x = sum((w[i] if w else 1) * (lambda g: (g - g.mean()) / g.std())(G(r.normal(size=(n, n)), k, mode='wrap')) for i, k in enumerate(s)); return x / x.std()
def rgb(a, n): Image.fromarray((np.clip(a, 0, 1) * 255).astype('u1')).save(f'{O}/{n}'); 
def normal(h, k, n): dx = (np.roll(h, -1, 1) - np.roll(h, 1, 1)) * k; dy = (np.roll(h, -1, 0) - np.roll(h, 1, 0)) * k; z = np.ones_like(h); L = np.sqrt(dx * dx + dy * dy + 1); rgb(np.stack([-dx / L, dy / L, z / L], 2) * .5 + .5, n)
def mask(metal, ao, smooth, n): rgb(np.stack([metal * np.ones_like(smooth), ao * np.ones_like(smooth), np.zeros_like(smooth), smooth], 2), n)
def scratches(n, k, lo=20, hi=260, a=1.):
    im = Image.new('L', (n, n), 0); d = ImageDraw.Draw(im)
    for _ in range(k): x, y = r.uniform(0, n, 2); t = r.uniform(0, 6.3); L = r.uniform(lo, hi); d.line([(x, y), (x + math.cos(t) * L, y + math.sin(t) * L)], fill=int(r.uniform(40, 255) * a), width=1 if r.random() < .9 else 2)
    return np.asarray(im.filter(ImageFilter.GaussianBlur(.6)), float) / 255
N = 1024
# laminate of a case, two metres of life in one metre: scuffs, dust in the corners, tape glue
s = scratches(N, 260) + .6 * np.clip(noise(N, 3, 18) - 1.3, 0, 1); d = .5 + .5 * np.clip(noise(N, 60), -1, 1); c = .020 + .006 * d + .10 * s * .7; rgb(np.stack([c * 1.0, c * 1.0, c * 1.04], 2) ** (1 / 2.2), 'lam_d.png'); mask(0, 1, np.clip(.55 - .28 * s - .10 * d + .03 * noise(N, 1), 0, 1), 'lam_m.png'); normal(G(r.normal(size=(N, N)), 1.2, mode='wrap') + s * .4, 1.2, 'lam_n.png')
# painted plywood of loudspeakers: hammered texture paint
h = noise(N, 2.2); c = .022 + .05 * np.clip(scratches(N, 90) + np.clip(noise(N, 2, 9) - 2, 0, 1), 0, 1); rgb(np.stack([c, c, c * 1.03], 2) ** (1 / 2.2), 'paint_d.png'); normal(h, .28, 'paint_n.png'); mask(0, 1, np.clip(.36 + .05 * h, 0, 1), 'paint_m.png')
# figured maple under a green stain, and the plain wood of the back and the neck
yy, xx = np.mgrid[0:N, 0:N] / N; w = noise(N, 40, 14); lines = np.sin((yy * 9 + w * .55 + xx * 2) * 6.28 * 2); fig = noise(N, 5, 26, w=[.6, 1]); k = np.clip(.5 + .22 * fig + .16 * lines, 0, 1)[..., None]; knots = np.clip(noise(N, 9, 34) - 1.5, 0, 1)[..., None]; burl = (1 - k) * np.array([.004, .022, .018]) + k * np.array([.035, .19, .125]); burl = burl * (1 - knots * .8); rgb(burl ** (1 / 2.2), 'burl_d.png'); mask(0, 1, .86 + 0 * xx, 'burl_m.png')
def wood(n, a, b, f, wob=.35): v = np.sin((xx * f + G(r.normal(size=(N, N)), (120, 5), mode='wrap') * 40 * wob) * 6.28) * .5 + .5; fine = G(r.normal(size=(N, N)), (30, .7), mode='wrap'); fine /= fine.std(); q = np.clip(v * .6 + .2 + fine * .10, 0, 1)[..., None]; rgb((np.array(a) * (1 - q) + np.array(b) * q) ** (1 / 2.2), n); return q[..., 0]
q = wood('maple_d.png', (.38, .22, .10), (.60, .40, .21), 7); mask(0, 1, .45 + .1 * q, 'maple_m.png'); q = wood('wood_d.png', (.17, .075, .03), (.33, .17, .075), 9); mask(0, 1, .4 + .1 * q, 'wood_m.png'); q = wood('ebony_d.png', (.010, .007, .006), (.038, .024, .017), 14); mask(0, 1, .30 + .12 * q, 'ebony_m.png'); q = wood('ply_d.png', (.33, .20, .10), (.52, .35, .19), 5); mask(0, 1, .2 + .1 * q, 'ply_m.png')
# cymbals: lathe grooves, hammer marks, stick marks, old fingers
def cym(n, base, dark, seed):
    x, y = (xx - .5) * 2, (yy - .5) * 2; R = np.hypot(x, y); A = np.arctan2(y, x); g = np.interp(R * 700, np.arange(1500), G(r.normal(size=1500), .7)); g /= g.std(); ham = np.zeros((N, N))
    for _ in range(420): a, q = r.uniform(0, 6.28), r.uniform(.22, .97); cx, cy = (.5 + math.cos(a) * q / 2) * N, (.5 + math.sin(a) * q / 2) * N; j, i = int(cx), int(cy); s = 26; X0, X1, Y0, Y1 = max(0, j - s), min(N, j + s), max(0, i - s), min(N, i + s); ham[Y0:Y1, X0:X1] += np.exp(-(((np.mgrid[Y0:Y1, X0:X1][0] - cy) ** 2 + (np.mgrid[Y0:Y1, X0:X1][1] - cx) ** 2) / 90)) * r.uniform(.4, 1)
    pat = np.clip(noise(N, 8, 60) * .5 + .3, 0, 1); sect = .5 + .5 * np.sin(A * 2 + 1.1); c = np.array(base) * (1 + .10 * g[..., None]) * (1 - .35 * pat[..., None]) + np.array(dark) * pat[..., None] * .3; c *= (.86 + .2 * sect[..., None]); mk = scratches(N, 60, 6, 30); c = c * (1 - .5 * mk[..., None]); rgb(np.clip(c, 0, 1) ** (1 / 2.2), n + '_d.png'); mask(1, 1, np.clip(.70 - .10 * np.abs(g) - .25 * pat - .3 * mk, 0, 1), n + '_m.png'); normal(g * .5 + ham * 2.2, .55, n + '_n.png')
cym('brass', (.78, .56, .24), (.25, .13, .04), 1); cym('bronze', (.52, .34, .15), (.14, .08, .03), 2)
# heads: coated snare worn in the middle, clear-ish toms, black front head with a port and an emblem
x, y = (xx - .5) * 2, (yy - .5) * 2; R = np.hypot(x, y)
def head(n, wear, col): marks = G((r.random((N, N)) > .9993).astype(float), 3) * 90 * np.exp(-(R / .45) ** 2); w = np.clip(np.exp(-(R / .34) ** 2) * wear * (.7 + .3 * noise(N, 14)) + marks * .35, 0, 1); c = np.array(col) * (1 - .55 * w[..., None]) - .03 * noise(N, 2, 50)[..., None] * .3; rgb(np.clip(c, 0, 1) ** (1 / 2.2), n + '_d.png'); mask(0, 1, np.clip(.38 + .3 * w, 0, 1), n + '_m.png')
head('snarehead', .75, (.74, .73, .69)); head('head', .35, (.66, .66, .64))
im = Image.new('RGB', (N, N), (13, 13, 14)); dr = ImageDraw.Draw(im); C = N // 2
def emblem(dr, cx, cy, s, col, w):                                              # our own sign: a door, half open, in a ring of ticks
    for i in range(60): a = i / 60 * 6.283; r0 = s * (.90 if i % 5 else .82); dr.line([(cx + math.cos(a) * r0, cy + math.sin(a) * r0), (cx + math.cos(a) * s, cy + math.sin(a) * s)], fill=col, width=max(1, w // 2))
    dr.line([(cx - s * .28, cy + s * .55), (cx - s * .28, cy - s * .55), (cx + s * .28, cy - s * .55), (cx + s * .28, cy + s * .55)], fill=col, width=w); dr.polygon([(cx - s * .28, cy - s * .55), (cx + s * .08, cy - s * .38), (cx + s * .08, cy + s * .70), (cx - s * .28, cy + s * .55)], outline=col, width=w); dr.ellipse([cx - s * .02, cy + s * .10, cx + s * .04, cy + s * .16], fill=col)
    for k in range(5): dr.line([(cx + s * .34 + k * s * .06, cy - s * (.45 - k * .06)), (cx + s * .34 + k * s * .06, cy + s * (.45 - k * .06))], fill=col, width=max(1, w // 3))
emblem(dr, C, C, 330, (188, 184, 172), 13); dr.ellipse([C + 170, C + 190, C + 300, C + 320], fill=(2, 2, 2), outline=(70, 70, 70), width=6); a = np.asarray(im, float) / 255; a = np.clip(a * (.9 + .06 * noise(N, 2, 30)[..., None]), 0, 1); rgb(a, 'kickhead_d.png'); mask(0, 1, .5 + 0 * R, 'kickhead_m.png')
# rug
t = np.zeros((N, N, 3)) + np.array([.075, .018, .016]); im = Image.fromarray((t * 255).astype('u1')); dr = ImageDraw.Draw(im); P = [(110, 74, 48), (22, 26, 40), (92, 20, 18), (128, 96, 62)]
for k, col in enumerate(P): e = 26 + k * 22; dr.rectangle([e, e, N - e, N - e], outline=col, width=9)
for i in range(-3, 4):
    for j in range(-3, 4):
        cx, cy = C + i * 118, C + j * 118; s = 46 if (i + j) % 2 else 30; dr.polygon([(cx, cy - s), (cx + s, cy), (cx, cy + s), (cx - s, cy)], outline=P[(i + j) % 4], width=7); dr.polygon([(cx, cy - s // 2), (cx + s // 2, cy), (cx, cy + s // 2), (cx - s // 2, cy)], fill=P[(i * j) % 4])
a = np.asarray(im.filter(ImageFilter.GaussianBlur(1.2)), float) / 255; f = noise(N, .8); a = np.clip(a * (.8 + .16 * f[..., None]) * (.72 + .2 * np.clip(noise(N, 70), -1, 1)[..., None]) + .02 * np.clip(noise(N, 6) - 1.4, 0, 1)[..., None], 0, 1); rgb(a, 'rug_d.png'); normal(f, .5, 'rug_n.png'); mask(0, 1, .06 + 0 * R, 'rug_m.png')
# perforated steel over loudspeakers (tiles every quarter of a metre)
n = 512; Y, X = np.mgrid[0:n, 0:n]; p = 32; gx = (X + (Y // (p // 2) % 2) * (p // 2)) % p - p / 2; gy = Y % (p // 2) - p / 4; hole = np.clip(5.6 - np.hypot(gx * .5, gy), 0, 1) if False else np.clip((6.2 - np.hypot(np.minimum(np.abs((X % 32) - 8), np.abs((X % 32) - 24)) * 1.0, ((Y + ((X % 32) > 15) * 8) % 16) - 8)) / 1.5, 0, 1); c = .045 * (1 - hole) + .003; rgb(np.stack([c] * 3, 2) ** (1 / 2.2), 'grillecloth_d.png'); mask(.6, 1, np.clip(.45 * (1 - hole), 0, 1), 'grillecloth_m.png'); normal(-hole, .8, 'grillecloth_n.png'); rgb(np.stack([c * 2] * 3, 2) ** (1 / 2.2), 'grille_d.png'); mask(1, 1, .5 * (1 - hole), 'grille_m.png'); normal(-hole, .8, 'grille_n.png')
# stencils: two lines of words in each cell of a four by four sheet
W = [('BACKLINE 03', 'STAGE LEFT'), ('HALF 11', 'PEDALS + SPARES'), ('CABLE', 'XLR / POWER'), ('DRUMS 1/2', 'HEAVY  4 PEOPLE'), ('MERCH', 'FRONT OF HOUSE'), ('GTR 8 STR', 'DROP E  SPARE'), ('MICS / DI', 'COUNT THEM'), ('FLOOR PKG', 'HOT  WAIT 10 MIN'), ('GUITARS', 'THIS SIDE UP'), ('RACK A', 'DO NOT STACK'), ('TOOLS', 'ASK DYL')]
S = 2048; im = Image.new('L', (S, S), 0); dr = ImageDraw.Draw(im)
for u, (a, b) in enumerate(W):
    for k, tx in enumerate((a, b)):
        x0, y0 = (u % 4) * 512, (u // 4) * 512 + k * 256; z = 150
        while True:
            f = font(BOLD, z); bb = dr.textbbox((0, 0), tx, font=f)
            if bb[2] - bb[0] < 470 and bb[3] - bb[1] < 190: break
            z -= 6
        dr.text((x0 + 256 - (bb[2] + bb[0]) / 2, y0 + 128 - (bb[3] + bb[1]) / 2), tx, font=f, fill=255)
        for q in range(4): cx = x0 + 60 + q * 130 + r.integers(-20, 20); dr.line([(cx, y0), (cx, y0 + 255)], fill=0, width=6)           # bridges of the stencil
a = np.asarray(im, float) / 255; w = np.tile(noise(1024, 2, 14), (2, 2)); al = np.clip(a * (1.15 - .55 * np.clip(w, -.2, 2)), 0, 1); over = G(a, 9) * .10 * (np.tile(noise(1024, 1.), (2, 2)) > .4); al = np.clip(al + over, 0, 1); rgb(np.dstack([np.full((S, S, 3), .74), al]), 'stencil_d.png')
# stickers and passes, sixteen of them, from bands that do not exist
im = Image.new('RGBA', (S, S), (0, 0, 0, 0)); dr = ImageDraw.Draw(im); T = [('NULLE PART', 0), ('Vesper Rot', 1), ('HALTE FROIDE', 2), ('grand vide', 3), ('OTTER KING', 0), ('PLASTER\nSAINTS', 1), ('ACCESS\nALL AREAS', 4), ('LOCAL\nCREW', 4), ('SALT\nMARROW', 2), ('KIOSQUE', 3), ('i <3 load-out', 5), ('Dead\nSwimmers', 1), ('MOTORWAY\nCHAPEL', 0), ('ta gueule\non joue', 5), ('LUNDI\nNOIR', 2), ('ask me about\nmy back', 5)]; CO = [((225, 220, 205), (15, 15, 15)), ((18, 18, 20), (215, 60, 40)), ((236, 190, 40), (20, 18, 14)), ((40, 70, 95), (235, 232, 220)), ((190, 40, 35), (245, 240, 230)), ((240, 238, 230), (30, 60, 160))]
for i, (tx, st) in enumerate(T):
    x0, y0 = (i % 4) * 512, (i // 4) * 512; bg, fg = CO[(i * 5 + st) % 6]; sh = i % 4; box = [x0 + 24, y0 + (24 if sh in (0, 2) else 110), x0 + 488, y0 + (488 if sh in (0, 2) else 402)]
    (dr.ellipse if sh == 2 else dr.rounded_rectangle)(box, fill=bg + (255,), **({} if sh == 2 else dict(radius=26))); z = 130; kf = [BOLD, SER, BOLD, SER, BOLD, HAND][st]
    while True:
        f = font(kf, z); bb = dr.multiline_textbbox((0, 0), tx, font=f, spacing=6, align='center')
        if bb[2] - bb[0] < (330 if sh == 2 else 410) and bb[3] - bb[1] < 250: break
        z -= 6
    dr.multiline_text((x0 + 256 - (bb[0] + bb[2]) / 2, y0 + 256 - (bb[1] + bb[3]) / 2 + (40 if sh == 0 else 0)), tx, font=f, fill=fg + (255,), align='center', spacing=6)
    if sh == 0: emblem(dr, x0 + 256, y0 + 118, 62, fg + (255,), 5)
a = np.asarray(im, float) / 255; w = np.tile(noise(1024, 3, 20), (2, 2)); torn = np.clip((w - 1.75) * 3, 0, 1); a = a.copy(); a[..., :3] = np.clip(a[..., :3] * (.86 + .07 * w[..., None]) + torn[..., None] * .3, 0, 1); a[..., 3] *= 1 - np.clip((w - 2.1) * 6, 0, 1); rgb(a, 'sticker_d.png')
# faces of the rack units: sixteen heights of one unit
RW, RH = 2048, 1488; im = Image.new('RGB', (RW, RH), (16, 17, 19)); e = Image.new('RGB', (RW, RH), 0); dr, de = ImageDraw.Draw(im), ImageDraw.Draw(e); H = RH // 16
def yb(f): return RH - (f) * H                                                    # row f counts from the bottom
def modeller(f, hue): y1 = yb(f); y0 = y1 - 3 * H; dr.rectangle([0, y0, RW, y1], fill=(26, 27, 30)); de.rectangle([560, y0 + 40, 1180, y1 - 40], fill=hue); [de.rectangle([580 + i * 98, y0 + 90, 660 + i * 98, y0 + 170], outline=(200, 220, 230), width=4) for i in range(6)]; de.text((585, y0 + 45), '03A  COLD START  RHY', font=font(BOLD, 36), fill=(230, 240, 245)); [dr.ellipse([1260 + i * 110, y0 + 90, 1340 + i * 110, y0 + 170], fill=(52, 54, 58), outline=(90, 92, 96), width=4) for i in range(6)]; [de.ellipse([120 + (i % 4) * 90, y0 + 60 + (i // 4) * 90, 150 + (i % 4) * 90, y0 + 90 + (i // 4) * 90], fill=(20, 180, 90) if i % 3 else (190, 60, 20)) for i in range(8)]
modeller(0, (8, 40, 60)); modeller(4, (52, 26, 8))
for f, k in ((3, 'vent'), (7, 'rx'), (8, 'rx'), (9, 'io'), (10, 'pwr'), (11, 'net')):
    y1 = yb(f); y0 = y1 - H; dr.rectangle([0, y0, RW, y1], fill=(20, 21, 23)); dr.line([(0, y0), (RW, y0)], fill=(4, 4, 4), width=3)
    if k == 'vent': [dr.line([(200 + i * 40, y0 + 20), (200 + i * 40, y1 - 20)], fill=(3, 3, 3), width=14) for i in range(42)]
    elif k == 'rx':
        for q in (0, 1): X0 = 200 + q * 900; de.rectangle([X0, y0 + 18, X0 + 330, y1 - 18], fill=(10, 46, 30)); de.text((X0 + 14, y0 + 20), '606.425', font=font(MONO, 44), fill=(120, 255, 170)); [de.rectangle([X0 + 380 + i * 22, y0 + 30, X0 + 394 + i * 22, y1 - 30], fill=(30, 200, 60) if i < 7 else (60, 40, 10)) for i in range(10)]
    elif k == 'io': [dr.ellipse([140 + i * 110, y0 + 14, 140 + i * 110 + 64, y0 + 78], fill=(5, 5, 5), outline=(120, 120, 122), width=5) for i in range(16)]
    elif k == 'pwr': de.rectangle([300, y0 + 20, 520, y1 - 20], fill=(60, 6, 4)); de.text((312, y0 + 18), '231 V', font=font(MONO, 50), fill=(255, 60, 40)); [de.ellipse([700 + i * 120, y0 + 34, 724 + i * 120, y0 + 58], fill=(240, 120, 20)) for i in range(8)]
    else: [(dr.rectangle([160 + i * 90, y0 + 22, 220 + i * 90, y1 - 22], fill=(4, 4, 4), outline=(70, 70, 70), width=3), de.rectangle([164 + i * 90, y0 + 14, 176 + i * 90, y0 + 22], fill=(40, 220, 60))) for i in range(18)]
im.save(O + '/rackface_d.png'); e.filter(ImageFilter.GaussianBlur(1)).save(O + '/rackface_e.png')
# laptop with the tracks, desk screen with the channels, keys
im = Image.new('RGB', (1024, 640), (14, 16, 18)); dr = ImageDraw.Draw(im); cols = [(196, 84, 52), (210, 150, 50), (80, 150, 90), (60, 120, 170), (130, 90, 160), (170, 170, 170)]; names = ['CLICK', 'CUES', 'SUB', 'PADS', 'SEQ', 'GTR TRK', 'VOX FX', 'LX CODE']
for i, nme in enumerate(names):
    y0 = 60 + i * 66; dr.rectangle([0, y0, 150, y0 + 62], fill=(32, 35, 38)); dr.text((12, y0 + 18), nme, font=font(BOLD, 22), fill=(200, 205, 208)); X0 = 156
    while X0 < 1010: L = int(r.uniform(40, 190)); col = cols[i % 6]; dr.rectangle([X0, y0 + 2, min(1020, X0 + L), y0 + 60], fill=tuple(int(c * .55) for c in col)); [dr.line([(xx_, y0 + 31 - a_), (xx_, y0 + 31 + a_)], fill=col) for xx_, a_ in ((q, r.uniform(2, 26)) for q in range(X0 + 3, min(1018, X0 + L - 2), 3))]; X0 += L + (0 if r.random() < .6 else int(r.uniform(20, 120)))
dr.rectangle([0, 0, 1024, 54], fill=(26, 28, 31)); dr.text((14, 12), '01 COLD START   178.0   4/4   00:00:12:08', font=font(MONO, 26), fill=(240, 180, 60)); dr.line([(430, 54), (430, 600)], fill=(255, 255, 255), width=2); im.save(O + '/screen_daw_e.png')
im = Image.new('RGB', (1024, 512), (8, 12, 14)); dr = ImageDraw.Draw(im)
for i in range(16): X0 = 8 + i * 63; dr.rectangle([X0, 8, X0 + 58, 60], fill=cols[(i // 3) % 6]); dr.text((X0 + 4, 20), ['KICK', 'KICK2', 'SN T', 'SN B', 'HAT', 'TOM1', 'TOM2', 'FLOOR', 'OH L', 'OH R', 'BASS', 'GTR L', 'GTR R', 'TRK', 'VOX', 'AMB'][i], font=font(BOLD, 18), fill=(10, 10, 10)); f_ = [(X0 + t_ * 5.6, 190 - 40 * math.sin(t_ * (.4 + i * .05)) * math.exp(-t_ * .1)) for t_ in range(11)]; dr.rectangle([X0, 90, X0 + 58, 270], outline=(50, 60, 66)); dr.line(f_, fill=(90, 210, 220), width=3); m = int(r.uniform(40, 190)); dr.rectangle([X0 + 20, 500 - m, X0 + 38, 500], fill=(60, 200, 90)); dr.rectangle([X0 + 20, 300, X0 + 38, 330], fill=(70, 20, 14))
im.save(O + '/screen_desk_e.png'); im = Image.new('RGB', (512, 256), (120, 122, 126)); dr = ImageDraw.Draw(im); [dr.rounded_rectangle([10 + i * 38, 10 + j * 38, 43 + i * 38, 43 + j * 38], radius=5, fill=(18, 18, 20)) for i in range(13) for j in range(4)]; dr.rounded_rectangle([150, 172, 362, 250], radius=6, fill=(104, 106, 110)); im.save(O + '/keys_d.png')
# prints: the front of a shirt (light ink, transparent), a poster, a set list, a price list
im = Image.new('RGBA', (1024, 1024), (0, 0, 0, 0)); dr = ImageDraw.Draw(im); emblem(dr, 512, 430, 340, (226, 220, 205, 255), 14); [dr.text((512 - dr.textlength(tx, font=font(SER, z)) / 2, y_), tx, font=font(SER, z), fill=(226, 220, 205, 255)) for tx, z, y_ in (('NOBODY KNOWS WHAT DAY IT IS', 52, 830), ('european tour  winter', 38, 900))]; a = np.asarray(im, float) / 255; a = a.copy(); a[..., 3] *= np.clip(1.1 - .35 * np.clip(noise(1024, 2, 9), 0, 3), 0, 1); rgb(a, 'print_d.png')
im = Image.new('RGB', (768, 1024), (228, 222, 206)); dr = ImageDraw.Draw(im); y_ = 40
for tx, z in (('SHIRT   25', 92), ('LONGSLEEVE   35', 74), ('HOODIE   55', 92), ('VINYL   28', 92), ('CD   12', 80), ('TOTE   12', 80), ('PATCH / STICKERS   5', 58), ('POSTER SIGNED   10', 58), ('CARD YES  /  CB OUI', 50)): dr.text((50 + r.integers(-6, 6), y_), tx, font=font(HAND + BOLD, z), fill=(20, 20, 26)); y_ += z + 26
im.save(O + '/paper_d.png'); im = Image.new('RGB', (512, 724), (232, 230, 224)); dr = ImageDraw.Draw(im); [dr.text((30, 24 + i * 60), tx, font=font(BOLD, 44), fill=(14, 14, 14)) for i, tx in enumerate(('(TAPE)', 'COLD START', 'HALF LIGHT', 'SLOW GLASS', 'CARGO', '-- talk, short --', 'OLD NEW YEAR', 'KEROSENE', 'QUIET ONE', 'NO SIGNAL', '', '(maybe) BRIDGE'))]; im.save(O + '/setlist_d.png')
im = Image.new('RGB', (2048, 1024), (9, 9, 10)); dr = ImageDraw.Draw(im); emblem(dr, 1024, 512, 430, (196, 190, 174), 17); a = np.asarray(im, float) / 255; w = np.tile(noise(1024, 2, 12), (1, 2)); m_ = a.mean(2, keepdims=True) > .2; a = np.clip(a * np.where(m_, np.clip(1.05 - .22 * np.clip(w[..., None], 0, 3), .25, 1), 1) + .006 * w[..., None], 0, 1); rgb(a, 'banner_d.png')
print(sorted(os.listdir(O)))
