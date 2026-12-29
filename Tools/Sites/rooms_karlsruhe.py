"""Die Stadtmitte, Karlsruhe: a pavilion of the fifties in a small park. A glass foyer two storeys high with a curved bar and a stair that bends like a kidney up to a gallery; behind it an oval hall lined with pale slats, under a ceiling that floats on its own light. Terrazzo with brass lines, globe lamps, mint green. Backstage is flat and practical, with two showers, a kitchen with a hatch, and a dressing room that opens on the garden. A rock crowd stands in all this very politely."""
view((0, 1.65, 19), (0, 2.4, 34), 18); X0, X1, FZ0, FZ1, HZ0, HZ1, GY = -8.6, 8.6, 10.4, 14.8, 18.2, 39.6, 3.2; OA, OB_, OZ, ED, DK, XC = 8.4, 8.9, 26.6, 31.4, .9, 0; PW, MT = 'pale', 'mint50'
mats(dict(pale=_t('oak_veneer_01', 1.3, (1.12, 1.02, .84), (.25, .55)), mint50=_c((.40, .62, .50), (.2, .4)), mintd=_c((.07, .17, .13), (0, .15)), cream50=_c((.80, .76, .64), (.15, .35)), mosaicm=_t('old_mosaic_floor', 1.2, (.62, .96, .82), (.2, .6)), terr=_t('terrazzo_tiles', 1.6, (1.02, 1.0, .94), (.35, .7)), whiteout=_t('painted_plaster_wall', 2.6, (1.02, 1.0, .94), (0, .3)), hedge=_c((.045, .11, .035), (0, .25)), seatmint=_t('cotton_jersey', .4, (.30, .56, .46), (0, .2))))
# ---- plan
room('foyer', X0, X1, FZ0, FZ1, 0, 6.7, dict(W='cream50', E='cream50', S='cream50', N=MT), None, 'white_plaster', None, None, .6, '', 'small', ev=.3)
room('throat', -2.4, 2.4, 15.2, 17.5, 0, 3.0, dict(W=PW, E=PW, S=MT, N=None), 'terr', 'white_plaster', None, None, .45, '', 'corridor', ev=.1)
room('wc_public', X0, -2.6, 15.2, 18.0, 0, 2.8, dict(W='tile_white', E='tile_white', S='mosaicm', N='tile_white'), 'terr', 'ceil_white', None, None, .62, 'wc_public', 'small', .3, 'cream50')
room('shop', 2.6, X1, 15.2, 18.0, 0, 2.9, dict(W=PW, E='cream50', S=PW, N=MT), 'terr', 'white_plaster', None, None, .5, '', 'small', ev=.12)
room('gallery', -5.4, 5.4, 15.2, 17.4, GY, 5.5, dict(W=PW, E=PW, S=MT, N=None), None, 'white_plaster', None, None, .4, '', 'hall', ev=.08)
room('hall', X0, X1, HZ0, HZ1, 0, 5.9, dict(W='black_wall', E='black_wall', S=None, N='blk_plaster'), 'parquet', None, None, None, .42, '', 'hall', ev=.05, top=True)
WO = 'white_plaster'
room('load', 9.4, 11.9, 26.4, 35.6, 0, 3.0, dict(W='block_white', E=WO, S='block_white', N=WO), 'conc_polish', 'ceil_white', None, None, .56, 'stairs', 'corridor', ev=.15)
room('shower', 9.4, 11.9, 35.8, 37.0, 0, 2.5, 'tile_white', 'tile_floor', 'ceil_white', None, None, .62, 'shower', 'small', .8); room('shower2', 9.4, 11.9, 37.2, 38.4, 0, 2.5, dict(W='mosaicm', E='tile_white', S='tile_white', N='tile_white'), 'tile_floor', 'ceil_white', None, None, .62, 'shower', 'small', .8); room('wc_back', 9.4, 11.9, 38.6, HZ1, 0, 2.5, dict(W='mosaicm', E='tile_white', S='tile_white', N='tile_white'), 'tile_floor', 'ceil_white', None, None, .62, 'wc_back', 'small', .8)
room('corridor', 12.1, 13.5, 26.4, HZ1, 0, 2.8, dict(W=WO, E=WO, S=WO, N=MT), 'lino_warm', 'ceil_white', PW, None, .6, 'corridor', 'corridor', ev=.18)
room('kitchen', 13.7, 16.6, 26.4, 28.2, 0, 2.7, 'tile_white', 'tile_floor', 'ceil_white', None, None, .64, 'kitchen', 'small', ev=.2)
room('resto', 13.7, 16.6, 28.4, 32.2, 0, 2.7, dict(W=WO, E=WO, S=MT, N=WO), 'lino_warm', 'ceil_white', PW, None, .6, 'resto', 'small', ev=.2)
room('office', 13.7, 16.6, 32.4, 33.9, 0, 2.7, WO, 'lino_warm', 'ceil_white', PW, None, .6, 'office', 'small', .3, ev=.14)
room('dressing', 13.7, 16.6, 34.1, 37.1, 0, 2.7, dict(W=WO, E=WO, S=MT, N=WO), 'parquet', 'ceil_white', PW, None, .58, 'dressing', 'small', .4, ev=.2)
room('dressing2', 13.7, 16.6, 37.3, HZ1, 0, 2.7, dict(W=WO, E=WO, S=WO, N=MT), 'parquet', 'ceil_white', PW, None, .58, 'dressing2', 'small', .3, ev=.2)
for a in (('z', 10, -9, 9, -.15, 7.0, -1, 'front'), ('x', -9, 10, 40, -.15, 7.0, -1, 'side'), ('x', 9, 10, 26, -.15, 7.0, 1, 'side'), ('x', 9, 26, 40, 3.5, 7.0, 1, 'side'), ('z', 40, -9, 9, -.15, 7.0, 1, 'side'), ('z', 26, 9, 17, -.15, 3.5, -1, 'annex'), ('x', 17, 26, 40, -.15, 3.5, 1, 'annex'), ('z', 40, 9, 17, -.15, 3.5, 1, 'annex')): outer('whiteout', *a)
def tag(item, side=1, w_=.28): return lambda s, w, h: sign(item, s * w / 2, 1.6, .023 * side, (0, 0, side), w_)
door('public', 'z', 10.2, -1.0, 2.0, 2.5, 0, MT, double=True, into=-1, style='port', back=MT, en='Stadtmitte', fr='Stadtmitte', trim='white_paint', room='outside')
hole('z', 15.0, 0, 2.8, 0, 2.5, 'hole', PW, step='terr'); hole('z', 15.0, -2.6, 1.5, GY, GY + 2.15, 'hole', PW, step='terr'); hole('x', 2.5, 16.4, 1.7, 0, 2.3, 'hole', PW, step='terr')
door('wc', 'x', -2.5, 16.0, .92, 2.05, 0, MT, into=-1, hinge=0, en='Toilets', fr='Toilettes', trim=PW, room='throat', extra=lambda s, w, h: sign('wc', s * w / 2, 1.58, .022, (0, 0, 1), .4))
door('load', 'z', 26.2, 10.65, 1.9, 2.4, 0, 'dark_grey', double=True, into=-1, style='fire', back='p_grey', en='Load-in', fr='Chargement', trim='white_paint', room='outside'); door('loadin', 'x', 9.0, 28.35, 1.7, 2.3, 0, 'dark_grey', double=True, into=1, style='fire', back=PW, en='Hall', fr='Salle', trim='white_paint', room='load', start=1)
door('stage', 'x', 9.0, 34.55, 1.7, 2.0, DK, 'dark_grey', double=True, into=-1, style='fire', back='p_grey', en='Stage', fr='Scène', trim='white_paint', room='load', start=1); door('backstage', 'z', 26.2, 12.85, 1.0, 2.15, 0, MT, into=1, hinge=1, back=MT, en='Artists', fr='Artistes', trim='white_paint', room='outside', extra=lambda s, w, h: sign('private', s * w / 2, 1.6, -.02, (0, 0, -1), .3))
hole('x', 12.0, 27.7, 1.2, 0, 2.15, 'hole', PW, step='lino_warm'); hole('x', 13.6, 27.4, .9, 0, 2.1, 'hole', PW, step='tile_floor'); hole('x', 13.6, 29.4, 1.2, 0, 2.15, 'hole', PW, step='lino_warm'); hole('z', 28.3, 15.6, 1.5, 1.02, 1.95, 'hole', PW, step=PW)
for n_, c_, z_, it_, sd, hi in (('office', 13.6, 33.3, 'office', -1, 0), ('dressing', 13.6, 34.75, 'dress1', -1, 0), ('dressing2', 13.6, 38.0, 'dress2', -1, 0), ('shower', 12.0, 36.4, 'shower', 1, 1), ('shower2', 12.0, 37.8, 'shower', 1, 1)): door(n_, 'x', c_, z_, .84, 2.05, 0, PW, into=-sd, hinge=hi, lock=None if n_ == 'office' else n_, start=1 if n_ == 'office' else 0, room='corridor', trim='white_paint', en='Production' if n_ == 'office' else '', fr='Production' if n_ == 'office' else '', extra=tag(it_, sd))
door('wc_back', 'x', 12.0, 39.1, .8, 2.05, 0, PW, into=-1, hinge=1, lock='wc_back', room='corridor', trim='white_paint', extra=lambda s, w, h: paper('p_both', s * w / 2, 1.6, .023, (0, 0, 1), .15, 0))
for x, w in ((-7.35, 2.2), (-4.75, 2.6), (2.2, 2.9), (5.0, 2.3), (7.45, 2.1)): window('z', 10.2, x, w, .22, 6.35, 'white_paint', 2, 4, 'glass', 1.0, sill='terr', reveal='cream50', bar=.04)
window('z', 10.2, -1.0, 2.6, 2.75, 6.35, 'white_paint', 3, 2, 'glass', 1.0, sill='terr', reveal='cream50', bar=.04)
for x in (-8.8, 8.8): window('x', x, 12.4, 3.0, .22, 6.35, 'white_paint', 3, 4, 'glass', .9, sill='terr', reveal='cream50', bar=.04)
for z, w, v0 in ((27.3, 1.1, 1.1), (30.4, 2.6, .8), (33.1, .8, 1.0), (35.6, 1.7, .10), (38.4, 1.5, .8)): window('x', 16.8, z, w, v0, 2.25, 'white_paint', 2 if w > 1 else 1, 1 if v0 > .5 else 2, 'glass', .95, sill='terr', reveal=WO if z > 28 else 'tile_white')
window('z', 26.2, 15.2, 1.8, 1.1, 2.25, 'white_paint', 3, 1, 'glass', .9, sill='terr', reveal='tile_white')
raise_walls(); trims(); windows(); print('walls'); redraw()
# ================================================================ round things
def polar(cx, cz, r, a, y): return (cx + r * math.cos(a), y, cz + r * math.sin(a))
def ringplate(mat, cx, cz, r0, r1, a0, a1, y, up=True, n=20):
    for a, b in zip(np.linspace(a0, a1, n + 1), np.linspace(a0, a1, n + 1)[1:]): quad(mat, polar(cx, cz, r0, a, y), polar(cx, cz, r1, a, y), polar(cx, cz, r1, b, y), polar(cx, cz, r0, b, y), (0, 1 if up else -1, 0), [(cx + r * math.cos(t), cz + r * math.sin(t)) for r, t in ((r0, a), (r1, a), (r1, b), (r0, b))])
