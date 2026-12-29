"""Kulttempel, Oberhausen: a works hall of the coal days built like a church, a high nave between two low aisles, oxblood columns full of rivets, a neon cross that is only a lamp. In front a corner pub instead of a kitchen; behind, the miners' washroom with clothes still hanging on chains under the ceiling."""
view((2, 1.65, 13), (2, 3.5, 34), 18); NX0, NX1, XC = -3.3, 7.3, 2.0; X0, X1 = -6.6, 10.6; AIS, GIR, EAVE, RIDGE = 5.0, 5.75, 8.3, 9.8; OX = 'brick_ox'; BK = 'brick_coal'
mats(dict(brick_coal=_t('brown_brick_02', 1.25, (.36, .33, .32), (0, .45)), smoke=_t('painted_plaster_wall', 3, (.80, .60, .34), (0, .45)), smoke_ceil=_t('painted_plaster_wall', 3, (.62, .47, .28), (0, .4)), tile_mine=_t('tile_white', 1.5, (1.0, 1.0, .93)))); PUB = dict.fromkeys('WESN', 'smoke')
room('resto', -4.45, 6.9, 7.3, 11.7, 0, 3.1, PUB, 'planks', 'smoke_ceil', None, ('wood_dark', 1.35), .4, 'resto', 'small', ev=.2)
room('box', -6.7, -4.6, 7.3, 9.3, 0, 2.7, 'smoke', 'planks', 'ceil_white', 'wood_dark', None, .5, 'box', 'small')
room('kitchen', -6.7, -4.6, 9.45, 11.7, 0, 2.7, 'tile_white', 'tile_red', 'ceil_white', None, None, .6, 'kitchen', 'small')
room('wc_public', 7.05, 10.7, 7.3, 11.7, 0, 2.7, 'tile_green', 'tile_floor', 'ceil_white', None, None, .45, 'wc_public', 'small', .3, 'p_ox')
room('hall', X0, X1, 12.0, 39.7, 0, AIS, dict(W=OX, E=OX, S=OX, N='blk_plaster'), 'conc_polish', None, None, None, .22, '', 'hall', ev=.05, top=True)
room('bay', 11.3, 13.9, 26.3, 33.6, 0, 4.3, 'block_white', 'conc_polish', 'ceil_white', None, ('p_ox', 1.3), .5, 'stairs', 'corridor', ev=.15)
room('corridor', 14.2, 15.6, 26.3, 39.7, 0, 2.9, 'stucco', 'tile_floor', 'ceil_white', None, ('p_ox', 1.25), .5, 'corridor', 'corridor', ev=.2)
room('shower', 11.3, 14.05, 33.75, 38.1, 0, 4.4, 'tile_mine', 'tile_floor', 'ceil_white', None, None, .62, 'shower', 'small', .8, 'tile_mine')
room('wc_back', 11.3, 14.05, 38.25, 39.7, 0, 2.7, 'tile_mine', 'tile_floor', 'ceil_white', None, None, .6, 'wc_back', 'small', .8)
room('office', 15.75, 18.7, 26.3, 29.2, 0, 2.8, 'stucco', 'lino_warm', 'ceil_white', 'wood_dark', None, .55, 'office', 'small', .3)
room('dressing', 15.75, 18.7, 29.35, 35.2, 0, 2.8, dict(W='stucco', E=BK, S='p_ox', N='stucco'), 'planks', 'ceil_white', 'wood_dark', None, .42, 'dressing', 'small', .4)
room('dressing2', 15.75, 18.7, 35.35, 39.7, 0, 2.8, dict(W='stucco', E=BK, S='stucco', N='p_teal'), 'planks', 'ceil_white', 'wood_dark', None, .45, 'dressing2', 'small', .3)
panel(OX, 'z', 12.0, NX0, NX1, AIS, EAVE, 1, 'hall'); panel('blk_plaster', 'z', 39.7, NX0, NX1, AIS, EAVE, -1, 'hall')
for x, s in ((NX0, 1), (NX1, -1)): panel(OX, 'x', x, 12.0, 39.7, GIR, EAVE, s, 'hall')
E6 = 6.45
outer(BK, 'z', 7, -7, 11, -.15, 5.45, -1, 'front'); outer(BK, 'z', 7, NX0 - .3, NX1 + .3, 5.45, 8.6, -1, 'front'); outer(BK, 'x', -7, 7, 40, -.15, 5.3, -1, 'side'); outer(BK, 'x', 11, 7, 26, -.15, 5.3, 1, 'side'); outer(BK, 'x', 11, 26, 40, 5.0, 5.3, 1, 'side')
outer(BK, 'x', NX0 - .3, 7, 40, E6 - .2, 8.6, -1, 'nave'); outer(BK, 'x', NX1 + .3, 7, 40, E6 - .2, 8.6, 1, 'nave'); outer(BK, 'z', 40, -7, 11, -.15, 5.45, 1, 'side'); outer(BK, 'z', 40, NX0 - .3, NX1 + .3, 5.45, 8.6, 1, 'side')
outer(BK, 'z', 26, 11, 19, -.15, 5.0, -1, 'annex'); outer(BK, 'x', 19, 26, 40, -.15, 5.0, 1, 'annex'); outer(BK, 'z', 40, 11, 19, -.15, 5.0, 1, 'annex')
door('public', 'z', 7.15, -3.0, 1.8, 2.3, 0, 'p_ox', double=True, into=-1, maker=gleaf, en='Kulttempel', fr='Kulttempel', trim='wood_dark', room='outside')
door('hall', 'z', 11.85, -3.0, 1.9, 2.3, 0, 'iron', double=True, into=1, style='port', en='Hall', fr='La salle', trim='wood_dark', start=1, room='resto')
hole('x', -4.525, 8.3, 1.1, 1.0, 2.0, 'hole', 'wood_dark'); door('kitchen', 'x', -4.525, 10.7, .84, 2.05, 0, 'p_cream', into=-1, hinge=1, en='Kitchen', fr='Cuisine', room='resto', trim='wood_dark', extra=lambda s, w, h: sign('uwe', s * w / 2, 1.5, .023, (0, 0, 1), .34)); door('boxdoor', 'z', 9.375, -5.6, .8, 2.0, 0, 'p_cream', into=-1, room='kitchen', trim='wood_dark')
door('wc', 'z', 11.85, 8.9, .95, 2.1, 0, 'p_ox', into=-1, hinge=1, en='Toilets', fr='Toilettes', trim='iron', room='hall', extra=lambda s, w, h: sign('wc', s * w / 2, 1.65, .023, (0, 0, 1), .38))
door('stage', 'x', 11.15, 32.15, 2.1, 2.8, 0, 'iron', double=True, into=1, style='fire', back='p_ox', en='Stage', fr='Scène', trim='iron', room='bay', start=1)
door('load', 'z', 26.15, 12.6, 2.2, 3.0, 0, 'p_ox', double=True, into=-1, style='fire', back='p_ox', en='Load-in', fr='Chargement', trim='iron', room='outside')
door('backstage', 'z', 26.15, 14.9, .96, 2.15, 0, 'p_teal', into=1, hinge=0, style='fire', back='p_cream', en='Artists', fr='Artistes', trim='iron', room='outside', extra=lambda s, w, h: sign('private', s * w / 2, 1.55, -.025, (0, 0, -1), .3))
door('bayd', 'x', 14.05, 28.6, .96, 2.1, 0, 'p_cream', into=1, hinge=0, style='port', en='Backstage', fr='Coulisses', room='corridor', trim='wood_dark', start=1)
def T_(item, side=1, w_=.27): return lambda s, w, h: (sign(item, s * w / 2, 1.62, .023 * side, (0, 0, side), w_), stick_wall((0, -.0225), (s * w, -.0225), .4, 1.95, 7, -s, seed=int(w_ * 900) + len(item), clump=2))
door('shower', 'x', 14.125, 34.6, .84, 2.05, 0, 'p_cream', into=-1, hinge=1, lock='shower', room='corridor', trim='wood_dark', extra=T_('shower', -1)); door('wc_back', 'x', 14.125, 39.0, .8, 2.05, 0, 'p_cream', into=-1, hinge=1, lock='wc_back', room='corridor', trim='wood_dark', extra=lambda s, w, h: paper('p_both', s * w / 2, 1.65, -.023, (0, 0, -1), .14, 0))
for n_, z_, it_ in (('office', 28.4, 'office'), ('dressing', 30.4, 'dress1'), ('dressing2', 36.4, 'dress2')): door(n_, 'x', 15.675, z_, .86, 2.05, 0, 'p_ox', into=1, hinge=1, lock='' if n_ == 'office' else n_, start=n_ == 'office', room='corridor', trim='wood_dark', extra=T_(it_))
for x in (.2, 2.9, 5.6): window('z', 7.15, x, 1.6, 1.15, 2.65, 'wood_dark', 2, 2, 'glass_dirty', .6, sill='stone_base', reveal='smoke', arch=.22)
window('z', 7.15, -5.6, .9, 1.3, 2.5, 'wood_dark', 1, 2, 'glass_frost', .5, sill='stone_base', reveal='smoke', arch=.15); window('z', 7.15, 8.9, 1.1, 1.7, 2.5, 'wood_dark', 2, 1, 'glass_frost', .5, sill='stone_base', reveal='tile_green', arch=.15)
for z in np.arange(14.3, 39, 4.5):
    for x in (NX0 - .15, NX1 + .15): window('x', x, z, 2.9, 6.55, 7.95, 'iron', 6, 3, 'L.sky.38', .5 if z < 33 else 0, sill=None, reveal=OX, bar=.032, arch=.25)
