"""Futurum, Prague: a neighbourhood culture house of the 1930s. A grand street door, a marble stair with brass rails going down half a floor, a foyer with four hundred numbered hooks, a ballroom that has been painted black twice and still shows its pilasters, a strip of mirrors along the ceiling, and behind the bar a wall of sixty old televisions that nobody has switched off since. Cases come over a bridge along the wall, straight from the yard to the stage; the band goes down to the dumplings and up a spiral stair to bed."""
view((1, .45, 21), (1, 1.6, 42), 18); X0, X1, Z1_, XC = -7.6, 9.6, 45.6, 1.0; F, HY, UP_, LC = -1.2, 6.1, 1.6, 1.32; MB, MD, BL_, CR = 'marble', 'marble_dark', 'ballroom', 'stucco'
mats(dict(ballroom=_t('painted_plaster_wall', 3, (.21, .155, .145), (.05, .55)), tv=dict(tex='sign_prague', size=1, tint=[.05, .05, .05], smooth=[.75, .75], emit=[.95, 1.0, 1.15], emit_tex=True), mirror_d=dict(tint=[.42, .40, .38], smooth=[.94, .94], metal=1), pista=_t('painted_plaster_wall', 3, (.70, .86, .62), (0, .45)), lacquer=_t('oak_veneer_01', 1.8, (.40, .20, .11), (.2, .85))))
def spiral(r, n, rise, a0, turn, mat='blk_metal', rail='brass', pole='blk_metal'):
    """Round a pole from local (0, 0, 0): n steps, the first begins at the angle a0 (0 is +x, 90 is +z), all of them turn by turn degrees."""
    da = math.radians(turn) / n; a0 = math.radians(a0); P = lambda q, R, y: (R * math.cos(q), y, R * math.sin(q)); cyl(pole, 0, 0, 0, .055, n * rise + 1.0, 18, .01); top = []
    for i in range(n):
        a, b = a0 + da * i, a0 + da * (i + 1.14); y = (i + 1) * rise; c = (a + b) / 2; g = math.copysign(1, da)
        for u, v in ((a, c), (c, b)): quad(mat, P(u, .04, y), P(u, r, y), P(v, r, y), P(v, .04, y), (0, 1, 0)); quad(mat, P(u, .04, y - .045), P(u, r, y - .045), P(v, r, y - .045), P(v, .04, y - .045), (0, -1, 0)); quad(mat, P(u, r, y - .045), P(v, r, y - .045), P(v, r, y), P(u, r, y), (math.cos((u + v) / 2), 0, math.sin((u + v) / 2)))
        for q, s in ((a, 1), (b, -1)): quad(mat, P(q, .04, y - .045), P(q, r, y - .045), P(q, r, y), P(q, .04, y), (s * g * math.sin(q), 0, -s * g * math.cos(q)))
        i < n - 3 and (tube(mat, [P(c, r - .03, y), P(c, r - .03, y + .95)], .010, 7), top.append(P(c, r - .03, y + .95)))      # the last steps are open: there one gets off
    tube(rail, top, .021, 10, .05)
