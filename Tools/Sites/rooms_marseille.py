"""Espace Julien, Marseille: a real theatre of the 1980s in the shell of an old street house. A tiled foyer with a long bar, three steps up into a burgundy hall whose floor slopes down to the stage, a balcony with folded velvet seats, a gilded proscenium with a red curtain, and behind it a stage house with wings, a pin rail and a fly gallery. In the wing next door: green room, laundry, a long corridor with four brass numbers, and stairs to a terrace on the roof."""
view((1, 2.2, 20), (1, 3.4, 40), 18); X0, X1, Z1_, XC, HY = -9.6, 11.6, 49.6, 1.0, 9.4; SLT, ZA, ZB = .6, 16.4, 34.0; UP_, RF = 3.6, 6.9; PR0, PR1, PT_ = -5.2, 7.2, 7.4; BG, CR, WP = 'burgundy', 'p_cream', 'white_plaster'
FL = lambda z: SLT if z < ZA else SLT * (ZB - z) / (ZB - ZA) if z < ZB else 0.0
mats(dict(burgundy=_t('painted_plaster_wall', 3, (.30, .045, .065), (0, .45)), tile_burg=dict(MATS['tile_white'], tint=[.36, .05, .08]), velvet_red=_t('velvet', .6, (.58, .05, .07), (0, .3), double=True), velvet_seat=_t('velvet', .5, (.50, .05, .08), (0, .3)), ochre=_t('painted_plaster_wall', 3, (1.0, .72, .42), (0, .35)), shutter=_c((.24, .42, .40), (.3, .5))))
with part('seat'):                                                               # folded, the row screwed to the floor
    box('velvet_seat', 0, .42, .06, .48, .56, .09, .03); rbox('velvet_seat', 0, .44, -.06, .46, .42, .10, .03, 3); [box('timber_dark', s * .27, .30, -.04, .045, .34, .40, .01) for s in (-1, 1)]; [box('blk_metal', s * .27, 0, 0, .04, .32, .06, .003) for s in (-1, 1)]; cyl('brass', 0, .90, .012, .022, .006, 14, .001, 'z')
def shut_(x, y, w, h, z=-.02):
    for s in (-1, 1): box('shutter', x + s * (w / 2 + w * .25), y, z - .03, w / 2 - .02, h, .035, .004); [box('shutter', x + s * (w / 2 + w * .25), y + .06 + i * .10, z - .055, w / 2 - .10, .05, .012, .002) for i in range(int((h - .1) / .10))]
# ---- plan
room('wc_public', X0, -5.8, .4, 6.8, 0, 3.0, dict(W='tile_white', E='tile_white', S='tile_white', N='tile_burg'), 'tile_floor', 'ceil_white', None, None, .5, 'wc_public', 'small', .3, 'timber_dark')
room('foyer', -5.6, X1, .4, 13.6, 0, 4.0, dict(W=CR, E=BG, S=CR, N=BG), None, 'stucco', None, ('tile_burg', 1.5), .45, '', 'corridor', ev=.15)
room('merchroom', X0, -5.8, 7.0, 13.6, 0, 3.4, dict(W=BG, E=CR, S=BG, N=BG), 'tile_red', 'stucco', None, None, .35, '', 'small', ev=.1)
room('hall', X0, X1, 14.0, 36.9, 0, HY, dict(W=BG, E=BG, S=BG, N=BG), None, 'charcoal', None, None, .24, '', 'hall', ev=.05)
room('house', X0, X1, 37.4, Z1_, 0, 11.0, 'blk_plaster', None, 'charcoal', None, None, .12, 'wings', 'hall', ev=0)
room('load', 12.4, 15.0, 30.4, Z1_, 0, 3.32, 'block_white', None, 'ceil_white', None, ('p_grey', 1.3), .5, 'stairs', 'corridor', ev=.15)
room('corridor', 15.2, 19.6, 30.4, 35.6, 0, 3.0, CR, None, None, None, ('tile_burg', 1.2), .5, 'corridor', 'corridor', ev=.15)
room('resto', 15.2, 19.6, 35.8, 42.6, 0, 3.0, dict(W=BG, E=CR, S=CR, N=CR), 'parquet', 'ceil_white', 'timber_dark', None, .45, 'resto', 'small', ev=.2)
room('kitchen', 15.2, 19.6, 42.8, 46.2, 0, 3.0, 'tile_white', 'tile_floor', 'ceil_white', None, None, .6, 'kitchen', 'small', ev=.2)
room('laundry', 15.2, 19.6, 46.4, Z1_, 0, 3.0, 'tile_white', 'tile_floor', 'ceil_white', None, None, .6, 'corridor', 'small', ev=.2)
room('corridor', 12.4, 13.8, 30.4, Z1_, UP_, 6.3, dict(W=CR, E=CR, S=CR, N=BG), 'lino_red', 'ceil_white', 'timber_dark', None, .5, 'corridor', 'corridor', ev=.15, name='corridor_u')
room('stairtop', 14.0, 19.6, 30.4, 35.6, UP_, 9.1, CR, None, 'ceil_white', None, None, .5, 'corridor', 'corridor', ev=.15)
room('dressing', 14.0, 19.6, 35.8, 39.9, UP_, 6.3, dict(W=BG, E=WP, S=WP, N=WP), 'parquet', 'ceil_white', 'timber_dark', None, .5, 'dressing', 'small', .4, ev=.15)
room('dressing2', 14.0, 19.6, 40.1, 43.2, UP_, 6.3, dict(W=WP, E=WP, S=WP, N=BG), 'parquet', 'ceil_white', 'timber_dark', None, .5, 'dressing2', 'small', .3, ev=.15)
room('office', 14.0, 19.6, 43.4, 45.6, UP_, 6.3, WP, 'lino_grey', 'ceil_white', 'timber_dark', None, .55, 'office', 'small', .3, ev=.1)
room('wc_back', 14.0, 16.4, 45.8, 47.3, UP_, 6.2, 'tile_white', 'tile_floor', 'ceil_white', None, None, .6, 'wc_back', 'small', .8)
room('shower', 14.0, 19.6, 47.5, Z1_, UP_, 6.2, dict(W='tile_white', E='tile_white', S='tile_burg', N='tile_white'), 'tile_floor', 'ceil_white', None, None, .55, 'shower', 'small', .8)
OC, SD, AN = 'ochre', 'stucco', 'stucco'
outer(OC, 'z', 0, -10, 12, -.15, 12, -1, 'front'); outer(SD, 'x', -10, 0, 50, -.15, 12, -1, 'side'); outer(SD, 'x', 12, 0, 30, -.15, 12, 1, 'side'); outer(SD, 'x', 12, 30, 50, 6.7, 12, 1, 'side'); outer(SD, 'z', 50, -10, 12, -.15, 12, 1, 'side')
outer(AN, 'z', 30, 12, 20, -.15, 8.0, -1, 'annex'); outer(AN, 'x', 20, 30, 50, -.15, 8.0, 1, 'annex'); outer(AN, 'z', 50, 12, 20, -.15, 8.0, 1, 'annex')
def tag(item, side=1, w_=.28): return lambda s, w, h: sign(item, s * w / 2, 1.6, .023 * side, (0, 0, side), w_)
door('public', 'z', .2, 0, 2.6, 2.8, 0, 'burgundy', double=True, into=-1, maker=gleaf, en='Espace Julien', fr='Espace Julien', trim='brass', room='outside')
door('hall', 'z', 13.8, -3.2, 2.2, 2.5, SLT, BG, double=True, into=1, style='port', maker=pleaf, back=BG, en='Stalls', fr='Orchestre', trim='brass', start=1, room='foyer'); door('hall2', 'z', 13.8, 5.2, 2.2, 2.5, SLT, BG, double=True, into=1, style='port', maker=pleaf, back=BG, en='Stalls', fr='Orchestre', trim='brass', start=1, room='foyer')
door('wc', 'x', -5.7, 4.6, .95, 2.1, 0, BG, into=-1, hinge=0, en='Toilets', fr='Toilettes', trim='brass', room='foyer', maker=pleaf, extra=lambda s, w, h: sign('wc', s * w / 2, 1.62, -.023, (0, 0, -1), .42)); hole('x', -5.7, 9.2, 3.4, 0, 2.8, 'hole', 'timber_dark', arch=.4, step='tile_red')
door('load', 'z', 30.2, 13.7, 2.2, 2.8, 0, 'shutter', double=True, into=-1, maker=pleaf, back='iron', en='Load-in', fr='Chargement', trim='iron', room='outside')
door('stage', 'x', 12.0, 46.0, 2.2, 2.12, 1.1, 'iron', double=True, into=1, style='fire', back=BG, en='Stage', fr='Scène', trim='iron', room='load', start=1)
door('backstage', 'z', 30.2, 16.4, 1.1, 2.3, 0, 'shutter', into=1, hinge=1, maker=pleaf, back=CR, en='Artists', fr='Artistes', trim='iron', room='outside', extra=lambda s, w, h: sign('private', s * w / 2, 1.62, -.02, (0, 0, -1), .3))
door('loadin', 'x', 15.1, 31.3, .95, 2.1, 0, 'dark_grey', into=-1, hinge=1, style='port', en='Stage', fr='Scène', trim='iron', start=1, room='corridor', extra=tag('stage_l', 1))
hole('z', 35.7, 18.6, 1.4, 0, 2.3, 'hole', 'timber_dark', step='parquet'); door('kitchen', 'z', 42.7, 18.9, .9, 2.05, 0, CR, into=1, hinge=1, room='resto', trim='timber_dark', en='Kitchen', fr='Cuisine', start=1, extra=tag('kitchen', -1)); hole('z', 42.7, 16.7, 2.2, 1.0, 2.1, 'hole', 'steel', step='steel'); door('laundry', 'z', 46.3, 18.9, .9, 2.05, 0, CR, into=1, hinge=1, room='kitchen', trim='timber_dark', en='Laundry', fr='Buanderie', start=1)
hole('x', 13.9, 31.4, 1.5, UP_, UP_ + 2.2, 'hole', 'timber_dark', step='lino_red')
for n_, z_, it_, num in (('dressing', 37.6, 'dress1', 1), ('dressing2', 41.6, 'dress2', 2), ('office', 44.5, 'office', 3), ('wc_back', 46.6, None, 0), ('shower', 48.6, 'shower', 4)): door(n_, 'x', 13.9, z_, .90, 2.1, UP_, BG, into=1, hinge=0, maker=pleaf, lock=n_ if n_ != 'office' else None, start=1 if n_ == 'office' else 0, room='corridor_u', trim='timber_dark', en='Production' if n_ == 'office' else None, fr='Production' if n_ == 'office' else None, extra=(lambda it, k: lambda s, w, h: ((sign('l%d' % k, s * w / 2, 1.74, -.022, (0, 0, -1), .20) if k else paper('p_both', s * w / 2, 1.6, -.023, (0, 0, -1), .15, 0)), sign(it, s * w / 2, 1.42, -.023, (0, 0, -1), .24) if it else None))(it_, num))
door('roof', 'z', 35.7, 14.95, .92, 2.05, RF, 'shutter', into=1, hinge=0, maker=pleaf, en='The terrace', fr='La terrasse', trim='iron', room='stairtop')
# ---- windows: the street front, the south light
for x in (-3.6, 3.6, 7.6): window('z', .2, x, 2.0, .5, 2.9, 'burgundy', 2, 1, 'glass', .8, sill='marble', reveal=CR, arch=.45)
window('z', .2, -7.7, 1.4, 1.9, 2.8, 'burgundy', 2, 1, 'glass_frost', .5, sill='marble', reveal='tile_white')
for y0, y1, lit in ((5.0, 7.2, .5), (8.6, 10.6, .3)):
    for i, x in enumerate((-7.7, -3.6, 0, 3.6, 7.6, 10.4)): window('z', .2, x, 1.15, y0, y1, 'white_paint', 2, 3, 'glass_dirty', [0, lit, .2, 0, lit, 0][(i + int(y0)) % 6], sill='marble', fake=True)