for z in (15.0, 20.0, 25.0): window('x', -6.85, z, 1.7, 2.7, 4.3, 'iron', 4, 3, 'L.sky.32', .35, sill='stone_base', reveal=OX, bar=.032, arch=.25)
window('z', 7.0, 2.0, 3.4, 5.75 + .75, 8.35, 'iron', 6, 4, fake=True, sill='stone_base', reveal=BK, bar=.04, arch=.55)
for z in (27.7, 31.4, 33.4, 37.6): window('x', 18.85, z, 1.2, 1.5, 2.4, 'p_white', 2, 1, 'glass_frost', .6, sill='stone_base', reveal='stucco', arch=.12)
raise_walls(); trims(); windows(); print('walls'); redraw()
# ================================================================ roofs
pitched_roof((NX0 - .3, NX1 + .3, 7, 40), 8.6, 10.25, 'slate', .3, 'z', BK); flat_roof((11, 19, 26, 40), 4.8, 'conc', 'slate', .2, .25)
with obj('aisleroof', room='outside', layer='Ground', col='none'):
    for a, b in ((-7.3, NX0 - .3), (11.3, NX1 + .3)): n = np.array([a - b, 0]); s = -1 if a < 0 else 1; quad('slate', (a, 5.35, 6.7), (b, E6, 6.7), (b, E6, 40.3), (a, 5.35, 40.3), (s * (E6 - 5.35), abs(a - b), 0)); quad('wood_dark', (a, 5.23, 6.7), (b, E6 - .12, 6.7), (b, E6 - .12, 40.3), (a, 5.23, 40.3), (-s * (E6 - 5.35), -abs(a - b), 0)); quad('wood_dark', (a, 5.23, 6.7), (a, 5.23, 40.3), (a, 5.35, 40.3), (a, 5.35, 6.7), (s, 0, 0)); tube('zinc', [(a + s * .05, 5.27, 6.7), (a + s * .05, 5.27, 40.3)], .06, 10, 0); [quad('wood_dark', (a, 5.23, z), (b, E6 - .12, z), (b, E6, z), (a, 5.35, z), (0, 0, sg)) for z, sg in ((6.7, -1), (40.3, 1))]; [St.geo.add(BK, [(a - s * .3, 5.3, z), (b, 5.3, z), (b, E6 - .1, z)], [(0, 0, sg)] * 3, [(a, 5.3), (b, 5.3), (b, 6.3)], [[0, 1, 2]]) for z, sg in ((7.0, -1), (40.0, 1))]