# ---- plan: the street house
room('vest', -5.0, 1.0, .4, 4.0, 0, 3.9, dict(W=MB, E=MB, S=MB, N=MB), 'terrazzo', 'stucco', None, None, .5, '', 'corridor', ev=.15)
room('foyer', -5.2, 5.0, 4.3, 13.6, F, 3.2, dict(W='pista', E='pista', S='pista', N='pista'), 'terrazzo', 'stucco', None, ('marble_dark', 1.35), .5, '', 'corridor', ev=.15)
room('cloak', 5.2, 11.6, 4.3, 13.6, F, 2.0, dict(W='pista', E='pista', S='pista', N='pista'), 'parquet', 'stucco', 'lacquer', None, .5, '', 'small', ev=.1)
room('wc_public', -9.6, -5.4, 4.3, 9.6, F, 1.7, dict(W='tile_white', E='tile_white', S='tile_white', N='tile_green'), 'tile_floor', 'ceil_white', None, None, .55, 'wc_public', 'small', .3, 'lacquer')
room('shop', -9.6, -5.4, 9.8, 13.6, F, 1.9, dict(W='pista', E='pista', S='pista', N=MD), 'terrazzo', 'stucco', None, None, .4, '', 'small', ev=.1)
room('hall', X0, X1, 14.4, Z1_, F, HY, dict(W=BL_, E=BL_, S=BL_, N='blk_plaster'), 'parquet_dark', 'charcoal', None, None, .2, '', 'hall', ev=.05)
# ---- plan: the house behind, two and a half storeys the wrong way round
PW = 'white_plaster'; DW = dict(W=PW, E=PW, S=PW, N=PW)
room('stairhall', 12.2, 15.3, 32.4, 36.4, F, 4.4, dict(W='pista', E='pista', S='pista', N='pista'), 'tile_red', 'ceil_white', None, ('p_green', .05), .5, 'corridor', 'corridor', ev=.15, shut=True)
room('corridor', 10.4, 12.0, 32.4, 45.6, F, LC, dict(W=PW, E=PW, S='pista', N='pista'), None, 'ceil_white', None, ('p_green', 1.2), .5, 'corridor', 'corridor', ev=.15)
room('office', 15.5, 17.6, 32.4, 36.4, 0, 2.5, PW, 'lino_warm', 'ceil_white', 'oak', None, .58, 'office', 'small', .3, ev=.1)
room('resto', 12.2, 17.6, 36.6, 41.8, F, LC, dict(W='pista', E='pista', S='pista', N='pista'), 'tile_red', 'ceil_white', None, ('lacquer', 1.1), .62, 'resto', 'small', ev=.2)
room('kitchen', 12.2, 17.6, 42.0, 45.6, F, LC, 'tile_white', 'tile_floor', 'ceil_white', None, None, .62, 'kitchen', 'small', ev=.2)
room('corridor', 10.4, 11.95, 34.2, 45.6, UP_, 4.4, dict(DW, N='p_ox'), 'lino_red', 'ceil_white', None, ('p_green', 1.2), .5, 'corridor', 'corridor', ev=.15, name='corridor_u')
room('wc_back', 10.4, 11.95, 32.4, 34.0, UP_, 4.3, 'tile_green', 'tile_floor', 'ceil_white', None, None, .5, 'wc_back', 'small', .8)
room('dressing', 12.1, 17.6, 36.6, 40.7, UP_, 4.4, dict(W='p_ox', E=PW, S='pista', N='pista'), 'parquet', 'ceil_white', 'lacquer', None, .5, 'dressing', 'small', .4, ev=.15)
room('dressing2', 12.1, 15.3, 40.9, 45.6, UP_, 4.4, dict(W=PW, E=PW, S='p_teal', N='p_teal'), 'parquet', 'ceil_white', 'lacquer', None, .5, 'dressing2', 'small', .3, ev=.15)
room('shower', 15.5, 17.6, 40.9, 43.0, UP_, 4.3, 'tile_white', 'tile_floor', 'ceil_white', None, None, .6, 'shower', 'small', .8)
room('shower2', 15.5, 17.6, 43.2, 45.6, UP_, 4.3, 'tile_green', 'tile_floor', 'ceil_white', None, None, .5, 'shower', 'small', .8)
FR, BK_ = 'stucco_warm', 'stucco'
outer(FR, 'z', 0, -10, 12, -.15, 15, -1, 'front'); outer(BK_, 'x', -10, 0, 14, -.15, 15, -1, 'side'); outer(BK_, 'x', 12, 0, 14, -.15, 15, 1, 'side'); outer(BK_, 'z', 14, -10, 12, 6, 15, 1, 'side'); outer(BK_, 'z', 14, 10, 12, -.15, 6, 1, 'side'); outer(BK_, 'z', 14, -10, -8, -.15, 6, 1, 'side')
outer(BK_, 'x', -8, 14, 46, -.15, 8.6, -1, 'side'); outer(BK_, 'x', 10, 14, 32, -.15, 8.6, 1, 'side'); outer(BK_, 'x', 10, 32, 46, 4.7, 8.6, 1, 'side'); outer(BK_, 'z', 46, -8, 10, -.15, 8.6, 1, 'side')
outer('stucco_green', 'z', 32, 10, 18, -.15, 5, -1, 'annex'); outer('stucco_green', 'x', 18, 32, 46, -.15, 5, 1, 'annex'); outer('stucco_green', 'z', 46, 10, 18, -.15, 5, 1, 'annex')
def tag(item, side=1, w_=.28): return lambda s, w, h: sign(item, s * w / 2, 1.6, .023 * side, (0, 0, side), w_)
door('public', 'z', .2, -2.0, 2.2, 2.7, 0, 'lacquer', double=True, into=-1, style='port', maker=pleaf, back='lacquer', en='Futurum', fr='Futurum', trim='brass', room='outside')
hole('z', 4.15, -2.0, 4.0, 0, 2.9, 'hole', MB, step='terrazzo')
hole('x', 5.1, 9.0, 6.4, F + 1.02, F + 2.7, 'hole', 'lacquer', step='lacquer'); hole('x', -5.3, 11.7, 2.8, F, F + 2.5, 'hole', MD, step='terrazzo')
door('wc', 'x', -5.3, 8.4, .95, 2.05, F, 'lacquer', into=-1, hinge=0, en='Toilets', fr='Toilettes', trim='brass', room='foyer', maker=pleaf, extra=lambda s, w, h: sign('wc', s * w / 2, 1.62, -.023, (0, 0, -1), .42))
door('hall', 'z', 14.0, -1.6, 2.0, 2.4, F, 'lacquer', double=True, into=1, style='port', en='Ballroom', fr='La salle', trim='brass', start=1, room='foyer', maker=pleaf); door('hall2', 'z', 14.0, 2.6, 2.0, 2.4, F, 'lacquer', double=True, into=1, style='port', en='Ballroom', fr='La salle', trim='brass', start=1, room='foyer', maker=pleaf)
door('load', 'x', 9.8, 28.0, 2.0, 2.6, 0, 'p_green', double=True, into=-1, style='fire', back='p_ox', en='The bridge', fr='Le pont', trim='iron', room='outside')
door('backstage', 'z', 32.2, 14.0, 1.0, 2.15, 0, 'lacquer', into=1, hinge=1, maker=pleaf, back='p_green', en='Artists', fr='Artistes', trim='lacquer', room='outside', extra=lambda s, w, h: sign('private', s * w / 2, 1.62, -.02, (0, 0, -1), .3))
door('stage', 'x', 10.0, 44.3, 1.5, 2.2, -.2, 'dark_grey', double=True, into=-1, style='fire', back='p_red', en='Stage', fr='Scène', trim='iron', room='corridor', start=1)
door('office', 'x', 15.4, 33.0, .86, 2.05, 0, 'p_cream', into=1, hinge=1, room='stairhall', trim='lacquer', en='Production', fr='Production', start=1, extra=lambda s, w, h: sign('office', s * w / 2, 1.6, -.023, (0, 0, -1), .27))
hole('x', 12.1, 34.9, 2.2, F, F + 2.3, 'hole', 'lacquer', step='tile_red'); hole('x', 12.1, 39.0, 1.4, F, F + 2.2, 'hole', 'lacquer', step='tile_red'); hole('x', 12.07, 35.2, 1.2, UP_, UP_ + 2.2, 'hole', 'lacquer', step='lino_red')
door('kitchen', 'z', 41.9, 16.8, .9, 2.05, F, 'p_cream', into=1, hinge=1, room='resto', trim='lacquer', en='Kitchen', fr='Cuisine', start=1, extra=tag('kitchen', -1)); hole('z', 41.9, 14.3, 2.2, F + .98, F + 2.05, 'hole', 'steel', step='steel')
CU = 12.025
for n_, z_, it_, m_, tx in (('dressing', 38.4, 'dress1', 'p_ox', 1), ('dressing2', 43.4, 'dress2', 'p_teal', 2)): door(n_, 'x', CU, z_, .88, 2.05, UP_, m_, into=1, hinge=0, lock=n_, room='corridor_u', trim='lacquer', extra=(lambda it, k: lambda s, w, h: (sign(it, s * w / 2, 1.6, -.023, (0, 0, -1), .28), stick_wall((0, -.0235), (s * w, -.0235), .3, 1.4, 10, -s, seed=k, clump=2)))(it_, 120 + tx))
door('wc_back', 'z', 34.1, 11.2, .8, 2.02, UP_, 'p_cream', into=-1, hinge=0, lock='wc_back', room='corridor_u', trim='lacquer', extra=lambda s, w, h: paper('p_both', s * w / 2, 1.6, -.023, (0, 0, -1), .15, 0))
door('shower', 'z', 40.8, 16.6, .82, 2.02, UP_, 'p_cream', into=1, hinge=1, lock='shower', room='dressing', trim='lacquer', extra=lambda s, w, h: sign('shower', s * w / 2, 1.6, -.023, (0, 0, -1), .26)); door('shower2', 'x', 15.4, 44.6, .82, 2.02, UP_, 'p_cream', into=1, hinge=1, lock='shower2', room='dressing2', trim='lacquer', extra=lambda s, w, h: sign('shower', s * w / 2, 1.6, -.023, (0, 0, -1), .26))
# ---- windows
for x in (-7.6, 3.2, 6.1, 9.2): window('z', .2, x, 2.0, .7, 2.9, 'lacquer', 2, 1, 'glass_dirty', .45, sill='marble_dark', fake=True, bar=.06)
for y0, y1 in ((4.6, 6.5), (7.9, 9.7), (11.1, 12.9)):
    for i, x in enumerate((-8.2, -5.4, -2.0, 1.4, 4.2, 7.0, 9.8)): window('z', .2, x, 1.5 if x != -2.0 else 2.4, y0, y1, 'white_paint', 2 if x != -2.0 else 3, 2, 'glass_dirty', [0, .8, 0, .5, 0, .9, .3][(i + int(y0)) % 7], sill='lintel', fake=True)