def arcwall(mat, cx, cz, r, a0, a1, y0, y1, s=1, n=20):
    for a, b in zip(np.linspace(a0, a1, n + 1), np.linspace(a0, a1, n + 1)[1:]): m = (a + b) / 2; quad(mat, polar(cx, cz, r, a, y0), polar(cx, cz, r, b, y0), polar(cx, cz, r, b, y1), polar(cx, cz, r, a, y1), (s * math.cos(m), 0, s * math.sin(m)), [(r * a, y0), (r * b, y0), (r * b, y1), (r * a, y1)])
RAD = math.radians
# ================================================================ outside: the pavilion
St.room = 'outside'
with obj('roofs', room='outside', layer='Ground', col='none'):
    for x0, x1, z0, z1, y, t in ((-10.0, 10.0, 8.7, 41.0, 7.0, .30), (9.0, 17.7, 25.2, 40.8, 3.5, .22)): box('white_paint', (x0 + x1) / 2, y, (z0 + z1) / 2, x1 - x0, t, z1 - z0, .04); plate('conc', [(x0 + .2, z0 + .2), (x1 - .2, z0 + .2), (x1 - .2, z1 - .2), (x0 + .2, z1 - .2)], y + t + .004); box(MT, (x0 + x1) / 2, y + .08, z0 - .008, x1 - x0 - .1, .12, .02, .004)
with obj('canopy', room='outside', col='none'):                                  # a kidney on four thin legs
    pts = [];
    for t in np.linspace(0, 2 * math.pi, 41)[:-1]: r = 1 + .16 * math.cos(2 * t - .6) - .18 * math.cos(t - 1.4); pts.append((-1.0 + 2.7 * r * math.cos(t), 8.3 + 1.45 * r * math.sin(t)))
    plate('white_paint', pts, 3.06); plate(MT, pts, 2.90, False); [quad('white_paint', (a[0], 2.90, a[1]), (b[0], 2.90, b[1]), (b[0], 3.06, b[1]), (a[0], 3.06, a[1]), ((a[0] + b[0]) / 2 + 1.0, 0, ((a[1] + b[1]) / 2 - 8.3) * 3)) for a, b in zip(pts, pts[1:] + pts[:1])]
    [tube('white_paint', [(x, 0, z), (x + dx, 2.9, z)], .032, 12) for x, z, dx in ((-2.9, 7.6, -.12), (-2.7, 7.75, .10), (.9, 7.6, .12), (.7, 7.75, -.10))]
