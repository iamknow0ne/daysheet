"""Halle at Backstage, Munich: a hall of timber and steel like a very large workshop, the mixing desk on a wooden balcony over the crowd (true), under it the bar; a load-in with a ramp (true). The wing beside it is a village of site containers: a hut with a stove where you eat, a covered lane, a roof terrace with fairy lights and trains, a dressing room upstairs made of two containers."""
view((.5, 1.65, 19), (.5, 3, 38), 18); X0, X1, Z1_, XC = -7.6, 8.6, 43.7, .5; EA, RI = 5.9, 8.2; BA = 3.05; BO, TI = 'boards', 'timber'; UP_ = 2.95
mats(dict(boards_out=_t('raw_plank_wall', 2.4, (.24, .175, .135), (0, .35)), larch=_t('raw_plank_wall', 2.0, (.98, .80, .60), (.0, .35))))
room('foyer', -7.7, 4.4, 14.3, 17.8, 0, 3.0, dict(W='block_white', E='p_ox', S='block_white', N='larch'), 'conc_polish', BO, None, None, .45, '', 'corridor', ev=.15)
room('wc_public', 4.55, 8.7, 14.3, 17.8, 0, 2.7, dict(W='tile_white', E='tile_white', S='tile_white', N='tile_green'), 'tile_floor', 'ceil_white', None, None, .55, 'wc_public', 'small', .3, 'larch')
room('hall', X0, X1, 18.0, Z1_, 0, EA, dict(W=BO, E=BO, S='block_white', N='blk_plaster'), 'conc_polish', None, None, ('charcoal', 2.3), .36, '', 'hall', ev=.05, top=True)
room('load', 9.2, 11.35, 32.3, 43.7, 0, 3.7, 'block_grey', None, 'boards_dark', None, None, .3, 'stairs', 'corridor', ev=.15)
room('resto', 11.6, 17.4, 32.3, 36.5, 0, 2.6, 'larch', 'planks', BO, None, None, .45, 'resto', 'small', ev=.25)
CN = {k: 'sheet_white' for k in 'WESN'}
room('corridor', 11.6, 18.8, 36.7, 38.0, 0, 2.6, dict(W=None, E=None, S='boards_out', N=None), 'grating', BO, None, None, .3, 'corridor', 'corridor', ev=.15)
room('dressing2', 11.72, 13.98, 38.1, 43.8, 0, 2.42, dict(CN, S='ply', N='ply'), 'lino_dark', 'sheet_white', None, None, .55, 'dressing2', 'small', .2)
room('shower', 14.17, 16.43, 38.1, 43.8, 0, 2.42, dict(W='tile_white', E='tile_white', S='tile_white', N='tile_white'), 'tile_floor', 'sheet_white', None, None, .6, 'shower', 'small', .8)
room('wc_back', 16.62, 18.88, 38.1, 40.4, 0, 2.42, dict(CN, W='p_mint'), 'lino_dark', 'sheet_white', None, None, .55, 'wc_back', 'small', .8)
room('dressing', 11.72, 16.43, 38.1, 43.8, UP_, UP_ + 2.42, dict(W='sheet_white', E='ply', S='ply', N='p_ox'), 'planks', 'sheet_white', None, None, .5, 'dressing', 'small', .4, ev=.2)
room('office', 16.62, 18.88, 38.1, 43.8, UP_, UP_ + 2.42, dict(CN, N='ply'), 'lino_grey', 'sheet_white', None, None, .55, 'office', 'small', .3)
OU = 'boards_out'
outer(OU, 'z', 14, -8, 9, -.15, 6.2, -1, 'front'); outer(OU, 'x', -8, 14, 44, -.15, 6.2, -1, 'side'); outer(OU, 'x', 9, 14, 32, -.15, 6.2, 1, 'side'); outer(OU, 'x', 9, 32, 44, 3.9, 6.2, 1, 'side'); outer(OU, 'z', 44, -8, 9, -.15, 6.2, 1, 'side')
outer(OU, 'z', 32, 9, 11.5, -.15, 4.0, -1, 'shed'); outer(OU, 'z', 44, 9, 11.5, -.15, 4.0, 1, 'shed'); outer(OU, 'x', 11.5, 32, 44, 2.6, 4.0, 1, 'shed')
outer('larch', 'z', 32, 11.5, 17.6, -.15, 2.9, -1, 'hut'); outer('larch', 'x', 17.6, 32, 36.7, -.15, 2.9, 1, 'hut')
# ---- ways
door('public', 'z', 14.15, -3.0, 2.0, 2.4, 0, 'p_ox', double=True, into=-1, maker=pleaf, back='iron', en='Halle', fr='Halle', trim=TI, room='outside')
door('hall', 'z', 17.9, -3.0, 2.0, 2.4, 0, 'iron', double=True, into=1, style='port', en='Hall', fr='La salle', trim=TI, start=1, room='foyer')
door('wc', 'x', 4.475, 15.0, .95, 2.05, 0, 'p_green', into=1, hinge=0, en='Toilets', fr='Toilettes', trim=TI, room='foyer', maker=pleaf, extra=lambda s, w, h: sign('wc', s * w / 2, 1.62, -.02, (0, 0, -1), .4))
door('load', 'z', 32.15, 10.3, 2.0, 2.9, 0, 'p_ox', double=True, into=-1, maker=pleaf, back='iron', en='Load-in', fr='Chargement', trim=TI, room='outside')
door('stage', 'x', 8.9, 42.4, 2.0, 2.5, 1.0, 'iron', double=True, into=1, style='fire', back='p_ox', en='Stage', fr='Scène', trim=TI, room='load', start=1)
door('backstage', 'z', 32.15, 14.0, 1.0, 2.1, 0, 'p_green', into=1, hinge=0, maker=pleaf, back=TI, en='The hut', fr='La cabane', trim=TI, room='outside', extra=lambda s, w, h: (sign('cater', s * w / 2, 1.6, -.02, (0, 0, -1), .3), sign('private', s * w / 2, 1.25, -.02, (0, 0, -1), .26)))
door('hutback', 'z', 36.6, 12.4, .95, 2.05, 0, 'p_green', into=1, hinge=0, maker=pleaf, back=TI, en='Containers', fr='Conteneurs', trim=TI, room='resto', start=1)
hole('x', 11.42, 37.35, 1.2, 0, 2.4, 'hole', TI, step='grating')
for n_, x_, it_, m_ in (('dressing2', 12.6, 'dress2', 'p_teal'), ('shower', 15.3, 'shower', 'p_white'), ('wc_back', 17.5, None, 'p_white')): door(n_, 'z', 38.05, x_, .84, 2.02, 0, m_, into=1, hinge=0, lock=n_, room='corridor', trim='iron', extra=(lambda it, k: lambda s, w, h: (sign(it, s * w / 2, 1.6, -.023, (0, 0, -1), .27) if it else paper('p_both', s * w / 2, 1.6, -.023, (0, 0, -1), .15, 0), stick_wall((0, -.0235), (s * w, -.0235), .3, 1.4, 8, -s, seed=k, clump=2)))(it_, int(x_)))
door('dressing', 'z', 38.05, 14.9, .88, 2.02, UP_, 'p_red', into=1, hinge=0, lock='dressing', room='terrace', trim='iron', extra=lambda s, w, h: (sign('dress1', s * w / 2, 1.6, -.023, (0, 0, -1), .28), stick_wall((0, -.0235), (s * w, -.0235), .3, 1.4, 14, -s, seed=77, clump=3)))
door('office', 'z', 38.05, 17.6, .86, 2.02, UP_, 'p_yellow', into=1, hinge=0, room='terrace', trim='iron', en='Production', fr='Production', start=1, extra=lambda s, w, h: sign('office', s * w / 2, 1.6, -.023, (0, 0, -1), .27))
for x in (-6.4, .2, 2.7): window('z', 14.15, x, 1.4, 1.1, 2.3, 'p_ox', 3, 2, 'glass_dirty', .6, sill=TI, reveal=BO)
window('z', 14.15, 6.6, 1.4, 1.7, 2.3, 'p_ox', 3, 1, 'glass_frost', .5, sill=TI, reveal='tile_white')
for z in (23.6, 28.2, 32.8): window('x', -7.8, z, 2.6, 4.0, 5.2, 'p_ox', 5, 2, 'L.sky.40', .5, sill=TI, reveal=BO); 
for z in (21.6, 26.0, 30.0): window('x', 8.8, z, 2.6, 4.0, 5.2, 'p_ox', 5, 2, 'L.sky.40', .5, sill=TI, reveal=BO)
window('z', 32.15, 12.65, 1.0, 1.0, 2.1, 'p_ox', 2, 2, 'glass', .8, sill=TI, reveal='larch'); window('z', 32.15, 16.0, 1.6, 1.0, 2.1, 'p_ox', 3, 2, 'glass', .8, sill=TI, reveal='larch'); window('x', 17.5, 34.6, 1.3, 1.0, 2.1, 'p_ox', 2, 2, 'glass', .8, sill=TI, reveal='larch')
window('z', 38.05, 12.9, 1.4, UP_ + .95, UP_ + 2.05, 'p_white', 2, 1, 'glass', .7, sill=None, reveal='ply'); window('z', 43.9, 14.0, 1.6, UP_ + .95, UP_ + 2.05, 'p_white', 2, 1, 'glass_frost', .5, sill=None, reveal='p_ox')
panel('sheet_blue', 'z', 38.0, 11.6, 14.05, 0, 2.6, -1, 'corridor'); panel('sheet_ochre', 'z', 38.0, 14.05, 16.5, 0, 2.6, -1, 'corridor'); panel('sheet_red', 'z', 38.0, 16.5, 18.95, 0, 2.6, -1, 'corridor')
outer('sheet_green', 'z', 38.0, 11.6, 14.05, UP_, UP_ + 2.6, -1, 'cont'); outer('sheet_green', 'z', 38.0, 14.05, 16.5, UP_, UP_ + 2.6, -1, 'cont'); outer('sheet_blue', 'z', 38.0, 16.5, 18.95, UP_, UP_ + 2.6, -1, 'cont')
outer('sheet_red', 'x', 19.0, 38.0, 43.95, -.0, 2.6, 1, 'cont'); outer('sheet_blue', 'x', 19.0, 38.0, 43.95, UP_, UP_ + 2.6, 1, 'cont')
for k, (a, b) in enumerate(((11.6, 14.05), (14.05, 16.5), (16.5, 18.95))): outer(('sheet_blue', 'sheet_ochre', 'sheet_red')[k], 'z', 43.95, a, b, 0, 2.6, 1, 'cont'); outer(('sheet_green', 'sheet_green', 'sheet_blue')[k], 'z', 43.95, a, b, UP_, UP_ + 2.6, 1, 'cont')
raise_walls(); trims(); windows(); print('walls'); redraw()
# ================================================================ roofs, the outside of the village
pitched_roof((-8, 9, 14, 44), 6.2, 8.8, 'sheet_green', .5, 'z', OU, TI, .10); St.room = 'outside'
with obj('sheds', room='outside', layer='Ground', col='none'): plate('sheet_dark', [(9, 32), (11.5, 32), (11.5, 44), (9, 44)], 4.02)
def frame_of(x0, x1, z0, z1, y0, y1, mat, bare=()):
    """The steel edges and corners of a container."""
    for x in (x0, x1):
        for z in (z0, z1): box(mat, x, y0, z, .13, y1 - y0, .13, .01); [box('galva', x, y, z, .17, .12, .17, .01) for y in (y0, y1 - .12)]
    for y in (y0, y1 - .13): [box(mat, (x0 + x1) / 2, y, z, x1 - x0, .13, .10, .008) for z in (z0, z1)]; [box(mat, x, y, (z0 + z1) / 2, .10, .13, z1 - z0, .008) for x in (x0, x1) if (x, y) not in bare]
