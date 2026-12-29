"""Arena, Vienna: a hall of raw red brick with a row of slender iron columns down both sides, wooden rafters over them, tall arched windows, a raised floor for standing at the back and a bar that runs along the whole left wall. In the yard the walls are painted house-high. Behind: a loading aisle, a canteen where they remember what you do not eat, an office with two desks and a printer that works, three showers."""
view((1, 1.65, 24), (1, 3.4, 44), 18); X0, X1, Z1_, XC = -8.6, 10.6, 47.7, 1.0; C0, C1 = -5.2, 7.2; EA, RI = 8.4, 12.6; UP_ = 3.1; RB, OB, TI = 'brick_raw', 'brick_arena', 'timber'
mats(dict(brick_raw=_t('red_bricks_04', 1.8, (1.16, .82, .70), (0, .35)), brick_arena=_t('red_bricks_04', 1.8, (.98, .66, .56), (0, .35)), brick_dark2=_t('red_bricks_04', 1.8, (.42, .30, .27), (0, .4))))
with part('gusscol'):                                                            # a cast-iron column, 6.2 high, flat plate on its head
    lathe('blk_metal', [(.21, 0), (.21, .06), (.17, .09), (.19, .14), (.15, .20), (.115, .30), (.105, 1.0), (.10, 3.0), (.092, 5.3), (.12, 5.34), (.12, 5.40), (.095, 5.44), (.13, 5.62), (.20, 5.76), (.22, 5.80)], 0, 0, 0, 28, sharp=50); box('blk_metal', 0, 5.80, 0, .46, .06, .46, .01)
    [box('blk_metal', math.cos(a) * .27, 5.40, math.sin(a) * .27, .03 if abs(math.cos(a)) < .5 else .34, .42, .03 if abs(math.cos(a)) > .5 else .34, .006) for a in (0, 1.5708, 3.1416, 4.7124)]
