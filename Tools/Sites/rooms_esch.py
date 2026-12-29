"""Kulturfabrik, Esch-sur-Alzette: a slaughterhouse that became clean, rich and a little unsure of itself. One goes in through the cold store, past a door as thick as an arm. The cattle hall has a saw-tooth roof, white tiles to the shoulder and all its overhead rails and hooks, painted gold. Signs come in three languages with corrections in pen. A bistro with tablecloths feeds the bands, there are three showers, and the curtains in the dressing rooms are so good that somebody wrote them a letter."""
view((0, 1.65, 18), (0, 2.6, 40), 20); X0, X1, HZ0, HZ1, XC, VY, PY = -9.6, 9.6, 17.2, 45.6, 0, 6.3, 8.5; ED, DK, PER = 37.2, 1.0, 4.8; TW, LW, OB = 'tile_white', 'limewash', 'brick_ochre'
mats(dict(limewash=_t('painted_plaster_wall', 2.6, (.96, .93, .86), (0, .3)), brick_ochre=_t('cream_brick', 1.7, (1.0, .84, .58), (0, .4)), sandst=_t('concrete_wall_008', 2.5, (1.10, .92, .74), (0, .35)), goldp=_c((.78, .52, .14), (.45, .7)), frost=_c((.80, .86, .90), (.1, .35)), enamelw=_c((.82, .82, .78), (.45, .7)), slabfloor=_t('concrete_floor_worn_001', 2.4, (.74, .74, .72), (.1, .5)), heavy=_t('velvet', .5, (.06, .22, .20), (0, .25)), heavy2=_t('velvet', .5, (.46, .28, .06), (0, .25)), linen=_c((.84, .82, .77), (0, .2)), oakp=_t('oak_veneer_01', 1.4, (1, .92, .8), (.2, .5))))
# ---- plan: the cattle hall and the cold store in front of it
room('foyer', -4.0, 4.0, 12.4, 16.8, 0, 3.3, dict(W=TW, E=TW, S=TW, N=TW), 'tile_floor', 'frost', None, None, .55, '', 'small', ev=.2)
room('shop', X0, -4.2, 12.4, 16.8, 0, 3.3, dict(W=LW, E=TW, S=LW, N=LW), 'slabfloor', 'ceil_white', None, ('tile_white', 1.6), .5, '', 'small', ev=.16)
room('wc_public', 4.2, X1, 12.4, 16.8, 0, 3.0, dict(W=TW, E=TW, S=TW, N='tile_green'), 'tile_floor', 'ceil_white', None, None, .6, 'wc_public', 'small', .3, 'enamelw')
room('hall', X0, X1, HZ0, HZ1, 0, VY, dict(W=LW, E=LW, S=LW, N='blk_brick'), 'slabfloor', None, None, ('tile_white', 1.62), .48, '', 'hall', ev=.06, top=True)
# ---- plan: the offal house, now the pleasant part
room('load', 10.4, 14.1, 30.4, 39.3, 0, 3.7, dict(W=OB, E=LW, S=OB, N=LW), 'slabfloor', 'boards_white', None, None, .52, 'stairs', 'corridor', ev=.15)
room('wc_back', 11.6, 14.1, 39.5, 40.9, 0, 2.7, TW, 'tile_floor', 'ceil_white', None, None, .62, 'wc_back', 'small', .8)
for i, (z0, z1, m) in enumerate(((41.1, 42.5, 'tile_green'), (42.7, 44.1, 'tile_blue2'), (44.3, HZ1, 'tile_white'))): room('shower' + ('' if i == 0 else str(i + 1)), 11.6, 14.1, z0, z1, 0, 2.6, dict(W=m if m != 'tile_blue2' else 'tile_long', E=TW, S=TW, N=TW), 'tile_floor', 'ceil_white', None, None, .62, 'shower', 'small', .8)
room('corridor', 14.3, 15.7, 30.4, HZ1, 0, 2.9, dict(W=LW, E=LW, S=LW, N='goldp'), 'tile_red', 'ceil_white', 'oakp', ('tile_white', 1.3), .56, 'corridor', 'corridor', ev=.16)
room('resto', 15.9, 19.6, 30.4, 34.6, 0, 2.9, dict(W=LW, E=LW, S=LW, N=LW), 'parquet', 'ceil_white', 'oakp', ('oakp', 1.05), .58, 'resto', 'small', ev=.2)
room('kitchen', 15.9, 19.6, 34.8, 36.7, 0, 2.9, TW, 'tile_red', 'ceil_white', None, None, .64, 'kitchen', 'small', ev=.2)
room('office', 15.9, 19.6, 36.9, 38.5, 0, 2.8, LW, 'parquet', 'ceil_white', 'oakp', None, .6, 'office', 'small', .3, ev=.12)
room('dressing', 15.9, 19.6, 38.7, 42.3, 0, 2.8, LW, 'parquet', 'ceil_white', 'oakp', None, .55, 'dressing', 'small', .4, ev=.18)
room('dressing2', 15.9, 19.6, 42.5, HZ1, 0, 2.8, LW, 'parquet', 'ceil_white', 'oakp', None, .55, 'dressing2', 'small', .3, ev=.18)
for a in (('z', 12, -10, 10, -.15, 7.2, -1, 'front'), ('x', -10, 12, 46, -.15, 6.45, -1, 'side'), ('x', 10, 12, 30, -.15, 6.45, 1, 'side'), ('x', 10, 30, 46, 4.2, 6.45, 1, 'side'), ('z', 46, -10, 10, -.15, 6.45, 1, 'side'), ('z', 30, 10, 20, -.15, 4.2, -1, 'annex'), ('x', 20, 30, 46, -.15, 4.2, 1, 'annex'), ('z', 46, 10, 20, -.15, 4.2, 1, 'annex')): outer(OB, *a)
def tag(item, side=1, w_=.30): return lambda s, w, h: sign(item, s * w / 2, 1.6, .023 * side, (0, 0, side), w_)
door('public', 'z', 12.2, 0, 2.1, 2.5, 0, 'heavyteal' if False else 'dark_grey', double=True, into=-1, style='port', back='enamelw', en='Kulturfabrik', fr='Kulturfabrik', trim='sandst', room='outside')
hole('z', 17.0, -.6, 2.4, 0, 2.6, 'hole', TW, step='slabfloor'); hole('x', -4.1, 14.4, 2.2, 0, 2.4, 'hole', TW, step='slabfloor')
door('wc', 'x', 4.1, 13.6, .95, 2.05, 0, 'enamelw', into=1, hinge=0, en='Toilets', fr='Toilettes', trim='goldp', room='foyer', extra=lambda s, w, h: sign('wc', s * w / 2, 1.58, -.022, (0, 0, -1), .40))
door('load', 'z', 30.2, 11.95, 2.0, 2.6, 0, 'dark_grey', double=True, into=-1, style='fire', back='enamelw', en='Load-in', fr='Chargement', trim='sandst', room='outside')
door('loadin', 'x', 10.0, 31.8, 1.5, 2.3, 0, 'enamelw', double=True, into=-1, style='fire', back='enamelw', en='Hall', fr='Salle', trim='goldp', room='load', start=1); door('stage', 'x', 10.0, 38.25, 1.8, 2.25, DK, 'dark_grey', double=True, into=-1, style='fire', back='enamelw', en='Stage', fr='Scène', trim='goldp', room='load', start=1)
door('backstage', 'z', 30.2, 15.0, 1.0, 2.15, 0, 'enamelw', into=1, hinge=1, back='enamelw', en='Artists', fr='Artistes', trim='sandst', room='outside'); hole('x', 14.2, 33.0, 1.2, 0, 2.2, 'hole', LW, step='tile_red')
hole('x', 15.8, 32.0, 1.4, 0, 2.2, 'hole', 'oakp', step='parquet'); hole('x', 15.8, 35.7, .95, 0, 2.1, 'hole', 'oakp', step='tile_red'); hole('z', 34.7, 18.0, 1.7, 1.02, 2.0, 'hole', 'oakp', step='marble')
for n_, c_, z_, it_, sd, hi in (('office', 15.8, 37.7, 'office', -1, 0), ('dressing', 15.8, 39.4, 'dress1', -1, 0), ('dressing2', 15.8, 43.2, 'dress2', -1, 0), ('shower', 14.2, 41.8, 'shower', 1, 1), ('shower2', 14.2, 43.4, 'shower', 1, 1), ('shower3', 14.2, 44.95, 'shower', 1, 1)): door(n_, 'x', c_, z_, .86, 2.05, 0, 'oakp' if c_ > 15 else 'enamelw', into=-sd, hinge=hi, lock=None if n_ == 'office' else n_, start=1 if n_ == 'office' else 0, room='corridor', trim='oakp', en='Production' if n_ == 'office' else '', fr='Production' if n_ == 'office' else '', extra=tag(it_, sd))
door('wc_back', 'x', 14.2, 40.2, .84, 2.05, 0, 'enamelw', into=-1, hinge=1, lock='wc_back', room='corridor', trim='oakp', extra=lambda s, w, h: paper('p_both', s * w / 2, 1.6, .023, (0, 0, 1), .15, 0))
for x in (-7.9, -5.6, 5.6, 7.9): window('z', 12.2, x, 1.25, 1.35, 2.9, 'white_paint', 2, 3, 'glass_frost' if x > 0 else 'glass', .8, sill='sandst', reveal=TW if x > 0 else LW, arch=.35)
for x in (-7.9, -5.6, -3.3, 3.3, 5.6, 7.9): window('z', 12.2, x, 1.25, 4.2, 6.1, 'white_paint', 2, 4, 'glass_dirty', .5 if x in (-3.3, 5.6) else 0, sill='sandst', fake=True, arch=.45)
for z, w, r_ in ((32.5, 2.6, LW), (35.75, 1.2, TW), (37.7, 1.0, LW), (40.5, 1.9, LW), (44.0, 1.8, LW)): window('x', 19.8, z, w, .95, 2.35, 'white_paint', 3 if w > 1.5 else 2, 3, 'glass', .9, sill='sandst', reveal=r_)
window('z', 30.2, 17.8, 2.4, .85, 2.45, 'white_paint', 4, 3, 'glass', .9, sill='sandst', reveal=LW)
for z in (20.0, 24.8): window('x', 9.8, z, 1.8, 3.1, 5.2, 'white_paint', 3, 4, 'L.sky.40', .45, sill='sandst', reveal=LW, arch=.4)
for z in (20.0, 24.8, 29.6, 34.4): window('x', -9.8, z, 1.8, 3.1, 5.2, 'white_paint', 3, 4, 'L.sky.36', .45, sill='sandst', reveal=LW, arch=.4)
raise_walls(); trims(); windows(); print('walls'); redraw()
# ================================================================ outside
TEETH = [(HZ0 + PER * i, min(HZ0 + PER * (i + 1), 46.0)) for i in range(6)]
flat_roof((-10, 10, 12, 17.2), 6.2, OB, 'zinc', 0, .4); pitched_roof((10, 20, 30, 46), 4.2, 5.9, 'slate', .25, 'z', OB); St.room = 'outside'
with obj('teeth', room='outside', layer='Ground', col='none'):
    for a, b in TEETH:
        quad('zinc', (-10.15, PY + .16, a - .1), (10.15, PY + .16, a - .1), (10.15, VY + .16, b), (-10.15, VY + .16, b), (0, PER, 2.2)); quad('white_paint', (-10, VY + .1, a - .1), (10, VY + .1, a - .1), (10, VY + .55, a - .1), (-10, VY + .55, a - .1), (0, 0, -1)); quad('glass_dirty', (-9.7, VY + .55, a - .07), (9.7, VY + .55, a - .07), (9.7, PY - .05, a - .07), (-9.7, PY - .05, a - .07), (0, 0, -1)); [St.geo.add(OB, [(x, VY + .14, a - .1), (x, PY + .16, a - .1), (x, VY + .14, b)], [(s, 0, 0)] * 3, [(a, VY), (a, PY), (b, VY)], [[0, 1, 2]]) for x, s in ((-10, -1), (10, 1))]
        [box('white_paint', x, VY + .5, a - .10, .07, PY - VY - .5, .05, .003) for x in np.linspace(-9.75, 9.75, 14)]