with obj('front_dress', room='outside', col='none'):
    box('terr', 0, -.12, 9.9, 18.4, .34, .30, .012); [box('mosaicm', x, .22, 9.985, w, 6.13, .03, .002) for x, w in ((-8.72, .5), (-6.13, .2), (-2.9, 1.0), (.55, .4), (3.75, .2), (6.28, .24), (8.75, .46))]; box('whiteout', 0, 6.35, 9.97, 18.0, .65, .06, .004)
    [tube('brass', [(x, .22, 9.94), (x, 6.35, 9.94)], .012, 8) for x in (-6.13, 3.75, 6.28)]; [box('whiteout', s * 9.03, 0, z, .10, 6.95, .28, .01) for s in (-1, 1) for z in np.arange(16.0, 26 if s > 0 else 40, 2.4)]
    [box('hedge', 17.95, 0, z, .75, 1.05, 2.4, .10) for z in (34.0, 39.0)]; [tube('white_paint', [(18.0, 0, z), (18.0, .4, z)], .02, 6) for z in (35.6, 36.8)] if False else None
with obj('name', room='sign', col='none'):
    with at(4.5, 6.44, 9.90): letters('Stadtmitte', 'pacifico' if False else 'abril', .54, 'L.sign.2900', .05, 'brass')
light('name', 'point', 4.5, 6.6, 9.1, 'sign', 900, 2900, 6, room='sign'); light('canopy', 'point', -1.0, 2.6, 8.4, 'court', 900, 2800, 6, room='court'); put(relit('downlight_x', 'court', 2800), -1.0, 2.895, 8.4, 0, 1.2, room='court', col='none')
with at(10.65, 2.75, 26.0): walllamp('bulkhead', 0, 0, 'court', 3200, 3600, 9, out=.6)
with at(13.65, 2.35, 26.0): walllamp('globe', 0, 0, 'court', 900, 2800, 6, out=.35)
put('modern_arm_chair_01', 18.4, 0, 36.6, 260, 1, room='outside', col='none') if False else None; put('outdoor_table_chair_set_01', 19.0, 0, 36.2, 20, 1, room='outside', col='box'); sign('garten', 17.012, 1.55, 34.45, (1, 0, 0), .34); print('outside'); redraw()
# ================================================================ the glass foyer
view((-3, 1.65, 10.9), (3, 2.2, 14), 12); St.room = 'foyer'; BC = (X0, FZ1); SC = (4.75, 14.0)
with obj('terrazzo', layer='Ground', col='mesh'): plate('terr', [(X0, FZ0), (X1, FZ0), (X1, FZ1), (X0, FZ1)], 0)
with obj('brasslines', col='none', shadow=False):
    for k in range(5): p = [(X0 + i * (X1 - X0) / 24, 11.0 + k * .78 + .32 * math.sin(i * .42 + k * .55)) for i in range(25)]; [beam('brass', (a[0], .0015, a[1]), (b[0], .0015, b[1]), .012, .003, 0) for a, b in zip(p, p[1:])]
    for x in np.arange(-7.4, 8.4, 2.1): beam('brass', (x, .0015, FZ0), (x + .5, .0015, FZ1), .012, .003, 0)
# the curved bar in the corner under the gallery
A0, A1 = RAD(-13), RAD(-90)
with obj('curvedbar', col='mesh'): arcwall(PW, *BC, 3.02, A0, A1, 0, 1.02, 1); arcwall('dark_grey', *BC, 2.56, A0, A1, 0, 1.02, -1); ringplate('marble_green', *BC, 2.48, 3.18, A0, A1, 1.075); ringplate('marble_green', *BC, 2.48, 3.18, A0, A1, 1.02, False); arcwall('marble_green', *BC, 3.18, A0, A1, 1.02, 1.075, 1); arcwall('marble_green', *BC, 2.48, A0, A1, 1.02, 1.075, -1); a = A0; quad(PW, polar(*BC, 2.56, a, 0), polar(*BC, 3.02, a, 0), polar(*BC, 3.02, a, 1.02), polar(*BC, 2.56, a, 1.02), (-math.sin(a), 0, math.cos(a)))
with obj('curvedbardress', col='none'):
    for a in np.linspace(A0 + .012, A1 - .0, 58): x, _, z = polar(*BC, 3.035, a, 0); St.geo and None; (lambda x=x, z=z, a=a: None)(); tube(PW, [(x, .10, z), (x, .98, z)], .016, 6)
    tube('brass', [polar(*BC, 3.20, a, .20) for a in np.linspace(A0, A1, 24)], .018, 10, 0); [tube('brass', [polar(*BC, 3.20, a, .20), polar(*BC, 3.03, a, .14)], .009, 7) for a in np.linspace(A0 + .1, A1 + .1, 6)]; tube('brass', [polar(*BC, 3.19, a, 1.047) for a in np.linspace(A0, A1, 30)], .010, 8, 0)
with on('foyer', 'W', 13.35):
    with obj('backbar', col='box'): box(PW, 0, 0, -.26, 2.7, .88, .50, .006); box('marble_green', 0, .88, -.27, 2.76, .035, .56, .006); [box('cream50', -1.0 + i * .68, .08, -.518, .62, .74, .014, .004) for i in range(4)]
    with obj('backshelves', col='none'): [(box(MT, 0, y, -.13, 2.6, .03, .24, .004), [tube('brass', [(x, y - .36 if y > 1.5 else .9, -.22), (x, y, -.22)], .007, 6) for x in (-1.25, 0, 1.25)]) for y in (1.32, 1.68, 2.04)]; box('mirror', 0, .98, -.008, 2.6, 1.4, .01, .002)
    [rowof(['spirit', 'spirit2', 'spirit3', 'wine'], 2.4, -.13, y + .03, .11, 5 + i) for i, y in enumerate((1.32, 1.68, 2.04))]; things([('cups', -1.1, -.3, 0), ('cups', -.98, -.28, 0), ('mugs', .9, -.28, 0)], .917); put('till', .3, .917, -.30, 0, col='none')
