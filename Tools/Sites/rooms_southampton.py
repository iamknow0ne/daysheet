"""The Loft, Southampton: upstairs over a pub. The audience turns twice on a stair whose carpet has given up and comes out under the roof trusses; two beams hang so low that they wear foam, and the foam wears the names of those who found them. The load-in is an iron stair outside, under a hoist that has not moved since 2011. The pub downstairs feeds everybody; backstage is the old landlord's flat, with his wallpaper, and one shower whose electric box hums."""
view((.5, 5.85, 9), (.5, 5.8, 26), 18); X0, X1, HZ0, HZ1, XC, F, EA, RI = -6.6, 7.6, 7.2, 29.6, .5, 4.2, 7.75, 10.7; BR, BK, TI = 'red_brick', 'brick_black', 'timber_dark'; ED = 23.4; DK = F + .6
mats(dict(bottle=_c((.02, .10, .05), (.4, .75)), lintstone=_t('concrete_wall_008', 2.5, (1.15, 1.08, .96), (0, .35)), carpet_worn=_t('dirty_carpet', 1.6, (.62, .16, .13), (0, .15)), carpet_pub=_t('dirty_carpet', 1.3, (.46, .13, .20), (0, .15)), foamblack=_c((.035, .035, .04), (0, .12)), gold=_c((.72, .50, .16), (.4, .65)), leafy=_c((.06, .17, .05), (0, .3)), petal=_c((.62, .04, .12), (0, .3)), petal2=_c((.72, .56, .62), (0, .3))))
# ---- plan: the street floor
WG = dict(W='wallpaper_green', E='wallpaper_green', S='wallpaper_green', N='wallpaper_green'); CR = 'p_cream'
room('resto', X0, 2.1, 2.4, 13.6, 0, 3.3, WG, 'carpet_pub', 'p_cream', 'veneer_red', ('veneer_red', 1.15), .45, 'resto', 'small', ev=.14)
room('lobby', 2.3, 4.9, 2.4, 8.4, 0, 3.6, dict(W='p_ox', E=BR, S=BR, N='p_ox'), 'tile_red', 'white_plaster', None, ('bottle', 1.2), .5, '', 'corridor', ev=.14)
room('stairfoot', 5.1, X1, 7.2, 8.4, 0, 3.6, dict(W=BR, E='p_ox', S='p_ox', N='p_ox'), 'tile_red', 'white_plaster', None, ('bottle', 1.2), .5, '', 'corridor', ev=.1)
room('stairhall', 5.1, X1, 2.4, 7.0, 0, 7.6, dict(W='p_ox', E='p_ox', S='p_ox', N='p_ox'), 'tile_red', 'white_plaster', None, None, .5, '', 'corridor', ev=.12)
room('kitchen', 2.3, X1, 8.6, 13.6, 0, 3.0, 'tile_white', 'tile_floor', 'ceil_white', None, None, .62, 'kitchen', 'small', ev=.2)
room('corridor', -.9, 1.2, 13.8, 19.1, 0, 2.7, dict(W='wallpaper', E='wallpaper', S='wallpaper', N='wallpaper'), 'carpet_brown', 'ceil_white', None, None, .5, 'corridor', 'corridor', ev=.12, name='corridor_b')
room('corridor', -1.0, X1, 19.3, 20.9, 0, 2.7, dict(W='wallpaper', E='wallpaper', S='wallpaper', N='wallpaper'), 'carpet_brown', 'ceil_white', None, None, .5, 'corridor', 'corridor', ev=.12)
room('dressing', X0, -1.1, 13.8, 19.1, 0, 2.7, 'wallpaper_rose', 'carpet_brown', 'ceil_white', 'white_paint', None, .5, 'dressing', 'small', .4, ev=.16)
room('dressing2', X0, -1.2, 19.3, 24.4, 0, 2.7, dict(W=CR, E='wallpaper', S='wallpaper', N='wallpaper'), 'lino_warm', 'ceil_white', 'white_paint', None, .52, 'dressing2', 'small', .3, ev=.16)
room('wc_back', 1.4, 3.1, 15.8, 19.1, 0, 2.6, dict(W='p_mint', E='p_mint', S='tile_white', N='p_mint'), 'lino_warm', 'ceil_white', None, None, .6, 'wc_back', 'small', .8)
room('shower', 3.3, 5.0, 15.8, 19.1, 0, 2.6, dict(W='tile_green', E='tile_green', S='tile_green', N='p_white'), 'tile_floor', 'ceil_white', None, None, .6, 'shower', 'small', .8)
room('office', 5.2, X1, 15.8, 19.1, 0, 2.7, CR, 'carpet_brown', 'ceil_white', None, None, .58, 'office', 'small', .3, ev=.12)
room('corridor', 6.3, X1, 21.1, 27.3, 0, F - .2, dict(W=CR, E=BR, S=CR, N=CR), 'carpet_brown', None, None, None, .45, 'corridor', 'corridor', ev=.12, name='corridor_c', top=True)
# ---- plan: under the roof
room('wc_public', X0, -1.4, 2.4, 7.0, F, F + 2.9, dict(W='tile_white', E='tile_white', S='p_ox', N='p_ox'), 'tile_floor', 'charcoal', None, None, .5, 'wc_public', 'small', .3, TI)
room('shop', -1.2, 4.9, 2.4, 7.0, F, F + 2.9, dict(W=BK, E=BK, S=BK, N=BK), 'planks', 'boards_dark', None, None, .35, '', 'small', ev=.08)
room('hall', X0, X1, HZ0, HZ1, F, EA, dict(W=BK, E=BK, S=BK, N='blk_brick'), None, None, None, None, .3, '', 'hall', ev=.05, top=True)
for a in (('z', 2, -7, 8, -.15, 8, -1, 'front'), ('x', -7, 2, 30, -.15, 8, -1, 'side'), ('x', 8, 2, 30, -.15, 8, 1, 'side'), ('z', 30, -7, 8, -.15, 8, 1, 'side')): outer(BR, *a)
def tag(item, side=1, w_=.26): return lambda s, w, h: sign(item, s * w / 2, 1.6, .023 * side, (0, 0, side), w_)
door('public', 'z', 2.2, 4.0, 1.5, 2.3, 0, 'bottle', double=True, into=-1, style='port', back='bottle', en='The Loft', fr='The Loft', trim='lintstone', room='outside')
hole('x', 2.2, 4.3, 1.1, 0, 2.2, 'hole', 'veneer_red', step='carpet_pub'); hole('x', 5.0, 7.8, 1.05, 0, 2.25, 'hole', BR, step='tile_red'); hole('z', 7.1, 5.73, 1.12, 0, 2.3, 'hole', 'p_ox', step='tile_red')
hole('z', 7.1, 6.98, 1.14, F, F + 2.25, 'hole', TI, step='carpet_worn'); hole('z', 7.1, 1.85, 3.6, F, F + 2.4, 'hole', TI, step='planks')
door('wc', 'z', 7.1, -3.6, .95, 2.0, F, 'p_ox', into=-1, hinge=0, en='Toilets', fr='Toilettes', trim=TI, room='hall', extra=lambda s, w, h: sign('wc', s * w / 2, 1.58, .022, (0, 0, 1), .4))
door('load', 'x', 7.8, 10.0, 1.6, 2.3, F, 'dark_grey', double=True, into=-1, style='fire', back='bottle', en='Load-in', fr='Chargement', trim='iron', room='outside')
door('backstage', 'x', 7.8, 20.1, 1.0, 2.1, 0, 'bottle', into=1, hinge=1, back=CR, en='Artists', fr='Artistes', trim='lintstone', room='outside')
door('resto', 'z', 13.7, .15, .9, 2.05, 0, 'veneer_red', into=-1, hinge=0, room='corridor_b', trim='veneer_red', en='Pub', fr='Pub', start=1, extra=lambda s, w, h: sign('private', s * w / 2, 1.6, -.024, (0, 0, -1), .26)); hole('x', 2.2, 11.2, .95, 0, 2.1, 'hole', 'veneer_red', step='tile_floor'); hole('z', 19.2, .15, 1.2, 0, 2.15, 'hole', 'white_paint', step='carpet_brown')
door('stage', 'z', 21.0, 6.95, .98, 2.05, 0, 'dark_grey', into=-1, hinge=1, style='fire', back=CR, en='Stage', fr='Scène', trim='white_paint', room='corridor', start=1)
door('dressing', 'x', -1.0, 17.6, .84, 2.0, 0, 'white_paint', into=-1, hinge=1, lock='dressing', room='corridor_b', trim='white_paint', extra=tag('dress1', 1)); door('dressing2', 'x', -1.1, 20.1, .84, 2.0, 0, 'white_paint', into=-1, hinge=0, lock='dressing2', room='corridor', trim='white_paint', extra=tag('dress2', 1))
door('wc_back', 'z', 19.2, 2.3, .8, 2.0, 0, 'white_paint', into=-1, hinge=0, lock='wc_back', room='corridor', trim='white_paint', extra=lambda s, w, h: paper('p_both', s * w / 2, 1.6, .023, (0, 0, 1), .15, 0)); door('shower', 'z', 19.2, 4.2, .8, 2.0, 0, 'white_paint', into=-1, hinge=0, lock='shower', room='corridor', trim='white_paint', extra=tag('shower', 1)); door('office', 'z', 19.2, 5.8, .82, 2.0, 0, 'white_paint', into=-1, hinge=0, room='corridor', trim='white_paint', en='Production', fr='Production', start=1, extra=tag('office', 1))
for x in (-5.0, -2.25, .5): window('z', 2.2, x, 1.9, .85, 2.65, 'bottle', 4, 3, 'glass', .8, sill='lintstone', reveal='veneer_red')
window('z', 2.2, 6.4, 1.1, 3.1, 4.9, 'white_paint', 2, 4, 'glass', .7, sill='lintstone', reveal='p_ox')
for x, g, rv in ((-5.3, 'glass_frost', 'p_ox'), (-2.9, 'glass_frost', 'p_ox'), (.3, 'glass_dirty', BK), (3.2, 'glass_dirty', BK)): window('z', 2.2, x, 1.1, F + .85, F + 2.45, 'white_paint', 2, 4, g, .6, sill='lintstone', reveal=rv)
for z, r_ in ((10.6, 'tile_white'), (17.4, CR)): window('x', 7.8, z, 1.1, 1.0, 2.2, 'white_paint', 2, 4, 'glass', .8, sill='lintstone', reveal=r_)
for z in (15.6, 21.9): window('x', -6.8, z, 1.2, .95, 2.15, 'white_paint', 2, 4, 'glass', .8, sill='lintstone', reveal=CR)
for z in (13.6, 17.6, 21.6): window('x', 7.8, z, .9, F + 1.3, F + 2.4, 'white_paint', 2, 2, 'glass_dirty', .35, sill='lintstone', reveal=BK)
raise_walls(); trims(); windows(); print('walls'); redraw()
# ================================================================ outside: a brick pub, and an iron stair up its side
pitched_roof((-7, 8, 2, 30), 8.0, 11.0, 'slate', .3, 'z', BR); St.room = 'outside'
with obj('front_dress', room='outside', col='none'):
    box('bottle', -2.35, -.12, 1.94, 9.1, .92, .14, .008); [box('bottle', x, .8, 1.93, .34, 2.1, .16, .008) for x in (-6.75, -3.62, -.87, 1.95)]; box('bottle', -2.35, 2.88, 1.88, 9.3, .62, .26, .01); box('gold', -2.35, 2.92, 1.742, 9.2, .012, .010, .001); box('gold', -2.35, 3.42, 1.742, 9.2, .012, .010, .001); moulding('bottle', [(0, 0), (.06, .02), (.10, .10), (.20, .13), (.21, .20), (0, .22)], [(2.3, 1.76), (-7.0, 1.76)], 3.50, False, 1)
    [box('gold', x + s * .72, .02, 1.868, .012, .62, .006, 0) or box('gold', x, .02 + (.62 if s > 0 else 0), 1.868, 1.45, .012, .006, 0) for x in (-5.0, -2.25, .5) for s in (-1, 1)]
    for x in (-5.3, -2.9, .3, 3.2, 6.4): y = (F + 2.45) if x < 6 else 4.9; box('lintstone', x, y, 1.96, 1.5, .24, .10, .01); box('lintstone', x, y - .02, 1.93, .22, .32, .10, .012)
    box('lintstone', .5, 7.05, 1.95, 15.1, .16, .12, .012); [box(BR, .5, 7.86 + i * .07, 1.97 - i * .04, 15.0, .07, .10 + i * .04, .002) for i in range(2)]; [tube('zinc', [(x, 7.9, 1.90), (x, 0, 1.90)], .05, 12) for x in (-6.93, 2.45, 7.93)]
    box('lintstone', 4.0, 2.36, 1.93, 2.1, .28, .16, .012); [box('lintstone', 4.0 + s * .93, -.12, 1.95, .24, 2.5, .12, .01) for s in (-1, 1)]; box('lintstone', 4.0, -.12, 1.72, 2.2, .14, .5, .015)
    box('bottle', 3.0 - .52, 5.4, 1.35, .05, .95, .85, .008); box('gold', 2.48, 5.36, 1.35, .07, .04, .9, .004); tube('iron', [(2.48, 6.5, 1.95), (2.48, 6.5, .9)], .016, 8); [tube('iron', [(2.48, 6.5, z), (2.48, 6.35, z)], .008, 6) for z in (1.05, 1.65)]
    q = random.Random(8)
    for x in (-6.75, -3.62, -.87, 1.95):                                         # hanging baskets
        tube('iron', [(x, 2.72, 1.86), (x, 2.80, 1.42), (x, 2.70, 1.40)], .010, 8, .04); [tube('iron', [(x, 2.70, 1.40), (x + .17 * math.cos(a), 2.36, 1.40 + .17 * math.sin(a))], .003, 5, 0) for a in (0, 2.1, 4.2)]; lathe('timber_dark', [(0, 2.16), (.10, 2.18), (.18, 2.28), (.19, 2.37)], x, 0, 1.40, 14)
        for i in range(46): a, r_ = q.uniform(0, 6.28), q.uniform(.05, .27); s = q.uniform(.025, .055); yy = 2.40 + .10 * (1 - r_ / .27) - (.26 * q.random() if r_ > .2 else 0); lathe(q.choice(['leafy', 'leafy', 'leafy', 'petal', 'petal2']), [(0, -s), (s * .8, -s * .5), (s, 0), (s * .7, s * .6), (0, s)], x + r_ * math.cos(a), yy, 1.40 + r_ * math.sin(a), 6)
