"""Legend Club, Milan: one black room at the northern edge of the city. A terrace in front under a tin roof with plastic palm trees, inside a black-and-white floor, red neon, a wall of framed photographs of nobody, a bar at the back wall and beside it an espresso machine polished like a motorcycle. Behind the stage one corridor, a yellow dressing room, and a second one that is really the store for tonic water."""
view((.5, 1.65, 22), (.5, 2.2, 38), 18); X0, X1, Z0_, Z1_, XC, HY = -7.6, 8.6, 15.1, 41.65, .5, 4.9; BK, WP = 'black_wall', 'white_plaster'
mats(dict(check_w=_c((.90, .89, .85), (.55, .9)), check_b=_c((.035, .035, .04), (.55, .9)), chrome_red=_c((.55, .02, .03), (.7, .93)), facade_grey=_t('painted_plaster_wall', 3, (.52, .53, .54), (0, .4)), yellow_room=_t('painted_plaster_wall', 3, (1.10, .84, .20), (0, .4)), leather_blk=_t('leather_red_02', .9, (.30, .42, .46), (.2, .8)), palm_leaf=dict(tint=[.05, .30, .10], smooth=[.55, .55], double=True)))
with part('palm'):                                                               # plastic, two metres sixty, dusted in August
    cyl('blk_paint', 0, 0, 0, .24, .34, 24, .02); [lathe('timber_dark', [(.075 - .002 * i, 0), (.095 - .002 * i, .07), (.07 - .002 * i, .14)], 0, .34 + i * .12, 0, 12) for i in range(15)]; q = random.Random(2)
    for i in range(13):
        a = i * 2.4 + q.uniform(-.2, .2); L_ = q.uniform(.75, 1.0); dr = q.uniform(.25, .75); P_ = lambda t, s=0.: (math.cos(a) * L_ * t - math.sin(a) * s, 2.14 + .34 * math.sin(t * 2.2) - dr * t * t, math.sin(a) * L_ * t + math.cos(a) * s); tube('palm_leaf', [P_(t) for t in np.linspace(0, 1, 6)], .008, 5, .1)
        for j in range(1, 11):
            t = j / 11; w = .26 * math.sin(math.pi * min(1, t * .92 + .06)); p, n_ = P_(t), P_(min(1, t + .16))
            for s in (-1, 1): e = P_(min(1, t + .12), s * w); e = (e[0], e[1] - .10, e[2]); St.geo.add('palm_leaf', [p, n_, e], [(0, 1, .01)] * 3, [(0, 0), (1, 0), (.5, 1)], [[0, 1, 2]])
with part('machine'):                                                            # three groups, an eagle would be too much, so there is only a very small one
    rbox('chrome', 0, .06, -.27, 1.16, .46, .46, .07, 5); rbox('chrome_red', 0, .30, -.505, 1.06, .16, .03, .02, 3); box('chrome', 0, .52, -.27, 1.10, .02, .44, .006); [box('chrome', x, .54, z, 1.08 if abs(z + .27) > .1 else .02, .07, .012, .003) for x, z in ((0, -.05), (0, -.485))]; [cyl('chrome', sx * .46, 0, -.27 + sz * .15, .03, .07, 14, .006) for sx in (-1, 1) for sz in (-1, 1)]
    for x in (-.36, 0, .36): cyl('chrome', x, .20, -.56, .042, .10, 20, .008); cyl('chrome', x, .175, -.56, .050, .03, 20, .006); tube('blk_paint', [(x, .19, -.60), (x, .175, -.76)], .017, 10); tube('chrome', [(x, .30, -.53), (x + .02, .52, -.62)], .010, 8); ball_('blk_paint', x + .02, .53, -.625, .022, .022, .022, 10, 7)
    [tube('chrome', [(s * .52, .34, -.50), (s * .56, .28, -.60), (s * .55, .04, -.62)], .008, 7) for s in (-1, 1)]; [lathe('chrome', [(0, .012), (.045, .010), (.05, 0)], s * .17, .38, -.52, 20, 'z') for s in (-1, 1)]; box('steel', 0, .05, -.56, .98, .02, .20, .003); box('L.gear.1', .48, .44, -.522, .02, .01, .004, 0); ball_('brass', 0, .66, -.27, .05, .04, .03, 14, 8); [St.geo.add('brass', [(0, .68, -.27), (s * .15, .76, -.27), (s * .06, .65, -.27)], [(0, 0, -1)] * 3, [(0, 0), (1, 0), (.5, 1)], [[0, 1, 2]]) for s in (-1, 1)]
def photo(i, ax, c, s, u, y, w=.42, frame='gilt'):
    h = w * 1.267; n = (s, 0, 0) if ax == 'x' else (0, 0, s); p = lambda du, dy, o: ((c + s * o, y + dy, u + du) if ax == 'x' else (u + du, y + dy, c + s * o))
    for du, dy, a, b_ in ((0, h / 2 + .02, w + .09, .045), (0, -h / 2 - .02, w + .09, .045), (w / 2 + .02, 0, .045, h), (-w / 2 - .02, 0, .045, h)): q_ = p(du, dy - b_ / 2, .016); box(frame, *q_, a if ax == 'z' else .032, b_, a if ax == 'x' else .032, .006)
    sign('foto%d' % i, *p(0, 0, .008), n, w, 0, .001)