for a in (-30, -62): x, _, z = polar(*BC, 2.72, RAD(a), 0); put('taps', x, 1.078, z, 90 - a + 0, room='foyer', col='none')
for i, a in enumerate(np.linspace(-17, -84, 7)): x, _, z = polar(*BC, 3.62, RAD(a), 0); c, s = math.cos(RAD(a)), math.sin(RAD(a)); spot('hallbar', x, 0, z, math.degrees(math.atan2(-c, -s)) + jit(6), 'lean' if i % 2 else 'stand', '', (X0 + 1.6 * c, 1.45, FZ1 + 1.6 * s)); i in (1, 4) and put('beer', *polar(*BC, 3.04, RAD(a), 1.078), 0, room='foyer', col='none')
for a in (-30, -52, -74): x, _, z = polar(*BC, 2.02, RAD(a), 0); c, s = math.cos(RAD(a)), math.sin(RAD(a)); spot('hallbar', x, 0, z, math.degrees(math.atan2(c, s)), 'work', 'pour', (X0 + 3.6 * c, 1.45, FZ1 + 3.6 * s))
zone('hallbar', X0, -4.6, -.1, 3.1, 10.8, FZ1, 'small'); [(lamp('globe', *(lambda p: (p[0], p[2]))(polar(*BC, 2.9, RAD(a), 0))[:1], 2.995, polar(*BC, 2.9, RAD(a), 0)[2], 'hallbar', 520, 2600, 4.5, drop=.75, shadow=a == -52, s=.7)) for a in (-24, -52, -80)]; light('backbar', 'point', X0 + .9, 2.3, 13.4, 'hallbar', 420, 2700, 4); sign('drinks', -5.35, 1.95, FZ1 - .006, (0, 0, -1), .5)
# the gallery and the stair that leads to it
GP = [(X0, 12.30), (-7.7, 12.10), (-6.8, 12.05), (-5.9, 12.15), (-5.0, 12.38), (-4.1, 12.66), (-3.2, 12.86), (-2.4, 12.94), (-1.6, 12.90), (-.8, 12.76), (0, 12.56), (.7, 12.38), (1.4, 12.24), (2.0, 12.18), polar(*SC, 2.86, RAD(-140), 0)[::2]]; GE = [polar(*SC, 1.44, RAD(-140), 0)[::2], (3.86, 13.5), (3.95, 14.0), (3.98, FZ1)]
with obj('fgallery', layer='Ground', col='mesh'): plate('terr', GP + GE + [(X0, FZ1)], GY); plate('cream50', GP + GE + [(X0, FZ1)], GY - .20, False); [quad(MT, (a[0], GY - .20, a[1]), (b[0], GY - .20, b[1]), (b[0], GY, b[1]), (a[0], GY, a[1]), (b[1] - a[1], 0, -(b[0] - a[0]))) for a, b in zip(GP + GE, (GP + GE)[1:])]
with obj('fgalleryrail', col='mesh'): railing('brass', GP, GY, .98, 'rails', .55, .016); railing('brass', GE, GY, .98, 'rails', .5, .016)
with obj('fgallerylip', col='none'): [box('brass', (a[0] + b[0]) / 2, GY, (a[1] + b[1]) / 2, .02, .02, .02, 0) for a, b in zip(GP[:1], GP[1:2])]
[cyl_ for cyl_ in ()];
with obj('gallerycolumns', col='box'): [cyl('cream50', x, 0, z, .085, GY - .2, 20, .003) for x, z in ((-4.4, 13.9), (.4, 13.7), (3.3, 13.95))]
def arcstair(cx, cz, r0, r1, a0, a1, y0, n, rise, mat, side, nose='brass'):
    """A stair bent round (cx, cz): the first step begins at the angle a0, the last one ends at a1."""
    da = (a1 - a0) / n; g = math.copysign(1, da)
    for i in range(n):
        a, b = a0 + da * i, a0 + da * (i + 1); y = y0 + rise * (i + 1); m = (a + b) / 2; quad(mat, polar(cx, cz, r0, a, y), polar(cx, cz, r1, a, y), polar(cx, cz, r1, b, y), polar(cx, cz, r0, b, y), (0, 1, 0), [(cx + r * math.cos(t), cz + r * math.sin(t)) for r, t in ((r0, a), (r1, a), (r1, b), (r0, b))]); quad(mat, polar(cx, cz, r0, a, y - rise), polar(cx, cz, r1, a, y - rise), polar(cx, cz, r1, a, y), polar(cx, cz, r0, a, y), (g * math.sin(a), 0, -g * math.cos(a))); beam(nose, polar(cx, cz, r0 + .02, a + da * .05, y - .004), polar(cx, cz, r1 - .02, a + da * .05, y - .004), .03, .012, 0)
        lo = lambda k: y0 + rise * (i + k) - .20
        quad(side, polar(cx, cz, r0, a, lo(0)), polar(cx, cz, r1, a, lo(0)), polar(cx, cz, r1, b, lo(1)), polar(cx, cz, r0, b, lo(1)), (0, -1, 0))
        for r, s in ((r0, -1), (r1, 1)): St.geo.add(side, [polar(cx, cz, r, a, lo(0)), polar(cx, cz, r, b, lo(1)), polar(cx, cz, r, b, y), polar(cx, cz, r, a, y)], [(s * math.cos(m), 0, s * math.sin(m))] * 4, [(r * a, lo(0)), (r * b, lo(1)), (r * b, y), (r * a, y)], [[0, 1, 2], [0, 2, 3]])
with obj('kidneystair', layer='Ground', col='mesh'): arcstair(*SC, 1.44, 2.86, RAD(-12), RAD(-140), 0, 17, GY / 17, 'terr', MT)
with obj('kidneyrail', col='mesh'):
    for r in (1.50, 2.80):
        TQ = np.linspace(0, 1, 18); f = lambda t, h: polar(*SC, r, RAD(-12 - 128 * t), min(GY, GY * t + GY / 17 * .5) + h); tube('brass', [f(t, .95) for t in TQ], .021, 11, 0); [tube('brass', [f(t, h) for t in TQ], .008, 6, 0) for h in (.25, .48, .71)]; [tube('brass', [f(t, -.05), f(t, .95)], .012, 7) for t in np.linspace(.02, .98, 11)]
with on('foyer', 'E', 11.15): box_set('box', 1.35, z=-.92)
zone('box', 6.6, X1, -.1, 3.2, FZ0, 12.1, 'small'); sign('box', 7.1, 2.0 + .3, FZ1 - .006, (0, 0, -1), .001); sign('hall', 1.95, 2.15, FZ1 - .006, (0, 0, -1), .7); sign('galerie', 5.2, 1.7, FZ1 - .006, (0, 0, -1), .5); sign('evac', 2.0, 1.55, FZ1 - .006, (0, 0, -1), .34)
for x, z, y, sh in ((-1.2, 11.4, 4.9, 1), (.8, 11.1, 4.2, 0), (4.75, 13.9, 5.0, 1), (4.2, 13.3, 3.9, 0), (6.9, 11.3, 4.4, 0), (-3.6, 11.3, 4.4, 0), (-6.2, 11.2, 5.0, 0), (-5.4, 13.7, 5.4, 0)): put(relit('globe_x', 'foyer', 2650), x, y + .30, z, 0, 1.25, room='foyer', col='none'); tube_z = None; light('globe_foyer', 'point', x, y - .45, z, 'foyer', 760, 2650, 6.5, shadow=bool(sh)); hang('brass', x, z, y + .25, 6.7)
[lamp('globe', x, 2.995, 13.7, 'foyer', 520, 2650, 5, drop=.35, s=.8) for x in (-1.6, 1.8)]
for x, z, ry in ((-6.7, 13.9, 200), (-5.2, 14.0, 175)): put('modern_arm_chair_01', x, GY, z, ry, .92, room='foyer', col='box')
put('CoffeeTable_01', -5.95, GY, 14.1, 0, (.5, .8, .5), room='foyer', col='box'); put('potted_plant_04', 8.05, 0, 14.25, 0, 1.0, room='foyer'); put('potted_plant_01', -8.1, GY, 14.2, 0, 1.0, room='foyer'); put('potted_plant_02', 3.1, 0, 10.85, 0, 1.0, room='foyer')
put('exit', -1.0, 2.62, 10.46, 180, room='foyer', col='none'); put('extinguisher', .55, 0, 10.65, 180, room='foyer', col='none'); guards(-1.0, 10.0, -1, 2.6); print('foyer'); redraw()
# ---- behind it: throat, toilets, shop, gallery
St.room = 'throat'; [lamp('globe', x, 2.995, 16.4, 'foyer', 420, 2650, 4, drop=.3, s=.7) for x in (-1.1, 1.1)]
St.room = 'wc_public'
with on('wc_public', 'N', -5.1): [stall((i - 1.5) * .98, .98, 1.45, 'cream50', 2.05, 'wc_public', True, i == 2, 1, 1710 + i, i == 3) for i in range(4)]
with on('wc_public', 'S', -4.7): basins(0, 3, .75)
with on('wc_public', 'W', 16.6): urinals(0, 2, .72)
for x in (-7.0, -4.4): lamp('globe', x, 2.795, 16.1, 'wc', 1000, 3000, 5, drop=.25, s=.8)
St.room = 'shop'
with on('shop', 'N', 5.8): merch_set(4.2, lampy=2.3)
with on('shop', 'E', 16.2): put('number_rail', 0, 0, -.40, 0, .8, col='box'); [put(k, -.5 + j * .24, 1.23, -.44, 90 + jit(5), (.9, 1.0, 1.5), col='none') for j, k in enumerate(('shirt_grey', 'shirt_plain', 'tee3'))]
sign('cloak', X1 - .006, 2.05, 16.2, (-1, 0, 0), .7); lamp('globe', 4.6, 2.895, 16.2, 'foyer', 800, 2700, 5, drop=.3, shadow=True, s=.8)
# ================================================================ the oval
view((0, 1.65, 19), (0, 2.4, 34), 18); St.room = 'hall'; TE = math.asin((ED - OZ) / OB_); CL = 5.45
def ov(t, k=1.0): return (OA * k * math.cos(t), OZ + OB_ * k * math.sin(t))
def gaps(x, z):
    """The heights at which the oval wall stands at this place."""
    if z < OZ and abs(x) < 1.42: return [(2.5, 3.0)]
    if z < OZ and abs(x) < 5.4: return [(0, 3.0)]
    if x > 0 and 27.45 < z < 29.25: return [(2.36, CL)]
    return [(0, CL)]