with obj('pubname', room='sign', col='none'):
    with at(-2.35, 3.0, 1.74): letters('THE IDLE CORMORANT', 'abril', .30, 'gold', .03, 'gold')
    with at(4.0, 2.82, 1.80): letters('THE LOFT', 'archivo', .30, 'L.sign.2800', .05, 'blk_metal')
sign('cormorant', 2.452, 5.875, 1.35, (-1, 0, 0), .78); sign('cormorant', 2.508, 5.875, 1.35, (1, 0, 0), .78); [tube('brass', [(x, 3.62, 1.80), (x, 3.72, 1.50), (x, 3.62, 1.36)], .010, 8, .04) for x in (-5.6, -3.4, -1.3, .9)]
for x in (-4.5, -.2): light('fascia', 'point', x, 3.55, 1.25, 'sign', 520, 2500, 4.5, room='sign')
light('letters', 'point', 4.0, 2.95, 1.2, 'sign', 800, 2800, 5, room='sign'); IW, IL = 1.3, 9.7                                      # the iron stair
with obj('ironstair', room='outside', layer='Ground', col='mesh'):
    plate('grating', [(8.02, 8.95), (IL, 8.95), (IL, 11.1), (8.02, 11.1)], F); plate('blk_metal', [(8.02, 8.95), (IL, 8.95), (IL, 11.1), (8.02, 11.1)], F - .06, False); [quad('blk_metal', (a[0], F - .06, a[1]), (b[0], F - .06, b[1]), (b[0], F, b[1]), (a[0], F, a[1]), n) for a, b, n in (((8.02, 8.95), (IL, 8.95), (0, 0, -1)), ((IL, 8.95), (IL, 11.1), (1, 0, 0)), ((8.02, 11.1), (IL, 11.1), (0, 0, 1)))]