# ---- plan
room('foyer', X0, 5.4, 14.4, 17.7, 0, 3.5, dict(W=RB, E='p_cream', S=RB, N='p_cream'), 'tile_red', 'boards_white', None, ('p_green', 1.4), .5, '', 'corridor', ev=.15)
room('wc_public', 5.65, X1, 14.4, 17.7, 0, 3.0, dict(W='tile_white', E='tile_white', S='tile_white', N='tile_green'), 'tile_floor', 'ceil_white', None, None, .55, 'wc_public', 'small', .3, 'p_green')
room('hall', X0, X1, 18.1, Z1_, 0, EA, dict(W=RB, E=RB, S=RB, N='blk_brick'), 'conc_polish', None, None, None, .34, '', 'hall', ev=.05, top=True)
room('load', 11.4, 14.0, 34.4, Z1_, 0, 5.65, 'brick_white', None, 'charcoal', None, ('p_grey', 1.3), .45, 'stairs', 'corridor', ev=.15)
CR = 'p_cream'
room('corridor', 14.2, 20.6, 34.4, 38.4, 0, 2.75, CR, 'tile_red', None, None, ('p_green', 1.3), .55, 'corridor', 'corridor', ev=.15)
room('corridor', 14.2, 15.8, 38.6, 45.3, 0, 2.75, CR, 'tile_red', 'ceil_white', None, ('p_green', 1.3), .55, 'corridor', 'corridor', ev=.15, name='corridor_b')
room('wc_back', 14.2, 15.8, 45.5, Z1_, 0, 2.6, 'tile_white', 'tile_floor', 'ceil_white', None, None, .6, 'wc_back', 'small', .8)
room('resto', 16.0, 20.6, 38.6, 43.7, 0, 2.75, dict(W=CR, E=RB, S='p_yellow', N=CR), 'planks', 'ceil_white', None, ('timber_dark', 1.0), .5, 'resto', 'small', ev=.2)
room('kitchen', 16.0, 20.6, 43.9, Z1_, 0, 2.75, 'tile_white', 'tile_floor', 'ceil_white', None, None, .62, 'kitchen', 'small', ev=.2)
room('corridor', 14.2, 15.8, 34.4, Z1_, UP_, 5.65, CR, None, 'ceil_white', None, ('p_green', 1.3), .55, 'corridor', 'corridor', ev=.15, name='corridor_u')
room('office', 16.0, 20.6, 34.4, 36.95, UP_, 5.65, dict(W=CR, E=CR, S=RB, N=CR), 'lino_warm', 'ceil_white', 'oak', None, .55, 'office', 'small', .3, ev=.1)
room('stairtop', 16.0, 20.6, 37.1, 38.4, UP_, 5.65, CR, None, 'ceil_white', None, ('p_green', 1.3), .55, 'corridor', 'corridor', ev=.15)
room('dressing', 16.0, 20.6, 38.6, 42.4, UP_, 5.65, dict(W='p_ox', E=RB, S=CR, N='p_ox'), 'planks', 'boards_white', 'timber_dark', None, .45, 'dressing', 'small', .4, ev=.15)
room('dressing2', 16.0, 20.6, 42.6, 45.3, UP_, 5.65, dict(W='p_green', E=RB, S=CR, N=CR), 'planks', 'boards_white', 'timber_dark', None, .45, 'dressing2', 'small', .3, ev=.15)
room('shower', 16.0, 20.6, 45.5, Z1_, UP_, 5.65, 'tile_white', 'tile_floor', 'ceil_white', None, None, .62, 'shower', 'small', .8)
outer(OB, 'z', 14, -9, 11, -.15, 10, -1, 'front'); outer(OB, 'x', -9, 14, 48, -.15, 10, -1, 'side'); outer(OB, 'x', 11, 14, 34, -.15, 10, 1, 'side'); outer(OB, 'x', 11, 34, 48, 5.7, 10, 1, 'side'); outer(OB, 'z', 48, -9, 11, -.15, 10, 1, 'side')
outer(OB, 'z', 34, 11, 21, -.15, 6, -1, 'annex'); outer(OB, 'x', 21, 34, 48, -.15, 6, 1, 'annex'); outer(OB, 'z', 48, 11, 21, -.15, 6, 1, 'annex')
def tag(item, side=1, w_=.28): return lambda s, w, h: sign(item, s * w / 2, 1.6, .023 * side, (0, 0, side), w_)
door('public', 'z', 14.2, -3.0, 2.4, 2.7, 0, 'p_green', double=True, into=-1, style='port', maker=pleaf, back='p_green', en='Arena', fr='Arena', trim='blk_metal', room='outside', arch=.0) if False else door('public', 'z', 14.2, -3.0, 2.4, 2.7, 0, 'p_green', double=True, into=-1, style='port', maker=pleaf, back='p_green', en='Arena', fr='Arena', trim='blk_metal', room='outside')
door('hall', 'z', 17.9, -6.8, 2.2, 2.6, 0, 'blk_metal', double=True, into=1, style='fire', back='p_green', en='Hall', fr='La salle', trim='blk_metal', start=1, room='foyer')
door('wc', 'x', 5.525, 16.0, .95, 2.05, 0, 'p_green', into=1, hinge=0, en='Toilets', fr='Toilettes', trim='timber_dark', room='foyer', maker=pleaf, extra=lambda s, w, h: sign('wc', s * w / 2, 1.62, -.023, (0, 0, -1), .42))
door('load', 'z', 34.2, 12.7, 2.2, 3.0, 0, 'p_green', double=True, into=-1, maker=pleaf, back='iron', en='Load-in', fr='Chargement', trim='blk_metal', room='outside')
door('stage', 'x', 11.0, 45.4, 2.0, 2.7, 1.2, 'iron', double=True, into=1, style='fire', back='p_green', en='Stage', fr='Scène', trim='blk_metal', room='load', start=1)
door('backstage', 'z', 34.2, 17.0, 1.05, 2.2, 0, 'p_green', into=1, hinge=1, maker=pleaf, back='p_cream', en='Artists', fr='Artistes', trim='timber_dark', room='outside', extra=lambda s, w, h: sign('private', s * w / 2, 1.62, -.02, (0, 0, -1), .3))
door('loadin', 'x', 14.1, 36.4, 1.0, 2.1, 0, 'dark_grey', into=-1, hinge=1, style='port', en='Stage', fr='Scène', trim='timber_dark', start=1, room='corridor', extra=tag('stage_l', 1))
hole('z', 38.5, 15.0, 1.3, 0, 2.3, 'hole', 'timber_dark', step='tile_red'); hole('x', 15.9, 40.4, 1.4, 0, 2.2, 'hole', 'timber_dark', step='planks'); hole('x', 15.9, 37.75, 1.2, UP_, UP_ + 2.2, 'hole', 'timber_dark', step='lino_red')
door('wc_back', 'z', 45.4, 15.0, .82, 2.05, 0, 'p_white', into=1, hinge=1, lock='wc_back', room='corridor_b', trim='timber_dark', extra=lambda s, w, h: paper('p_both', s * w / 2, 1.6, -.023, (0, 0, -1), .15, 0))
door('kitchen', 'z', 43.8, 19.9, .9, 2.05, 0, 'p_white', into=1, hinge=1, room='resto', trim='timber_dark', en='Kitchen', fr='Cuisine', start=1, extra=tag('kitchen', -1)); hole('z', 43.8, 17.6, 2.4, 1.0, 2.1, 'hole', 'steel', step='steel')
for n_, z_, it_, m_ in (('office', 35.8, 'office', 'p_green'), ('dressing', 40.0, 'dress1', 'p_ox'), ('dressing2', 43.9, 'dress2', 'p_green'), ('shower', 46.5, 'shower', 'p_white')): door(n_, 'x', 15.9, z_, .9, 2.05, UP_, m_, into=1, hinge=0, lock=n_ if n_ != 'office' else None, start=1 if n_ == 'office' else 0, room='corridor_u', trim='timber_dark', en='Production' if n_ == 'office' else None, fr='Production' if n_ == 'office' else None, extra=tag(it_, -1))
# ---- windows
for x in (.2, 2.9): window('z', 14.2, x, 1.5, 1.0, 2.9, 'blk_metal', 3, 4, 'glass_dirty', .8, sill='lintel', reveal=RB, arch=.3)
window('z', 14.2, 8.2, 1.5, 1.8, 2.9, 'blk_metal', 3, 2, 'glass_frost', .6, sill='lintel', reveal='tile_white', arch=.3); window('z', 14.2, -6.8, 1.5, 1.0, 2.9, 'blk_metal', 3, 4, 'glass_dirty', .8, sill='lintel', reveal=RB, arch=.3)
for x, w, y0, y1 in ((1.0, 3.0, 4.9, 9.2), (-4.4, 1.7, 4.9, 7.6), (6.4, 1.7, 4.9, 7.6)): window('z', 14.2, x, w, y0, y1, 'blk_metal', 5 if w > 2 else 3, 6 if w > 2 else 4, 'glass_dirty', .4, sill='lintel', arch=.5 if w > 2 else .3, fake=True)
WZ = [22.4, 26.6, 30.8]
for z in WZ + [35.0]: window('x', -8.8, z, 1.8, 4.3, 7.6, 'blk_metal', 4, 6, 'L.sky.45', .5, sill='lintel', reveal=RB, arch=.45)
for z in WZ: window('x', 10.8, z, 1.8, 4.3, 7.6, 'blk_metal', 4, 6, 'L.sky.45', .5, sill='lintel', reveal=RB, arch=.45)
for x, w, y0, y1 in ((15.0, .9, UP_ + .9, UP_ + 2.1), (18.3, 2.4, UP_ + .8, UP_ + 2.1), (19.3, 1.3, .9, 2.1)): window('z', 34.2, x, w, y0, y1, 'blk_metal', 4 if w > 2 else 2, 2, 'glass', .8, sill='lintel', reveal=CR, arch=.12)
for z, w in ((40.0, 1.3), (42.3, 1.3), (45.9, 1.3)): window('x', 20.8, z, w, .95, 2.2, 'blk_metal', 2, 2, 'glass', .8, sill='lintel', reveal=RB if z < 44 else 'tile_white', arch=.12)
for z, w, g in ((40.5, 1.5, 'glass'), (44.0, 1.3, 'glass'), (46.6, 1.0, 'glass_frost')): window('x', 20.8, z, w, UP_ + (.9 if g == 'glass' else 1.4), UP_ + 2.1, 'blk_metal', 2, 2 if g == 'glass' else 1, g, .8, sill='lintel', reveal=RB if g == 'glass' else 'tile_white', arch=.1)
raise_walls(); trims(); windows(); print('walls'); redraw()
VO = (16.15, 20.6, 37.14, 38.36)
def holed(id_, y_, up, mat, name): r = R_(id_); obj_ = obj(name, room=id_, layer='Ground'); return r, obj_
with obj('ceiling', room='corridor', layer='Ground'): plate('ceil_white', [(14.2, 34.4), (20.6, 34.4), (20.6, 38.4), (14.2, 38.4)], 2.75, False, [[(VO[0], VO[2]), (VO[1], VO[2]), (VO[1], VO[3]), (VO[0], VO[3])]])
with obj('floor', room='corridor_u', layer='Ground'): plate('lino_red', [(14.2, 34.4), (16.16, 34.4), (16.16, Z1_), (14.2, Z1_)], UP_)
with obj('voidedge', room='corridor', col='none', layer='Ground'):
    for a, b, n in (((VO[0], VO[2]), (VO[0], VO[3]), (1, 0, 0)), ((VO[0], VO[2]), (VO[1], VO[2]), (0, 0, 1)), ((VO[0], VO[3]), (VO[1], VO[3]), (0, 0, -1))): quad('p_green', (a[0], 2.75, a[1]), (b[0], 2.75, b[1]), (b[0], UP_, b[1]), (a[0], UP_, a[1]), n)