# ---- plan
room('foyer', -4.2, 4.4, 12.35, 14.75, 0, 3.0, dict(W=BK, E=BK, S=BK, N='p_ox'), 'check', 'charcoal', None, None, .25, '', 'corridor', ev=.15) if False else room('foyer', -4.2, 4.4, 12.35, 14.75, 0, 3.0, dict(W=BK, E=BK, S=BK, N='p_ox'), None, 'charcoal', None, None, .25, '', 'corridor', ev=.15)
room('wc_public', 4.65, X1, 12.35, 18.2, 0, 2.8, dict(W='tile_white', E='tile_white', S='tile_white', N='p_ox'), None, 'ceil_white', None, None, .5, 'wc_public', 'small', .3, 'blk_paint')
room('hall', X0, X1, Z0_, Z1_, 0, HY, dict(W=BK, E=BK, S=BK, N='blk_plaster'), 'floor_black', 'charcoal', None, None, .14, '', 'hall', ev=.05)
panel(BK, 'x', 4.4, Z0_, 18.4, 0, 3.05, -1, 'hall'); panel(BK, 'z', 18.4, 4.4, X1, 0, 3.05, 1, 'hall')
room('load', 9.3, 11.4, 28.35, Z1_, 0, 3.3, 'block_grey', None, 'charcoal', None, None, .35, 'stairs', 'corridor', ev=.15)
room('corridor', 11.6, 13.7, 28.35, 30.4, 0, 2.7, WP, 'lino_grey', 'ceil_tile', 'blk_paint', None, .55, 'corridor', 'corridor', ev=.15)
room('corridor', 11.6, 12.95, 30.6, Z1_, 0, 2.7, dict(W=WP, E=WP, S=WP, N='p_red'), 'lino_grey', 'ceil_tile', 'blk_paint', None, .55, 'corridor', 'corridor', ev=.15, name='corridor_b')
room('office', 13.9, 15.65, 28.35, 30.4, 0, 2.7, WP, 'lino_grey', 'ceil_tile', None, None, .6, 'office', 'small', .3, ev=.1)
room('dressing', 13.15, 15.65, 30.6, 35.6, 0, 2.7, 'yellow_room', 'tile_red', 'ceil_white', 'blk_paint', None, .55, 'dressing', 'small', .4, ev=.15)
room('dressing2', 13.15, 15.65, 35.8, 38.6, 0, 2.7, 'block_white', 'conc_polish', 'ceil_white', None, None, .5, 'dressing2', 'small', .3, ev=.15)
room('shower', 13.15, 15.65, 38.8, 40.05, 0, 2.6, 'tile_white', 'tile_floor', 'ceil_white', None, None, .6, 'shower', 'small', .8)
room('wc_back', 13.15, 15.65, 40.25, Z1_, 0, 2.6, 'tile_white', 'tile_floor', 'ceil_white', None, None, .6, 'wc_back', 'small', .8)
FG = 'facade_grey'
outer(FG, 'z', 12, -8, 9, -.15, 6, -1, 'front'); outer(FG, 'x', -8, 12, 42, -.15, 6, -1, 'side'); outer(FG, 'x', 9, 12, 28, -.15, 6, 1, 'side'); outer(FG, 'x', 9, 28, 42, 3.8, 6, 1, 'side'); outer(FG, 'z', 42, -8, 9, -.15, 6, 1, 'side')
outer('stucco_warm', 'z', 28, 9, 16, -.15, 4, -1, 'annex'); outer('stucco_warm', 'x', 16, 28, 42, -.15, 4, 1, 'annex'); outer('stucco_warm', 'z', 42, 9, 16, -.15, 4, 1, 'annex')
def tag(item, side=1, w_=.28): return lambda s, w, h: sign(item, s * w / 2, 1.6, .023 * side, (0, 0, side), w_)
door('public', 'z', 12.175, 0, 2.2, 2.5, 0, 'chrome_red', double=True, into=-1, maker=gleaf, en='Legend', fr='Legend', trim='blk_metal', room='outside')
door('hall', 'z', 14.925, -2.6, 2.0, 2.3, 0, 'blk_paint', double=True, into=1, style='port', en='The room', fr='La salle', trim='blk_metal', start=1, room='foyer')
door('wc', 'x', 4.525, 13.6, .95, 2.05, 0, 'chrome_red', into=1, hinge=1, en='Toilets', fr='Toilettes', trim='blk_metal', room='foyer', extra=lambda s, w, h: sign('wc', s * w / 2, 1.62, -.023, (0, 0, -1), .4))
door('load', 'z', 28.175, 10.35, 1.9, 2.8, 0, 'galva', double=True, into=-1, style='fire', back='galva', en='Load-in', fr='Chargement', trim='blk_metal', room='outside')
door('stage', 'x', 8.95, 39.6, 1.9, 2.3, 1.0, 'dark_grey', double=True, into=1, style='fire', back='p_red', en='Stage', fr='Scène', trim='blk_metal', room='load', start=1)
door('backstage', 'z', 28.175, 12.8, 1.0, 2.15, 0, 'p_red', into=1, hinge=1, back='p_white', en='Artists', fr='Artistes', trim='blk_metal', room='outside', extra=lambda s, w, h: sign('private', s * w / 2, 1.62, -.023, (0, 0, -1), .3))
door('loadin', 'x', 11.5, 29.4, .95, 2.1, 0, 'dark_grey', into=-1, hinge=1, style='port', en='Stage', fr='Scène', trim='blk_metal', start=1, room='corridor', extra=tag('stage_l', 1))
hole('z', 30.5, 12.27, 1.2, 0, 2.3, 'hole', 'blk_metal', step='lino_grey')
hole('z', Z0_, 6.51, 4.17, -.01, 2.82, 'hole', bare=True)      # the hall's front wall stops at the toilets
door('office', 'x', 13.8, 28.92, .84, 2.05, 0, 'p_white', into=1, hinge=0, room='corridor', trim='blk_metal', en='Production', fr='Production', start=1, extra=tag('office', -1))
for n_, z_, it_, m_ in (('dressing', 33.9, 'dress1', 'p_yellow'), ('dressing2', 37.2, 'dress2', 'p_white'), ('shower', 39.42, 'shower', 'p_white'), ('wc_back', 40.95, None, 'p_white')): door(n_, 'x', 13.05, z_, .86, 2.05, 0, m_, into=1, hinge=0, lock=n_, room='corridor_b', trim='blk_metal', extra=(lambda it, k: lambda s, w, h: (sign(it, s * w / 2, 1.6, -.023, (0, 0, -1), .28) if it else paper('p_both', s * w / 2, 1.6, -.023, (0, 0, -1), .15, 0), stick_wall((0, -.0235), (s * w, -.0235), .3, 1.4, 10, -s, seed=k, clump=2)))(it_, int(z_ * 5)))
window('z', 12.175, -2.9, 1.9, .5, 2.4, 'blk_metal', 2, 1, 'glass', .8, sill='blk_metal', reveal=BK); window('z', 12.175, 2.9, 1.9, .5, 2.4, 'blk_metal', 2, 1, 'glass', .8, sill='blk_metal', reveal=BK); window('z', 12.175, 6.6, 1.3, 1.8, 2.4, 'blk_metal', 2, 1, 'glass_frost', .5, sill='blk_metal', reveal='tile_white')
window('z', 28.175, 14.8, 1.0, 1.0, 2.1, 'p_white', 2, 1, 'glass', .8, sill='marble', reveal=WP)
for z, r_ in ((32.6, 'yellow_room'), (34.6, 'yellow_room'), (37.4, 'block_white')): window('x', 15.825, z, 1.0, 1.0, 2.1, 'p_white', 2, 1, 'glass', .8, sill='marble', reveal=r_)
window('x', 15.825, 39.4, .7, 1.6, 2.2, 'p_white', 1, 1, 'glass_frost', .7, sill='marble', reveal='tile_white')
raise_walls(); trims(); windows(); print('walls'); redraw()
def checker(x0, x1, z0, z1, room, c=.40, y=0):
    with obj('checker', room=room, layer='Ground'):
        nx, nz = round((x1 - x0) / c), round((z1 - z0) / c); dx, dz = (x1 - x0) / nx, (z1 - z0) / nz
        for i in range(nx):
            for j in range(nz): quad('check_w' if (i + j) % 2 else 'check_b', (x0 + i * dx, y, z0 + j * dz), (x0 + (i + 1) * dx, y, z0 + j * dz), (x0 + (i + 1) * dx, y, z0 + (j + 1) * dz), (x0 + i * dx, y, z0 + (j + 1) * dz), (0, 1, 0))
