"""Felsenkeller, Leipzig: a ballroom of 1890 with galleries behind arches, a coffered ceiling and two chandeliers over the mosh pit; parquet under gaffer tape. (True: 27.5 x 32 m, 10.8 m high, stage 9 x 8 x 1 m, drapes in front of the galleries, roller gate 2.2 x 2.85 with a ramp, dining room for thirty with a stove.) The street-side steps, the annex plan and all ornament are ours."""
FY = .8; view((1, FY + 1.65, 18), (1, 5, 40), 18); X0, X1, Z0, Z1 = -12.7, 14.7, 16.0, 48.0; TOP_ = FY + 10.8; LX, RX = -7.5, 9.5; XC = 1.0; SW, SO, GL = 'saal', 'stuck', 'gilt'
mats(dict(saal=_t('painted_plaster_wall', 3, (.86, .62, .40), (0, .45)), stuck=_t('painted_plaster_wall', 3, (1.22, 1.13, .95), (0, .45)), decke=_t('painted_plaster_wall', 3, (.62, .66, .56), (0, .4)), sand=_t('concrete_wall_008', 2.4, (1.02, .86, .62), (0, .35)), parkett=_t('herringbone_parquet', 2, (.95, .80, .62), (.15, .95)), putz=_t('painted_plaster_wall', 3, (.95, .74, .46), (0, .4))))
room('foyer', -7.4, X1, 12.4, 15.7, FY, FY + 4.4, dict.fromkeys('WESN', SW), 'terrazzo', SO, 'wood_dark', ('p_ox', 1.4), .5, '', 'corridor', ev=.15)
room('wc_public', X0, -7.55, 12.4, 15.7, FY, FY + 3.0, 'tile_white', 'tile_floor', 'ceil_white', None, None, .62, 'wc_public', 'small', .3, 'p_cream')
room('hall', X0, X1, Z0, Z1, FY, TOP_, SW, 'parkett', None, None, None, .42, '', 'hall', ev=.05, top=True)
AY = FY + 2.85; GF = 'tile_floor'
room('load', 15.3, 17.5, 34.3, 44.0, 0, AY + .35, 'block_white', None, 'ceil_white', None, None, .55, 'stairs', 'corridor', ev=.15)
room('resto', 17.65, 24.7, 34.3, 41.0, FY, AY, dict(W='stucco', E='p_green', S='stucco', N='stucco'), 'planks', 'ceil_white', 'wood_dark', ('wood_dark', 1.1), .5, 'resto', 'small', ev=.3)
room('kitchen', 20.9, 24.7, 41.15, 44.0, FY, AY, 'tile_white', 'tile_red', 'ceil_white', None, None, .62, 'kitchen', 'small')
room('dressing2', 17.65, 20.75, 41.15, 44.0, FY, AY, dict(W='p_teal', E='stucco', S='stucco', N='stucco'), 'planks', 'ceil_white', 'wood_dark', None, .5, 'dressing2', 'small', .3)
room('corridor', 15.3, 24.7, 44.15, 45.55, FY, AY, 'stucco', GF, 'ceil_white', 'wood_dark', ('p_green', 1.2), .5, 'corridor', 'corridor', ev=.2)
room('corridor', 20.05, 21.25, 45.7, 50.35, FY, AY, 'stucco', GF, 'ceil_white', 'wood_dark', ('p_green', 1.2), .5, 'corridor', 'corridor', ev=.2, name='corridor_b')
room('dressing', 15.3, 19.9, 45.7, 51.7, FY, AY, dict(W='saal', E='stucco', S='stucco', N='p_ox'), 'parkett', SO, 'wood_dark', None, .5, 'dressing', 'small', .4, ev=.2)
room('shower', 21.4, 24.7, 45.7, 47.3, FY, AY - .2, 'tile_white', GF, 'ceil_white', None, None, .62, 'shower', 'small', .8); room('shower2', 21.4, 24.7, 47.45, 49.05, FY, AY - .2, 'tile_white', GF, 'ceil_white', None, None, .62, 'shower', 'small', .8)
room('office', 21.4, 24.7, 49.2, 51.7, FY, AY, 'stucco', 'lino_warm', 'ceil_white', 'wood_dark', None, .58, 'office', 'small', .3)
room('wc_back', 20.05, 21.25, 50.5, 51.7, FY, AY - .2, 'tile_green', GF, 'ceil_white', None, None, .45, 'wc_back', 'small', .8)
for x, s in ((LX + .3, 1), (LX - .3, -1), (RX + .3, 1), (RX - .3, -1)): panel(SW, 'x', x, Z0, Z1, FY, TOP_, s, 'hall', 'arcade')
PZ = 'putz'
outer(PZ, 'z', 12, -13, 15, -.15, 12.8, -1, 'front'); outer(PZ, 'x', -13, 12, 52, -.15, 12.8, -1, 'side'); outer(PZ, 'x', 15, 12, 34, -.15, 12.8, 1, 'side'); outer(PZ, 'x', 15, 34, 52, 4.9, 12.8, 1, 'side'); outer(PZ, 'z', 52, -13, 15, -.15, 12.8, 1, 'side')
outer(PZ, 'z', 34, 15, 25, -.15, 5.2, -1, 'annex'); outer(PZ, 'x', 25, 34, 52, -.15, 5.2, 1, 'annex'); outer(PZ, 'z', 52, 15, 25, -.15, 5.2, 1, 'annex')
# ---- arches: below to walk through, above the galleries
BAYS = [18 + 4 * i for i in range(8)]
for z in BAYS:
    for x in (LX, RX): hole('x', x, z, 3.0, FY, FY + 4.0, 'hole', SO, 1.5, step='parkett'); hole('x', x, z, 3.0, FY + 5.0, FY + 9.0, 'hole', SO, 1.35, step=SO)
