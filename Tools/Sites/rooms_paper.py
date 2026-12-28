"""Rooms: everything printed or written by hand in one house: door signs in the language of the country, posters of bands that do not exist, price boards, notes. One picture per house.
Run with Tools/Venue/.venv/bin/python rooms_paper.py lille ghent ...   -> Art/Sites/Rooms/Tex/sign_<id>_d.png and Tools/Sites/signs/<id>.json"""
import json, math, os, random, sys, types
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageOps
H = os.path.dirname(os.path.abspath(__file__)); TEX = H + '/../../Assets/DS/Art/Sites/Rooms/Cards/4k'; CACHE = '/private/tmp/ds_rooms'; os.makedirs(CACHE + '/fonts', exist_ok=True); os.makedirs(H + '/signs', exist_ok=True)
def paper_for(venue, city, days):
    """La Maroquinerie's print shop, with another address on the posters."""
    s = open(H + '/../Venue/paper.py', encoding='utf8').read(); m = types.ModuleType('paper'); m.__file__ = CACHE + '/x/paper.py'; os.makedirs(CACHE + '/x', exist_ok=True)
    s = s.replace("'LA MAROQUINERIE  PARIS 20', 'LA MAROQUINERIE, 23 RUE BOYER'", repr(venue.upper() + '  ' + city.upper()) + ', ' + repr(city.upper() + ', ' + venue.upper())).replace("'JEU 04 FEV 20H', 'VEN 22 JANV 19H30', 'SAM 20 MARS 20H', 'MAR 09 FEV 20H', 'DIM 28 MARS 18H'", ', '.join(map(repr, days))).replace("F = H + '/dl/fonts'", "F = '%s/fonts'" % CACHE).replace("OUT = H + '/../../Assets/DS/Art/Venue/Cards'", "OUT = '%s/x'" % CACHE)
    exec(compile(s, 'paper.py', 'exec'), m.__dict__); return m
DAYS = dict(fr=['JEU 04 FEV 20H', 'VEN 22 JANV 19H30', 'SAM 20 MARS 20H', 'MAR 09 FEV 20H'], nl=['DO 4 FEB 20.00', 'VR 22 JAN 19.30', 'ZA 20 MRT 20.30', 'DI 9 FEB 20.00'], de=['DO 04.02. 20 UHR', 'FR 22.01. 19.30 UHR', 'SA 20.03. 20 UHR', 'DI 09.02. 20 UHR'])
WORD = dict(
    fr=dict(dress1='LOGE 1', dress2='LOGE 2', office='PRODUCTION', shower='DOUCHE', wc='TOILETTES', men='HOMMES', women='FEMMES', kitchen='CUISINE', cater='CATERING', private='PRIVÉ', stage='SCÈNE', box='BILLETTERIE', cloak='VESTIAIRE', hall='SALLE', way='ISSUE DE SECOURS', wifi='WIFI', knock='frapper, attendre, entrer', staff='équipe et artistes', evac="PLAN D'ÉVACUATION", bar='Le Bar', ears='BOUCHONS GRATUITS AU BAR', menu='Bon appétit !'),
    nl=dict(dress1='KLEEDKAMER 1', dress2='KLEEDKAMER 2', office='PRODUCTIE', shower='DOUCHE', wc='TOILETTEN', men='HEREN', women='DAMES', kitchen='KEUKEN', cater='CATERING', private='GEEN TOEGANG', stage='PODIUM', box='KASSA', cloak='GARDEROBE', hall='ZAAL', way='NOODUITGANG', wifi='WIFI', knock='kloppen, wachten, binnenkomen', staff='alleen crew en artiesten', evac='ONTRUIMINGSPLAN', bar='De Bar', ears='OORDOPPEN AAN DE BAR', menu='Eet smakelijk!'),
    de=dict(dress1='KÜNSTLER 1', dress2='KÜNSTLER 2', office='PRODUKTION', shower='DUSCHE', wc='TOILETTEN', men='HERREN', women='DAMEN', kitchen='KÜCHE', cater='CATERING', private='KEIN ZUTRITT', stage='BÜHNE', box='ABENDKASSE', cloak='GARDEROBE', hall='SAAL', way='NOTAUSGANG', wifi='WLAN', knock='klopfen, warten, eintreten', staff='nur Personal und Künstler', evac='FLUCHTPLAN', bar='Getränke', ears='OHRSTÖPSEL AN DER BAR', menu='Mahlzeit!'))