with obj('front_dress', room='outside', col='none'):
    box('sandst', 0, -.12, 11.95, 20.1, .85, .12, .01); box('sandst', 0, 3.55, 11.93, 20.1, .20, .16, .012); [box(OB, x, .7, 11.94, .62, 6.4, .14, .006) for x in (-9.7, -4.45, 4.45, 9.7)]; [box('sandst', x, 3.55, 11.90, .70, .30, .22, .015) for x in (-9.7, -4.45, 4.45, 9.7)]; box('sandst', 0, 7.12, 11.95, 20.3, .26, .30, .02)
    for w, y, h in ((9.4, 7.38, .55), (6.2, 7.93, .55), (3.2, 8.48, .50)): box(OB, 0, y, 12.12, w, h, .44, .004); [box('sandst', s * (w / 2 - .35), y + h - .01, 12.10, .74, .09, .52, .012) for s in (-1, 1)]
    box('sandst', 0, 8.97, 12.10, 3.3, .10, .54, .015); [box('sandst', s * 1.32, -.12, 11.93, .42, 2.78, .20, .012) for s in (-1, 1)]; cv = curve(-1.35, 1.35, 2.62, 3.28, 14); [beam('sandst', (*p, 11.93), (*q_, 11.93), .22, .42, .004) for p, q_ in zip(cv, cv[1:])]; quad('dark_grey', (-1.2, 2.52, 11.985), (1.2, 2.52, 11.985), (1.0, 3.05, 11.985), (-1.0, 3.05, 11.985), (0, 0, -1)); cyl('sandst', 0, 4.95, 11.80, .82, .2, 40, .02, 'z')
    [tube('zinc', [(x, 7.0, 11.86), (x, 0, 11.86)], .055, 12) for x in (-9.2, 9.2)]