with at(9.0, 0, 11.1 + 22 * .27, 180): stair(IW, 22, F / 22, .27, 'grating', nose=None, rails=(1, -1), rail='p_ox', closed=False)
with obj('ironframe', room='outside', col='mesh'):
    [beam('p_ox', (x, .04, 11.1 + 22 * .27), (x, F - .06, 11.1), .035, .24) for x in (9.0 - IW / 2 - .02, 9.0 + IW / 2 + .02)]; [box('p_ox', x, 0, z, .12, F - .06, .12, .004) for x, z in ((IL - .08, 9.05), (IL - .08, 11.0), (8.14, 9.05))]; [box('p_ox', (8.02 + IL) / 2, F - .22, z, IL - 8.02, .16, .08, .004) for z in (9.0, 11.05)]; beam('p_ox', (IL - .08, .3, 9.05), (IL - .08, F - .3, 11.0), .02, .07); beam('p_ox', (IL - .08, .3, 11.0), (IL - .08, F - .3, 9.05), .02, .07); [box('p_ox', 9.0 + s * (IW / 2 + .02), 0, 14.1, .10, 2.0, .10, .004) for s in (-1, 1)]
    railing('p_ox', [(8.06, 8.99), (IL - .04, 8.99), (IL - .04, 11.06)], F, 1.05, 'bars', 1.2)
with obj('deadhoist', room='outside', col='none'): ibeam('iron', 7.9, 10.0, 9.9, 10.0, F + 3.05, .22, .12); beam('iron', (8.0, F + 2.2, 10.0), (9.3, F + 2.86, 10.0), .06, .06); [tube('corten', [(9.2 + s * .05, F + 2.5, 10.0), (9.2 + s * .05, F + 1.35 + .2 * s, 10.0)], .009, 7) for s in (-1, 1)]; tube('corten', [(9.15, F + 1.15, 10.0), (9.15, F + 1.0, 10.0), (9.22, F + .93, 10.0), (9.29, F + 1.0, 10.0)], .014, 8, .03)
put('hoist', 9.2, F + 2.42, 10.0, 0, room='outside', col='none'); sign('hoist', 8.012, F + 1.65, 11.35, (1, 0, 0), .5, -2); sign('loadin', 8.012, 1.7, 18.0, (1, 0, 0), .5)
with at(8.0, F + 2.75, 9.2, -90): walllamp('bulkhead', 0, 0, 'court', 2600, 3600, 9, out=.4)
with at(8.0, 2.9, 17.4, -90): walllamp('bulkhead', 0, 0, 'court', 2600, 3600, 9, out=.5)
with at(8.0, 2.45, 20.95, -90): walllamp('bulkhead', 0, 0, 'court', 1100, 2700, 6, out=.4)
for i, (z, n) in enumerate(((22.6, 2), (23.3, 3), (24.0, 2))): [put('keg', 8.45, .60 * j, z, 40 * j, room='outside', col='box') for j in range(n - 1)]
print('outside'); redraw()
# ================================================================ the loft
view((.5, 5.85, 9), (.5, 5.8, 26), 18); St.room = 'hall'; TZ = [9.4 + 4.0 * i for i in range(5)] + [28.6]
def slope(x): return EA + (RI - EA) * (1 - abs(x - XC) / (X1 - XC))
with obj('floor', layer='Ground', col='mesh'): plate('planks', [(X0, HZ0), (X1, HZ0), (X1, 23.6), (X0, 23.6)], F); plate('planks', [(X0, 23.6), (6.3, 23.6), (6.3, HZ1), (X0, HZ1)], F)
with obj('rug', layer='Ground', col='none', shadow=False): plate('carpet_worn', [(-3.4, HZ0), (X1, HZ0), (X1, 11.0), (-3.4, 11.0)], F + .004)
with obj('dach', layer='Ground', col='none'): inner_roof(X0, X1, HZ0, HZ1, EA, RI, 'boards_dark', BK)
for z in TZ:                                                                     # queen post trusses, older than the pub
    with obj('truss', col='none'):
        box(TI, XC, EA - .20, z, 14.2, .28, .20, .012); [beam(TI, (x, EA - .05, z), (XC, RI - .10, z), .17, .24, .01) for x in (X0 + .05, X1 - .05)]; box(TI, XC, EA + .05, z, .18, RI - EA - .25, .18, .01); [beam(TI, (XC + s * .1, EA + .25, z), (XC + s * 3.6, slope(XC + s * 3.6) - .16, z), .13, .13, .008) for s in (-1, 1)]; box('iron', XC, EA - .23, z, .26, .34, .23, .004); [beam(TI, (x + s * .05, F + 2.35, z), (x + s * 1.25, EA - .18, z), .13, .15, .008) for s, x in ((1, X0), (-1, X1))]
        for s, x in ((1, X0), (-1, X1)): box('lintstone', x + s * .09, F + 2.15, z, .20, .20, .28, .01); box(TI, x + s * .07, F + 2.35, z, .14, EA - F - 2.5, .18, .008)