with obj('frames', room='outside', col='none'):
    for k, (a, b) in enumerate(((11.6, 14.05), (14.05, 16.5), (16.5, 18.95))):
        frame_of(a + .06, b - .06, 38.03, 43.92, 0, 2.6, ('p_blue', 'p_yellow', 'p_red')[k]); frame_of(a + .06, b - .06, 38.03, 43.92, UP_, UP_ + 2.6, ('p_green', 'p_green', 'p_blue')[k], [(a + .06, UP_), (b - .06, UP_)]); box('sheet_dark', (a + b) / 2, 2.6, 40.97, b - a, .33, 5.9, .01)
    plate('sheet_green', [(11.6, 38.0), (18.95, 38.0), (18.95, 43.95), (11.6, 43.95)], UP_ + 2.61)
for i, (x, y) in enumerate(((13.55, 1.75), (14.45, 1.75), (18.5, 1.75), (13.95, UP_ + .45), (16.0, UP_ + 1.6), (18.6, UP_ + 1.6))): sign('c%d' % (i + 1), x, y, 37.994, (0, 0, -1), .42)
with obj('terrace', room='terrace', layer='Ground'):
    plate('larch', [(11.5, 32), (17.55, 32), (17.55, 36.45), (18.95, 36.45), (18.95, 38), (11.5, 38)], UP_); [quad(TI, *p, n) for p, n in ((((11.5, 2.6, 32), (17.55, 2.6, 32), (17.55, UP_, 32), (11.5, UP_, 32)), (0, 0, -1)), (((17.55, 2.6, 32), (17.55, 2.6, 36.45), (17.55, UP_, 36.45), (17.55, UP_, 32)), (1, 0, 0)), (((17.55, 2.6, 36.45), (18.95, 2.6, 36.45), (18.95, UP_, 36.45), (17.55, UP_, 36.45)), (0, 0, -1)), (((18.95, 2.6, 36.45), (18.95, 2.6, 38), (18.95, UP_, 38), (18.95, UP_, 36.45)), (1, 0, 0)))]