def note(P, lines, w=420, h=300, k='marker', bg=(247, 246, 240), ink=(24, 24, 30), tone=None):
    im = P.sheet(w, h, bg); n = len(lines)
    for i, l in enumerate(lines): P.text(im, l, k, (w * .07, h * .07 + i * h * .86 / n, w * .93, h * .07 + (i + .88) * h * .86 / n), ink)
    return im
def cut(P, t, k, w, h, fill, edge=None, wide=8):
    """Letters without a background: painted on a wall."""
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    if edge:
        for a in range(16): P.text(im, t, k, (wide + wide * math.cos(a * .3927), wide + wide * math.sin(a * .3927), w - wide + wide * math.cos(a * .3927), h - wide + wide * math.sin(a * .3927)), edge)
    P.text(im, t, k, (wide, wide, w - wide, h - wide), fill); return im
def worn(P, im, wear=.3):
    a = np.asarray(im).astype(np.float32); n = P.fractal(im.width, im.height, 70); f = P.noise(im.width, im.height, 2); a[..., 3] *= np.clip((1.45 - wear) - (n * .8 + f * .35), 0, .12) / .12; return Image.fromarray(a.astype(np.uint8), 'RGBA')
def child(P, seed, w=300, h=214):
    """What a six-year-old draws when the band is loading in."""
    q = random.Random(seed); im = P.sheet(w, h, q.choice([(250, 249, 244), (244, 236, 214), (226, 238, 244)])); d = ImageDraw.Draw(im); C = [(214, 40, 40), (30, 90, 190), (30, 140, 70), (240, 170, 20), (120, 50, 150), (230, 110, 30), (40, 40, 44)]
    def line(p, c, t=5): p = [(x + q.uniform(-2, 2), y + q.uniform(-2, 2)) for x, y in p]; d.line(p, fill=c, width=t, joint='curve')
    k = seed % 6; g = h * .86
    line([(8, g), (w * .5, g + 4), (w - 8, g - 3)], C[2], 7); [line([(x, g), (x + q.uniform(-4, 4), g - q.uniform(8, 16))], C[2], 3) for x in range(12, w, 14)]
    for i in range(11): a = i * .571; line([(w - 34 + 20 * math.cos(a), 34 + 20 * math.sin(a)), (w - 34 + 36 * math.cos(a), 34 + 36 * math.sin(a))], C[3], 4)
    d.ellipse((w - 52, 16, w - 16, 52), fill=C[3])
    def man(x, s, c, hair=None):
        d.ellipse((x - 14 * s, g - 78 * s, x + 14 * s, g - 50 * s), outline=c, width=4); line([(x, g - 50 * s), (x, g - 22 * s)], c); line([(x - 22 * s, g - 44 * s), (x + 22 * s, g - 40 * s)], c); line([(x - 14 * s, g), (x, g - 22 * s), (x + 14 * s, g)], c); d.point((x - 5, g - 66 * s), fill=c); d.arc((x - 7 * s, g - 68 * s, x + 7 * s, g - 56 * s), 20, 160, fill=C[0], width=3); [d.ellipse((x + e * 5 * s - 2, g - 69 * s, x + e * 5 * s + 2, g - 65 * s), fill=c) for e in (-1, 1)]
        if hair: [line([(x + e * 3 * s, g - 78 * s), (x + e * 6 * s, g - (78 + q.uniform(10, 20)) * s)], hair, 4) for e in range(-4, 5)]
    if k == 0: line([(26, g), (26, g - 74), (118, g - 74), (118, g), (26, g)], C[0], 6); line([(18, g - 72), (72, g - 122), (126, g - 72)], C[6], 6); d.rectangle((60, g - 40, 84, g), fill=C[1]); d.rectangle((36, g - 60, 54, g - 44), outline=C[3], width=4); man(180, 1, C[4], C[5])
    elif k == 1: d.rounded_rectangle((20, g - 84, 236, g - 14), 10, outline=C[6], width=6, fill=(60, 62, 70)); [d.rectangle((34 + i * 38, g - 72, 62 + i * 38, g - 48), fill=(250, 220, 120)) for i in range(5)]; [d.ellipse((x - 14, g - 26, x + 14, g + 2), fill=C[6]) for x in (62, 196)]; P.text(im, 'BUS', 'gochi', (90, g - 46, 170, g - 14), (250, 250, 250))
    elif k == 2: [man(48 + i * 58, .8 + .25 * (i % 2), C[i], C[(i + 3) % 7]) for i in range(4)]; line([(30, g - 40), (74, g - 30)], C[0], 8)
    elif k == 3: d.ellipse((40, g - 72, 130, g - 18), outline=C[5], width=6); d.ellipse((112, g - 98, 158, g - 56), outline=C[5], width=6); [line([(x, g - 24), (x, g)], C[5], 6) for x in (62, 78, 100, 114)]; line([(42, g - 50), (16, g - 80)], C[5], 6); [line([(e, g - 96), (e + 6, g - 114), (e + 14, g - 94)], C[5], 5) for e in (116, 138)]; P.text(im, 'MINOU', 'gochi', (170, g - 60, 284, g - 20), C[4])
    elif k == 4: [d.rectangle((60 + j * 60, g - 90, 110 + j * 60, g - 4), outline=C[6], width=5) for j in range(2)]; [d.ellipse((66 + j * 60, g - 84 + i * 42, 104 + j * 60, g - 48 + i * 42), outline=C[1], width=5) for i in range(2) for j in range(2)]; man(222, 1.1, C[0], C[6]); P.text(im, 'BOUM', 'marker', (20, 8, 150, 50), C[0])
    else: [d.chord((30, 30 + i * 9, 230, 230 - i * 9), 180, 360, outline=c, width=8) for i, c in enumerate((C[0], C[5], C[3], C[2], C[1], C[4]))]; man(250, .8, C[1])
    return im