window('z', 32.2, 11.2, .9, 2.55, 3.6, 'white_paint', 1, 2, 'glass_frost', .5, sill='lintel', reveal='tile_green'); window('z', 32.2, 13.75, 1.6, 2.7, 4.0, 'white_paint', 3, 2, 'glass', .7, sill='lintel', reveal='pista'); window('z', 32.2, 16.6, 1.3, .9, 2.1, 'white_paint', 2, 2, 'glass', .8, sill='lintel', reveal=PW)
for z in (38.0, 40.2): window('x', 17.8, z, 1.4, .35, 1.0, 'white_paint', 3, 1, 'glass_dirty', .8, sill='lintel', reveal='pista')
window('x', 17.8, 43.8, 1.4, .35, 1.0, 'white_paint', 3, 1, 'glass_dirty', .8, sill='lintel', reveal='tile_white')
for z, w in ((37.6, 1.3), (39.4, 1.3)): window('x', 17.8, z, w, UP_ + .9, UP_ + 2.2, 'white_paint', 2, 2, 'glass', .8, sill='lintel', reveal=PW)
window('x', 17.8, 42.0, .8, UP_ + 1.4, UP_ + 2.1, 'white_paint', 1, 1, 'glass_frost', .7, sill='lintel', reveal='tile_white'); window('x', 17.8, 44.4, .8, UP_ + 1.4, UP_ + 2.1, 'white_paint', 1, 1, 'glass_frost', .7, sill='lintel', reveal='tile_green'); window('z', 45.8, 13.6, 1.4, UP_ + .9, UP_ + 2.2, 'white_paint', 2, 2, 'glass', .7, sill='lintel', reveal='p_teal')
raise_walls(); trims(); windows(); print('walls'); redraw()
# ================================================================ the street house from outside
flat_roof((-8, 10, 14, 46), 8.2, 'conc', 'slate', .4, .3); flat_roof((10, 18, 32, 46), 4.75, 'conc', 'slate', .25, .3); pitched_roof((-10, 12, 0, 14), 15.0, 18.6, 'tiles_red', .45, 'x', BK_); St.room = 'outside'
with obj('front_dress', room='outside', col='none'):
    box(MD, 1, -.12, -.03, 22.1, .60, .08, .006); box('lintel', 1, 3.55, -.10, 22.3, .22, .24, .01); box('lintel', 1, 3.90, -.05, 22.2, .10, .14, .006); box('lintel', 1, 14.35, -.14, 22.3, .20, .30, .01); box('lintel', 1, 14.62, -.26, 22.6, .22, .54, .02); [box('lintel', x, 14.38, -.28, .14, .22, .36, .01) for x in np.arange(-9.7, 12, .62)]
    for x in (-9.7, -3.75, -.25, 11.7): box(FR, x, 3.95, -.06, .55, 10.4, .12, .006); box('lintel', x, 14.1, -.09, .66, .26, .18, .008); box('lintel', x, 4.0, -.09, .66, .22, .18, .008)
    for y in (7.25, 10.5): box('lintel', 1, y, -.04, 22.1, .10, .08, .004)
    for y0 in (4.6, 7.9, 11.1):
        for x in (-8.2, -5.4, 1.4, 4.2, 7.0, 9.8): box('lintel', x, y0 + 1.98, -.08, 1.85, .11, .16, .006); box('stucco', x, y0 - .52, -.02, 1.5, .38, .04, .004)
    # the grand door: marble, brass, two globes
    for s in (-1, 1): box(MB, -2 + s * 1.52, 0, -.14, .56, 3.4, .28, .01); box('brass', -2 + s * 1.52, 3.18, -.15, .60, .05, .32, .004); box('brass', -2 + s * 1.52, .34, -.15, .60, .04, .32, .004)
    box(MB, -2, 2.95, -.12, 3.6, .55, .24, .01); box('blk_metal', -2, 3.52, -.75, 4.4, .12, 1.5, .02); box('brass', -2, 3.51, -1.51, 4.42, .14, .02, .003); box('conc', -2, -.13, -.4, 3.4, .125, .8, .01)
    [tube('brass', [(-2 + s * 2.1, 3.62, -1.42), (-2 + s * 2.1, 4.9, -.02)], .012, 8) for s in (-1, 1)]; [tube('zinc', [(x, 14.6, -.07), (x, 0, -.07)], .055, 12) for x in (-9.25, 11.25)]
with obj('name', room='sign', col='none'):
    with at(-2.0, 3.68, -1.46): letters('FUTURUM', 'bebas', .92, 'L.sign.2900', .12, 'brass', 1.12)
light('letters', 'point', -2.0, 4.3, -2.9, 'sign', 2600, 2900, 8, room='sign'); light('canopy', 'spot', -2.0, 3.45, -.8, 'court', 2600, 2900, 7, (0, -1, 0), angle=130, inner=50, room='court')
with obj('soffit', room='court', col='none'): [cyl('L.court.2900', -2 + i * .55, 3.505, -.75, .055, .02, 14, .002) for i in range(-3, 4)]
with obj('yardside', room='outside', col='none'):
    box('conc', 11.0, -.13, 28.0, 2.0, .125, 2.6, .01); box('blk_metal', 10.55, 2.9, 28.0, 1.1, .06, 2.7, .006); box('p_ox', 14.0, 2.5, 31.55, 1.7, .06, .9, .006); [tube('zinc', [(x, 4.9, 31.92), (x, 0, 31.92)], .045, 12) for x in (10.3, 17.75)]; [tube('zinc', [(10.07, 8.2, z), (10.07, 0, z)], .05, 12) for z in (15.2, 24.5)]
    for z in np.arange(16.4, 31, 3.6): box(BK_, 10.07, -.12, z, .14, 8.2, .5, .006); box(BK_, -8.07, -.12, z, .14, 8.2, .5, .006)
sign('bridge', 10.004, 1.7, 26.4, (1, 0, 0), .5)
with at(10.0, 3.2, 28.0, -90): walllamp('bulkhead', 0, 0, 'court', 4200, 3500, 11, out=.7)
with at(14.0, 2.85, 32.0): walllamp('bulkhead', 0, 0, 'court', 1500, 2800, 7, out=.5)
print('outside'); redraw()
# ================================================================ the marble stair and the foyer
view((-2, 1.65, 1.0), (-1.5, -.6, 12), 17); St.room = 'vest'
with obj('vestfloor', col='none'): [box('brass', x, -.001, 2.2, .02, .005, 3.6, 0) for x in (-4.2, -2.0, .2)]; [box('brass', -2, -.001, z, 6.0, .005, .02, 0) for z in (1.2, 3.2)]
with obj('vestdress', col='none'): [box(MD, x, 0, z, .42, 3.6, .10, .006) for x in (-4.4, .4) for z in (.46, 3.95)]; box('stucco', -2, 3.72, 2.2, 5.9, .10, 3.5, .03); box('brass', -2, 3.60, 3.96, 4.2, .05, .06, .004)
sign('down', -2.0, 3.25, 3.994, (0, 0, -1), 1.0); lamp('globe', -2.0, 3.895, 2.2, 'foyer', 1300, 2700, 6, drop=.9, shadow=True)
with on('vest', 'E', 2.2): box_set('box', 1.6, z=-1.0)
sign('box', .995, 2.6, 2.2, (-1, 0, 0), .85); zone('box', -1.0, 1.0, -.1, 2.9, .6, 3.8, 'small'); sign('evac', -4.995, 1.6, 1.5, (1, 0, 0), .4); sign('poster0', -4.995, 1.7, 2.6, (1, 0, 0), .55, 1); put('exit', -2.0, 2.95, .42, 180, room='vest', col='none'); guards(-2.0, 0, -1, 2.8)
St.room = 'foyer'
with at(-2.0, F, 6.4, 180): stair(3.9, 7, 1.2 / 7, .30, MB, side=MD, nose='brass', rails=(-1, 1), rail='brass')
with obj('midrail', col='mesh'): tube('brass', [(-2, F, 6.42), (-2, F + .95, 6.42), (-2, .95, 4.32), (-2, .95, 4.05)], .024, 12, .08); tube('brass', [(-2, F + .55, 5.45), (-2, F + 1.4, 5.45)], .018, 10)
with obj('foyerlines', col='none'):
    for r_ in (2.6, 1.7, .8): tube('brass', [(-.1 + r_ * math.cos(a), F + .002, 10.0 + r_ * math.sin(a)) for a in np.linspace(0, 6.2832, 41)], .012, 5, 0)
    for i in range(8): a = i * .7854; beam('brass', (-.1 + .8 * math.cos(a), F + .001, 10 + .8 * math.sin(a)), (-.1 + 2.6 * math.cos(a), F + .001, 10 + 2.6 * math.sin(a)), .018, .006, 0)