with obj('terracerails', room='terrace', col='mesh'):
    railing(TI, [(11.6, 37.9), (11.6, 32.08), (17.48, 32.08), (17.48, 36.4)], UP_, 1.05, 'boards', 1.5, .03, fill='larch'); railing(TI, [(18.88, 36.5), (18.88, 37.95)], UP_, 1.05, 'boards', 1.4, .03, fill='larch')
with obj('canopy', room='outside', layer='Ground', col='none'):
    for x in (11.65, 14.6, 17.45): box(TI, x, UP_, 32.15, .14, 2.55, .14, .01); beam(TI, (x, 5.45, 32.0), (x, 5.75, 38.0), .12, .18)
    beam(TI, (11.4, 5.5, 32.15), (17.7, 5.5, 32.15), .14, .2); n = (0, 6.4, -.32); quad('sheet_dark', (11.3, 5.60, 31.6), (19.0, 5.60, 31.6), (19.0, 5.92, 38.0), (11.3, 5.92, 38.0), n); quad('boards', (11.3, 5.56, 31.6), (19.0, 5.56, 31.6), (19.0, 5.88, 38.0), (11.3, 5.88, 38.0), (0, -6.4, .32)); box(TI, 18.85, UP_, 36.6, .12, 2.85, .12, .01)
with at(18.2, 0, 32.35): stair(1.15, 15, UP_ / 15, .273, 'grating', nose=None, rails=(1, -1), rail='p_ox', closed=False)
with obj('stairbeams', room='outside', col='none'): [beam('p_ox', (x, .05, 32.35), (x, UP_ - .02, 36.45), .03, .24) for x in (17.6, 18.8)]
with obj('dress', room='outside', col='none'):
    for x in (-7.9, -4.9, -1.1, 4.4, 8.9): box(TI, x, -.12, 13.93, .24, 6.3, .16, .01)
    box(TI, .5, 3.3, 13.94, 17.0, .22, .14, .01); box('p_ox', -3.0, 2.62, 13.3, 3.4, .10, 1.5, .01); [beam(TI, (-3 + s * 1.5, 2.6, 13.95), (-3 + s * 1.5, 2.62, 12.7), .10, .12) for s in (-1, 1)]; [beam(TI, (-3 + s * 1.5, 1.75, 13.95), (-3 + s * 1.5, 2.55, 13.0), .08, .10) for s in (-1, 1)]; box('conc', -3, -.13, 13.5, 2.8, .125, 1.0, .01)
    for z in np.linspace(16, 31.8, 5): box(TI, 9.06, -.12, z, .14, 6.2, .22, .01)
    [tube('zinc', [(x, 6.0, 13.85), (x, 0, 13.85)], .05, 12) for x in (-7.6, 8.6)]
with obj('name', room='sign', col='none'):
    with at(2.6, 4.05, 13.84): letters('HALLE', 'ops', 1.25, 'L.sign.2700', .10, 'rusty')
light('name', 'point', 2.6, 4.6, 12.4, 'sign', 2600, 2700, 9, room='sign'); sign('love', -3.0, 3.05, 13.86, (0, 0, -1), 2.6)
with obj('fairy', room='court', col='none'):
    for a, b in (((-8.4, 6.05, 13.5), (-3, 5.6, 12.6)), ((-3, 5.6, 12.6), (9.4, 6.05, 13.5)), ((11.6, 5.35, 32.0), (17.5, 5.35, 32.0)), ((11.6, 5.35, 32.2), (17.4, 5.6, 37.6)), ((17.4, 5.35, 32.2), (11.6, 5.6, 37.6)), ((11.5, 2.75, 31.9), (17.6, 2.75, 31.9))): festoon(a, b, 'court', sag=.3, every=.42, k=2300, lumen=700, rng=6)
light('canopyl', 'spot', -3, 2.58, 13.3, 'court', 2400, 2700, 6, (0, -1, 0), angle=130, inner=50)
with at(10.3, 3.35, 32.0): walllamp('bulkhead', 0, 0, 'court', 4000, 3400, 10, out=.6)
put('robot', 5.0, 0, 13.3, 15, 1.15, room='outside', col='box'); print('village'); redraw()
# ================================================================ foyer
view((3.8, 1.65, 17.2), (-6, 1.3, 15.4), 17); St.room = 'foyer'
with on('foyer', 'W', 16.05):
    with obj('cloak'): box('larch', 0, 0, -1.7, 3.3, 1.0, .5, .006); box(TI, 0, 1.0, -1.72, 3.4, .05, .62, .008)
    for i in range(2): put('number_rail', -.85 + i * 1.75, 0, -.42, 0, .92, col='box'); [put(k, -1.4 + i * 1.75 + j * .24, 1.42, -.46, 90 + jit(5), (.9, 1.1, 1.5), col='none') for j, k in enumerate(('shirt_grey', 'shirt_plain', 'tee3', 'shirt_grey'))]