# ================================================================ outside
pitched_roof((-9, 11, 14, 48), 10.0, 14.2, 'tiles_dark', .35, 'z', OB); flat_roof((11, 21, 34, 48), 5.75, OB, 'slate', .3, .3); St.room = 'outside'
with obj('front_dress', room='outside', col='none'):
    PX = (-8.75, -5.6, -1.2, 3.2, 7.6, 10.75)
    for x in PX: box(OB, x, -.12, 13.92, .55, 10.1, .18, .004); box('lintel', x, 9.9, 13.90, .66, .16, .24, .008)
    for y in (3.75, 9.95): moulding('lintel', [(0, 0), (.10, .03), (.12, .16), (0, .24)], [(-9, 14.0), (11, 14.0)], y, False, -1)
    for i in range(26): x = -8.6 + i * .77; box(OB, x, 9.42, 13.94, .34, .50, .13, .004)                       # the brick teeth under the edge
    box('stone_base', 1, -.12, 13.95, 20.1, .75, .11, .01); box('conc', -3, -.13, 13.4, 3.2, .125, 1.2, .01); tube('blk_metal', [(1 + .85 * math.cos(a), 11.7 + .85 * math.sin(a), 13.95) for a in np.linspace(0, 6.2832, 33)], .05, 8, 0); cyl('glass_dirty', 1, 11.7, 13.97, .82, .02, 32, 0, 'z'); [beam('blk_metal', (1 - .82 * math.cos(a), 11.7 - .82 * math.sin(a), 13.94), (1 + .82 * math.cos(a), 11.7 + .82 * math.sin(a), 13.94), .04, .04) for a in (0, .7854, 1.5708, 2.3562)]
    [tube('zinc', [(x, 9.9, 13.86), (x, 0, 13.86)], .055, 12) for x in (-8.35, 10.35)]; box('blk_metal', -3, 3.05, 13.1, 3.8, .09, 1.7, .01); [tube('blk_metal', [(-3 + s * 1.8, 3.12, 12.3), (-3 + s * 1.8, 4.3, 13.98)], .014, 8) for s in (-1, 1)]
    for z in np.arange(16.6, 33.9, 4.2): box(OB, 11.07, -.12, z - .1, .15, 10, .5, .004)
    for z in np.arange(16.6, 47.9, 4.2): box(OB, -9.07, -.12, z - .1, .15, 10, .5, .004)
with obj('name', room='sign', col='none'):
    with at(1.0, 3.98 + 5.32, 13.80): pass
    with at(-3.0, 3.18, 12.24): letters('ARENA', 'archivo', .82, 'L.sign.3000', .10, 'blk_metal', 1.1)
with obj('murals', room='outside', col='none', shadow=False): sign('mural0', 11.006, 4.6, 21.0, (1, 0, 0), 7.6, 0, .012); sign('mural1', 11.0 + 5.0, 4.3, 33.99, (0, 0, -1), .001); sign('mural1', 11.006, 4.6, 29.0, (1, 0, 0), 7.2, 0, .012); sign('no', 9.0, 7.9, 13.99, (0, 0, -1), 1.3)
light('letters', 'point', -3.0, 3.7, 11.3, 'sign', 2200, 3000, 8, room='sign'); light('canopy', 'spot', -3.0, 3.0, 13.1, 'court', 2600, 2800, 7, (0, -1, 0), angle=130, inner=50, room='court'); put(relit('bulkhead_x', 'court', 2800), -3.0, 3.045, 13.1, 0, 1.2, room='court', col='none', rx=-90)
with at(12.7, 3.6, 34.0): walllamp('bulkhead', 0, 0, 'court', 4800, 3400, 11, out=.7)
with at(17.0, 2.75, 34.0): walllamp('bulkhead', 0, 0, 'court', 1700, 2800, 7, out=.5)
for z in (21.0, 29.0):
    with at(11.0, 8.9, z, -90): walllamp('bulkhead', 0, 0, 'court', 3600, 3000, 11, out=1.4)