with obj('foyercol', col='mesh'):
    for x, z in ((-4.2, 7.6), (3.4, 7.6), (-4.2, 12.0), (3.4, 12.0)): cyl(MD, x, F, z, .21, 4.0, 32, .004); cyl('brass', x, F, z, .235, .12, 32, .01); cyl('brass', x, 2.70, z, .25, .10, 32, .02); box('stucco', x, 2.80, z, .8, .4, .8, .02)
with obj('foyerceil', col='none'): [moulding('stucco', [(0, -.18), (.05, -.16), (.10, -.05), (.18, 0)], [(-5.2, 4.3), (5.0, 4.3), (5.0, 13.6), (-5.2, 13.6)], 3.19, True, -1)]
for x, z, sh in ((-.1, 10.0, 1), (-3.4, 11.0, 0), (3.0, 7.0, 0)): lamp('globe', x, 3.19, z, 'foyer', 1500, 2700, 7.5, drop=1.1, shadow=bool(sh), s=1.35)
with obj('foyerwall', col='none', shadow=False): sign('salon', .5, F + 3.05, 13.592, (0, 0, -1), 1.0); sign('ears', .5, F + 1.6, 13.592, (0, 0, -1), .55); [sign('poster%d' % i, x, F + 2.0, 13.592, (0, 0, -1), .52, r) for i, x, r in ((1, -3.3, 0), (2, -3.95, 1), (4, 4.4, -1))]; sign('wc', -5.194, F + 2.45, 7.0, (1, 0, 0), .8); [sign('poster%d' % i, 3.6 + k * .65, F + 2.0, 4.306, (0, 0, 1), .52) for k, i in enumerate((3, 5))]
put('radiator', 2.0, F, 4.42, 180, room='foyer', col='box'); put('potted_plant_01', 4.4, F, 4.95, 0, 1.0, room='foyer'); put('painted_wooden_bench', 4.4, F, 13.1, 0, room='foyer') if False else put('bench_wood', -4.75, F, 5.6, 90, room='foyer')
# four hundred hooks and one lady
St.room = 'cloak'; view((4.4, .45, 9.6), (11, .2, 9), 17)
with obj('cloakcounter', room='cloak'): box('lacquer', 5.42, F, 9.0, .30, 1.0, 6.4, .006); box(MD, 5.30, F + 1.0, 9.0, .62, .045, 6.5, .01); box('brass', 4.98, F + .985, 9.0, .02, .03, 6.5, .002)
q = random.Random(14)
for r_ in range(4):
    x = 6.95 + r_ * 1.25
    with obj('hookrack', room='cloak', col='box'):
        for z in (6.0, 8.9, 11.8): box('lacquer', x, F, z, .07, 2.05, .07, .006)
        box('lacquer', x, F + 1.62, 8.9, .035, .20, 6.0, .004); box('lacquer', x, F + 2.0, 8.9, .36, .03, 6.0, .004); [tube('brass', [(x + s * .018, F + 1.70, z), (x + s * .085, F + 1.67, z), (x + s * .095, F + 1.72, z)], .006, 6) for s in (-1, 1) for z in np.arange(6.15, 11.8, .19)]
    [sign('num%d' % ((k + r_) % 4), x - .02, F + 1.775, 6.75 + k * 1.44, (-1, 0, 0), 1.40, 0, .001) for k in range(4)]
    for k in range(17 if r_ < 2 else 7): put(q.choice(['shirt_grey', 'shirt_plain', 'tee3', 'shirt_grey', 'tee0']), x + q.choice([-1, 1]) * .13, F + 1.50, 6.2 + q.random() * 5.5, 90 + q.uniform(-8, 8), (.9, 1.15, 1.7), room='cloak', col='none')
sign('ladies400', 5.098, F + 2.93, 9.0, (-1, 0, 0), 1.5); sign('cloak', 5.0, F + 3.55, 9.0, (-1, 0, 0), 1.3) if False else None
with obj('cloaksigns', room='cloak', col='none', shadow=False): sign('lady', 5.27, F + 1.052, 10.8, (0, 1, 0), .24, 80); sign('rule', 8.0, F + 1.7, 13.592, (0, 0, -1), .5)
things([('radio', 5.35, 7.2, 60), ('mug', 5.3, 7.7, 0)], F + 1.047, room='cloak'); things([('ArmChair_01', 6.1, 12.75, 215), ('vintage_radio_transceiver', 11.1, 13.2, 180)], F, col='box', room='cloak')
for x in (7.6, 10.1): lamp('shade', x, 1.995, 9.0, 'foyer', 1000, 2700, 6, drop=.45)
St.room = 'shop'
with on('shop', 'N', -7.5): merch_set(3.6, lampy=2.6)
lamp('globe', -7.5, 1.895, 11.4, 'foyer', 800, 2700, 5, drop=.4)
St.room = 'wc_public'
with on('wc_public', 'W', 6.9): [stall((i - 1.5) * .98, .98, 1.5, 'lacquer', 2.1, 'wc_public', True, i == 2, 6, 510 + i, i == 3) for i in range(4)]
with on('wc_public', 'N', -6.6): urinals(0, 2, .72)
with on('wc_public', 'E', 5.9): basins(0, 2, .7)
for z in (5.9, 8.4): lamp('batten', -6.9, 1.695, z, 'wc', 1100, 3500, 5)
print('foyer'); redraw()
# ================================================================ the ballroom
view((1, .45, 21), (1, 1.6, 42), 18); St.room = 'hall'; BAL = 1.95; BZ = 19.4
PIL = [20.9, 24.6, 30.6, 34.3, 38.0]
with obj('pilaster', col='none'):                                                # old elegance, twice painted black; the capitals were too high for the brush
    for z in PIL:
        for s, x in ((1, X0), (-1, X1)): box(BL_, x + s * .07, F, z, .14, HY - F - .75, .62, .006); box(BL_, x + s * .09, F, z, .18, .30, .74, .008)
    for s, x in ((1, X0), (-1, X1)): box('gilt', x + s * .05, HY - .62, 30.0, .10, .07, 31.0, .006); box(CR, x + s * .16, HY - .40, 30.0, .32, .40, 31.0, .04); box('lacquer', x + s * .02, F, 30.0, .04, 1.05, 31.0, .003); box('gilt', x + s * .03, F + 1.05, 30.0, .06, .035, 31.0, .004)
for z in PIL:
    for x, ry in ((X0, -90), (X1, 90)): put(dyed('capital', p_x='gilt'), x, HY - .75 - .42 + .1, z, ry, room='hall', col='none')
with obj('mirrors', col='none'):                                                 # the strip of mirrors, some panes gone and never replaced
    q = random.Random(3)
    for i, z in enumerate(np.arange(15.6, 37.4, 1.12)):
        for j in range(3): box('charcoal' if q.random() < .06 else 'mirror_d', XC - 1.14 + j * 1.14, HY - .045 + q.uniform(-.002, .002), z, 1.11, .02, 1.09, .004)
    [box('gilt', XC + s * 1.80, HY - .10, 26.2, .16, .10, 23.0, .02) for s in (-1, 1)]; [box('gilt', XC, HY - .10, z, 3.7, .10, .16, .02) for z in (14.9, 37.6)]