sign('cloak', -7.695, 2.55, 16.05, (1, 0, 0), 1.2)
with on('foyer', 'E', 16.85): box_set('box', 1.5)
sign('box', 4.395, 2.45, 16.85, (-1, 0, 0), .85); zone('box', 2.4, 4.4, -.1, 2.7, 15.9, 17.8, 'small')
with obj('foyerwall', col='none', shadow=False): [sign('poster%d' % i, x, 1.7, 17.795, (0, 0, -1), .5, r) for i, x, r in ((0, -1.3, 1), (3, -.6, -1), (5, .1, 1), (2, 1.6, 0))]; sign('hall', -3.0, 2.68, 17.795, (0, 0, -1), .7); sign('ears', .9, 2.35, 17.795, (0, 0, -1), .6); sign('evac', -1.6, 1.6, 14.304, (0, 0, 1), .4); [box(TI, x, 2.78, 16.05, .16, .22, 3.5, .006) for x in (-5.4, -.9, 1.9)]
put('crate_bench', .35, 0, 14.6, 180, room='foyer'); put('potted_plant_01', 1.5, 0, 14.75, 0, .9, room='foyer')
for x in (-4.6, .4): lamp('shade', x, 2.995, 16.05, 'foyer', 1700, 2700, 7, drop=.8, shadow=x > 0)
guards(-3.0, 14.0, -1, 2.7); put('exit', -3.0, 2.68, 14.36, 180, room='foyer', col='none')
St.room = 'wc_public'
with on('wc_public', 'E', 16.05): [stall((i - 1) * .98, .98, 1.5, 'p_ox', 2.0, 'wc_public', True, i == 2, 8, 130 + i, i == 2) for i in range(3)]
with on('wc_public', 'N', 5.6): basins(0, 2, .68, trough='steel')
with on('wc_public', 'S', 5.6): urinals(0, 2, .7, div=False)
lamp('batten', 6.0, 2.695, 16.0, 'wc', 1700, 3600, 6); print('foyer'); redraw()
# ================================================================ the timber hall
view((.5, 1.65, 22), (.5, 3, 38), 18); St.room = 'hall'; BAYS_ = [18.15 + i * 4.25 for i in range(7)]
with obj('dach', layer='Ground', col='none'): inner_roof(X0, X1, 18.0, Z1_, EA, RI, BO, 'larch')
for z in BAYS_:                                                                 # glued beams, steel shoes, a rod across
    zz = min(z, 43.5)
    with obj('binder', col='box' if False else 'none'):
        for s, x in ((1, X0), (-1, X1)):
            box(TI, x + s * .14, 0, zz, .28, EA, .20, .012); box('iron', x + s * .14, 0, zz, .32, .42, .24, .006); beam(TI, (x + s * .05, EA - .1, zz), (XC, RI - .12, zz), .20, .44, .012); beam(TI, (x + s * .2, 3.9, zz), (x + s * 2.0, EA + .28, zz), .16, .20, .01); box('iron', x + s * .2, EA - .45, zz, .36, .5, .24, .006)
        tube('steel', [(X0 + .3, EA - .2, zz), (X1 - .3, EA - .2, zz)], .016, 8); tube('steel', [(XC, EA - .2, zz), (XC, RI - .35, zz)], .012, 8); box('iron', XC, EA - .27, zz, .2, .14, .08, .01)
with obj('posts'): [box(TI, x + s * .14, 0, min(z, 43.5), .28, 2.2, .2, 0) for z in BAYS_ for s, x in ((1, X0), (-1, X1))]
with obj('pfetten', col='none'): [box(TI, XC + s * (8.1 * t), EA + (RI - EA) * (1 - t) - .12, 30.85, .12, .18, 25.6, .008) for s in (-1, 1) for t in (.25, .5, .75)]
# the balcony with the desk on it
with obj('balkon', layer='Ground'):
    plate('planks', [(X0, 18.0), (X1, 18.0), (X1, 21.95), (X0, 21.95)], BA); plate(BO, [(X0, 18.0), (X1, 18.0), (X1, 21.95), (X0, 21.95)], BA - .26, False); quad(TI, (X0, BA - .26, 21.95), (X1, BA - .26, 21.95), (X1, BA, 21.95), (X0, BA, 21.95), (0, 0, 1))
with obj('balkonbalken', col='none'): [box(TI, x, BA - .42, 20.0, .14, .17, 3.95, .006) for x in np.arange(-7.0, 8.6, 1.2)]
with obj('balkonpost', col='mesh'): [(box(TI, x, 0, 21.75, .22, BA - .42, .22, .012), beam(TI, (x, 1.9, 21.75), (x + .55, BA - .45, 21.75), .12, .12), beam(TI, (x, 1.9, 21.75), (x - .55, BA - .45, 21.75), .12, .12)) for x in (-5.4, -.9, 3.6)]; box(TI, .5, BA - .60, 21.75, 16.1, .20, .16, .01)
with obj('balkonrail', col='mesh'): railing(TI, [(X0 + .05, 21.88), (7.35, 21.88)], BA, 1.02, 'boards', 1.6, .035, fill='larch')
with at(8.0, 0, 26.25, 180): stair(1.05, 16, BA / 16, .27, TI, nose='tape_yellow', rails=(1,), rail=TI, closed=False)
with obj('stufen', room='hall', col='none'): [beam(TI, (x, .1, 26.25), (x, BA - .08, 21.93), .06, .28) for x in (7.45, 8.55)]
sign('private', 8.0, 1.0, 26.33, (0, 0, 1), .3)
zone('foh', -1.8, 2.8, BA - .1, 6.2, 19.4, 21.9, 'hall')
with on('hall', 'S', 3.9):
    bar_set(6.6, 'larch', TI, back='crates', backmat=TI, fridge=True, pend='shade', pendy=1.72, taps=4, workers=3, n=10, k=2500, seed=41, foot='iron', panel='boards', h=1.12, gap=1.0, deep=.6, lum=900)
