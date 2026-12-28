#!/usr/bin/env python3
"""Everything printed or scribbled on the bus: the driver's notes, stickers of invented bands, laminates, set lists, labels. One picture, plus prints.json saying where each thing is
(u0, v0, u1, v1, width and height in metres). Run with ~/vibecoding/Pave/Tools/.venv/bin/python."""
import json, math, os, random
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
P = os.path.realpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../..')); O = P + '/Assets/DS/Art/Set/BusTex/4k/bus_print'
S1, S2 = '/System/Library/Fonts/', '/System/Library/Fonts/Supplemental/'
FT = dict(pen=S1 + 'MarkerFelt.ttc', note=S1 + 'Noteworthy.ttc', hand=S2 + 'Bradley Hand Bold.ttf', chalk=S2 + 'Chalkduster.ttf', impact=S2 + 'Impact.ttf', din=S2 + 'DIN Condensed Bold.ttf', dina=S2 + 'DIN Alternate Bold.ttf', futura=S2 + 'Futura.ttc', helv=S1 + 'HelveticaNeue.ttc', rock=S2 + 'Rockwell.ttc', phos=S2 + 'Phosphate.ttc', type=S2 + 'AmericanTypewriter.ttc', mono=S1 + 'Menlo.ttc', cour=S2 + 'Courier New Bold.ttf', didot=S2 + 'Didot.ttc', brush=S2 + 'Brush Script.ttf', sign=S2 + 'SignPainter.ttc', black=S2 + 'Arial Black.ttf', narrow=S2 + 'Arial Narrow Bold.ttf', arial=S2 + 'Arial Bold.ttf', copper=S2 + 'Copperplate.ttc', herc=S2 + 'Herculanum.ttf', luminari=S2 + 'Luminari.ttf', trat=S2 + 'Trattatello.ttf', bodoni=S2 + 'Bodoni 72.ttc', avenir=S1 + 'Avenir Next Condensed.ttc')
R = random.Random(11); items = []
def font(k, s): return ImageFont.truetype(FT[k], int(s))
def text(im, xy, t, k, s, fill, anchor='mm', ang=0, wob=0, space=0):
    """wob: written by hand, so every letter sits a little differently"""
    f = font(k, s); L = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    if wob:
        o = int(s * 1.6); L = Image.new('RGBA', (im.width + 2 * o, im.height + 2 * o), (0, 0, 0, 0)); xy = (xy[0] + o, xy[1] + o); w = sum(f.getlength(c) for c in t); x = xy[0] - (w / 2 if anchor[0] == 'm' else 0); y = xy[1]
        for c in t: q = Image.new('RGBA', (int(s * 2), int(s * 2)), (0, 0, 0, 0)); ImageDraw.Draw(q).text((s, s), c, font=f, fill=fill, anchor='lm'); q = q.rotate(R.uniform(-4, 4) * wob, center=(s, s), resample=Image.BICUBIC); L.alpha_composite(q, (max(0, int(x - s)), max(0, int(y - s + R.uniform(-.045, .045) * s * wob)))); x += f.getlength(c) * R.uniform(.96, 1.04)
    elif space:
        w = sum(f.getlength(c) + space for c in t) - space; x = xy[0] - (w / 2 if anchor[0] == 'm' else 0)
        for c in t: d.text((x, xy[1]), c, font=f, fill=fill, anchor='l' + anchor[1]); x += f.getlength(c) + space
    else: d.text(xy, t, font=f, fill=fill, anchor=anchor)
    if ang: L = L.rotate(ang, center=xy, resample=Image.BICUBIC)
    if wob: L = L.crop((o, o, o + im.width, o + im.height))
    im.alpha_composite(L)
def fit(k, t, w, s=400):
    while font(k, s).getlength(t) > w and s > 8: s *= .94
    return s