with obj('coffer', col='none'): [box(CR, x, HY - .16, 30.0, .30, .16, 31.0, .02) for x in (-4.3, 6.3)]; [box(CR, x, HY - .16, z, 3.0, .16, .30, .02) for x in (-5.9, 7.9) for z in PIL]
for z in (18.2, 24.0, 29.8, 35.4):
    for x in (XC - 2.6, XC + 2.6): put(relit('globe_x', 'hall_house', 2600), x, HY - .9, z, 0, 1.3, room='hall', col='none'); hang('brass', x, z, HY - .9, HY)
for z in (18.2, 24.0, 29.8, 35.4): light('house', 'point', XC, HY - 1.2, z, 'hall_house', 4200, 2600, 13, shadow=z == 29.8)
# the gallery at the back
with obj('gallery', layer='Ground'):
    plate('parquet', [(X0, 14.4), (X1, 14.4), (X1, BZ), (-6.3, BZ), (-6.3, 18.9), (X0, 18.9)], BAL); plate(CR, [(X0, 14.4), (X1, 14.4), (X1, BZ), (-6.3, BZ), (-6.3, 18.9), (X0, 18.9)], BAL - .34, False); quad(BL_, (-6.3, BAL - .34, BZ), (X1, BAL - .34, BZ), (X1, BAL, BZ), (-6.3, BAL, BZ), (0, 0, 1)); quad(BL_, (-6.3, BAL - .34, 18.9), (-6.3, BAL - .34, BZ), (-6.3, BAL, BZ), (-6.3, BAL, 18.9), (-1, 0, 0))
with obj('galleryrail', col='mesh'):
    for x in np.arange(-6.0, 9.5, 1.7): box(BL_, x, BAL, BZ - .06, .14, 1.0, .14, .01); box('gilt', x, BAL + .93, BZ - .06, .17, .04, .17, .006)
    box('lacquer', 1.65, BAL + 1.0, BZ - .06, 15.9, .06, .20, .02); box('blk_metal', 1.65, BAL + .08, BZ - .06, 15.9, .84, .015, .001); [tube('brass', [(x + .85 + .32 * math.cos(a), BAL + .5 + .32 * math.sin(a), BZ - .03) for a in np.linspace(0, 6.2832, 25)], .010, 6, 0) for x in np.arange(-6.0, 9.0, 1.7)]
with obj('gallerycol', col='mesh'):
    for x in (-3.2, .2, 3.6, 7.0): cyl(BL_, x, F, 18.9, .13, BAL - .34 - F, 26, .004); cyl('gilt', x, BAL - .46, 18.9, .18, .12, 26, .03); cyl('gilt', x, F, 18.9, .17, .10, 26, .02)
with at(-6.95, F, 24.05, 180): stair(1.2, 17, (BAL - F) / 17, .30, 'lacquer', nose='brass', rails=(-1,), rail='brass')
with obj('gallerysteps', col='mesh', layer='Ground'): plate('parquet', [(X0, 18.88), (-6.3, 18.88), (-6.3, 18.96), (X0, 18.96)], BAL)
for x in (-1.5, 5.3): put(relit('batten_x', 'hall_work', 4000), x, BAL - .345, 16.8, 0, room='hall', col='none')
light('hall_work_g', 'point', 1.9, BAL - .7, 16.8, 'hall_work', 2400, 4000, 8); [box('L.hall_house.2600', x, BAL - .35, 16.6, .9, .012, .05, 0) for x in (-1.5, 5.3)]; light('under', 'point', 1.9, BAL - .8, 16.8, 'hall_house', 600, 2600, 7)
# the bridge from the yard
BR_ = 7.95
with obj('bridge', layer='Ground', col='mesh'):
    plate('blk_ply', [(BR_, 26.9), (X1, 26.9), (X1, 36.6), (BR_, 36.6)], 0); quad('blk_ply', (BR_, 0, 36.6), (X1, 0, 36.6), (X1, -.2, 38.6), (BR_, -.2, 38.6), (0, .995, .1)); quad('sheet_dark', (BR_, F, 26.9), (BR_, F, 38.6), (BR_, 0, 38.6), (BR_, 0, 26.9), (-1, 0, 0)); quad('sheet_dark', (BR_, F, 38.6), (X1, F, 38.6), (X1, -.2, 38.6), (BR_, -.2, 38.6), (0, 0, 1))
with obj('bridgerail', col='mesh'): railing('p_yellow', [(BR_ + .04, 26.9), (BR_ + .04, 38.5)], 0, 1.0, 'rails', 1.6)
with obj('bridgelines', col='none'): box('tape_yellow', BR_ + .02, -.03, 32.7, .05, .034, 11.7, .001); [box('tape_yellow', BR_ - .006, -.16, z, .012, .10, .35, 0) for z in np.arange(27.2, 38.4, .8)]
with at(8.78, F, 24.9): stair(1.55, 7, 1.2 / 7, .285, 'blk_ply', nose='tape_yellow', rails=(-1,), rail='p_yellow')
sign('bridge', X1 - .13, 1.55, 31.9, (-1, 0, 0), .5) if False else sign('bridge', X1 - .006, 1.5, 32.4, (-1, 0, 0), .5)
# the wall of televisions
with on('hall', 'W', 27.6):
    bar_set(6.4, 'lacquer', 'steel', back='plain', backmat='blk_metal', panel='frames', pend='globe', pendy=2.0, taps=3, workers=2, n=9, k=2600, seed=47, foot='brass', fridge=False, lum=650)
    ATLAS['tv'] = ATLAS['sign']
    with obj('tvshelf', col='none'): [box('blk_metal', 0, .93 + j * .56, -.24, 6.5, .025, .46, .002) for j in range(6)]; [box('blk_metal', x, .9, -.24, .03, 2.85, .46, .002) for x in np.linspace(-3.25, 3.25, 6)]
    q = random.Random(77); W2 = SIZE.get('television_02')
    for j in range(5):
        x = -3.05
        while x < 3.0:
            s = q.uniform(1.05, 1.28); w_ = .40 * s; put('television_02', x + w_ / 2, .957 + j * .56, -.24, q.uniform(-5, 5), s, col='none'); x += w_ + q.uniform(.03, .08)
            with at(x - w_ / 2 - .055, .957 + j * .56, -.24): card('tv', 'tv%d' % q.choice([0, 0, 0, 1, 1, 2, 3, 4, 4, 5, 6, 7]), (-.035 * s, .225 * s, -.178 * s), (0, 0, -1), .255 * s)
