#!/usr/bin/env python3
"""Packs the surfaces that grounds_fetch.sh brought (Tools/Sites/tmp/raw) into Assets/DS/Art/Sites/Grounds/Tex: _d colour, _n bumps, _m (metal, occlusion, height, smoothness),
draws the twigs of the bare trees, and measures the mean colour of every picture the grounds use (grounds_means.json). Needs PIL and numpy."""
import glob, json, math, os, random, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
H = os.path.dirname(os.path.abspath(__file__)); O = H + '/../../Assets/DS/Art/Sites/Grounds/Tex/'; os.makedirs(O, exist_ok=True); os.makedirs(O + '../Cards', exist_ok=True); SMALL = ('bark_platanus', 'container_side', 'gravel_floor_02')
for f in sorted(glob.glob(H + '/tmp/raw/*_d.jpg')):
    i = os.path.basename(f)[:-6]
    if os.path.exists(O + i + '_m.png'): continue
    s = 1024 if i in SMALL else 2048; Image.open(f).convert('RGB').resize((s, s), Image.LANCZOS).save(O + i + '_d.jpg', quality=86); Image.open(f[:-6] + '_n.jpg').convert('RGB').resize((s, s), Image.LANCZOS).save(O + i + '_n.jpg', quality=86)
    a = np.asarray(Image.open(f[:-6] + '_a.jpg').convert('RGB').resize((1024, 1024), Image.BOX)); h = np.asarray(Image.open(f[:-6] + '_h.png')).astype(float); h = h[..., 0] if h.ndim == 3 else h; lo, hi = np.percentile(h, (1, 99)); h = np.clip((h - lo) / max(hi - lo, 1) * 255, 0, 255).astype(np.uint8); h = np.asarray(Image.fromarray(h).resize((1024, 1024), Image.BOX))
    Image.fromarray(np.dstack([a[..., 2], a[..., 0], h, 255 - a[..., 1]]).astype(np.uint8), 'RGBA').save(O + i + '_m.png', compress_level=9); print(i)
# ---- twigs: four sprays on one sheet, drawn as branching lines, black on nothing. Buds on two of them
def spray(d, x, y, a, l, w, r, bud, depth=0):
    n = 9
    for k in range(n):
        a += r.uniform(-.16, .16) - .02 * math.cos(a); x2, y2 = x + math.cos(a) * l / n, y + math.sin(a) * l / n; ww = max(1.6, w * (1 - k / n * .75)); c = r.randint(38, 66); d.line((x, y, x2, y2), fill=(c + 14, c + 4, c - 6, 255), width=int(round(ww))); x, y = x2, y2
        if k > 0 and l > 46 and r.random() < (.95 if depth < 1 else .62): spray(d, x, y, a + r.choice((-1, 1)) * r.uniform(.45, .95), l * r.uniform(.34, .58), ww * .66, r, bud, depth + 1)
        if bud and depth > 0 and r.random() < .55: q = r.uniform(3, 6.5); g = r.randint(0, 40); d.ellipse((x - q, y - q * 1.3, x + q, y + q * 1.3), fill=(92 + g, 112 + g, 40, 255))
if not os.path.exists(O + '../Cards/twigs_d.png') or 'twigs' in sys.argv:
    im = Image.new('RGBA', (2048, 2048), (58, 48, 38, 0)); d = ImageDraw.Draw(im)
    for i in range(4): t = Image.new('RGBA', (1024, 1024), (58, 48, 38, 0)); r = random.Random(20 + i); [spray(ImageDraw.Draw(t), 512 + q * 10, 1018, -math.pi / 2 + q * .42 + r.uniform(-.1, .1), 760 - abs(q) * 130, 11, r, i > 1) for q in (-1, 0, 1)]; im.paste(t, (i % 2 * 1024, i // 2 * 1024))
    a = np.asarray(im).copy(); a[..., 3] = np.asarray(im.getchannel('A').filter(ImageFilter.GaussianBlur(.7))); im = Image.fromarray(a).resize((1024, 1024), Image.LANCZOS); a = np.asarray(im).copy(); a[..., 3] = np.clip(a[..., 3].astype(float) * 1.5, 0, 255); im = Image.fromarray(a); im.save(O + '../Cards/twigs_d.png', compress_level=9); v = Image.new('RGB', im.size, (170, 180, 190)); v.paste(im, (0, 0), im); v.save(H + '/tmp/twigs.jpg')
# ---- mean colours, linear
M = {}
for g in glob.glob(O + '*_d.*') + glob.glob(H + '/../../Assets/DS/Art/Venue/Tex/*_d.*'):
    if g.endswith('.meta'): continue
    a = np.asarray(Image.open(g).convert('RGB').resize((128, 128), Image.BOX)).astype(float) / 255; M[os.path.basename(g).rsplit('_d.', 1)[0]] = [round(float(x), 5) for x in np.where(a <= .04045, a / 12.92, ((a + .055) / 1.055) ** 2.4).reshape(-1, 3).mean(0)]
json.dump(M, open(H + '/grounds_means.json', 'w'), indent=0); print(len(M), 'measured'); os.system('du -sh ' + O)