with obj('purlins', col='none'): [box(TI, XC + s * 7.1 * t, slope(XC + s * 7.1 * t) - .20, (HZ0 + HZ1) / 2, .14, .18, HZ1 - HZ0, .008) for s in (-1, 1) for t in (.33, .67)]
LOW = ((11.5, X0, 1.4), (17.5, 1.7, X1)); LY = F + 2.04
for i, (z, a, b) in enumerate(LOW):                                              # the two low beams: foam, tape and names
    with obj('lowbeam', col='none'):
        box(TI, (a + b) / 2, LY + .03, z, b - a, .24, .22, .012); c = a + .9 if a < 0 else a + .5; e = b - .5 if a < 0 else b - .9; box('foamblack', (c + e) / 2, LY, z, e - c, .30, .29, .05); [box('tape_yellow' if k % 2 else 'gaffer_grey' if False else 'tape_yellow', x, LY - .003, z, .06, .306, .296, .05) for k, x in enumerate(np.arange(c + .3, e, 1.15))]
        [tube('iron', [(x, LY + .28, z), (x, EA - .2 if min(abs(z - t) for t in TZ) < .3 else slope(x) - .05, z)], .012, 8) for x in np.linspace(a + 1.0, b - 1.0, 3)]
    with obj('lowpost', col='box'): x = b if a < 0 else a; box(TI, x + (.09 if a < 0 else -.09), F, z, .18, 2.32, .18, .012); box('foamblack', x + (.09 if a < 0 else -.09), F + .9, z, .26, .9, .26, .04)
    with obj('names', col='none', shadow=False): [sign('head%d' % (1 + (k + i) % 4), x, LY + .15, z - .147, (0, 0, -1), .62, r) for k, (x, r) in enumerate(((a + 2.0, 0), (a + 3.6, 1), (b - 2.2, -1)))]
def fairy(p, q_, n=16, sag=.35, circ='hall_house'):
    """A string of small warm lamps."""
    pts = [(p[0] + (q_[0] - p[0]) * t, p[1] + (q_[1] - p[1]) * t - sag * 4 * t * (1 - t), p[2] + (q_[2] - p[2]) * t) for t in np.linspace(0, 1, n * 2 + 1)]
    tube('blk_metal', pts, .004, 5, 0); [lathe(L(circ, 2200), [(0, -.052), (.012, -.046), (.017, -.028), (.010, -.006), (0, 0)], x, y, z, 7) for x, y, z in pts[1::2]]
with obj('fairies', col='none', shadow=False):
    for za, zb in zip(TZ[:3], TZ[1:4]): fairy((X0 + .3, EA - .3, za), (XC, EA - .22, zb), 15); fairy((XC, EA - .22, za), (X1 - .3, EA - .3, zb), 15)
    fairy((X0 + .1, F + 2.5, 12.0), (X0 + .1, F + 2.5, 17.6), 18, .12); fairy((-.2, F + 2.62, HZ0 + .06), (3.9, F + 2.62, HZ0 + .06), 14, .06)
print('loft'); redraw()
stage_set(XC, ED, 8.2, 5.6, .6, F, 2.45, EA - .22, mon=-1, pa=4.85, rear=28.8, stick=40, front='blk_ply', truss=8.8, legs=True, bright=1.0)
with at(1.3, F, 15.3): foh_set(3.0, 1.9, .2, None)
zone('foh', -.4, 3.0, F - .1, F + 3.4, 14.0, 16.6, 'hall')
with obj('wingdeck', room='wings', layer='Ground', col='mesh'):
    for pts in ([(X0, ED), (-3.6, ED), (-3.6, HZ1), (X0, HZ1)], [(4.6, ED), (X1, ED), (X1, 23.6), (4.6, 23.6)], [(4.6, 23.6), (6.3, 23.6), (6.3, HZ1), (4.6, HZ1)], [(6.3, 27.3), (X1, 27.3), (X1, HZ1), (6.3, HZ1)]): plate('blk_ply', pts, DK)
    for a, b in ((X0, -3.6), (4.6, X1)): quad('blk_ply', (a, F, ED + .02), (b, F, ED + .02), (b, DK, ED + .02), (a, DK, ED + .02), (0, 0, -1))
    quad('blk_ply', (6.3, F - .2, 23.6), (6.3, F - .2, 27.3), (6.3, DK, 27.3), (6.3, DK, 23.6), (1, 0, 0)); quad('blk_ply', (6.3, F - .2, 23.6), (X1, F - .2, 23.6), (X1, DK, 23.6), (6.3, DK, 23.6), (0, 0, 1))
with obj('wellceil', room='corridor_c', layer='Ground', col='none'): plate('white_plaster', [(6.3, 21.1), (X1, 21.1), (X1, 23.6), (6.3, 23.6)], F - .2, False)
with obj('wellrail', room='wings', col='mesh'): railing('p_yellow', [(6.24, 27.25), (6.24, 23.54), (X1 - .04, 23.54)], DK, 1.0, 'bars', 1.2)
with at(6.95, 0, 21.3):
    with obj('stagestair', room='corridor_c', layer='Ground', col='mesh'): stair(1.26, 24, DK / 24, .25, 'planks', side=CR, nose='tape_yellow', rails=(-1,), rail='white_paint')