print('outside'); redraw()
# ================================================================ foyer
view((4.6, 1.65, 17.2), (-7, 1.4, 15), 17); St.room = 'foyer'
with obj('foyerbeams', col='none'): [box(TI, x, 3.28, 16.05, .20, .22, 3.3, .01) for x in np.arange(-7.4, 5.4, 2.1)]
with on('foyer', 'N', 2.9): merch_set(4.0, lampy=2.7)
with on('foyer', 'S', -4.95 - .3): box_set('box', 1.3, z=-.95) if False else None
with on('foyer', 'N', -2.6): box_set('box', 1.7, z=-1.0)
sign('box', -2.6, 2.72, 17.694, (0, 0, -1), .85); zone('box', -3.8, -1.4, -.1, 3.0, 15.9, 17.7, 'small')
with on('foyer', 'E', 15.0) if False else on('foyer', 'W', 16.0):
    put('number_rail', 0, 0, -.40, 0, .9, col='box'); [put(k, -.6 + j * .24, 1.4, -.44, 90 + jit(5), (.9, 1.1, 1.5), col='none') for j, k in enumerate(('shirt_grey', 'shirt_plain', 'tee3', 'shirt_grey', 'shirt_plain'))]
sign('cloak', X0 + .005, 2.5, 16.0, (1, 0, 0), .95)
with obj('foyerwall', col='none', shadow=False): sign('hall', -6.8, 2.95, 17.694, (0, 0, -1), .75); sign('ears', -4.9, 2.2, 17.694, (0, 0, -1), .5); sign('evac', -4.9, 1.62, 17.694, (0, 0, -1), .38); [sign('poster%d' % i, x, 1.85, 14.406, (0, 0, 1), .52, r) for i, x, r in ((0, -5.35, 1), (2, -1.2, -1), (4, 1.55, 0), (1, 4.4, 1))]
for x in (-6.4, -2.2, 2.0): lamp('shade', x, 3.495, 15.6, 'foyer', 1500, 2700, 6.5, drop=.55, shadow=x == -2.2)
put('exit', -3.0, 2.95, 14.46, 180, room='foyer', col='none'); put('extinguisher', -1.45, 0, 14.7, 180, room='foyer', col='none'); guards(-3.0, 14.0, -1, 3.0)
St.room = 'wc_public'
with on('wc_public', 'N', 8.7): [stall((i - 1.5) * .95, .95, 1.5, 'p_green', 2.05, 'wc_public', True, i == 2, 6, 610 + i, i == 3) for i in range(4)]
with on('wc_public', 'W', 15.0) if False else on('wc_public', 'S', 6.9): basins(0, 2, .66)
with on('wc_public', 'E', 15.2): urinals(0, 2, .7)
for x in (7.0, 9.4): lamp('batten', x, 2.995, 15.7, 'wc', 1200, 3500, 5, ry=90)
print('foyer'); redraw()
# ================================================================ the hall
view((1, 1.65, 24), (1, 3.4, 44), 18); St.room = 'hall'; COL = [20.3 + 4.2 * i for i in range(7)]; HP = 5.86
for z in COL:
    for x in (C0, C1): put('gusscol', x, 0, z, 0, room='hall')
with obj('dach', layer='Ground', col='none'): inner_roof(X0, X1, 18.1, Z1_, EA, RI, 'boards', RB)
F_ = lambda x: EA + (RI - EA) * (1 - abs(x - XC) / 9.6)
with obj('unterzug', col='none'): [(box(TI, x, HP, 32.9, .30, .38, 29.6, .012), box(TI, x, F_(x) - .52, 32.9, .22, .26, 29.6, .01)) for x in (C0, C1)]
for z in COL:
    with obj('binder', col='none'):
        for x in (C0, C1): box(TI, x, HP + .38, z, .22, F_(x) - .5 - HP - .38, .22, .01); s = 1 if x < 0 else -1; beam(TI, (x, HP + .7, z), (x + s * 1.6, 8.45, z), .16, .18); beam(TI, (x, HP + .9, z), (x - s * 1.5, F_(x - s * 1.5) - .35, z), .16, .18); [beam(TI, (x, 7.1, z), (x, HP + 1.95 + .0, z + d * 1.1), .13, .13) for d in (-1, 1)]
        beam(TI, (C0 - .4, 8.5, z), (C1 + .4, 8.5, z), .20, .30); box(TI, XC, 8.5, z, .22, RI - 8.8, .22, .01); [beam(TI, (XC, 8.75, z), (XC + s * 3.4, F_(XC + s * 3.4) - .3, z), .16, .18) for s in (-1, 1)]; [beam(TI, (XC + s * 9.55, EA - .05, z), (XC, RI - .18, z), .18, .30) for s in (-1, 1)]
        box('iron', XC, 8.30, z, .34, .5, .24, .01); [box('iron', x, HP - .02, z, .5, .06, .5, .006) for x in (C0, C1)]
with obj('tirebar', col='none'): [tube('blk_metal', [(X0, 5.2, z), (C0, 5.7, z)], .016, 7) for z in COL]; [tube('blk_metal', [(X1, 5.2, z), (C1, 5.7, z)], .016, 7) for z in COL]
with obj('pilaster', col='none'): [box(RB, x + s * .10, 0, z, .20, EA - .5, .62, .004) for z in COL for s, x in ((1, X0), (-1, X1))]; [box('lintel', x + s * .12, 5.05, z, .30, .16, .74, .008) for z in COL for s, x in ((1, X0), (-1, X1))]
# the raised floor at the back
PY, PZ = 1.2, 22.7
with obj('podest', layer='Ground', col='mesh'):
    plate('planks', [(C0 + .2, 18.1), (C1 - .2, 18.1), (C1 - .2, PZ), (C0 + .2, PZ)], PY); quad('timber_dark', (C0 + .2, 0, PZ), (C1 - .2, 0, PZ), (C1 - .2, PY, PZ), (C0 + .2, PY, PZ), (0, 0, 1)); [quad('timber_dark', (x, 0, 18.1), (x, 0, PZ), (x, PY, PZ), (x, PY, 18.1), (s, 0, 0)) for x, s in ((C0 + .2, -1), (C1 - .2, 1))]