def common(P, b, lang, sp, dates, wifi, small, menu, drinks, posters=6):
    W = WORD[lang]; sg = lambda *a, **k: P.sign(*a, **dict(dict(w=320, h=226), **k)); inv = dict(bg=(20, 22, 26), fg=(240, 236, 224))
    b.add('dress1', sg(W['dress1'], 'HEADLINER')); b.add('dress2', sg(W['dress2'], 'SALTMARROW + LOCAL')); b.add('office', sg(W['office'], W['knock'])); b.add('shower', sg(W['shower'], small['shower'])); b.add('cater', sg(W['cater'], small.get('cater', ''))); b.add('kitchen', sg(W['kitchen'], small.get('kitchen', ''))); b.add('private', sg(W['private'], W['staff'], bg=(196, 30, 34), fg=(246, 244, 238))); b.add('stage_r', sg(W['stage'], arrow=1)); b.add('stage_l', sg(W['stage'], arrow=-1)); b.add('wifi', sg('%s\n%s' % (W['wifi'], wifi[0]), wifi[1]))
    b.add('box', P.sign(W['box'], small.get('box', ''), 520, 174, **inv)); b.add('cloak', P.sign(W['cloak'], small.get('cloak', ''), 520, 174, **inv)); b.add('hall', P.sign(W['hall'], '', 420, 140, **inv)); b.add('wc', P.sign(W['wc'], '', 520, 140, **inv)); b.add('men', P.sign(W['men'], '', 360, 120, **inv)); b.add('women', P.sign(W['women'], '', 360, 120, **inv)); b.add('way', P.sign(W['way'], '', 420, 120, bg=(16, 120, 66), fg=(244, 246, 240))); b.add('ears', P.sign(W['ears'], '', 360, 100, bg=(24, 84, 170), fg=(244, 246, 240)))
    P.DAY = [(t, x.replace('Lunch (restaurant)', 'Lunch').replace('Dinner (restaurant)', 'Dinner')) for t, x in P.DAY]
    def day(n=None):
        im = P.sheet(700, 990, (247, 246, 243)); d = ImageDraw.Draw(im); d.rectangle((40, 40, 660, 150), fill=P.BLK); P.text(im, 'DAY SHEET', 'archivo', (60, 60, 400, 130), (245, 245, 240), 'l'); d.text((430, 62), dates, font=P.font('barb', 27), fill=(245, 245, 240)); d.text((430, 98), '%s (%s)' % (sp['city'].upper(), {'France': 'FR', 'Belgium': 'BE', 'Netherlands': 'NL', 'Germany': 'DE', 'Switzerland': 'CH'}[sp['country']]), font=P.font('barb', 27), fill=(245, 245, 240)); d.text((44, 165), sp['venue'], font=P.font('barb', 27), fill=P.BLK); d.text((44, 200), 'Cap. %s   Wifi: %s   Key: %s' % (sp['cap'], *wifi), font=P.font('bar', 22), fill=P.BLK); y = 250
        for a, l in P.DAY:
            big = l.isupper() or 'CURFEW' in l; big and d.rectangle((40, y - 2, 660, y + 32), fill=(226, 226, 220)); d.text((52, y), a, font=P.font('barb', 25), fill=P.BLK); d.text((160, y), l, font=P.font('barb' if big else 'bar', 25), fill=P.BLK); y += 36
        n and d.text((380, 330), n, font=P.font('reenie', 58), fill=(180, 24, 24)); return im.resize((380, 537), Image.LANCZOS)
    b.add('day', day()); b.add('day2', day(small.get('day', 'NO GUEST LIST\nafter 18:00 !!')))
    b.add('menu', P.board(menu, W['menu']).resize((470, 630), Image.LANCZOS)); b.add('drinks', P.board(drinks, W['bar']).resize((470, 630), Image.LANCZOS)); b.add('merchp', P.board(['T-shirt 25', 'Longsleeve 35', 'Hoodie 55', 'Vinyl LP 25', 'CD 12', 'Tote 10', 'Patch 5', '*%s' % small.get('cash', 'card / cash / ok')], 'MERCH', 560, 760).resize((330, 448), Image.LANCZOS))
    im = P.sheet(560, 396); d = ImageDraw.Draw(im); P.text(im, W['evac'], 'barb', (22, 16, 330, 50), (190, 26, 30), 'l'); B = sp['building']; x0 = min(q['r'][0] for q in B); x1 = max(q['r'][1] for q in B); z1 = max(q['r'][3] for q in B); s = min(500 / max(x1 - x0, 1), 320 / z1); f = lambda x, z: (30 + (x - x0) * s, 64 + (z1 - z) * s)
    for q in B: r = q['r']; d.rectangle((*f(r[0], r[3]), *f(r[1], r[2])), outline=P.BLK, width=5)
    h = sp['hall']['r']; d.rectangle((*f(h[0], h[3]), *f(h[1], h[2])), outline=(120, 120, 120), width=3); st = sp['stage']; c = (h[0] + h[1]) / 2; d.rectangle((*f(c - st['w'] / 2, h[3]), *f(c + st['w'] / 2, h[3] - st['d'])), fill=(210, 210, 206), outline=P.BLK, width=3); a = f(c, h[2] + 1); d.ellipse((a[0] - 9, a[1] - 9, a[0] + 9, a[1] + 9), fill=(200, 30, 30)); d.line((a[0], a[1] + 12, a[0], f(0, 0)[1]), fill=(30, 150, 80), width=8); b.add('evac', im)
    for i in range(posters): b.add('poster%d' % i, P.poster(i + small.get('first', 0)).resize((388, 548), Image.LANCZOS))