window('z', 30.2, 18.6, 1.2, 1.0, 2.3, 'white_paint', 2, 2, 'glass', .8, sill='marble', reveal=CR); window('z', 30.2, 13.1, .9, UP_ + .9, UP_ + 2.2, 'white_paint', 1, 2, 'glass', .8, sill='marble', reveal=CR); window('z', 30.2, 16.8, 1.8, UP_ + .9, UP_ + 2.4, 'white_paint', 3, 2, 'glass', .8, sill='marble', reveal=CR)
for z, r_ in ((37.6, CR), (40.6, CR), (44.6, 'tile_white')): window('x', 19.8, z, 1.4, .95, 2.4, 'white_paint', 2, 2, 'glass', .9, sill='marble', reveal=r_)
for z, w, r_ in ((37.0, 1.2, WP), (38.8, 1.2, WP), (41.6, 1.3, WP), (44.5, 1.1, WP)): window('x', 19.8, z, w, UP_ + .9, UP_ + 2.3, 'white_paint', 2, 2, 'glass', .9, sill='marble', reveal=r_)
window('x', 19.8, 48.6, .8, UP_ + 1.5, UP_ + 2.2, 'white_paint', 1, 1, 'glass_frost', .8, sill='marble', reveal='tile_white')
hole('z', 37.15, XC, PR1 - PR0, 0, PT_, 'hole', BG)
raise_walls(); trims(); windows(); print('walls'); redraw()
# ================================================================ the street front
pitched_roof((-10, 12, 0, 14), 12.0, 14.4, 'tiles_red', .5, 'x', SD); flat_roof((-10, 12, 14, 50), 11.7, SD, 'slate', .3, .3); St.room = 'outside'
with obj('front_dress', room='outside', col='none'):
    box('marble', 1, -.12, -.05, 21.9, .8, .12, .01); box('lintel', 1, 3.95, -.10, 22.2, .24, .24, .012); box('lintel', 1, 11.55, -.20, 22.4, .30, .46, .02); [box('lintel', x, 11.2, -.18, .16, .35, .34, .02) for x in np.arange(-9.6, 12, .8)]; box('lintel', 1, 7.95, -.05, 22.0, .12, .10, .004)
    for x in (-9.75, -5.6, 5.6, 11.75): box(OC, x, 4.2, -.05, .5, 7.0, .10, .006)
    for y0, h in ((5.0, 2.2), (8.6, 2.0)): [shut_(x, y0, 1.15, h) for x in (-7.7, -3.6, 0, 3.6, 7.6)]; [box('lintel', x, y0 + h + .06, -.06, 1.5, .10, .14, .006) for x in (-7.7, -3.6, 0, 3.6, 7.6, 10.4)]
    box('burgundy', 0, 3.25, -1.0, 6.4, .42, 2.0, .02); box('brass', 0, 3.23, -2.01, 6.44, .03, .02, .002); box('brass', 0, 3.66, -2.01, 6.44, .03, .02, .002); [box('brass', s * 3.21, y, -1.0, .02, .03, 2.0, .002) for s in (-1, 1) for y in (3.23, 3.66)]; [tube('iron', [(s * 2.9, 3.7, -1.9), (s * 2.9, 5.0, -.04)], .014, 8) for s in (-1, 1)]; [tube('zinc', [(x, 11.4, -.10), (x, 0, -.10)], .055, 12) for x in (-9.3, 11.3)]