with obj('inroof', room='hall', layer='Ground', col='none'):
    inner_roof(NX0, NX1, 12.0, 39.7, EAVE, RIDGE, 'boards_dark', OX)
    for a, b in ((X0, NX0), (X1, NX1)): s = 1 if a < b else -1; quad('boards_dark', (a, AIS, 12), (b, GIR, 12), (b, GIR, 39.7), (a, AIS, 39.7), (s * (GIR - AIS), -abs(b - a), 0), [(12, 0), (12, 3.4), (39.7, 3.4), (39.7, 0)]); [St.geo.add(OX if z < 20 else 'blk_plaster', [(a, AIS, z), (b, AIS, z), (b, GIR, z)], [(0, 0, sg)] * 3, [(a, AIS), (b, AIS), (b, GIR)], [[0, 1, 2]]) for z, sg in ((12.0, 1), (39.7, -1))]
    quad('p_ox', (NX0, 0, 12), (NX0, 0, 12), (NX0, 0, 12), (NX0, 0, 12), (1, 0, 0)) if False else None
St.room = 'hall'; COLZ = [12.25 + i * 4.5 for i in range(7)]; RC, GD = dyed('rivcol', p_x='p_ox'), dyed('girder', p_x='p_ox')
for z in COLZ:
    for x in (NX0, NX1): put(RC, x, 0, min(z, 39.4), 0, (1, 5.25 / 5.5, 1), room='hall')
    with obj('truss', col='none'): steel_truss(NX0 + .02, NX1 - .02, min(z, 39.5), EAVE - .1, RIDGE - .14, 'p_ox', 4, 7.55, .085)
    with obj('aislebeam', col='none'):
        for a, b in ((X0, NX0), (X1, NX1)): beam('p_ox', (a, AIS - .12, min(z, 39.5)), (b, GIR - .2, min(z, 39.5)), .10, .18)
for z in COLZ[:6] + [37.45]:
    for x in (NX0, NX1): put(GD, x, 5.80, min(z + 2.25, 37.45), 0, room='hall', col='none')
print('steel'); redraw()
# ================================================================ outside
St.room = 'outside'
with obj('dress', room='outside', col='none'):
    for x in (-6.8, NX0 - .45, NX1 + .45, 10.8): box(BK, x, -.12, 6.93, .42, 5.9 if abs(x) > 6.7 and x != NX1 + .45 else 8.9, .16, .004)
    for y, a, b in ((3.35, -7, 11), (5.4, NX0 - .5, NX1 + .5)): moulding('stone_base', [(0, 0), (.10, .03), (.10, .16), (0, .22)], [(a, 7.0), (b, 7.0)], y, False, -1)
    box('stone_base', 2, -.12, 6.95, 18.0, .62, .12, .01); box('conc', -3, -.13, 6.5, 2.4, .125, .9, .01); [tube('zinc', [(x, 5.25, 6.9), (x, 0, 6.9)], .05, 12) for x in (-6.45, 10.45)]
    for z in np.linspace(9.4, 25.8, 5): box(BK, 11.07, -.12, z, .16, 5.3, .40, .004)
    for i in range(9): x = -2.8 + i * 1.2; box(BK, x, 8.48, 6.94, .45, .22, .12, .004)
    box('p_ox', 12.6, 3.15, 25.9, 2.7, .10, .3, .006); box('conc', 12.6, -.13, 25.6, 2.6, .125, .8, .01)
with obj('name', room='sign', col='none'):
    with at(2.0, 4.05, 6.86): letters('Kulttempel', 'frak', 1.05, 'L.sign.2900', .09, 'p_ox')
    with at(2.0, 3.9, 6.9): box('iron', 0, 0, .04, 8.0, .04, .06, .004)
sign('glueck', 6.9, .98, 6.996, (0, 0, -1), .001) if False else None; sign('safety', 12.6, 3.45, 25.994, (0, 0, -1), 1.3); sign('poster4', -1.35, 1.6, 6.99, (0, 0, -1), .5, 1)
light('letters', 'point', 2, 4.6, 5.9, 'sign', 2600, 2900, 9)
with at(-3.0, 2.85, 7.0): walllamp('bulkhead', 0, 0, 'court', 2200, 2700, 7, out=.5)
with at(12.6, 3.55 + .35, 26.0): walllamp('bulkhead', 0, 0, 'court', 4500, 3600, 11, out=.6)
with at(14.9, 2.6, 26.0): walllamp('bulkhead', 0, 0, 'court', 1500, 2700, 6, out=.5)
print('outside'); redraw()
# ================================================================ the pub in front: tickets, coffee, the buy-out
view((-3.6, 1.65, 11.2), (5, 1.1, 8.6), 17); St.room = 'resto'
with on('resto', 'E', 9.72):
    bar_set(3.3, 'wood_dark', 'wood_counter', 'bar', 'bar', back='shelves', pend='pendant', pendy=1.85, taps=1, workers=1, n=4, stools=3, k=2500, seed=3, panel='frames', fridge=True, only='coffee beer water snack', lum=900)
    things([('CashRegister_01', 0, 0, 0)][:0]); put('espresso', -1.1, .90, -.32, 0, .85, col='none'); sign('menu', .95, 2.35, -.03, (0, 0, -1), .55)