checker(-4.2, 4.4, 12.35, 14.75, 'foyer'); checker(4.65, X1, 12.35, 18.2, 'wc_public', .40, .006); checker(X0, 4.4, Z0_, 21.5, 'hall', .40, .004)
# ================================================================ outside: the terrace with the palms
flat_roof((-8, 9, 12, 42), 5.6, FG, 'slate', .4, .3); flat_roof((9, 16, 28, 42), 3.75, 'stucco_warm', 'slate', .25, .3); St.room = 'outside'; TX0, TX1, TZ0 = -7.6, 8.6, 6.4
with obj('front_dress', room='outside', col='none'):
    box('chrome_red', .5, 3.35, 11.93, 17.0, .20, .12, .01); [box(FG, x, -.12, 11.95, .5, 6.1, .12, .006) for x in (-7.75, 8.75)]; [tube('zinc', [(x, 5.6, 11.9), (x, 0, 11.9)], .05, 12) for x in (-7.35, 8.35)]
    for x in (-5.4, -2.2, 3.2, 6.4): put('exterior_aircon_unit', x, 4.35, 11.72, 0, .9, room='outside', col='none') if x in (-5.4, 6.4) else None
with obj('deck', room='court', layer='Ground'): plate('planks', [(TX0, TZ0), (TX1, TZ0), (TX1, 12.0), (TX0, 12.0)], .06); [quad('timber_dark', a, b, c, d, n) for a, b, c, d, n in (((TX0, -.12, TZ0), (TX1, -.12, TZ0), (TX1, .06, TZ0), (TX0, .06, TZ0), (0, 0, -1)), ((TX0, -.12, TZ0), (TX0, -.12, 12), (TX0, .06, 12), (TX0, .06, TZ0), (-1, 0, 0)), ((TX1, -.12, TZ0), (TX1, -.12, 12), (TX1, .06, 12), (TX1, .06, TZ0), (1, 0, 0)))]
with obj('terracesteel', room='court', col='mesh'): [box('p_red', x, .06, TZ0 + .1, .10, 2.75, .10, .006) for x in (TX0 + .1, -3.6, .5 - 1.3, .5 + 1.3, 4.6, TX1 - .1)]
with obj('terraceroof', room='court', layer='Ground', col='none'):
    for x in np.linspace(TX0 + .1, TX1 - .1, 8): beam('p_red', (x, 2.86, TZ0 - .2), (x, 3.22, 11.95), .07, .12)
    box('p_red', .5, 2.74, TZ0 + .1, 16.2, .12, .12, .006); n = (0, 5.8, -.36); quad('iron_wave', (TX0 - .1, 2.93, TZ0 - .3), (TX1 + .1, 2.93, TZ0 - .3), (TX1 + .1, 3.31, 11.97), (TX0 - .1, 3.31, 11.97), n); quad('iron_wave', (TX0 - .1, 2.92, TZ0 - .3), (TX1 + .1, 2.92, TZ0 - .3), (TX1 + .1, 3.30, 11.97), (TX0 - .1, 3.30, 11.97), (0, -5.8, .36))