put('bull_head', 0, 4.95 - .28, 11.72, 0, 1.05, room='outside', col='none')
with obj('name', room='sign', col='none'):
    with at(0, 6.32, 11.90): letters('KULTURFABRIK', 'archivo', .56, 'L.sign.3000', .06, 'goldp')
light('name', 'point', -2.0, 6.5, 11.0, 'sign', 700, 3000, 6, room='sign'); light('name', 'point', 2.0, 6.5, 11.0, 'sign', 700, 3000, 6, room='sign'); light('bull', 'spot', 0, 3.9, 11.1, 'sign', 900, 2900, 4, (0, .8, .6), angle=70, inner=30, room='sign')
for x in (-1.9, 1.9):
    with at(x, 2.55, 11.95): walllamp('globe', 0, 0, 'court', 650, 2800, 5, out=.3)
with at(11.95, 3.05, 30.0): walllamp('bulkhead', 0, 0, 'court', 3200, 3600, 9, out=.6)
with at(15.0, 2.65, 30.0): walllamp('globe', 0, 0, 'court', 800, 2800, 6, out=.35)
with obj('annexdress', room='outside', col='none'): box('sandst', 15, -.12, 29.95, 10.1, .55, .12, .01); box('sandst', 15, 3.92, 29.92, 10.2, .20, .18, .012); [box('heavy2', 17.8 + s * .02, 2.55, 29.4, 2.8, .06, 1.2, .004) for s in (0,)]; quad('heavy2', (16.4, 2.55, 28.8), (19.2, 2.55, 28.8), (19.2, 3.1, 29.98), (16.4, 3.1, 29.98), (0, 1.18, -.55)); quad('heavy2', (16.4, 2.32, 28.8), (19.2, 2.32, 28.8), (19.2, 2.55, 28.8), (16.4, 2.55, 28.8), (0, 0, -1))
sign('crochet', 17.8, 2.435, 28.79, (0, 0, -1), 2.0); sign('triload', 13.4, 1.9, 29.985, (0, 0, -1), .55); print('outside'); redraw()
# ================================================================ the cattle hall
St.room = 'hall'; CX = 6.9; CZ = [a for a, b in TEETH][1:]
with obj('sawtooth', layer='Ground', col='none'):
    for a, b in TEETH:
        e = min(b, HZ1); ye = VY + (PY - VY) * (b - e) / (b - a); quad('boards_white', (X0, PY, a), (X1, PY, a), (X1, ye, e), (X0, ye, e), (0, -(b - a), -(PY - VY)), [(0, a), (19.2, a), (19.2, e), (0, e)]); [St.geo.add(LW, [(x, VY, a), (x, PY, a), (x, ye, e), (x, VY, e)], [(s, 0, 0)] * 4, [(a, VY), (a, PY), (e, ye), (e, VY)], [[0, 1, 2], [0, 2, 3]]) for x, s in ((X0, 1), (X1, -1))]
        quad(LW, (X0, VY, a + .01), (X1, VY, a + .01), (X1, VY + .55, a + .01), (X0, VY + .55, a + .01), (0, 0, 1)); Plan.panes.append(dict(p=[0, 7.6, round(a + .4, 3)], d=[0, 0, 1], size=[18.6, 1.6], share=.30, room='hall', area=18.6 * 1.6))