with obj('pubbeams', col='none'): [box('wood_dark', x, 2.86, 9.5, .18, .24, 4.4, .006) for x in (-2.2, .1, 2.4, 4.7)]; moulding('wood_dark', [(0, 0), (.035, .01), (.035, .06), (0, .08)], [(-4.45, 7.3), (6.9, 7.3), (6.9, 11.7), (-4.45, 11.7)], 1.35, True, 1)
zone('bar', 3.7, 6.9, -.1, 3, 7.3, 11.7, 'small'); CH = ['chair_cafe', 'chair_cafe2', 'chair_cafe3']
dining(1.0, 8.22, 0, 6, 'table_long', chairs=CH, seed=1); dining(1.0, 10.78, 0, 6, 'table_long', chairs=CH, seed=2)
things([('barrel_table', 3.65, 7.75, 0), ('barrel_table', -.95, 9.5, 0)][:1], 0, col='box', room='resto')
with on('resto', 'N', -1.0): put('small_wooden_table_01', 0, 0, -.28, 0, (1.1, 1.5, 1)); things([('plastic_thermos', -.3, -.25, 0, .80), ('mugs', .05, -.25, 0, .80), ('plate', .35, -.3, 0, .80), ('hamburger_buns', .35, -.3, 10, .82)]); [spot('resto', x, 0, -.95, 0, 'stand', 'breakfast lunch dinner coffee snack hang meeting') for x in (-.4, .3)]
with obj('pubwall', col='none'):
    sign('cater', -1.0, 1.75, 11.695, (0, 0, -1), .36); sign('uwe', -1.0, 1.42, 11.695, (0, 0, -1), .4, 2); sign('glueck', 2.5, 2.3, 11.695, (0, 0, -1), 1.5); sign('box', -4.445, 2.2, 8.3, (1, 0, 0), .95); sign('wifi', -.45, 1.75, 11.695, (0, 0, -1), .22); sign('hall', -3.0, 2.62, 11.695, (0, 0, -1), .6)
    for i in range(7): x = .1 + i * .62; box('wood_dark', x, 1.62 + (i % 2) * .1, 11.68, .36, .28, .02, .003); sign('poster%d' % (i % 6), x, 1.76 + (i % 2) * .1, 11.668, (0, 0, -1), .17, 0, .001)
    box('oak', 4.9, 1.9, 11.6, 1.5, .03, .18, .004); [lathe('brass', [(.05, 0), (.05, .02), (.015, .04), (.012, .1), (.05, .16), (.06, .26), (.055, .26)], 4.3 + i * .24, 1.93, 11.6, 14) for i in range(6)]
put('dartboard', 5.6, 1.5, 11.66, 0, room='resto', col='none'); put('Television_01', 6.45, 2.25, 7.65, 215, room='resto', col='none'); put('drawer_cabinet', 5.55, 0, 11.4, 0, (.9, .5, .9), room='resto')
for x, z in ((1.0, 8.3), (1.0, 10.7), (-3.0, 9.5)): lamp('pendant' if x > 0 else 'globe', x, 2.0 if x > 0 else 3.09, z, 'resto', 1300, 2500, 5.5, drop=.12 if x > 0 else .95, shadow=z < 9)
guards(-3.0, 7.0, -1, 2.4); put('exit', -3.0, 2.72, 7.36, 180, room='resto', col='none')
St.room = 'box'
with on('box', 'E', 8.3):
    with obj('boxcounter'): box('wood_dark', 0, .72, -.22, 1.8, .05, .5, .006)
    things([('metal_toolbox', -.55, -.22, 0), ('laptop_mail', .1, -.25, 0), ('clipboard', .55, -.25, 10)], .77); [(put('SchoolChair_01', x, 0, -.95, 175, .9, col='none'), spot('box', x, 0, -.92, 0, 'sit', 'tickets' if x < 0 else '', (x, 1.4, 2))) for x in (-.45, .45)]
lamp('bulb', -5.6, 2.695, 8.3, 'box', 800, 2700, 4, drop=.65)
St.room = 'kitchen'
with on('kitchen', 'W', 10.75): put('kit_table', -.2, 0, -.37, 0); put('vintage_microwave', -.5, .91, -.36, 0, .62, col='none'); things([('plastic_thermos', .1, -.3, 0), ('hamburger_buns', .3, -.4, 0), ('wooden_cutting_board', .32, -.4, 0)], .91)
with on('kitchen', 'N', -5.6): put('sink', .1, .86, 0, 0, (1.2, 1, 1)); put('tap', .1, .86, -.08, 0, col='none', kind='tap', args=dict(sound='tap', seconds=6, what='tap'))
spot('kitchen', -5.55, 0, 10.5, -90, 'work', 'cook'); spot('kitchen', -5.5, 0, 11.05, 0, 'work', ''); lamp('batten', -5.6, 2.695, 10.6, 'kitchen', 1300, 3900, 4.5)
St.room = 'wc_public'
with on('wc_public', 'E', 9.35): [stall((i - 1) * .95 - .25, .95, 1.5, 'p_ox', 2.0, 'wc_public', True, i == 0, 7, 70 + i, i == 2) for i in range(3)]
with on('wc_public', 'W', 10.0): urinals(0, 3, .7)
with on('wc_public', 'S', 7.9): basins(0, 2, .7)
lamp('batten', 8.6, 2.695, 9.4, 'wc', 1500, 3700, 6)
print('pub'); redraw()
# ================================================================ the nave
view((2, 1.65, 14), (2, 3, 34), 18); mats(dict(corten_panel=_t('rust_coarse_01', 1.4, (.62, .46, .38), (.05, .5))))
stage_set(XC, 33.2, 10.0, 6.5, 1.1, 0, 4.0, 7.5, mon=-1, pa=5.0 + .75, rear=39.35, stick=12, front='blk_ply', truss=10.4, bright=1.8, legw=1.6)
with obj('wingdeck', room='wings', layer='Ground'):
    plate('blk_ply', [(X0, 33.2), (-3, 33.2), (-3, 39.7), (X0, 39.7)], 1.1); quad('blk_ply', (X0, 0, 33.2), (-3, 0, 33.2), (-3, 1.1, 33.2), (X0, 1.1, 33.2), (0, 0, -1)); plate('blk_ply', [(7, 35.95), (X1, 35.95), (X1, 39.7), (7, 39.7)], 1.1); quad('blk_ply', (7, 0, 35.95), (X1, 0, 35.95), (X1, 1.1, 35.95), (7, 1.1, 35.95), (0, 0, -1))
    with at(9.3, 0, 33.55): ramp(2.4, 1.1, 2.4, 'blk_ply', rails=(-1,))
    with at(-5.9, 0, 31.8): stair(1.0, 5, .22, .28, 'blk_ply', nose='alu', rails=(1,))