with obj('terracerail', room='court', col='mesh'): railing('p_red', [(-.9, TZ0 + .1), (TX0 + .1, TZ0 + .1), (TX0 + .1, 11.9)], .06, .95, 'mesh', 1.6, .02, fill='sheet_dark'); railing('p_red', [(1.9, TZ0 + .1), (TX1 - .1, TZ0 + .1), (TX1 - .1, 11.9)], .06, .95, 'mesh', 1.6, .02, fill='sheet_dark')
with at(.5, -.0, TZ0): None
for x, z, r in ((-7.0, 7.0, 0), (-2.0, 7.0, 40), (3.0, 7.0, 100), (8.0, 7.0, 200), (-7.0, 11.4, 70), (8.0, 11.4, 20)): put('palm', x, .06, z, r, 1 if z < 8 else .98, room='court', col='box' if z < 8 else 'none') if True else None
k = 0
for t, (x, z) in enumerate(((-5.2, 8.4), (-4.6, 10.6), (4.6, 8.4), (5.6, 10.6))):
    put(['bistro_red', 'bistro_green'][t % 2], x, .06, z, 20 * t, room='court')
    for a in (.6, 2.17, 3.74, 5.31): put('plastic_monobloc_chair_01', x + .74 * math.cos(a), .06, z + .74 * math.sin(a), 90 - math.degrees(a) + 180 * 0 + jit(8), .95, room='court', col='none'); spot('resto', x + .70 * math.cos(a), .06, z + .70 * math.sin(a), -90 - math.degrees(a), 'sit'); k += 1
    [put(it, x + dx, .06 + size('bistro_red')[1] + .002, z + dz, 40 * t, room='court', col='none') for it, dx, dz in (('beer', .12, .1), ('pint', -.14, .06), ('chips' if t % 2 else 'plate_used', .0, -.16))]
zone('resto', TX0, TX1, -.1, 2.9, TZ0, 11.9, 'court'); put('heater', -3.1, .06, 9.4, 0, room='court'); put('heater', 7.1, .06, 9.3, 0, room='court'); put('ashbin', 2.4, .06, 11.6, 0, room='court', col='none'); put('standing_chalkboard_01', 2.3, .06, 7.2, 10, room='court'); sign('menu', -1.75, 1.6, 11.994, (0, 0, -1), .001) if False else sign('palma', -4.55, 1.7, 11.994, (0, 0, -1), .4, 2)
with obj('terracebulbs', room='court', col='none'):
    for z in (7.4, 10.0): festoon((TX0 + .1, 2.86, z), (TX1 - .1, 2.86, z), 'court', sag=.22, every=.5, k=2400, lumen=900, rng=7)
with obj('name', room='sign', col='none'):
    with at(.5, 3.72, 11.86): letters('LEGEND', 'anton', 1.55, 'L.neon.0', .12, 'blk_metal', 1.12)