def lille(P, b, sp):
    common(P, b, 'fr', sp, 'Sat 13 March 2027', ('BULLE_ASSO', 'climbing2024'), dict(shower='par le couloir, à côté du ballon', cater='on mange à 12h30, tous ensemble', kitchen='merci de laver votre tasse', box='adhérents 8 €, autres 11 €', cloak='gratuit, à vos risques', day='kids workshop\nuntil 16:00: shh', cash='espèces, carte, chèque (si, si)'), ['quiche poireaux (végé)', 'carbonade flamande', 'frites maison, évidemment', 'salade du jardin partagé', 'maroilles, pour les braves', '*tarte au sucre de Jeanine', '*café à volonté'], ['pression 25 cl ..... 3', 'pinte ..... 5,5', 'cidre ..... 3', 'vin (rouge) ..... 3', 'jus de pomme ..... 2', 'sirop ..... 1', 'café ..... 1', '*verre consigné 1 €'])
    b.add('name', cut(P, 'LA BULLE', 'bungee', 1100, 250, (246, 240, 226), (30, 60, 130), 10)); b.add('cafe', cut(P, 'café', 'pacifico', 520, 260, (244, 180, 40), (30, 60, 130), 9))
    for i in range(12): b.add('kid%d' % i, child(P, i).resize((250, 178), Image.LANCZOS))
    b.add('coffee', note(P, ['LA MACHINE EST', 'UNE PERSONNE.', 'Soyez gentils avec elle.'], 420, 280)); b.add('mats', note(P, ['ESCALADE', 'interdite pendant', 'les concerts (Kevin !)'], 420, 280, ink=(170, 20, 24))); b.add('judo', note(P, ['Mardi 17h: Judo', 'Mercredi: Atelier cirque', 'Jeudi: Chorale', 'Vendredi: Repair café', 'SAMEDI: LE BRUIT'], 440, 330, 'gochi')); b.add('lock', note(P, ['verrou cassé', '-> CHANTEZ'], 320, 220)); b.add('tilt', note(P, ['ballon d\'eau chaude:', '4 douches puis froid'], 380, 220, 'gochi'))