with obj('blacks', room='hall', col='none'):
    for a, b, y in (((X0 + .05, 31.6), (-5.0, 31.6), 4.9), ((-5.0, 33.1), (-3.2, 33.1), 5.0), ((7.45, 30.75), (X1 - .05, 30.75), 4.9), ((7.1, 33.25), (7.9, 33.25), 5.0)): curtain('velvet', a, b, .02 if a[1] < 33 else 1.12, y, .2, .05, int(a[1] * 3) % 9, 6); tube('blk_metal', [(a[0], y + .03, a[1]), (b[0], y + .03, b[1])], .02, 10)
with obj('blackbox', room='hall', col='box'): box('void', 9.0, 0, 30.78, 3.0, 2.3, .03, 0)
with obj('blackbox', room='hall', col='box'): box('void', -4.1, .3, 33.14, 1.7, 2.6, .03, 0)
for i in range(10): put('barrier', -2.5 + i, 0, 31.85, 0, room='hall')
# the cross
with obj('cross', room='hall', col='none'):
    for w_, k in ((.0, 0), (.22, 0)):
        a, b, c, d, e = .22 + w_, .95 + w_ * .5, 1.35 + w_ * .5, .22 + w_, .45
        P = [(-a, -c), (a, -c), (a, e - d), (b, e - d), (b, e + d), (a, e + d), (a, c), (-a, c), (-a, e + d), (-b, e + d), (-b, e - d), (-a, e - d), (-a, -c)]; tube('L.neon.0' if k == 0 and w_ == 0 else 'L.neon.4', [(XC + x, 6.75 + y, 12.20) for x, y in P], .022, 10, .05)
    [tube('blk_metal', [(XC + x, 6.75 + y, 12.02), (XC + x, 6.75 + y, 12.2)], .012, 6) for x, y in ((-.4, -1.4), (.4, -1.4), (-1, .45), (1, .45), (0, 1.4))]; tube('rubber', [(XC, 8.1, 12.1), (XC + .1, 8.25, 12.05), (XC + 5, 8.2, 12.05)], .012, 7, .1)
light('cross', 'point', XC, 6.6, 13.4, 'neon', 900, 2000, 9, room='hall', colour=(1, .22, .10)); sign('glueck', XC, 4.55, 12.004, (0, 0, 1), 4.2); sign('neon', XC + 1.9, 5.55, 12.004, (0, 0, 1), .42, -2)
stains([(-2.8, 6.8, 13, 31)], 60, 8, .002, (.2, 1.0)); mess([(-3.0, 7.0, 16, 31)], 22)
with obj('plates', room='hall', col='none', shadow=False): [box('blk_metal', x, .0, z, 1.45, .006, 1.45, .002) for x, z in ((-.7, 15.0), (.8, 15.0), (4.6, 24.2), (-1.5, 27.3))]; [quad(m, (x + a, .003, 12), (x + b, .003, 12), (x + b, .003, 30.6), (x + a, .003, 30.6), (0, 1, 0)) for x in (-5.4, -4.75) for m, a, b in (('rubber', -.06, -.025), ('steel', -.025, .025), ('rubber', .025, .06))]
put('lore', -5.08, 0, 19.7, 0, 1.0, room='hall', col='box'); [put(k, -5.08 + dx, 1.0, 19.7 + dz, r, room='hall', col='none', rx=20) for k, dx, dz, r in (('trashbag_0', .1, .3, 0), ('trashbag_0', -.1, -.3, 90))]
with at(XC, 0, 19.4): foh_set(3.6, 2.1, .3, 'velvet')
with on('hall', 'W', 15.4): merch_set(3.6, lampy=2.6)
with on('hall', 'E', 16.9):
    bar_set(5.6, 'corten_panel', 'steel', back='shelves', backmat='iron', pend='shade', pendy=2.2, taps=3, workers=3, n=9, k=2600, seed=11, foot='iron', panel='steel', h=1.1)
    sign('drinks', 2.1, 2.55, -.004, (0, 0, -1), .7); sign('ears', -1.9, 2.75, -.004, (0, 0, -1), .8)