with obj('podestrail', col='mesh'): railing('blk_metal', [(C0 + .24, 20.75), (C0 + .24, PZ - .04), (C1 - .24, PZ - .04), (C1 - .24, 20.75)], PY, 1.05, 'rails', 1.5); box(TI, XC, PY + 1.06, PZ - .04, 11.9, .05, .22, .01)
with at(C0 - 1.48, 0, 19.65, 90) if False else at(C0 + .2, 0, 19.6): pass
for x, ry in ((C0 + .2 - 1.68, -90), (C1 - .2 + 1.68, 90)):
    with at(x, 0, 19.55, -ry): stair(1.7, 6, .2, .28, 'timber_dark', nose='tape_yellow', rails=(1, -1), rail='blk_metal')
sign('schuh', C0 + .19, .7, 21.6, (-1, 0, 0), .5, 2)
# thirteen metres of bar
with on('hall', 'W', 30.4): bar_set(13.0, 'timber_dark', 'oak', panel='boards', back='shelves', backmat='blk_metal', pend='shade', pendy=1.95, drop=1.0, taps=6, workers=4, n=14, k=2600, seed=57, foot='blk_metal', h=1.1, lum=800)
with obj('barlamps', col='none'): tube('blk_metal', [(X0 + 1.86, 3.74, 23.9), (X0 + 1.86, 3.74, 36.9)], .03, 10); [tube('blk_metal', [(X0 + 1.86, 3.74, z), (X0 + .02, 4.1, z)], .018, 8) for z in (24.5, 28.7, 32.9, 36.6)]
sign('drinks', X0 + .22, 2.0, 37.1, (1, 0, 0), .62); zone('hallbar', X0, C0 - .3, -.1, 3.4, 23.4, 37.4, 'hall')
stage_set(XC, 40.2, 10.0, 7.0, 1.2, 0, 3.7, 8.2, mon=1, pa=5.75, rear=47.3, stick=14, truss=11.0, bright=1.8)
with at(XC, 0, 25.4): foh_set(4.2, 2.1, .3, 'velvet')
zone('foh', -1.6, 3.6, -.1, 4.0, 23.9, 26.9, 'hall')
with obj('wingdeck', room='wings', layer='Ground'):
    for a, b in ((X0, -4.0), (6.0, X1)): plate('blk_ply', [(a, 40.2), (b, 40.2), (b, Z1_), (a, Z1_)], 1.2); quad('blk_ply', (a, 0, 40.22), (b, 0, 40.22), (b, 1.2, 40.22), (a, 1.2, 40.22), (0, 0, -1))
    plate('blk_ply', [(X1, 44.3), (11.4, 44.3), (11.4, 46.5), (X1, 46.5)], 1.2)
    with at(-7.4, 0, 38.52): stair(1.1, 6, .2, .28, 'blk_ply', nose='alu', rails=(1, -1))
with obj('blacks', room='wings', col='none'):
    for a, b in ((-6.7, -4.2), (6.2, X1 - .2)): curtain('velvet', (a, 40.3), (b, 40.3), 1.22, 7.4, .2, .055, 7, 9)
    [tube('blk_metal', [(a, 7.43, 40.3), (b, 7.43, 40.3)], .024, 10) for a, b in ((X0, -4.1), (6.1, X1))]
with obj('wingblack', room='wings', col='box'): box('void', -5.4, 1.2, 40.33, 2.5, 2.3, .03, 0)
with obj('wingblack', room='wings', col='box'): box('void', 8.3, 1.2, 40.33, 4.4, 2.3, .03, 0)
for i in range(11): put('barrier', XC - 5.0 + i, 0, 38.8, 0, room='hall')
for z in (24.6, 27.4, 32.0, 34.8): put('bench_wood', X1 - .45, 0, z, 90, (1.5, 1, 1), room='hall'); [spot('tiers', X1 - .45, 0, z + d, 270, 'sit', '', (XC, 2.6, 43)) for d in (-.5, .5)]
for x, z in ((C0, 24.5), (C1, 24.5), (C1, 28.7), (C1, 32.9)):                     # a round table grows around every other column
    with obj('coltable', col='box'): cyl('timber_dark', x, 1.06, z, .46, .05, 32, .01); cyl('blk_metal', x, 1.0, z, .20, .06, 20)
    put('beer', x + .3, 1.11, z - .1, 0, room='hall', col='none')
with obj('hallsigns', col='none', shadow=False): sign('way', X1 - .006, 2.6, 22.9, (-1, 0, 0), .6); sign('ears', -8.3 + .2, 1.8, 18.106, (0, 0, 1), .5); sign('evac', 8.6, 1.7, 18.106, (0, 0, 1), .45); [sign('poster%d' % i, X1 - .006, 1.9, z, (-1, 0, 0), .55, r) for i, z, r in ((3, 25.9, 1), (5, 26.6, -1), (0, 30.2, 0), (2, 33.4, 1), (1, 36.2, -1))]
put('exit', -6.8, 2.85, 18.16, 180, room='hall', col='none'); put('extinguisher', -5.4, 0, 18.4, 180, room='hall', col='none'); put('hosereel', X1 - .01, 1.4, 21.0, 90, room='hall', col='none')
stains([(-5, 9.5, 23, 38)], 60, 31, .002, (.15, .9)); mess([(-5, 9.6, 23, 38)], 26); mess([(-5, 9.6, 23, 38)], 6, 5, what=('beer', 'beer2'))
lk = (XC, 2.6, 43); q = random.Random(4)
for i in range(9): spot('tiers', -3.9 + i * 1.22, PY, PZ - .5, jit(8), 'lean', '', (1, 2.2, 43))
for x, z in ((-3.4, 25.4), (5.4, 25.6), (-3.0, 28.4), (.2, 28.2), (3.4, 28.8), (6.0, 29.6), (8.4, 27.0), (8.6, 31.0)): spot('tiers', x, 0, z, q.uniform(-10, 10), 'stand', '', lk)
pit_spots(-3.4, 5.4, 32.4, 37.7, 20, 0, lk); zone('pit', C0, C1, -.2, 8, 31.8, 40.2, 'hall'); zone('tiers', C0, X1, -.2, 8, 18.1, 31.8, 'hall'); zone('tiers', C1, X1, -.2, 8, 31.8, 37.5, 'hall')
crowd((-4.2, 6.2, 34.6, 38.3, 0, True, 0), (-4.6, 6.6, 29.4, 34.6, 0, False, .3), (-4.6, 9.0, 27.2, 29.4, 0, False, .6), (-4.6, 6.6, 18.8, 22.0, PY, False, .5)); Plan.site.update(crowdDoor=[-6.8, 0, 19.0], echo='hall')
for z in (22.4, 26.6, 30.8, 35.0):
    for x in (-1.6, 3.6): put(relit('shade_x', 'hall_work', 4100), x, 8.1, z, 0, 1.8, room='hall', col='none')
    light('hall_work', 'point', XC, 6.4, z, 'hall_work', 12000, 4100, 17)