with obj('marquee', room='court', col='none'): [cyl('L.court.2600', -2.8 + i * .7, 3.235, -.35 - j * .55, .05, .02, 12, .002) for i in range(9) for j in range(3)]
with obj('name', room='sign', col='none'):
    with at(0, 3.72, -1.92): letters('ESPACE JULIEN', 'bebas', .72, 'L.sign.2800', .08, 'burgundy', 1.08)
light('letters', 'point', 0, 4.3, -3.2, 'sign', 2300, 2800, 8, room='sign'); light('canopy', 'spot', 0, 3.18, -1.0, 'court', 3000, 2700, 7, (0, -1, 0), angle=135, inner=50, room='court')
with obj('frames', room='outside', col='none', shadow=False): [(box('brass', x, .95, -.03, .74, 1.02, .05, .004), sign('poster%d' % i, x, 1.46, -.058, (0, 0, -1), .62, 0, .002)) for i, x in ((0, -5.6 + .85 - .1), (3, 1.95), (5, 5.6))] if False else [(box('brass', x, .95, -.03, .70, .98, .05, .004), sign('poster%d' % i, x, 1.44, -.058, (0, 0, -1), .60, 0, .002)) for i, x in ((0, -5.75), (3, -1.95), (5, 5.6), (2, 9.6))]
with at(13.7, 3.7, 30.0): walllamp('bulkhead', 0, 0, 'court', 4600, 3500, 11, out=.7)
with at(16.4, 2.75, 30.0): walllamp('bulkhead', 0, 0, 'court', 1700, 2700, 7, out=.5)
# the terrace on the roof
with obj('annexroof', room='outside', layer='Ground', col='mesh'): plate('tile_red', [(12.0, 35.75), (20, 35.75), (20, 50), (12, 50)], RF)
with obj('annexroof2', room='outside', layer='Ground', col='none'): plate('slate', [(12.0, 30), (20, 30), (20, 36.0), (12, 36.0)], 9.3)
outer(AN, 'z', 30, 12, 20, 8.0, 9.5, -1, 'hut'); outer(AN, 'x', 20, 30, 35.95, 8.0, 9.5, 1, 'hut')
with obj('hut', room='outside', col='mesh'): face(AN, 'z', 35.95, 12.0, 20, RF, 9.5, 1, [(16.42, 17.38, RF, RF + 2.05)]); [box('zinc', x, 9.5, z, w, .06, d, .006) for x, z, w, d in ((16, 30.1, 8.1, .3), (16, 35.9, 8.1, .3), (19.9, 33, .3, 6.0), (12.1, 33, .3, 6.0))]
with obj('parapet', room='outside', col='mesh'): [face(AN, 'x', 19.72, 35.95, 49.72, RF, 8.0, -1), face(AN, 'z', 49.72, 12, 19.72, RF, 8.0, -1)]; box('marble', 19.86, 8.0, 43, .40, .06, 14.2, .01); box('marble', 16, 8.0, 49.86, 8.0, .06, .40, .01)
St.room = 'terrace'
things([('gallinera_table', 16.2, 40.2, 0), ('planter_box_01_0', 19.2, 38.0, 90), ('planter_box_02_0', 19.2, 44.0, 90), ('potted_plant_01', 12.8, 36.6, 0), ('potted_plant_02', 18.9, 48.9, 0), ('ashbin', 16.5, 36.4, 0), ('parasol_shut', 18.4, 46.6, 0)], RF, col='box', room='terrace'); [put('gallinera_chair', 16.2 + .95 * math.cos(a), RF, 40.2 + .95 * math.sin(a), 90 - math.degrees(a), room='terrace', col='none') for a in (.3, 1.9, 3.4, 5.0)]; put('mid_century_lounge_chair', 14.4, RF, 45.6, 150, .95, room='terrace'); sign('toit', 16.0, RF + 1.6, 35.955, (0, 0, 1), .38, 1)
with obj('terracebulbs', room='court', col='none'): [festoon((12.1, RF + 2.9, z), (19.8, RF + 2.4, z + 2.4), 'court', sag=.3, every=.5, k=2350, lumen=700, rng=7) for z in (37.4, 42.4)]; [tube('iron', [(19.86, 8.0, z), (19.86, RF + 2.45, z)], .025, 9) for z in (39.8, 44.8)]
for x, z, ry in ((14.5, 31.3, 60), (14.5, 33.4, 100), (18.2, 31.0, 250)): spot('corridor', x, UP_, z, ry, 'stand')      # not on the terrace: the route finder does not get up there, though the way measures clear
zone('corridor', 12, 19.8, RF - .1, 9.4, 35.9, 49.8, 'court'); print('street and roof'); redraw()
# ================================================================ foyer
view((10.4, 1.65, 1.6), (-4, 1.6, 12), 17); St.room = 'foyer'
with obj('foyerfloor', layer='Ground'):
    plate('mosaic', [(-5.6, .4), (X1, .4), (X1, 11.1), (-5.6, 11.1)], 0); plate('marble', [(-5.6, 12.0), (X1, 12.0), (X1, 14.0), (-5.6, 14.0)], SLT)
    for i in range(3): z0, y0 = 11.1 + i * .3, i * .2; quad('marble', (-5.6, y0, z0), (X1, y0, z0), (X1, y0 + .2, z0), (-5.6, y0 + .2, z0), (0, 0, -1)); plate('marble', [(-5.6, z0), (X1, z0), (X1, z0 + .3), (-5.6, z0 + .3)], y0 + .2)
with obj('stepnose', col='none'): [box('brass', 3.0, .2 * (i + 1) - .004, 11.1 + i * .3 + .02, 17.2, .008, .035, .001) for i in range(3)]
with obj('steprails', col='mesh'): [(tube('brass', [(x, 0, 11.0), (x, .92, 11.0), (x, 1.52, 12.1), (x, 1.52, 12.35)], .022, 10, .05), tube('brass', [(x, .6, 12.1), (x, 1.52, 12.1)], .018, 8)) for x in (-1.6, 3.4, 7.2)]
with obj('foyercol', col='mesh'):
    for x in (-2.2, 4.2): cyl('tile_burg', x, 0, 6.4, .30, 3.6, 30, .004); cyl('brass', x, 0, 6.4, .325, .10, 30, .008); cyl('brass', x, 3.5, 6.4, .34, .08, 30, .02); cyl('stucco', x, 3.58, 6.4, .5, .42, 30, .10)
with obj('foyerceil', col='none'):
    for x, z in ((-2.2, 6.4), (4.2, 6.4), (9.0, 6.4)): tube('brass', [(x + 1.7 * math.cos(a), 3.97, z + 1.7 * math.sin(a)) for a in np.linspace(0, 6.2832, 37)], .025, 6, 0)
