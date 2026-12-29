"""Club Vaudeville, Lindau: a barn that dreams of being a circus. Striped cloth hangs under the roof like a tent, a strongman, an acrobat, a seal and a man with an umbrella and a cat are painted on the boards, coloured bulbs, a wooden floor. Run by volunteers: a table-football league in the foyer, a kitchen for six cooks at once, one table for twenty, and bunk beds upstairs."""
view((1, 1.65, 22), (1, 2.8, 36), 18); X0, X1, Z1_, XC = -6.6, 8.6, 39.65, 1.0; EV, GY, UP_ = 5.75, 3.1, 3.05; BO, SR, SC = 'boards_paint', 'tent_red', 'tent_cream'
mats(dict(boards_paint=_t('raw_plank_wall', 2.4, (1.25, 1.12, .84), (0, .4)), boards_red=_t('raw_plank_wall', 2.4, (1.05, .20, .15), (0, .4)), boards_blue=_t('raw_plank_wall', 2.4, (.30, .52, .78), (0, .4)), tent_red=_t('hessian_230', .9, (.86, .10, .08), (0, .12), double=True), tent_cream=_t('hessian_230', .9, (1.10, 1.0, .80), (0, .12), double=True), boards_barn=_t('raw_plank_wall', 2.4, (.86, .20, .16), (0, .35)), boards_bcream=_t('raw_plank_wall', 2.4, (1.30, 1.18, .92), (0, .35))))
with part('kicker'):                                                             # table football, screwed to the floor since the final of 2011
    box('timber_dark', 0, .70, 0, 1.42, .30, .76, .012); box('p_green', 0, .915, 0, 1.24, .012, .60, 0); [box('timber_dark', 0, .995, s * .345, 1.42, .03, .07, .006) for s in (-1, 1)]; [box('timber_dark', s * .67, .995, 0, .08, .03, .76, .006) for s in (-1, 1)]; [box('timber_dark', sx * .60, 0, sz * .28, .10, .70, .10, .008) for sx in (-1, 1) for sz in (-1, 1)]; box('p_cream', 0, .922, 0, .012, .002, .60, 0); [box('blk_paint', s * .632, .93, 0, .006, .07, .20, 0) for s in (-1, 1)]
    for i, (c, n) in enumerate((('p_red', 1), ('p_red', 2), ('p_blue', 3), ('p_red', 5), ('p_blue', 5), ('p_red', 3), ('p_blue', 2), ('p_blue', 1))):
        x = -.54 + i * .154; s = 1 if c == 'p_red' else -1; tube('steel', [(x, 1.0, -.52 - .1 * (i % 3 == 0)), (x, 1.0, .52)], .008, 8); cyl('blk_paint', x, 1.0, s * .56, .018, .12, 12, .004, 'z')
        for j in range(n): z = (j - (n - 1) / 2) * .115 + .02 * ((i * 7) % 3 - 1); box(c, x, .945, z, .022, .085, .026, .005); ball_('p_cream', x, 1.045, z, .014, .015, .014, 8, 6)
def bulbs(a, b, n, sag=.35, room=None):
    """Coloured bulbs on a wire."""
    a, b = np.array(a, float), np.array(b, float); q = [a + (b - a) * t - np.array([0, sag * 4 * t * (1 - t), 0]) for t in np.linspace(0, 1, n * 2 + 1)]; tube('rubber', [tuple(p) for p in q[::2]], .006, 5, .1, False)
    for i, p in enumerate(q[1::2]): box('L.neon.%d' % (0, 4, 3, 2, 1, 4, 0, 2)[i % 8], p[0], p[1] - .075, p[2], .05, .065, .05, .02); cyl('blk_paint', p[0], p[1] - .012, p[2], .018, .03, 8)