zone('hallbar', X0, -4.6, F - .1, 2.4, 24.2, 31.0, 'hall'); sign('drinks', X0 + .15, F + 1.75, 23.5, (1, 0, 0), .001) if False else sign('drinks', X0 + .006, F + 2.0, 31.55, (1, 0, 0), .55)
for z in (25.6, 27.6, 29.6): light('tvs', 'point', X0 + 1.0, F + 2.5, z, 'gear', 170, 9000, 6, colour=(.45, .62, 1))
stage_set(XC, 39.0, 9.6, 6.4, 1.0, F, 3.45, HY - .1, mon=1, mon_x=6.55, pa=5.55, rear=45.2, stick=14, truss=10.4, bright=1.5)
with at(XC, F, 21.6): foh_set(3.8, 2.0, .2, 'velvet')
zone('foh', -1.4, 3.4, F - .1, 2.4, 20.2, 23.0, 'hall')
with obj('wingdeck', room='wings', layer='Ground'):
    for a, b, z in ((X0, -3.8, 39.0), (5.8, X1, 38.6)): plate('blk_ply', [(a, z), (b, z), (b, Z1_), (a, Z1_)], -.2); quad('blk_ply', (a, F, z + .02), (b, F, z + .02), (b, -.2, z + .02), (a, -.2, z + .02), (0, 0, -1))
    quad('blk_ply', (5.8, F, 38.6), (5.8, F, 39.05), (5.8, -.2, 39.05), (5.8, -.2, 38.6), (-1, 0, 0)); plate('blk_ply', [(X1, 43.5), (10.4, 43.5), (10.4, 45.1), (X1, 45.1)], -.2)
    with at(-6.9, F, 37.6): stair(1.0, 5, .2, .28, 'blk_ply', nose='alu', rails=(1,))
with obj('blacks', room='wings', col='none'):
    for a, b in ((-6.35, -4.0), (6.0, 7.8)): curtain('velvet', (a, 39.1), (b, 39.1), -.18, 4.7, .2, .055, 6, 8)
    [tube('blk_metal', [(a, 4.73, 39.1), (b, 4.73, 39.1)], .024, 10) for a, b in ((X0, -3.9), (5.9, X1))]
with obj('wingblack', room='wings', col='box'): box('void', -5.2, -.2, 39.13, 2.3, 2.3, .03, 0)
with obj('wingblack', room='wings', col='box'): box('void', 6.9, -.2, 39.13, 1.9, 2.3, .03, 0)
for i in range(9): put('barrier', XC - 4.0 + i, F, 37.7, 0, room='hall')
for z in (32.4, 34.9): put('bench_wood', X0 + .32, F, z, 90, (1.2, 1, 1), room='hall'); [spot('tiers', X0 + .36, F, z + d, 90, 'sit', '', (XC, 1.4, 42)) for d in (-.42, .42)]
with obj('hallsigns', col='none', shadow=False): sign('ears', 5.0, F + 1.7, 14.406, (0, 0, 1), .6); sign('way', X1 - .006, 1.9, 25.4, (-1, 0, 0), .5); sign('evac', -4.4, F + 1.6, 14.406, (0, 0, 1), .42); [sign('poster%d' % i, x, F + 1.9, 14.406, (0, 0, 1), .52, r) for i, x, r in ((0, -3.8, 1), (3, 5.9, 0), (5, 6.6, -1))]
put('exit', -1.6, F + 2.6, 14.46, 180, room='hall', col='none'); put('exit', 2.6, F + 2.6, 14.46, 180, room='hall', col='none'); put('extinguisher', -3.1, F, 14.7, 180, room='hall', col='none'); put('hosereel', X1 - .01, F + 1.4, 21.5, 90, room='hall', col='none')
with at(0, F, 0): stains([(-5, 7.6, 20, 38)], 50, 23, .002, (.15, .7)); mess([(-5, 7.6, 20, 37)], 18)
lk = (XC, 1.4, 42); q = random.Random(12)
for x, z in ((-3.8, 21.2), (-3.4, 23.6), (4.6, 21.4), (5.9, 22.6), (-1.2, 25.0), (2.4, 25.4), (5.0, 26.0), (6.7, 28.2), (-3.0, 27.0)): spot('tiers', x, F, z, q.uniform(-10, 10), 'stand', '', lk)
for i in range(8): spot('tiers', -5.0 + i * 1.75, BAL, BZ - .48, jit(8), 'lean', '', (1, .8, 42))
pit_spots(-4.4, 6.6, 31.0, 36.8, 20, F, lk); zone('pit', X0, BR_, F - .2, 5, 30.4, 39, 'hall') if False else zone('pit', -6.6, BR_, F - .2, 5, 30.4, 39, 'hall'); zone('tiers', X0, X1, BAL - .1, 6, 14.4, BZ, 'hall'); zone('tiers', -4.6, X1, F - .2, 1.5, 14.4, 30.4, 'hall'); zone('tiers', X0, -6.6, F - .2, 5, 31.6, 37, 'hall')
crowd((-3.8, 6.0, 34.0, 37.2, F, True, 0), (-4.4, 7.0, 29.0, 34.0, F, False, .3), (-3.8, 7.0, 24.0, 29.0, F, False, .65), (-4.4, 8.6, 16.6, 18.8, BAL, False, .55)); Plan.site.update(crowdDoor=[-1.6, F, 15.2], echo='hall')
for z in (23.0, 28.6, 34.2):
    for x in (-3.6, 5.6): put(relit('batten_x', 'hall_work', 4200), x, HY - .02, z, 90, 1.2, room='hall', col='none')
    light('hall_work', 'point', XC, 4.6, z, 'hall_work', 17000, 4200, 16)
light('hall_work_s', 'spot', XC, 5.8, 28.6, 'hall_work', 16000, 4200, 17, (0, -1, .04), angle=150, inner=90, shadow=True)
for x, z, ry, p in ((6.4, 40.2, 262, 'stand'), (8.7, 40.0, 255, 'lean'), (7.6, 44.6, 240, 'stand'), (-4.7, 41.0, 95, 'stand'), (-5.8, 42.6, 100, 'lean'), (-4.6, 44.4, 110, 'stand')): spot('wings', x, -.2, z, ry, p, '', (XC, 1.4, 42))
zone('wings', X0, -3.8, -.5, 5, 39.0, Z1_, 'hall'); zone('wings', 5.8, X1, -.5, 5, 38.6, Z1_, 'hall')
with at(0, -.2, 0): cases([('case_long', -7.0, 40.6, 90, 2), ('case_long', -7.0, 42.2, 90, 2), ('case_cube', -7.05, 44.9, 90, 1), ('case_tall', 9.05, 41.6, 90, 1), ('case_cube', 9.05, 42.6, 90, 1)], 'wings'); things([('towels', -7.05, 44.9, 0, .62), ('waterpack', 9.05, 42.6, 5, .62)], 0, room='wings')
for x in (-5.6, 7.6): light('wing', 'point', x, 2.2, 42, 'running', 110, 6000, 5, room='wings', colour=(.12, .25, 1)); light('wing_work', 'point', x, 4.4, 42, 'stage_work', 1900, 4200, 7, room='wings'); put('batten_stage_work', x, 5.0, 42, 90, room='wings', col='none')
for x, y, z, ry, p in ((11.2, 0, 26.6, 60, 'lean'), (11.6, 0, 29.4, 110, 'stand'), (8.8, 0, 29.6, 200, 'stand'), (9.3, 0, 31.6, 250, 'lean'), (9.3, 0, 34.2, 250, 'lean')): spot('stairs', x, y, z, ry, p)
zone('stairs', BR_, 13.0, -.5, 3, 25.6, 38.5, 'hall'); put(relit('bulkhead_x', 'load', 3600), 9.58, 2.95, 28.0, 90, 1.2, room='hall', col='none'); light('load', 'point', 9.0, 2.7, 28.0, 'load', 1300, 3600, 6, room='hall'); cases([('case_long', 9.15, 36.0, 90, 1)], 'hall')
print('ballroom'); redraw()
# ================================================================ behind: seven steps down or one spiral up
view((14.6, 1.65, 32.9), (12.4, -.4, 36), 16); St.room = 'stairhall'
with obj('landing', layer='Ground'):
    plate('tile_red', [(12.2, 32.4), (15.3, 32.4), (15.3, 33.55), (12.2, 33.55)], 0); quad('p_green', (12.2, F, 33.55), (15.3, F, 33.55), (15.3, 0, 33.55), (12.2, 0, 33.55), (0, 0, 1))