TT = [-math.pi - TE];
while TT[-1] < TE: t = TT[-1]; TT.append(t + .168 / math.hypot(OA * math.sin(t), OB_ * math.cos(t)))
TT[-1] = TE
with obj('ovalwall', col='mesh', layer='Ground'):
    s_ = 0
    for a, b in zip(TT, TT[1:]):
        (xa, za), (xb, zb), (xm, zm) = ov(a), ov(b), ov((a + b) / 2); n = (-xm / OA ** 2, 0, -(zm - OZ) / OB_ ** 2); L_ = math.hypot(xb - xa, zb - za)
        for y0, y1 in gaps(xm, zm): quad('mintd', (xa, y0, za), (xb, y0, zb), (xb, y1, zb), (xa, y1, za), n, [(s_, y0), (s_ + L_, y0), (s_ + L_, y1), (s_, y1)])
        s_ += L_
with obj('slats', col='none'):
    for a, b in zip(TT, TT[1:]):
        t = (a + b) / 2; x, z = ov(t); nx, nz = -x / OA ** 2, -(z - OZ) / OB_ ** 2; l = math.hypot(nx, nz); ry = math.degrees(math.atan2(nx / l, nz / l))
        for y0, y1 in gaps(x, z):
            with at(x + nx / l * .035, 0, z + nz / l * .035, ry): box(PW, 0, y0 + (.12 if y0 == 0 else 0), 0, .098, y1 - y0 - (.12 if y0 == 0 else 0), .055, 0)
    for a, b in zip(TT, TT[1:]):
        (xa, za), (xb, zb) = ov(a, .990), ov(b, .990); xm = (xa + xb) / 2; zm = (za + zb) / 2
        if gaps(xm, zm)[0][0] == 0: beam('dark_grey', (xa, .06, za), (xb, .06, zb), .04, .12, 0); beam('brass', (xa, 1.12, za), (xb, 1.12, zb), .022, .035, 0)
with obj('ovalframes', col='box'): [box(PW, s * 1.42, 0, 17.72, .10, 3.0, .62, .006) for s in (-1, 1)]; [box(PW, 8.38, 0, z, .52, 2.36, .08, .006) for z in (27.45, 29.25)]
with obj('ovalframetop', col='none'): box(PW, 0, 2.5, 17.72, 2.94, .10, .62, .006); box(PW, 8.38, 2.36, 28.35, .52, .08, 1.88, .006); [quad('black_wall', (s * 7.05, 0, ED), (s * X1, 0, ED), (s * X1, CL, ED), (s * 7.05, CL, ED), (0, 0, -1)) for s in (-1, 1)]
IA, IB, IZ = 5.5, 4.7, 25.3; N_ = 72
def outerpt(t):
    x, z = ov(t)
    if z <= ED: return (x, z)
    x1 = OA * math.cos(TE); u = (t - TE) / (math.pi - 2 * TE); return (x1 - 2 * x1 * u, ED)
with obj('floatceiling', layer='Ground', col='none'):
    ts = np.linspace(-math.pi, math.pi, N_ + 1)
    for a, b in zip(ts, ts[1:]):
        o0, o1 = outerpt(a), outerpt(b); i0, i1 = (IA * math.cos(a), IZ + IB * math.sin(a)), (IA * math.cos(b), IZ + IB * math.sin(b)); quad('cream50', (*o0[:1], CL, o0[1]), (o1[0], CL, o1[1]), (i1[0], CL, i1[1]), (i0[0], CL, i0[1]), (0, -1, 0), [o0, o1, i1, i0]); m = (a + b) / 2
        quad('cream50', (i0[0], CL, i0[1]), (i1[0], CL, i1[1]), (i1[0] * 1.06, CL + .22, IZ + (i1[1] - IZ) * 1.06), (i0[0] * 1.06, CL + .22, IZ + (i0[1] - IZ) * 1.06), (math.cos(m), .6, math.sin(m))); quad(MT, (0, 5.92, IZ), (i0[0] * 1.10, 5.92, IZ + (i0[1] - IZ) * 1.10), (i1[0] * 1.10, 5.92, IZ + (i1[1] - IZ) * 1.10), (0, 5.92, IZ), (0, -1, 0), [(0, IZ), i0, i1, (0, IZ)])
        quad(MT, (i0[0] * 1.10, CL, IZ + (i0[1] - IZ) * 1.10), (i1[0] * 1.10, CL, IZ + (i1[1] - IZ) * 1.10), (i1[0] * 1.10, 5.92, IZ + (i1[1] - IZ) * 1.10), (i0[0] * 1.10, 5.92, IZ + (i0[1] - IZ) * 1.10), (-math.cos(m), 0, -math.sin(m)))
    xs = np.linspace(-5.4, 5.4, 25); fz = lambda x: OZ - OB_ * math.sqrt(1 - (x / OA) ** 2); [quad('cream50', (a, CL, 17.4), (b, CL, 17.4), (b, CL, fz(b)), (a, CL, fz(a)), (0, -1, 0), [(a, 17.4), (b, 17.4), (b, fz(b)), (a, fz(a))]) for a, b in zip(xs, xs[1:])]; plate('blk_paint', [(X0, ED), (X1, ED), (X1, HZ1), (X0, HZ1)], 5.85, False); quad('blk_paint', (X0, CL, ED + .01), (X1, CL, ED + .01), (X1, 5.86, ED + .01), (X0, 5.86, ED + .01), (0, 0, 1))