# ---- plan
room('wc_public', X0, -2.95, 12.4, 17.5, 0, 2.8, dict(W='tile_white', E='tile_white', S='tile_white', N='boards_blue'), 'tile_floor', 'ceil_white', None, None, .55, 'wc_public', 'small', .3, 'timber')
room('foyer', -2.75, X1, 12.4, 17.5, 0, 2.95, dict(W='boards_red', E=BO, S=BO, N='boards_red'), 'planks', 'boards', None, None, .42, '', 'corridor', ev=.15)
room('hall', X0, X1, 17.9, Z1_, 0, 6.3, dict(W=BO, E=BO, S='boards_red', N='blk_plaster'), 'planks', None, None, None, .38, '', 'hall', ev=.05, top=True)
WP = 'white_plaster'
room('load', 9.3, 11.55, 24.4, Z1_, 0, 2.95, 'boards', None, 'boards', None, None, .4, 'stairs', 'corridor', ev=.15)
room('corridor', 11.75, 17.6, 24.4, 27.6, 0, 2.75, WP, 'tile_red', None, None, ('p_red', 1.1), .5, 'corridor', 'corridor', ev=.15)
room('resto', 11.75, 17.6, 27.8, 35.0, 0, 2.75, dict(W='boards_blue', E=WP, S=WP, N='p_yellow'), 'planks', 'boards_white', None, None, .5, 'resto', 'small', ev=.2)
room('kitchen', 11.75, 17.6, 35.2, Z1_, 0, 2.75, dict(W='tile_white', E='tile_white', S='tile_green', N='tile_white'), 'tile_floor', 'ceil_white', None, None, .6, 'kitchen', 'small', ev=.2)
room('corridor', 11.75, 13.0, 24.4, Z1_, UP_, 5.6, WP, None, 'boards_white', None, ('p_red', 1.1), .5, 'corridor', 'corridor', ev=.15, name='corridor_u')
room('office', 9.3, 11.55, 24.4, 28.8, UP_, 5.6, dict(W='boards', E=WP, S=WP, N=WP), 'planks', 'boards_white', None, None, .48, 'office', 'small', .3, ev=.15)
room('wc_back', 9.3, 11.55, 29.0, 31.0, UP_, 5.5, 'tile_white', 'tile_floor', 'ceil_white', None, None, .6, 'wc_back', 'small', .8)
room('shower', 13.2, 17.6, 24.4, 26.15, UP_, 5.6, dict(W='tile_white', E='tile_white', S='tile_white', N='tile_green'), 'tile_floor', 'boards_white', None, None, .6, 'shower', 'small', .8)
room('stairtop', 13.0, 17.6, 26.35, 27.6, UP_, 5.6, WP, None, 'boards_white', None, None, .5, 'corridor', 'corridor', ev=.15)
room('dressing', 13.2, 17.6, 27.8, 32.3, UP_, 5.6, dict(W='boards_red', E=WP, S=WP, N='boards_blue'), 'planks', 'boards_white', None, None, .45, 'dressing', 'small', .4, ev=.15)
room('dressing2', 13.2, 17.6, 32.5, 35.6, UP_, 5.6, dict(W='boards_blue', E=WP, S=WP, N=WP), 'planks', 'boards_white', None, None, .45, 'dressing2', 'small', .3, ev=.15)
room('bunks', 13.2, 17.6, 35.8, Z1_, UP_, 5.6, dict(W=WP, E='boards', S=WP, N='boards'), 'planks', 'boards_white', None, None, .45, 'corridor', 'small', .3, ev=.1)
OB = 'boards_barn'
outer('stucco', 'z', 12, -7, 9, -.15, 7, -1, 'front'); outer(OB, 'x', -7, 12, 40, -.15, 7, -1, 'side'); outer(OB, 'x', 9, 12, 24, -.15, 7, 1, 'side'); outer(OB, 'x', 9, 24, 40, 5.8, 7, 1, 'side'); outer(OB, 'z', 40, -7, 9, -.15, 7, 1, 'side')
outer('stucco', 'z', 24, 9, 18, -.15, 6, -1, 'annex'); outer('stucco', 'x', 18, 24, 40, -.15, 6, 1, 'annex'); outer('stucco', 'z', 40, 9, 18, -.15, 6, 1, 'annex')
def tag(item, side=1, w_=.28): return lambda s, w, h: sign(item, s * w / 2, 1.6, .023 * side, (0, 0, side), w_)
door('public', 'z', 12.2, 1.0, 2.2, 2.5, 0, 'p_red', double=True, into=-1, maker=pleaf, back='p_cream', en='Vaudeville', fr='Vaudeville', trim='timber', room='outside')
door('hall', 'z', 17.7, 6.6, 2.0, 2.4, 0, 'p_blue', double=True, into=1, style='port', maker=pleaf, back='p_red', en='The ring', fr='La piste', trim='timber', start=1, room='foyer')
door('wc', 'x', -2.85, 15.6, .95, 2.05, 0, 'p_yellow', into=-1, hinge=0, en='Toilets', fr='Toilettes', trim='timber', room='foyer', maker=pleaf, extra=lambda s, w, h: sign('wc', s * w / 2, 1.62, -.023, (0, 0, -1), .42))
door('load', 'z', 24.2, 10.42, 1.9, 2.5, 0, 'p_red', double=True, into=-1, maker=pleaf, back='timber', en='Load-in', fr='Chargement', trim='timber', room='outside')
door('stage', 'x', 8.95, 38.0, 1.8, 2.0, .9, 'iron', double=True, into=1, style='fire', back='p_red', en='Stage', fr='Scène', trim='timber', room='load', start=1)
door('backstage', 'z', 24.2, 13.0, 1.05, 2.15, 0, 'p_blue', into=1, hinge=1, maker=pleaf, back='p_cream', en='Come in', fr='Entrez', trim='timber', room='outside', extra=lambda s, w, h: sign('private', s * w / 2, 1.6, -.02, (0, 0, -1), .3))
door('loadin', 'x', 11.65, 25.4, .95, 2.1, 0, 'p_blue', into=-1, hinge=1, maker=pleaf, en='Stage', fr='Scène', trim='timber', start=1, room='corridor', extra=tag('stage_l', 1))
hole('z', 27.7, 12.4, 1.2, 0, 2.2, 'hole', 'timber', step='planks'); hole('z', 35.1, 15.2, 3.4, .98, 2.15, 'hole', 'timber', step='oak'); door('kitchen', 'z', 35.1, 12.5, .95, 2.05, 0, 'p_yellow', into=1, hinge=0, maker=pleaf, room='resto', trim='timber', en='Kitchen', fr='Cuisine', start=1, extra=tag('kitchen', -1))
hole('x', 13.0, 26.97, 1.16, UP_, UP_ + 2.1, 'hole', 'timber', step='planks')
for n_, c_, u_, it_, m_, sd in (('office', 11.65, 27.2, 'office', 'p_yellow', -1), ('wc_back', 11.65, 30.0, None, 'white_paint', -1), ('shower', 13.1, 25.3, 'shower', 'white_paint', 1), ('dressing', 13.1, 30.6, 'dress1', 'p_red', 1), ('dressing2', 13.1, 34.0, 'dress2', 'p_blue', 1), ('bunks', 13.1, 37.0, None, 'p_green', 1)):
    door(n_, 'x', c_, u_, .90, 2.05, UP_, m_, into=sd, hinge=0, maker=pleaf, lock=n_ if n_ not in ('office', 'bunks') else None, start=1 if n_ in ('office', 'bunks') else 0, room='corridor_u', trim='timber', en={'office': 'Production', 'bunks': 'Bunk room'}.get(n_), fr={'office': 'Production', 'bunks': 'Dortoir'}.get(n_), extra=(lambda it, d_: lambda s, w, h: sign(it, s * w / 2, 1.6, -.023, (0, 0, -1), .27) if it else None)(it_, sd))
