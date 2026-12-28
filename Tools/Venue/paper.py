#!/usr/bin/env python3
"""Venue: draws everything printed or stuck in the building: stickers of bands that do not exist, set lists, day sheets, posters, signs, chalkboards, screens, graffiti.
Writes Assets/DS/Art/Venue/Cards/<book>_d.png and Tools/Venue/<book>.json (name -> place in the picture). Fonts: Google Fonts, open licences, fetched once into dl/fonts."""
import json, math, os, random, sys, urllib.request as u
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageChops, ImageOps
H = os.path.dirname(os.path.abspath(__file__)); OUT = H + '/../../Assets/DS/Art/Venue/Cards'; F = H + '/dl/fonts'; os.makedirs(F, exist_ok=True); os.makedirs(OUT, exist_ok=True); r = random.Random(20); nr = np.random.RandomState(3)
FONT = dict(anton='ofl/anton/Anton-Regular', bebas='ofl/bebasneue/BebasNeue-Regular', metal='ofl/metalmania/MetalMania-Regular', frak='ofl/unifrakturcook/UnifrakturCook-Bold', pirata='ofl/pirataone/PirataOne-Regular', rocker='ofl/newrocker/NewRocker-Regular', glitch='ofl/rubikglitch/RubikGlitch-Regular', wet='ofl/rubikwetpaint/RubikWetPaint-Regular',
    marker='apache/permanentmarker/PermanentMarker-Regular', salt='apache/rocksalt/RockSalt-Regular', typew='apache/specialelite/SpecialElite-Regular', grace='ofl/coveredbyyourgrace/CoveredByYourGrace', reenie='ofl/reeniebeanie/ReenieBeanie', gochi='ofl/gochihand/GochiHand-Regular', mono2='ofl/monoton/Monoton-Regular', bungee='ofl/bungee/Bungee-Regular', ops='ofl/blackopsone/BlackOpsOne-Regular',
    archivo='ofl/archivoblack/ArchivoBlack-Regular', abril='ofl/abrilfatface/AbrilFatface-Regular', pacifico='ofl/pacifico/Pacifico-Regular', lobster='ofl/lobster/Lobster-Regular', p2='ofl/pressstart2p/PressStart2P-Regular', vt='ofl/vt323/VT323-Regular', plex='ofl/ibmplexmono/IBMPlexMono-Regular', barc='ofl/barlowcondensed/BarlowCondensed-Bold', bar='ofl/barlow/Barlow-Regular', barb='ofl/barlow/Barlow-Bold',
    nosifer='ofl/nosifer/Nosifer-Regular', eater='ofl/eater/Eater-Regular', creep='ofl/creepster/Creepster-Regular', knew='ofl/knewave/Knewave-Regular', sedg='ofl/sedgwickavedisplay/SedgwickAveDisplay-Regular')
def font(k, s):
    f = '%s/%s.ttf' % (F, k)
    if not os.path.exists(f): open(f, 'wb').write(u.urlopen(u.Request('https://raw.githubusercontent.com/google/fonts/main/%s.ttf' % FONT[k], headers={'User-Agent': 'ds-game'}), timeout=60).read())
    return ImageFont.truetype(f, int(s))
def size(t, f): b = f.getbbox(t); return b[2] - b[0], b[3] - b[1]
def fit(t, k, w, h=9999):
    s = 200; a, b = size(t, font(k, s)); return font(k, max(6, s * min(w / a, h / b)))
def text(im, t, k, box, fill, align='c', angle=0):
    """Text as large as the box (x0, y0, x1, y1) allows."""
    x0, y0, x1, y1 = box; f = fit(t, k, x1 - x0, y1 - y0); b = f.getbbox(t); w, h = b[2] - b[0], b[3] - b[1]; d = ImageDraw.Draw(im); x = x0 if align == 'l' else x0 + (x1 - x0 - w) / 2; d.text((x - b[0], y0 + (y1 - y0 - h) / 2 - b[1]), t, font=f, fill=fill); return f