with at(-5.9, F, ED - 2.1): ramp(1.36, .6, 2.1, 'blk_ply')
with obj('blacks', room='wings', col='none'): curtain('velvet', (-5.15, ED + .1), (-3.65, ED + .1), DK + .02, EA - .25, .2, .055, 6, 8); curtain('velvet', (4.65, ED + .06), (7.55, ED + .06), DK + .02, EA - .25, .2, .055, 6, 8); [tube('blk_metal', [(a, EA - .23, ED + .09), (b, EA - .23, ED + .09)], .022, 10) for a, b in ((X0, -3.6), (4.6, X1))]
for i, (x, z) in enumerate(((5.9, 13.0), (-5.9, 9.9), (6.6, 19.4), (-5.9, 19.6))): put('barrel_table', x, F, z, 0, room='hall'); put(['pint', 'beer', 'pint', 'cup'][i], x + .1, F + size('barrel_table')[1] + .002, z, 0, room='hall', col='none')
with on('hall', 'W', 14.9): bar_set(4.9, BK, 'timber', back='shelves', backmat=TI, pend=None, taps=4, workers=3, n=8, k=2400, seed=143, foot='brass', panel='boards', h=1.1, lum=700)
for z in (13.3, 14.9, 16.5): lamp('shade', -4.7, F + 3.3, z, 'hallbar', 620, 2350, 5, drop=1.1, shadow=z == 14.9, s=.85)
zone('hallbar', X0, -2.9, F - .1, F + 3.4, 12.0, 17.8, 'hall'); sign('drinks', X0 + .006, F + 2.55, 18.2, (1, 0, 0), .46)
with obj('hallsigns', col='none', shadow=False): [sign('poster%d' % i, X1 - .006, F + 1.6, z, (-1, 0, 0), .5, r) for i, z, r in ((1, 12.2, 1), (4, 14.9, -1), (2, 15.6, 1), (5, 19.0, 0))]; [sign('poster%d' % i, X0 + .006, F + 1.6, z, (1, 0, 0), .5, r) for i, z, r in ((3, 8.6, -1), (0, 9.3, 1), (2, 20.6, 0))]; sign('ears', X0 + .006, F + 1.6, 11.0, (1, 0, 0), .5); sign('mind', 5.5, F + 1.7, HZ0 + .006, (0, 0, 1), .5); sign('way', 6.98, F + 2.52, HZ0 + .006, (0, 0, 1), .6)
put('exit', -3.6, F + 2.42, HZ0 + .06, 180, room='hall', col='none'); put('extinguisher', X1 - .25, F, 11.4, 90, room='hall', col='none')
with at(0, F, 0): stains([(-5, 6.5, 8, 22)], 60, 91, .005, (.15, .8)); mess([(-4.6, 6.4, 12, 22)], 20)
lk = (XC, DK, 26); q = random.Random(33)
for x, z in ((3.6, 8.6), (1.2, 8.4), (-1.4, 8.6), (-4.6, 8.8), (-2.6, 10.4), (.2, 10.2), (2.8, 10.6), (4.9, 11.4), (-1.4, 12.8), (1.2, 12.8), (3.6, 13.0), (4.6, 14.8), (-1.6, 14.8), (4.2, 16.4), (5.6, 16.0), (-1.4, 16.9)): spot('tiers', x, F, z, q.uniform(-12, 12), 'stand', '', lk)
for x, z, ry in ((5.3, 13.0, -20), (-5.3, 9.9, 20), (6.0, 19.4, -30), (-5.3, 19.6, 25)): spot('tiers' if z < 17 else 'pit', x, F, z, ry, 'lean', '', lk)
pit_spots(-3.8, 5.4, 18.4, 22.2, 20, F, lk); zone('pit', X0, X1, F - .2, EA, 17.7, ED, 'hall'); zone('tiers', X0, X1, F - .2, EA, HZ0, 17.7, 'hall')
crowd((-3.4, 4.6, 19.8, 22.9, F, True, 0), (-4.6, 5.8, 18.0, 19.8, F, False, .35), (3.2, 6.4, 12.4, 17.2, F, False, .55), (-3.0, -.6, 12.4, 17.6, F, False, .5), (-4.8, 5.2, 8.6, 11.0, F, False, .8)); Plan.site.update(crowdDoor=[6.98, F, 7.9], echo='hall')
for z in (9.4, 13.4, 17.4, 21.4):
    for x in (-2.8, 3.8): put(relit('batten_x', 'hall_work', 4200), x, EA - .21, z, 90, room='hall', col='none')
    light('hall_work', 'point', XC, EA - .7, z, 'hall_work', 5600, 4200, 10.5)
light('hall_work_s', 'spot', XC, EA - .35, 15.4, 'hall_work', 10000, 4200, 14, (0, -1, .04), angle=154, inner=90, shadow=True)
for x, z, sh in ((-3.0, 11.4, 1), (4.0, 11.4, 0), (-3.0, 19.4, 0), (4.0, 19.4, 1), (4.0, 15.4, 0)): light('fairy', 'point', x, EA - .75, z, 'hall_house', 480, 2200, 7, shadow=bool(sh))
Plan.sees['hall'] = ['shop', 'stairhall', 'wings', 'corridor_c']; Plan.sees['shop'] = ['hall']; Plan.sees['stairhall'] = ['hall', 'stairfoot', 'lobby']; Plan.sees['lobby'] = ['resto', 'stairfoot']; Plan.sees['stairfoot'] = ['stairhall', 'lobby']; Plan.sees['resto'] = ['lobby', 'kitchen']; Plan.sees['kitchen'] = ['resto']; Plan.sees['corridor_c'] = ['wings', 'hall', 'stage']; Plan.sees['corridor'] = ['corridor_b']; Plan.sees['corridor_b'] = ['corridor']
for x, z, ry, p in ((5.1, 25.0, 262, 'stand'), (5.4, 26.4, 250, 'lean'), (6.8, 28.2, 240, 'stand'), (5.2, 28.6, 230, 'stand'), (-4.4, 27.4, 100, 'stand'), (-5.6, 28.4, 110, 'lean')): spot('wings', x, DK, z, ry, p, '', (XC, DK, 26))
zone('wings', X0, -3.6, F, EA + 1, ED, HZ1, 'hall'); zone('wings', 4.6, 6.25, F, EA + 1, ED, HZ1, 'hall'); zone('wings', 6.25, X1, DK - .1, EA + 1, 27.3, HZ1, 'hall')
with at(0, DK, 0): cases([('case_cube', -6.1, 29.1, 0, 2), ('case_cube', 7.1, 29.1, 0, 1)], 'wings')
for x, z in ((6.6, 28.4), (-5.4, 27.0)): light('wing', 'point', x, DK + 1.9, z, 'running', 100, 6000, 5, room='wings', colour=(.12, .25, 1)); light('wing_work', 'point', x, DK + 2.4, z, 'stage_work', 1500, 4200, 6, room='wings')
for x, y, z, ry, p in ((9.3, F, 9.6, 250, 'stand'), (8.5, F, 10.7, 200, 'stand'), (9.0, F / 22 * 11, 14.17, 180, 'stand'), (7.0, F, 9.2, 80, 'stand'), (6.6, F, 11.0, 60, 'lean'), (10.4, 0, 17.8, 220, 'stand'), (8.9, 0, 18.3, 160, 'stand')): spot('stairs', x, y, z, ry, p)
zone('stairs', 6.2, 11.2, -.2, F + 2.8, 8.9, 18.8, 'outdoor' if False else 'court'); print('hall'); redraw()
# ================================================================ merch, toilets, the stair with the carpet
St.room = 'shop'
with on('shop', 'S', 1.85): merch_set(3.9, lampy=2.3)
with on('shop', 'W', 5.2): put('number_rail', 0, 0, -.40, 0, .85, col='box'); [put(k, -.6 + j * .24, 1.31, -.44, 90 + jit(5), (.9, 1.0, 1.5), col='none') for j, k in enumerate(('shirt_grey', 'shirt_plain', 'tee3', 'shirt_grey'))]
sign('cloak', -1.194, F + 2.0, 5.2, (1, 0, 0), .7); lamp('shade', 1.8, F + 2.895, 5.6, 'foyer', 900, 2500, 5.5, drop=.5, shadow=False)
St.room = 'wc_public'
with on('wc_public', 'W', 4.7): [stall((i - 1.5) * .98, .98, 1.5, 'p_ox', 1.95, 'wc_public', True, i == 2, 7, 1310 + i, i == 3) for i in range(4)]
with on('wc_public', 'E', 5.7): basins(0, 3, .7)
with on('wc_public', 'E', 3.4): urinals(0, 2, .72)
for x in (-4.6, -2.6): put(relit('panel_x', 'wc', 3600), x, F + 2.895, 4.7, 0, 1, room='wc_public', col='none'); light('wc', 'point', x, F + 2.4, 4.7, 'wc', 1100, 3600, 5)
St.room = 'stairhall'; CW = 'carpet_worn'
with obj('midlanding', layer='Ground', col='mesh'): plate(CW, [(5.1, 2.4), (X1, 2.4), (X1, 4.03), (5.1, 4.03)], F / 2); quad('p_ox', (5.1, 0, 4.03), (X1, 0, 4.03), (X1, F / 2, 4.03), (5.1, F / 2, 4.03), (0, 0, 1))
with at(5.73, 0, 7.0, 180): stair(1.2, 11, F / 22, .27, CW, side='p_ox', nose='brass', rails=(), rail='brass')
with at(6.98, F / 2, 4.03): stair(1.22, 11, F / 22, .27, CW, side='p_ox', nose='brass', rails=(), rail='brass', under=F / 2)
with obj('bannister', col='mesh'):                                               # a turned banister between the two flights
    xm = 6.36; [lathe('veneer_red', [(.035, 0), (.035, .10), (.018, .16), (.030, .42), (.018, .70), (.026, .78), (.026, .90)], xm, F / 2 + F / 22 * (i + 1), 4.03 + .27 * (i + .5), 9) for i in range(11)]; tube('veneer_red', [(xm, F / 2 + 1.0, 4.0), (xm, F + .98, 6.98)], .034, 12, 0); box('veneer_red', xm, F / 2, 4.02, .11, 1.25, .11, .01); lathe('veneer_red', [(.05, 0), (.065, .05), (.045, .10), (0, .125)], xm, F / 2 + 1.25, 4.02, 14); [tube('brass', [(x, a, 7.0), (x, b, 4.0)], .020, 10) for x, a, b in ((5.17, .95, F / 2 + .95), (X1 - .07, F + .95, F / 2 + .95))]