door('public', 'z', 12.2, 1.0, 2.2, 2.9, FY, 'wood_dark', double=True, into=-1, maker=gleaf, en='Felsenkeller', fr='Felsenkeller', trim='wood_dark', room='outside')
for x in (-3.0, 1.0, 5.0): door('saal%d' % x, 'z', 15.85, x, 1.8, 2.6, FY, 'p_cream', double=True, into=1, style='flush', en='Ballroom', fr='Salle de bal', trim='wood_dark', start=x == 1.0, room='foyer')
door('wc', 'x', -7.475, 13.6, 1.0, 2.2, FY, 'wood_dark', into=-1, hinge=0, en='Toilets', fr='Toilettes', trim='wood_dark', room='foyer', extra=lambda s, w, h: sign('wc', s * w / 2, 1.7, .023, (0, 0, 1), .42))
door('stage', 'x', 15.0, 41.9, 2.2, 2.6, FY, 'wood_dark', double=True, into=1, style='fire', back='p_cream', en='Ballroom', fr='Salle', trim='wood_dark', room='load', start=1)
hole('z', 34.15, 16.4, 2.2, 0, 2.85, 'door', 'steel')
door('backstage', 'z', 34.15, 20.0, 1.0, 2.15, FY, 'p_green', into=1, hinge=1, style='flush', back='p_cream', en='Artists', fr='Artistes', trim='wood_dark', room='outside', extra=lambda s, w, h: sign('private', s * w / 2, 1.55, -.023, (0, 0, -1), .3))
door('dine', 'x', 17.575, 40.2, .95, 2.05, FY, 'p_cream', into=1, hinge=1, start=1, en='Dining room', fr='Salle à manger', room='load', trim='wood_dark', extra=lambda s, w, h: sign('cater', s * w / 2, 1.6, .023, (0, 0, 1), .28))
door('cor', 'z', 44.075, 16.4, 1.2, 2.1, FY, 'p_cream', into=1, start=1, en='Backstage', fr='Coulisses', room='load', trim='wood_dark', style='port')
door('kitchen', 'z', 41.075, 21.5, .86, 2.05, FY, 'p_cream', into=1, hinge=0, style='port', en='Kitchen', fr='Cuisine', room='resto', trim='wood_dark'); hole('z', 41.075, 23.35, 1.8, FY + 1.0, FY + 2.0, 'hole', 'wood_dark')
hole('z', 45.625, 20.65, 1.2, FY, FY + 2.4, 'hole', 'wood_dark', step=GF)
def E_(item, side=1, w_=.27): return lambda s, w, h: sign(item, s * w / 2, 1.62, .023 * side, (0, 0, side), w_)
door('dressing', 'z', 45.625, 18.6, .92, 2.1, FY, 'p_cream', into=1, hinge=0, lock='dressing', room='corridor', trim='wood_dark', extra=E_('dress1', -1)); door('dressing2', 'z', 44.075, 19.0, .88, 2.05, FY, 'p_cream', into=-1, hinge=0, lock='dressing2', room='corridor', trim='wood_dark', extra=E_('dress2', 1))
door('shower', 'x', 21.325, 46.3, .82, 2.05, FY, 'p_cream', into=1, hinge=0, lock='shower', room='corridor', trim='wood_dark', extra=E_('shower', 1)); door('shower2', 'x', 21.325, 48.1, .82, 2.05, FY, 'p_cream', into=1, hinge=0, lock='shower2', room='corridor', trim='wood_dark', extra=E_('shower', 1)); door('office', 'x', 21.325, 49.8, .86, 2.05, FY, 'p_cream', into=1, hinge=0, start=1, en='Production', fr='Production', room='corridor', trim='wood_dark', extra=E_('office', 1)); door('wc_back', 'z', 50.425, 20.65, .8, 2.05, FY, 'p_cream', into=1, hinge=0, lock='wc_back', room='corridor', trim='wood_dark', extra=lambda s, w, h: paper('p_both', s * w / 2, 1.65, -.023, (0, 0, -1), .15, 0))
# ---- windows
for x in (-10.0, -3.6, 5.6, 9.6, 13.0): window('z', 12.2, x, 1.5 if x < 12 else 1.1, FY + 1.1, FY + 3.6, 'p_cream', 2, 3, 'glass_frost' if x < -8 else 'glass', .6, sill='sand', reveal=SW, arch=.55)
for x in (-11.0, -7.0, -3.0, 1.0, 5.0, 9.0, 13.0): window('z', 12.0, x, 1.7, 6.6, 10.3, 'p_cream', 3, 5, fake=True, blind='curtain_red' if abs(x - 1) > 3 else 'L.windows.2700', sill='sand', reveal=PZ, arch=.85)
for z in BAYS[:7]: window('x', -12.85, z, 1.7, FY + 5.6, FY + 9.2, 'p_cream', 3, 5, 'L.sky.40', .45, sill='sand', reveal=SW, arch=.85)
for z in BAYS[:4]: window('x', 14.85, z, 1.7, FY + 5.6, FY + 9.2, 'p_cream', 3, 5, 'L.sky.40', .45, sill='sand', reveal=SW, arch=.85)
for x in (22.0, 23.7): window('z', 34.15, x, 1.2, FY + .95, FY + 2.5, 'p_cream', 2, 3, 'glass', .7, sill='sand', reveal='stucco', arch=.2)
for z in (36.4, 38.9, 50.4): window('x', 24.85, z, 1.2, FY + .95, FY + 2.5, 'p_cream', 2, 3, 'glass', .7, sill='sand', reveal='stucco', arch=.2)
window('z', 51.85, 17.6, 1.4, FY + .95, FY + 2.5, 'p_cream', 2, 3, 'glass_frost', .6, sill='sand', reveal='p_ox', arch=.2)
raise_walls(); trims(); windows(); print('walls'); redraw()
# ================================================================ outside: 1890 with a lot of rain on it
pitched_roof((-13, 15, 12, 52), 12.8, 17.6, 'tiles_dark', .4, 'z', PZ); flat_roof((15, 25, 34, 52), 5.0, 'sand', 'slate', .2, .25); St.room = 'outside'; AXES = (-11.0, -7.0, -3.0, 1.0, 5.0, 9.0, 13.0)
with obj('stairs_out', room='outside', layer='Ground'):
    for i in range(5): box('sand', 1.0, -.15, 12 - .16 - (4 - i) * .32 - .0, 5.0 + (4 - i) * .5, .15 + FY * (i + 1) / 5 - .0, .34, .012)
    box('sand', 1.0, -.15, 11.95, 5.0, FY + .148, .3, .01)
    for i in range(4): box('sand', 20.0, -.15, 34 - .14 - (3 - i) * .30, 1.9, .15 + FY * (i + 1) / 4, .32, .01)