light('hall_work_s', 'spot', XC, 7.6, 30.0, 'hall_work', 22000, 4100, 19, (0, -1, .04), angle=150, inner=90, shadow=True)
for z in COL[:5]:
    for x, s in ((C0, 1), (C1, -1)): put(relit('globe_x', 'hall_house', 2500), x + s * .52, 5.0, z, 0, 1.15, room='hall', col='none'); beam('blk_metal', (x, 5.0, z), (x + s * .56, 5.0, z), .02, .03) if False else tube('blk_metal', [(x, 5.02, z), (x + s * .52, 5.02, z)], .012, 7)
for z in COL[:5]: light('house', 'point', XC, 4.6, z, 'hall_house', 3000, 2500, 12, shadow=z == COL[2])
for x, y, z, ry, p in ((-5.0, 1.2, 42.4, 95, 'stand'), (-6.2, 1.2, 44.6, 105, 'lean'), (6.5, 1.2, 42.2, 262, 'stand'), (9.0, 1.2, 42.4, 255, 'lean'), (7.6, 1.2, 46.6, 240, 'stand'), (-4.8, 1.2, 46.4, 110, 'stand')): spot('wings', x, y, z, ry, p, '', (XC, 2.8, 43))
zone('wings', X0, -4.0, .7, 8, 40.2, Z1_, 'hall'); zone('wings', 6.0, X1, .7, 8, 40.2, Z1_, 'hall')
with at(0, 1.2, 0): cases([('case_long', -7.9, 42.6, 90, 3), ('case_long', -7.9, 44.2, 90, 2), ('case_cube', -7.95, 45.6, 90, 2), ('case_tall', 10.0, 41.4, 90, 1), ('case_cube', 10.0, 42.5, 90, 2)], 'wings'); things([('rack', 8.9, 47.2, 0), ('stepladder', -8.2, 47.0, 0)], 0, col='box', room='wings'); things([('towels', 8.9, 47.2, 0, 1.04), ('waterpack', 10.0, 42.5, 5, 1.24)], 0, room='wings')
for x in (-6.2, 8.2): light('wing', 'point', x, 3.6, 43.6, 'running', 120, 6000, 6, room='wings', colour=(.12, .25, 1)); light('wing_work', 'point', x, 5.2, 43.6, 'stage_work', 2300, 4200, 8, room='wings'); put('batten_stage_work', x, 5.6, 43.6, 90, room='wings', col='none')
print('hall'); redraw()
# ================================================================ behind
St.room = 'load'; view((12.7, 1.65, 35), (12.7, 2, 46), 17)
with at(12.7, 0, 39.4): ramp(2.55, 1.2, 4.0, 'blk_ply', rails=(1,), rail='p_yellow')
with obj('loadfloor', layer='Ground'): plate('conc_polish', [(11.4, 34.4), (14.0, 34.4), (14.0, 39.42), (11.4, 39.42)], 0); plate('blk_ply', [(11.4, 43.4), (14.0, 43.4), (14.0, Z1_), (11.4, Z1_)], 1.2)
with obj('kran', col='none'): ibeam('p_yellow', 12.7, 34.5, 12.7, 47.6, 5.62, .26, .14); box('p_red', 12.7, 5.0, 36.4, .30, .34, .46, .02); tube('iron', [(12.7, 5.0, 36.4), (12.7, 3.6, 36.4)], .010, 6); tube('iron', [(12.7, 3.6, 36.4), (12.75, 3.5, 36.4), (12.70, 3.42, 36.4), (12.65, 3.48, 36.4)], .014, 7, .02)
for z in (37.2, 41.4, 45.6): put(relit('shade_x', 'load', 3700), 13.3, 5.6, z, 0, 1.2, room='load', col='none'); light('load', 'point', 12.9, 4.6, z, 'load', 2900, 3700, 8.5, shadow=z == 41.4)
cases([('case_long', 11.75, 35.6, 90, 2), ('case_low', 11.75, 37.4, 90, 2)], 'load'); things([('hand_truck', 13.8, 35.1, 90), ('keg', 13.7, 38.0, 0), ('keg', 13.7, 38.5, 0), ('keg', 13.7, 38.25, 0, .62)], 0, col='box', room='load')
with obj('loadsigns', col='none', shadow=False): sign('stage_r', 13.994, 1.9, 40.6, (-1, 0, 0), .5); sign('day', 13.994, 1.65, 37.4, (-1, 0, 0), .22); sign('order', 13.994, 1.65, 35, (-1, 0, 0), .001) if False else None; stick_wall((13.998, 40.8), (13.998, 46.8), 2.0, 3.2, 40, 1, seed=61, scr=8, clump=5)
for x, z, y, ry, p in ((13.0, 35.4, 0, 0, 'stand'), (13.7, 37.4, 0, -90, 'lean'), (11.75, 38.9, 0, 90, 'lean'), (12.5, 47.1, 1.2, 200, 'stand'), (13.7, 44.2, 1.2, -90, 'lean')): spot('stairs', x, y, z, ry, p)
St.room = 'corridor'
corner_stair(16.15, 19.4, 20.58, 35.98, 37.14, 38.36, UP_, mat='timber_dark', side='p_green', nose='steel')
with obj('voidrail', room='stairtop', col='mesh'): pass
with obj('stairtopfloor', room='stairtop', layer='Ground', col='none'): plate('lino_red', [(16.0, 37.1), (16.16, 37.1), (16.16, 38.4), (16.0, 38.4)], UP_)
for x, z, r in ((15.2, 36.0, 'corridor'), (18.6, 35.6, 'corridor'), (15.0, 40.6, 'corridor_b'), (15.0, 43.8, 'corridor_b')): put(relit('globe_x', 'corridor', 2700), x, 2.745, z, 0, .7, room=r, col='none'); light('corridor', 'point', x, 2.3, z, 'corridor', 850, 2700, 5, shadow=x == 18.6, room=r)
with obj('corwall', col='none', shadow=False): sign('day', 14.206, 1.65, 35.4, (1, 0, 0), .22); sign('wifi', 20.594, 1.65, 35.2, (-1, 0, 0), .24); sign('evac', 20.594, 1.65, 36.0, (-1, 0, 0), .36); sign('kipferl', 15.794, 1.6, 41.5, (-1, 0, 0), .3, 2); sign('cater', 15.794, 1.65, 39.35, (-1, 0, 0), .3); [sign('poster%d' % i, 14.206, 1.7, z, (1, 0, 0), .5, r) for i, z, r in ((1, 39.6, 1), (4, 40.3, -1), (3, 42.2, 0))]
put('bench_wood', 14.4, 0, 43.6, -90, room='corridor_b'); put('vintage_grandfather_clock_01', 20.32, 0, 34.95, 90, room='corridor'); put('potted_plant_01', 15.0, 0, 34.8, 0, .9, room='corridor')
for x, y, z, ry, p in ((14.45, 0, 43.2, 90, 'sit'), (14.45, 0, 44.05, 90, 'sit'), (18.4, 0, 35.0, 180, 'stand'), (15.6, 0, 42.4, 270, 'lean'), (14.45, UP_, 38.6, 90, 'lean'), (15.0, UP_, 47.2, 180, 'stand')): spot('corridor', x, y, z, ry, p)
St.room = 'wc_back'
with on('wc_back', 'N', 14.75): put('wc', 0, 0, -.34, 0, col='box'); spot('wc_back', 0, 0, -.98, 0, 'stand', 'toilet')
with on('wc_back', 'E', 46.3): put('sink', 0, .86, 0, 0, (.7, 1, .6)); put('tap', 0, .86, -.06, 0, (.8, .9, .8), col='none', kind='tap', args=dict(sound='tap', seconds=6, what='tap')); spot('wc_back', 0, 0, -.55, 0, 'stand', 'wash_face')
put(relit('globe_x', 'wc_back', 3000), 15.0, 2.595, 46.6, 0, .7, room='wc_back', col='none'); light('wc_back', 'point', 15.0, 2.15, 46.6, 'wc_back', 750, 3000, 3.5)
# the canteen
St.room = 'resto'; view((16.5, 1.65, 39.1), (20, .9, 43.6), 16)
dining(19.0, 40.25, 0, 6, tw=2.5, seed=6, chair='chair_cafe', ccol='none'); dining(19.0, 42.05, 0, 6, tw=2.5, seed=9, chair='chair_cafe', ccol='none')
[spot('resto', x, 0, 43.2, 0, 'stand', 'breakfast lunch dinner snack hang meeting') for x in (16.9, 17.6, 18.3)]
things([('plates', 16.8, 43.82, 0), ('plates', 17.05, 43.82, 0), ('chafe_chicken', 17.8, 43.82, 0), ('bowls', 18.5, 43.82, 0)], 1.012, room='resto')
with on('resto', 'S', 17.35):
    with obj('coffeebar'): box('timber_dark', 0, 0, -.26, 2.3, .92, .48, .006); box('oak', 0, .92, -.27, 2.4, .04, .56, .008)
    things([('espresso', -.6, -.27, 0), ('mugs', 0, -.27, 0), ('mugs', .28, -.27, 90), ('urn', .75, -.27, 0)], .96); [spot('bar', x, 0, -.80, 0, 'stand' if i % 2 else 'lean', 'coffee beer water snack', (x, 1.2, 0)) for i, x in enumerate((-.85, -.3, .25, .8))]