with obj('cove', col='none', shadow=False): tube(L('hall_house', 2600), [(IA * 1.075 * math.cos(t), CL + .10, IZ + IB * 1.075 * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 73)], .022, 6, 0)
for i in range(6): t = i * math.pi / 3 + .3; light('cove', 'point', IA * .92 * math.cos(t), 5.62, IZ + IB * .92 * math.sin(t), 'hall_house', 520, 2600, 6, shadow=False)
FZ = lambda x: 19.78 + .62 * (1 - (x / 5.4) ** 2)
with obj('hallgallery', layer='Ground', col='mesh'):
    [(quad('parquet', (a, GY, 15.2), (b, GY, 15.2), (b, GY, FZ(b)), (a, GY, FZ(a)), (0, 1, 0), [(a, 15.2), (b, 15.2), (b, FZ(b)), (a, FZ(a))]), quad('cream50', (a, 3.0, 17.5), (b, 3.0, 17.5), (b, 3.0, FZ(b)), (a, 3.0, FZ(a)), (0, -1, 0), [(a, 17.5), (b, 17.5), (b, FZ(b)), (a, FZ(a))]), quad(MT, (a, 2.94, FZ(a)), (b, 2.94, FZ(b)), (b, GY + .92, FZ(b)), (a, GY + .92, FZ(a)), (0, 0, 1)), quad(PW, (a, GY, FZ(a) - .06), (b, GY, FZ(b) - .06), (b, GY + .92, FZ(b) - .06), (a, GY + .92, FZ(a) - .06), (0, 0, -1))) for a, b in zip(xs, xs[1:])]; [quad(PW, (s * 5.4, 3.0, 17.4), (s * 5.4, 3.0, 19.8), (s * 5.4, CL, 19.8), (s * 5.4, CL, 17.4), (-s, 0, 0)) for s in (-1, 1)]
with obj('hallgallerydress', col='none'): [beam('brass', (a, GY + 1.0, FZ(a) - .03), (b, GY + 1.0, FZ(b) - .03), .05, .04, 0) for a, b in zip(xs, xs[1:])]; [tube('brass', [(x, GY + .90, FZ(x) - .03), (x, GY + .99, FZ(x) - .03)], .012, 7) for x in xs[::2]]; [box(PW, x, 2.98, FZ(x) + .02, .10, 1.12, .03, .002) for x in np.linspace(-5.25, 5.25, 46)]
for x, z in ((-3.0, 17.2), (.2, 17.0), (3.2, 17.2)): put('mid_century_lounge_chair', x, GY, z - .3, 0 + jit(10), .9, room='gallery', col='box')
[lamp('globe', x, 5.495, 16.6, 'hall_house', 380, 2650, 5, drop=.35, room='gallery', s=.8) for x in (-2.6, 2.6)]; sign('galerie2', 0, GY + 1.6, 15.206, (0, 0, 1), .5)
print('oval'); redraw()
stage_set(XC, ED, 8.8, 5.8, DK, 0, 3.3, 5.75, mon=-1, pa=5.35, rear=36.9, stick=6, front=MT, truss=9.2, legs=True, bright=1.3)
with at(XC, 0, 24.6): foh_set(3.4, 2.0, .2, None)
zone('foh', -2.0, 2.0, -.1, 3.6, 23.2, 26.0, 'hall')
with obj('wingdeck', room='wings', layer='Ground', col='mesh'):
    for a, b in ((X0, -4.4), (4.4, X1)): plate('blk_ply', [(a, ED), (b, ED), (b, HZ1), (a, HZ1)], DK); quad('blk_ply', (a, 0, ED + .02), (b, 0, ED + .02), (b, DK, ED + .02), (a, DK, ED + .02), (0, 0, -1))
    plate('blk_ply', [(-4.4, 37.18), (4.4, 37.18), (4.4, HZ1), (-4.4, HZ1)], DK)
with at(-6.4, 0, ED - 5 * .28): stair(1.0, 5, DK / 5, .28, PW, nose='brass', rails=(1,), rail='brass')
with obj('blacks', room='wings', col='none'): [curtain('velvet', (a, ED + .1), (b, ED + .1), DK + .02, 5.3, .2, .055, 6 + k, 8) for k, (a, b) in enumerate(((-5.8, -4.45), (4.45, 6.9)))]; [tube('blk_metal', [(a, 5.33, ED + .1), (b, 5.33, ED + .1)], .022, 10) for a, b in ((-7.0, -4.4), (4.4, 7.0))]
for i, (x, z) in enumerate(((-5.4, 23.4), (5.6, 22.8), (-6.0, 25.7), (5.9, 25.4))): put('bistro_wood', x, 0, z, 0, (.8, 1.42, .8), room='hall', col='box'); put(['pint', 'beer', 'mug', 'pint'][i], x + .08, size('bistro_wood')[1] * 1.42 + .002, z, 0, room='hall', col='none')
put('exit', 2.0, 2.68, 17.95, 180, room='hall', col='none'); put('extinguisher', -1.9, 0, 18.25, 180, room='hall', col='none') if False else None
stains([(-5, 5, 20, 30)], 16, 131, .002, (.1, .4)); mess([(-5, 5, 21, 30)], 6)
lk = (XC, DK, 35); q = random.Random(61)
for x, z in ((2.6, 20.6), (-2.4, 20.9), (.4, 21.4), (4.4, 21.6), (-4.4, 21.8), (2.9, 23.6), (-3.2, 23.8), (3.2, 25.6), (-3.4, 25.8), (5.0, 24.2)): spot('tiers', x, 0, z, q.uniform(-8, 8), 'stand', '', lk)
for x, z, ry in ((-4.8, 23.5, 15), (5.0, 22.9, -15), (-5.4, 25.8, 20)): spot('tiers', x, 0, z, ry, 'lean', '', lk)
for x in (-4.0, -1.8, 1.0, 3.8): spot('tiers', x, GY, FZ(x) - .5, 0, 'lean', '', lk)
pit_spots(-4.6, 4.6, 26.8, 30.6, 20, 0, lk); zone('pit', X0, X1, -.2, 5.9, 26.4, ED, 'hall'); zone('tiers', X0, X1, -.2, 5.9, 17.5, 26.4, 'hall'); zone('tiers', -5.4, 5.4, GY - .1, 5.5, 15.2, 17.5, 'hall')
crowd((-4.4, 4.4, 28.2, 30.9, 0, True, 0), (-5.4, 5.4, 26.4, 28.2, 0, False, .3), (2.4, 5.8, 21.4, 26.4, 0, False, .5), (-5.8, -2.4, 21.4, 26.4, 0, False, .5), (-4.6, 4.6, 17.6, 19.3, GY, False, .7)); Plan.site.update(crowdDoor=[0, 0, 18.6], echo='hall')
for z in (21.8, 25.2, 28.6):
    for x in (-6.0, 6.0) if z > 22 else (-5.0, 5.0): put(relit('batten_x', 'hall_work', 4200), x, CL - .01, z, 90, room='hall', col='none')
    light('hall_work', 'point', 0, 4.9, z, 'hall_work', 6800, 4200, 12)