railing('iron', [(20.9, 32.95), (20.9, 33.95)], .2, 1.35, 'rails', 1.0, col='none')
with obj('front', room='outside', col='none'):
    box('sand', 1, -.15, 11.93, 28.3, 1.0, .16, .012)
    for y in np.arange(1.05, 5.0, .48): [box('void', (a + b) / 2, y, 11.999, b - a, .035, .006, 0) for a, b in ((-13, -11.0), (-9.1, -4.5), (-2.7, -.25), (2.25, 4.7), (6.5, 8.7), (10.5, 12.3), (13.7, 15))]
    moulding('sand', [(0, 0), (.10, .02), (.16, .14), (.12, .24), (.20, .36), (0, .42)], [(-13, 12), (15, 12)], 5.35, False, -1); moulding('sand', [(0, -.6), (.10, -.5), (.14, -.2), (.42, -.05), (.58, 0), (.60, .2), (0, .26)], [(-13, 52), (-13, 12), (15, 12), (15, 34)], 12.7, False, -1)
    for x in np.arange(-12.8, 14.9, .6): box('sand', x, 12.3, 11.80, .2, .32, .34, .02)
    for x in AXES:
        [box('sand', x + s * 1.05, 6.35, 11.92, .30, 4.1, .16, .01) for s in (-1, 1)]; arch_over('sand', 'z', 11.86, -1, x - 1.2, x + 1.2, 9.9, 10.95, 11.35); box('sand', x, 11.35, 11.88, 2.6, .12, .26, .01); lathe('sand', [(0, .0), (.14, .02), (.2, .0)], x, 11.02, 11.86, 14, 'z'); box('sand', x, 10.35, 11.83, .28, .5, .16, .03)
        [cyl('sand', x + dx, 5.86, 11.86, .07, .46, 12, .02) for dx in (-.75, -.45, -.15, .15, .45, .75)]; box('sand', x, 6.30, 11.86, 2.1, .10, .24, .02)
    for x in (-13.0 + .35, -5.0, 7.0, 14.65): box('sand', x, 5.8, 11.92, .7, 6.5, .18, .012); put(dyed('capital', p_x='sand'), x, 11.75, 11.88, 0, room='outside', col='none')
    P = [(-5.4, 13.05), (7.4, 13.05), (1.0, 16.2)]; St.geo.add(PZ, [(x, y, 11.88) for x, y in P], [(0, 0, -1)] * 3, P, [[0, 1, 2]]); [beam('sand', (a[0], a[1], 11.8), (b[0], b[1], 11.8), .44, .30, .02) for a, b in ((P[0], P[2]), (P[2], P[1]), (P[0], P[1]))]; lathe('sand', [(.62, -.05), (.85, -.05), (.85, .06), (.62, .06)], 1.0, 14.1, 11.84, 30, 'z', 30); lathe('void', [(0, 0), (.64, 0)], 1.0, 14.1, 11.86, 30, 'z'); [quad(PZ, (x, 13.0, 11.88), (x, 13.0, 14), (1.0, 16.2, 14), (1.0, 16.2, 11.88), (-1 if x < 0 else 1, 1, 0)) for x in (-5.4, 7.4)]
    box('iron', 1.0, FY + 3.35, 11.2, 4.2, .08, 1.7, .01); [tube('iron', [(1 + s * 1.9, FY + 3.4, 10.5), (1 + s * 1.9, FY + 4.4, 11.95)], .018, 8) for s in (-1, 1)]; [quad('glass_dirty', (-1, FY + 3.44, 10.4), (3, FY + 3.44, 10.4), (3, FY + 3.5, 11.9), (-1, FY + 3.5, 11.9), (0, s, 0)) for s in (-1, 1)]
    [tube('zinc', [(x, 12.4, 11.86), (x, 0, 11.86)], .06, 12) for x in (-12.1, 14.1)]; box('p_green', 16.4, 2.95, 33.8, 2.6, .10, .4, .006)
with obj('gate', room='outside', col='none'): box('galva', 16.4, 2.60, 34.12, 2.3, .34, .34, .02); [box('galva', 16.4, 2.32 + i * .09, 34.15, 2.16, .085, .02, .006) for i in range(4)]; [box('galva', 16.4 + s * 1.10, 0, 34.1, .07, 2.7, .10, .004) for s in (-1, 1)]; sign('gate', 17.85, 1.65, 33.994, (0, 0, -1), .4, 1)
with obj('name', room='sign', col='none'):
    with at(1.0, 5.86 - 1.02, 11.86): pass
    with at(1.0, FY + 3.55, 10.36): letters('Felsenkeller', 'abril', .72, 'L.sign.2600', .07, 'brass')
sign('year', 1.0, 13.35 - .25, 11.86, (0, 0, -1), 1.0, 0, .03)
light('canopy', 'spot', 1, FY + 3.3, 11.2, 'court', 3200, 2700, 7, (0, -1, 0), angle=130, inner=50); light('name', 'point', 1, FY + 3.9, 9.6, 'sign', 1800, 2600, 8, room='sign')
for x in (-9.0, 11.0): light('uplight', 'spot', x, .3, 10.4, 'court', 5200, 2400, 14, (0, .93, .32), angle=80, inner=30); 
for x in (-1.6, 3.6):
    with at(x, FY + 2.3, 11.98): walllamp('sconce', 0, 0, 'court', 900, 2400, 6, out=.4)
with at(16.4, 3.25, 34.0): walllamp('bulkhead', 0, 0, 'court', 4000, 3600, 10, out=.6)
with at(20.0, FY + 2.45, 34.0): walllamp('bulkhead', 0, 0, 'court', 1500, 2700, 6, out=.5)
print('outside'); redraw()
# ================================================================ foyer
view((13, FY + 1.65, 14), (-6, FY + 1.4, 14), 17); St.room = 'foyer'; r_ = R_('foyer')
with obj('foyerstuck', col='none'): moulding(SO, [(0, -.30), (.05, -.28), (.08, -.14), (.24, -.05), (.26, 0)], [(r_.x0, r_.z0), (r_.x1, r_.z0), (r_.x1, r_.z1), (r_.x0, r_.z1)], r_.y1, True, 1); moulding('wood_dark', [(0, 0), (.04, .01), (.04, .07), (0, .09)], [(r_.x0, r_.z0), (r_.x1, r_.z0), (r_.x1, r_.z1), (r_.x0, r_.z1)], FY + 1.4, True, 1)
with on('foyer', 'N', 11.0):
    with obj('cloak'): box('wood_dark', 0, 0, -1.55, 5.2, 1.0, .5, .006); box('wood_counter', 0, 1.0, -1.57, 5.4, .05, .64, .01)
    for i in range(3): put('number_rail', -1.75 + i * 1.75, 0, -.42, 0, .95, col='box'); [put(k, -2.3 + i * 1.75 + j * .22, 1.46, -.46, 90 + jit(5), (.9, 1.1, 1.5), col='none') for j, k in enumerate(('shirt_grey', 'shirt_plain', 'tee3', 'shirt_grey', 'shirt_plain'))]