with obj('stairwall', col='none', shadow=False): [sign('poster%d' % i, X1 - .006, F / 2 + y, z, (-1, 0, 0), .5, r) for i, y, z, r in ((0, 1.6, 2.9, 1), (4, 1.7, 3.6, -1), (3, 2.5, 5.0, 1), (1, 3.0, 5.8, 0))]; sign('mind', 5.106, F / 2 + 1.6, 3.2, (1, 0, 0), .46)
lamp('globe', 6.35, 7.595, 4.6, 'foyer', 1700, 2450, 8, drop=1.7, shadow=True); St.room = 'lobby'; lamp('globe', 3.6, 3.595, 5.2, 'foyer', 1200, 2450, 6, drop=.8, shadow=True); put(relit('bulkhead_x', 'foyer', 2500), 6.3, 3.595, 7.8, 0, 1, room='stairfoot', col='none', rx=-90); light('stairfoot', 'point', 6.3, 2.9, 7.8, 'foyer', 500, 2500, 4)
with on('lobby', 'W', 6.95): box_set('box', 1.3, z=-.88)
zone('box', 2.3, 4.0, -.1, 3.4, 5.9, 8.2, 'small'); sign('box', 2.306, 2.3, 6.95, (1, 0, 0), .7); put('exit', 4.0, 2.55, 2.46, 180, room='lobby', col='none'); sign('up', 4.894, 2.0, 6.6, (-1, 0, 0), .62); sign('pub', 2.306, 2.45, 4.3, (1, 0, 0), .8); sign('evac', 4.894, 1.6, 5.4, (-1, 0, 0), .34); [sign('poster%d' % i, 4.894, 1.65, z, (-1, 0, 0), .5, r) for i, z, r in ((2, 3.6, 1), (5, 4.3, -1))]; guards(4.0, 2.0, -1, 1.3); print('stair'); redraw()
# ================================================================ the pub
view((1.4, 1.65, 3.2), (-4, 1.0, 11), 14); St.room = 'resto'
with obj('pubbeams', col='none'): [box('veneer_red', -2.25, 3.08, z, 8.7, .22, .18, .012) for z in np.arange(4.0, 13.2, 2.1)]
with on('resto', 'N', -4.0): bar_set(4.8, 'veneer_red', 'timber', place='bar', circ='resto', back='shelves', backmat='veneer_red', pend=None, taps=4, workers=1, n=5, k=2450, seed=151, foot='brass', panel='frames', h=1.1, lum=700)
zone('bar', X0, -1.4, -.1, 3.2, 10.7, 13.6, 'small')
with on('resto', 'W', 6.6):                                                      # the fire
    with obj('fireplace', col='box'): [box('marble_dark', s * .78, 0, -.16, .30, 1.15, .32, .01) for s in (-1, 1)]; box('marble_dark', 0, 1.15, -.18, 2.0, .16, .40, .012); box('void', 0, 0, -.06, 1.28, 1.15, .10, 0); box('blk_metal', 0, .12, -.18, .86, .05, .28, .006); [box('blk_metal', -.36 + i * .12, .12, -.32, .018, .20, .018, .002) for i in range(7)]; box('stone_base', 0, 0, -.48, 1.9, .04, .5, .01)
    with obj('embers', col='none'): q = random.Random(3); [box(q.choice(['L.resto.1800', 'charcoal', 'charcoal', 'L.resto.1800']), q.uniform(-.34, .34), .17, -.18 + q.uniform(-.08, .08), .09, .07, .08, .02) for _ in range(22)]
    put('fancy_picture_frame_01', 0, 1.72, -.03, 0, 1.0, col='none'); things([('brass_candleholders', -.62, -.18, 0), ('ship_pinnace', .4, -.18, 90, 0, .012) if False else ('brass_candleholders', .62, -.18, 40)], 1.31); light('fire', 'point', 0, .45, -.62, 'resto', 420, 1800, 4)
put('dartboard', 2.04, 1.5, 7.2, -90 + 180, room='resto', col='none') if False else None
with on('resto', 'E', 7.4):
    with obj('dartsurround', col='none'): box('foamblack', 0, 1.18, -.012, 1.1, 1.1, .022, .01); box('tape_w', 0, .003, -2.37, .7, .002, .04, 0)
    put('dartboard', 0, 1.5, -.05, 0, col='none'); sign('darts', .85, 1.55, -.004, (0, 0, -1), .36)