def curve_(pts, n=16):
    """A smooth line through points (Catmull-Rom)."""
    P_ = [pts[0]] + list(pts) + [pts[-1]]; out = []
    for a, b, c, d in zip(P_, P_[1:], P_[2:], P_[3:]):
        for i in range(n): t = i / n; out.append(tuple(.5 * (2 * b[k] + (c[k] - a[k]) * t + (2 * a[k] - 5 * b[k] + 4 * c[k] - d[k]) * t * t + (3 * b[k] - a[k] - 3 * c[k] + d[k]) * t ** 3) for k in (0, 1)))
    return out + [pts[-1]]
def swan(P, w=1100, h=860):
    """The swan of the docks, painted with a roller and a lot of love."""
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im); q = lambda L: [(x * w, y * h) for x, y in L]; W = (240, 238, 230, 255); K = (22, 24, 28, 255); B = (150, 172, 186, 255)
    for i in range(5): y = .86 + i * .028; d.line(curve_(q([(.03 + .04 * i, y), (.25, y + .015), (.5, y - .01), (.75, y + .015), (.97 - .05 * i, y)])), fill=(52, 104, 134, 255), width=13)
    body = curve_(q([(.30, .60), (.42, .52), (.56, .50), (.72, .46), (.93, .30), (.90, .50), (.84, .68), (.70, .82), (.48, .86), (.30, .82), (.20, .72), (.22, .62), (.30, .60)])); d.polygon(body, fill=W); d.line(body, fill=K, width=12, joint='curve')
    c = curve_(q([(.26, .74), (.20, .60), (.24, .46), (.31, .34), (.32, .22), (.25, .14), (.17, .16)]), 26)
    for r_, col in ((.060, K), (.050, W)): [d.ellipse((x - (r_ * (1.18 - .35 * i / len(c))) * w, y - (r_ * (1.18 - .35 * i / len(c))) * w, x + (r_ * (1.18 - .35 * i / len(c))) * w, y + (r_ * (1.18 - .35 * i / len(c))) * w), fill=col) for i, (x, y) in enumerate(c)]
    d.polygon(q([(.30, .70), (.40, .64), (.42, .80), (.30, .80)]), fill=W); d.polygon(q([(.145, .135), (.03, .235), (.05, .262), (.155, .222)]), fill=(232, 112, 32, 255), outline=K, width=9); d.polygon(q([(.150, .125), (.115, .165), (.155, .215), (.178, .170)]), fill=K); d.ellipse((.188 * w, .128 * h, .206 * w, .152 * h), fill=K)
    for a in range(4): d.line(curve_(q([(.40 + .05 * a, .66 - .028 * a), (.56 + .05 * a, .72 - .05 * a), (.72 + .045 * a, .66 - .08 * a), (.82 + .03 * a, .52 - .06 * a)])), fill=B if a % 2 else K, width=10, joint='curve')
    return worn(P, im, .12)