sign('cloak', 11.0, FY + 2.75, 15.695, (0, 0, -1), 1.3)
with on('foyer', 'S', -1.6): box_set('box', 1.7, 'table_long', z=-.95)
sign('box', -1.6, FY + 2.75, 12.404, (0, 0, 1), 1.0); zone('box', -2.9, -.4, FY - .1, FY + 2.7, 12.4, 14.2, 'small')
with obj('foyerwall', col='none', shadow=False): sign('hall', 1.0, FY + 2.95, 15.695, (0, 0, -1), .9); [sign('poster%d' % i, x, FY + 1.95, 15.695, (0, 0, -1), .55, r) for i, x, r in ((0, -5.4, 0), (1, -6.2, 1), (3, -1.0, 0), (4, 3.0, 0))]; sign('floor', 7.2, FY + 1.9, 15.695, (0, 0, -1), .45, -1); sign('left', -6.6, FY + 2.75, 15.695, (0, 0, -1), .5); sign('right', 7.2, FY + 2.75, 15.695, (0, 0, -1), .55); sign('evac', 3.3, FY + 1.85, 12.404, (0, 0, 1), .45)
things([('potted_plant_01', 3.2, 12.9, 0, 0, 1.1), ('potted_plant_01', -5.4, 12.9, 60, 0, 1.0)], FY, col='box', room='foyer'); put('painted_wooden_bench', -6.7, FY, 14.9, -90, room='foyer')
for x, sh in ((-4.0, 0), (1.0, 1), (6.4, 0), (11.6, 0)): lamp('globe', x, r_.y1, 14.05, 'foyer', 1700, 2600, 7.5, drop=1.15, shadow=bool(sh), s=1.35)
guards(1.0, 12.0, -1, 2.6); [s.update(p=[s['p'][0], round(FY - .0, 3) if s['p'][2] > 12 else 0, s['p'][2] if s['p'][2] > 12 else 10.0]) for s in St.extra['spots'] if s['place'] == 'door']; zone('door', -1.5, 3.5, -.2, 3.4, 9.2, 13.6, 'corridor'); put('exit', 1.0, FY + 3.15, 12.46, 180, room='foyer', col='none')
St.room = 'wc_public'
with on('wc_public', 'W', 14.05): [stall((i - 1) * 1.0, 1.0, 1.5, 'wood_dark', 2.05, 'wc_public', True, False, 6, 90 + i, i == 2) for i in range(3)]
with on('wc_public', 'N', -9.4): urinals(0, 3, .72)
with on('wc_public', 'S', -9.0): basins(-.2, 2, .75)
lamp('globe', -9.6, FY + 2.995, 14.0, 'wc', 1500, 3000, 6, drop=.9)
print('foyer'); redraw()
# ================================================================ the ballroom
view((1, FY + 1.65, 17.5), (1, 5.5, 40), 18); St.room = 'hall'; NX0, NX1 = LX + .3, RX - .3
with obj('decke', layer='Ground', col='none'):
    plate('decke', [(X0, Z0), (X1, Z0), (X1, Z1), (X0, Z1)], TOP_, False)
with obj('stuck', col='none'):
    CORN = [(0, -1.05), (.07, -1.03), (.09, -.80), (.16, -.74), (.18, -.52), (.30, -.42), (.34, -.30), (.62, -.16), (.68, 0)]; loop = [(NX0, Z0), (NX1, Z0), (NX1, Z1), (NX0, Z1)]; moulding(SO, CORN, loop, TOP_, True, 1); moulding(GL, [(.175, -.60), (.195, -.60), (.195, -.54), (.18, -.54)], loop, TOP_, True, 1)
    for z in np.arange(Z0 + .4, Z1 - .2, .52): [box(SO, x, TOP_ - .50, z, .16, .22, .22, .02) for x in (NX0 + .20, NX1 - .20)]
    for i in range(1, 8): box(SO, XC, TOP_ - .34, Z0 + 4 * i, NX1 - NX0, .34, .46, .03); [box(GL, XC, TOP_ - .20, Z0 + 4 * i + s * .235, NX1 - NX0, .035, .012, .003) for s in (-1, 1)]
    for x in (-3.1, XC, 5.1): box(SO, x, TOP_ - .30, 32, .40, .30, 32, .03)
    for i in range(8):
        for x in (-5.05, -1.05, 3.05, 7.05): w = 1.55; moulding(SO, [(0, 0), (.02, -.10), (.12, -.12), (.18, 0)], [(x - w, Z0 + 4 * i + .45), (x + w, Z0 + 4 * i + .45), (x + w, Z0 + 4 * i + 3.55), (x - w, Z0 + 4 * i + 3.55)], TOP_, True, 1)
for i in range(8):
    for x in (-5.05, -1.05, 3.05, 7.05): (abs(x - 1) < 2.2 and i in (2, 4)) or put(dyed('rosette', p_x='stuck' if (i + int(x)) % 2 else 'gilt'), x, TOP_, Z0 + 4 * i + 2, 0, 1.7, room='hall', col='none', shadow=False)
CHZ = (26.0, 34.0)
for z in CHZ:
    with obj('rose', col='none'): lathe(SO, [(0, -.42), (.12, -.42), (.2, -.36), (.5, -.44), (.62, -.36), (1.1, -.42), (1.25, -.34), (1.7, -.40), (1.9, -.30), (1.9, 0)], XC, TOP_, z, 48, sharp=30); lathe(GL, [(.62, -.37), (.68, -.40), (.74, -.37)], XC, TOP_, z, 48); [ball_(SO, XC + 1.45 * math.cos(a), TOP_ - .40, z + 1.45 * math.sin(a), .16, .06, .10, 8, 6, ry=-math.degrees(a)) for a in np.arange(0, 6.2, .3927)]
    put(relit('chandelier', 'hall_house', 2300), XC, TOP_ - .40, z, 0, 1.15, room='hall', col='none', shadow=False); light('chandelier', 'point', XC, FY + 5.4, z, 'hall_house', 17000, 2350, 20, shadow=z < 30); light('chandelier_up', 'point', XC, FY + 8.6, z, 'hall_house', 5200, 2350, 11)
PIL, CAP = 'stuck', dyed('capital', p_x='gilt')
with obj('pilaster', layer='Prop', col='mesh'):
    for z in [Z0 + 4 * i for i in range(0, 9)]:
        for x, s in ((NX0, 1), (NX1, -1)):
            zz = min(max(z, Z0 + .36), Z1 - .36); box(PIL, x + s * .06, FY, zz, .12, 9.0, .66, .01); box(PIL, x + s * .09, FY, zz, .18, .55, .78, .012); box(PIL, x + s * .08, FY + .55, zz, .16, .10, .74, .02); box(SW, x + s * .122, FY + 1.0, zz, .006, 3.4, .38, 0); box(SW, x + s * .122, FY + 5.3, zz, .006, 3.2, .38, 0)
for z in [Z0 + 4 * i for i in range(0, 9)]:
    for x, ry in ((NX0, -90), (NX1, 90)): put(CAP, x, FY + 9.0, min(max(z, Z0 + .36), Z1 - .36), ry, room='hall', col='none')
with obj('archstuck', col='none'):
    for z in BAYS:
        for x, s in ((NX0, 1), (NX1, -1)):
            for ys, yc, w in ((FY + 2.5, FY + 4.0, 1.5), (FY + 7.65, FY + 9.0, 1.5)): q = curve(z - w - .1, z + w + .1, ys, yc + .1, 16); tube(SO, [(x + s * .02, y, u) for u, y in q], .075, 8, 0); box(SO, x + s * .06, yc - .05, z, .16, .42, .26, .03); [box(SO, x + s * .05, ys - .1, z + k * (w + .08), .12, .12, .30, .01) for k in (-1, 1)]
            box(SO, x + s * .07, FY + 4.52, z, .16, .40, 3.3, .015); box(GL, x + s * .155, FY + 4.62, z, .006, .05, 3.0, 0); box(SO, x + s * .05, FY + 5.92, z, .30, .10, 3.06, .02); [lathe(SO, [(.05, 0), (.06, .06), (.035, .14), (.085, .36), (.04, .60), (.06, .72), (.05, .80)], x - s * .05, FY + 5.05, z - 1.32 + k * .33, 12) for k in range(9)]