light('letters', 'point', .5, 4.4, 10.4, 'sign', 2200, 2700, 9, room='sign', colour=(1, .16, .10)); light('canopy', 'spot', 0, 2.95, 11.0, 'court', 1500, 2700, 6, (0, -1, 0), angle=130, inner=50, room='court')
with at(10.35, 3.2, 28.0): walllamp('bulkhead', 0, 0, 'court', 3600, 3500, 10, out=.6)
with at(12.8, 2.7, 28.0): walllamp('bulkhead', 0, 0, 'court', 1500, 2800, 7, out=.5)
print('terrace'); redraw()
# ================================================================ the entrance
view((4, 1.65, 12.8), (-3.8, 1.5, 14.4), 17); St.room = 'foyer'
with on('foyer', 'N', 2.6): box_set('box', 1.7, z=-1.0)
sign('box', 2.6, 2.5, 14.744, (0, 0, -1), .8); zone('box', 1.2, 4.4, -.1, 2.9, 12.9, 14.75, 'small')
with obj('foyerphotos', col='none', shadow=False): [photo(i, 'x', -4.2, 1, 12.9 + (k % 3) * .58, 1.35 + (k // 3) * .68, .38) for k, i in enumerate((0, 3, 5, 2, 4, 1))]
sign('hall', -2.6, 2.6, 14.744, (0, 0, -1), .5); sign('ears', -.6, 2.2, 14.744, (0, 0, -1), .5); sign('evac', -.6, 1.6, 14.744, (0, 0, -1), .38); [box('L.foyer.2700', x, 2.985, 13.5, .04, .015, 2.0, 0) if False else put(relit('downlight_x', 'foyer', 2700), x, 2.995, 13.5, 0, 1, room='foyer', col='none') for x in (-3, -1, 1, 3)]; light('foyer', 'point', -2, 2.6, 13.5, 'foyer', 900, 2700, 5, shadow=True); light('foyer', 'point', 2, 2.6, 13.5, 'foyer', 900, 2700, 5)
put('exit', 0, 2.7, 12.42, 180, room='foyer', col='none'); guards(0, 12.0, -1, 2.8)
St.room = 'wc_public'
with on('wc_public', 'E', 15.6): [stall((i - 1.5) * .98, .98, 1.5, 'chrome_red', 2.05, 'wc_public', True, i == 0, 5, 910 + i, i == 3) for i in range(4)]
with on('wc_public', 'W', 15.8): basins(0, 3, .7)
with on('wc_public', 'N', 5.6): urinals(0, 1, .7, div=False)
for z in (13.8, 16.6): lamp('panel', 6.4, 2.795, z, 'wc', 1200, 3600, 5)
print('entrance'); redraw()
# ================================================================ the black room
view((.5, 1.65, 22), (.5, 2.2, 38), 18); St.room = 'hall'
with obj('unterzug', col='none'):
    for z in (19.0, 23.5, 28.0, 32.5): ibeam('blk_metal', X0, z, X1, z, HY - .01, .36, .16)
    for x in (-6.4, 7.4): tube('galva', [(x, 4.25, 15.4), (x, 4.25, 34.6)], .22, 22); [box('blk_paint', x + (.21 if x < 0 else -.21), 4.18, z, .03, .14, .5, .002) for z in np.arange(17, 34, 2.4)]
with obj('neonlines', col='none'): [box('L.neon.0', x, 3.42, 25.0, .03, .03, 19.0, 0) for x in (X0 + .06, X1 - .06)]; box('L.neon.0', -1.6, 3.42, Z0_ + .06, 11.8, .03, .03, 0)
for z in (18.5, 24.5, 30.5): light('neonred', 'point', X0 + .5, 3.2, z, 'neon', 240, 2700, 6, colour=(1, .10, .06)); light('neonred', 'point', X1 - .5, 3.2, z, 'neon', 240, 2700, 6, colour=(1, .10, .06))
with obj('mirrorcolumns', col='mesh'): [(box('mirror_blk', x, 0, 21.6, .42, HY - .3, .42, .01), box('chrome', x, 0, 21.6, .46, .10, .46, .01)) for x in (-3.4, 4.6)] if 'mirror_blk' in MATS else [(box('chrome', x, 0, 21.6, .42, HY - .3, .42, .01), box('blk_paint', x, 0, 21.6, .46, .10, .46, .01)) for x in (-3.4, 4.6)]
with on('hall', 'S', -1.5):
    bar_set(7.4, 'chrome_red', 'steel', panel='frames', back='shelves', backmat='blk_metal', pend='pendant', pendy=1.95, drop=1.0, taps=3, workers=3, n=9, k=2600, seed=83, foot='chrome', h=1.1, lum=800)
    with at(0, 2.35, -.03): letters('LEGEND', 'pacifico', .42, 'L.neon.0', .04, 'blk_metal')
sign('drinks', 2.75, 1.9, Z0_ + .006, (0, 0, 1), .58); zone('hallbar', -5.4, 2.4, -.1, 3.2, Z0_, 18.6, 'hall'); [spot('kitchen', x, 0, 15.95, 180, 'work', '') for x in (3.2, 3.75)]; zone('kitchen', 2.9, 4.4, -.1, 3, Z0_, 16.6, 'small')
with on('hall', 'S', 3.5):
    with obj('panini', col='box'): box('steel', 0, 0, -.30, 1.5, .90, .56, .006)
    things([('electric_stove', -.35, -.30, 0), ('plates', .25, -.3, 0), ('baguettes', .55, -.3, 80)], .905)
# the altar of coffee
with on('hall', 'E', 20.4):
    with obj('altar'): box('chrome_red', 0, 0, -.34, 2.6, 1.04, .60, .02); box('marble', 0, 1.04, -.36, 2.76, .05, .74, .012); box('chrome', 0, .10, -.645, 2.5, .03, .012, .003); box('chrome', 0, .92, -.645, 2.5, .03, .012, .003); tube('chrome', [(-1.25, .22, -.78), (1.25, .22, -.78)], .02, 12)
    with at(0, 1.09, 0): put('machine', -.35, 0, -.02, 0, 1.05, col='none'); put('grinder', .62, 0, -.22, 0, col='none'); put('mugs', .98, 0, -.25, 0, col='none'); put('mugs', .98, 0, -.45, 90, col='none')
    [spot('bar', x, 0, -1.04, 0, 'stand', 'coffee beer water snack', (x, 1.3, 0)) for x in (-1.0, -.45, .1, .65)]; sign('macchina', 1.05, 1.95, -.004, (0, 0, -1), .34, 1); sign('caffe', -.95, 1.95, -.004, (0, 0, -1), .36, -1)
    [put(relit('downlight_x', 'bar', 3000), x, 2.9, -.55, 0, 1.2, col='none') for x in (-.7, .2, 1.0)]; tube('blk_metal', [(-1.2, 2.9, -.55), (1.4, 2.9, -.55)], .015, 8); light('altar', 'spot', -.1, 2.7, -.75, 'bar', 1400, 3000, 5, (0, -1, .25), angle=95, inner=40, shadow=True)
zone('bar', 7.0, X1, -.1, 3.2, 18.9, 22.0, 'hall')
with obj('wallphotos', col='none', shadow=False):
    q = random.Random(17)
    for k in range(34): u = 16.0 + (k % 17) * .82 + q.uniform(-.06, .06); photo(k * 5 % 6, 'x', X0, 1, u, 1.75 + (k // 17) * .82 + q.uniform(-.05, .05), q.choice([.36, .40, .46]), q.choice(['gilt', 'blk_paint', 'gilt', 'chrome']))
    for k in range(12): photo((k * 7 + 1) % 6, 'x', X1, -1, 23.2 + (k % 6) * .8 + 6.2 * 0 + (4.6 if k % 6 > 3 else 0), 1.75 + (k // 6) * .82, .42, 'gilt') if k % 6 < 0 else None
# the raised corner with railings
PX, PZ0, PZ1, PY = -4.5, 23.4, 30.2, .36
with obj('podest', layer='Ground', col='mesh'): plate('planks', [(X0, PZ0), (PX, PZ0), (PX, PZ1), (X0, PZ1)], PY); quad('chrome_red', (PX, 0, PZ0), (PX, 0, PZ1), (PX, PY, PZ1), (PX, PY, PZ0), (1, 0, 0)); [quad('chrome_red', (X0, 0, z), (PX, 0, z), (PX, PY, z), (X0, PY, z), (0, 0, s)) for z, s in ((PZ0, -1), (PZ1, 1))]
with obj('podeststep', layer='Ground', col='mesh'): box('blk_ply', PX + .16, 0, 26.8, .32, .18, 1.5, .006)
with obj('podestrail', col='mesh'): railing('chrome', [(X0 + .1, PZ0 + .05), (PX - .05, PZ0 + .05), (PX - .05, 26.0)], PY, .95, 'rails', 1.3); railing('chrome', [(PX - .05, 27.6), (PX - .05, PZ1 - .05), (X0 + .1, PZ1 - .05)], PY, .95, 'rails', 1.3)
with at(0, PY, 0):
    for z in (24.6, 27.0, 29.2):
        with obj('booth', col='box'): rbox('leather_blk', X0 + .34, 0, z, .62, .44, 1.5, .05, 3); rbox('leather_blk', X0 + .10, .40, z, .18, .62, 1.5, .05, 3)
        put('bistro_wood', X0 + 1.15, 0, z, 0, room='hall', col='none')
        for d in (-.4, .4): spot('tiers', X0 + .42, 0, z + d, 90, 'sit', '', (XC, 2, 38)) if False else None
for z in (24.6, 27.0, 29.2): [spot('tiers', X0 + .42, PY, z + d, 90, 'sit', '', (XC, 2, 38)) for d in (-.4, .4)]
stage_set(XC, 35.5, 9.2, 5.9, 1.0, 0, 3.2, HY - .1, mon=1, pa=5.3, rear=41.35, stick=16, truss=9.6, bright=1.35)
with at(XC, 0, 25.4): foh_set(3.6, 2.0, .2, 'velvet')
zone('foh', -1.6, 2.6, -.1, 3.6, 24.0, 26.8, 'hall')
with on('hall', 'E', 25.6): merch_set(3.6, lampy=2.6)
with obj('wingdeck', room='wings', layer='Ground'):
    for a, b in ((X0, -4.1), (5.1, X1)): plate('blk_ply', [(a, 35.5), (b, 35.5), (b, Z1_), (a, Z1_)], 1.0); quad('blk_ply', (a, 0, 35.52), (b, 0, 35.52), (b, 1.0, 35.52), (a, 1.0, 35.52), (0, 0, -1))
    plate('blk_ply', [(X1, 38.5), (9.3, 38.5), (9.3, 40.7), (X1, 40.7)], 1.0)
    with at(-6.8, 0, 34.1): stair(1.0, 5, .2, .28, 'blk_ply', nose='alu', rails=(1,))
with obj('blacks', room='wings', col='none'):
    for a, b in ((-6.2, -4.25), (5.25, X1 - .05)): curtain('velvet', (a, 35.6), (b, 35.6), 1.02, 4.7, .2, .055, 6, 8); tube('blk_metal', [(a - .1, 4.73, 35.6), (b, 4.73, 35.6)], .024, 10)
with obj('wingblack', room='wings', col='box'): box('void', -5.2, 1, 35.63, 2.0, 2.3, .03, 0)
with obj('wingblack', room='wings', col='box'): box('void', 6.85, 1, 35.63, 3.4, 2.3, .03, 0)
for i in range(10): put('barrier', XC - 4.5 + i, 0, 34.1, 0, room='hall')
with obj('hallsigns', col='none', shadow=False): sign('way', X1 - .006, 2.4, 31.4, (-1, 0, 0), .55); [sign('poster%d' % i, X1 - .006, 1.8, z, (-1, 0, 0), .52, r) for i, z, r in ((0, 28.6, 1), (2, 29.2, -1), (4, 29.8, 0), (1, 32.6, 1))]
put('exit', -2.6, 2.62, Z0_ + .06, 180, room='hall', col='none'); put('extinguisher', -1.3 + 5.4, 0, 18.7, 180, room='hall', col='none') if False else put('extinguisher', X1 - .2, 0, 32.0, 90, room='hall', col='none'); put('hosereel', X1 - .01, 1.4, 33.0, 90, room='hall', col='none')
stains([(-4, 8, 22, 34)], 40, 61, .002, (.15, .8)); mess([(-4, 8, 22, 34)], 16)
lk = (XC, 2.2, 38); q = random.Random(10)
for x, z in ((-3.2, 23.0), (-2.6, 25.8), (3.4, 24.0), (4.8, 24.6), (5.2, 27.6), (-3.4, 28.4), (3.0, 27.8), (.6, 28.2), (-.6, 22.8), (5.6, 23.0)): spot('tiers', x, 0, z, q.uniform(-10, 10), 'stand', '', lk)
pit_spots(-3.6, 4.8, 30.2, 33.0, 20, 0, lk); zone('pit', PX, X1, -.2, 4.8, 29.8, 35.5, 'hall'); zone('tiers', PX, 7.0, -.2, 4.8, 21.8, 29.8, 'hall'); zone('tiers', X0, PX, -.2, 4.8, 22.4, 31, 'hall')
crowd((-3.8, 5.0, 31.6, 33.7, 0, True, 0), (-4.0, 6.4, 28.0, 31.6, 0, False, .3), (-4.0, -2.0, 22.6, 28.0, 0, False, .6), (3.2, 6.4, 22.6, 28.0, 0, False, .65)); Plan.site.update(crowdDoor=[-2.6, 0, 15.9], echo='hall')
for z in (20.0, 25.0, 30.0):
    for x in (-3.2, 4.2): put(relit('batten_x', 'hall_work', 4200), x, HY - .38, z, 90, 1.2, room='hall', col='none'); light('hall_work', 'point', x, 4.1, z, 'hall_work', 4600, 4200, 11)
light('hall_work_s', 'spot', XC, 4.6, 26.5, 'hall_work', 14000, 4200, 15, (0, -1, .04), angle=152, inner=90, shadow=True)
for x, z in ((-2.4, 22.6), (3.4, 22.6), (-2.4, 27.6), (3.4, 27.6), (.5, 31.0)): put(relit('downlight_x', 'hall_house', 2700), x, HY - .37, z, 0, 1.6, room='hall', col='none'); light('house', 'spot', x, 4.35, z, 'hall_house', 1700, 2700, 8, (0, -1, 0), angle=100, inner=30, shadow=x < 0 and z < 24)
for z in (24.6, 27.0, 29.2): lamp('pendant', X0 + 1.15, HY - .35 if False else 3.4, z, 'hall_house', 300, 2500, 4, drop=.6); hang('blk_metal', X0 + 1.15, z, 3.4, HY)
for x, z, ry, p in ((6.4, 37.0, 262, 'stand'), (8.0, 37.6, 255, 'lean'), (7.4, 41.0, 235, 'stand'), (-5.2, 38.2, 95, 'stand'), (-6.6, 40.6, 105, 'lean')): spot('wings', x, 1.0, z, ry, p, '', (XC, 2.4, 38))
zone('wings', X0, -4.1, .5, 4.8, 35.5, Z1_, 'hall'); zone('wings', 5.1, X1, .5, 4.8, 35.5, Z1_, 'hall')
with at(0, 1, 0): cases([('case_long', -7.1, 38.2, 90, 2), ('case_cube', -7.1, 39.6, 90, 1), ('case_cube', 8.1, 36.3, 90, 1)], 'wings'); things([('towels', -7.1, 39.6, 0, .62), ('waterpack', 8.1, 36.3, 5, .62)], 0, room='wings')
for x in (-5.8, 6.8): light('wing', 'point', x, 3.0, 38.6, 'running', 100, 6000, 5, room='wings', colour=(.12, .25, 1)); light('wing_work', 'point', x, 4.3, 38.6, 'stage_work', 1800, 4200, 7, room='wings'); put('batten_stage_work', x, HY - .02, 38.6, 90, room='wings', col='none')
print('black room'); redraw()
# ================================================================ behind
St.room = 'load'; view((10.35, 1.65, 28.9), (10.35, 1.9, 40), 17)
with at(10.35, 0, 34.0): ramp(2.05, 1.0, 3.6, 'blk_ply', rails=(1,), rail='p_yellow')
with obj('loadfloor', layer='Ground'): plate('conc_polish', [(9.3, 28.35), (11.4, 28.35), (11.4, 34.02), (9.3, 34.02)], 0); plate('blk_ply', [(9.3, 37.6), (11.4, 37.6), (11.4, Z1_), (9.3, Z1_)], 1.0)
for z in (30.4, 35.0, 39.8): put(relit('batten_x', 'load', 3900), 10.35, 3.295, z, 90, room='load', col='none'); light('load', 'point', 10.35, 2.9, z, 'load', 1700, 3900, 7, shadow=z == 35.0)
cases([('case_long', 9.66, 31.4, 90, 2), ('case_low', 9.66, 32.9, 90, 2)], 'load'); things([('hand_truck', 11.2, 30.8, 90), ('keg', 11.1, 32.2, 0), ('keg', 11.1, 32.65, 0), ('keg', 11.1, 32.4, 0, .62)], 0, col='box', room='load')
with obj('loadsigns', col='none', shadow=False): sign('stage_r', 11.394, 1.8, 33.4, (-1, 0, 0), .4); sign('day', 9.306, 1.65, 30.0, (1, 0, 0), .22); stick_wall((11.398, 35.0), (11.398, 41.4), 1.9, 2.9, 50, 1, seed=95, scr=8, clump=7)
for x, z, y, ry, p in ((10.6, 28.9, 0, 0, 'stand'), (11.1, 33.6, 0, -90, 'lean'), (9.65, 30.0, 0, 90, 'lean'), (10.4, 38.4, 1.0, 200, 'stand'), (11.1, 41.0, 1.0, -90, 'lean')): spot('stairs', x, y, z, ry, p)
St.room = 'corridor'
for x, z, r in ((12.6, 29.4, 'corridor'), (12.27, 33.4, 'corridor_b'), (12.27, 38.4, 'corridor_b')): lamp('panel', x, 2.695, z, 'corridor', 950, 3700, 5, shadow=z < 30, room=r)
with obj('corsigns', col='none', shadow=False): sign('wifi', 12.9, 1.65, 30.394, (0, 0, -1), .001) if False else sign('wifi', 13.35, 1.65, 30.394, (0, 0, -1), .22); sign('evac', 12.27, 1.65, 41.644, (0, 0, -1), .36); [sign('poster%d' % i, 11.606, 1.65, z, (1, 0, 0), .5, r) for i, z, r in ((3, 32.4, 1), (5, 33.1, -1), (0, 36.4, 0))]; photo(2, 'x', 11.6, 1, 38.6, 1.6); photo(4, 'x', 11.6, 1, 39.2, 1.62)
for x, z, ry, p in ((11.85, 30.1, 90, 'lean'), (11.85, 31.6, 90, 'lean'), (12.7, 32.2, 270, 'lean'), (11.85, 35.2, 90, 'lean'), (12.3, 38.6, 0, 'stand'), (12.3, 41.2, 180, 'stand')): spot('corridor', x, 0, z, ry, p)
St.room = 'office'
with on('office', 'N', 14.9): office_set(1.4, 15)
sign('busta', 15.644, 1.6, 29.6, (-1, 0, 0), .32, 1); [spot('office', x, 0, z, r, 'stand') for x, z, r in ((14.3, 28.95, 40), (15.3, 28.75, 0))]; lamp('panel', 14.8, 2.695, 29.3, 'office', 1000, 3600, 4, shadow=True)
St.room = 'dressing'; view((13.5, 1.65, 31), (15, .9, 35.4), 16)
with on('dressing', 'S', 14.4): sofa('sofa_02', 0, -.44, 0, 2, s=.88)
with on('dressing', 'E', 33.0): sofa('sofa_03', 0, -.46, 0, 3, s=.80)
with on('dressing', 'N', 14.4): mirror_table(0, 2.3, 2)
with on('dressing', 'W', 32.4): snack_table(0, 1.2, seed=47)
with on('dressing', 'W', 35.0): put('fridge_small', 0, 0, -.3, 0)
with obj('drphotos', col='none', shadow=False): [photo(i, 'x', 13.15, 1, 31.2 + k * .5, 1.75 + (.5 if k > 3 else 0), .30) for k, i in enumerate((1, 0))]; sign('poster2', 14.4, 1.8, 30.606, (0, 0, 1), .5, 1)
for x, z, ry, o in ((14.05, 32.1, -90, 'snack water beer coffee'), (14.05, 32.7, -90, 'water beer snack coffee'), (14.1, 33.9, 100, 'warmup stretch call_home'), (14.1, 34.5, 60, '')): spot('dressing', x, 0, z, ry, 'stand', o)
spot('dressing', 13.5, 0, 34.45, 90, 'lean', ''); spot('dressing', 15.2, 0, 34.5, 250, 'stand', '')
for z in (32.0, 34.3): lamp('globe', 14.4, 2.695, z, 'dressing', 800, 2700, 4.5, drop=.45, shadow=z < 33)
St.room = 'dressing2'                                                            # tonic water, and a sofa
q = random.Random(27)
with on('dressing2', 'E', 37.2):
    for i in range(5): [St_put(q.choice(['crate_yellow', 'crate_yellow', 'crate_red']), -1.05 + i * .46, .285 * j, -.22, jit(5)) for j in range(q.choice([1, 2, 3, 3, 4]) if i not in (1, 2) else 1)]
with on('dressing2', 'N', 14.2): sofa('sofa_02', 0, -.44, 0, 2, 'dressing2', .84)
with on('dressing2', 'S', 14.2): mirror_table(0, 1.6, 1, 'dressing2', kind='plain', lum=480, place='dressing2')
sign('tonica', 13.156, 1.6, 38.1, (1, 0, 0), .34, 2); [spot('dressing2', x, 0, z, r, 'stand') for x, z, r in ((13.6, 37.0, 60), (14.4, 37.3, 300), (14.0, 36.75, 200))]; lamp('panel', 14.4, 2.695, 37.2, 'dressing2', 1000, 3300, 4.5, shadow=True)
St.room = 'shower'
with on('shower', 'E', 39.42): shower_set(0, 1.0, .92, 'curtain', 'cloth_white')
with on('shower', 'S', 14.1): hooks(0, 5, 1.65, .2, [('towel_hung', 1), ('towel_hung_b', 3)], 'steel')
lamp('panel', 14.2, 2.595, 39.4, 'shower', 800, 3700, 3.5)
St.room = 'wc_back'
with on('wc_back', 'E', 40.95): put('wc', 0, 0, -.34, 0, col='box'); spot('wc_back', 0, 0, -.98, 0, 'stand', 'toilet')
with on('wc_back', 'N', 14.1): put('sink', 0, .86, 0, 0, (.8, 1, .7)); put('tap', 0, .86, -.06, 0, (.9, .9, .9), col='none', kind='tap', args=dict(sound='tap', seconds=6, what='tap')); spot('wc_back', 0, 0, -.6, 0, 'stand', 'wash_face')
lamp('panel', 14.3, 2.595, 40.95, 'wc_back', 700, 3700, 3.5)
finish_site()
V_ = [((XC, 1.65, 28.6), (XC, 2.4, 39)), ((XC, 2.65, 39.6), (XC, 2.2, 16)), ((7.6, 1.65, 32.6), (-6.4, 1.6, 21)), ((-6.6, 1.65, 20.2), (7, 1.5, 19.6)), ((5.9, 1.65, 21.4), (8.5, 1.35, 20.3)), ((3.6, 1.65, 22.6), (-3.6, 1.6, 15.4)), ((-5.6, PY + 1.6, 29.4), (-6.6, 1.4, 22)), ((3.9, 1.65, 12.8), (-4, 1.5, 14.2)), ((-.2, 1.7, 7.2), (-7, 1.2, 10.8)), ((13.4, 1.65, 31.0), (15.2, .9, 35.4)), ((13.4, 1.65, 36.2), (15.3, .7, 38.2)), ((12.2, 1.65, 28.8), (12.3, 1.5, 40)), ((-5.6, 1.7, -8.0), (1.0, 3.2, 12)), ((22, 1.7, 16), (12, 2.0, 28)), ((10.35, 1.65, 28.9), (10.2, 1.8, 40)), ((5.2, 1.65, 12.9), (7.9, 1.1, 17))]
shots('milan', V_)
looks(*[(s, m, *V_[i]) for s, m, i in (('work', 690, 0), ('doors', 1160, 0), ('doors', 1200, 1), ('doors', 1200, 2), ('doors', 1200, 3), ('doors', 1160, 4), ('doors', 1200, 5), ('doors', 1200, 6), ('doors', 1160, 7), ('work', 690, 8), ('doors', 1200, 8), ('doors', 1160, 9), ('work', 690, 10), ('work', 690, 11), ('work', 690, 12), ('doors', 1200, 12), ('work', 690, 13), ('work', 690, 14), ('work', 690, 15), ('work', 690, 5))])