def ghent(P, b, sp):
    common(P, b, 'nl', sp, 'Sun 14 March 2027', ('CHINASTRAAT_CREW', 'zwaanzinnig'), dict(shower='warm water duurt even', cater='boven, aan de lange tafel', kitchen='wie eet, wast af', box='alleen kaart, sorry', cloak='1 munt', day='bus: park along\nthe water, NOT in it', cash='kaart / cash', first=7), ['witloof met ham (of zonder)', 'stoofvlees met bier', 'waterzooi, veggie', 'frieten van de hoek', 'sla, brood, kaas', '*rijstpap met bruine suiker', '*koffie staat altijd aan'], ['pintje 25 cl ..... 1 munt', 'zwaar bier ..... 2 munten', 'geuze ..... 2', 'wijn ..... 1,5', 'limonade ..... 1', 'water ..... gratis', '*1 munt = 3 euro', '*geen briefjes van 100'])
    b.add('swan', swan(P)); b.add('name', cut(P, 'CHINASTRAAT', 'ops', 1000, 170, (236, 232, 220))); b.add('bite', note(P, ['DE ZWAAN BIJT.', 'Echt. Vraag het', 'aan de lichtman.'], 420, 290)); b.add('kick', note(P, ['deur klemt:', 'schop links onder'], 360, 210, 'gochi')); b.add('table', note(P, ['DEZE TAFEL IS', '9 METER LANG', 'er is plaats.'], 420, 280, ink=(30, 70, 40))); b.add('gate', cut(P, 'POORT 3', 'ops', 420, 120, (240, 196, 40))); b.add('load', cut(P, 'MAX 5 T', 'ops', 380, 110, (236, 232, 220)))
def arnhem(P, b, sp):
    common(P, b, 'nl', sp, 'Tue 16 March 2027', ('WILLEMEEN-ARTIEST', 'dekatheetroos'), dict(shower='2 stuks. Allebei warm.', cater='woonkeuken, rechtdoor', kitchen='alles heeft een plek', box='ook voor de garderobemunt', cloak='munt 1 euro', day='cat is called Roos\nDO NOT FEED ROOS', cash='alleen pin', first=12), ['stamppot andijvie', 'gehaktbal van Henk', 'linzenballetjes (vegan)', 'salade uit de tuin', 'brood, kaas, hagelslag', '*vla. twee kleuren.', '*vaatwasser = links'], ['fluitje ..... 2,8', 'vaasje ..... 3,2', 'speciaal bier ..... 5', 'wijn ..... 4', 'fris ..... 2,6', 'thee ..... 2', 'tosti ..... 3,5', '*pinnen graag'])
    b.add('name', cut(P, 'WILLEMEEN', 'barc', 1000, 240, (246, 240, 226))); b.add('cat', note(P, ['ROOS IS GEVOERD.', 'Wat ze ook zegt.'], 420, 230)); b.add('label1', note(P, ['MOKKEN'], 260, 90, 'archivo')); b.add('label2', note(P, ['BESTEK'], 260, 90, 'archivo')); b.add('label3', note(P, ['THEE'], 260, 90, 'archivo')); b.add('label4', note(P, ['NIET DEZE'], 260, 90, 'archivo', ink=(190, 20, 24))); b.add('light', note(P, ['laatste doet het licht uit', '(groene knop)'], 420, 200, 'gochi')); b.add('bikes', note(P, ['GEEN FIETSEN', 'IN DE GANG'], 360, 200, 'archivo', (240, 200, 30)))
    for i in range(6): b.add('old%d' % i, P.aged(P.poster(20 + i), .55, .45, .5).resize((300, 424), Image.LANCZOS))