hole_ = None
with obj('landingrail', col='mesh'): railing('p_green', [(13.45, 33.52), (15.28, 33.52)], 0, 1.0, 'bars', 1.2)
with at(12.83, F, 35.32, 180): stair(1.2, 7, 1.2 / 7, .253, 'tile_red', side='p_green', nose='tape_yellow', rails=(), rail='p_green')
with at(14.05, F, 35.1):
    with obj('spiral', layer='Ground', col='mesh'): spiral(1.16, 15, (UP_ - F) / 15, 180, 360, 'blk_metal', 'brass')
with obj('spiraltop', layer='Ground', col='mesh'): plate('grating', [(12.13, 34.6), (13.12, 34.6), (13.12, 35.62), (13.05, 35.8), (12.13, 35.8)], UP_); plate('blk_metal', [(12.13, 34.6), (13.05, 34.6), (13.05, 35.8), (12.13, 35.8)], UP_ - .05, False); [quad('blk_metal', (a[0], UP_ - .05, a[1]), (b[0], UP_ - .05, b[1]), (b[0], UP_, b[1]), (a[0], UP_, a[1]), n) for a, b, n in (((12.13, 34.6), (13.05, 34.6), (0, 0, -1)), ((12.13, 35.8), (13.05, 35.8), (0, 0, 1)), ((13.05, 34.6), (13.05, 35.8), (1, 0, 0)))]
sign('spiral', 15.294, .7, 35.6, (-1, 0, 0), .34, 2); sign('wifi', 15.294, 1.65, 33.42, (-1, 0, 0), .001) if False else None
lamp('globe', 13.75, 4.395, 34.3, 'corridor', 1500, 2700, 7, drop=.9, shadow=True); put('radiator', 15.2, F, 34.4, 90, room='stairhall', col='box') if False else None
St.room = 'corridor'
with obj('corfloor', layer='Ground'):
    plate('tile_red', [(10.4, 32.4), (12.0, 32.4), (12.0, 41.75), (10.4, 41.75)], F); plate('blk_ply', [(10.4, 43.02), (12.0, 43.02), (12.0, 45.6), (10.4, 45.6)], -.2)
with at(11.2, F, 41.72): stair(1.58, 5, .2, .26, 'blk_ply', nose='tape_yellow', rails=(1,), rail='p_green')
for z in (34.0, 38.6, 44.4): put(relit('globe_x', 'corridor', 2700), 11.2, LC - .02, z, 0, .7, room='corridor', col='none'); light('corridor', 'point', 11.2, LC - .45, z, 'corridor', 800, 2700, 5, shadow=z == 38.6)
with obj('corsigns', col='none', shadow=False): sign('stage_l', 10.406, F + 1.75, 40.8, (1, 0, 0), .32); sign('day', 10.406, F + 1.62, 36.2, (1, 0, 0), .22); sign('wifi', 10.406, F + 1.62, 36.6, (1, 0, 0), .22); sign('cater', 11.994, F + 1.65, 37.9, (-1, 0, 0), .3); [sign('poster%d' % i, 10.406, F + 1.7, z, (1, 0, 0), .5, r) for i, z, r in ((1, 38.0, 1), (4, 38.7, -1))]
put('radiator', 10.45, F, 33.6, -90, room='corridor', col='none'); sign('rad', 10.406, F + 1.25, 33.6, (1, 0, 0), .36, -1)
for x, y, z, ry, p in ((11.7, F, 36.9, 270, 'lean'), (10.75, F, 39.4, 90, 'lean'), (11.2, F, 32.9, 20, 'stand'), (10.75, UP_, 36.9, 90, 'lean'), (11.6, UP_, 40.9, 270, 'lean'), (11.1, UP_, 45.0, 180, 'stand')): spot('corridor', x, y, z, ry, p)
# the dumplings
St.room = 'resto'; view((12.7, .45, 37), (16.5, -.4, 41.6), 16)
with at(0, F, 0):
    for x, z in ((14.0, 38.4), (16.2, 38.4), (14.6, 40.12)): dining(x, z, 0, 4, table='foldtable', chair='chair_cafe', tw=1.6, seed=int(x * 7), cdist=.28)
    dining(16.75, 40.25, 90, 2, table='bistro_wood', chair='chair_cafe', seed=4)
[spot('resto', x, F, 41.25, 0, 'stand', 'breakfast lunch dinner snack hang meeting') for x in (13.6, 14.3, 15.0)]
with at(0, F + .985, 0): things([('plates', 13.5, 41.9, 0), ('bowls', 13.8, 41.9, 0), ('chafe_chicken', 14.6, 41.9, 0)], 0, room='resto')
with on('resto', 'S', 13.3):
    with obj('teebar'): box('lacquer', 0, 0, -.24, 1.9, .9, .44, .006); box(MD, 0, .9, -.25, 2.0, .035, .5, .006)
    things([('urn', -.6, -.25, 0), ('mugs', -.1, -.25, 0), ('mugs', .2, -.25, 90), ('jug_01', .6, -.25, 20)], .936)