with on('foyer', 'E', 5.6): bar_set(9.0, BG, 'marble', back='shelves', backmat='timber_dark', panel='frames', pend='globe', pendy=2.0, drop=1.2, taps=4, workers=3, n=11, k=2650, seed=93, foot='brass', h=1.1, lum=850)
with obj('barmirror', col='none'): None
sign('drinks', X1 - .006, 2.0, 10.65, (-1, 0, 0), .52); zone('hallbar', 8.2, X1, -.1, 3.9, .4, 10.9, 'corridor')
with on('foyer', 'S', 5.6 - 3.7) if False else on('foyer', 'W', 1.7): box_set('box', 1.7, z=-1.0)
sign('box', -5.594, 2.7, 1.7, (1, 0, 0), .85); zone('box', -5.6, -3.4, -.1, 3.2, .5, 3.0, 'small')
with obj('glassposters', col='none', shadow=False):
    for k, x in enumerate((-.6, .7, 2.0)): box('brass', x, 1.75 - .52 + SLT - .02, 13.58, .72, 1.02, .05, .004); sign('poster%d' % (k * 2 % 6), x, 1.74 + SLT, 13.552, (0, 0, -1), .62, 0, .002)
    for k, z in enumerate((3.2, 7.6 - .6 * 7)): None
    sign('orch', -3.2, SLT + 2.98, 13.594, (0, 0, -1), 1.3); sign('orch', 5.2, SLT + 2.98, 13.594, (0, 0, -1), 1.3); sign('ears', 8.6, 2.3, 13.594, (0, 0, -1), .55); sign('evac', 8.6, 1.75, 13.594, (0, 0, -1), .42)
for x, z, sh in ((-2.2, 9.0, 0), (1.0, 6.4, 1), (4.2, 3.4, 0), (4.2, 9.4, 0), (-2.2, 3.4, 0)): lamp('globe', x, 3.995, z, 'foyer', 1300, 2700, 7.5, drop=.9, shadow=bool(sh), s=1.2)
things([('potted_plant_01', -5.1, 10.5, 0), ('pachira_aquatica_01_0', 2.0, .95, 0)], 0, col='box', room='foyer'); put('exit', 0, 3.0, .46, 180, room='foyer', col='none'); put('extinguisher', 1.75, 0, .65, 180, room='foyer', col='none'); guards(0, 0, -1, 3.2)
for x, z in ((1.0, 3.0), (5.6, 8.2)): put('round_wooden_table_02', x, 0, z, 0, room='foyer')
St.room = 'merchroom'
with on('merchroom', 'W', 9.8): merch_set(3.8, lampy=2.8)
with on('merchroom', 'N', -7.7): put('number_rail', 0, 0, -.40, 0, .95, col='box'); [put(k, -.7 + j * .2, 1.45, -.44, 90 + jit(5), (.9, 1.1, 1.5), col='none') for j, k in enumerate(('shirt_grey', 'shirt_plain', 'tee3', 'shirt_grey', 'shirt_plain', 'shirt_grey'))]
sign('cloak', -7.7, 2.5, 13.594, (0, 0, -1), 1.0); lamp('globe', -7.4, 3.395, 10.4, 'foyer', 1000, 2700, 6, drop=.7)
St.room = 'wc_public'
with on('wc_public', 'W', 3.8): [stall((i - 2) * .98, .98, 1.5, BG, 2.1, 'wc_public', True, i == 1, 4, 1010 + i, i == 4) for i in range(5)]
with on('wc_public', 'E', 2.0): basins(0, 3, .7)
with on('wc_public', 'N', -6.9): urinals(0, 2, .72)
for z in (2.2, 5.2): lamp('panel', -7.2, 2.995, z, 'wc', 1300, 3700, 5)
print('foyer'); redraw()
# ================================================================ the hall
view((1, 2.2, 20), (1, 3.4, 40), 18); St.room = 'hall'; BY, BZ = 4.2, 21.6
with obj('hallfloor', layer='Ground', col='mesh'):
    plate('carpet_red', [(X0, 14.0), (X1, 14.0), (X1, ZA), (X0, ZA)], SLT); quad('parquet_dark', (X0, SLT, ZA), (X1, SLT, ZA), (X1, 0, ZB), (X0, 0, ZB), (0, 1, SLT / (ZB - ZA)), [(X0, ZA), (X1, ZA), (X1, ZB), (X0, ZB)]); plate('parquet_dark', [(X0, ZB), (X1, ZB), (X1, 36.9), (X0, 36.9)], 0)
with obj('hallwalls', col='none'):                                               # pleated panels between pilasters, a brass line, fins that throw the sound about
    for s, x in ((1, X0), (-1, X1)):
        for z in np.arange(15.4, 36.6, 3.5): box('timber_dark', x + s * .10, 0, z, .20, 8.2, .30, .01); box('brass', x + s * .205, 1.6, z, .012, 6.0, .03, .002)
        for z in np.arange(15.4, 33.0, 3.5):
            for i in range(9): box('velvet_seat', x + s * .05, 1.75, z + .42 + i * .335, .10, 5.6, .20, .05)
        box('timber_dark', x + s * .04, 0, 25.5, .08, 1.55, 22.9, .004); box('brass', x + s * .09, 1.55, 25.5, .04, .04, 22.9, .003)
with obj('ceiling_waves', col='none'):                                           # five long shells under the roof
    for i, z in enumerate((17.6, 21.4, 25.2, 29.0, 32.8)):
        q_ = [(z - 1.6 + t * 3.2, 8.35 + .28 * i * .0 + .55 * (t - .5) ** 2 * 2 - .25 * t) for t in np.linspace(0, 1, 7)]
        for (za, ya), (zb, yb) in zip(q_, q_[1:]): n = np.array([0, -(zb - za), yb - ya]); n /= np.linalg.norm(n); quad('veneer_red', (-7.8, ya, za), (9.8, ya, za), (9.8, yb, zb), (-7.8, yb, zb), tuple(n)); quad('blk_paint', (-7.8, ya + .03, za), (9.8, ya + .03, za), (9.8, yb + .03, zb), (-7.8, yb + .03, zb), tuple(-n))
        [hang('blk_metal', x, z, 8.5, HY) for x in (-6.0, 1.0, 8.0)]
# the balcony, its seats folded up for the night
with obj('balcony', layer='Ground', col='mesh'):
    for i, (z0, z1, y) in enumerate(((14.0, 16.0, BY + .9), (16.0, 17.8, BY + .6), (17.8, 19.6, BY + .3), (19.6, BZ, BY))): w0 = X0 if i < 3 else X0; plate('carpet_red', [(w0, z0), (X1, z0), (X1, z1), (w0, z1)], y); quad('timber_dark', (w0, y - .3, z1), (X1, y - .3, z1), (X1, y, z1), (w0, y, z1), (0, 0, 1)) if i < 3 else None
    plate('charcoal', [(X0, 14.0), (X1, 14.0), (X1, BZ), (X0, BZ)], BY - .40, False)