with obj('sawglass', col='none', shadow=False): [quad('L.sky.46', (X0, VY + .55, a + .012), (X1, VY + .55, a + .012), (X1, PY, a + .012), (X0, PY, a + .012), (0, 0, 1)) for a, b in TEETH]
with obj('sawbars', col='none'): [[box('white_paint', x, VY + .55, a + .035, .045, PY - VY - .55, .04, 0) for x in np.linspace(X0 + .02, X1 - .02, 20)] + [box('white_paint', 0, y, a + .035, 19.2, .05, .05, 0) for y in (VY + .53, VY + 1.36)] for a, b in TEETH]
with obj('castcolumns', col='box'): [cyl('enamelw', s * CX, 0, z, .115, 5.9, 18, .004) for s in (-1, 1) for z in CZ]
with obj('castdress', col='none'):
    for s in (-1, 1):
        for z in CZ: lathe('enamelw', [(.24, 0), (.24, .10), (.17, .16), (.19, .24), (.13, .34)], s * CX, 0, z, 18); lathe('enamelw', [(.115, 0), (.15, .05), (.13, .10), (.22, .30), (.24, .36), (0, .36)], s * CX, 5.55, z, 18); [tube('enamelw', [(s * CX, 5.0, z), (s * CX + k * .35, 5.25, z), (s * CX + k * .95, 5.85, z)], .035, 8, .1) for k in (-1, 1)]
    for z in CZ: ibeam('enamelw', X0, z, X1, z, VY - .02, .40, .20); tube('steel', [(-CX, 5.5, z), (CX, 5.5, z)], .014, 8); [tube('steel', [(x, 5.5, z), (x, 5.9, z)], .010, 6) for x in (-2.3, 2.3)]
with obj('rails', col='none'):                                                   # the rails the cattle travelled on, gold now
    for x in (-CX, -2.3, 2.3, CX): box('goldp', x, 4.12, 26.6, .035, .16, 18.4, .004); box('goldp', x, 4.27, 26.6, .09, .02, 18.4, .002); [tube('goldp', [(x, 4.28, z), (x, 5.5 if abs(x) < 3 else 4.9, z)], .016, 7) for z in np.arange(17.9, 36, 2.4)]
    for s in (-1, 1):                                                            # and the switches between them
        pts = [(s * 2.3, 23.2), (s * 2.6, 24.4), (s * 3.6, 25.4), (s * 5.4, 26.3), (s * 6.5, 27.2), (s * CX, 28.4)]; [beam('goldp', (a, 4.20, c), (b, 4.20, d), .035, .16, .003) for (a, c), (b, d) in zip(pts, pts[1:])]
q = random.Random(12)
def hook(x, z, y=4.12):
    lathe('goldp', [(0, -.02), (.045, -.016), (.045, .016), (0, .02)], x - .035, y + .20, z, 12, 'x'); box('goldp', x - .03, y - .16, z, .012, .36, .05, .002); a = q.uniform(-.5, .5); c, s = math.cos(a), math.sin(a); tube('goldp', [(x - .03, y - .14, z), (x - .03, y - .42, z), (x - .03 + .05 * c, y - .53, z + .05 * s), (x - .03 + .12 * c, y - .50, z + .12 * s), (x - .03 + .135 * c, y - .38, z + .135 * s)], .010, 7, .05)
for k, x in enumerate((-CX, -2.3, 2.3, CX)):
    with obj('hooks', col='none'):
        z = 18.0 + .3 * k
        while z < 35.4: hook(x, z); z += q.choice([.28, .3, .34, .9, 1.4, 2.1])
with obj('drains', col='none', shadow=False): [(box('grating', x, .001, 27.0, .24, .004, 19.0, 0), [box('steel', x + s * .135, .001, 27.0, .02, .006, 19.0, 0) for s in (-1, 1)]) for x in (-4.6, 4.6)]
with obj('tilecap', col='none'): [box('enamelw', x + s * .012, 1.62, (HZ0 + ED) / 2, .03, .05, ED - HZ0, .008) for x, s in ((X0, 1), (X1, -1))]
stage_set(XC, ED, 10.0, 7.0, DK, 0, 3.7, VY - .25, mon=-1, pa=5.8, rear=44.0, stick=8, front='velvet', truss=10.6, legs=True, bright=1.5)
with at(XC, 0, 28.0): foh_set(3.8, 2.1, .2, 'velvet')
zone('foh', -2.3, 2.3, -.1, 3.6, 26.6, 29.4, 'hall')
with obj('wingdeck', room='wings', layer='Ground', col='mesh'):
    for a, b in ((X0, -5.0), (5.0, X1)): plate('blk_ply', [(a, ED), (b, ED), (b, HZ1), (a, HZ1)], DK); quad('blk_ply', (a, 0, ED + .02), (b, 0, ED + .02), (b, DK, ED + .02), (a, DK, ED + .02), (0, 0, -1))
    plate('blk_ply', [(-5.0, 44.18), (5.0, 44.18), (5.0, HZ1), (-5.0, HZ1)], DK)