# ---- windows
for x in (-1.4, 3.6, 6.6): window('z', 12.2, x, 1.4, .95, 2.25, 'white_paint', 2, 2, 'glass', .8, sill='timber', reveal=BO)
window('z', 12.2, -4.8, 1.2, 1.7, 2.3, 'white_paint', 2, 1, 'glass_frost', .5, sill='timber', reveal='tile_white'); window('z', 12.2, 1.0, 1.7, 4.3, 5.9, 'white_paint', 3, 3, 'glass_dirty', .6, sill='timber', fake=True, arch=.4); [window('z', 12.2, x, 1.0, 4.3, 5.6, 'white_paint', 2, 2, 'glass_dirty', .3, sill='timber', fake=True) for x in (-4.4, 6.4)]
window('z', 24.2, 14.9, 1.1, 1.0, 2.1, 'white_paint', 2, 2, 'glass', .8, sill='timber', reveal=WP); window('z', 24.2, 16.7, 1.0, 1.0, 2.1, 'white_paint', 2, 2, 'glass', .7, sill='timber', reveal=WP)
for z in (29.2, 31.4, 33.6): window('x', 17.8, z, 1.4, .95, 2.15, 'white_paint', 2, 2, 'glass', .9, sill='timber', reveal=WP)
window('x', 17.8, 37.4, 1.6, 1.05, 2.15, 'white_paint', 3, 2, 'glass', .9, sill='timber', reveal='tile_white')
window('z', 24.2, 15.6, 1.9, UP_ + .95, UP_ + 2.15, 'white_paint', 3, 1, 'glass', .9, sill='timber', reveal='tile_white'); window('z', 24.2, 10.4, 1.2, UP_ + .9, UP_ + 2.1, 'white_paint', 2, 2, 'glass', .8, sill='timber', reveal=WP)
for z in (30.0, 34.0, 37.8): window('x', 17.8, z, 1.3, UP_ + .9, UP_ + 2.1, 'white_paint', 2, 2, 'glass', .8, sill='timber', reveal=WP)
raise_walls(); trims(); windows(); print('walls'); redraw()
VO = (13.15, 17.6, 26.4, 27.56)
with obj('ceiling', room='corridor', layer='Ground'): plate('boards_white', [(11.75, 24.4), (17.6, 24.4), (17.6, 27.6), (11.75, 27.6)], 2.75, False, [[(VO[0], VO[2]), (VO[1], VO[2]), (VO[1], VO[3]), (VO[0], VO[3])]])
with obj('floor', room='corridor_u', layer='Ground'): plate('planks', [(11.75, 24.4), (13.16, 24.4), (13.16, Z1_), (11.75, Z1_)], UP_)
with obj('voidedge', room='corridor', col='none', layer='Ground'):
    for a, b, n in (((VO[0], VO[2]), (VO[0], VO[3]), (1, 0, 0)), ((VO[0], VO[2]), (VO[1], VO[2]), (0, 0, 1)), ((VO[0], VO[3]), (VO[1], VO[3]), (0, 0, -1))): quad('p_red', (a[0], 2.75, a[1]), (b[0], 2.75, b[1]), (b[0], UP_, b[1]), (a[0], UP_, a[1]), n)
# ================================================================ outside: a striped gable
pitched_roof((-7, 9, 12, 40), 7.0, 10.6, 'tiles_red', .5, 'z', OB, 'timber'); pitched_roof((9, 18, 24, 40), 6.0, 8.6, 'tiles_red', .4, 'z', OB, 'timber'); St.room = 'outside'
with obj('stripes', room='outside', col='none'):
    for i in range(20):
        x = -6.6 + i * .8; top = 7 + 3.6 * (1 - abs(x - 1) / 8) - .06; c = OB if i % 2 else 'boards_bcream'
        if any(abs(x - wx) < ww / 2 + .42 for wx, ww in ((1.0, 1.7), (-4.4, 1.0), (6.4, 1.0))):
            box(c, x, 3.15, 11.985, .79, .95, .05, .004)
            if top > 6.1: box(c, x, 6.05, 11.985, .79, top - 6.05, .05, .004)
        else: box(c, x, 3.15, 11.985, .79, top - 3.15, .05, .004)
    box('timber', 1, 3.02, 11.95, 16.2, .16, .12, .008); [beam('timber', (1 + s * 8.35, 6.86, 11.55), (1, 10.62, 11.55), .05, .30) for s in (-1, 1)]; box('stone_base', 1, -.12, 11.97, 16.05, .45, .08, .008)
    box('p_red', 1, 2.72, 11.2, 3.2, .08, 1.6, .006); [box('tent_cream' if i % 2 else 'tent_red', 1 - 1.4 + i * .4, 2.46, 10.42, .39, .26, .015, .001) for i in range(8)]; [tube('iron', [(1 + s * 1.5, 2.78, 10.5), (1 + s * 1.5, 3.9, 11.96)], .012, 8) for s in (-1, 1)]; box('conc', 1, -.13, 11.4, 2.8, .125, 1.2, .01)
    [tube('zinc', [(x, 6.8, 11.88), (x, 0, 11.88)], .05, 12) for x in (-6.75, 8.75)]; box('timber', 13.5, 2.95, 23.95, 9.0, .12, .08, .006); [box('timber', x, 0, 23.96, .16, 6.0, .07, .006) for x in (9.1, 11.65, 17.9)]; box('p_red', 13.0, 2.45, 23.5, 1.7, .06, 1.0, .006); box('p_red', 10.42, 2.75, 23.6, 2.3, .06, .8, .006)
with obj('name', room='sign', col='none'):
    with at(1.0, 3.22, 11.93): letters('VAUDEVILLE', 'abril', .74, 'L.sign.2700', .08, 'p_red')
    bulbs((-6.8, 6.95, 11.6), (1, 10.45, 11.45), 16, .12); bulbs((1, 10.45, 11.45), (8.8, 6.95, 11.6), 16, .12); bulbs((9.2, 5.9, 23.7), (17.9, 5.9, 23.7), 16, .3)