with obj('balconyfront', col='mesh'):
    q_ = [(x, BZ + .55 * (1 - ((x - 1) / 10.6) ** 2)) for x in np.linspace(X0, X1, 17)]
    for (xa, za), (xb, zb) in zip(q_, q_[1:]):
        n = np.array([-(zb - za), 0, xb - xa]); n = n / np.linalg.norm(n); open_ = xb < -8.2; quad(BG, (xa, BY - .40, za), (xb, BY - .40, zb), (xb, BY + (0 if open_ else .95), zb), (xa, BY + (0 if open_ else .95), za), tuple(n)); open_ or quad(BG, (xa, BY, za), (xb, BY, zb), (xb, BY + .95, zb), (xa, BY + .95, za), tuple(-n)); St.geo.add('carpet_red', [(xa, BY, BZ), (xb, BY, BZ), (xb, BY, zb), (xa, BY, za)], [(0, 1, 0)] * 4, [(xa, BZ), (xb, BZ), (xb, zb), (xa, za)], [[0, 1, 2], [0, 2, 3]]); St.geo.add('charcoal', [(xa, BY - .4, BZ), (xb, BY - .4, BZ), (xb, BY - .4, zb), (xa, BY - .4, za)], [(0, -1, 0)] * 4, [(xa, BZ), (xb, BZ), (xb, zb), (xa, za)], [[0, 1, 2], [0, 2, 3]])
        if open_: continue                                                       # here the stair arrives
        for y in (BY - .34, BY + .30, BY + .86): beam('gilt', (xa, y, za + .02), (xb, y, zb + .02), .05, .05, .006)
        beam('velvet_seat', (xa, BY + .99, za - .04), (xb, BY + .99, zb - .04), .18, .09, .03)
for r_, (z, y) in enumerate(((18.95, BY + .3), (17.15, BY + .6), (15.35, BY + .9))):
    for i in range(30): x = -8.0 + i * .57; abs(x - 1.0) > .55 and x < 10.9 and x > -7.7 and put('seat', x, y, z, 180 + 180, room='hall', col='none')
with obj('seatblock', col='box'): None
with obj('balconystairwall', col='mesh'): railing('brass', [(-8.28, 21.7), (-8.28, 21.9)], BY, .95, 'bars', .3) if False else None
with at(-8.93, FL(27.9), 27.95, 180): stair(1.25, 20, (BY - FL(27.9)) / 20, .315, 'timber_dark', nose='brass', rails=(-1,), rail='brass')
with obj('balcgate', col='none'): sign('balcon', X0 + .22, 2.6, 28.9, (1, 0, 0), 1.0)
# proscenium
with obj('proscenium', col='none'):
    for s, x in ((1, PR0), (-1, PR1)): [box('gilt', x - s * (.12 + .26 * k), 0 if k else 1.1, 36.84 - .05 * k, .22, PT_ + .26 * k - (0 if k else 1.1), .14 + .04 * (k % 2), .02) for k in range(3)]
    [box('gilt', XC, PT_ + .02 + .26 * k, 36.84 - .05 * k, PR1 - PR0 + .5 + .52 * k, .22, .14 + .04 * (k % 2), .02) for k in range(3)]; lathe('gilt', [(0, .24), (.18, .22), (.34, .12), (.46, .14), (.52, 0)], XC, PT_ + .52, 36.70, 30, 'z'); sign('l1', XC, PT_ + .5, 36.44, (0, 0, -1), .001)
hole_ = None
with obj('rideau', room='hall', col='none'):
    for a, b in ((PR0 - .2, PR0 + 1.35), (PR1 - 1.35, PR1 + .2)): curtain('velvet_red', (a, 37.34), (b, 37.34), 1.12, PT_ + .3, .26, .10, 4, 9)
    curtain('velvet_red', (PR0 - .2, 37.28), (PR1 + .2, 37.28), PT_ - .95, PT_ + .3, .24, .07, 7, 7); [cyl('gilt', x, PT_ - 1.04, 37.24, .02, .10, 6) for x in np.arange(PR0, PR1, .16)]
stage_set(XC, 37.55, 11.0, 7.6, 1.1, 0, 3.9, 10.9, mon=1, pa=6.05, rear=45.0, stick=10, truss=11.6, bright=1.9, legs=True)
with at(XC, FL(24.2) - .0, 24.2): foh_set(4.2, 2.1, .2, 'velvet')
zone('foh', -1.6, 3.6, -.1, 3.8, 22.7, 25.8, 'hall')
with obj('apron', room='stage', layer='Ground', col='mesh'): plate('blk_ply', [(PR0, 36.9), (PR1, 36.9), (PR1, 37.58), (PR0, 37.58)], 1.1); quad('blk_ply', (PR0, 0, 36.9), (PR1, 0, 36.9), (PR1, 1.1, 36.9), (PR0, 1.1, 36.9), (0, 0, -1)); [box('blk_paint', x, 0, 36.885, .05, 1.05, .03, .003) for x in np.arange(PR0 + .1, PR1, 1.22)]; box('alu', XC, 1.045, 36.895, PR1 - PR0, .055, .024, .004)
for i in range(12): put('barrier', XC - 5.5 + i, 0, 35.4, 0, room='hall')
with obj('hallsigns', col='none', shadow=False): sign('way', X1 - .22, 2.4, 33.6, (-1, 0, 0), .001); sign('ears', 1.0, SLT + 1.7, 14.006, (0, 0, 1), .6); sign('evac', 2.0, SLT + 1.65, 14.006, (0, 0, 1), .42); sign('pente', X0 + .10, 1.2, 30.6, (1, 0, 0), .42, 1)
for x in (-3.2, 5.2): put('exit', x, SLT + 2.75, 14.06, 180, room='hall', col='none')
put('extinguisher', -1.9, SLT, 14.25, 180, room='hall', col='none')
lk = (XC, 2.4, 41); q = random.Random(14)
for x, z in ((-4.2, 22.8), (-3.6, 25.6), (5.0, 23.2), (6.6, 25.0), (-5.4, 28.0), (3.6, 27.0), (0, 27.6), (7.8, 27.8), (8.6, 23.4), (-2.8, 20.6), (4.4, 20.4)): spot('tiers', x, FL(z), z, q.uniform(-10, 10), 'stand', '', lk)
for i in range(6): spot('tiers', -5.6 + i * 2.6, BY, BZ + .10, jit(8), 'lean', '', (1, 2.0, 41))
def pit_(): return [(x, z) for z in np.arange(30.2, 34.6, 1.05) for x in np.arange(-4.4, 6.6, 2.1)][:22]
for x, z in pit_(): spot('pit', x + q.uniform(-.3, .3), FL(z), z + q.uniform(-.2, .2), q.uniform(-8, 8), 'stand', '', lk)
zone('pit', X0, X1, -.2, 3.8, 29.6, 36.9, 'hall'); zone('tiers', X0, X1, -.2, 3.8, 14.0, 29.6, 'hall'); zone('tiers', X0, X1, BY - .1, 9, 14.0, BZ + .6, 'hall')
crowd((-4.6, 6.8, 32.6, 35.0, 0, True, 0), (-6.0, 8.0, 29.2, 32.6, FL(30.9), False, .3), (-6.0, 8.0, 26.2, 29.2, FL(27.7), False, .55), (-7.0, 9.4, 17.0, 22.6, FL(19.8), False, .75)); Plan.site.update(crowdDoor=[-3.2, SLT, 15.0], echo='hall')
for z in (23.3, 27.1, 30.9):
    for x in (-3.4, 5.4): put(relit('batten_x', 'hall_work', 4000), x, 8.15, z, 0, 1.3, room='hall', col='none')
    light('hall_work', 'point', XC, 6.6, z, 'hall_work', 13000, 4000, 16)