def oberhausen(P, b, sp):
    common(P, b, 'de', sp, 'Thu 18 March 2027', ('KULTTEMPEL_GAST', 'glueckauf1758'), dict(shower='Waschkaue. Bitte nicht singen. Doch.', cater='gibt Geld. Kiosk ist gegenüber.', kitchen='', box='Bändchen bleibt dran', cloak='1,50. Ohne Gewähr.', day='buyout 15 EUR p.p.\nask Uwe', cash='bar oder Karte', first=3), ['heute keine Küche', '15 Euro Buyout pro Nase', 'Pommes: Kiosk, 50 m', 'Döner: hinter der Brücke', 'Currywurst: siehe Kiosk', '*Kaffee hier umsonst', '*Uwe hat Mettbrötchen'], ['Pils 0,3 ..... 3,2', 'Pils 0,5 ..... 4,8', 'Weizen ..... 4,8', 'Wein ..... 4', 'Cola, Fanta-Ersatz ..... 3', 'Wasser ..... 2,5', 'Kurzer ..... 2,5', '*Pfand 1 Euro'])
    b.add('name', cut(P, 'KULTTEMPEL', 'frak', 1100, 250, (240, 236, 224))); b.add('kaue', cut(P, 'KAUE', 'barc', 460, 150, (24, 24, 28))); b.add('glueck', cut(P, 'GLÜCK AUF', 'frak', 700, 170, (236, 230, 214))); b.add('uwe', note(P, ['UWE FRAGEN.'], 420, 120)); b.add('locker', note(P, ['Spind 7 klemmt.', 'Seit 1986.'], 360, 200, 'gochi')); b.add('neon', note(P, ['Neonkreuz NICHT', 'berühren (aua)'], 380, 210, ink=(180, 20, 24))); b.add('safety', cut(P, 'HELMPFLICHT', 'barc', 640, 130, (244, 196, 30)))
def berlin(P, b, sp):
    common(P, b, 'de', sp, 'Fri 19 March 2027', ('so-gast', 'kinoramas'), dict(shower='eine. Für alle. Zettel an der Tür.', cater='Döner. Immer Döner.', box='keine Diskussion', cloak='2 Euro, kein Verlass', day='NO photos in the hall\nNO exceptions', cash='nur bar', first=9), ['Döner', 'Döner ohne Fleisch', 'Dürüm', 'Linsensuppe (gut!)', 'Falafel', 'Ayran, Kiste', '*Schokolade ist versteckt'], ['Bier 0,33 ..... 3,5', 'Bier 0,5 ..... 4,5', 'Sekt aufs Haus ..... 0', 'Mate ..... 3', 'Mate mit Schuss ..... 6', 'Wasser ..... 2', 'Leitungswasser ..... 0', '*Kein Geld? Reden.'], 7)
    b.add('name', cut(P, 'SO 36', 'anton', 700, 330, (240, 236, 224))); b.add('rules', note(P, ['Kein Rassismus.', 'Kein Sexismus.', 'Keine Fotos.', 'Kein Problem.'], 440, 420, 'typew')); b.add('door', note(P, ['KLINGEL KAPUTT', 'laut sein.'], 380, 220)); b.add('long', note(P, ['bis zur Bühne:', '36 m. Trinkt was.'], 400, 210, 'gochi'))
    q = random.Random(4); T = ['KREUZBERG BLEIBT', 'HIER WAR MAL EIN KINO', 'laut & unbequem', 'MIETE = KUNST?', 'NIE WIEDER', 'wir bleiben alle', 'zu laut? zu alt', 'BVG ist unser Taxi', 'ZONE 36', 'schlaf ist für montag', 'NO GODS NO SOUNDCHECK', 'Tante Inge lebt', 'KÖTI', 'wer das liest kommt zu spät']
    for i, t in enumerate(T): b.add('tag%d' % i, cut(P, t, ['wet', 'marker', 'sedg', 'knew', 'salt'][i % 5], 460, 110, [(236, 232, 224), (214, 40, 44), (30, 30, 34), (40, 110, 200), (232, 190, 40), (40, 150, 90), (226, 90, 160)][i % 7]))