light('letters', 'point', 1.0, 3.7, 10.6, 'sign', 1900, 2700, 7, room='sign'); light('canopy', 'spot', 1.0, 2.68, 11.2, 'court', 2000, 2600, 7, (0, -1, 0), angle=130, inner=50, room='court'); put(relit('bulkhead_x', 'court', 2600), 1.0, 2.71, 11.2, 0, 1.1, room='court', col='none', rx=-90)
with obj('acrooutside', room='outside', col='none', shadow=False): sign('acro2', 9.006, 3.7, 16.0, (1, 0, 0), 2.9, 0, .012); sign('acro1', 9.006, 3.9, 20.4, (1, 0, 0), 2.9, 0, .012)
with at(10.42, 3.05, 24.0): walllamp('bulkhead', 0, 0, 'court', 3400, 3000, 10, out=.6)
with at(13.0, 2.65, 24.0): walllamp('bulkhead', 0, 0, 'court', 1500, 2600, 7, out=.5)
put('bench_wood', 15.6, 0, 23.7, 0, (1.4, 1, 1), room='outside'); put('wicker_basket_01', 16.7, 0, 23.7, 20, 1.2, room='outside', col='none'); [put('food_apple_01', 16.7 + jit(.14), .22 + .05 * (i % 3), 23.7 + jit(.10), i * 40, room='outside', col='none') for i in range(16)]; sign('apfel', 16.7, .95, 23.994, (0, 0, -1), .44, 2); print('outside'); redraw()
# ================================================================ foyer: the league
view((8.0, 1.65, 13), (-2, 1.1, 16), 17); St.room = 'foyer'
with obj('foyerbeams', col='none'): [box('timber', x, 2.73, 14.95, .18, .22, 5.1, .01) for x in np.arange(-1.6, 8.6, 2.0)]
for x, r in ((.4, 88), (3.0, 93)): put('kicker', x, 0, 15.2, r, room='foyer'); lamp('shade', x, 2.94, 15.2, 'foyer', 1100, 2600, 5, drop=.55, shadow=x < 1)
sign('tafel', -.6, 1.75, 17.494, (0, 0, -1), .78); sign('hilde', .15, 1.5, 17.494, (0, 0, -1), .34, 3); sign('hall', 6.6, 2.62, 17.494, (0, 0, -1), .6); sign('ears', 4.9, 2.2, 17.494, (0, 0, -1), .5); sign('evac', 4.9, 1.62, 17.494, (0, 0, -1), .38)
with on('foyer', 'E', 15.3): box_set('box', 1.6, z=-1.0)
sign('box', X1 - .006, 2.45, 15.3, (-1, 0, 0), .8); zone('box', 6.6, X1, -.1, 2.9, 14.2, 16.4, 'small')
with on('foyer', 'W', 13.6): put('number_rail', 0, 0, -.40, 0, .85, col='box'); [put(k, -.6 + j * .24, 1.31, -.44, 90 + jit(5), (.9, 1.1, 1.5), col='none') for j, k in enumerate(('shirt_grey', 'shirt_plain', 'tee3', 'shirt_grey', 'shirt_plain'))]
sign('cloak', -2.745, 2.4, 13.6, (1, 0, 0), .85)
with obj('foyerbulbs', col='none'): bulbs((-2.6, 2.7, 12.6), (8.4, 2.7, 12.6), 20, .12); bulbs((-2.6, 2.7, 17.3), (8.4, 2.7, 17.3), 20, .12)
[sign('poster%d' % i, x, 1.7, 17.494, (0, 0, -1), .5, r) for i, x, r in ((0, 2.0, 1), (3, 2.6, -1), (4, 3.2, 1))]; lamp('shade', 6.6, 2.94, 14.2, 'foyer', 1000, 2600, 5, drop=.5); put('exit', 1.0, 2.7, 12.46, 180, room='foyer', col='none'); put('extinguisher', 2.3, 0, 12.65, 180, room='foyer', col='none'); guards(1.0, 12.0, -1, 2.8)
St.room = 'wc_public'
with on('wc_public', 'W', 15.0): [stall((i - 1.5) * .98, .98, 1.5, ('p_red', 'p_cream')[i % 2], 2.05, 'wc_public', True, False, 6, 810 + i, i == 3) for i in range(4)]
with on('wc_public', 'E', 13.4): basins(0, 2, .7)
with on('wc_public', 'N', -3.9): urinals(0, 2, .7)
for z in (13.6, 16.2): lamp('batten', -4.4, 2.795, z, 'wc', 1200, 3500, 5)
print('foyer'); redraw()
# ================================================================ the ring
view((1, 1.65, 22), (1, 2.8, 36), 18); St.room = 'hall'; TZ = 33.4; AX_, AZ_, AY_ = 1.0, 25.8, 8.7
per = [(x, 17.9) for x in np.linspace(X0, X1, 13)[:-1]] + [(X1, z) for z in np.linspace(17.9, TZ, 13)[:-1]] + [(x, TZ) for x in np.linspace(X1, X0, 13)[:-1]] + [(X0, z) for z in np.linspace(TZ, 17.9, 13)[:-1]]
with obj('tent', layer='Ground', col='none', shadow=False):
    n = len(per); ST = 6
    def tp(k, t): x, z = per[k % n]; return np.array([AX_ + (x - AX_) * (.05 + .95 * t), AY_ + (EV - AY_) * t - .55 * math.sin(math.pi * t) * (1 - .25 * t), AZ_ + (z - AZ_) * (.05 + .95 * t)])
    for k in range(n):
        for i in range(ST):
            a, b, c, d = tp(k, i / ST), tp(k + 1, i / ST), tp(k + 1, (i + 1) / ST), tp(k, (i + 1) / ST); nn = np.cross(b - a, d - a); nn = nn / np.linalg.norm(nn); nn = nn if nn[1] < 0 else -nn; quad(SR if k % 2 else SC, tuple(a), tuple(b), tuple(c), tuple(d), tuple(nn))
        a, b = np.array(per[k]), np.array(per[(k + 1) % n]); m = np.array([AX_, AZ_]) - (a + b) / 2; m = m / np.linalg.norm(m) * .03; c = SC if k % 2 else SR; mid = (a + b) / 2 + m; nv = (m[0] / .03, 0, m[1] / .03)
        quad(c, (a[0] + m[0], EV, a[1] + m[1]), (b[0] + m[0], EV, b[1] + m[1]), (b[0] + m[0], EV - .28, b[1] + m[1]), (a[0] + m[0], EV - .28, a[1] + m[1]), nv); St.geo.add(c, [(a[0] + m[0], EV - .28, a[1] + m[1]), (b[0] + m[0], EV - .28, b[1] + m[1]), (mid[0], EV - .48, mid[1])], [nv] * 3, [(0, 0), (1, 0), (.5, .3)], [[0, 1, 2]])
with obj('tentring', col='none'): tube('brass', [(AX_ + .42 * math.cos(a), AY_ - .02, AZ_ + .42 * math.sin(a)) for a in np.linspace(0, 6.2832, 25)], .035, 8, 0); quad('charcoal', (AX_ - .4, AY_ + .02, AZ_ - .4), (AX_ + .4, AY_ + .02, AZ_ - .4), (AX_ + .4, AY_ + .02, AZ_ + .4), (AX_ - .4, AY_ + .02, AZ_ + .4), (0, -1, 0)); tube('brass', [(AX_, AY_, AZ_), (AX_, 6.6, AZ_)], .012, 8)
with obj('stageceil', layer='Ground', col='none'): plate('charcoal', [(X0, TZ), (X1, TZ), (X1, Z1_), (X0, Z1_)], 6.28, False); quad('charcoal', (X0, EV - .3, TZ + .02), (X1, EV - .3, TZ + .02), (X1, 6.3, TZ + .02), (X0, 6.3, TZ + .02), (0, 0, 1))
put(relit('globe_x', 'hall_house', 2500), AX_, 6.75, AZ_, 0, 1.6, room='hall', col='none')
with obj('hallposts', col='mesh'): [box('p_red', x, 0, z, .20, EV - .45, .20, .012) for x in (X0 + .12, X1 - .12) for z in (21.8, 25.6, 29.4, 33.2)]
with obj('hallbulbs', col='none'):
    for z in (21.8, 29.4): bulbs((X0 + .25, 5.0, z), (AX_, 6.3, AZ_), 13, .45); bulbs((AX_, 6.3, AZ_), (X1 - .25, 5.0, z), 13, .45)
    bulbs((X0 + .1, 4.35, 21.48), (X1 - .1, 4.35, 21.48), 26, .10)