sign('drinks', -.05, 1.95, 18.006, (0, 0, 1), .62); zone('hallbar', .4, 7.4, -.1, 2.8, 18, 21.7, 'hall'); sign('crate', .9, 2.35, 18.30, (0, 0, 1), .001) if False else None
with on('hall', 'W', 25.2): merch_set(3.6, lampy=2.7)
stage_set(XC, 37.9, 8.6, 5.8, 1.0, 0, 3.4, 6.6, mon=-1, pa=5.1, rear=43.4, stick=18, truss=9.2, bright=1.6)
with at(XC, BA, 20.75): foh_set(3.8, 1.9, 0, None, rail=False)
with obj('wingdeck', room='wings', layer='Ground'):
    plate('blk_ply', [(X0, 37.9), (-3.8, 37.9), (-3.8, Z1_), (X0, Z1_)], 1.0); plate('blk_ply', [(4.8, 37.9), (8.95, 37.9), (8.95, Z1_), (4.8, Z1_)], 1.0); [quad('blk_ply', (a, 0, 37.92), (b, 0, 37.92), (b, 1, 37.92), (a, 1, 37.92), (0, 0, -1)) for a, b in ((X0, -3.8), (4.8, X1))]
    with at(-6.9, 0, 36.5): stair(.95, 5, .2, .28, 'blk_ply', nose='alu', rails=(1,))
with obj('blacks', room='wings', col='none'):
    for a, b in (((X0 + .05, 38.0), (-3.95, 38.0)), ((4.95, 38.0), (X1 - .05, 38.0))): curtain('velvet', (a[0] + (.9 if a[0] < 0 else 0), a[1]), b, 1.02, 5.6, .2, .055, 6, 7); tube('blk_metal', [(a[0], 5.63, a[1]), (b[0], 5.63, b[1])], .024, 10)
for i in range(10): put('barrier', XC - 4.5 + i, 0, 36.5, 0, room='hall') if i > 0 else None
for z in (28.8, 31.0, 33.2): put('crate_bench', -7.05, 0, z, 90, room='hall'); [spot('tiers', -7.0, 0, z + d, 90, 'sit', '', (XC, 2.4, 39)) for d in (-.42, .42)]
for z in (28.4, 30.8, 33.4): put('crate_table', 7.95, 0, z, 90, room='hall')
put('robot', -6.7, 0, 22.9, -60, 1.1, room='hall', col='box'); put('old_tyre', -6.9, 0, 35.2, 30, 1.2, room='hall', col='box'); put('old_tyre', -6.9, .2, 35.2, 80, 1.2, room='hall', col='box')
with obj('sculpt', room='hall', col='none'):                                    # a bird of saw blades and exhausts under the roof
    tube('rusty', [(XC, 6.6, 26.0), (XC, 6.4, 27.2), (XC, 6.7, 28.4)], .13, 14, .4); [[lathe('rusty', [(0, -.006), (.30, -.006), (.34, 0), (.30, .006), (0, .006)], XC + s * (.5 + i * .52), 6.55 + .12 * i, 27.1 + .1 * i, 12, sharp=5) for i in range(5)] for s in (-1, 1)]; [tube('steel', [(XC + x, 6.6, 27.1), (XC + x, 7.9 - abs(x) * .25, 27.1)], .005, 5) for x in (-2, 0, 2)]; box('iron', XC, 6.62, 25.8, .10, .10, .5, .02)
stains([(-6.8, 7.2, 22, 36)], 60, 13, .002, (.15, .9)); mess([(-6.8, 7.4, 22, 36)], 24); mess([(-6.8, 7.2, 22, 36)], 8, 5, what=('beer', 'beer2'))
lk = (XC, 2.4, 39.5); q = random.Random(5)
for x, z in ((-3.4, 23.2), (-1.2, 24.0), (1.4, 23.4), (3.6, 24.4), (5.6, 27.4), (-3.0, 26.6), (.4, 26.8), (6.8, 30.0), (6.6, 32.4), (-4.4, 29.0)): spot('tiers', x, 0, z, q.uniform(-10, 10), 'stand', '', lk)
pit_spots(-3.8, 5.6, 30.0, 35.6, 20, 0, lk); zone('pit', -5.6, 6.2, -.2, 5.8, 29.6, 37.9, 'hall'); zone('tiers', X0, X1, -.2, 5.8, 22, 29.6, 'hall'); zone('tiers', X0, -5.6, -.2, 5.8, 29.6, 36, 'hall'); zone('tiers', 6.2, X1, -.2, 5.8, 29.6, 36, 'hall')
crowd((-4.2, 5.8, 32.4, 36.0, 0, True, 0), (-5.6, 6.6, 27.4, 32.4, 0, False, .3), (-4.8, 6.6, 22.6, 27.4, 0, False, .65)); Plan.site.update(crowdDoor=[-3.0, 0, 18.8], echo='hall')
for z in (25.0, 30.4, 35.0):
    for x in (-2.6, 3.6): put(relit('shade_x', 'hall_work', 4100), x, 6.6, z, 0, 1.7, room='hall', col='none')
    light('hall_work', 'point', XC, 5.0, z, 'hall_work', 11000, 4100, 15)
light('hall_work_s', 'spot', XC, 5.7, 28.5, 'hall_work', 16000, 4100, 17, (0, -1, .04), angle=152, inner=90, shadow=True); light('work_u', 'point', -2.0, 2.4, 20.0, 'hall_work', 2600, 4100, 7)
with obj('fairyin', room='hall', col='none'):
    for i, z in enumerate(BAYS_[1:5]): festoon((X0 + .3, 4.9, z), (X1 - .3, 4.9, z + 4.25 if i % 2 else z), 'hall_house', sag=.5, every=.36, k=2250, lumen=1100, rng=8.5)
    festoon((X0 + .1, BA + 1.1, 21.97), (7.3, BA + 1.1, 21.97), 'hall_house', sag=.08, every=.3, k=2250, lumen=600, rng=6)