light('hall_work_s', 'spot', XC, 7.8, 27.1, 'hall_work', 21000, 4000, 18, (0, -1, .04), angle=150, inner=90, shadow=True)
for x in (-5.0, 1.0, 7.0): put(relit('batten_x', 'hall_work', 4000), x, BY - .41, 17.6, 0, room='hall', col='none'); put(relit('downlight_x', 'hall_house', 2500), x + 1.6, BY - .40, 19.6, 0, 1.2, room='hall', col='none'); light('under', 'point', x, BY - 1.0, 18.2, 'hall_house', 520, 2500, 6)
light('hall_work_b', 'point', 1, BY - .9, 17.6, 'hall_work', 3200, 4000, 10)
for s, x in ((1, X0), (-1, X1)):                                                 # brass shells on the pilasters
    for z in (18.9, 22.4, 25.9, 29.4, 32.9): put(relit('sconce_x', 'hall_house', 2400), x + s * .21, 3.1, z, -90 * s, 1.1, room='hall', col='none')
    for z in (20.6, 27.6, 33.0): light('sconces', 'point', x + s * .9, 3.4, z, 'hall_house', 900, 2400, 8)
light('house', 'point', XC, 7.0, 27.0, 'hall_house', 4200, 2500, 15, shadow=True); light('house', 'point', XC, 7.6, 34.6, 'hall_house', 2200, 2500, 10)
print('hall'); redraw()
# ================================================================ the stage house
St.room = 'wings'
with obj('housefloor', room='wings', layer='Ground', col='mesh'):
    plate('blk_ply', [(X0, 37.4), (-4.5, 37.4), (-4.5, Z1_), (X0, Z1_)], 1.1); plate('blk_ply', [(6.5, 37.4), (X1, 37.4), (X1, Z1_), (6.5, Z1_)], 1.1); plate('blk_ply', [(-4.5, 45.1), (6.5, 45.1), (6.5, Z1_), (-4.5, Z1_)], 1.1); plate('blk_ply', [(X1, 44.8), (12.4, 44.8), (12.4, 47.2), (X1, 47.2)], 1.1)
with obj('flygallery', room='wings', layer='Ground', col='mesh'):                # where Gaby has stood since 1983
    plate('grating', [(X0, 38.2), (-8.0, 38.2), (-8.0, 48.6), (X0, 48.6)], 5.6); plate('blk_metal', [(X0, 38.2), (-8.0, 38.2), (-8.0, 48.6), (X0, 48.6)], 5.52, False); railing('blk_metal', [(-8.05, 38.2), (-8.05, 48.6)], 5.6, 1.05, 'rails', 1.5); box('timber_dark', -8.12, 6.35, 43.4, .16, .14, 10.2, .02)
with obj('flyropes', room='wings', col='none'):
    q = random.Random(83)
    for i in range(24): z = 38.8 + i * .4; cyl('timber', -8.12, 6.22, z, .017, .36, 8); tube('jute' if 'jute' in MATS else 'hessian' if 'hessian' in MATS else 'timber', [(-8.12, 6.45, z), (-8.35, 8.4, z), (-8.4, 10.9, z)], .009, 5, .1); [tube('timber', [(-8.02, 6.40 - j * .02, z - .05), (-7.99, 6.05, z), (-8.02, 6.40, z + .05)], .009, 5, .05) for j in range(2)]
    for i in range(9): z = 38.6 + i * .72; tube('alu', [(-6.6, 9.3 + (i % 3) * .3, z), (8.6, 9.3 + (i % 3) * .3, z)], .024, 9); [tube('steel', [(x, 9.3 + (i % 3) * .3, z), (x, 10.95, z)], .004, 4) for x in (-5, -1, 3, 7)]
with at(-7.2, 1.1, 48.9, 180) if False else at(0, 0, 0): None
with obj('flyladder', room='wings', col='none'): [box('blk_metal', -7.85, 1.1, 48.4 + s * .22, .05, 5.4, .05, .003) for s in (-1, 1)]; [tube('blk_metal', [(-7.85, 1.4 + i * .28, 48.18), (-7.85, 1.4 + i * .28, 48.62)], .012, 7) for i in range(18)]
sign('gaby', -7.9, 2.7, 37.42, (0, 0, 1), .001) if False else sign('gaby', X0 + .006, 2.7, 47.6, (1, 0, 0), .5, -1); sign('silence', X1 - .006, 3.6, 43.0, (-1, 0, 0), .55); sign('silence', X0 + .006, 2.9, 42.0, (1, 0, 0), .5)
with obj('scenery', room='wings', col='none'):                                   # what is left of an operetta
    for i, (c, w, h) in enumerate((('ochre', 2.2, 3.6), ('p_teal', 1.8, 3.2), ('burgundy', 2.6, 3.9), ('p_cream', 1.6, 3.0))): beam(c, (X0 + 1.2 + i * .10, 1.1, 49.2 - i * .14), (X0 + 1.2 + i * .10, 1.1 + h, 49.42 - i * .10), w, .03, .002)
for x, z, ry, p in ((7.4, 40.8, 262, 'stand'), (10.6, 40.4, 255, 'lean'), (8.4, 44.0, 240, 'stand'), (-5.6, 41.0, 95, 'stand'), (-7.0, 43.0, 100, 'lean'), (-5.8, 45.0, 110, 'stand')): spot('wings', x, 1.1, z, ry, p, '', (XC, 2.8, 41))
zone('wings', X0, -4.5, .5, 11, 37.4, Z1_, 'hall'); zone('wings', 6.5, X1, .5, 11, 37.4, Z1_, 'hall')
with at(0, 1.1, 0): cases([('case_long', -9.0, 39.6, 90, 3), ('case_long', -9.0, 41.2, 90, 2), ('case_cube', -9.0, 42.8, 90, 2), ('case_tall', 11.0, 38.6, 90, 1), ('case_tall', 11.0, 39.4, 90, 1), ('case_cube', 11.05, 48.9, 90, 2)], 'wings'); things([('rack', 9.6, 38.2, 180), ('stepladder', 10.2, 49.2, 0)], 0, col='box', room='wings'); things([('towels', 9.6, 38.2, 0, 1.04), ('waterpack', 11.0, 38.6, 5, 1.3)], 0, room='wings')
for x in (-6.8, 8.8): light('wing', 'point', x, 3.4, 42, 'running', 130, 6000, 6, room='wings', colour=(.12, .25, 1)); light('wing_work', 'point', x, 5.4 if x > 0 else 4.9, 42, 'stage_work', 2600, 4200, 9, room='wings'); put('batten_stage_work', x, 6.2 if x > 0 else 5.4, 42, 90, room='wings', col='none')
print('stage house'); redraw()
# ================================================================ the wing next door
St.room = 'load'; view((13.7, 1.65, 31), (13.7, 2, 47), 17)
with at(13.7, 0, 38.0): ramp(2.55, 1.1, 4.4, 'blk_ply', rails=(1,), rail='p_yellow')
with obj('loadfloor', layer='Ground', col='mesh'): plate('conc_polish', [(12.4, 30.4), (15.0, 30.4), (15.0, 38.02), (12.4, 38.02)], 0); plate('blk_ply', [(12.4, 42.4), (15.0, 42.4), (15.0, Z1_), (12.4, Z1_)], 1.1)
for z in (33.4, 38.6, 43.8, 48.0): put(relit('batten_x', 'load', 3900), 13.7, 3.315, z, 90, 1.1, room='load', col='none')
for z in (34.0, 40.6, 46.6): light('load', 'point', 13.7, 2.9, z, 'load', 2300, 3900, 8.5, shadow=z == 40.6)
cases([('case_long', 12.76, 33.0, 90, 2), ('case_long', 12.76, 34.5, 90, 2), ('case_low', 12.76, 36.0, 90, 2)], 'load'); things([('hand_truck', 14.8, 34.0, 90), ('keg', 14.7, 35.6, 0), ('keg', 14.7, 36.05, 0)], 0, col='box', room='load')
with obj('loadsigns', col='none', shadow=False): sign('stage_r', 14.994, 1.9, 37.2, (-1, 0, 0), .5); sign('day', 14.994, 1.65, 32.4, (-1, 0, 0), .22); sign('silence', 14.994, 3.0, 44.6, (-1, 0, 0), .5); [sign('poster%d' % i, 12.406, 1.7, z, (1, 0, 0), .5, r) for i, z, r in ((1, 31.2, 1), (4, 31.8, -1))]
for x, z, y, ry, p in ((14.0, 31.2, 0, 0, 'stand'), (14.7, 33.2, 0, -90, 'lean'), (12.7, 37.4, 0, 90, 'lean'), (13.4, 49.0, 1.1, 200, 'stand'), (14.7, 44.0, 1.1, -90, 'lean')): spot('stairs', x, y, z, ry, p)
SR_ = 'marble'
def ustair(y0, y1, n, z0, z1, xa, xb, xe, mat, side, rail):
    """Two flights side by side: +x between z0 and the middle, a landing at xb..xe, then back."""
    k = n // 2; r = (y1 - y0) / n; m = (z0 + z1) / 2; run = (xb - xa) / k; ym = y0 + k * r
    with at(xa, y0, (z0 + m) / 2, 90): stair(m - z0 - .08, k, r, run, mat, side=side, nose='brass', rails=(-1,), rail=rail, closed=y0 < .1)
    with obj('landing', layer='Ground', col='mesh'): plate(mat, [(xb - .004, z0), (xe, z0), (xe, z1), (xb - .004, z1)], ym); plate('stucco', [(xb, z0), (xe, z0), (xe, z1), (xb, z1)], ym - .16, False); quad(side, (xb, ym - .16, z0), (xb, ym - .16, z1), (xb, ym, z1), (xb, ym, z0), (-1, 0, 0))
    with at(xb, ym, (m + z1) / 2, -90): stair(z1 - m - .08, k, r, run, mat, side=side, nose='brass', rails=(1,), rail=rail, closed=False)