with obj('galleryfloor', layer='Ground', col='none'):
    for a, b in ((X0, LX - .3), (RX + .3, X1)): plate('planks', [(a, Z0), (b, Z0), (b, Z1), (a, Z1)], FY + 5.0); plate(SO, [(a, Z0), (b, Z0), (b, Z1), (a, Z1)], FY + 4.62, False)
with obj('wainscot', col='none'): [box('wood_dark', x, FY, Z0 + .02, w, 1.35, .04, .005) for x, w in ((-5.5, 3.2), (-1.0, 1.9), (3.0, 1.9), (7.5, 3.2))]; moulding(SO, [(0, 0), (.05, .02), (.05, .08), (0, .1)], [(NX0, Z0), (NX1, Z0)], FY + 5.0, False, 1)
print('stucco'); redraw()
# drapes: the galleries are closed for a show of this size
OPENL, OPENR = (18, 22, 26, 30), (18, 22)
with obj('molton', col='none'):
    for z in BAYS:
        for x, op in ((LX, OPENL), (RX, OPENR)):
            if z not in op and not (x == RX and z == 42): curtain('velvet', (x, z - 1.48), (x, z + 1.48), FY + .02, FY + 3.9, .2, .055, z, 7)
            if z > 20: curtain('curtain_red', (x - (.18 if x < 0 else -.18), z - 1.48), (x - (.18 if x < 0 else -.18), z + 1.48), FY + 5.05, FY + 8.9, .22, .06, z + 1, 7)
            else: [curtain('curtain_red', (x - (.18 if x < 0 else -.18), z + s * 1.48), (x - (.18 if x < 0 else -.18), z + s * .85), FY + 5.05, FY + 8.6, .16, .06, z + 1, 7) for s in (-1, 1)]
with obj('moltonwall'): [box('void', x + (-.12 if x < 0 else .12), FY, z, .03, 2.4, 3.0, 0) for z in BAYS for x, op in ((LX, OPENL), (RX, OPENR)) if z not in op and not (x == RX and z == 42)]
with obj('aisleends'): [box('blk_ply', (a + b) / 2, FY, z, b - a, 4.6, .06, .004) for a, b, z in ((X0, LX - .3, 32.6), (RX + .3, X1, 24.4), (RX + .3, X1, 39.6))]
stage_set(XC, 40.0, 9.0, 8.0, 1.0, FY, 4.1, TOP_ - .35, mon=-1, pa=5.9, rear=47.2, stick=5, truss=11.4, bright=2.4, legw=1.8, hoists=(-.42, 0, .42))
with obj('blackbox', room='hall', col='none'):                                  # black cloth between the stucco and the band
    for a, b in (((NX0 + .1, 40.05), (-3.7, 40.05)), ((5.7, 40.05), (NX1 - .1, 40.05))): curtain('velvet', a, b, FY + .02, FY + 6.0, .2, .055, 5, 7); tube('alu', [(a[0], FY + 6.03, a[1]), (b[0], FY + 6.03, b[1])], .025, 10); [tube('alu', [(p[0], FY, p[1] + .1), (p[0], FY + 6.03, p[1] + .1)], .025, 10) for p in (a, b)]
with obj('blackfeet', room='hall'): [box('void', x, FY, 40.12, 3.0, 2.4, .03, 0) for x in (-5.5, 7.6)]
with obj('wingdeck', room='wings', layer='Ground'):
    plate('blk_ply', [(-5.6, 40.3), (-3.5, 40.3), (-3.5, 46.4), (-5.6, 46.4)], FY + 1); [quad('blk_ply', *p, n) for p, n in ((((-5.6, FY, 40.3), (-5.6, FY, 46.4), (-5.6, FY + 1, 46.4), (-5.6, FY + 1, 40.3)), (-1, 0, 0)), (((-5.6, FY, 46.4), (-3.5, FY, 46.4), (-3.5, FY + 1, 46.4), (-5.6, FY + 1, 46.4)), (0, 0, 1)), (((-5.6, FY, 40.3), (-3.5, FY, 40.3), (-3.5, FY + 1, 40.3), (-5.6, FY + 1, 40.3)), (0, 0, -1)))]
    plate('blk_ply', [(5.5, 41.0), (6.7, 41.0), (6.7, 46.4), (5.5, 46.4)], FY + 1); quad('blk_ply', (5.5, FY, 41), (6.7, FY, 41), (6.7, FY + 1, 41), (5.5, FY + 1, 41), (0, 0, -1)); quad('blk_ply', (5.5, FY, 46.4), (6.7, FY, 46.4), (6.7, FY + 1, 46.4), (5.5, FY + 1, 46.4), (0, 0, 1)); quad('blk_ply', (6.7, FY, 41), (6.7, FY, 46.4), (6.7, FY + 1, 46.4), (6.7, FY + 1, 41), (1, 0, 0))
    with at(9.15, FY, 42.0, -90): ramp(1.9, 1.0, 2.45, 'blk_ply', rails=(1,))
railing('blk_metal', [(-5.55, 40.35), (-5.55, 46.35)], FY + 1, 1.0, 'rails', 1.5); railing('blk_metal', [(6.65, 43.1), (6.65, 46.35)], FY + 1, 1.0, 'rails', 1.5)
for i in range(13): put('barrier', XC - 6 + i, FY, 38.5, 0, room='hall')
with obj('plates', room='hall', col='none', shadow=False): [box('blk_ply', x, FY, z, 1.24, .012, 2.44, .002, ry=a) for x, z, a in ((11.0, 41.0, 90), (13.4, 41.1, 90), (11.0, 42.3, 90), (13.4, 42.4, 90), (4.2, 36.6, 3), (-3.4, 20.2, 88))]; q = random.Random(5); [line_on_floor(m, [(x, z), (x + dx, z + dz)], .05, FY + .003) for m, x, z, dx, dz in (('tape_b', -2, 27, 5.0, .3), ('tape_b', 1, 30.5, 0, 6), ('tape_y', 5.6, 33, 2.4, 0), ('tape_b', -5, 22.6, 3.4, .1), ('tape_y', -6, 38.0, 14, 0))]
stains([(-6.5, 8.6, 17, 38)], 50, 6, FY + .0015, (.12, .6)); mess([(-6.5, 8.6, 18, 38)], 26, y=FY)
with at(XC, FY, 24.4): foh_set(3.8, 2.2, .3, 'velvet')
with on('hall', 'W', 24.0):
    bar_set(7.4, 'wood_dark', 'wood_counter', back='shelves', pend='globe', pendy=2.25, taps=4, workers=3, n=11, k=2500, seed=21, foot='brass', panel='frames', h=1.1, lum=1100); sign('drinks', 2.9, 2.6, -.004, (0, 0, -1), .7)
    with obj('barmirror', col='none'): box('mirror', -.6, 2.15, -.02, 5.2, 1.2, .02, .002); moulding(GL, [(0, 0), (.05, .02), (.05, .08), (0, .1)], [(-3.3, -.02), (2.1, -.02)], 3.36, False, -1); moulding(GL, [(0, 0), (.05, .02), (.05, .08), (0, .1)], [(-3.3, -.02), (2.1, -.02)], 2.08, False, -1)