with obj('figures', col='none', shadow=False):
    for i, z in ((0, 23.7), (3, 27.5), (1, 31.3)): sign('acro%d' % i, X0 + .012, 2.75, z, (1, 0, 0), 2.55, 0, .01)
    for i, z in ((2, 23.7), (1, 27.5), (0, 31.3)): sign('acro%d' % i, X1 - .012, 2.75, z, (-1, 0, 0), 2.55, 0, .01)
# the small gallery
GZ = 21.5
with obj('gallery', layer='Ground'): plate('planks', [(X0, 17.9), (X1, 17.9), (X1, GZ), (-5.3, GZ), (-5.3, 20.95), (X0, 20.95)], GY); plate('boards', [(X0, 17.9), (X1, 17.9), (X1, GZ), (-5.3, GZ), (-5.3, 20.95), (X0, 20.95)], GY - .26, False); quad('timber', (-5.3, GY - .26, GZ), (X1, GY - .26, GZ), (X1, GY, GZ), (-5.3, GY, GZ), (0, 0, 1)); quad('timber', (-5.3, GY - .26, 20.95), (-5.3, GY - .26, GZ), (-5.3, GY, GZ), (-5.3, GY, 20.95), (-1, 0, 0))
with obj('galleryfront', col='mesh'): [box('boards_red' if i % 2 else 'boards_bcream', -5.12 + i * .36, GY, GZ - .05, .355, .98, .03, .003) for i in range(39)]; box('timber', 1.65, GY + .98, GZ - .06, 13.9, .06, .22, .012)
with obj('gallerypost', col='mesh'): [(box('timber', x, 0, GZ - .15, .18, GY - .26, .18, .012), beam('timber', (x, 2.0, GZ - .15), (x + .5, GY - .3, GZ - .15), .10, .10), beam('timber', (x, 2.0, GZ - .15), (x - .5, GY - .3, GZ - .15), .10, .10)) for x in (-1.6, 1.6, 5.0)]
with at(-5.95, 0, 25.4, 180): stair(1.12, 16, GY / 16, .278, 'timber', nose='tape_yellow', rails=(-1,), rail='p_red')
with on('hall', 'S', .9): bar_set(6.6, 'boards_red', 'oak', back='crates', backmat='timber', fridge=True, pend='shade', pendy=1.7, drop=.75, taps=3, workers=3, n=8, k=2500, seed=73, foot='iron', h=1.08, lum=800)
sign('drinks', -3.0, 1.75, 17.906, (0, 0, 1), .55); zone('hallbar', -2.8, 4.6, -.1, 2.9, 17.9, 21.2, 'hall')
stage_set(XC, 33.6, 8.4, 5.8, .9, 0, 3.4, 6.26, drape='velvet', mon=1, pa=4.95, rear=39.3, stick=22, truss=9.0, bright=1.4)
with at(XC + .3, 0, 24.0): foh_set(3.4, 1.9, .2, None, rail=False)
zone('foh', -.6, 3.2, -.1, 3.0, 22.7, 25.4, 'hall')
with obj('wingdeck', room='wings', layer='Ground'):
    for a, b in ((X0, -3.2), (5.2, X1)): plate('blk_ply', [(a, 33.6), (b, 33.6), (b, Z1_), (a, Z1_)], .9); quad('blk_ply', (a, 0, 33.62), (b, 0, 33.62), (b, .9, 33.62), (a, .9, 33.62), (0, 0, -1))
    plate('blk_ply', [(X1, 37.0), (9.3, 37.0), (9.3, 39.0), (X1, 39.0)], .9)
    with at(-5.8, 0, 32.2): stair(1.0, 5, .18, .28, 'blk_ply', nose='alu', rails=(1,))
with obj('blacks', room='wings', col='none'):
    for a, b in ((-5.2, -3.35), (5.35, X1 - .05)): curtain('velvet', (a, 33.7), (b, 33.7), .92, 5.3, .2, .055, 6, 8); tube('blk_metal', [(a - .1, 5.33, 33.7), (b, 5.33, 33.7)], .024, 10)
with obj('wingblack', room='wings', col='box'): box('void', -4.25, .9, 33.73, 1.9, 2.3, .03, 0)
with obj('wingblack', room='wings', col='box'): box('void', 6.95, .9, 33.73, 3.3, 2.3, .03, 0)
for i in range(9): put('barrier', XC - 4.0 + i, 0, 32.2, 0, room='hall')
with on('hall', 'E', 27.6): merch_set(3.2, lampy=2.4)
put('gymbench', X0 + .38, 0, 28.4, 90, room='hall'); [spot('tiers', X0 + .42, 0, 28.4 + d, 90, 'sit', '', (XC, 2.2, 36)) for d in (-.5, .5)]
with obj('hallsigns', col='none', shadow=False): sign('ears', 5.0, 2.2, 17.906, (0, 0, 1), .5); [sign('poster%d' % i, x, 1.7, 17.906, (0, 0, 1), .5, r) for i, x, r in ((1, -4.0, 1), (5, -4.6, -1), (2, 8.1, 1))]
put('exit', 6.6, 2.6, 17.96, 180, room='hall', col='none'); put('extinguisher', 5.35, 0, 18.15, 180, room='hall', col='none'); put('hosereel', X0 + .01, 1.3, 26.6, -90, room='hall', col='none')
stains([(-5, 8, 22, 31)], 34, 51, .002, (.15, .7)); mess([(-5, 8, 22, 31.6)], 14)
lk = (XC, 2.2, 36); q = random.Random(8)
for i in range(7): spot('tiers', -3.6 + i * 1.7, GY, GZ - .5, jit(8), 'lean', '', (1, 1.8, 36))
for x, z in ((-3.4, 23.4), (-2.2, 25.0), (4.4, 23.2), (5.8, 24.2), (-3.8, 26.6), (4.2, 26.2), (.8, 26.8), (6.0, 22.4)): spot('tiers', x, 0, z, q.uniform(-10, 10), 'stand', '', lk)
pit_spots(-3.4, 5.2, 28.4, 31.2, 20, 0, lk); zone('pit', -5.6, X1, -.2, 5.5, 28.0, 33.6, 'hall'); zone('tiers', X0, X1, -.2, 2.8, 21.2, 28.0, 'hall'); zone('tiers', X0, X1, GY - .1, 5.6, 17.9, GZ, 'hall'); zone('tiers', X0, -5.6, -.2, 5.5, 28.0, 32, 'hall')
crowd((-3.4, 5.4, 29.8, 31.8, 0, True, 0), (-4.4, 6.0, 26.8, 29.8, 0, False, .3), (-4.4, 6.0, 25.6, 26.8, 0, False, .55), (-4.6, 7.8, 18.6, 20.9, GY, False, .5)); Plan.site.update(crowdDoor=[6.6, 0, 18.8], echo='hall')
for x in (-3.0, 5.0):
    for z in (23.4, 28.6): put(relit('shade_x', 'hall_work', 4000), x, 5.6, z, 0, 1.4, room='hall', col='none'); light('hall_work', 'point', x, 4.4, z, 'hall_work', 4600, 4000, 11)