zone('bar', 16.0, 18.6, -.1, 2.7, 38.6, 39.5, 'small')
with obj('restowall', col='none', shadow=False): sign('menu', 16.006, 1.7, 42.6, (1, 0, 0), .5); sign('liste', 20.594, 1.7, 41.2, (-1, 0, 0), .42, 1); sign('poster5', 20.594, 1.7, 39.0, (-1, 0, 0), .001)
for x, z in ((19.0, 40.25), (19.0, 42.05), (17.2, 42.8)): lamp('shade', x, 2.745, z, 'resto', 900, 2600, 5, drop=.6, shadow=z == 42.05, s=.9)
St.room = 'kitchen'
with on('kitchen', 'N', 18.2): kitchen_line(4.0, True, True, 14)
with on('kitchen', 'S', 17.6): put('kit_table', 0, 0, -.37, 0); things([('stockpot', -.45, -.38, 0), ('salad', .1, -.38, 0), ('wooden_cutting_board', .5, -.36, 6)], .91)
zone('kitchen', 16.0, 20.6, -.1, 2.7, 43.9, Z1_, 'small'); lamp('batten', 18.2, 2.745, 45.8, 'kitchen', 2000, 3900, 5.5, shadow=True)
print('canteen'); redraw()
# upstairs
St.room = 'corridor_u'
for z in (36.6, 41.0, 45.4): put(relit('globe_x', 'corridor', 2700), 15.0, 5.645, z, 0, .7, room='corridor_u', col='none'); light('corridor', 'point', 15.0, 5.2, z, 'corridor', 850, 2700, 5)
[sign('poster%d' % i, 14.206, UP_ + 1.7, z, (1, 0, 0), .5, r) for i, z, r in ((0, 40.0, 1), (5, 40.7, -1), (2, 43.6, 0))]; put('radiator', 14.24, UP_, 45.4, -90, room='corridor_u', col='none')
St.room = 'office'; view((16.4, UP_ + 1.65, 36.6), (20, UP_ + .9, 34.8), 16)
with on('office', 'E', 35.7): office_set(1.9, 9)
with on('office', 'S', 17.6): office_set(1.9, 11, board=False)
with on('office', 'N', 19.4):
    put('drawer_cabinet', 0, 0, -.3, 0); put('printer', 0, size('drawer_cabinet')[1] + .002, -.3, 0, 1.1, col='none')