WX = (15.95, 18.35, 19.6); WZ_ = (32.2, 35.6)
ustair(0, UP_, 18, *WZ_, *WX, SR_, CR, 'brass'); ustair(UP_, RF, 18, *WZ_, *WX, SR_, CR, 'brass')
with obj('stairfloors', room='corridor', layer='Ground', col='mesh'):
    plate('mosaic', [(15.2, 30.4), (19.6, 30.4), (19.6, 35.6), (15.2, 35.6)], 0); P1 = [(14.0, 30.4), (19.6, 30.4), (19.6, 32.2), (15.95, 32.2), (15.95, 35.6), (14.0, 35.6)]
    for a, b, c, d in ((14.0, 19.6, 30.4, 32.2), (14.0, 15.96, 32.2, 35.6)): plate('lino_red', [(a, c), (b, c), (b, d), (a, d)], UP_); a = max(a, 15.2); plate('ceil_white', [(a, c), (b, c), (b, d), (a, d)], UP_ - .30, False) if b > a else None
    quad(CR, (15.96, UP_ - .3, 32.2), (15.96, UP_ - .3, 35.6), (15.96, UP_, 35.6), (15.96, UP_, 32.2), (1, 0, 0)); quad(CR, (15.96, UP_ - .3, 32.2), (19.6, UP_ - .3, 32.2), (19.6, UP_, 32.2), (15.96, UP_, 32.2), (0, 0, 1))
    plate('lino_red', [(14.0, 33.9), (15.96, 33.9), (15.96, 35.6), (14.0, 35.6)], RF); plate('ceil_white', [(14.0, 33.9), (15.96, 33.9), (15.96, 35.6), (14.0, 35.6)], RF - .2, False); plate('lino_red', [(14.4, 35.55), (15.5, 35.55), (15.5, 35.99), (14.4, 35.99)], RF + .002)
with obj('stairrails', room='stairtop', col='mesh'): railing('brass', [(16.0, 32.16), (19.55, 32.16)], UP_, 1.0, 'bars', 1.6); railing('brass', [(14.05, 33.94), (15.92, 33.94)], RF, 1.0, 'bars', 1.6)
print('stairs'); redraw()
St.room = 'corridor'
lamp('globe', 17.4, 2.695, 31.2, 'corridor', 1100, 2700, 6, drop=.3, shadow=True); lamp('globe', 15.0, 9.095, 33.4, 'corridor', 1300, 2700, 7, drop=2.6); lamp('globe', 15.6, 2.995, 34.6, 'corridor', 600, 2700, 4, drop=.3) if False else None
with obj('corsigns', col='none', shadow=False): sign('wifi', 17.6, 1.65, 30.406, (0, 0, 1), .22); sign('evac', 19.594, 1.65, 31.4, (-1, 0, 0), .36); sign('cater', 17.5, 1.75, 35.594, (0, 0, -1), .3)
St.room = 'corridor_u'
for z in (32.6, 37.4, 42.2, 47.0): lamp('globe', 13.1, 6.295, z, 'corridor', 850, 2700, 5, drop=.5, shadow=z == 37.4)
[(box('brass', 12.43, UP_ + 1.15, z, .05, .98, .70, .004), sign('poster%d' % i, 12.458, UP_ + 1.64, z, (1, 0, 0), .60, 0, .002)) for i, z in ((0, 34.4), (3, 39.4), (5, 44.0))]; put('bench_wood', 12.65, UP_, 41.4, -90, room='corridor_u')
for x, y, z, ry, p in ((12.68, UP_, 41.0, 90, 'sit'), (12.68, UP_, 41.85, 90, 'sit'), (12.65, UP_, 36.4, 90, 'lean'), (13.1, UP_, 49.2, 180, 'stand'), (18.6, 0, 31.0, 250, 'stand')): spot('corridor', x, y, z, ry, p)
# green room, kitchen, laundry
St.room = 'resto'; view((15.7, 1.65, 36.2), (19, .8, 42), 16)
for x, z in ((17.3, 37.7), (17.3, 40.3)): dining(x, z, 0, 6, tw=2.4, table='foldtable', chair='chair_cafe', seed=int(z), ccol='none')
[spot('resto', x, 0, 42.1, 0, 'stand', 'breakfast lunch dinner snack hang meeting') for x in (15.9, 16.7, 17.5)]; things([('plates', 15.9, 42.72, 0), ('chafe_chicken', 16.6, 42.72, 0), ('bowls', 17.4, 42.72, 0)], 1.012, room='resto')
with on('resto', 'W', 39.0):
    with obj('coffeebar'): box('timber_dark', 0, 0, -.24, 2.2, .92, .44, .006); box('marble', 0, .92, -.25, 2.3, .04, .52, .008)
    things([('espresso', -.6, -.25, 0), ('mugs', 0, -.25, 0), ('mugs', .28, -.25, 90), ('urn', .75, -.25, 0)], .96); [spot('bar', x, 0, -.68, 0, 'stand' if i % 2 else 'lean', 'coffee beer water snack', (x, 1.2, 0)) for i, x in enumerate((-.85, -.3, .25, .8))]