put('exit', -3.0, 2.68, 18.06, 180, room='hall', col='none'); put('extinguisher', -4.4, 0, 18.3, 180, room='hall', col='none'); put('hosereel', X0 + .01, 1.4, 27.4, -90, room='hall', col='none')
with obj('hallsigns', room='hall', col='none', shadow=False): sign('way', X1 - .005, 2.4, 34.8, (-1, 0, 0), .5); [sign('poster%d' % i, X1 - .005, 1.75, z, (-1, 0, 0), .52, r) for i, z, r in ((1, 29.4, 1), (4, 32.0, -1), (0, 32.7, 1))]; sign('love', X0 + .005, 3.2, 30.6, (1, 0, 0), 3.0)
for x, y, z, ry, p in ((-5.4, 1, 41.6, 95, 'stand'), (-6.4, 1, 42.8, 105, 'lean'), (6.0, 1, 40.2, 260, 'stand'), (7.6, 1, 40.0, 255, 'lean'), (6.6, 1, 42.4, 250, 'stand')): spot('wings', x, y, z, ry, p, '', (XC, 2.6, 40.5))
zone('wings', X0, -3.8, .5, 5.8, 37.9, Z1_, 'hall'); zone('wings', 4.8, X1, .5, 5.8, 37.9, Z1_, 'hall')
with at(0, 1, 0): cases([('case_long', -6.7, 40.2, 90, 2), ('case_cube', -6.9, 41.4, 90, 1), ('case_tall', 8.1, 38.7, 90, 1)], 'wings'); things([('rack', 7.2, 38.5, 180), ('stepladder', -7.2, 43.2, 0)], 0, col='box', room='wings'); things([('towels', 7.2, 38.5, 0, 1.04), ('waterpack', -6.7, 40.2, 5, 1.45)], 0, room='wings')
for x in (-5.8, 6.8): light('wing', 'point', x, 3.2, 41, 'running', 110, 6000, 5, room='wings', colour=(.12, .25, 1)); light('wing_work', 'point', x, 4.4, 41, 'stage_work', 1900, 4300, 7, room='wings'); put('batten_stage_work', x, 4.8, 41, 90, room='wings', col='none')
print('timber hall'); redraw()
# ================================================================ the village of containers
St.room = 'load'; view((10.3, 1.65, 33), (10.3, 2, 42), 17)
with at(10.28, 0, 38.3): ramp(2.1, 1.0, 3.0, 'blk_ply', side='boards_dark')
with obj('loadfloor', layer='Ground'): plate('conc_polish', [(9.2, 32.3), (11.35, 32.3), (11.35, 38.32), (9.2, 38.32)], 0); plate('blk_ply', [(8.9, 41.3), (11.35, 41.3), (11.35, 43.7), (8.9, 43.7)], 1.0)
for z in (34.4, 40.6): put(relit('batten_x', 'load', 3800), 10.28, 3.695, z, 90, room='load', col='none')
light('load', 'point', 10.28, 3.2, 37.4, 'load', 2600, 3800, 8, shadow=True); cases([('case_long', 9.6, 34.2, 90, 2), ('case_low', 9.6, 35.7, 90, 2)], 'load'); things([('hand_truck', 11.0, 33.2, 90), ('keg', 11.05, 34.4, 0), ('keg', 11.05, 34.85, 0), ('keg', 11.05, 34.6, 0, .62)], 0, col='box', room='load')
for x, y, z, ry, p in ((18.2, 0, 32.1 - .4, 0, 'stand'), (18.4, UP_, 37.2, 200, 'stand'), (10.6, 0, 36.6, 180, 'lean')): spot('stairs', x, y, z, ry, p)
[spot('stairs', 18.2, UP_ / 15 * i, 32.35 + .273 * i + .02, 180, 'sit') for i in (3, 8)]; zone('stairs', 17.5, 18.95, -.2, 5.5, 31.2, 38, 'court')
with obj('loadsigns', col='none', shadow=False): sign('train', 11.345, 1.7, 33.6, (-1, 0, 0), .5, 1); sign('stage_r', 9.204, 1.9, 37.6, (1, 0, 0), .35); sign('day', 11.345, 1.65, 36.2, (-1, 0, 0), .22); stick_wall((9.202, 36.4), (9.202, 41.0), 1.2, 2.6, 40, -1, seed=29, scr=6, clump=5)
# the hut
view((17, 1.65, 35.8), (12.4, .9, 33), 16); St.room = 'resto'
with obj('huttenbalken', col='none'): [box(TI, x, 2.40, 34.4, .15, .2, 4.2, .008) for x in (13.0, 14.6, 16.2)]
with on('resto', 'W', 33.9):                                                    # stove and coffee
    put('woodstove', -1.0, 0, -.12, 0, col='box'); sign('stove', -.3, 1.72, -.004, (0, 0, -1), .34, 2)
    with obj('hutbar'): box('larch', .85, 0, -.28, 1.9, .9, .52, .006); box(TI, .85, .9, -.29, 2.0, .05, .6, .008)
    things([('urn', .1, -.28, 0), ('mugs', .55, -.28, 0), ('mugs', .85, -.28, 90), ('vintage_electric_kettle', 1.25, -.28, 30), ('crate_red', 1.62, -.28, 0)], .95); [spot('bar', x, 0, -1.0, 0, 'stand' if i % 2 else 'lean', 'coffee beer water snack', (x, 1.2, 0)) for i, x in enumerate((.0, .5, 1.0, 1.55))]
light('stovefire', 'point', 12.5, .6, 32.95, 'resto', 90, 1900, 2.6); zone('bar', 11.6, 13.0, -.1, 2.6, 32.4, 36.0, 'small')
with on('resto', 'N', 15.5):
    put('range', -1.2, 0, -.42, 0, (.95, 1, .95)); put('kit_table', .05, 0, -.37, 0); put('kit_table', 1.28, 0, -.37, 0, (.75, 1, 1)); things([('stockpot', -1.3, -.4, 0), ('pan', -.95, -.5, 30)], .92); things([('chafe_chicken', -.25, -.38, 0), ('plates', .4, -.35, 0), ('bowls', .62, -.35, 0), ('dishrack', 1.05, -.4, 0), ('dishrack', 1.1, -.3, 50), ('cutlery', 1.45, -.35, 0)], .91); spot('kitchen', -1.1, 0, -1.08, 0, 'work', 'cook'); spot('kitchen', .2, 0, -1.05, 0, 'work', '')