sign('printer', 18.55, UP_ + 1.5, 36.944, (0, 0, -1), .36, 1); spot('office', 17.0, UP_, 36.5, 160, 'stand'); lamp('panel', 18.3, 5.645, 35.7, 'office', 1500, 3700, 5, shadow=True)
St.room = 'dressing'
with on('dressing', 'N', 18.4): mirror_table(0, 3.4, 3)
with on('dressing', 'E', 40.5): sofa('sofa_03', 0, -.52, 0, 3, s=.86)
with on('dressing', 'S', 18.0): sofa('sofa_02', 0, -.44, 0, 2, s=.88)
put('coffee_table_round_01', 18.6, UP_, 40.4, 0, (.65, .8, .65), room='dressing')
with at(0, UP_, 0): coffee_mess(18.6, 40.4, .39, 71, 5, .23)
with on('dressing', 'W', 41.4): snack_table(0, 1.3, seed=27)
for x, z, ry, o in ((16.95, 41.1, -90, 'snack water beer coffee'), (16.95, 41.7, -90, 'water beer snack coffee'), (17.2, 40.3, 60, 'warmup stretch call_home'), (17.6, 41.0, 100, '')): spot('dressing', x, UP_, z, ry, 'stand', o)
for x in (17.3, 19.4): lamp('shade', x, 5.645, 40.3, 'dressing', 900, 2600, 5, drop=.55, shadow=x < 18, s=.9)
St.room = 'dressing2'
with on('dressing2', 'E', 43.9): sofa('sofa_02', 0, -.44, 0, 2, 'dressing2', .88)
with on('dressing2', 'N', 18.6): mirror_table(0, 1.9, 1, 'dressing2', kind='plain', lum=520, place='dressing2')
with on('dressing2', 'S', 18.6): hooks(0, 9, 1.7, .2, [('shirt_grey', 1), ('towel_hung', 4), ('shirt_plain', 7)], 'timber_dark'); put('bench_wood', 0, 0, -.2, 0)
with on('dressing2', 'N', 16.8): put('fridge_small', 0, 0, -.3, 0)
[spot('dressing2', x, UP_, z, r, 'stand') for x, z, r in ((17.2, 43.6, 60), (18.3, 43.9, 300), (17.8, 44.4, 200))]; lamp('shade', 18.3, 5.645, 43.9, 'dressing2', 1100, 2600, 5, drop=.55, shadow=True, s=.9)
St.room = 'shower'
with on('shower', 'N', 18.9): [shower_set(-1.12 + i * 1.12, 1.08, .95, 'curtain', ('cloth_white', 'curtain_green', 'cloth_white')[i]) for i in range(3)]
with on('shower', 'S', 18.2): hooks(0, 9, 1.65, .22, [('towel_hung', 1), ('towel_hung_b', 4), ('towel_hung', 6)], 'timber_dark'); put('bench_wood', 0, 0, -.2, 0)
with on('shower', 'W', 47.2) if False else on('shower', 'E', 45.95): put('sink', 0, .86, 0, 0, (.8, 1, .7)); put('tap', 0, .86, -.06, 0, (.9, .9, .9), col='none', kind='tap', args=dict(sound='tap', seconds=6, what='tap'))
for x in (17.2, 19.4): lamp('batten', x, 5.645, 46.3, 'shower', 1000, 3500, 4.5, ry=90)
finish_site()
V_ = [((XC, 1.65, 28.2), (XC, 3.6, 44)), ((XC, 2.85, 45.6), (XC, 3.8, 18)), ((8.8, 1.65, 37.0), (-7.4, 3.0, 25)), ((-4.0, PY + 1.65, 19.2), (4, 3.2, 42)), ((-5.6, 1.65, 38.2), (-7.6, 1.5, 26)), ((4.8, 1.65, 15.0), (-7.5, 1.5, 17)), ((8.6, 1.65, 19.0), (3, 5.6, 36)), ((16.5, 1.65, 39.3), (20.0, .9, 43.4)), ((16.3, 1.65, 46.9), (19.8, 1.0, 44.4)), ((14.8, 1.65, 34.9), (20.2, 1.5, 38)), ((16.4, UP_ + 1.65, 36.6), (20.2, UP_ + .8, 34.9)), ((16.4, UP_ + 1.65, 39.0), (20.0, UP_ + .8, 42)), ((16.4, UP_ + 1.65, 45.9), (20, UP_ + 1.0, 47.4)), ((6.0, 1.7, -1.0), (0, 5.4, 14)), ((26, 1.7, 17), (12, 4.2, 30)), ((13.6, 1.65, 34.9), (12.3, 2.4, 46)), ((5.9, 1.65, 14.8), (9.6, 1.2, 17.2))]
shots('vienna', V_)
looks(*[(s, m, *V_[i]) for s, m, i in (('work', 690, 0), ('doors', 1160, 0), ('show', 1290, 1), ('doors', 1160, 2), ('work', 690, 3), ('doors', 1160, 4), ('doors', 1160, 5), ('doors', 1160, 6), ('work', 690, 7), ('work', 690, 8), ('work', 690, 9), ('work', 690, 10), ('doors', 1160, 11), ('work', 690, 12), ('work', 690, 13), ('doors', 1200, 13), ('work', 690, 14), ('doors', 1200, 14), ('work', 690, 15), ('work', 690, 16))])