zone('hallbar', 7.4, X1, -.1, 3, 13.4, 20.2, 'hall')
with obj('aislewall', room='hall', col='none', shadow=False): [sign('poster%d' % (i % 6), X0 + .004, 1.8, z, (1, 0, 0), .52, r) for i, z, r in ((0, 18.0, 1), (1, 21.6, -1), (2, 22.25, 1), (3, 26.8, 0), (4, 27.45, 1))]; sign('safety', X0 + .004, 3.0, 22.6, (1, 0, 0), 1.8); sign('way', X1 - .004, 2.5, 29.6, (-1, 0, 0), .5); sign('locker', X1 - .004, 1.7, 22.0, (-1, 0, 0), .3, 2); stick_wall((X1 - .002, 21), (X1 - .002, 30), .8, 2.0, 50, 1, seed=14, scr=8, clump=6)
for z in (24.6, 26.8, 29.0): put('locker3', X1 - .26, 0, z, 90, room='hall')
for z in (22.6, 25.0, 27.4, 29.6): put('bench_wood', -6.2, 0, z, 90, room='hall'); [spot('tiers', -6.15, 0, z + d, 90, 'sit', '', (2, 2.4, 34)) for d in (-.45, .45)]
lk = (XC, 2.4, 34.5); q = random.Random(9)
for x, z in ((-1.6, 16.4), (.6, 16.9), (3.4, 16.6), (5.4, 17.0), (-1.4, 19.0), (5.6, 19.6), (-.8, 21.8), (1.2, 22.4), (3.2, 22.0), (5.2, 22.6)): spot('tiers', x, 0, z, q.uniform(-10, 10), 'stand', '', lk)
pit_spots(-2.3, 6.3, 25.0, 30.8, 20, 0, lk); zone('pit', NX0, NX1, -.2, 5, 24.0, 33.2, 'hall'); zone('tiers', X0, NX1, -.2, 5, 12, 24.0, 'hall'); zone('tiers', X0, NX0, -.2, 5, 24.0, 31.5, 'hall')
crowd((-2.7, 6.7, 27.6, 31.4, 0, True, 0), (-2.7, 6.7, 21.4, 27.6, 0, False, .3), (-6.2, -3.7, 23.0, 30.6, 0, False, .7), (4.4, 7.2, 16.5, 21.4, 0, False, .8)); Plan.site.update(crowdDoor=[-3.0, 0, 12.8], echo='church')
for z in (15.5, 21.2, 27.0):
    for x in (-.4, 4.4): put(relit('shade_x', 'hall_work', 4200), x, 7.4, z, 0, 2.0, room='hall', col='none')
    light('hall_work', 'point', XC, 6.0, z, 'hall_work', 15000, 4200, 16)
light('hall_work_s', 'spot', XC, 7.0, 23, 'hall_work', 22000, 4200, 20, (0, -1, .05), angle=150, inner=90, shadow=True)
for z in COLZ[:5]:
    for x, s in ((NX0, 1), (NX1, -1)):
        with at(x + s * .155, 3.3, z, -90 if s > 0 else 90): walllamp('bulkhead', 0, 0, 'hall_house', 1000, 2200, 7, out=.4)
for z in (14.5, 23.5, 28.0): put(relit('batten_x', 'hall_work', 4200), -5.2, 4.75, z, 90, room='hall', col='none'); put(relit('batten_x', 'hall_work', 4200), 9.2, 4.75, z, 90, room='hall', col='none')
put('exit', -3.0, 2.55, 12.06, 180, room='hall', col='none'); put('extinguisher', -4.3, 0, 12.25, 180, room='hall', col='none'); put('hosereel', X0 + .01, 1.4, 28.4, -90, room='hall', col='none')
for x, y, z, ry, p in ((-4.6, 1.1, 37.4, 100, 'stand'), (-5.4, 1.1, 36.0, 95, 'lean'), (8.2, 1.1, 37.0, 260, 'stand'), (9.6, 1.1, 38.2, 250, 'lean'), (8.0, 0, 32.2, 250, 'stand')): spot('wings', x, y, z, ry, p, '', (XC, 2.6, 36))
zone('wings', X0, -3, -.1, 5, 31.6, 39.7, 'hall'); zone('wings', 7, X1, -.1, 5, 30.8, 39.7, 'hall')
with at(0, 1.1, 0): cases([('case_long', -5.6, 39.2, 0, 2), ('case_cube', -4.4, 39.2, 0, 2), ('case_long', 9.6, 39.25, 0, 3), ('case_tall', 10.15, 37.0, 90, 1)], 'wings'); things([('rack', -6.2, 34.2, -90), ('case_red', 7.8, 39.2, 0)], 0, col='box', room='wings'); things([('towels', -6.2, 34.2, 0, 1.04), ('waterpack', 7.8, 39.2, 5, .83)], 0, room='wings')
for x in (-4.8, 8.8): put('batten_stage_work', x, 4.6, 36, 90, room='wings', col='none'); light('wing_work', 'point', x, 4.2, 35.6, 'stage_work', 1800, 4300, 7, room='wings'); light('wing_b', 'point', x, 3.0, 36, 'running', 110, 6000, 5, room='wings', colour=(.12, .25, 1))
print('nave'); redraw()
# ================================================================ backstage
view((12.6, 1.65, 26.8), (12.6, 1.6, 33), 17); St.room = 'bay'
for z in (28, 31.6): put(relit('batten_x', 'bay', 3800), 12.6, 4.28, z, 90, room='bay', col='none')
light('bay', 'point', 12.6, 3.7, 29.8, 'bay', 3000, 3800, 8, shadow=True); cases([('case_long', 11.7, 29.4, 90, 2), ('case_cube', 13.5, 33.1, 0, 2)], 'bay'); things([('keg', 13.55, 27.0, 0), ('keg', 13.55, 27.45, 0), ('keg', 13.55, 27.2, 0, .62), ('crate_red', 13.6, 30.2, 90), ('crate_red', 13.6, 30.2, 86, .285), ('hand_truck', 11.65, 27.6, -90)], 0, col='box', room='bay')
for x, z, ry, p in ((12.2, 27.0, 0, 'stand'), (13.6, 31.4, -90, 'lean'), (12.8, 32.6, 180, 'stand'), (12.5, 30.6, 200, 'stand'), (13.6, 29.5, -90, 'lean')): spot('stairs', x, 0, z, ry, p)
with obj('baywall', room='bay', col='none', shadow=False): sign('stage_l', 11.304, 1.9, 30.5, (1, 0, 0), .4); sign('safety', 13.896, 3.0, 29.8, (-1, 0, 0), 1.6); sign('day', 13.896, 1.62, 31.9, (-1, 0, 0), .22); stick_wall((13.898, 26.5), (13.898, 33.4), 1.3, 2.3, 34, 1, seed=23, scr=6, clump=5, holes=[(1.5, 2.7, 0, 2.3)])
St.room = 'corridor'
for z in (27.6, 31.0, 34.6, 38.2): put(relit('batten_x', 'corridor', 3600), 14.9, 2.895, z, 90, room='corridor', col='none')
for z in (28.8, 33.4, 37.8): light('corridor', 'point', 14.9, 2.6, z, 'corridor', 1400, 3600, 6, shadow=z == 33.4)
with obj('corwall', col='none', shadow=False):
    [sign('poster%d' % i, 14.204, 1.75, z, (1, 0, 0), .5, r) for i, z, r in ((5, 30.6, 1), (0, 31.3, -1), (3, 32.6, 1), (2, 36.2, -1))]; sign('glueck', 14.9, 2.25, 39.696, (0, 0, -1), 1.1); sign('kaue', 14.204, 2.35, 34.6, (1, 0, 0), .8); stick_wall((14.202, 29.4), (14.202, 38.4), 1.3, 2.3, 60, -1, seed=24, scr=10, clump=7, holes=[(4.7, 5.7, 0, 2.3)]); sign('stage_l', 14.204, 1.65, 27.7, (1, 0, 0), .3); sign('evac', 15.596, 1.65, 33.0, (-1, 0, 0), .34); conduit('p_ox', [(14.3, 2.75, 26.4), (14.3, 2.75, 39.6)], .035, 1.8); conduit('grey_paint', [(14.42, 2.78, 26.4), (14.42, 2.78, 39.6)], .025, 1.8)