with at(-8.6, 0, ED - 5 * .29): stair(1.2, 5, DK / 5, .29, 'blk_ply', nose='alu', rails=(1,))
with at(8.6, 0, ED - 5 * .29): stair(1.2, 5, DK / 5, .29, 'blk_ply', nose='alu', rails=(-1,))
with obj('blacks', room='wings', col='none'): [curtain('velvet', (a, ED + .1), (b, ED + .1), DK + .02, 5.3, .2, .055, 6 + int(a) % 3, 8) for a, b in ((-7.9, -5.05), (5.05, 7.9))]; [tube('blk_metal', [(a, 5.33, ED + .1), (b, 5.33, ED + .1)], .022, 10) for a, b in ((X0, -5.0), (5.0, X1))]
for i in range(9): put('barrier', XC - 4.0 + i, 0, ED - 1.2, 0, room='hall')
with on('hall', 'W', 26.2): bar_set(7.0, 'tile_white', 'marble', back='shelves', backmat='enamelw', pend=None, taps=4, workers=4, n=10, k=2700, seed=191, foot='goldp', panel='tiles', h=1.1, lum=700)
zone('hallbar', X0, -5.4, -.1, 3.4, 22.4, 30.2, 'hall'); sign('drinks', X0 + .03, 2.7, 26.2, (1, 0, 0), .9)
for z in (23.6, 26.2, 28.8): lamp('shade', -7.6, 3.05, z, 'hallbar', 620, 2600, 5, drop=.2, shadow=z == 26.2); hang('goldp', -7.6, z, 3.05, 4.12)
for i, (x, z) in enumerate(((7.0, 20.6), (6.0, 24.6), (7.6, 27.6), (-5.2, 20.4), (7.8, 33.4))): put('barrel_table', x, 0, z, 0, room='hall'); put('cloth_white', x, 0, z, 0, .001, room='hall', col='none') if False else None; put(['pint', 'mug', 'beer'][i % 3], x + .1, size('barrel_table')[1] + .002, z, 0, room='hall', col='none')
with obj('hallsigns', col='none', shadow=False): sign('bull', 5.4, 3.4, HZ0 + .006, (0, 0, 1), 3.2); sign('crochets', X1 - .006, 2.2, 22.4, (-1, 0, 0), .5); sign('triway', -.6, 2.95, HZ0 + .006, (0, 0, 1), .9); sign('ears', 2.0, 2.0, HZ0 + .006, (0, 0, 1), .5); [sign('poster%d' % i, X1 - .006, 2.05 + .1, z, (-1, 0, 0), .5, 0) for i, z in ((1, 18.6), (4, 28.6), (2, 29.3))]; [sign('n%d' % (i + 1), s * CX, 3.2, z - .122, (0, 0, -1), .20) for i, (s, z) in enumerate(((-1, 22.0), (1, 22.0), (-1, 31.6), (1, 31.6)))]
put('exit', -.6, 2.72, HZ0 + .06, 180, room='hall', col='none'); put('extinguisher', 1.1, 0, HZ0 + .25, 180, room='hall', col='none')
stains([(-6, 8, 19, 35)], 34, 121, .002, (.12, .5)); mess([(-5, 8, 20, 35)], 12)
lk = (XC, DK, 41); q = random.Random(51)
for x, z in ((3.4, 19.4), (-1.6, 20.2), (1.2, 21.0), (4.6, 21.8), (-3.8, 21.6), (-1.8, 23.8), (3.2, 24.2), (6.2, 26.4), (-3.6, 27.2), (3.6, 28.2), (5.4, 29.6), (-3.8, 30.2), (8.2, 30.4)): spot('tiers', x, 0, z, q.uniform(-10, 10), 'stand', '', lk)
for x, z, ry in ((6.4, 20.7, -20), (5.4, 24.7, 20), (7.0, 27.6, -20), (-4.6, 20.5, 15)): spot('tiers', x, 0, z, ry, 'lean', '', lk)
pit_spots(-5.4, 5.8, 31.0, 35.4, 20, 0, lk); zone('pit', X0, X1, -.2, VY, 30.4, ED, 'hall'); zone('tiers', X0, X1, -.2, VY, HZ0, 30.4, 'hall')
crowd((-5.0, 5.0, 32.6, 35.8, 0, True, 0), (-6.2, 6.4, 30.0, 32.6, 0, False, .3), (-5.4, -2.6, 22.0, 30.0, 0, False, .55), (2.6, 6.4, 22.0, 30.0, 0, False, .55), (-4.6, 5.0, 19.0, 22.0, 0, False, .8)); Plan.site.update(crowdDoor=[-.6, 0, 17.9], echo='hall')
for z in (21.6, 26.4, 31.2, 35.4):
    for x in (-4.6, 0, 4.6): put(relit('batten_x', 'hall_work', 4300), x, 4.9, z, 90, room='hall', col='none'); hang('blk_metal', x, z, 4.9, 6.4)
    light('hall_work', 'point', 0, 4.6, z, 'hall_work', 8600, 4300, 14)
light('hall_work_s', 'spot', 0, 5.9, 27.4, 'hall_work', 16000, 4300, 17, (0, -1, .03), angle=150, inner=90, shadow=True)
for x, z, sh in ((-4.6, 19.8, 0), (4.6, 19.8, 1), (4.6, 24.6, 0), (-4.6, 32.2, 1), (4.6, 29.4, 0), (4.6, 33.8, 0)): lamp('shade', x, 5.0, z, 'hall_house', 1000, 2700, 8, drop=.25, shadow=bool(sh), s=1.5); hang('blk_metal', x, z, 5.0, 6.5)
for x, z in ((-2.3, 21.0), (2.3, 21.0), (2.3, 30.0), (-2.3, 30.0)): light('goldwash', 'spot', x + .5, 3.0, z, 'hall_house', 420, 2500, 4, (-.25, 1, .1), angle=100, inner=30)
Plan.sees['foyer'] = ['hall', 'shop']; Plan.sees['shop'] = ['foyer']; Plan.sees['hall'] = ['foyer', 'wings', 'load']; Plan.sees['load'] = ['hall', 'wings', 'corridor']; Plan.sees['corridor'] = ['load', 'resto', 'kitchen']; Plan.sees['resto'] = ['kitchen', 'corridor']; Plan.sees['kitchen'] = ['resto', 'corridor']
for x, z, ry, p in ((5.7, 39.2, 262, 'stand'), (6.2, 41.0, 250, 'lean'), (8.2, 43.6, 235, 'stand'), (-5.8, 41.6, 100, 'stand'), (-7.6, 43.4, 110, 'lean'), (5.9, 43.0, 240, 'stand')): spot('wings', x, DK, z, ry, p, '', (XC, DK, 41))
zone('wings', X0, -5.0, -.1, VY, ED, HZ1, 'hall'); zone('wings', 5.0, X1, -.1, VY, ED, HZ1, 'hall')
with at(0, DK, 0): cases([('case_cube', -8.9, 39.4, 0, 2), ('case_cube', -8.9, 40.3, 0, 2), ('case_long', -8.8, 42.0, 90, 1), ('case_cube', 9.0, 45.0, 0, 2)], 'wings')
for x, z in ((7.6, 41.4), (-7.0, 41.4)): light('wing', 'point', x, 3.0, z, 'running', 130, 6000, 6, room='wings', colour=(.12, .25, 1)); light('wing_work', 'point', x, 4.4, z, 'stage_work', 2200, 4300, 8, room='wings')
print('hall'); redraw()
# ================================================================ the cold store
view((0, 1.65, 12.8), (-.4, 1.4, 17), 12); St.room = 'foyer'
with obj('coldpipes', col='none'):
    for i in range(15): z = 12.75 + i * .265; tube('frost', [(-3.85, 3.02, z), (3.85, 3.02, z)], .030, 9); i % 2 == 0 and i < 14 and tube('frost', [(3.85, 3.02, z), (3.94, 3.02, z + .13), (3.85, 3.02, z + .265)], .030, 9, .04); i % 2 and i < 14 and tube('frost', [(-3.85, 3.02, z), (-3.94, 3.02, z + .13), (-3.85, 3.02, z + .265)], .030, 9, .04)
    [box('goldp', x, 3.055, 14.6, .05, .03, 4.2, .003) for x in (-2.6, 0, 2.6)]