zone('hallbar', X0, LX, FY - .1, FY + 3, 19.5, 28.5, 'hall')
with on('hall', 'E', 20.2): merch_set(4.4, lampy=2.7)
for x in (-6.1, -4.9, 6.9, 8.1): spot('tiers', x, FY, Z0 + .5, 0, 'sit', '', (1, 3, 41))
for x in (-5.5, 7.5): put('painted_wooden_bench', x, FY, Z0 + .42, 180, (1.4, 1, 1), room='hall')
lk = (XC, FY + 2.2, 42); q = random.Random(2)
for x, z in ((-5.4, 19.8), (-3.4, 20.8), (-.8, 20.2), (3.0, 20.0), (5.0, 21.0), (7.2, 20.4), (-5.6, 25.0), (-3.2, 24.6), (5.2, 24.8), (7.4, 25.4), (-1.0, 27.4), (3.4, 27.6)): spot('tiers', x, FY, z, q.uniform(-10, 10), 'stand', '', lk)
pit_spots(-5.4, 7.4, 29.6, 37.4, 20, FY, lk); zone('pit', NX0, NX1, FY - .2, 6, 28.6, 40, 'hall'); zone('tiers', NX0, NX1, FY - .2, 6, Z0, 28.6, 'hall')
crowd((-5.2, 7.2, 32.6, 38.0, FY, True, 0), (-6.2, 8.2, 26.8, 32.6, FY, False, .3), (-6.2, -1.6, 20.0, 26.8, FY, False, .6), (3.6, 8.2, 20.0, 26.8, FY, False, .65)); Plan.site.update(crowdDoor=[1.0, FY, 16.8], echo='church')
for z in (20, 28, 36):
    for x in (-4.6, 6.6): put('flood', x, TOP_ - .45, z, 0, 1.5, room='hall', col='none', rx=90)
    light('hall_work', 'point', XC, FY + 7.6, z, 'hall_work', 17000, 4000, 20)
light('hall_work_s', 'spot', XC, TOP_ - .8, 29, 'hall_work', 30000, 4000, 24, (0, -1, .02), angle=150, inner=90, shadow=True); light('hall_work_l', 'point', -10.2, FY + 3.4, 24, 'hall_work', 5000, 4000, 10); light('hall_work_r', 'point', 12.2, FY + 3.4, 20, 'hall_work', 4000, 4000, 9); light('aisle_work', 'point', 12.2, FY + 3.4, 42, 'corridor', 2200, 3800, 9, room='wings')
for z in (20, 24, 28, 32, 36):
    for x, ry in ((NX0 + .125, -90), (NX1 - .125, 90)):
        with at(x, FY + 2.75, z, ry): walllamp('sconce', 0, 0, 'hall_house', 480, 2300, 5.5, out=.4)
put('exit', 1.0, FY + 2.85, Z0 + .07, 180, room='hall', col='none'); [put('extinguisher', x, FY, Z0 + .28, 180, room='hall', col='none') for x in (-.4, 2.4)]
sign('lust', 5.0, FY + 1.8, Z0 + .045, (0, 0, 1), .001) if False else None; sign('way', X1 - .005, FY + 2.6, 23.2, (-1, 0, 0), .5)
for x, y, z, ry, p in ((-4.9, FY + 1, 44.4, 100, 'stand'), (-5.1, FY + 1, 45.6, 110, 'lean'), (6.1, FY + 1, 44.0, 260, 'stand'), (6.2, FY + 1, 45.6, 250, 'lean'), (12.4, FY, 43.6, 250, 'stand'), (11.2, FY, 45.0, 230, 'lean')): spot('wings', x, y, z, ry, p, '', (XC, FY + 2.6, 43))
zone('wings', -7.2, -3.5, FY - .1, 6, 40.1, 48, 'hall'); zone('wings', 5.5, X1, FY - .1, 6, 39.7, 48, 'hall')
with at(0, FY, 0): cases([('case_long', 13.9, 44.6, 90, 3), ('case_long', 13.9, 46.0, 90, 2), ('case_cube', 13.1, 47.4, 0, 2), ('case_tall', 12.2, 47.5, 0, 1), ('case_red', 11.2, 47.4, 0, 1), ('case_long', 8.4, 47.3, 0, 2)], 'wings'); things([('hand_truck', 10.3, 47.4, 0), ('stepladder', 14.2, 40.3, 90)], 0, col='box', room='wings')
with at(0, FY + 1, 0): things([('rack', -5.2, 41.0, -90), ('towels', -5.2, 41.0, 0, 1.04), ('waterpack', 6.3, 41.5, 90)], 0, room='wings')
for x in (-5.2, 8.0): light('wing', 'point', x, FY + 3.4, 43.6, 'running', 120, 6000, 5.5, room='wings', colour=(.12, .25, 1)); light('wing_work', 'point', x, FY + 5.0, 43.4, 'stage_work', 2400, 4300, 9, room='wings')
print('ballroom'); redraw()
# ================================================================ the annex: gate, ramp, dining room with a stove
view((18.2, FY + 1.65, 35), (24, FY + .9, 40.6), 17); St.room = 'load'
with at(16.4, 0, 35.4): ramp(2.2, FY, 4.2, 'conc_polish', rails=(-1,), rail='p_green', side='block_white')
with obj('loadfloor', layer='Ground'): plate('conc_polish', [(15.3, 34.3), (17.5, 34.3), (17.5, 35.4), (15.3, 35.4)], 0); plate('conc_polish', [(15.3, 39.6), (17.5, 39.6), (17.5, 44.0), (15.3, 44.0)], FY); plate('parkett', [(14.65, 40.8), (15.35, 40.8), (15.35, 43.0), (14.65, 43.0)], FY + .001)
for z in (36, 41.8): put(relit('batten_x', 'load', 3800), 16.4, AY + .34, z, 90, room='load', col='none')
light('load', 'point', 16.4, AY - .1, 39.4, 'load', 2800, 3800, 8.5, shadow=True)
with obj('loadwall', col='none', shadow=False): sign('floor', 15.304, FY + 1.7, 39.9, (1, 0, 0), .42, 1); sign('stage_l', 15.304, FY + 1.75, 43.4, (1, 0, 0), .001); [sign('poster%d' % i, 17.496, FY + 1.55, 36 + i * .62, (-1, 0, 0), .48, jit(2)) for i in range(4)]; stick_wall((15.302, 34.6), (15.302, 40.4), 1.3, 2.7, 40, -1, seed=25, scr=6, clump=5)
for x, y, z, ry, p in ((16.2, 0, 34.9, 0, 'stand'), (15.7, FY, 40.3, 90, 'lean'), (17.1, FY, 42.4, -90, 'lean'), (16.4, FY, 43.4, 180, 'stand'), (17.1, FY, 43.5, -90, 'lean')): spot('stairs', x, y, z, ry, p)
St.room = 'resto'; q = random.Random(12)
for i, x in enumerate((19.6, 22.0)):
    dining(x, 36.9, 90, 8, 'table_long', chairs=['chair_cafe', 'chair_cafe2', 'chair_cafe3'], seed=i, s=1) if False else None