def noise(w, h, cell, seed=None):
    q = np.random.RandomState(seed) if seed is not None else nr; a = Image.fromarray((q.rand(max(2, h // cell + 2), max(2, w // cell + 2)) * 255).astype(np.uint8)); return np.asarray(a.resize((w, h), Image.BICUBIC)).astype(np.float32) / 255
def fractal(w, h, c=64): return sum(noise(w, h, max(1, c >> i)) * .62 ** i for i in range(6)) / 2.48
def aged(im, wear=.35, fade=.15, torn=.3):
    """Sun, fingers and somebody who tried to peel it off."""
    a = np.asarray(im.convert('RGBA')).astype(np.float32) / 255; h, w = a.shape[:2]; n = fractal(w, h, max(16, min(w, h) // 5)); fine = noise(w, h, 2); g = a[..., :3].mean(2, keepdims=True); a[..., :3] = a[..., :3] * (1 - fade) + (g * .6 + .3) * fade; a[..., :3] *= (.86 + .2 * n)[..., None]
    scr = (n * .75 + fine * .35) > (1.02 - wear * .42); a[..., :3][scr] = a[..., :3][scr] * .25 + np.array([.78, .75, .69]) * .75
    if torn and r.random() < torn:
        yy, xx = np.mgrid[0:h, 0:w]; cx, cy = r.choice([(0, 0), (w, 0), (0, h), (w, h)]); d = np.hypot(xx - cx, yy - cy) / min(w, h) + (n - .5) * .5; k = r.uniform(.25, .6); a[..., 3][d < k] = 0; e = (d >= k) & (d < k + .06); a[..., :3][e] = [.86, .84, .8]
    return Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8), 'RGBA')

# ------------------------------------------------------------------ one picture out of many
class Book:
    def __init__(s, name, w, h, pad=6): s.name, s.im, s.d, s.x, s.y, s.row, s.pad = name, Image.new('RGBA', (w, h), (0, 0, 0, 0)), {}, pad, pad, 0, pad; s.items = []
    def add(s, name, im): s.items.append((name, im.convert('RGBA')))
    def save(s, alpha=True):
        W, HH = s.im.size
        for n, im in sorted(s.items, key=lambda q: -q[1].height):
            if s.x + im.width + s.pad > W: s.x = s.pad; s.y += s.row + s.pad; s.row = 0
            if s.y + im.height > HH: print(s.name, 'is full at', n); break
            s.im.paste(im, (s.x, s.y)); s.d[n] = [s.x / W, 1 - (s.y + im.height) / HH, (s.x + im.width) / W, 1 - s.y / HH, im.width / im.height]; s.x += im.width + s.pad; s.row = max(s.row, im.height)
        if alpha:                                        # colour under the transparent parts, so edges do not go black
            a = np.asarray(s.im).copy(); b = np.asarray(s.im.filter(ImageFilter.GaussianBlur(6))).astype(np.float32); m = a[..., 3] < 8; al = np.maximum(b[..., 3:4], 1); a[..., :3][m] = np.clip(b[..., :3] / al * 255, 0, 255).astype(np.uint8)[m]; s.im = Image.fromarray(a, 'RGBA'); s.im.save('%s/%s_d.png' % (OUT, s.name), compress_level=5)
        else: s.im.convert('RGB').save('%s/%s_d.png' % (OUT, s.name), compress_level=5)
        json.dump(s.d, open('%s/%s.json' % (H, s.name), 'w')); print(s.name, len(s.d), 'items, filled to', round((s.y + s.row) / HH, 2), flush=True)

BANDS = ['GRAVE TARIFF', 'Nightbus Choir', 'ODD GEOLOGY', 'Pamplemousse Noir', 'VERMIN ORCHARD', 'Low Ceiling Club', 'TOOTHACHE PARADE', 'Les Voisins du Dessous', 'MILK TAX', 'Crâne Douze', "HARM'S COUSIN", 'Ferry Terminal 4', 'BLEACH HYMNAL', 'Soeur Béton', 'ANTLER DEBT', 'Dial-Up Saints', 'GUTTERMOTH', 'Overdue Rents', 'WOLF PERMIT', 'Plaster Idols',
    'Mauvaise Herbe FC', 'KNIFE WEATHER', 'Rue Sans Issue', 'Polaroid Funeral', 'VOLTAGE NUN', 'Canapé Triste', 'SLOW DAMAGE DEPT', 'Concrete Geese', 'Petit Vertige', 'ASHFEED', 'Hôtel Moquette', 'NO ENCORE', 'Backline Widows', 'Bison Électrique', 'RATIO DECAY', 'Tender Riot Squad', 'MOTHWING', 'COLD BUFFET', 'SALTMARROW', 'KIOSQUE', 'Truck Stop Psalms', 'SUMP', 'Oncle Fantôme', 'HEX TARIFF', 'Lino & the Damp', 'GLASS OXEN']
INK = [(12, 12, 13), (238, 233, 222), (196, 28, 32), (240, 196, 30), (28, 78, 150), (24, 120, 86), (232, 104, 28), (214, 60, 130), (90, 60, 140), (120, 190, 200)]
HEAVY = ['metal', 'frak', 'pirata', 'rocker', 'nosifer', 'eater', 'creep']; LOUD = ['anton', 'bebas', 'archivo', 'ops', 'bungee', 'barc', 'abril', 'glitch', 'knew', 'wet', 'typew', 'marker', 'lobster', 'pacifico', 'mono2']
def pair():
    a = r.choice(INK); b = r.choice([c for c in INK if abs(sum(c) - sum(a)) > 220]); return a, b
def lines(t, n=2):
    w = t.split(' '); 
    if len(w) == 1: return [t]
    k = max(1, len(w) // n + (len(w) % n > 0)); return [' '.join(w[i:i + k]) for i in range(0, len(w), k)]
def s_block(t):
    a, b = pair(); L = lines(t, r.choice([1, 2])); k = r.choice(LOUD); w = r.randint(380, 620); h = int(w * r.uniform(.2, .34) * len(L)); im = Image.new('RGBA', (w, h), (*a, 255)); m = h * .09
    for i, l in enumerate(L): text(im, l, k, (m * 1.6, m + (h - 2 * m) / len(L) * i + 3, w - m * 1.6, m + (h - 2 * m) / len(L) * (i + 1) - 3), b)
    if r.random() < .5: ImageDraw.Draw(im).rectangle((5, 5, w - 6, h - 6), outline=b, width=r.choice([2, 4, 6]))
    return im
def s_metal(t):
    """The unreadable kind: letters with roots and thorns, mirrored."""
    w, h = r.randint(520, 700), r.randint(200, 270); m = Image.new('L', (w, h), 0); k = r.choice(HEAVY); text(m, t.upper() if k not in ('frak',) else t, k, (w * .1, h * .28, w * .9, h * .7), 255); d = ImageDraw.Draw(m)
    for _ in range(r.randint(18, 34)):
        x = r.uniform(.08, .5); l = r.uniform(.08, .3) * (1.15 - abs(x - .3)); up = r.choice([-1, 1]); y0 = h * (.5 + up * .14)
        for s in (x, 1 - x):
            q = w * s; o = (-1 if s < .5 else 1) * r.uniform(4, 26); d.polygon([(q - 4, y0), (q + 4, y0), (q + o * .6 + 1, y0 + up * h * l * .6), (q + o, y0 + up * h * l), (q + o * .5 - 2, y0 + up * h * l * .6)], fill=255)
    m = m.filter(ImageFilter.GaussianBlur(1.1)).point(lambda v: 255 if v > 120 else 0); dark = r.random() < .75; c = r.choice([(235, 232, 226), (190, 24, 28), (222, 180, 60)]); im = Image.new('RGBA', (w, h), (10, 10, 11, 255) if dark else (232, 228, 218, 255)); im.paste((*c, 255) if dark else (14, 13, 13, 255), (0, 0), m); return im
def s_round(t):
    s = r.randint(300, 420); a, b = pair(); im = Image.new('RGBA', (s, s), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.ellipse((2, 2, s - 3, s - 3), fill=(*a, 255)); d.ellipse((14, 14, s - 15, s - 15), outline=b, width=5); L = lines(t, 3); k = r.choice(LOUD); H0 = s * .5; y = s * .25
    for i, l in enumerate(L): hh = H0 / len(L); yy = y + hh * i; ww = math.sqrt(max(0, (s * .43) ** 2 - max(abs(yy - s / 2), abs(yy + hh - s / 2)) ** 2)); text(im, l, k, (s / 2 - ww, yy + 4, s / 2 + ww, yy + hh - 4), b)
    return im
def drawing(kind, s, a, b):
    im = Image.new('RGBA', (s, s), (0, 0, 0, 0)); d = ImageDraw.Draw(im); q = lambda x, y: (x * s, y * s)
    if kind == 'skull':
        d.ellipse((*q(.15, .08), *q(.85, .7)), fill=b); d.rounded_rectangle((*q(.32, .55), *q(.68, .88)), s * .05, fill=b); [d.ellipse((*q(x - .1, .33), *q(x + .1, .54)), fill=a) for x in (.36, .64)]; d.polygon([q(.5, .52), q(.45, .63), q(.55, .63)], fill=a); [d.line((*q(x, .72), *q(x, .88)), fill=a, width=max(2, s // 60)) for x in (.4, .46, .54, .6)]
    elif kind == 'moth':
        for m in (-1, 1): f = lambda x, y: q(.5 + m * x, y); d.polygon([f(.02, .4), f(.2, .18), f(.46, .14), f(.42, .4), f(.3, .52), f(.03, .55)], fill=b); d.polygon([f(.03, .52), f(.28, .55), f(.3, .75), f(.16, .84), f(.03, .66)], fill=b); d.ellipse((*sorted([f(.22, 0)[0], f(.34, 0)[0]]), 0, 0)[:0] or (min(f(.22, 0)[0], f(.34, 0)[0]), .26 * s, max(f(.22, 0)[0], f(.34, 0)[0]), .38 * s), fill=a); d.line((*f(.02, .3), *f(.12, .1)), fill=b, width=max(2, s // 70))
        d.ellipse((*q(.45, .28), *q(.55, .74)), fill=b)
    elif kind == 'eye':
        d.polygon([q(.05, .5), q(.25, .3), q(.5, .23), q(.75, .3), q(.95, .5), q(.75, .7), q(.5, .77), q(.25, .7)], fill=b); d.ellipse((*q(.32, .32), *q(.68, .68)), fill=a); d.ellipse((*q(.42, .42), *q(.58, .58)), fill=b); [d.line((*q(.5 + .36 * math.cos(t), .5 + .36 * math.sin(t)), *q(.5 + .47 * math.cos(t), .5 + .47 * math.sin(t))), fill=b, width=max(2, s // 50)) for t in np.linspace(-2.6, -.5, 7)]
    elif kind == 'bolt': d.polygon([q(.6, .03), q(.2, .56), q(.46, .56), q(.36, .97), q(.8, .4), q(.54, .4)], fill=b)
    elif kind == 'cat':
        d.polygon([q(.2, .2), q(.35, .35), q(.65, .35), q(.8, .2), q(.82, .6), q(.65, .82), q(.35, .82), q(.18, .6)], fill=b); [d.polygon([q(x - .08, .5), q(x, .44), q(x + .08, .5), q(x, .58)], fill=a) for x in (.36, .64)]; d.polygon([q(.46, .64), q(.54, .64), q(.5, .69)], fill=a)
    elif kind == 'sun': [d.polygon([q(.5 + .2 * math.cos(t - .16), .5 + .2 * math.sin(t - .16)), q(.5 + .48 * math.cos(t), .5 + .48 * math.sin(t)), q(.5 + .2 * math.cos(t + .16), .5 + .2 * math.sin(t + .16))], fill=b) for t in np.linspace(0, 2 * math.pi, 15)[:-1]]; d.ellipse((*q(.27, .27), *q(.73, .73)), fill=b); d.ellipse((*q(.34, .34), *q(.66, .66)), fill=a)
    return im
def s_draw(t):
    a, b = pair(); s = r.randint(330, 440); im = Image.new('RGBA', (s, int(s * 1.18)), (*a, 255)); k = r.choice(['skull', 'moth', 'eye', 'bolt', 'cat', 'sun']); g = drawing(k, int(s * .8), a, b); im.paste(g, (int(s * .1), int(s * .05)), g); text(im, t, r.choice(LOUD + HEAVY), (s * .07, s * .9, s * .93, s * 1.1), b); return im
def s_diecut(t):
    k = r.choice(['pacifico', 'lobster', 'knew', 'marker', 'bungee', 'wet', 'glitch', 'rocker']); f = font(k, r.randint(70, 110)); b = f.getbbox(t); w, h = b[2] - b[0] + 60, b[3] - b[1] + 60; m = Image.new('L', (w, h), 0); ImageDraw.Draw(m).text((30 - b[0], 30 - b[1]), t, font=f, fill=255); fat = m.filter(ImageFilter.MaxFilter(25)); im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); a = r.choice(INK[2:]); im.paste((240, 238, 232, 255), (0, 0), fat); im.paste((*a, 255), (0, 0), m); return im
JOKES = ['LOAD-IN IS AT THE TOP OF THE STAIRS', 'I SURVIVED CHANGEOVER', 'DO NOT PUT DRINKS ON THIS', 'NO, THERE IS NO GUEST LIST', "C'EST PAS MOI C'EST LE CLICK", 'ASK ME ABOUT MY BACK', 'THE DRUMMER DID IT', 'MERCI LA TECHNIQUE', 'IT WORKED AT SOUNDCHECK', 'FRAGILE (LE BATTEUR)', 'PROPERTY OF NOBODY', 'WET TOWEL SOCIETY', '1-2 1-2', 'LOST PROPERTY', 'KEEP THE DOOR SHUT', 'SMALLS > ARENAS', 'BUS CALL IS A STATE OF MIND', 'LOUER UNE SALLE MOINS CHÈRE']
def s_joke(t):
    a, b = r.choice([((240, 196, 30), (12, 12, 13)), ((238, 233, 222), (12, 12, 13)), ((12, 12, 13), (238, 233, 222)), ((196, 28, 32), (238, 233, 222))]); L = lines(t, r.choice([2, 3])); w = r.randint(360, 480); h = int(62 * len(L) + 40); im = Image.new('RGBA', (w, h), (*a, 255)); k = r.choice(['anton', 'barc', 'typew', 'archivo'])
    for i, l in enumerate(L): text(im, l, k, (22, 20 + 62 * i + 5, w - 22, 20 + 62 * (i + 1) - 5), b)
    return im
def stickers():
    b = Book('stickers', 4096, 4096)
    kinds = [s_block, s_metal, s_round, s_draw, s_diecut]; n = 0
    for i, t in enumerate(BANDS):
        for k in r.sample(kinds, 2): b.add('s%d' % n, aged(k(t), r.uniform(.1, .6), r.uniform(.05, .35))); n += 1
    for t in JOKES: b.add('s%d' % n, aged(s_joke(t), r.uniform(.1, .5), r.uniform(.05, .3))); n += 1
    for i in range(6):                                                                          # strips of tape with writing
        t = ['KICK', 'GTR L', 'BASS DI', 'SPARE', 'VOX 2', 'NE PAS TOUCHER'][i]; im = Image.new('RGBA', (330, 74), (222, 219, 205, 255) if i % 2 else (225, 205, 60, 255)); text(im, t, 'marker', (20, 14, 310, 60), (20, 20, 40)); b.add('tape%d' % i, aged(im, .25, .1, 0))
    b.save()

# ------------------------------------------------------------------ paper
def sheet(w, h, tone=(243, 241, 235)):
    n = fractal(w, h, 200); a = np.asarray(Image.new('RGB', (w, h), tone)).astype(np.float32) * (.965 + .045 * n)[..., None]; return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert('RGBA')
BLK = (22, 22, 26)
def rows(im, L, k, x, y, s, step, fill=BLK): d = ImageDraw.Draw(im); f = font(k, s); [d.text((x + r.uniform(-2, 2), y + i * step), l, font=f, fill=fill) for i, l in enumerate(L)]
SONGS = [['Undertow', 'Copper Teeth', 'Small Hours', 'Lighthouse', '(talk)', 'Paper Saints', 'Ninth Floor', 'Glass', 'Your House', 'Salt', '---', 'Long Way Down'], ['INTRO', 'WIRE', 'BLOOM', 'NEW ONE!!', 'HALF LIGHT', 'Drop C  -->', 'MERIDIAN', 'KEROSENE', 'OUTRO'], ['Sirène', 'Béton', 'Carrousel', "L'Escalier", 'Minuit moins dix', 'La Grande', '(accordage)', 'Rouille', 'Dimanche'], ['Fever Dream Motel', 'Ox', 'Ghost Tax', 'Ribs', 'Slow Dancer', 'BIG ONE', 'Goodnight Ménilmontant']]
def setlist(i, w=560, h=790):
    im = sheet(w, h); L = SONGS[i % 4]; k = ['marker', 'grace', 'gochi', 'reenie'][i % 4]; s = {'marker': 46, 'grace': 66, 'gochi': 54, 'reenie': 74}[k]; step = (h - 130) / len(L); ink = [(18, 18, 24), (24, 32, 110), (18, 18, 24), (150, 20, 24)][i % 4]; d = ImageDraw.Draw(im); f = font(k, min(s, step * 1.05)); y = 60
    for l in L: d.text((60 + r.uniform(-8, 8), y), l, font=f, fill=ink); y += step
    if i % 2: d.line((50, 60 + step * 3.5, w - 120, 60 + step * 3.4), fill=(150, 20, 24), width=6); d.text((w - 210, 60 + step * 5), 'cut?', font=font('reenie', 60), fill=(150, 20, 24))
    return aged(im, .05, .02, .15)
DAY = [('10:00', 'Load-in'), ('11:15', 'Build and focus'), ('12:30', 'Lunch (restaurant)'), ('13:45', 'Line check'), ('14:30', 'Soundcheck HEADLINER'), ('16:15', 'Soundcheck Saltmarrow'), ('17:15', 'Soundcheck Kiosque'), ('17:45', 'Dinner (restaurant)'), ('19:00', 'DOORS'), ('19:30', 'Kiosque'), ('20:00', 'Changeover'), ('20:20', 'Saltmarrow'), ('20:55', 'Changeover'), ('21:20', 'HEADLINER'), ('22:35', 'Show ends'), ('23:00', 'CURFEW (hard)'), ('01:00', 'BUS CALL')]
def daysheet(w=700, h=990, note=None):
    im = sheet(w, h, (247, 246, 243)); d = ImageDraw.Draw(im); d.rectangle((40, 40, w - 40, 150), fill=BLK); text(im, 'DAY SHEET', 'archivo', (60, 60, 400, 130), (245, 245, 240), 'l'); d.text((430, 62), 'Fri 12 March 2027', font=font('barb', 27), fill=(245, 245, 240)); d.text((430, 98), 'PARIS (FR)', font=font('barb', 27), fill=(245, 245, 240)); d.text((44, 165), 'La Maroquinerie, 23 rue Boyer, 75020', font=font('barb', 27), fill=BLK); d.text((44, 200), 'Cap. 500   Wifi: MAROQ_PROD   Key: leaveitasyoufoundit', font=font('bar', 22), fill=BLK); y = 250
    for a, b in DAY:
        big = b.isupper() or 'CURFEW' in b
        if big: d.rectangle((40, y - 2, w - 40, y + 32), fill=(226, 226, 220))
        d.text((52, y), a, font=font('barb', 25), fill=BLK); d.text((160, y), b, font=font('barb' if big else 'bar', 25), fill=BLK); y += 36
    d.text((44, y + 16), 'Showers: backstage, one. Towels: ask Production.', font=font('bar', 22), fill=BLK); d.text((44, y + 46), 'Sound limit 102 dB(A) / 118 dB(C) over 15 min.', font=font('bar', 22), fill=BLK)
    if note: d.text((400, 330), note, font=font('reenie', 58), fill=(180, 24, 24))
    return im
def sign(t, sub='', w=560, h=396, k='archivo', bg=(247, 246, 243), fg=BLK, arrow=0):
    im = sheet(w, h, bg); L = t.split('\n'); top = h * .1; bot = h * (.72 if sub or arrow else .9)
    for i, l in enumerate(L): text(im, l, k, (w * .07, top + (bot - top) / len(L) * i + 6, w * .93, top + (bot - top) / len(L) * (i + 1) - 6), fg)
    if sub: text(im, sub, 'barb', (w * .07, h * .78, w * .93, h * .91), fg)
    if arrow: d = ImageDraw.Draw(im); y = h * .85; x0, x1 = (w * .25, w * .75) if arrow > 0 else (w * .75, w * .25); s = 1 if arrow > 0 else -1; d.line((x0, y, x1 - s * 20, y), fill=fg, width=22); d.polygon([(x1 + s * 20, y), (x1 - s * 30, y - 38), (x1 - s * 30, y + 38)], fill=fg)
    return im
def poster(i, w=700, h=990):
    a, b = pair(); c = r.choice(INK); im = Image.new('RGBA', (w, h), (*a, 255)); t = BANDS[(i * 7 + 3) % len(BANDS)]; k = r.choice(['skull', 'moth', 'eye', 'bolt', 'cat', 'sun']); d = ImageDraw.Draw(im); m = i % 4
    if m == 0: g = drawing(k, 560, a, b); im.paste(g, (70, 250), g); text(im, t, r.choice(HEAVY + LOUD), (40, 50, w - 40, 230), b)
    elif m == 1:
        for y in range(0, h, 16):
            for x in range(0, w, 16): q = (.5 + .5 * math.sin(x / 90 + i)) * (y / h); s = 9 * q; d.ellipse((x - s, y - s, x + s, y + s), fill=b)
        L = lines(t, 2); [text(im, l, 'anton', (40, 90 + 190 * j, w - 40, 270 + 190 * j), c if abs(sum(c) - sum(a)) > 150 else b) for j, l in enumerate(L)]
    elif m == 2:
        for j in range(11): d.polygon([(w / 2, h * .55), (w / 2 + 900 * math.cos(j * .5712), h * .55 + 900 * math.sin(j * .5712)), (w / 2 + 900 * math.cos(j * .5712 + .28), h * .55 + 900 * math.sin(j * .5712 + .28))], fill=c)
        g = drawing(k, 420, a, b); im.paste(g, (140, 330), g); text(im, t, r.choice(LOUD), (40, 60, w - 40, 220), b)
    else: d.rectangle((40, 40, w - 40, h * .62), fill=c); g = drawing(k, 500, c, a); im.paste(g, (100, 90), g); L = lines(t, 2); [text(im, l, r.choice(['abril', 'bungee', 'archivo']), (40, h * .64 + 84 * j, w - 40, h * .64 + 84 * j + 74), b) for j, l in enumerate(L)]
    text(im, r.choice(['LA MAROQUINERIE  PARIS 20', 'LA MAROQUINERIE, 23 RUE BOYER']), 'barc', (40, h - 80, w - 40, h - 36), b); text(im, r.choice(['JEU 04 FEV 20H', 'VEN 22 JANV 19H30', 'SAM 20 MARS 20H', 'MAR 09 FEV 20H', 'DIM 28 MARS 18H']), 'barc', (40, h - 140, w * .6, h - 92), b, 'l')
    return aged(im, r.uniform(.05, .35), .1, .2)
def board(L, title, w=820, h=1100):
    """Chalk on slate."""
    n = fractal(w, h, 260); a = np.zeros((h, w, 3), np.float32); a[:] = (30, 33, 32); a += (n[..., None] - .4) * 34; im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert('RGBA'); c = Image.new('RGBA', (w, h), (0, 0, 0, 0)); text(c, title, 'pacifico', (70, 40, w - 70, 170), (244, 240, 226, 255)); d = ImageDraw.Draw(c); d.line((120, 200, w - 120, 194), fill=(235, 214, 120, 255), width=5); y = 235; step = (h - 290) / len(L)
    for l in L:
        s = l.startswith('*'); l = l.lstrip('*'); f = font('gochi', min(step * .82, 56)); 
        while size(l, f)[0] > w - 150: f = font('gochi', f.size - 2)
        d.text((75 + r.uniform(-4, 4), y), l, font=f, fill=(240, 212, 110, 255) if s else (238, 236, 228, 255)); y += step
    m = np.asarray(c).copy(); m[..., 3] = (m[..., 3] * np.clip(.55 + noise(w, h, 2) * .6, 0, 1)).astype(np.uint8); im.alpha_composite(Image.fromarray(m, 'RGBA')); return im
def picto(kind, s=300):
    im = Image.new('RGBA', (s, s), (20, 22, 26, 255)); d = ImageDraw.Draw(im); w = (238, 236, 230); q = lambda *a: tuple(v * s for v in a)
    if kind in ('men', 'women', 'both'):
        for c, k in ([(.5, kind)] if kind != 'both' else [(.3, 'men'), (.7, 'women')]):
            d.ellipse(q(c - .06, .14, c + .06, .26), fill=w); d.rounded_rectangle(q(c - .09, .3, c + .09, .58), s * .03, fill=w) if k == 'men' else d.polygon([q(c - .06, .3), q(c + .06, .3), q(c + .15, .64), q(c - .15, .64)], fill=w); [d.rectangle(q(c + x - .03, .55, c + x + .03, .86), fill=w) for x in (-.045, .045)]
    elif kind == 'nosmoke': d.rectangle(q(.2, .47, .68, .55), fill=w); d.rectangle(q(.7, .47, .78, .55), fill=(230, 120, 40)); d.ellipse(q(.08, .08, .92, .92), outline=(205, 30, 34), width=s // 12); d.line(q(.22, .22, .78, .78), fill=(205, 30, 34), width=s // 12)
    elif kind == 'volt': im.paste((240, 200, 20, 255), (0, 0, s, s)); d.polygon([q(.5, .08), q(.94, .86), q(.06, .86)], outline=BLK, width=s // 22); d.polygon([q(.56, .28), q(.38, .58), q(.5, .58), q(.44, .8), q(.64, .5), q(.52, .5)], fill=BLK)
    elif kind == 'ears': im.paste((24, 84, 170, 255), (0, 0, s, s)); d.ellipse(q(.3, .25, .7, .72), fill=w); d.arc(q(.2, .12, .8, .72), 180, 360, fill=w, width=s // 16); [d.rounded_rectangle(q(x - .07, .4, x + .07, .66), s * .04, fill=w) for x in (.22, .78)]
    elif kind == 'extinct': im.paste((200, 26, 30, 255), (0, 0, s, s)); d.rounded_rectangle(q(.38, .32, .62, .88), s * .06, fill=w); d.rectangle(q(.45, .2, .55, .32), fill=w); d.line(q(.55, .22, .74, .34), fill=w, width=s // 26)
    return im
def papers():
    b = Book('papers', 4096, 4096); po = Book('posters', 4096, 2048)
    for i in range(5): b.add('set%d' % i, setlist(i))
    b.add('day', daysheet()); b.add('day2', daysheet(note='NO GUEST LIST\nafter 18:00 !!'))
    for i in range(8): po.add('poster%d' % i, poster(i, 640, 905))
    po.add('menu', board(['*crew lunch 12h30, dinner 17h45', 'dal de lentilles corail, riz (vegan)', 'poulet rôti, citron confit', "légumes d'hiver au four", 'salade, pain, fromages', 'soupe du jour: potimarron', 'tarte aux pommes', '*et prenez une vraie assiette svp'], 'Bienvenue !'))
    po.add('drinks', board(['demi blonde ........ 4', 'pinte blonde ........ 7,5', 'pinte IPA ........ 8,5', 'vin rouge / blanc ... 5', 'cidre ........ 5', 'maté glacé ........ 4', 'soft ........ 3,5', '*eau du robinet: 0'], 'Le Bar'))
    b.add('loge1', sign('LOGE 1', 'HEADLINER')); b.add('loge2', sign('LOGE 2', 'SALTMARROW + KIOSQUE')); b.add('prod', sign('PRODUCTION', 'knock, then wait, then come in')); b.add('stage_r', sign('STAGE', '', arrow=1)); b.add('stage_l', sign('SCÈNE', '', arrow=-1)); b.add('cater', sign('CATERING', 'restaurant, up the stairs', arrow=0)); b.add('shower', sign('DOUCHE', '10 MINUTES. We are fourteen.')); b.add('wifi', sign('WIFI\nMAROQ_PROD', 'leaveitasyoufoundit')); b.add('quiet', sign('SILENCE', 'show in progress')); b.add('nopublic', sign('PRIVÉ', 'staff et artistes', bg=(200, 30, 34), fg=(246, 244, 238))); b.add('salle', sign('SALLE', 'concert hall, downstairs', bg=(20, 22, 26), fg=(240, 236, 224), arrow=0)); b.add('billets', sign('BILLETTERIE', 'box office', 900, 300, bg=(20, 22, 26), fg=(240, 236, 224))); b.add('wcout', sign('HORS\nSERVICE', "it's not us, it's 1974")); b.add('flush', sign('SEAU SVP', 'pull twice, be patient')); b.add('laundry', sign('MACHINE', '30° only. Do not leave socks.')); b.add('merchp', board(['T-shirt 25', 'Longsleeve 35', 'Hoodie 55', 'Vinyl LP 25', 'CD 12', 'Tote 10', 'Patch 5', '*carte / cash / ok'], 'MERCH', 560, 760)); b.add('vest', sign('VESTIAIRE', '2 €', 900, 300, bg=(20, 22, 26), fg=(240, 236, 224)))
    for p in ('men', 'women', 'both', 'nosmoke', 'volt', 'ears', 'extinct'): b.add('p_' + p, picto(p))
    im = sheet(990, 700); d = ImageDraw.Draw(im); text(im, "PLAN D'ÉVACUATION", 'barb', (40, 30, 520, 80), (190, 26, 30), 'l'); d.ellipse((250, 150, 700, 600), outline=BLK, width=8); [d.arc((250 + q, 150 + q, 700 - q, 600 - q), 20, 340, fill=(120, 120, 120), width=3) for q in (40, 80, 120)]; d.rectangle((560, 270, 720, 480), outline=BLK, width=6); d.rectangle((720, 180, 930, 580), outline=BLK, width=6); [d.line((250, 150 + q, 60, 150 + q), fill=(30, 150, 80), width=10) for q in (225,)]; d.polygon([(60, 350), (60, 400), (30, 375)], fill=(30, 150, 80)); d.ellipse((460, 520, 490, 550), fill=(200, 30, 30)); b.add('evac', im)
    im = sheet(700, 990); d = ImageDraw.Draw(im); d.text((40, 36), 'RIDER / shopping', font=font('barb', 40), fill=BLK); y = 110
    for l, ok in [('48 x still water 50 cl', 1), ('24 x sparkling', 1), ('2 x hummus', 1), ('bread, good', 1), ('fruit that is not only bananas', 1), ('oat milk x4', 1), ('crisps x6', 1), ('12 black towels', 0), ('6 white (stage) towels', 1), ('ginger, lemon, honey', 1), ('9V batteries x8', 1), ('AA x24', 0), ('black socks x6 (43/45)', 1), ('1 bottle red (ask)', 1), ('gaffer, black, 50 mm x2', 1), ('postcard for my nan', 0)]:
        d.rectangle((44, y + 6, 68, y + 30), outline=BLK, width=3); d.text((90, y), l, font=font('bar', 32), fill=BLK); ok and d.line((46, y + 18, 56, y + 30, 78, y - 4), fill=(24, 40, 140), width=5); y += 52
    b.add('rider', im)
    for i, (t, w, h, c, g) in enumerate([('CÔTE NORD', 300, 420, (226, 178, 48), (20, 20, 22)), ('BRUME', 300, 420, (32, 70, 60), (236, 230, 214)), ('VERJUS', 300, 420, (236, 230, 214), (110, 20, 40)), ('SOURCE 12', 600, 200, (60, 140, 200), (246, 246, 246)), ('VOLTIGE', 300, 420, (20, 20, 24), (120, 230, 60)), ('KOLA RIVE', 300, 420, (170, 20, 30), (246, 240, 230))]):       # drinks that do not exist
        im = Image.new('RGBA', (w, h), (*c, 255)); d = ImageDraw.Draw(im); d.rectangle((14, 14, w - 15, h - 15), outline=g, width=4); text(im, t, ['abril', 'lobster', 'pirata', 'barc', 'ops', 'pacifico'][i], (30, h * .3, w - 30, h * .62), g); text(im, ['BIÈRE BLONDE', 'IPA', 'ROUGE 2024', 'EAU DE SOURCE', 'ENERGY 25 cl', 'COLA'][i], 'barb', (w * .25, h * .72, w * .75, h * .82), g); b.add('label%d' % i, im)
    for i in range(6):                                                                                   # shirts on the grid wall
        im = Image.new('RGBA', (420, 520), (0, 0, 0, 0)); c = [(232, 228, 218), (200, 30, 34), (226, 180, 60), (120, 190, 200), (232, 228, 218), (150, 150, 150)][i]; g = drawing(['moth', 'skull', 'eye', 'sun', 'cat', 'bolt'][i], 380, (16, 16, 17), c); im.paste(g, (20, 20), g); text(im, ['2027', 'EUROPE', 'TOUR', 'WINTER', 'DATES', 'CREW'][i], 'anton', (90, 420, 330, 505), c); b.add('print%d' % i, im.resize((300, 371), Image.LANCZOS))
    b.save(); po.save()

# ------------------------------------------------------------------ things written on walls by hand
TAGS = ['Jo + Sam 2019', 'MUR', 'fuck the click', 'kez', 'NOTRE BUS EST PARTI', 'ici on a pleuré (de joie)', 'M.', 'call your mum', 'BLEB', 'the hummus is a lie', 'zone 4', 'Lyon représente', 'Köln war besser', 'ring me: no', 'OSO', '20e', 'TNT crew', 'nice hair', 'who took my charger', 'RIP le van', 'raton', 'si tu lis ça, bois de l\'eau', 'SOLO', 'free Greg (tour manager)', 'tour widow', '3 nights no shower', 'pas de rappel', 'NK', 'VIF', 'on était 12 dans la salle']
def graffiti():
    b = Book('scrawl', 4096, 2048)
    for i in range(46):
        t = TAGS[i % len(TAGS)]; k = r.choice(['sedg', 'marker', 'salt', 'reenie', 'grace', 'knew', 'gochi'] if i < len(TAGS) else ['sedg', 'knew', 'sedg', 'wet']); f = font(k, r.randint(60, 120) if i < 30 else r.randint(150, 230)); bb = f.getbbox(t); w, h = bb[2] - bb[0] + 40, bb[3] - bb[1] + 40
        if w > 1500: f = font(k, f.size * 1400 / w); bb = f.getbbox(t); w, h = bb[2] - bb[0] + 40, bb[3] - bb[1] + 40
        m = Image.new('L', (w, h), 0); ImageDraw.Draw(m).text((20 - bb[0], 20 - bb[1]), t, font=f, fill=255); m = np.asarray(m).astype(np.float32) * np.clip(.7 + noise(w, h, 3) * .5, 0, 1); c = r.choice([(14, 14, 18), (14, 14, 18), (26, 34, 120), (150, 20, 30), (20, 90, 60), (190, 190, 196)]); im = Image.new('RGBA', (w, h), (*c, 0)); im.putalpha(Image.fromarray(np.clip(m, 0, 255).astype(np.uint8))); b.add('g%d' % i, im)
    for i in range(10):                                                                                  # drips, rings of glasses, gum, boot marks
        s = 260; im = Image.new('RGBA', (s, s), (0, 0, 0, 0)); d = ImageDraw.Draw(im); c = (20, 16, 14, r.randint(110, 170))
        if i < 4: d.arc((20, 20, s - 20, s - 20), r.randint(0, 90), r.randint(280, 420), fill=c, width=r.randint(5, 10)); d.arc((34, 30, s - 14, s - 24), r.randint(0, 180), r.randint(200, 330), fill=c, width=3)
        else:
            for _ in range(r.randint(3, 9)): x, y, q = r.uniform(30, 230), r.uniform(30, 230), r.uniform(4, 34); d.ellipse((x - q, y - q * r.uniform(.5, 1), x + q, y + q), fill=(r.choice([20, 60, 180]), 40, 40, 200) if i > 7 else c)
        b.add('m%d' % i, im.filter(ImageFilter.GaussianBlur(1.4)))
    for n, t, k, c in (('name', 'LA MAROQUINERIE', 'anton', (232, 226, 210)), ('name2', 'maroquinerie  -  cuirs et sacs  -  dep. 1931', 'abril', (96, 84, 70)), ('resto', 'restaurant', 'pacifico', (236, 196, 92))):      # painted on the building; the second is what is left of the workshop's sign
        f = font(k, 150 if n == 'name' else 90); bb = f.getbbox(t); w, h = bb[2] - bb[0] + 30, bb[3] - bb[1] + 30; m = Image.new('L', (w, h), 0); ImageDraw.Draw(m).text((15 - bb[0], 15 - bb[1]), t, font=f, fill=255); m = np.asarray(m).astype(np.float32) * np.clip(1.5 - fractal(w, h, 60) * (1.0 if n == 'name' else 1.5 if n == 'name2' else .5), 0, 1); im = Image.new('RGBA', (w, h), (*c, 0)); im.putalpha(Image.fromarray(np.clip(m, 0, 255).astype(np.uint8))); b.add(n, im)
    b.save()

# ------------------------------------------------------------------ things that shine
def desk(w=960, h=560):
    im = Image.new('RGBA', (w, h), (14, 17, 22, 255)); d = ImageDraw.Draw(im); N = ['KICK', 'SN', 'HH', 'TOMS', 'OH', 'BASS', 'GTR L', 'GTR R', 'KEYS', 'TRK L', 'TRK R', 'CLICK', 'VOX', 'BV 1', 'BV 2', 'AMB']; cw = w / 16
    for i, n in enumerate(N):
        x = i * cw; c = [(196, 60, 50), (210, 150, 40), (60, 150, 90), (60, 110, 190), (150, 80, 170)][(i > 0) + (i > 4) + (i > 5) + (i > 11)]; d.rectangle((x + 3, 4, x + cw - 3, 40), fill=c); f = font('barb', 17); d.text((x + 8, 11), n, font=f, fill=(255, 255, 255)); g = r.uniform(.25, .85); d.rectangle((x + cw - 16, 300, x + cw - 6, h - 10), fill=(28, 33, 40))
        for q in range(int(24 * g)): d.rectangle((x + cw - 16, h - 14 - q * 10, x + cw - 6, h - 7 - q * 10), fill=(60, 200, 90) if q < 15 else (230, 190, 50) if q < 20 else (230, 60, 50))
        y = h - 40 - 200 * r.uniform(.4, .9); d.rectangle((x + 16, 310, x + 19, h - 14), fill=(50, 58, 68)); d.rounded_rectangle((x + 6, y - 12, x + 30, y + 12), 3, fill=(180, 190, 200)); pts = [(x + 5 + k * (cw - 10) / 20, 110 - 38 * math.sin(k / 3 + i) * math.exp(-((k - 10) / 9) ** 2)) for k in range(21)]; d.rectangle((x + 4, 50, x + cw - 4, 165), fill=(22, 27, 34)); d.line(pts, fill=(110, 200, 230), width=3)
        for q in range(4): d.ellipse((x + 10 + (q % 2) * 24, 180 + (q // 2) * 50, x + 30 + (q % 2) * 24, 200 + (q // 2) * 50), outline=(130, 145, 160), width=3)
    return im
def glow():
    b = Book('glow', 2048, 2048); im = Image.new('RGBA', (640, 260), (18, 132, 70, 255)); d = ImageDraw.Draw(im); w = (240, 255, 244)          # way out
    d.ellipse((150, 40, 190, 80), fill=w); d.line((165, 90, 135, 150), fill=w, width=30); d.line((165, 95, 205, 125, 230, 112), fill=w, width=14); d.line((158, 100, 112, 108, 98, 138), fill=w, width=14); d.line((140, 150, 180, 175, 172, 222), fill=w, width=18); d.line((132, 150, 108, 188, 66, 192), fill=w, width=18); d.rectangle((250, 30, 330, 230), outline=w, width=12); d.line((390, 130, 540, 130), fill=w, width=24); d.polygon([(590, 130), (530, 84), (530, 176)], fill=w); b.add('exit', im)
    b.add('desk', desk()); im = desk(700, 420); b.add('desk2', im)
    im = Image.new('RGBA', (640, 400), (8, 10, 12, 255)); d = ImageDraw.Draw(im); pts = [(20 + i * 6, 250 - 90 * math.exp(-((i - 22) / 18) ** 2) - r.uniform(0, 70) + i * .6) for i in range(100)]; [d.line((20, y, 620, y), fill=(30, 36, 42)) for y in range(60, 380, 40)]; d.line(pts, fill=(250, 200, 60), width=3); text(im, '98.4', 'barb', (430, 24, 620, 90), (90, 230, 120)); d.text((430, 96), 'dB(A) LEQ 15', font=font('barb', 22), fill=(90, 230, 120)); b.add('spl', im)
    im = Image.new('RGBA', (640, 400), (22, 22, 26, 255)); d = ImageDraw.Draw(im)
    for y in range(12): c = [(80, 160, 200), (200, 110, 70), (120, 180, 90), (180, 90, 160)][y % 4]; d.rectangle((6, 40 + y * 29, 96, 64 + y * 29), fill=(44, 46, 52)); x = 104; [(d.rectangle((x, 40 + y * 29, x + q, 64 + y * 29), fill=c), None) for x, q in [(104 + k * 88 + r.randint(0, 20), r.randint(30, 80)) for k in range(6)]]
    d.line((300, 34, 300, 396), fill=(255, 255, 255), width=2); text(im, '00:14:27:08', 'plex', (240, 6, 420, 32), (230, 230, 230)); b.add('daw', im)
    im = Image.new('RGBA', (640, 400), (10, 10, 14, 255)); d = ImageDraw.Draw(im); [d.rectangle((14 + x * 62, 14 + y * 48, 68 + x * 62, 54 + y * 48), fill=r.choice([(40, 44, 54)] * 4 + [(180, 40, 60), (40, 90, 200), (220, 170, 40), (40, 160, 110)])) for x in range(10) for y in range(6)]; d.rectangle((14, 310, 626, 390), fill=(24, 26, 32)); text(im, 'CUE 14.5  BLACKOUT / GO', 'plex', (30, 330, 420, 370), (240, 190, 60)); b.add('lx', im)
    im = Image.new('RGBA', (420, 130), (6, 3, 3, 255)); text(im, '21:20', 'vt', (40, 14, 380, 116), (255, 40, 30)); b.add('clock', im)
    im = Image.new('RGBA', (640, 400), (236, 238, 242, 255)); d = ImageDraw.Draw(im); d.rectangle((0, 0, 640, 40), fill=(60, 66, 80)); [d.rectangle((20, 60 + y * 26, 20 + r.randint(200, 600), 72 + y * 26), fill=(150, 156, 170) if y % 4 else (60, 66, 80)) for y in range(12)]; b.add('mail', im)
    im = Image.new('RGBA', (300, 120), (20, 60, 40, 255)); text(im, 'PRÊT  12/40', 'vt', (20, 30, 280, 90), (150, 240, 170)); b.add('lcd', im)
    b.save(False)
if __name__ == '__main__':
    for f in (stickers, papers, graffiti, glow):
        if len(sys.argv) < 2 or f.__name__ in sys.argv[1:]: f()