light('hall_work_s', 'spot', 0, 5.8, 25.0, 'hall_work', 13000, 4200, 15, (0, -1, .03), angle=152, inner=90, shadow=True); light('oval_s', 'spot', 0, 5.8, 24.6, 'hall_house', 2600, 2650, 14, (0, -1, .03), angle=150, inner=60, shadow=True)
for t in (-150, -120, -60, -30, 0, 180): x, z = ov(RAD(t), .955); put(relit('sconce_x', 'hall_house', 2500), x * 1.0, 2.05 if abs(x) > 5.4 or z > OZ else 1.95, z, math.degrees(math.atan2(-math.cos(RAD(t)) * -1, -math.sin(RAD(t)) * -1)), 1, room='hall', col='none'); light('sconce', 'point', x * .93, 2.3, OZ + (z - OZ) * .93, 'hall_house', 260, 2500, 4)
Plan.sees['foyer'] = ['throat', 'gallery']; Plan.sees['throat'] = ['foyer', 'hall', 'shop']; Plan.sees['shop'] = ['throat']; Plan.sees['gallery'] = ['hall', 'foyer', 'wings']; Plan.sees['hall'] = ['throat', 'gallery', 'wings', 'load']; Plan.sees['load'] = ['hall', 'wings', 'corridor']; Plan.sees['corridor'] = ['load', 'resto', 'kitchen']; Plan.sees['resto'] = ['kitchen', 'corridor']; Plan.sees['kitchen'] = ['resto', 'corridor']
for x, z, ry, p in ((5.1, 33.4, 262, 'stand'), (5.4, 35.2, 250, 'lean'), (7.4, 37.2, 235, 'stand'), (-5.2, 35.8, 100, 'stand'), (-6.8, 37.4, 110, 'lean'), (5.4, 37.4, 240, 'stand')): spot('wings', x, DK, z, ry, p, '', (XC, DK, 35))
zone('wings', X0, -4.4, -.1, 5.9, ED, HZ1, 'hall'); zone('wings', 4.4, X1, -.1, 5.9, ED, HZ1, 'hall')
with at(0, DK, 0): cases([('case_cube', -8.0, 33.0, 0, 2), ('case_cube', -8.0, 33.9, 0, 1), ('case_cube', 8.0, 39.0, 0, 2)], 'wings')
for x, z in ((6.4, 35.6), (-6.4, 35.6)): light('wing', 'point', x, 2.9, z, 'running', 110, 6000, 5.5, room='wings', colour=(.12, .25, 1)); light('wing_work', 'point', x, 4.4, z, 'stage_work', 1700, 4200, 7, room='wings')
print('stage'); redraw()
# ================================================================ flat and practical
view((12.8, 1.65, 27), (12.8, 1.3, 38), 14); St.room = 'load'
with at(10.65, 0, 29.6): ramp(2.3, DK, 3.7, 'conc_polish', side=WO, rails=(1,), rail='p_yellow')
with obj('platform', layer='Ground', col='mesh'): plate('conc_polish', [(9.4, 33.3), (11.9, 33.3), (11.9, 35.6), (9.4, 35.6)], DK)
for z in (28.0, 33.0): lamp('batten', 10.65, 2.995, z, 'stairs', 2000, 4000, 7, shadow=z < 30)
sign('stage_l', 11.894, 2.6, 34.4, (-1, 0, 0), .001); sign('rampe', 11.894, 1.9, 31.0, (-1, 0, 0), .46)
[spot('stairs', x, y, z, r, p) for x, y, z, r, p in ((10.0, 0, 26.9, 30, 'stand'), (11.5, 0, 29.0, 270, 'lean'), (10.6, DK * .5, 31.45, 180, 'stand'), (11.4, DK, 35.2, 230, 'stand'), (10.0, 0, 24.8, 160, 'stand'), (11.8, 0, 24.6, 200, 'lean'))]; zone('stairs', 9.0, 12.0, -.2, 3.2, 23.4, 26.3, 'court')
St.room = 'corridor'
for z in (27.6, 31.0, 34.4, 38.0): lamp('globe', 12.8, 2.795, z, 'corridor', 760, 2900, 5.5, drop=.3, shadow=z in (31.0, 38.0), s=.7)
with obj('corsigns', col='none', shadow=False): sign('day', 12.106, 1.65, 29.4, (1, 0, 0), .22); sign('wifi', 12.106, 1.65, 29.75, (1, 0, 0), .22); sign('evac', 12.106, 1.65, 26.8, (1, 0, 0), .34); sign('stage_l', 13.494, 1.8, 27.95 + .1, (-1, 0, 0), .001); [sign('poster%d' % i, 12.106, 1.65, z, (1, 0, 0), .46, 0) for i, z in ((5, 30.8), (1, 31.4), (3, 34.6))]; sign('ordnung', 13.494, 1.65, 31.6, (-1, 0, 0), .36)
for x, z, ry, p in ((12.35, 29.0, 90, 'lean'), (13.25, 30.6, 270, 'lean'), (12.35, 32.2, 90, 'lean'), (13.25, 36.2, 270, 'lean'), (12.4, 35.4, 90, 'stand'), (12.8, 26.95, 0, 'stand')): spot('corridor', x, 0, z, ry, p)
St.room = 'kitchen'
with on('kitchen', 'S', 14.6): put('range', -.35, 0, -.42, 0, col='box'); things([('stockpot', -.5, -.35, 0), ('pan', -.13, -.5, 30)], .92); spot('kitchen', -.35, 0, -1.10, 0, 'work', 'cook')
with on('kitchen', 'E', 27.3): put('kit_table', 0, 0, -.37, 0, (1.0, 1, 1), col='box'); things([('wooden_cutting_board', -.2, -.42, 5), ('yellow_onion', -.1, -.4, 0), ('plates', .35, -.3, 0), ('bowls', -.55, -.3, 0)], .91); spot('kitchen', 0, 0, -1.02, 0, 'work', '')
lamp('panel', 15.1, 2.695, 27.3, 'kitchen', 1600, 3700, 5, shadow=True)
St.room = 'resto'
dining(15.5, 30.55, 90, 8, tw=2.2, table='wooden_table_02', chairs=['eames', 'eames', 'dining_chair_02', 'chair_cafe'], seed=71, ccol='none')
[spot('bar', x, 0, 28.85, 180, 'stand', 'coffee beer water snack', (x, 1.1, 28.4)) for x in (15.2, 15.85)]; zone('bar', 14.6, 16.6, -.1, 2.7, 28.4, 29.1, 'small')
with on('resto', 'N', 14.4):
    with obj('teatable'): box(PW, 0, 0, -.20, 1.1, .90, .36, .008); box('marble_green', 0, .90, -.21, 1.16, .03, .42, .006)
    things([('vintage_electric_kettle', -.35, -.2, 20), ('mugs', -.05, -.2, 0), ('mugs', .22, -.2, 90)], .932); [spot('bar', x, 0, -.70, 0, 'stand', 'coffee beer water snack', (x, 1.2, 0)) for x in (-.3, .25)]