for x, z, ry, p in ((14.45, 30.0, 90, 'lean'), (15.35, 31.8, -90, 'lean'), (14.5, 33.0, 90, 'lean'), (15.2, 35.4, 180, 'stand'), (14.5, 37.4, 90, 'lean'), (15.0, 38.9, 200, 'stand')): spot('corridor', x, 0, z, ry, p)
put('extinguisher', 15.4, 0, 29.6, 90, room='corridor', col='none'); put('exit', 14.9, 2.6, 26.36, 180, room='corridor', col='none')
# the miners' washroom: three showers in a row and the clothes on their chains
St.room = 'shower'; view((13.6, 1.65, 37.6), (12, 2.2, 34), 15)
with obj('kauetiles', layer='Prop', col='none'): [box('tile_green', *p) for p in ((11.306, 2.0, 35.925, .012, .16, 4.35), (14.044, 2.0, 36.6, .012, .16, 3.0))]; box('tile_white', 12.1, 0, 35.2, 1.55, 2.0, .10, .004); box('tile_white', 12.1, 0, 36.6, 1.55, 2.0, .10, .004)
for i, z in enumerate((34.45, 35.9, 37.3)):
    with on('shower', 'W', z): shower_set(0, 1.0, .95, 'none')
q = random.Random(5)
for i in range(15):
    x = 11.65 + (i % 3) * .62; z = 34.1 + (i // 3) * .82; y = q.uniform(3.0, 3.9); put('kaue_hook', x, y, z, q.uniform(0, 90), col='none'); tube('steel', [(x, y, z), (x, 4.33, z)], .005, 5); tube('steel', [(x, 4.33, z), (13.95, 4.33, z + .05 * (i % 3)), (13.98, 1.35, z + .05 * (i % 3))], .004, 5, .04)
    for k in range(q.choice([1, 2, 2, 3])): a = q.choice([0, 1.57, 3.14, 4.71]); put(q.choice(['shirt_grey', 'shirt_plain', 'towel_hung', 'shirt_grey', 'towel_hung_b']), x + .2 * math.cos(a), y - .36, z + .2 * math.sin(a), q.uniform(0, 360), (.75, 1, 2), col='none')
with obj('chainrail', col='none'): box('iron', 13.99, 1.28, 36.3, .05, .06, 3.4, .004); [box('brass', 13.96, 1.18, 34.75 + i * .22, .02, .09, .05, .004) for i in range(15)]
with on('shower', 'N', 13.3): put('bench_wood', -.0, 0, -.22, 0, (.7, 1, 1)); put('towels', .2, .45, -.22, 90, col='none')
for z in (34.8, 37.0): put(relit('bulkhead_x', 'shower', 3400), 14.03, 2.55, z, 90, room='shower', col='none'); light('shower', 'point', 13.3, 2.7, z, 'shower', 1500, 3400, 5.5)
sign('kaue', 12.4, 2.75, 38.094, (0, 0, -1), 1.3); sign('locker', 13.4, 1.6, 38.094, (0, 0, -1), .001)
St.room = 'wc_back'
with on('wc_back', 'W', 39.0): put('wc', 0, 0, -.34, 0, col='box'); spot('wc_back', 0, 0, -1.0, 0, 'stand', 'toilet')
with on('wc_back', 'S', 13.2): put('sink', 0, .86, 0, 0, (.8, 1, .75)); put('tap', 0, .86, -.06, 0, (.9, .9, .9), col='none', kind='tap', args=dict(sound='tap', seconds=6, what='tap')); spot('wc_back', 0, 0, -.62, 0, 'stand', 'wash_face')
with obj('wcb', col='none', shadow=False): stick_wall((11.4, 39.698), (13.9, 39.698), .9, 2.2, 34, -1, seed=83, scr=16, clump=4)
lamp('bulb', 12.6, 2.695, 39.0, 'wc_back', 800, 2800, 4, drop=.65)
with on('office', 'E', 27.9): office_set(2.0, 2)
with on('office', 'N', 17.4): put('foldtable', 0, 0, -.38, 0, (.85, 1, .8)); things([('printer', -.4, -.38, 0), ('chargers', .25, -.32, 0), ('medical_box', .45, -.55, 0)], .75); put('dining_chair_02', 0, 0, -1.0, 175, col='none'); spot('office', 0, 0, -.98, 0, 'sit', 'laptop settle')
spot('office', 16.5, 0, 27.0, 60, 'stand'); lamp('batten', 17.2, 2.795, 27.6, 'office', 1700, 3800, 5, shadow=True)
St.room = 'dressing'; view((16.0, 1.65, 34.9), (18.3, .9, 30), 16)
with on('dressing', 'S', 17.4): mirror_table(0, 2.4, 2)
with on('dressing', 'E', 32.4): sofa('sofa_03', -.9 + .0, -.52, 0, 3, s=.84); sofa('sofa_02', 1.35, -.46, 0, 2, s=.88)
with on('dressing', 'W', 32.3): [put('locker3', -.46 + i * .92, 0, -.25, 0) for i in range(2)]; sofa('ArmChair_01', 1.95, -.5, 0, 1, s=.85)
with on('dressing', 'N', 17.0): snack_table(-.1, 2.0, seed=31); put('fridge_small', 1.25, 0, -.32, 0)
put('WoodenTable_01', 17.0, 0, 32.0, 90, (.75, .85, .8), room='dressing'); coffee_mess(17.0, 32.0, size('WoodenTable_01')[1] * .85, 8, 6, .3); sign('locker', 15.765 + .5, 1.98, 32.6, (1, 0, 0), .001)
for x, z, ry, o in ((16.9, 34.05, 0, 'snack water beer coffee'), (17.6, 34.05, 0, 'water beer snack coffee'), (16.35, 31.0, 40, 'warmup stretch call_home')): spot('dressing', x, 0, z, ry, 'stand', o)
for z in (30.9, 33.4): put(relit('pendant_x', 'dressing', 2600), 17.1, 1.90, z, 0, room='dressing', col='none'); light('dressing', 'point', 17.1, 1.82, z, 'dressing', 1300, 2600, 5, shadow=z < 32)
with obj('drw', col='none', shadow=False): stick_wall((18.69, 29.6), (18.69, 35.0), 1.2, 1.5, 12, 1, seed=42, clump=3); sign('day2', 15.754, 1.6, 29.65, (1, 0, 0), .2); sign('poster1', 15.754, 1.75, 34.9, (1, 0, 0), .001); hooks(0, 1) if False else None
St.room = 'dressing2'
with on('dressing2', 'N', 17.2): mirror_table(0, 2.2, 1, 'dressing2', kind='plain', lum=600, place='dressing2')
with on('dressing2', 'E', 37.3): sofa('sofa_02', 0, -.46, 0, 2, 'dressing2', .92)
with on('dressing2', 'S', 17.3): snack_table(0, 1.7, seed=33)
with on('dressing2', 'W', 38.2): put('locker3', .3, 0, -.25, 0); put('SchoolChair_01', -.75, 0, -.5, 0, col='none'); spot('dressing2', -.75, 0, -.5, 180, 'sit')
things([('plastic_monobloc_chair_01', 16.5, 37.4, -60), ('barrel_table', 17.1, 38.1, 0, 0, (.8, .6, .8))], 0, col='box', room='dressing2'); spot('dressing2', 16.55, 0, 37.4, 120, 'sit'); spot('dressing2', 16.4, 0, 36.3, 160, 'stand'); lamp('bulb', 17.1, 2.795, 37.4, 'dressing2', 1300, 2700, 5.5, drop=.65, shadow=True)
finish_site()
V_ = [((XC, 1.65, 13.2), (XC, 3.2, 34)), ((XC, 2.75, 36.5), (XC, 3.6, 13)), ((6.0, 1.65, 29.5), (-5.5, 2.4, 17)), ((-2.0, 1.65, 21.5), (9.6, 1.5, 15.6)), ((-3.8, 1.65, 11.0), (5.5, 1.0, 8.6)), ((6.2, 1.65, 7.7), (-3.8, 1.2, 11.2)), ((14.9, 1.65, 26.9), (14.9, 1.4, 39)), ((13.7, 1.65, 37.7), (11.7, 2.3, 33.9)), ((16.1, 1.65, 34.6), (18.2, .8, 30)), ((12.6, 1.65, 26.7), (12.4, 1.8, 33.4)), ((2, 1.7, -5), (2, 4.4, 7)), ((21, 1.7, 14), (13, 2.8, 27)), ((9.3, 1.65, 31.2), (7.6, 1.8, 38)), ((16.2, 1.65, 38.9), (18.2, .8, 35.6)), ((8.5, 1.65, 11.3), (9.6, 1.1, 7.6)), ((-6.2, 1.65, 13.2), (-5, 1.5, 30))]
shots('oberhausen', V_)
looks(*[(s, m, *V_[i]) for s, m, i in (('work', 690, 0), ('doors', 1160, 0), ('show', 1290, 1), ('work', 690, 2), ('doors', 1160, 3), ('work', 690, 4), ('doors', 1160, 5), ('work', 690, 6), ('work', 690, 7), ('doors', 1160, 8), ('work', 690, 9), ('work', 690, 10), ('doors', 1200, 10), ('work', 690, 11), ('work', 690, 12), ('doors', 1160, 13), ('doors', 1160, 14), ('doors', 1160, 15))])