def pack(b, W, HH, pad=6):
    """Fits everything into one picture, using the gaps."""
    free = [(pad, pad, W - pad, HH - pad)]; im = Image.new('RGBA', (W, HH), (0, 0, 0, 0)); out = {}; low = 0
    for n, q in sorted(b.items, key=lambda t: -(t[1].height * 3 + t[1].width)):
        w, h = q.width + pad, q.height + pad; fit = [f for f in free if f[2] - f[0] >= w and f[3] - f[1] >= h]
        if not fit: print('NO ROOM for', n); continue
        x0, y0, x1, y1 = min(fit, key=lambda f: (f[1] + h, f[0])); im.paste(q, (x0, y0)); out[n] = [x0 / W, 1 - (y0 + q.height) / HH, (x0 + q.width) / W, 1 - y0 / HH, q.width / q.height]; low = max(low, y0 + h); new = []
        for f in free:
            if x0 >= f[2] or x0 + w <= f[0] or y0 >= f[3] or y0 + h <= f[1]: new.append(f); continue
            for g in ((f[0], f[1], x0, f[3]), (x0 + w, f[1], f[2], f[3]), (f[0], f[1], f[2], y0), (f[0], y0 + h, f[2], f[3])):
                if g[2] - g[0] > 40 and g[3] - g[1] > 40: new.append(g)
        free = [f for i, f in enumerate(new) if not any(j != i and g[0] <= f[0] and g[1] <= f[1] and g[2] >= f[2] and g[3] >= f[3] and (g != f or j < i) for j, g in enumerate(new))]
    a = np.asarray(im).copy(); c = np.asarray(im.filter(ImageFilter.GaussianBlur(6))).astype(np.float32); m = a[..., 3] < 8; al = np.maximum(c[..., 3:4], 1); a[..., :3][m] = np.clip(c[..., :3] / al * 255, 0, 255).astype(np.uint8)[m]; print('filled to %.2f' % (low / HH)); return Image.fromarray(a, 'RGBA'), out
def make(id):
    sp = json.load(open(H + '/specs/%s.json' % id, encoding='utf8')); lang = {'France': 'fr', 'Belgium': 'nl', 'Netherlands': 'nl'}.get(sp['country'], 'de'); P = paper_for(sp['venue'], sp['city'], DAYS[lang]); P.r.seed(sum(map(ord, id))); P.H = CACHE; P.OUT = CACHE
    b = P.Book('sign', 8, 8); globals()[id](P, b, sp); a, d = pack(b, 2048, sp.get('sheet', 4096)); os.makedirs(TEX, exist_ok=True); a.save(TEX + '/sign_%s_d.png' % id, compress_level=9); json.dump(d, open(H + '/signs/%s.json' % id, 'w')); print(id, len(d), 'things', os.path.getsize(TEX + '/sign_%s_d.png' % id) // 1024, 'KB')
    for k in 'anton bebas archivo bungee pacifico barc barb abril frak ops marker mono2 lobster typew'.split(): P.font(k, 20)
if __name__ == '__main__': [make(i) for i in sys.argv[1:]]