with obj('colddoor', col='box'):                                                 # as thick as an arm, open for good
    box('enamelw', 2.05, .06, 16.62, 2.45, 2.62, .30, .06); box('steel', 2.05, .22, 16.462, 2.05, 2.30, .02, .03); [box('steel', .98, y, 16.45, .62, .11, .05, .012) for y in (.45, 2.05)]; [cyl('steel', .74, y - .06, 16.60, .055, .24, 16, .008) for y in (.45, 2.05)]
    tube('steel', [(2.95, 1.05, 16.44), (2.95, 1.15, 16.32), (2.45, 1.25, 16.30)], .022, 10, .05); box('steel', 2.95, 1.0, 16.44, .16, .24, .05, .01); box('dark_grey', 2.05, .0, 16.62, 2.40, .07, .26, .01)
with obj('foyersigns', col='none', shadow=False): sign('froid', 2.05, 1.75, 16.450, (0, 0, -1), .52, -1); sign('triwc', 3.994, 1.75, 14.8, (-1, 0, 0), .55); sign('trihall', -.6, 2.80, 16.794, (0, 0, -1), .9); sign('evac', -2.6, 1.6, 16.794, (0, 0, -1), .34); sign('box', -2.9, 2.35, 12.406, (0, 0, 1), .8); [sign('poster%d' % i, 3.994, 1.65, z, (-1, 0, 0), .5, 0) for i, z in ((0, 15.6), (3, 16.2))]
with on('foyer', 'S', -2.7): box_set('box', 1.6, z=-.95)
zone('box', -4.0, -1.5, -.1, 3.2, 12.4, 14.4, 'small'); put('exit', 0, 2.72, 12.46, 180, room='foyer', col='none'); put('extinguisher', 1.5, 0, 12.65, 180, room='foyer', col='none'); guards(0, 12.0, -1, 2.8)
for x, sh in ((-2.4, 0), (1.6, 1)): lamp('tubeline', x, 2.92, 14.2, 'foyer', 1500, 3300, 6, shadow=bool(sh))
St.room = 'shop'
with on('shop', 'N', -6.9): merch_set(4.4, lampy=2.4)
with on('shop', 'W', 13.8): put('number_rail', 0, 0, -.40, 0, .85, col='box'); [put(k, -.6 + j * .24, 1.31, -.44, 90 + jit(5), (.9, 1.0, 1.5), col='none') for j, k in enumerate(('shirt_grey', 'shirt_plain', 'tee3', 'shirt_grey'))]
sign('cloak', X0 + .03, 2.5, 13.8, (1, 0, 0), .8); lamp('shade', -6.6, 3.295, 14.4, 'foyer', 1200, 2800, 6, drop=.7, shadow=True)
St.room = 'wc_public'
with on('wc_public', 'N', 7.0): [stall((i - 2) * .98, .98, 1.5, 'enamelw', 2.05, 'wc_public', True, i == 3, 1, 1610 + i, i == 4) for i in range(5)]
with on('wc_public', 'E', 13.7): basins(0, 3, .7)
with on('wc_public', 'S', 6.75): urinals(0, 1, .72)
for x in (5.6, 8.0): put(relit('panel_x', 'wc', 3800), x, 2.995, 14.0, 90, 1, room='wc_public', col='none'); light('wc', 'point', x, 2.5, 14.0, 'wc', 1500, 3800, 5.5)
sign('triflush', 4.206, 1.7, 14.6, (1, 0, 0), .4); print('cold store'); redraw()
# ================================================================ the pleasant part
view((15, 1.65, 31), (15, 1.3, 44), 16); St.room = 'load'
with at(12.25, 0, 32.55): ramp(3.4, DK, 4.0, 'slabfloor', side=LW, rails=(1,), rail='goldp')
with obj('platform', layer='Ground', col='mesh'): plate('slabfloor', [(10.4, 36.55), (14.1, 36.55), (14.1, 39.3), (10.4, 39.3)], DK)
cases([('case_long', 13.65, 31.2, 0, 1)], 'load') if False else None; put('trolley', 13.7, 0, 30.9, 0, room='load', s=.9) if False else None
for z in (32.0, 36.4): lamp('batten', 12.25, 3.695, z, 'stairs', 2300, 4000, 7, shadow=z < 33)
with obj('loadsigns', col='none', shadow=False): sign('triramp', 14.094, 1.9, 35.0, (-1, 0, 0), .5); sign('stage_l', 10.406, 2.9 + .0, 37.0, (1, 0, 0), .40)
[spot('stairs', x, y, z, r, p) for x, y, z, r, p in ((11.0, 0, 31.0, 30, 'stand'), (13.6, 0, 31.6, 270, 'lean'), (12.0, 1.0 * (34.4 - 32.55) / 4, 34.4, 180, 'stand'), (13.6, DK, 38.8, 230, 'stand'), (11.2, 0, 28.8, 160, 'stand'), (13.2, 0, 28.6, 200, 'lean'))]; zone('stairs', 10.0, 14.2, -.2, 3.4, 27.4, 30.3, 'court')
St.room = 'corridor'
for z in (31.6, 35.6, 39.6, 43.8): lamp('globe', 15.0, 2.895, z, 'corridor', 820, 2800, 5.5, drop=.35, shadow=z in (35.6, 43.8), s=.8)
with obj('corsigns', col='none', shadow=False): sign('day', 14.306, 1.75, 34.6, (1, 0, 0), .22); sign('wifi', 14.306, 1.75, 34.95, (1, 0, 0), .22); sign('evac', 14.306, 1.75, 31.4, (1, 0, 0), .34); sign('stage_l', 15.694, 1.9, 33.3, (-1, 0, 0), .36); sign('merci', 14.306, 1.75, 37.4, (1, 0, 0), .40, 1); [sign('poster%d' % i, 14.306, 1.85, z, (1, 0, 0), .46, 0) for i, z in ((5, 36.0), (1, 38.6))]; sign('bull', 15.0, 1.9, HZ1 - .006, (0, 0, -1), 1.0)
for x, z, ry, p in ((14.55, 32.0, 90, 'lean'), (15.45, 34.2, 270, 'lean'), (14.55, 36.6, 90, 'lean'), (15.45, 41.4, 270, 'lean'), (14.6, 44.9 - .8 + .2, 90, 'stand'), (15.0, 30.95, 0, 'stand')): spot('corridor', x, 0, z, ry, p)
St.room = 'resto'                                                                # tablecloths
for t, (x, z, n) in enumerate(((17.0, 31.35, 2), (18.75, 31.35, 2), (18.75, 33.2, 4), (16.9, 33.35, 4))):
    put('bistro_wood', x, 0, z, 0, 1.0, room='resto', col='box'); h_ = size('bistro_wood')[1]
    with obj('tablecloth', col='none'): r_ = size('bistro_wood')[0] / 2 + .05; lathe('linen', [(0, h_ + .006), (r_, h_ + .006), (r_ + .015, h_ - .02), (r_ + .05, h_ - .24), (r_ + .03, h_ - .25)][::-1], x, 0, z, 26)
    for j in range(n): a = {2: (0, math.pi), 4: (.78, 2.35, 3.93, 5.5)}[n][j]; cx, cz = x + .66 * math.cos(a), z + .66 * math.sin(a); put('dining_chair_02' if (j + t) % 2 else 'chair_cafe', cx, 0, cz, 90 - math.degrees(a), room='resto', col='none'); spot('resto', cx, 0, cz, -90 - math.degrees(a), 'sit', 'breakfast lunch dinner snack hang meeting'); put('plate', x + .24 * math.cos(a), h_ + .009, z + .24 * math.sin(a), 0, .8, room='resto', col='none')
    put('brass_candleholders', x, h_ + .008, z, 40 * t, .5, room='resto', col='none')