def paper(w, h, c=(236, 233, 224), crease=True, dirt=.5):
    n = np.random.default_rng(len(items)).normal(0, 1, (h // 8 + 1, w // 8 + 1)); a = np.asarray(Image.fromarray(((n - n.min()) / np.ptp(n) * 255).astype(np.uint8)).resize((w, h), Image.BICUBIC).filter(ImageFilter.GaussianBlur(6))).astype(float) / 255 - .5
    y, x = np.mgrid[0:h, 0:w]; b = np.minimum(np.minimum(x, w - x), np.minimum(y, h - y)) / 40; v = 1 + a * .08 - .10 * dirt * np.exp(-b)
    if crease: v += .05 * np.exp(-((y - h / 2 + 3 * np.sin(x / 40)) / 2.5) ** 2) - .06 * np.exp(-((y - h / 2 - 4 + 3 * np.sin(x / 40)) / 3) ** 2) + .03 * np.exp(-((x - w / 2) / 2.5) ** 2)
    return Image.fromarray(np.dstack([np.clip(v * c[0], 0, 255), np.clip(v * c[1], 0, 255), np.clip(v * c[2], 0, 255), np.full((h, w), 255)]).astype(np.uint8), 'RGBA')
def gaffer(im, x, y, w, h, ang=0, c=(28, 28, 30)):
    t = Image.new('RGBA', (w, h), c + (255,)); a = np.asarray(t).copy(); a[..., :3] = np.clip(a[..., :3] + np.random.default_rng(int(x + y)).normal(0, 7, (h, w, 1)), 0, 255); e = np.random.default_rng(int(x)).integers(0, 5, h); [a.__setitem__((i, slice(0, e[i]), 3), 0) or a.__setitem__((i, slice(w - e[i], w), 3), 0) for i in range(h)]
    t = Image.fromarray(a).rotate(ang, expand=True, resample=Image.BICUBIC); im.alpha_composite(t, (max(0, int(x - t.width / 2)), max(0, int(y - t.height / 2))))
def put(name, im, w_m):
    k = min(1, 2600 * w_m / im.width)      # sharp at arm's length, no sharper
    if k < .97: im = im.resize((max(1, int(im.width * k)), max(1, int(im.height * k))), Image.LANCZOS)
    items.append((name, im, w_m, w_m * im.height / im.width))
def cut(im, mask): a = np.asarray(im).copy(); a[..., 3] = np.asarray(mask.convert('L')); return Image.fromarray(a)
def note(name, lines, size=(840, 594), w=.297, c=(240, 238, 230), tape='corners', tc=(28, 28, 30)):
    m = 46; im = Image.new('RGBA', (size[0] + 2 * m, size[1] + 2 * m), (0, 0, 0, 0)); im.alpha_composite(paper(*size, c), (m, m)); H = size[1]
    for (t, k, s, y, col, *a) in lines: text(im, (im.width / 2 + R.uniform(-8, 8), m + y * H), t, k, min(s, fit(k, t, size[0] * .92)), col, ang=a[0] if a else R.uniform(-1.2, 1.2), wob=1 if k in ('pen', 'note', 'hand') else 0)
    if tape == 'corners': [gaffer(im, x, y, 150, 62, g, tc) for x, y, g in ((m + 26, m + 22, 41), (im.width - m - 26, m + 22, -43), (m + 26, im.height - m - 22, -38), (im.width - m - 26, im.height - m - 22, 44))]
    if tape == 'top': gaffer(im, im.width / 2, m + 4, 260, 64, 1.5, tc)
    put(name, im, w * im.width / size[0])
K, BL, RD = (20, 20, 24, 235), (24, 42, 120, 235), (176, 22, 26, 240)
# ---- the driver
note('liquids', [('LIQUIDS ONLY !!', 'pen', 150, .20, RD), ('No paper. No "small one". NOTHING.', 'pen', 56, .42, K), ('NUR FLÜSSIGES · QUE DU LIQUIDE', 'pen', 56, .57, K), ('I empty this tank. I will know.', 'note', 52, .74, BL), ('Danke, Horst', 'hand', 60, .90, BL)])
note('sit', [('PLEASE SIT DOWN', 'pen', 120, .28, K), ('the bus moves. you miss.', 'pen', 66, .56, K), ('H.', 'hand', 60, .82, BL)], (620, 420), .21)
note('shoes', [('SHOES OFF', 'pen', 170, .25, K), ('upstairs = socks or slides', 'pen', 70, .52, K), ('Schuhe aus · Chaussures ici', 'pen', 58, .70, BL), ('Danke. Horst', 'hand', 54, .88, BL)])
note('door', [('LAST ONE IN:', 'pen', 84, .18, K), ('DOOR CLOSED?', 'pen', 120, .42, RD), ('CHECK IT AGAIN.', 'pen', 100, .67, RD), ('(Bratislava 2023)', 'note', 50, .87, BL)], (700, 500), .24)
note('cup', [('14 people. 1 sink.', 'pen', 90, .24, K), ('WASH YOUR CUP', 'pen', 118, .52, RD), ('your mother is not on this tour', 'note', 48, .79, BL)], (700, 420), .23)
note('food', [('NAME YOUR FOOD', 'pen', 110, .22, K), ('no name = mine', 'pen', 74, .48, BL), ("Kéké's yoghurts: DON'T.", 'hand', 60, .74, RD)], (640, 440), .21, (246, 232, 140), 'top')
note('quiet', [('SHHH', 'pen', 240, .30, K), ('people sleep here. calls OUTSIDE', 'pen', 62, .66, K), ('yes, you', 'note', 50, .86, BL)], (760, 480), .24)
note('buscall', [('PARIS  La Maroquinerie', 'pen', 84, .14, K, 0), ('Load-in 10:00', 'pen', 74, .33, BL, .4), ('BUS CALL 01:00', 'pen', 112, .54, RD, -.5), ('= wheels turn 01:00', 'pen', 60, .71, K, 0), ('next: Köln 490 km', 'pen', 70, .87, BL, .3)], (900, 640), .32, (246, 247, 247), None)
note('wifi', [('NIGHTLINER_07', 'cour', 74, .30, K, 0), ('pass: dont-stream-pls', 'cour', 60, .60, K, 0), ('5 GB for EVERYBODY', 'pen', 44, .85, RD)], (620, 260), .15, (244, 242, 236), 'top', (222, 214, 190))
note('junk', [('JUNK BUNK', 'pen', 130, .32, K), ('not a wardrobe, Rub', 'note', 66, .72, BL)], (560, 300), .17, (240, 238, 230), 'top')
note('coffee', [('EMPTY? FILL IT.', 'pen', 92, .36, K), ('(water = left tap only)', 'note', 50, .74, BL)], (560, 260), .16, (246, 232, 140), 'top')
note('driver_note', [('Ruhezeit until 21:30', 'pen', 78, .28, K), ('hotel 5 min. ring ONLY if fire', 'pen', 56, .58, RD), ('H. Kellner', 'hand', 56, .84, BL)], (620, 340), .18, (250, 249, 244), 'top', (222, 214, 190))
# ---- scribbles on the board over a bunk, felt pen, no paper
def scrawl(name, lines, w, size):
    im = Image.new('RGBA', size, (0, 0, 0, 0))
    for t, k, s, x, y, col, a in lines: text(im, (x * size[0], y * size[1]), t, k, s, col, ang=a, wob=1.3)
    put(name, im, w)
ink = (18, 18, 22, 205); blu = (28, 40, 110, 190)
scrawl('scrawl_a', [('slept here 41 nights', 'note', 44, .5, .2, ink, 2), ('snored: all of them', 'hand', 40, .52, .5, blu, -1), ('Köln Wien Brno Praha ...', 'note', 34, .5, .82, ink, 1)], .20, (640, 240))
scrawl('scrawl_b', [('IIII IIII IIII II', 'pen', 56, .5, .3, ink, 1), ('days without a real shower', 'note', 36, .5, .72, ink, -1)], .16, (520, 200))
scrawl('scrawl_c', [('if you read this', 'note', 46, .5, .25, blu, -2), ("you're awake. sorry", 'note', 46, .52, .68, blu, -2)], .15, (480, 190))
scrawl('scrawl_d', [('gauche = mur', 'hand', 44, .5, .3, ink, 3), ('droite = chute', 'hand', 44, .5, .72, ink, 3)], .13, (420, 190))
scrawl('scrawl_e', [('BUNK 14 GHOST ', 'pen', 52, .5, .5, ink, -3)], .15, (460, 130))
# ---- stickers: all invented bands, crews and shops
def base(w, h, c, r=28): im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.rounded_rectangle((0, 0, w - 1, h - 1), r, fill=(236, 235, 230, 255)); d.rounded_rectangle((9, 9, w - 10, h - 10), max(r - 8, 0), fill=c + (255,)); return im, d
def disc(s, c): im = Image.new('RGBA', (s, s), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.ellipse((0, 0, s - 1, s - 1), fill=(236, 235, 230, 255)); d.ellipse((10, 10, s - 11, s - 11), fill=c + (255,)); return im, d
def wear(im, k=.35, seed=0):
    k *= .55
    a = np.asarray(im).astype(float).copy(); g = np.random.default_rng(seed + 5); h, w = a.shape[:2]; n = np.asarray(Image.fromarray((g.random((h // 5 + 1, w // 5 + 1)) * 255).astype(np.uint8)).resize((w, h), Image.BICUBIC).filter(ImageFilter.GaussianBlur(2.2))).astype(float) / 255
    s = Image.new('L', (w, h), 0); d = ImageDraw.Draw(s)
    for _ in range(int(26 * k)): x, y, q = g.random() * w, g.random() * h, g.random() * 6.3; L = g.random() * w * .5; d.line((x, y, x + math.cos(q) * L, y + math.sin(q) * L), fill=int(80 + 120 * g.random()), width=int(1 + g.random() * 2))
    m = np.clip((n - .60) * 9 * k + np.asarray(s) / 255 * .6, 0, 1)[..., None]; a[..., :3] = a[..., :3] * (1 - m) + 214 * m; a[..., :3] *= .90 + .1 * n[..., None]
    y, x = np.mgrid[0:h, 0:w]; cx, cy = (0 if seed % 2 else w), (0 if seed % 3 else h); a[..., 3] *= (np.hypot(x - cx, y - cy) + n * 60 > 55 + 70 * k); return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
def st(name, im, w, k=.35): put('st_' + name, wear(im, k, len(items)), w)
im, d = base(520, 200, (18, 20, 22)); text(im, (260, 88), 'SALTMARROW', 'copper', fit('copper', 'SALTMARROW', 440), (222, 226, 214)); d.line((60, 140, 460, 140), fill=(150, 170, 160), width=4); text(im, (260, 164), 'bristol', 'avenir', 30, (150, 170, 160), space=10); st('saltmarrow', im, .105)
im, d = disc(400, (226, 196, 40)); d.polygon([(200, 70), (320, 150), (80, 150)], fill=(20, 20, 20)); [d.rectangle((95 + i * 44, 160, 113 + i * 44, 270), fill=(20, 20, 20)) for i in range(5)]; text(im, (200, 312), 'KIOSQUE', 'futura', 60, (20, 20, 20)); st('kiosque', im, .075)
im, d = base(460, 460, (120, 18, 20), 6); [d.arc((60 + i * 16, 50 + i * 16, 400 - i * 16, 390 - i * 16), 200, 340, fill=(240, 225, 200), width=6) for i in range(8)]; text(im, (230, 330), 'TIDEWRECK', 'impact', 84, (240, 225, 200)); text(im, (230, 398), 'C H O I R', 'impact', 46, (240, 225, 200)); st('tidewreck', im, .085, .6)
im, d = base(620, 170, (236, 232, 220), 4); text(im, (310, 88), 'Oma’s Funeral', 'luminari', 92, (20, 16, 16)); st('oma', im, .13)
im, d = disc(420, (14, 14, 18)); d.ellipse((60, 60, 360, 360), outline=(220, 220, 220), width=8); [d.line((210, 210, 210 + 150 * math.cos(a), 210 + 150 * math.sin(a)), fill=(220, 220, 220), width=6) for a in np.radians([90, 210, 330])]; text(im, (210, 212), 'KILN', 'phos', 92, (240, 90, 30)); text(im, (210, 292), 'MOTHER', 'phos', 48, (240, 90, 30)); st('kiln', im, .08)
im, d = base(560, 240, (30, 92, 84), 10); text(im, (280, 88), 'DOGS OF', 'rock', 74, (245, 236, 210)); text(im, (280, 166), 'GRENOBLE', 'rock', 92, (245, 236, 210)); st('dogs', im, .11, .5)
im, d = base(600, 190, (222, 40, 96), 95); text(im, (300, 98), 'plastikpriester', 'brush', 118, (255, 244, 226)); st('plastik', im, .12)
im, d = base(420, 520, (228, 224, 212), 8); d.ellipse((90, 70, 330, 310), fill=(24, 30, 56)); d.ellipse((140, 60, 360, 280), fill=(228, 224, 212)); text(im, (210, 380), 'SIX ROOMS', 'didot', 70, (24, 30, 56)); text(im, (210, 444), 'OF SALT', 'didot', 70, (24, 30, 56)); st('sixrooms', im, .07)
im, d = base(640, 150, (8, 8, 9), 2); text(im, (320, 78), 'N U L L  H Y M N A L', 'dina', 66, (200, 200, 204)); st('null', im, .135, .7)
im, d = disc(380, (236, 110, 30)); text(im, (190, 150), 'WET', 'black', 86, (30, 26, 24)); text(im, (190, 226), 'CEMENT', 'black', 60, (30, 26, 24)); text(im, (190, 288), 'CLUB', 'black', 56, (30, 26, 24)); st('wetcement', im, .07)
im, d = base(520, 300, (24, 44, 120), 14); text(im, (260, 100), 'GÉNÉRAL', 'narrow', 96, (238, 238, 232)); text(im, (260, 196), 'HIVER ROUGE', 'narrow', 86, (224, 44, 40)); st('general', im, .10)
im, d = base(560, 180, (236, 236, 236), 6); text(im, (280, 62), 'MY OTHER BUS', 'arial', 56, (16, 16, 16)); text(im, (280, 124), 'IS A 2004 VAN', 'arial', 56, (180, 20, 20)); st('van', im, .12)
im, d = base(420, 420, (20, 20, 22), 210); text(im, (210, 190), 'FOH', 'impact', 150, (240, 240, 236)); text(im, (210, 290), 'can you hear me? no.', 'arial', 28, (240, 240, 236)); st('foh', im, .07)
im, d = base(600, 210, (244, 214, 50), 6); text(im, (300, 74), 'NO, I DON’T KNOW', 'narrow', 66, (18, 18, 18)); text(im, (300, 146), 'WHERE WE ARE', 'narrow', 76, (18, 18, 18)); st('where', im, .115)
im, d = base(360, 360, (240, 240, 238), 40); d.ellipse((70, 70, 290, 290), outline=(200, 24, 28), width=26); d.line((105, 255, 255, 105), fill=(200, 24, 28), width=24); text(im, (180, 180), 'SOLO', 'arial', 62, (20, 20, 20)); st('nosolo', im, .06)
im, d = base(700, 120, (250, 250, 250), 4); text(im, (350, 60), 'this side towards enemy', 'cour', 46, (20, 20, 20)); st('enemy', im, .14, .6)
# ---- passes, day sheet, set list
def lam(name, c, big, sub, kind, w=.086):
    im, d = Image.new('RGBA', (430, 600), (0, 0, 0, 0)), None; d = ImageDraw.Draw(im); d.rounded_rectangle((0, 0, 429, 599), 26, fill=(214, 218, 220, 255)); d.rounded_rectangle((16, 16, 413, 583), 16, fill=c + (255,)); d.rounded_rectangle((180, 26, 250, 42), 8, fill=(40, 40, 44, 255))
    [d.line((16, 90 + i * 9, 413, 330 - i * 14), fill=tuple(min(255, x + 26) for x in c) + (255,), width=2) for i in range(26)]; text(im, (215, 190), big, 'didot', fit('didot', big, 360, 90), (238, 234, 224)); text(im, (215, 262), 'TOUR 2027', 'avenir', 40, (238, 234, 224), space=8); d.rectangle((16, 400, 413, 500), fill=(236, 232, 222, 255)); text(im, (215, 450), kind, 'impact', fit('impact', kind, 340, 80), (16, 16, 18)); text(im, (215, 540), sub, 'avenir', 34, (238, 234, 224)); put(name, im, w)
lam('lam_aaa', (92, 20, 26), 'Cendre Froide', '41 shows · 12 countries', 'ACCESS ALL AREAS'); lam('lam_crew', (26, 40, 62), 'Cendre Froide', 'if lost: catering', 'CREW'); lam('lam_sup', (32, 58, 50), 'Saltmarrow', 'guests of Cendre Froide', 'SUPPORT')
im = paper(594, 840); y = 60
for t, k, s, col in [('DAY SHEET', 'narrow', 60, K), ('Fri 12 March 2027 · PARIS', 'arial', 32, K), ('La Maroquinerie, 23 rue Boyer, 75020', 'arial', 24, K), ('', 'arial', 14, K)] + [(a, 'mono', 21, K) for a in ('10:00  Load-in', '11:15  Build / focus', '12:30  Lunch', '13:45  Line check', '14:30  SOUNDCHECK', '16:15  Support soundcheck', '17:15  Opener soundcheck', '17:45  Dinner', '19:00  DOORS', '19:30  Kiosque', '20:20  Saltmarrow', '21:20  CENDRE FROIDE', '22:35  Curfew 23:00', '01:00  BUS CALL', '', 'Köln tomorrow, 490 km, 6 h', 'Showers: 1. Towels: Nadia.')]: t and text(im, (44, y), t, k, s, col, 'lm'); y += s * 1.55
text(im, (430, 610), '01:00 !!', 'pen', 60, RD, ang=8, wob=1); put('daysheet', im, .21)
im = paper(594, 840, (244, 243, 238)); y = 84
for t in ('INTRO (tape)', 'CENDRE', 'LIGNE 9', 'NOVEMBRE ENCORE', 'MARTEAU', 'La Chute  (E)', 'interlude / malik tune', 'SEL', 'VERRE PILÉ', 'Rien ne brûle', 'DERNIER TRAIN', '----', 'KÉROSÈNE'): text(im, (297, y), t, 'narrow', min(56, fit('narrow', t, 520)), K, wob=0); y += 59
text(im, (460, 505), 'drop A', 'pen', 40, RD, ang=12, wob=1); d = ImageDraw.Draw(im); d.line((120, 380, 470, 372), fill=(176, 22, 26, 200), width=5); put('setlist', im, .21)
im, d = base(480, 300, (240, 238, 230), 6); d.rectangle((9, 9, 470, 90), fill=(186, 26, 30)); text(im, (240, 50), 'HELLO MY NAME IS', 'arial', 40, (245, 245, 240)); text(im, (240, 190), 'le bassiste', 'pen', 86, (20, 20, 30, 240), wob=1); put('st_name', wear(im, .3, 3), .09)
# ---- signs that came with the bus
im = Image.new('RGBA', (600, 300), (0, 122, 62, 255)); d = ImageDraw.Draw(im); w = (240, 248, 240, 255); d.rectangle((14, 14, 585, 285), outline=w, width=6); d.rectangle((330, 60, 430, 240), fill=w); d.ellipse((196, 58, 236, 98), fill=w); d.line((214, 100, 196, 168), fill=w, width=30); d.line((196, 168, 240, 200, 226, 246), fill=w, width=20); d.line((196, 168, 160, 206, 116, 214), fill=w, width=20); d.line((212, 112, 262, 142, 300, 128), fill=w, width=15); d.line((210, 112, 160, 128, 140, 160), fill=w, width=15); d.polygon([(560, 150), (500, 100), (500, 130), (452, 130), (452, 170), (500, 170), (500, 200)], fill=w); put('exit', im, .20)
im, d = base(420, 420, (244, 244, 242), 14); d.ellipse((60, 60, 360, 360), outline=(204, 22, 28), width=34); d.rectangle((120, 196, 270, 224), fill=(24, 24, 24)); d.rectangle((278, 196, 300, 224), fill=(24, 24, 24)); d.line((104, 104, 316, 316), fill=(204, 22, 28), width=32); put('nosmoke', im, .09)
im, d = base(300, 420, (200, 24, 28), 8); text(im, (150, 90), 'NOT', 'arial', 60, (250, 250, 250)); text(im, (150, 150), 'HAMMER', 'arial', 56, (250, 250, 250)); d.line((90, 340, 220, 210), fill=(250, 250, 250), width=22); d.polygon([(190, 190), (240, 240), (262, 214), (214, 168)], fill=(250, 250, 250)); put('hammer', im, .07)
for n, t, w_ in (('v230', '230 V · max 200 W', .06), ('tapw', 'KEIN TRINKWASSER · NOT DRINKING WATER', .11), ('tank', 'FRISCH 80 %   ABWASSER 40 %', .12), ('bunkno', 'Schlafplatz · max 1 Person', .10), ('lift', 'NOTAUSSTIEG · EMERGENCY EXIT', .16)):
    im, d = base(620, 110, (238, 238, 234) if n != 'lift' else (200, 24, 28), 8); text(im, (310, 56), t, 'arial', fit('arial', t, 570, 58), (24, 24, 26) if n != 'lift' else (250, 250, 250)); put(n, im, w_)
for i in range(1, 17): im = Image.new('RGBA', (96, 96), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.ellipse((2, 2, 93, 93), fill=(206, 208, 208, 255)); text(im, (48, 49), str(i), 'dina', 60, (22, 22, 24)); put('no%d' % i, im, .028)
# ---- labels of things to eat and drink. rects are wrapped round bottles, cans and bags
def label(name, w, h, c, big, k, col, sub='', extra=None, wm=.2):
    im = Image.new('RGBA', (w, h), c + (255,)); d = ImageDraw.Draw(im); extra and extra(im, d); [text(im, (x, h * .45), big, k, fit(k, big, w * .40, h * .42), col) for x in (w * .25, w * .75)]; sub and [text(im, (x, h * .66), sub, 'avenir', fit('avenir', sub, w * .42, h * .13), col) for x in (w * .25, w * .75)]; put(name, im, wm)
hill = lambda im, d: [d.polygon([(x + w * 0, 200), (x + 150, 60), (x + 230, 120), (x + 300, 40), (x + 440, 200)], fill=(196, 222, 236, 255)) for w in (1,) for x in (0, 440)]
label('lb_water', 880, 240, (232, 240, 246), 'VALLIÈRE', 'futura', (20, 70, 140), 'eau de source · 50 cl', hill, .205)
label('lb_beer', 860, 440, (196, 160, 60), 'TALBRÄU', 'luminari', (92, 14, 16), 'Pils · 4,9 % · 0,5 l', lambda im, d: (d.rectangle((0, 0, 860, 60), fill=(92, 14, 16, 255)), d.rectangle((0, 380, 860, 440), fill=(92, 14, 16, 255))), .21)
label('lb_volta', 860, 560, (14, 16, 20), 'VOLTA', 'impact', (190, 240, 40), 'energy · sans sommeil', lambda im, d: [d.polygon([(x, 0), (x + 90, 0), (x + 10, 250), (x + 80, 250), (x - 60, 560), (x - 10, 300), (x - 80, 300)], fill=(34, 60, 20, 255)) for x in (215, 645)], .17)
label('lb_cola', 860, 440, (150, 20, 28), 'Fifrelin', 'brush', (248, 240, 226), 'cola', None, .21)
label('lb_crisps', 900, 640, (214, 172, 30), 'CRISTA', 'black', (160, 20, 24), 'chips paysannes · sel de mer', lambda im, d: [d.ellipse((x, 480, x + 170, 610), fill=(240, 206, 90, 255), outline=(190, 140, 20, 255), width=6) for x in (60, 170, 520, 640)], .38)
label('lb_crisps2', 900, 640, (150, 34, 26), 'CRISTA', 'black', (250, 226, 150), 'paprika', lambda im, d: [d.ellipse((x, 480, x + 170, 610), fill=(226, 120, 50, 255), outline=(120, 40, 10, 255), width=6) for x in (60, 170, 520, 640)], .38)
label('lb_noodle', 900, 320, (232, 84, 30), 'RAMYA', 'black', (255, 246, 220), 'nouilles instantanées · poulet', None, .30)
label('lb_cereal', 900, 640, (52, 110, 60), 'CROC’MATIN', 'chalk', (252, 240, 200), 'avoine, miel, courage', lambda im, d: [d.ellipse((x, 470, x + 200, 640), fill=(244, 238, 226, 255)) for x in (125, 575)], .44)
label('lb_milk', 900, 640, (244, 246, 248), 'LAIT', 'futura', (30, 90, 170), 'demi-écrémé · Ferme du Pré Long', lambda im, d: d.rectangle((0, 520, 900, 640), fill=(30, 90, 170, 255)), .36)
label('lb_coffee', 900, 640, (40, 26, 20), 'NOIR DE FAUBOURG', 'copper', (226, 196, 140), 'café en grains 1 kg', None, .36)
label('lb_soap', 700, 360, (232, 238, 226), 'savon', 'futura', (60, 110, 80), 'pour mains fatiguées', None, .21)
label('lb_throat', 520, 360, (238, 232, 214), 'GORJELLE', 'rock', (30, 100, 70), 'thym · miel · 24 pastilles', None, .18)
label('lb_earplug', 420, 300, (240, 120, 30), 'SHH 36 dB', 'black', (250, 250, 250), 'foam earplugs', None, .12)
label('pizza', 700, 700, (214, 190, 150), '', 'black', (150, 20, 20), '', lambda im, d: (d.ellipse((150, 150, 550, 550), outline=(170, 30, 30, 255), width=16), text(im, (350, 330), 'PIZZA', 'black', 90, (170, 30, 30)), text(im, (350, 410), 'chez Tonton Sam', 'brush', 60, (30, 100, 50)), text(im, (350, 620), 'attention, chaud !', 'avenir', 36, (170, 30, 30))), .33)
# ---- lit things
im = Image.new('RGBA', (900, 506), (6, 8, 14, 255)); d = ImageDraw.Draw(im); [d.rectangle((60 + i * 200, 230, 230 + i * 200, 380), fill=c + (255,)) for i, c in enumerate([(60, 90, 160), (150, 50, 50), (50, 120, 90), (120, 90, 40)])]; text(im, (70, 90), 'Continue watching?', 'helv', 54, (230, 232, 238), 'lm'); text(im, (70, 160), 'Nobody has touched the remote for 4 hours', 'helv', 28, (150, 156, 170), 'lm'); d.rectangle((56, 226, 234, 384), outline=(240, 240, 240, 255), width=5); put('tv_still', im, .9)
im = Image.new('RGBA', (300, 120), (4, 6, 8, 255)); text(im, (150, 60), '09:42', 'dina', 92, (255, 120, 30)); put('clock', im, .08)
im = Image.new('RGBA', (700, 260), (4, 6, 8, 255)); d = ImageDraw.Draw(im); text(im, (180, 80), '0 km/h', 'dina', 80, (200, 226, 255)); text(im, (180, 180), '482 911 km', 'dina', 50, (140, 170, 200)); text(im, (520, 80), 'PARK', 'dina', 70, (255, 80, 60)); text(im, (520, 180), '6,2 bar', 'dina', 56, (200, 226, 255)); put('dash', im, .22)
im = Image.new('RGBA', (460, 300), (4, 10, 14, 255)); text(im, (230, 90), 'BETT', 'dina', 90, (120, 220, 255)); text(im, (230, 200), 'RUHE 03:12', 'dina', 64, (120, 220, 255)); put('tacho', im, .10)
# ---- outside
im = Image.new('RGBA', (900, 150), (0, 0, 0, 0)); text(im, (450, 75), 'KELLNER NACHTREISEN · KASSEL', 'avenir', 58, (150, 154, 160), space=6); put('ex_firm', im, .9)
im = Image.new('RGBA', (300, 300), (0, 0, 0, 0)); text(im, (150, 150), '07', 'futura', 200, (150, 154, 160)); put('ex_no', im, .22)
def plate(n, a, b): im = Image.new('RGBA', (1040, 220), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.rounded_rectangle((0, 0, 1039, 219), 22, fill=(16, 16, 16, 255)); d.rounded_rectangle((7, 7, 1032, 212), 16, fill=(240, 240, 234, 255)); d.rounded_rectangle((7, 7, 104, 212), 16, fill=(20, 60, 150, 255)); text(im, (56, 168), 'D', 'arial', 66, (245, 245, 245)); [d.ellipse((50 + 26 * math.cos(q) + 1, 70 + 26 * math.sin(q), 57 + 26 * math.cos(q), 76 + 26 * math.sin(q)), fill=(240, 200, 20, 255)) for q in np.linspace(0, 6.28, 13)]; text(im, (570, 116), a + b, 'dina', 158, (18, 18, 20)); put(n, im, .52)
plate('plate_bus', 'KS HK ', '1207'); plate('plate_tr', 'KS HK ', '1310')
im = Image.new('RGBA', (420, 420), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.ellipse((4, 4, 415, 415), fill=(240, 240, 236, 255), outline=(200, 24, 28, 255), width=34); text(im, (210, 214), '100', 'dina', 190, (20, 20, 20)); put('ex_100', im, .2)

# ---- pack on shelves
SZ = 4096; items.sort(key=lambda t: -t[1].height); sheet = Image.new('RGBA', (SZ, SZ), (128, 128, 128, 0)); x = y = 8; row = 0; rect = {}
for n, im, w, h in items:
    if x + im.width + 8 > SZ: x = 8; y += row + 10; row = 0
    assert y + im.height < SZ, 'sheet is full at ' + n
    sheet.paste(im, (x, y)); rect[n] = [round(q, 6) for q in (x / SZ, 1 - (y + im.height) / SZ, (x + im.width) / SZ, 1 - y / SZ, w, h)]; x += im.width + 10; row = max(row, im.height)
# bleed colour into the see-through border so mips stay clean
a = np.asarray(sheet).copy(); b = Image.fromarray(a); rgb = Image.fromarray(a[..., :3]); m = Image.fromarray((a[..., 3] > 0).astype(np.uint8) * 255)
for q in (2, 4, 8): bl = Image.composite(rgb, Image.new('RGB', rgb.size), m).filter(ImageFilter.BoxBlur(q)); mb = m.filter(ImageFilter.BoxBlur(q)); A2, M2 = np.asarray(bl).astype(float), np.asarray(mb).astype(float)[..., None] / 255; g = np.where(M2 > .02, A2 / np.maximum(M2, .02), np.asarray(rgb)); keep = np.asarray(m)[..., None] > 0; rgb = Image.fromarray(np.clip(np.where(keep, np.asarray(rgb), g), 0, 255).astype(np.uint8)); m = Image.fromarray(((np.asarray(m) > 0) | (M2[..., 0] > .02)).astype(np.uint8) * 255)
out = np.dstack([np.asarray(rgb), a[..., 3]]); Image.fromarray(out, 'RGBA').save(O + '_d.png', compress_level=6); json.dump(rect, open(os.path.dirname(os.path.abspath(__file__)) + '/prints.json', 'w'), indent=0)
v = Image.new('RGB', (SZ, SZ), (90, 90, 90)); v.paste(sheet, (0, 0), sheet); v.resize((1600, 1600), Image.LANCZOS).save(P + '/Tools/Set/tmp/print.jpg', quality=88); print(len(items), 'prints, filled to', y + row)