with on('resto', 'E', 9.5):                                                      # a fruit machine nobody has ever seen pay
    with obj('fruit', col='box'):
        box('p_ox', 0, .06, -.29, .66, 1.62, .54, .02); box('dark_grey', 0, 0, -.29, .60, .07, .48, .004); box('gold', 0, 1.64, -.29, .68, .05, .56, .01); box('chrome', 0, .78, -.60, .60, .035, .12, .008); [box('L.gear.%d' % (1 + i % 4), -.24 + i * .12, .815, -.60, .07, .016, .05, .006) for i in range(5)]; box('chrome', 0, .20, -.575, .40, .12, .05, .01)
        [box('L.gear.%d' % (1 + i % 4), s * .315, .92 + i * .11, -.566, .022, .05, .012, .003) for i in range(7) for s in (-1, 1)]
    sign('fruit', 0, 1.27, -.567, (0, 0, -1), .56); sign('fruit2', 0, .50, -.567, (0, 0, -1), .56); light('fruit', 'point', 0, 1.3, -.95, 'gear', 90, 4000, 2.2, colour=(1, .55, .25))
T_ = [(-5.2, 4.1, 0), (-2.4, 4.3, 1), (.3, 6.0, 2), (-4.7, 9.2, 3), (-1.6, 8.0, 4)]
for x, z, k in T_:
    put('bistro_wood', x, 0, z, 17 * k, 1.05, room='resto', col='box'); h_ = size('bistro_wood')[1] * 1.05
    for j, a in enumerate(np.array([.4, 2.5, 4.6]) + k * .7): cx, cz = x + .66 * math.cos(a), z + .66 * math.sin(a); put(['painted_wooden_chair_01', 'chair_cafe', 'dining_chair_02'][(j + k) % 3], cx, 0, cz, 90 - math.degrees(a) + jit(8), room='resto', col='none'); spot('resto', cx, 0, cz, -90 - math.degrees(a), 'sit', 'breakfast lunch dinner snack hang meeting')
    [put(['pint', 'plate_used', 'mug', 'plate', 'pint'][(j + k) % 5], x + .2 * math.cos(2.1 * j + k), h_ + .002, z + .2 * math.sin(2.1 * j + k), 50 * j, room='resto', col='none') for j in range(3)]
[spot('resto', x, 0, z, r, 'stand', 'hang snack meeting') for x, z, r in ((-.4, 10.2, 200), (.9, 4.4, 230))]
with obj('pubwalls', col='none', shadow=False): sign('menu', 2.094, 1.8, 12.5, (-1, 0, 0), .5); sign('quiz', X0 + .006, 1.85, 8.6, (1, 0, 0), .42, -1); sign('cater', 2.094, 1.75, 5.5, (-1, 0, 0), .34); sign('chips', 2.094, 2.4, 11.2, (-1, 0, 0), .6)
put('ornate_mirror_01', X0 + .03, 1.55, 4.4, -90, .9, room='resto', col='none'); put('Television_01', 1.75, 2.35, 13.1, 215, room='resto', col='none')
for i, (x, z) in enumerate(((-5.2, 5.0), (-1.6, 5.0), (-4.7, 8.6), (-.9, 9.4))): lamp('shade', x, 3.295, z, 'resto', 760, 2450, 5, drop=.8, shadow=i in (1, 2), s=.95)
[lamp('shade', x, 3.295, 12.0, 'resto', 420, 2450, 4, drop=.9, s=.7) for x in (-5.4, -4.0, -2.6)]
St.room = 'kitchen'
with on('kitchen', 'N', 4.9): kitchen_line(5.0, True, True, 33, 'steel')
with on('kitchen', 'S', 5.4):
    for i in range(2): put('kit_table', -.75 + i * 1.45, 0, -.37, 0, (1, 1, 1), col='box')
    with obj('fryers', col='box'): [box('steel', 1.75 + i * .46, 0, -.36, .44, .95, .66, .01) or box('charcoal', 1.75 + i * .46, .952, -.38, .32, .004, .44, 0) for i in range(2)]; box('steel', 1.98, .95, -.05, .92, .35, .03, .004)
    things([('wooden_cutting_board', -.9, -.38, 5), ('yellow_onion', -.75, -.36, 0), ('plates', .3, -.32, 0), ('plates', .62, -.32, 0), ('bowls', .98, -.32, 0)], .91)
for x in (3.8, 6.2): put(relit('panel_x', 'kitchen', 3700), x, 2.995, 11.1, 0, 1, room='kitchen', col='none'); light('kitchen', 'point', x, 2.5, 11.1, 'kitchen', 1500, 3700, 5.5, shadow=x < 4)
print('pub'); redraw()
# ================================================================ the landlord's flat
view((.2, 1.65, 14.4), (-3, 1, 20), 14); St.room = 'corridor_b'
for r_, x, z in (('corridor_b', .15, 16.2), ('corridor', 2.6, 20.1), ('corridor', 6.0, 20.1)): lamp('shade', x, 2.695, z, 'corridor', 680, 2600, 5, drop=.28, shadow=x < 1, s=.8, room=r_)
put(relit('bulkhead_x', 'corridor', 2700), 6.95, F - .205, 22.2, 0, 1.1, room='corridor_c', col='none', rx=-90); light('corridor_c', 'point', 6.95, 3.1, 23.4, 'corridor', 700, 2700, 6, room='corridor_c')
with obj('flatwalls', col='none', shadow=False): sign('day', 1.194, 1.65, 14.6, (-1, 0, 0), .22); sign('wifi', 1.194, 1.65, 14.95, (-1, 0, 0), .22); sign('evac', 1.194, 1.65, 18.4, (-1, 0, 0), .34); sign('stage_r', 4.2, 1.75, 20.894, (0, 0, -1), .34); [sign('poster%d' % i, x, 1.65, 20.894, (0, 0, -1), .46, r) for i, x, r in ((1, 1.2, 1), (3, 2.6, -1))]; sign('mind', 6.95, 2.45, 21.106, (0, 0, 1), .5)
put('vintage_grandfather_clock_01', -.62, 0, 14.2, -90, .95, room='corridor_b') if True else None; put('ornate_mirror_01', 1.17, 1.4, 16.6, 90, .7, room='corridor_b', col='none')
for x, z, ry, p in ((-.6, 15.6, 90, 'lean'), (.85, 17.2, 270, 'lean'), (1.8, 20.6, 180, 'lean'), (3.4, 19.65, 10, 'stand'), (5.0, 20.6, 180, 'lean'), (-.5, 19.8, 60, 'stand')): spot('corridor', x, 0, z, ry, p)
St.room = 'office'
with on('office', 'S', 6.4): office_set(1.7, 35)
[spot('office', x, 0, z, r, 'stand') for x, z, r in ((5.6, 17.9, 160), (7.1, 18.4, 200))]; lamp('shade', 6.4, 2.695, 17.2, 'office', 1000, 2850, 4.5, drop=.45, shadow=True, s=.85)
St.room = 'dressing'
with on('dressing', 'S', -3.9): sofa('sofa_03', 0, -.52, 0, 3)
with on('dressing', 'N', -4.5): mirror_table(0, 2.7, 2)
with on('dressing', 'W', 17.6): sofa('sofa_02', 0, -.44, 0, 2, s=.86)
put('mid_century_lounge_chair', -1.75, 0, 14.75, 215, .95, room='dressing'); spot('dressing', -1.8, 0, 14.85, 215, 'sit'); put('CoffeeTable_01', -3.9, 0, 15.6, 0, (.8, .9, .7), room='dressing', col='none'); coffee_mess(-3.9, 15.6, size('CoffeeTable_01')[1] * .9, 161, 5, .25)
with on('dressing', 'S', -5.95): put('television_02', 0, .5, -.35, 0, .9, col='none'); put('drawer_cabinet', 0, 0, -.35, 0, (.9, .5 / size('drawer_cabinet')[1], .9))
for x, z, ry, o in ((-2.0, 16.4, 250, 'warmup stretch call_home'), (-4.2, 16.8, 20, ''), (-2.6, 17.6, 30, 'snack water beer coffee')): spot('dressing', x, 0, z, ry, 'stand', o)
lamp('shade', -3.9, 2.695, 16.3, 'dressing', 1300, 2500, 6, drop=.55, shadow=True); put('fancy_picture_frame_01', -2.0, 1.55, 13.83, 180, .8, room='dressing', col='none'); sign('landlord', -5.0, 1.75, 13.806, (0, 0, 1), .34, 1)
St.room = 'dressing2'                                                            # his kitchenette, the kettle still the best thing in the house
with on('dressing2', 'N', -4.0):
    with obj('kitchenette', col='box'): box('p_mint', 0, 0, -.28, 2.6, .86, .54, .006); box('marble', 0, .86, -.29, 2.66, .035, .60, .006); [box('p_white', -.975 + i * .65, .10, -.556, .61, .70, .016, .004) for i in range(4)]; [cyl('chrome', -.76 + i * .65, .7, -.572, .012, .02, 10, .002, 'z') for i in range(4)]; box('p_mint', 0, 1.45, -.17, 2.6, .62, .34, .006); [box('p_white', -.975 + i * .65, 1.48, -.345, .61, .56, .016, .004) for i in range(4)]
    put('sink', .7, .895, -.06, 0, (.8, .6, .8), col='none'); put('tap', .7, .92, -.06, 0, col='none'); things([('vintage_electric_kettle', -.9, -.28, 30), ('mugs', -.55, -.26, 0), ('mugs', -.25, -.28, 90), ('radio', .15, -.2, 10)], .897); sign('tea', -.6, 1.24, -.004, (0, 0, -1), .4, 1)