zone('kitchen', 13.6, 17.4, -.1, 2.6, 35.2, 36.5, 'small')
with at(15.1, 0, 33.75):
    with obj('huttisch', room='resto'): box(TI, 0, .70, 0, 3.6, .06, .80, .008); [(box(TI, s * 1.3, 0, 0, .10, .70, .66, .006), box(TI, s * 1.3, 0, 0, .12, .08, .80, .006)) for s in (-1, 1)]; [(box(TI, 0, .42, s * .72, 3.6, .045, .30, .008), [box(TI, k * 1.3, 0, s * .72, .08, .42, .26, .006) for k in (-1, 1)]) for s in (-1, 1)]
    for s in (-1, 1): [spot('resto', -1.45 + i * .58, 0, s * .72, 0 if s < 0 else 180, 'sit') for i in range(6)]
    q = random.Random(3); [put(q.choice(['plate_used', 'plate', 'pint', 'beer', 'mug', 'dishrack', 'salad', 'jug_01']), -1.6 + i * .24, .76, q.uniform(-.24, .24), q.uniform(0, 360), col='none', room='resto') for i in range(14)]
[spot('resto', x, 0, 35.05, 0, 'stand', 'breakfast lunch dinner coffee snack hang meeting') for x in (15.3, 16.0, 16.6)]
sign('menu', 17.394, 1.65, 33.05, (-1, 0, 0), .55); sign('wifi', 17.394, 1.6, 35.7, (-1, 0, 0), .22); sign('crate', 13.35, 1.7, 36.494, (0, 0, -1), .3, -2)
for x in (13.9, 16.3): lamp('shade', x, 2.595, 33.75, 'resto', 1100, 2500, 5.5, drop=.8, shadow=x < 14, s=.9)
with obj('fairyhut', room='resto', col='none'): festoon((11.7, 2.38, 36.4), (17.3, 2.38, 36.4), 'resto', sag=.12, every=.3, k=2250)
print('hut'); redraw()
# the lane, the terrace
St.room = 'corridor'
with obj('gasse', col='none'): [sign(k, x, 1.62, 36.694, (0, 0, 1), w, r) for k, x, w, r in (('poster5', 14.4, .5, 1), ('poster1', 15.1, .5, -1), ('day', 13.6, .22, 0), ('stage_l', 13.25, .24, 0), ('love', 16.9, 1.4, 2))]
for x in (12.8, 15.4, 18.0): put(relit('bulkhead_x', 'corridor', 2700), x, 2.59, 37.35, 0, 1.1, room='corridor', col='none', rx=-90); light('corridor', 'point', x, 2.25, 37.35, 'corridor', 650, 2700, 4, shadow=x == 15.4)
put('crate_bench', 16.2, 0, 36.9, 180, .95, room='corridor')
for x, y, z, ry, p in ((13.9, 0, 36.95, 0, 'lean'), (16.4, 0, 37.0, 0, 'sit'), (15.9, 0, 37.0, 0, 'sit')): spot('corridor', x, y, z, ry, p)
St.room = 'terrace'; Plan.sees['corridor'] = ['terrace', 'outside', 'court']
zone('corridor', 11.5, 17.5, UP_ - .1, 5.8, 32, 38, 'court')
for x, z, r in ((12.6, 33.4, 90), (15.2, 33.0, 0)): put('crate_table', x, UP_, z, r, room='terrace')
for x, z, r in ((13.4, 33.4, 90), (15.2, 33.75, 0), (12.5, 36.6, 90)): put('crate_bench', x, UP_, z, r, room='terrace')
for x, z, ry, p in ((13.45, 33.0, -90, 'sit'), (13.45, 33.8, -90, 'sit'), (14.8, 33.8, 180, 'sit'), (15.6, 33.8, 180, 'sit'), (12.0, 34.9, 270, 'lean'), (16.9, 34.0, 90, 'stand'), (13.6, 37.2, 180, 'stand')): spot('corridor', x, UP_, z, ry, p)
things([('potted_plant_02', 11.95, 32.45, 0), ('planter_box_01_0', 16.6, 32.4, 0), ('heater', 16.7, 36.9, 0), ('ashbin', 14.2, 32.5, 0)], UP_, col='box', room='terrace'); things([('beer', 12.6, 33.3, 0, .615), ('beer2', 12.75, 33.6, 0, .615), ('can_beer', 15.0, 33.0, 0, .615), ('mug', 15.4, 32.95, 0, .615)], UP_, room='terrace')
with at(16.45, UP_ + 2.2, 38.0): walllamp('bulkhead', 0, 0, 'court', 700, 2700, 5, room='terrace')
# the containers themselves
St.room = 'dressing2'
with on('dressing2', 'W', 41.4): sofa('sofa_02', .6, -.42, 0, 2, 'dressing2', .9); put('SchoolChair_01', -1.4, 0, -.4, 10, col='none'); spot('dressing2', -1.4, 0, -.42, 180, 'sit'); put('crate_table', -.45, 0, -.42, 90, .8)
with on('dressing2', 'N', 12.85): mirror_table(0, 1.9, 1, 'dressing2', kind='plain', lum=500, place='dressing2')
with on('dressing2', 'E', 40.2): put('fridge_small', .9, 0, -.30, 0); hooks(-.4, 6, 1.7, .16, [('shirt_grey', 1), ('towel_hung', 4)], TI)
spot('dressing2', 12.9, 0, 39.2, 0, 'stand'); spot('dressing2', 13.2, 0, 41.6, 270, 'stand'); lamp('batten', 12.85, 2.415, 40.6, 'dressing2', 1300, 3300, 5, ry=90, shadow=True)
with obj('d2w', col='none', shadow=False): stick_wall((13.978, 40.8), (13.978, 43.6), .9, 2.1, 40, 1, seed=55, scr=8, clump=4); sign('poster2', 11.724, 1.5, 38.9, (1, 0, 0), .46, 1)
St.room = 'shower'
for i, z in enumerate((40.2, 41.7, 43.2)):
    with on('shower', 'E', z): shower_set(0, .95, .9, 'curtain', ('cloth_blk', 'cloth_white', 'cloth_blk')[i])
    with obj('cabin'): box('tile_white', 15.93, 0, z - .74, .98, 1.95, .06, .004)