light('hall_work_s', 'spot', XC, 5.3, 26.0, 'hall_work', 13000, 4000, 15, (0, -1, .04), angle=150, inner=90, shadow=True); light('hall_work_b', 'point', 1.0, 2.4, 20.6, 'hall_work', 1900, 4000, 7)
light('mast', 'point', AX_, 5.6, AZ_, 'hall_house', 3200, 2450, 12, shadow=True)
for x, z, c in ((-3.6, 23.0, (1, .30, .18)), (5.6, 23.0, (1, .72, .25)), (-3.6, 29.6, (1, .72, .25)), (5.6, 29.6, (1, .30, .18))): light('colour', 'point', x, 4.6, z, 'hall_house', 700, 2600, 7, colour=c)
for x in (-3.4, 1.6, 6.6): light('under', 'point', x, 2.4, 20.4, 'hall_house', 330, 2400, 5); put(relit('bulkhead_x', 'hall_house', 2400), x, GY - .265, 20.4, 0, 1, room='hall', col='none', rx=-90)
for x, z, ry, p in ((6.2, 35.0, 262, 'stand'), (8.0, 35.6, 255, 'lean'), (7.4, 39.0, 235, 'stand'), (-4.2, 36.2, 95, 'stand'), (-5.6, 38.8, 105, 'lean')): spot('wings', x, .9, z, ry, p, '', (XC, 2.4, 36))
zone('wings', X0, -3.2, .5, 6, 33.6, Z1_, 'hall'); zone('wings', 5.2, X1, .5, 6, 33.6, Z1_, 'hall')
with at(0, .9, 0): cases([('case_long', -6.1, 36.6, 90, 2), ('case_cube', -6.15, 38.0, 90, 2), ('case_cube', 8.1, 34.4, 90, 1)], 'wings'); things([('towels', 8.1, 34.4, 0, .62), ('waterpack', -6.1, 36.6, 5, .86)], 0, room='wings')
for x in (-4.9, 6.9): light('wing', 'point', x, 3.0, 36.6, 'running', 100, 6000, 5, room='wings', colour=(.12, .25, 1)); light('wing_work', 'point', x, 4.8, 36.6, 'stage_work', 1800, 4200, 7, room='wings'); put('batten_stage_work', x, 6.0, 36.6, 90, room='wings', col='none')
print('ring'); redraw()
# ================================================================ behind
St.room = 'load'; view((10.4, 1.65, 24.9), (10.4, 1.8, 38), 17)
with at(10.42, 0, 33.2): ramp(2.2, .9, 3.4, 'planks', rails=(1,), rail='p_red')
with obj('loadfloor', layer='Ground'): plate('conc_polish', [(9.3, 24.4), (11.55, 24.4), (11.55, 33.22), (9.3, 33.22)], 0); plate('planks', [(9.3, 36.6), (11.55, 36.6), (11.55, Z1_), (9.3, Z1_)], .9)
for z in (26.8, 31.6, 37.4): put(relit('bulkhead_x', 'load', 3000), 10.42, 2.94, z, 0, 1.2, room='load', col='none', rx=-90); light('load', 'point', 10.42, 2.55, z, 'load', 1600, 3000, 7, shadow=z == 31.6)
cases([('case_long', 9.66, 28.4, 90, 2), ('case_low', 9.66, 29.9, 90, 2)], 'load'); things([('hand_truck', 11.35, 27.4, 90), ('keg', 11.25, 28.8, 0), ('keg', 11.25, 29.25, 0), ('keg', 11.25, 29.0, 0, .62)], 0, col='box', room='load')
with obj('loadsigns', col='none', shadow=False): sign('stage_r', 11.544, 1.8, 32.2, (-1, 0, 0), .4); sign('day', 11.544, 1.6, 26.6, (-1, 0, 0), .22); [sign('poster%d' % i, 9.306, 1.6, z, (1, 0, 0), .5, r) for i, z, r in ((0, 32.4, 1), (4, 31.6, -1))]
for x, z, y, ry, p in ((10.8, 25.6, 0, 0, 'stand'), (11.25, 30.4, 0, -90, 'lean'), (9.65, 32.4, 0, 90, 'lean'), (10.4, 37.6, .9, 200, 'stand'), (11.2, 39.0, .9, -90, 'lean')): spot('stairs', x, y, z, ry, p)
St.room = 'corridor'
corner_stair(13.15, 16.45, 17.58, 25.28, 26.4, 27.56, UP_, mat='timber', side='boards_red', rail='p_red')
for x in (12.6, 15.6): lamp('shade', x, 2.745, 25.4, 'corridor', 900, 2600, 5, drop=.35, shadow=x < 13, s=.8)
with on('corridor', 'S', 15.8): put('bench_wood', 0, 0, -.2, 0)
put('potted_plant_01', 14.3, 0, 24.75, 0, .9, room='corridor'); put('concrete_cat_statue', 11.98, 0, 24.7, 200, 1.4, room='corridor', col='none')
with obj('corsigns', col='none', shadow=False): sign('wifi', 13.9, 1.65, 24.406, (0, 0, 1), .22); sign('day2', 11.756, 1.6, 26.7, (1, 0, 0), .2); sign('evac', 17.594, 1.65, 25.4, (-1, 0, 0), .34)
for x, y, z, ry, p in ((15.4, 0, 24.62, 0, 'sit'), (16.2, 0, 24.62, 0, 'sit'), (12.0, 0, 27.0, 90, 'lean'), (11.98, UP_, 32.4, 90, 'lean'), (12.4, UP_, 38.8, 180, 'stand'), (12.78, UP_, 35.4, 270, 'lean')): spot('corridor', x, y, z, ry, p)
# one table for twenty
St.room = 'resto'; view((12.2, 1.65, 28.3), (16.4, .8, 34.6), 16)
with at(15.1, 0, 31.1, 90):
    with obj('tafel20', room='resto'): box('timber', 0, .70, 0, 6.0, .06, .92, .01); [(box('timber_dark', x, 0, 0, .12, .70, .70, .008), box('timber_dark', x, 0, 0, .14, .08, .86, .008)) for x in (-2.6, 0, 2.6)]; box('timber_dark', 0, .22, 0, 5.3, .08, .06, .006)
    k = 0; q = random.Random(20); CH = ['chair_cafe', 'painted_wooden_chair_01', 'chair_cafe2', 'painted_wooden_chair_01', 'SchoolChair_01', 'chair_cafe', 'dining_chair_02']
    for s in (-1, 1):
        for i in range(9): x = -2.64 + i * .66; put(CH[(k * 5) % 7], x, 0, s * .74, (180 if s < 0 else 0) + q.uniform(-10, 10), room='resto', col='none'); spot('resto', x, 0, s * .72, 0 if s < 0 else 180, 'sit'); k += 1
    for s in (-1, 1): put(CH[k % 7], s * 3.3, 0, 0, 90 * s, room='resto', col='none'); spot('resto', s * 3.28, 0, 0, -90 * s, 'sit'); k += 1
    [put(q.choice(['plate_used', 'plate', 'pint', 'mug', 'plate_used', 'beer', 'jug_01', 'salad', 'bowls', 'bananas']), -2.8 + i * .235, .762, q.uniform(-.32, .32), q.uniform(0, 360), col='none', room='resto') for i in range(25)]; put('stockpot', -.5, .762, 0, 20, col='none', room='resto'); put('wicker_basket_01', 1.4, .762, 0, 0, .7, col='none', room='resto'); [put('food_apple_01', 1.4 + jit(.07), .86, jit(.06), i * 50, col='none', room='resto') for i in range(6)]