[spot('bar', x, F, z, r, p, 'coffee beer water snack', (13.3, F + 1.1, 36.6)) for x, z, r, p in ((12.6, 37.3, 180, 'lean'), (13.1, 37.3, 180, 'stand'), (13.6, 37.3, 180, 'stand'), (14.55, 36.95, 250, 'lean'))]
zone('bar', 12.2, 14.8, F - .1, LC, 36.6, 37.55, 'small')
with obj('restowall', col='none', shadow=False): sign('menu', 12.206, F + 1.75, 40.6, (1, 0, 0), .55); sign('dump', 15.75, F + 1.62, 41.794, (0, 0, -1), .34, -2); sign('tv6', 15.2, F + 1.85, 36.606, (0, 0, 1), .001)
for x, z in ((14.0, 38.3), (16.2, 38.3), (14.6, 40.25), (16.7, 40.25)): lamp('shade', x, LC - .005, z, 'resto', 1500, 2550, 6.5, drop=.5, shadow=x == 14.6, s=.8)
St.room = 'kitchen'
with on('kitchen', 'N', 14.6): kitchen_line(4.2, True, True, 12)
with on('kitchen', 'S', 14.3): put('kit_table', 0, 0, -.37, 0); things([('stockpot', -.4, -.38, 0), ('salad', .1, -.38, 0), ('wooden_cutting_board', .5, -.36, 6)], .91)
zone('kitchen', 12.2, 17.6, F - .1, LC, 42.0, 45.6, 'small'); lamp('batten', 14.8, LC - .005, 43.8, 'kitchen', 1900, 3800, 5.5, shadow=True)
# upstairs
St.room = 'corridor_u'
for z in (36.2, 40.2, 44.4): put(relit('globe_x', 'corridor', 2700), 11.17, 4.38, z, 0, .7, room='corridor_u', col='none'); light('corridor', 'point', 11.17, 3.9, z, 'corridor', 800, 2700, 5)
[sign('poster%d' % i, 10.406, UP_ + 1.65, z, (1, 0, 0), .5, r) for i, z, r in ((0, 39.4, 1), (2, 41.8, 0), (5, 42.5, -1))]; put('radiator', 10.45, UP_, 37.9, -90, room='corridor_u', col='none')
St.room = 'wc_back'
with on('wc_back', 'S', 11.55) if False else on('wc_back', 'W', 32.95): put('wc', 0, 0, -.34, 0, col='box'); spot('wc_back', 0, 0, -.98, 0, 'stand', 'toilet')
with on('wc_back', 'E', 33.3): put('sink', 0, .86, 0, 0, (.7, 1, .6)); put('tap', 0, .86, -.06, 0, (.8, .9, .8), col='none', kind='tap', args=dict(sound='tap', seconds=6, what='tap')); spot('wc_back', 0, 0, -.55, 0, 'stand', 'wash_face')
put(relit('globe_x', 'wc_back', 2900), 11.2, 4.28, 33.2, 0, .7, room='wc_back', col='none'); light('wc_back', 'point', 11.2, 3.8, 33.2, 'wc_back', 700, 2900, 3.5)
St.room = 'office'
with on('office', 'E', 34.9): office_set(1.9, 8)
with on('office', 'N', 16.2): put('drawer_cabinet', 0, 0, -.3, 0)
spot('office', 16.3, 0, 33.3, 90, 'stand'); spot('office', 16.1, 0, 35.7, 100, 'stand'); lamp('globe', 16.5, 2.495, 34.4, 'office', 1100, 3000, 4.5, drop=.35, shadow=True); put('radiator', 16.6, 0, 32.45, 180, room='office', col='none')
St.room = 'dressing'; view((12.6, UP_ + 1.65, 37), (17, UP_ + .9, 40.4), 16)
with on('dressing', 'S', 14.4): mirror_table(0, 3.2, 2)
with on('dressing', 'N', 14.55): sofa('sofa_03', 0, -.52, 0, 3, s=.86)
with on('dressing', 'E', 38.5): sofa('sofa_02', 0, -.62, 0, 2, s=.88)
for z in (38.5,): put('radiator', 17.55, UP_, z, 90, room='dressing', col='none')
sign('rad', 17.594, UP_ + 1.7, 38.5, (-1, 0, 0), .001) if False else sign('rad', 15.7, UP_ + 1.5, 40.694, (0, 0, -1), .36, 2)
put('coffee_table_round_01', 14.6, UP_, 38.9, 0, (.7, .85, .7), room='dressing')
with at(0, UP_, 0): coffee_mess(14.6, 38.9, .42, 51, 6, .25)
with on('dressing', 'W', 40.0): snack_table(0, 1.2, seed=23)
put('vintage_grandfather_clock_01', 12.42, UP_, 37.0, -90, (.9, 1, .9), room='dressing')
for x, z, ry, o in ((13.0, 39.75, -90, 'snack water beer coffee'), (13.0, 40.25, -90, 'water beer snack coffee'), (13.3, 38.4, 80, 'warmup stretch call_home'), (16.0, 39.9, 220, '')): spot('dressing', x, UP_, z, ry, 'stand', o)
for x, z in ((13.8, 38.6), (16.0, 38.6)): lamp('globe', x, 4.395, z, 'dressing', 850, 2600, 5, drop=.55, shadow=x < 14)
St.room = 'dressing2'
with on('dressing2', 'W', 41.9): sofa('sofa_02', 0, -.44, 0, 2, 'dressing2', .88)
with on('dressing2', 'E', 42.6): mirror_table(0, 1.9, 1, 'dressing2', kind='plain', lum=500, place='dressing2')
with on('dressing2', 'N', 12.6): put('fridge_small', 0, 0, -.3, 0)
with on('dressing2', 'S', 13.9): hooks(0, 7, 1.7, .18, [('shirt_grey', 1), ('towel_hung', 4)], 'lacquer')
put('radiator', 14.2, UP_, 45.55, 0, room='dressing2', col='none'); put('modern_arm_chair_01', 14.55, UP_, 41.55, 215, .85, room='dressing2'); spot('dressing2', 14.5, UP_, 41.6, 215, 'sit'); [spot('dressing2', x, UP_, z, r, 'stand') for x, z, r in ((13.2, 43.6, 20), (13.4, 44.7, 200))]
lamp('globe', 13.7, 4.395, 43.2, 'dressing2', 1000, 2600, 5, drop=.5, shadow=True)
St.room = 'shower'
with on('shower', 'N', 17.0): shower_set(0, 1.05, .95, 'curtain', 'cloth_white')
with on('shower', 'W', 42.0): hooks(0, 5, 1.65, .2, [('towel_hung', 1), ('towel_hung_b', 3)], 'lacquer')
put(relit('globe_x', 'shower', 3000), 16.4, 4.28, 41.8, 0, .7, room='shower', col='none'); light('shower', 'point', 16.4, 3.8, 41.8, 'shower', 900, 3000, 4)
St.room = 'shower2'
with on('shower2', 'E', 45.0): shower_set(0, 1.05, .95, 'curtain', 'curtain_green')
with on('shower2', 'S', 16.4): hooks(0, 5, 1.65, .2, [('towel_hung', 2)], 'lacquer')
put(relit('globe_x', 'shower', 3000), 16.4, 4.28, 44.3, 0, .7, room='shower2', col='none'); light('shower', 'point', 16.4, 3.8, 44.3, 'shower', 900, 3000, 4)
finish_site()
V_ = [((XC, F + 1.65, 25.4), (XC, 1.2, 42)), ((XC, 1.45, 43.0), (XC, 1.8, 16)), ((7.0, F + 1.65, 32.6), (-7.4, 1.0, 26.6)), ((-5.4, BAL + 1.65, 15.4), (6, .6, 38)), ((-2.0, 1.65, .9), (-1.2, -.6, 12)), ((-4.6, F + 1.65, 12.9), (4.6, 0, 7)), ((3.6, F + 1.65, 10.6), (11.4, F + 1.2, 8.4)), ((8.9, 1.65, 27.4), (8.3, .9, 40)), ((14.9, 1.65, 32.8), (12.8, -.5, 36.2)), ((12.6, F + 1.65, 36.95), (17, F + .9, 41.6)), ((12.6, UP_ + 1.65, 37.6), (17, UP_ + .9, 40.6)), ((17.2, F + 1.65, 42.5), (13.4, F + 1.0, 45.2)), ((5.5, 1.7, -9.5), (-2, 5.4, 0)), ((19, 1.7, 21), (12, 2.4, 33)), ((-5.8, F + 1.65, 10.2), (-7.9, F + 1.3, 13.4)), ((14.8, UP_ + 1.65, 45.2), (12.4, UP_ + .9, 41.4)), ((-4.9, F + 1.65, 27.4), (-7.6, F + 2.0, 27.8))]
shots('prague', V_)
looks(*[(s, m, *V_[i]) for s, m, i in (('work', 690, 0), ('doors', 1160, 0), ('show', 1290, 1), ('doors', 1160, 2), ('doors', 1160, 3), ('doors', 1160, 4), ('doors', 1160, 5), ('doors', 1160, 6), ('work', 690, 7), ('work', 690, 8), ('doors', 1160, 9), ('doors', 1160, 10), ('work', 690, 11), ('work', 690, 12), ('doors', 1200, 12), ('work', 690, 13), ('doors', 1160, 14), ('work', 690, 15), ('doors', 1160, 16))])