with on('shower', 'W', 41.6): put('bench_wood', 0, 0, -.18, 0, (1.0, 1, .8)); hooks(0, 9, 1.7, .22, [('towel_hung', 1), ('towel_hung_b', 3), ('towel_hung', 6)], 'oak')
with on('shower', 'W', 39.2): put('sink', 0, .86, 0, 0, (.8, 1, .8)); put('tap', 0, .86, -.06, 0, (.9, .9, .9), col='none', kind='tap', args=dict(sound='tap', seconds=6, what='tap'))
put('towels', 14.36, .45, 42.2, 90, room='shower', col='none'); [lamp('batten', 15.1, 2.415, z, 'shower', 1000, 3500, 4.5, ry=90) for z in (39.6, 42.2)]
St.room = 'wc_back'
with on('wc_back', 'E', 39.7): put('wc', 0, 0, -.34, 0, col='box'); spot('wc_back', 0, 0, -.98, 0, 'stand', 'toilet')
with on('wc_back', 'N', 17.2): put('sink', 0, .86, 0, 0, (.8, 1, .75)); put('tap', 0, .86, -.06, 0, (.9, .9, .9), col='none', kind='tap', args=dict(sound='tap', seconds=6, what='tap')); spot('wc_back', 0, 0, -.62, 0, 'stand', 'wash_face')
sign('train', 17.9, 1.6, 40.396, (0, 0, -1), .4, 2); lamp('bulkhead', 17.7, 2.41, 39.3, 'wc_back', 700, 3000, 3.5, light_=False) if False else lamp('batten', 17.7, 2.415, 39.3, 'wc_back', 900, 3200, 3.5)
St.room = 'dressing'; view((12.1, UP_ + 1.65, 38.5), (15.8, UP_ + .8, 43), 16)
with obj('naht', col='none'): box('iron', 14.08, UP_, 38.6, .14, 2.42, .10, .006); box('iron', 14.08, UP_, 43.7, .14, 2.42, .10, .006); box('iron', 14.08, UP_ + 2.24, 41, .16, .18, 5.7, .006)
with on('dressing', 'N', 14.0): None
with on('dressing', 'E', 41.0): mirror_table(.9, 2.8, 2)
with on('dressing', 'W', 41.6): sofa('sofa_03', .2, -.52, 0, 3, s=.86)
with on('dressing', 'N', 13.6): sofa('sofa_02', 0, -.46, 0, 2, s=.9)
with on('dressing', 'W', 39.4): snack_table(0, 1.6, seed=81); 
put('fridge_small', 16.1, UP_, 39.0, 90, room='dressing'); put('crate_table', 13.4, UP_, 41.4, 90, 1.0, room='dressing')
with at(0, UP_, 0): coffee_mess(13.4, 41.4, .615, 31, 8, .28)
sign('crate', 13.4, UP_ + .34, 40.84, (0, 0, -1), .001); sign('crate', 11.73, UP_ + 1.75, 40.4, (1, 0, 0), .32, -2)
for x, z, ry, o in ((12.75, 39.4, -90, 'snack water beer coffee'), (12.8, 40.0, -90, 'water beer snack coffee'), (14.6, 39.6, 150, 'warmup stretch call_home'), (14.8, 41.0, 250, '')): spot('dressing', x, UP_, z, ry, 'stand', o)
for x, z in ((13.0, 41.4), (15.2, 40.2)): put(relit('pendant_x', 'dressing', 2600), x, UP_ + 1.5, z, 0, room='dressing', col='none'); light('dressing', 'point', x, UP_ + 1.43, z, 'dressing', 1200, 2600, 5, shadow=x < 14)
with obj('drw', col='none', shadow=False): [sign('poster%d' % i, 11.724, UP_ + 1.6, z, (1, 0, 0), .48, r) for i, z, r in ((0, 41.4, 1), (3, 42.1, -1), (4, 42.8, 1))]; stick_wall((15.0, 43.798), (16.3, 43.798), UP_ + .9, UP_ + 2.2, 24, -1, seed=56, scr=5, clump=2); sign('day2', 16.424, UP_ + 1.6, 38.55, (-1, 0, 0), .2)
with obj('fairydr', col='none'): festoon((11.8, UP_ + 2.3, 43.7), (16.3, UP_ + 2.3, 43.7), 'dressing', sag=.12, every=.28, k=2250)
with on('office', 'N', 17.75): office_set(1.9, 3)
with on('office', 'W', 40.3): put('foldtable', 0, 0, -.38, 0, (.8, 1, .8)); things([('printer', -.35, -.38, 0), ('chargers', .3, -.3, 0)], .75); put('dining_chair_02', 0, 0, -.95, 175, col='none'); spot('office', 0, 0, -.93, 0, 'sit', 'laptop settle')
spot('office', 18.3, UP_, 39.4, 200, 'stand'); lamp('batten', 17.75, UP_ + 2.415, 41.0, 'office', 1600, 3700, 5, ry=90, shadow=True)
finish_site()
V_ = [((XC, 1.65, 22.6), (XC, 3.2, 40)), ((XC, 2.65, 41.6), (XC, 3.2, 18)), ((-5.6, 1.65, 33), (6.5, 2.6, 20)), ((-3.6, 1.65, 23.4), (4.6, 1.3, 18.3)), ((-.6, BA + 1.65, 19.4), (1.6, 1.8, 39)), ((3.6, 1.65, 17.2), (-6.5, 1.4, 15.2)), ((17.0, 1.65, 35.0), (12, .9, 33.2)), ((12.3, 1.65, 34.6), (17, 1.0, 33.4)), ((18.5, 1.65, 37.5), (11.8, 1.4, 37.2)), ((17.0, UP_ + 1.65, 37.4), (12.4, UP_ + .9, 32.6)), ((15.9, UP_ + 1.65, 38.6), (12.4, UP_ + .7, 43)), ((-9, 1.7, 3), (1, 4.0, 14)), ((22, 1.7, 23), (13.8, 3.0, 35)), ((10.3, 1.65, 32.9), (10.0, 2.2, 43)), ((15.0, 1.65, 38.8), (15.6, 1.1, 43)), ((4.4 + .8, 1.65, 17.0), (8, 1.1, 15.4))]
shots('munich', V_)
looks(*[(s, m, *V_[i]) for s, m, i in (('work', 690, 0), ('doors', 1160, 0), ('show', 1290, 1), ('doors', 1160, 2), ('doors', 1160, 3), ('soundcheck', 960, 4), ('doors', 1160, 5), ('work', 690, 6), ('doors', 1160, 7), ('work', 690, 8), ('doors', 1180, 9), ('doors', 1160, 10), ('work', 690, 11), ('doors', 1200, 11), ('work', 690, 12), ('doors', 1200, 12), ('work', 690, 13), ('work', 690, 14))])