[spot('resto', x, 0, 34.62, 0, 'stand', 'breakfast lunch dinner snack hang meeting') for x in (13.9, 15.9, 16.6)]; things([('plates', 13.9, 35.1, 0), ('plates', 14.15, 35.1, 0), ('chafe_veg', 14.9, 35.1, 0), ('bowls', 15.7, 35.1, 0), ('cutlery', 16.2, 35.1, 0)], 1.012, room='resto')
with on('resto', 'W', 31.4):
    with obj('teebar'): box('boards_red', 0, 0, -.24, 2.3, .92, .44, .006); box('oak', 0, .92, -.25, 2.4, .04, .52, .008)
    things([('urn', -.75, -.25, 0), ('mugs', -.2, -.25, 0), ('mugs', .1, -.25, 90), ('vintage_electric_kettle', .5, -.25, 30), ('jug_01', .85, -.25, 0)], .96); [spot('bar', x, 0, -.76, 0, 'stand' if i % 2 else 'lean', 'coffee beer water snack', (x, 1.2, 0)) for i, x in enumerate((-.85, -.3, .25, .8))]
zone('bar', 11.75, 12.9, -.1, 2.7, 30.0, 32.8, 'small')
with obj('restowall', col='none', shadow=False): sign('menu', 17.25, 1.75, 34.994, (0, 0, -1), .46); sign('tisch', 11.756, 1.75, 29.2, (1, 0, 0), .4, -2); sign('acro3', 11.76, 1.5, 33.9, (1, 0, 0), 1.35, 0, .008); sign('koch', 13.2, 1.55, 34.994, (0, 0, -1), .32, 2)
for z in (28.9, 31.1, 33.3): lamp('shade', 15.1, 2.745, z, 'resto', 1000, 2550, 5, drop=.62, shadow=z == 31.1, s=.95)
with obj('restobulbs', col='none'): bulbs((11.9, 2.6, 28.0), (17.4, 2.6, 34.8), 14, .15); bulbs((17.4, 2.6, 28.0), (11.9, 2.6, 34.8), 14, .15)
# six cooks
St.room = 'kitchen'
with on('kitchen', 'N', 15.0): kitchen_line(5.0, True, True, 18)
with at(14.9, 0, 37.0):
    with obj('kochinsel', room='kitchen'): box('steel', 0, .88, 0, 2.4, .04, .9, .004); box('steel', 0, .22, 0, 2.3, .03, .8, .003); [tube('steel', [(sx * 1.12, 0, sz * .38), (sx * 1.12, .88, sz * .38)], .022, 8) for sx in (-1, 1) for sz in (-1, 1)]
    things([('stockpot', -.9, .1, 0), ('wooden_cutting_board', -.3, -.22, 5), ('wooden_cutting_board', .5, .2, -8), ('salad', .1, .2, 0), ('yellow_onion', -.45, -.1, 0), ('yellow_onion', -.38, -.2, 40), ('yellow_onion', -.2, -.12, 90), ('food_apple_01', .8, -.2, 0), ('food_apple_01', .92, -.12, 0), ('bowls', .95, .22, 0), ('brass_pot_01', -.6, .25, 0)], .922, room='kitchen')
    [spot('kitchen', x, 0, -.80, 0, 'work', '') for x in (-.7, .6)]; spot('kitchen', 1.55, 0, 0, 270, 'work', '')