def longtable(x, z, L_, n, ry=0, place='resto', ch=('chair_cafe', 'chair_cafe2', 'chair_cafe3'), mat='wood_counter', y=FY, seed=1, room_='resto'):
    """A table as long as needed with n seats on each side."""
    q = random.Random(seed)
    with at(x, y, z, ry):
        with obj('longtable', room=room_): box(mat, 0, .71, 0, L_, .05, .85, .008); [box('wood_dark', sx * (L_ / 2 - .3), 0, sz * .30, .08, .71, .08, .005) for sx in (-1, 1) for sz in (-1, 1)]; box('wood_dark', 0, .60, 0, L_ - .6, .10, .06, .004)
        for s in (-1, 1):
            for i in range(n): u = (i - (n - 1) / 2) * (L_ - .3) / n; put(q.choice(ch), u, 0, s * .66, (180 if s < 0 else 0) + q.uniform(-10, 10), room=room_); spot(place, u, 0, s * .64, 0 if s < 0 else 180, 'sit')
        for i in range(int(L_ * 4)): put(q.choice(['plate', 'plate_used', 'pint', 'mug', 'pet', 'bowls', 'jug_01', 'beer', 'salad']), -L_ / 2 + .2 + i * (L_ - .4) / (L_ * 4), .76, q.uniform(-.28, .28), q.uniform(0, 360), col='none', room=room_)
longtable(19.7, 37.0, 3.3, 4, 90, seed=3); longtable(22.3, 37.0, 3.3, 4, 90, seed=4)
with on('resto', 'E', 40.2): put('kachelofen', 0, 0, 0, 0, col='box'); sign('stove', -.75, 1.6, -.004, (0, 0, -1), .26, -2)
light('ofen', 'point', 23.6, FY + .55, 40.0, 'resto', 60, 2000, 2.5)
with on('resto', 'N', 23.35): 
    with obj('hatchtop'): box('wood_counter', 0, .97, -.14, 2.0, .035, .5, .004)
    things([('chafe_chicken', -.6, -.16, 0), ('chafe_veg', .05, -.16, 0), ('plates', .55, -.15, 0), ('bowls', .82, -.15, 0)], 1.005); [spot('resto', x, 0, -.95, jit(5), 'stand', 'breakfast lunch dinner coffee snack hang meeting') for x in (-.7, -.05)]
with on('resto', 'W', 36.6):
    with obj('sideboard'): box('wood_dark', 0, 0, -.27, 3.0, .92, .5, .008); box('wood_counter', 0, .92, -.28, 3.1, .04, .56, .008); [box('wood_dark', -1.0 + i, .1, -.525, .9, .74, .014, .004) for i in range(3)]
    things([('urn', -1.2, -.28, 0), ('mugs', -.75, -.28, 0), ('mugs', -.42, -.28, 90), ('espresso', .3, -.3, 0), ('tart', .95, -.3, 0), ('wicker_basket_01', 1.3, -.28, 0)], .96); [spot('bar', x, 0, -.88, 0, 'stand' if i % 2 else 'lean', 'coffee beer water snack', (x, 1.2, 0)) for i, x in enumerate((-1.1, -.4, .3, 1.0))]