zone('bar', 15.2, 16.05, -.1, 2.9, 37.8, 40.2, 'small'); sign('menu', 18.0 + .15, 1.75, 42.594, (0, 0, -1), .001) if False else sign('menu', 16.0, 1.8, 35.806, (0, 0, 1), .5); [sign('poster%d' % i, 15.206, 1.75, z, (1, 0, 0), .5, 0) for i, z in ((2, 41.2),)]
for z in (37.7, 40.3): lamp('globe', 17.3, 2.995, z, 'resto', 1100, 2650, 5.5, drop=.8, shadow=z < 39)
St.room = 'kitchen'
with on('kitchen', 'N', 16.9): kitchen_line(3.2, True, True, 20)
with on('kitchen', 'S', 16.7): put('kit_table', 0, 0, -.37, 0); things([('stockpot', -.45, -.38, 0), ('salad', .1, -.38, 0), ('wooden_cutting_board', .5, -.36, 6)], .91)
zone('kitchen', 15.2, 19.6, -.1, 2.9, 42.8, 46.2, 'small'); lamp('batten', 17.4, 2.995, 44.5, 'kitchen', 2000, 3800, 5.5, shadow=True)
St.room = 'laundry'
with on('laundry', 'N', 16.8): [put('washer', -1.1 + i * .7, 0, -.02, 0, col='box') for i in range(3)]; put('towels', 1.3, .0, -.4, 0, col='none'); sign('linge', -.4, 1.6, -.004, (0, 0, -1), .42, 1)
with on('laundry', 'W', 48.0): put('foldtable', 0, 0, -.4, 0, (.8, 1, .85)); [put('towels', -.4 + i * .4, .75, -.4, 0, col='none') for i in range(3)]
lamp('batten', 17.4, 2.995, 48.0, 'laundry', 1300, 3700, 5)
# four numbers
St.room = 'dressing'; view((14.5, UP_ + 1.65, 36.3), (19, UP_ + .9, 39.6), 16)
with on('dressing', 'N', 16.8): mirror_table(0, 4.4, 4)
with on('dressing', 'E', 37.9): sofa('sofa_03', 0, -.52, 0, 3, s=.86)
with on('dressing', 'S', 16.8): sofa('sofa_02', 0, -.44, 0, 2, s=.9)
put('coffee_table_round_01', 17.6, UP_, 37.7, 0, (.7, .85, .7), room='dressing')
with at(0, UP_, 0): coffee_mess(17.6, 37.7, .42, 111, 6, .25)
with on('dressing', 'W', 39.1): snack_table(0, 1.3, seed=53)
for x, z, ry, o in ((14.95, 38.8, -90, 'snack water beer coffee'), (14.95, 39.4, -90, 'water beer snack coffee'), (15.4, 37.0, 80, 'warmup stretch call_home'), (16.0, 37.6, 100, '')): spot('dressing', x, UP_, z, ry, 'stand', o)
for x in (15.6, 18.0): lamp('globe', x, 6.295, 37.8, 'dressing', 850, 2650, 5, drop=.5, shadow=x < 16)
St.room = 'dressing2'
with on('dressing2', 'N', 16.8): mirror_table(0, 2.6, 2, 'dressing2', kind='mirror_bulbs', lum=900, place='dressing2')
with on('dressing2', 'E', 41.6): sofa('sofa_02', 0, -.44, 0, 2, 'dressing2', .88)
with on('dressing2', 'S', 16.4): hooks(0, 9, 1.7, .2, [('shirt_grey', 1), ('towel_hung', 4), ('shirt_plain', 7)], 'timber_dark'); put('bench_wood', 0, 0, -.2, 0)
with on('dressing2', 'W', 42.7): put('fridge_small', 0, 0, -.3, 0)
[spot('dressing2', x, UP_, z, r, 'stand') for x, z, r in ((15.2, 41.6, 60), (17.4, 41.6, 300), (16.2, 41.9, 200))]; lamp('globe', 16.8, 6.295, 41.6, 'dressing2', 1000, 2650, 5, drop=.5, shadow=True)
St.room = 'office'
with on('office', 'N', 17.4): office_set(2.0, 21)
with on('office', 'S', 16.2): put('drawer_cabinet', 0, 0, -.3, 0);
[spot('office', x, UP_, z, r, 'stand') for x, z, r in ((15.4, 44.6, 80), (18.9, 44.4, 260))]; lamp('panel', 16.8, 6.295, 44.5, 'office', 1500, 3600, 5, shadow=True)
St.room = 'wc_back'
with on('wc_back', 'E', 46.55): put('wc', 0, 0, -.34, 0, col='box'); spot('wc_back', 0, 0, -.98, 0, 'stand', 'toilet')
with on('wc_back', 'N', 14.9): put('sink', 0, .86, 0, 0, (.8, 1, .75)); put('tap', 0, .86, -.06, 0, (.9, .9, .9), col='none', kind='tap', args=dict(sound='tap', seconds=6, what='tap')); spot('wc_back', 0, 0, -.6, 0, 'stand', 'wash_face')
lamp('panel', 15.2, 6.195, 46.55, 'wc_back', 750, 3600, 3.5)
St.room = 'shower'
with on('shower', 'E', 48.55): shower_set(-.0, 1.05, .95, 'curtain', 'velvet_red')
with on('shower', 'N', 17.6): shower_set(0, 1.05, .95, 'curtain', 'cloth_white')
with on('shower', 'S', 16.2): hooks(0, 8, 1.65, .22, [('towel_hung', 1), ('towel_hung_b', 4), ('towel_hung', 6)], 'timber_dark'); put('bench_wood', 0, 0, -.2, 0)
for x in (15.4, 18.0): lamp('panel', x, 6.195, 48.5, 'shower', 1000, 3600, 4.5)
finish_site()
V_ = [((XC, FL(26.4) + 1.65, 26.4), (XC, 3.4, 40)), ((XC, 2.75, 42.6), (XC, 4.4, 15)), ((9.4, 1.65, 34.0), (-8, 4.0, 20)), ((-4.6, BY + 2.2, 16.2), (4, 3.0, 38)), ((9.6, 1.65, 1.4), (-4.5, 1.7, 12.6)), ((-4.8, 1.65, 9.6), (11.4, 1.4, 4)), ((8.6, 2.75, 48.6), (-7, 5.4, 39)), ((-7.0, 2.75, 38.4), (6, 5.4, 48)), ((15.7, 1.65, 36.2), (19, .8, 41.8)), ((17.0, 1.65, 30.9), (15.6, 2.4, 35.4)), ((13.1, UP_ + 1.65, 31.6), (13.2, UP_ + 1.4, 48)), ((14.6, UP_ + 1.65, 36.4), (19, UP_ + .8, 39.4)), ((13.0, RF + 1.65, 48.6), (18.6, RF + 1.0, 38)), ((9.5, 1.7, -9.5), (-1, 5.0, 0)), ((24, 1.7, 20), (14, 3.8, 31)), ((13.7, 1.65, 31.0), (13.4, 2.2, 46)), ((-6.2, 1.65, 1.0), (-9.2, 1.2, 5.4))]
shots('marseille', V_)
looks(*[(s, m, *V_[i]) for s, m, i in (('work', 690, 0), ('doors', 1160, 0), ('doors', 1160, 1), ('doors', 1160, 2), ('work', 690, 3), ('doors', 1160, 4), ('work', 690, 5), ('work', 690, 6), ('work', 690, 7), ('work', 690, 8), ('work', 690, 9), ('work', 690, 10), ('doors', 1160, 11), ('work', 690, 12), ('doors', 1200, 12), ('work', 690, 13), ('doors', 1200, 13), ('work', 690, 14), ('work', 690, 15), ('work', 690, 16))])