zone('bar', 13.7, 15.0, -.1, 2.7, 31.3, 32.2, 'small'); [spot('resto', x, 0, z, r, 'stand', 'breakfast lunch dinner snack hang meeting') for x, z, r in ((14.1, 28.8, 80), (14.35, 30.3, 90), (14.3, 30.9, 100), (15.3, 32.0, 180), (16.25, 31.98, 190), (14.35, 29.75, 90))]
sign('menu', 16.0, 1.75, 32.194, (0, 0, -1), .46); [lamp('globe', 15.4, 2.695, z, 'resto', 900, 2700, 5, drop=.4, shadow=z < 30, s=.8) for z in (29.6, 31.2)]
St.room = 'office'
with on('office', 'S', 15.3): office_set(1.6, 61)
[spot('office', x, 0, z, r, 'stand') for x, z, r in ((14.15, 33.62, 120), (16.3, 33.55, 230))]; lamp('panel', 15.2, 2.695, 33.2, 'office', 1200, 3500, 4.5, shadow=True)
St.room = 'dressing'
with on('dressing', 'S', 15.5): sofa('sofa_02', 0, -.44, 0, 2)
with on('dressing', 'N', 15.35): mirror_table(0, 2.2, 2)
with on('dressing', 'W', 36.35): snack_table(0, 1.1, seed=101)
put('modern_arm_chair_01', 16.05, 0, 36.05, 255, .85, room='dressing'); spot('dressing', 15.98, 0, 36.03, 255, 'sit'); put('CoffeeTable_01', 15.4, 0, 35.45, 0, (.5, .8, .5), room='dressing', col='none'); coffee_mess(15.4, 35.45, size('CoffeeTable_01')[1] * .8, 211, 4, .14)
for x, z, ry, o in ((14.65, 36.2, -90, 'snack water beer coffee'), (14.6, 35.65, -90, 'water beer snack coffee'), (14.3, 34.75, 60, 'warmup stretch call_home'), (16.25, 34.9 + .3, 90, 'call_home')): spot('dressing', x, 0, z, ry, 'stand', o)
with obj('sheer', col='none'): curtain('cloth_white', (16.5, 36.45), (16.5, 36.8), .04, 2.45, .12, .04, 3, 7); curtain('cloth_white', (16.5, 34.45), (16.5, 34.75), .04, 2.45, .12, .04, 4, 7); tube('brass', [(16.5, 2.48, 34.4), (16.5, 2.48, 36.9)], .012, 8)
lamp('globe', 15.1, 2.695, 35.6, 'dressing', 1300, 2700, 6, drop=.4, shadow=True, s=.9); sign('gartentuer', 16.594, 1.55, 36.93, (-1, 0, 0), .24)
St.room = 'dressing2'
with on('dressing2', 'E', 38.45): sofa('sofa_02', 0, -.44, 0, 2, 'dressing2', .92)
with on('dressing2', 'N', 15.0): mirror_table(0, 1.7, 1, 'dressing2', kind='plain', lum=560, place='dressing2')
with on('dressing2', 'S', 15.0): hooks(0, 5, 1.7, .18, [('towel_hung', 1), ('shirt_grey', 3)], PW)
put('fridge_small', 14.02, 0, 39.25, -90, room='dressing2') if False else put('fridge_small', 16.25, 0, 37.62, 180, room='dressing2'); [spot('dressing2', x, 0, z, r, 'stand', o) for x, z, r, o in ((15.6, 37.75, 90, 'water beer'), (14.3, 38.5, 60, ''), (14.6, 37.75, 60, ''), (15.3, 38.35, 90, ''))]; lamp('globe', 15.1, 2.695, 38.5, 'dressing2', 1100, 2700, 5.5, drop=.4, shadow=True, s=.9)
for i, (r_, z) in enumerate((('shower', 36.4), ('shower2', 37.8))):
    St.room = r_
    with on(r_, 'W', z): shower_set(0, 1.0, 1.0, 'curtain', 'cloth_white')
    with on(r_, 'N', 11.2): hooks(0, 3, 1.65, .2, [('towel_hung', 1)], PW)
    put(relit('bulkhead_x', 'shower', 3400), 10.8, 2.49, z, 0, 1, room=r_, col='none', rx=-90); light(r_, 'point', 10.8, 2.1, z, 'shower', 850, 3400, 4, room=r_)
St.room = 'wc_back'
with on('wc_back', 'W', 39.1): put('wc', 0, 0, -.34, 0, col='box'); spot('wc_back', 0, 0, -.98, 0, 'stand', 'toilet')
with on('wc_back', 'N', 11.0): put('sink', 0, .86, 0, 0, (.6, 1, .6)); put('tap', 0, .86, -.05, 0, (.8, .8, .8), col='none', kind='tap', args=dict(sound='tap', seconds=6, what='tap')); spot('wc_back', 0, 0, -.56, 0, 'stand', 'wash_face')
put(relit('bulkhead_x', 'wc_back', 3300), 10.7, 2.49, 39.1, 0, .9, room='wc_back', col='none', rx=-90); light('wc_back', 'point', 10.7, 2.1, 39.1, 'wc_back', 700, 3300, 3.5)
finish_site()
V_ = [((0, 1.65, 19.2), (0, 2.6, 34)), ((XC, DK + 1.65, 34.6), (0, 2.6, 18)), ((-5.4, 1.65, 29.4), (6, 2.6, 20)), ((0, GY + 1.65, 18.4), (0, 2.4, 33)), ((-3.4, 1.65, 10.9), (4.4, 1.9, 14.0)), ((3.0, 1.65, 11.0), (-7.4, 1.3, 14.0)), ((6.9, 1.65, 14.3), (4.2, 2.0, 10.6)), ((-7.4, GY + 1.65, 13.4), (5, 3.2, 12.6)), ((.4, 1.65, 15.4), (.2, 1.5, 24)), ((3.0, 1.65, 15.6), (7.6, 1.2, 17.6)), ((12.8, 1.65, 26.8), (12.8, 1.3, 38)), ((14.0, 1.65, 28.7), (16.2, .9, 31.8)), ((14.0, 1.65, 34.4), (16.4, .9, 36.6)), ((14.0, 1.65, 39.3), (16.3, .8, 37.6)), ((11.6, 1.65, 26.8), (9.8, 1.5, 34)), ((-5.5, 1.7, -2), (1.4, 3.4, 10)), ((26, 1.7, 17), (11, 2.4, 27)), ((-3.0, 1.65, 15.6), (-7.6, 1.0, 17.6)), ((22, 1.7, 41), (16, 1.6, 35))]
shots('karlsruhe', V_)
looks(*[(s, m, *V_[i]) for s, m, i in (('work', 690, 0), ('doors', 1160, 0), ('doors', 1160, 1), ('doors', 1160, 2), ('doors', 1160, 3), ('work', 690, 4), ('doors', 1160, 4), ('doors', 1160, 5), ('doors', 1160, 6), ('doors', 1160, 7), ('doors', 1160, 8), ('doors', 1160, 9), ('work', 690, 10), ('work', 690, 12), ('work', 690, 15), ('doors', 1200, 15), ('work', 690, 16), ('work', 690, 18), ('show', 1290, 1))])