zone('bar', 17.65, 18.9, FY - .1, AY, 34.8, 38.4, 'small')
with obj('restowall', col='none', shadow=False): sign('menu', 19.4, FY + 1.75, 40.995, (0, 0, -1), .62); sign('wifi', 20.1, FY + 1.7, 40.995, (0, 0, -1), .22); sign('day', 18.75, FY + 1.7, 40.995, (0, 0, -1), .22); [put('hanging_picture_frame_01', x, FY + 1.35, 34.33, 180, .8, col='none') for x in (18.6,)]; [card('sign_' + SIGN, 'poster%d' % i, (24.695, FY + 1.7, z), (-1, 0, 0), .45, 0) for i, z in ((2, 35.2), (5, 37.65))]
for x, z in ((19.7, 37.0), (22.3, 37.0)): lamp('globe', x, AY, z, 'resto', 1500, 2700, 6.5, drop=1.0, shadow=x < 20)
print('dining room'); redraw()
St.room = 'kitchen'
with on('kitchen', 'E', 42.55): kitchen_line(2.7, True, False, 4)
with on('kitchen', 'N', 22.6): put('fridge_steel', -.9, 0, -.42, 0); put('sink', .5, .86, 0, 0, (1.3, 1, 1.1)); put('tap', .5, .86, -.08, 0, col='none', kind='tap', args=dict(sound='tap', seconds=6, what='tap'))
lamp('batten', 22.8, AY, 42.5, 'kitchen', 2000, 3900, 5.5, shadow=True); spot('kitchen', 22.6, FY, 41.9, 180, 'stand', '')
St.room = 'corridor'
for x in (17.4, 20.65, 23.4): lamp('globe', x, AY, 44.85, 'corridor', 1000, 2800, 5, drop=.95, s=.8, shadow=x == 20.65)
lamp('globe', 20.65, AY, 48.4, 'corridor', 1000, 2800, 5, drop=.95, s=.8)
with obj('corwall', col='none', shadow=False): sign('stage_l', 15.9, FY + 1.7, 45.545, (0, 0, -1), .3); [sign('poster%d' % i, x, FY + 1.85, 44.155, (0, 0, 1), .46, r) for i, x, r in ((0, 20.4, 1), (1, 21.2, -1), (4, 22.6, 0), (3, 23.4, 1))]; stick_wall((21.6, 45.548), (24.6, 45.548), 1.3, 2.3, 36, -1, seed=27, scr=8, clump=4); stick_wall((20.052, 46), (20.052, 50.2), 1.3, 2.3, 40, -1, seed=28, scr=8, clump=5)
for x, z, ry, p in ((17.5, 44.45, 0, 'lean'), (20.2, 44.45, 0, 'stand'), (22.4, 45.25, 180, 'lean'), (23.8, 44.9, 260, 'stand'), (20.35, 47.2, 90, 'lean'), (20.4, 49.2, 90, 'lean')): spot('corridor', x, FY, z, ry, p)
put('painted_wooden_bench', 23.9, FY, 45.28, 0, .9, room='corridor'); put('extinguisher', 24.4, FY, 44.4, 90, room='corridor', col='none')
St.room = 'dressing'; view((16, FY + 1.65, 46.3), (19, FY + .8, 51), 16)
with on('dressing', 'N', 17.6): mirror_table(0, 3.6, 3, seat=('folding_wooden_stool', 'metal_stool_02', 'wooden_stool_01')) if False else mirror_table(0, 3.4, 2)
with on('dressing', 'W', 48.6): sofa('sofa_03', 0, -.55, 0, 3, s=.9); 
sofa('ArmChair_01', 16.4, 46.75, 200, 1, s=.9); [St.extra['spots'][-1]['p'].__setitem__(1, FY)]; St.nodes[-1]['p'][1] = FY
with on('dressing', 'E', 49.5): sofa('sofa_02', .4, -.48, 0, 2, s=.95); rail_set(-2.2, -.36, 7)
with on('dressing', 'S', 16.75): snack_table(0, 2.0, seed=51) if False else None
with on('dressing', 'E', 47.2): None
put('round_wooden_table_01', 17.3, FY, 48.5, 0, (.8, .52, .8), room='dressing')
with at(0, FY, 0): coffee_mess(17.3, 48.5, size('round_wooden_table_01')[1] * .52, 14, 9, .4)
with on('dressing', 'S', 16.6): put('foldtable', -.0, 0, -.42, 0, (.0001, .0001, .0001), col='none') if False else None
put('fridge_small', 19.55, FY, 50.95, 90, room='dressing')
for x, z, ry, o in ((18.8, 50.4, 60, 'water beer snack coffee'), (19.2, 48.4 - 1.9, 200, 'snack water beer coffee'), (17.6, 46.8, 30, 'warmup stretch call_home'), (18.5, 47.9, 250, '')): spot('dressing', x, FY, z, ry, 'stand', o)
for x, z in ((17.0, 47.4), (17.8, 50.0)): lamp('globe', x, AY, z, 'dressing', 1300, 2600, 6, drop=.95, shadow=z < 48)
with obj('drs', col='none', shadow=False): moulding(SO, [(0, -.16), (.04, -.14), (.12, -.03), (.13, 0)], [(15.3, 45.7), (19.9, 45.7), (19.9, 51.7), (15.3, 51.7)], AY, True, 1); sign('day2', 17.6, FY + 1.6, 45.705, (0, 0, 1), .22); sign('lust', 16.7, FY + 1.75, 45.705, (0, 0, 1), .32, 2); stick_wall((19.898, 46), (19.898, 48.2), 1.2, 2.4, 16, 1, seed=46, scr=5, clump=2); sign('poster0', 15.305, FY + 1.95, 48.6, (1, 0, 0), .55, 1)
St.room = 'dressing2'
with on('dressing2', 'W', 42.7): sofa('sofa_02', 0, -.45, 0, 2, 'dressing2', .92)
with on('dressing2', 'S', 19.3): mirror_table(.1, 1.8, 1, 'dressing2', kind='plain', lum=500, place='dressing2')
with on('dressing2', 'E', 43.0): snack_table(0, 1.3, seed=53)
things([('chair_cafe2', 18.4, 41.7, 160)], FY, room='dressing2'); spot('dressing2', 18.4, FY, 41.75, 0, 'sit'); spot('dressing2', 19.4, FY, 43.4, 90, 'stand'); spot('dressing2', 18.9, FY, 42.6, 90, 'stand'); lamp('globe', 19.2, AY, 42.6, 'dressing2', 1100, 2700, 5, drop=.9, s=.8, shadow=True)
for rm, z in (('shower', 46.5), ('shower2', 48.25)):
    St.room = rm
    with on(rm, 'E', z): shower_set(0, 1.05, .95, 'curtain', 'cloth_white')
    with on(rm, 'N', 22.9): hooks(0, 5, 1.7, .2, [('towel_hung', 0), ('towel_hung', 1), ('towel_hung_b', 3)], 'oak'); put('bench_wood', 0, 0, -.2, 0, (.7, 1, .9))
    lamp('panel', 22.6, AY - .2, z, rm, 1200, 3700, 4.5)
with on('office', 'E', 50.45): office_set(1.9, 5)
with on('office', 'N', 22.3): put('foldtable', 0, 0, -.38, 0, (.7, 1, .8)); things([('printer', -.25, -.38, 0), ('chargers', .3, -.3, 0)], .75); put('chair_cafe', 0, 0, -.95, 175, col='none'); spot('office', 0, 0, -.93, 0, 'sit', 'laptop settle')
spot('office', 22.4, FY, 49.7, 60, 'stand'); lamp('globe', 23.0, AY, 50.4, 'office', 1500, 3000, 5, drop=.9, s=.8, shadow=True); St.room = 'wc_back'
with on('wc_back', 'N', 20.95): put('wc', 0, 0, -.34, 0, (.9, 1, .9), col='box'); spot('wc_back', 0, 0, -.88, 0, 'stand', 'toilet')
with on('wc_back', 'W', 51.0): put('sink', 0, .86, 0, 0, (.7, 1, .6)); put('tap', 0, .86, -.05, 0, (.8, .8, .8), col='none', kind='tap', args=dict(sound='tap', seconds=6, what='tap')); spot('wc_back', -.1, 0, -.55, 0, 'stand', 'wash_face')
lamp('bulb', 20.65, AY - .2, 51.0, 'wc_back', 700, 2700, 3.5, drop=.6)
finish_site()
V_ = [((XC, FY + 1.65, 17.0), (XC, 5.4, 40)), ((XC, FY + 2.7, 45), (XC, 5.0, 16)), ((7.6, FY + 1.65, 36), (-8, 4.2, 20)), ((-3.0, FY + 1.65, 29), (-12.5, FY + 1.5, 22.6)), ((XC, FY + 1.2, 31), (XC, 11.5, 33.5)), ((13.6, FY + 1.65, 14.6), (-5, FY + 1.7, 13.6)), ((18.3, FY + 1.65, 40.4), (23.8, FY + .9, 35.4)), ((18.2, FY + 1.65, 35), (24.2, FY + 1.0, 41)), ((16.4, 1.65, 34.7), (16.4, 2.2, 43)), ((15.9, FY + 1.65, 46.2), (19.2, FY + .8, 51)), ((-6, 1.7, -3), (1.5, 7.5, 12)), ((24, 1.7, 20), (18, 3, 34)), ((12.4, FY + 1.65, 40.4), (4, FY + 2, 45)), ((24.2, FY + 1.65, 44.9), (15.6, FY + 1.4, 44.8)), ((-8.0, FY + 1.65, 12.9), (-12, FY + 1.1, 15.4)), ((5.6, FY + 1.65, 22), (13, FY + 1.6, 19.2))]
shots('leipzig', V_)
looks(*[(s, m, *V_[i]) for s, m, i in (('work', 690, 0), ('doors', 1160, 0), ('show', 1290, 1), ('doors', 1160, 2), ('doors', 1160, 3), ('doors', 1160, 4), ('doors', 1160, 5), ('work', 690, 6), ('work', 690, 7), ('work', 690, 8), ('doors', 1160, 9), ('work', 690, 10), ('doors', 1200, 10), ('work', 690, 11), ('work', 690, 12), ('work', 690, 13), ('doors', 1160, 14), ('doors', 1160, 15))])