with on('dressing2', 'W', 21.9): put('painted_wooden_sofa', 0, 0, -.42, 0, .84, col='box'); [spot('dressing2', u, 0, -.62, 180, 'sit') for u in (-.45, .45)]
with on('dressing2', 'S', -4.4): mirror_table(0, 1.9, 1, 'dressing2', kind='plain', lum=500, place='dressing2')
put('fridge_small', -1.55, 0, 24.05, 0, room='dressing2'); [spot('dressing2', x, 0, z, r, 'stand', o) for x, z, r, o in ((-4.6, 23.2, 0, 'coffee water snack'), (-3.6, 23.2, 0, 'coffee water snack'), (-2.6, 21.6, 260, ''), (-3.4, 20.9, 230, ''))]; lamp('shade', -3.9, 2.695, 21.8, 'dressing2', 1100, 2600, 5.5, drop=.45, shadow=True)
St.room = 'wc_back'
with on('wc_back', 'S', 2.25): put('wc', 0, 0, -.34, 0, col='box'); spot('wc_back', 0, 0, -.98, 0, 'stand', 'toilet')
with on('wc_back', 'E', 17.7): put('sink', 0, .86, 0, 0, (.8, 1, .8)); put('tap', 0, .86, -.06, 0, (.9, .9, .9), col='none', kind='tap', args=dict(sound='tap', seconds=6, what='tap')); spot('wc_back', 0, 0, -.62, 0, 'stand', 'wash_face')
put(relit('bulkhead_x', 'wc_back', 2900), 2.25, 2.59, 17.5, 0, 1, room='wc_back', col='none', rx=-90); light('wc_back', 'point', 2.25, 2.2, 17.5, 'wc_back', 750, 2900, 4)
St.room = 'shower'
with on('shower', 'S', 4.15): shower_set(0, 1.0, .95, 'curtain', 'cloth_white')
with on('shower', 'W', 16.4):
    with obj('hummer', col='none'): box('p_white', 0, 1.62, -.07, .24, .36, .13, .012); box('L.gear.2', -.07, 1.92, -.137, .018, .018, .004, .002); [cyl('chrome', .02 + .0, 1.72, -.15, .034, .02, 16, .003, 'z')]; tube('zinc', [(.0, 1.98, -.05), (.0, 2.58, -.05)], .011, 8)
sign('hums', 3.306, 1.6, 17.2, (1, 0, 0), .34, -1)
with on('shower', 'E', 17.9): hooks(0, 5, 1.65, .2, [('towel_hung', 1), ('towel_hung_b', 3)], 'timber_dark')
put(relit('bulkhead_x', 'shower', 3000), 4.15, 2.59, 17.4, 0, 1, room='shower', col='none', rx=-90); light('shower', 'point', 4.15, 2.2, 17.4, 'shower', 850, 3000, 4)
finish_site()
V_ = [((3.4, F + 1.65, 8.4), (0, F + 1.7, 24)), ((XC, DK + 1.65, 27.4), (.4, F + 1.7, 9)), ((-2.2, F + 1.65, 9.6), (.6, F + 2.1, 17)), ((2.6, F + 1.65, 19.0), (-5.8, F + 1.2, 13.4)), ((5.8, F + 1.65, 14.4), (2.2, F + 1.4, 5)), ((6.9, F + 1.65, 8.4), (5.6, 2.6, 2.6)), ((5.75, 1.65, 8.1), (5.9, 2.5, 3)), ((3.7, 1.65, 3.0), (3.2, 1.0, 8)), ((1.6, 1.65, 3.4), (-4.4, 1.0, 11)), ((-5.6, 1.65, 10.2), (1.2, 1.0, 6)), ((.15, 1.65, 14.2), (.1, 1.1, 20)), ((-1.6, 1.65, 18.6), (-5, .8, 14.6)), ((-1.8, 1.65, 19.9), (-5, .9, 23.6)), ((6.9, 1.65, 21.5), (7.0, 3.6, 27)), ((3.0, 1.65, 9.3), (6.4, 1.0, 13)), ((-1.0, 1.7, -7), (.5, 4.2, 2)), ((16.5, 1.7, 5), (8.2, 3.2, 14)), ((-2.2, F + 1.65, 6.6), (-5.8, F + 1.0, 3.4))]
shots('southampton', V_)
looks(*[(s, m, *V_[i]) for s, m, i in (('work', 690, 0), ('doors', 1160, 0), ('doors', 1160, 1), ('doors', 1160, 2), ('doors', 1160, 3), ('doors', 1160, 4), ('doors', 1160, 5), ('doors', 1160, 6), ('doors', 1160, 7), ('doors', 1200, 8), ('doors', 1200, 9), ('work', 690, 10), ('doors', 1160, 11), ('work', 690, 12), ('work', 690, 13), ('work', 690, 15), ('doors', 1200, 15), ('work', 690, 16), ('show', 1290, 1))])