zone('kitchen', 11.75, 17.6, -.1, 2.7, 35.2, Z1_, 'small'); lamp('batten', 13.6, 2.745, 37.2, 'kitchen', 1500, 3500, 5.5, shadow=True); lamp('batten', 16.2, 2.745, 37.2, 'kitchen', 1500, 3500, 5.5)
print('kitchen'); redraw()
# upstairs
St.room = 'corridor_u'
for z in (26.0, 31.0, 36.6): lamp('shade', 12.37, 5.595, z, 'corridor', 850, 2600, 5, drop=.45, s=.75)
[sign('poster%d' % i, 11.756, UP_ + 1.65, z, (1, 0, 0), .5, r) for i, z, r in ((1, 33.4, 1), (5, 34.1, -1), (2, 36.0, 0))]; sign('stock', 11.756, UP_ + 1.6, 37.0, (1, 0, 0), .34, 2)
St.room = 'office'
with on('office', 'W', 26.8): office_set(1.9, 14)
with on('office', 'N', 10.0): put('drawer_cabinet', 0, 0, -.3, 0)
[spot('office', x, UP_, z, r, 'stand') for x, z, r in ((11.1, 25.4, 220), (11.0, 28.2, 300))]; lamp('shade', 10.4, 5.595, 26.8, 'office', 1400, 2900, 5, drop=.5, shadow=True, s=.9)
St.room = 'wc_back'
with on('wc_back', 'W', 29.7): put('wc', 0, 0, -.34, 0, col='box'); spot('wc_back', 0, 0, -.98, 0, 'stand', 'toilet')
with on('wc_back', 'N', 10.6): put('sink', 0, .86, 0, 0, (.8, 1, .8)); put('tap', 0, .86, -.06, 0, (.9, .9, .9), col='none', kind='tap', args=dict(sound='tap', seconds=6, what='tap')); spot('wc_back', 0, 0, -.62, 0, 'stand', 'wash_face')
lamp('batten', 10.4, 5.495, 30.0, 'wc_back', 900, 3300, 4)
St.room = 'shower'
with on('shower', 'E', 25.27): shower_set(0, 1.1, .95, 'curtain', 'tent_red')
with on('shower', 'N', 14.8): hooks(0, 6, 1.65, .2, [('towel_hung', 1), ('towel_hung_b', 3)], 'timber'); put('bench_wood', 0, 0, -.2, 0, (.9, 1, .8)); put('sink', 1.2, .86, 0, 0, (.8, 1, .7)); put('tap', 1.2, .86, -.06, 0, (.9, .9, .9), col='none', kind='tap', args=dict(sound='tap', seconds=6, what='tap'))
lamp('batten', 15.2, 5.595, 25.3, 'shower', 1100, 3300, 4.5, ry=90)
St.room = 'dressing'
with on('dressing', 'N', 15.3): mirror_table(0, 3.2, 3)
with on('dressing', 'E', 30.4): sofa('sofa_03', 0, -.52, 0, 3, s=.86)
with on('dressing', 'S', 15.2): sofa('Sofa_01', 0, -.5, 0, 3, s=.86)
put('vintage_suitcase', 15.5, UP_, 30.1, 80, (.62, .8, 2.4), room='dressing')
with at(0, UP_, 0): coffee_mess(15.5, 30.1, .457, 101, 5, .2)
with on('dressing', 'W', 31.6): snack_table(0, 1.2, seed=43)
for x, z, ry, o in ((14.15, 31.3, -90, 'snack water beer coffee'), (14.15, 31.75, -90, 'water beer snack coffee'), (14.2, 29.6, 60, 'warmup stretch call_home'), (14.3, 30.4, 100, '')): spot('dressing', x, UP_, z, ry, 'stand', o)
for z in (29.2, 31.2): lamp('shade', 15.4, 5.595, z, 'dressing', 850, 2550, 5, drop=.5, shadow=z < 30, s=.9)
with obj('drbulbs', col='none'): bulbs((13.3, 5.4, 27.9), (17.5, 5.4, 27.9), 10, .12); bulbs((13.3, 5.4, 32.2), (17.5, 5.4, 32.2), 10, .12)
St.room = 'dressing2'
with on('dressing2', 'E', 34.0): sofa('sofa_02', 0, -.44, 0, 2, 'dressing2', .88)
with on('dressing2', 'S', 15.6): mirror_table(0, 1.9, 1, 'dressing2', kind='plain', lum=500, place='dressing2')
with on('dressing2', 'N', 15.4): hooks(0, 8, 1.7, .2, [('shirt_grey', 1), ('towel_hung', 4)], 'timber'); put('bench_wood', 0, 0, -.2, 0)
with on('dressing2', 'W', 32.95): put('fridge_small', 0, 0, -.3, 0)
[spot('dressing2', x, UP_, z, r, 'stand') for x, z, r in ((14.2, 34.2, 60), (15.5, 34.2, 300), (14.7, 34.9, 200))]; lamp('shade', 15.4, 5.595, 34.0, 'dressing2', 1100, 2550, 5, drop=.5, shadow=True, s=.9)
St.room = 'bunks'
with part('bunk'):
    for x in (-.45, .45):
        for z in (-1.0, 1.0): box('timber', x, 0, z, .08, 1.75, .08, .006)
    for y in (.42, 1.32): [box('timber', x, y - .08, 0, .05, .16, 2.0, .004) for x in (-.45, .45)]; [box('timber', 0, y - .08, z, .86, .16, .05, .004) for z in (-1.0, 1.0)]; rbox('cloth_white', 0, y, 0, .84, .13, 1.92, .045, 3); rbox('cloth_white', 0, y + .13, .72, .62, .10, .36, .045, 3); rbox('tent_red' if y < 1 else 'fabric_blue', 0, y + .11, -.28, .88, .06, 1.24, .02, 2)
    [box('timber', -.52, .2 + i * .28, -.62, .03, .05, .40, .004) for i in range(5)]
for x, z, r in ((14.3, 39.1, 90), (16.5, 39.1, 90), (17.1, 36.95, 0)): put('bunk', x, UP_, z, r, room='bunks')
lamp('shade', 15.2, 5.595, 37.2, 'corridor', 800, 2450, 5, drop=.5, s=.8); put('rubber_duck_toy', 14.6, UP_, 36.1, 30, room='bunks', col='none')
St.extra['spots'][:] = [s for s in St.extra['spots'] if not (s['place'] == 'resto' and s['p'][2] < 28.1)]
finish_site()
V_ = [((XC, 1.65, 23.0), (XC, 3.0, 36)), ((XC, 2.55, 36.8), (XC, 3.6, 18)), ((7.6, 1.65, 31.2), (-6, 3.0, 21.5)), ((-3.6, GY + 1.6, 18.8), (4, 3.4, 34)), ((XC, 1.4, 27.0), (XC, 9, 25.7)), ((8.0, 1.65, 12.9), (-1.6, 1.0, 16.6)), ((-2.2, 1.65, 12.9), (5, 1.1, 17)), ((12.1, 1.65, 28.2), (16.2, .8, 33.8)), ((12.3, 1.65, 35.7), (16.8, 1.0, 38.8)), ((12.1, 1.65, 24.8), (17, 1.4, 27.3)), ((13.6, UP_ + 1.65, 28.3), (17.0, UP_ + .7, 31.6)), ((13.6, UP_ + 1.65, 36.2), (16.8, UP_ + .8, 38.8)), ((-3.2, 1.7, -4.2), (1.4, 4.4, 12)), ((23, 1.7, 12), (10.5, 3.2, 24)), ((10.4, 1.65, 24.9), (10.3, 1.6, 38)), ((13.6, UP_ + 1.65, 25.6), (17.2, UP_ + 1.1, 24.8)), ((4.8, 1.65, 23.8), (-1.6, 1.2, 18.4))]
shots('lindau', V_)
looks(*[(s, m, *V_[i]) for s, m, i in (('work', 690, 0), ('doors', 1160, 0), ('doors', 1160, 1), ('doors', 1160, 2), ('work', 690, 3), ('doors', 1160, 4), ('doors', 1160, 5), ('work', 690, 6), ('doors', 1160, 7), ('work', 690, 8), ('work', 690, 9), ('doors', 1160, 10), ('doors', 1160, 11), ('work', 690, 12), ('doors', 1200, 12), ('work', 690, 13), ('work', 690, 14), ('work', 690, 15), ('doors', 1160, 16))])