[spot('resto', x, 0, z, r, 'stand', 'breakfast lunch dinner snack hang meeting') for x, z, r in ((16.4, 32.35, 90), (17.8, 32.3, 180), (17.75, 34.2, 0))]
with on('resto', 'N', 16.65):
    with obj('coffeeside'): box('oakp', 0, 0, -.20, 1.3, .92, .36, .008); box('marble', 0, .92, -.21, 1.36, .035, .42, .008)
    things([('vintage_electric_kettle', -.45, -.2, 20), ('mugs', -.1, -.2, 0), ('mugs', .2, -.2, 90)], .957); [spot('bar', x, 0, -.68, 0, 'stand' if i % 2 else 'lean', 'coffee beer water snack', (x, 1.2, 0)) for i, x in enumerate((-.45, .0))]
[spot('bar', x, 0, 34.12, 0, 'stand', 'coffee beer water snack', (x, 1.3, 34.7)) for x in (17.85, 18.5)]; zone('bar', 15.9, 19.0, -.1, 2.9, 33.85, 34.6, 'small')
with obj('restocurtains', col='none'): [curtain('heavy2', a, b, .06, 2.62, .16, .05, 5 + k, 8) for k, (a, b) in enumerate((((16.35, 30.52), (16.75, 30.52)), ((18.85, 30.52), (19.25, 30.52)), ((19.5, 30.95), (19.5, 31.35)), ((19.5, 33.65), (19.5, 34.05))))]; tube('goldp', [(16.2, 2.65, 30.52), (19.4, 2.65, 30.52)], .018, 10); tube('goldp', [(19.5, 2.65, 30.8), (19.5, 2.65, 34.2)], .018, 10)
sign('menu', 15.906, 1.8, 33.2, (1, 0, 0), .46); sign('crochet2', 16.65, 1.75, 34.594, (0, 0, -1), .7); [lamp('globe', x, 2.895, z, 'resto', 900, 2650, 5, drop=.55, shadow=x < 17.5, s=.9) for x, z in ((17.0, 32.4), (18.7, 32.4))]
St.room = 'kitchen'
with on('kitchen', 'N', 17.75): kitchen_line(3.6, True, False, 57, 'steel')
with on('kitchen', 'S', 16.55): put('fridge_small', 0, 0, -.31, 0)
lamp('panel', 17.75, 2.895, 35.7, 'kitchen', 1700, 3700, 5, shadow=True)
St.room = 'office'
with on('office', 'N', 17.9): office_set(1.8, 59)
[spot('office', x, 0, z, r, 'stand') for x, z, r in ((16.6, 37.95, 60), (19.1, 37.4, 300))]; lamp('globe', 17.8, 2.795, 37.7, 'office', 1000, 2900, 4.5, drop=.4, shadow=True, s=.8)
def drapes(x0, x1, z, m, seed):
    """The famous curtains: lined, double width, a pelmet, tassels."""
    with obj('drapes', col='none'):
        for a, b in ((x0 - .55, x0 + .12), (x1 - .12, x1 + .55)): curtain(m, (z, a), (z, b), .03, 2.56, .13, .06, seed, 9)
        w = x1 - x0 + 1.3; box(m, z - .05, 2.46, (x0 + x1) / 2, .16, .26, w, .03); [lathe('goldp', [(0, 0), (.016, .02), (.012, .07), (0, .08)], z - .13, 2.38, x0 - .6 + i * .11, 6) for i in range(int(w / .11))]; box('goldp', z - .135, 2.46, (x0 + x1) / 2, .012, .025, w, .003); [tube('goldp', [(z - .02, 1.05, a - .32), (z - .12, .98, a), (z - .02, 1.05, a + .32)], .014, 7, .06) for a in (x0 - .22, x1 + .22)]
St.room = 'dressing'; drapes(39.55, 41.45, 19.5, 'heavy', 3)
with on('dressing', 'E', 40.5): sofa('sofa_03', 0, -.72, 0, 3, s=.92)
with on('dressing', 'S', 17.55): mirror_table(0, 2.5, 2)
with on('dressing', 'N', 17.9): sofa('sofa_02', 0, -.44, 0, 2, s=.9)
put('CoffeeTable_01', 17.6, 0, 40.55, 90, (.62, .85, .7), room='dressing', col='none'); coffee_mess(17.6, 40.55, size('CoffeeTable_01')[1] * .85, 201, 5, .2)
with on('dressing', 'N', 16.5): snack_table(0, .95, seed=97)
for x, z, ry, o in ((16.3, 41.35, 0, 'snack water beer coffee'), (16.85, 41.35, 0, 'water beer snack coffee'), (16.6, 40.3, 60, 'warmup stretch call_home'), (17.0, 39.9, 100, '')): spot('dressing', x, 0, z, ry, 'stand', o)
sign('lettre', 19.594, 1.55 + .1, 42.0, (-1, 0, 0), .26, 2) if False else sign('lettre', 19.28, 1.55, 42.294, (0, 0, -1), .30, 2); lamp('globe', 17.7, 2.795, 40.5, 'dressing', 1400, 2600, 6, drop=.55, shadow=True)
St.room = 'dressing2'; drapes(43.1, 44.9, 19.5, 'heavy2', 5)
with on('dressing2', 'E', 44.45): sofa('sofa_02', 0, -.66, 0, 2, 'dressing2')
with on('dressing2', 'N', 17.6): mirror_table(0, 2.2, 1, 'dressing2', kind='plain', lum=600, place='dressing2')
with on('dressing2', 'S', 17.6): hooks(0, 6, 1.7, .18, [('towel_hung', 1), ('shirt_grey', 3), ('towel_hung_b', 4)], 'oakp')
put('fridge_small', 19.2, 0, 42.86, 180, room='dressing2'); [spot('dressing2', x, 0, z, r, 'stand', o) for x, z, r, o in ((18.4, 43.2, 130, 'water beer'), (17.0, 43.2, 60, ''), (16.4, 44.2, 90, ''), (17.8, 43.6, 90, ''))]; lamp('globe', 17.7, 2.795, 44.0, 'dressing2', 1200, 2650, 5.5, drop=.55, shadow=True)
St.room = 'wc_back'
with on('wc_back', 'W', 40.2): put('wc', 0, 0, -.34, 0, col='box'); spot('wc_back', 0, 0, -.98, 0, 'stand', 'toilet')
with on('wc_back', 'S', 13.1): put('sink', 0, .86, 0, 0, (.7, 1, .7)); put('tap', 0, .86, -.05, 0, (.8, .8, .8), col='none', kind='tap', args=dict(sound='tap', seconds=6, what='tap')); spot('wc_back', 0, 0, -.62, 0, 'stand', 'wash_face')
lamp('panel', 12.9, 2.695, 40.2, 'wc_back', 900, 3500, 4)
for i, (r_, z, c) in enumerate((('shower', 41.8, 'cloth_white'), ('shower2', 43.4, 'cloth_white'), ('shower3', 44.95, 'cloth_white'))):
    St.room = r_
    with on(r_, 'W', z): shower_set(0, 1.1 if i < 2 else 1.0, 1.0, 'curtain', c)
    with on(r_, 'N', 13.3): hooks(0, 3, 1.65, .2, [('towel_hung', 1)], 'oakp')
    put(relit('bulkhead_x', 'shower', 3400), 12.9, 2.59, z, 0, 1, room=r_, col='none', rx=-90); light(r_, 'point', 12.9, 2.2, z, 'shower', 850, 3400, 4, room=r_)
finish_site()
V_ = [((0, 1.65, 18.4), (0, 3.0, 40)), ((XC, DK + 1.65, 41.0), (0, 3.2, 18)), ((-5.4, 1.65, 33.6), (4, 3.6, 20)), ((5.2, 1.65, 33.6), (-8.6, 2.0, 24)), ((1.4, 1.65, 22.6), (-2.6, 4.4, 30)), ((-1.2, 1.65, 12.9), (1.4, 1.5, 17)), ((3.2, 1.65, 16.2), (-6, 1.4, 14.0)), ((15.0, 1.65, 30.9), (15.0, 1.3, 44)), ((16.2, 1.65, 30.8), (19, .9, 34.4)), ((19.2, 1.65, 35.1), (16.6, 1.0, 36.6)), ((16.2, 1.65, 39.0), (19.4, .9, 41.6)), ((16.2, 1.65, 42.8), (19.4, .9, 45.2)), ((13.6, 1.65, 30.8), (11.0, 1.6, 39)), ((-6.5, 1.7, 1), (1.4, 4.6, 12)), ((29, 1.7, 21), (13, 2.6, 31)), ((4.6, 1.65, 16.2 - 1.6), (9, 1.0, 14)), ((-20, 2.2, 10), (-10, 4.6, 26)), ((13.8, 1.65, 43.4), (11.8, 1.1, 43.4))]
shots('esch', V_)
looks(*[(s, m, *V_[i]) for s, m, i in (('work', 690, 0), ('doors', 1160, 0), ('doors', 1160, 1), ('work', 690, 2), ('doors', 1160, 2), ('doors', 1160, 3), ('doors', 1160, 4), ('doors', 1160, 5), ('doors', 1160, 6), ('work', 690, 7), ('work', 690, 8), ('doors', 1160, 8), ('work', 690, 10), ('work', 690, 11), ('work', 690, 12), ('work', 690, 13), ('doors', 1200, 13), ('work', 690, 14), ('show', 1290, 1))])
