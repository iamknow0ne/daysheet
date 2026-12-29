"""Kulturfabrik Kofmehl, Solothurn: a new house in a coat of rusted steel plates, spotless inside. A black hall with a gallery on three sides, two stairs that mirror each other, a bar of nine metres in the foyer and a second one upstairs with a window over the street; behind the stage two white storeys with a cook, a laundry, three showers and a numbered towel for everybody."""
view((1, 1.65, 22), (1, 3.4, 42), 18); X0, X1, Z1_, XC = -9.6, 11.6, 45.7, 1.0; BL = 4.0; UP_ = 3.05; CO, BW, W_ = 'corten', 'black_wall', 'white_plaster'; H_ = 9.6
with part('washer'):
    box('p_white', 0, .02, -.31, .60, .84, .60, .012); lathe('steel', [(.15, 0), (.215, .004), (.215, .03), (.17, .045), (.15, .03)], 0, .40, -.612, 28, 'z'); cyl('glass_blk', 0, .40, -.655, .155, .03, 26, .01, 'z'); box('dark_grey', 0, .735, -.613, .56, .085, .008, .002); cyl('steel', .18, .778, -.632, .022, .03, 18, .003, 'z'); box('L.gear.1', -.12, .765, -.619, .07, .022, .003, 0); box('p_grey', -.20, .755, -.619, .10, .045, .006, .002)
with part('sortbins'):                                                           # paper, glass, tins, the rest: nobody here gets it wrong
    for i, c in enumerate(('p_blue', 'p_green', 'p_yellow', 'dark_grey')):
        x = -.66 + i * .44; box('galva', x, 0, -.24, .42, .92, .44, .008); box(c, x, .92, -.24, .42, .05, .44, .008); cyl('blk_paint', x, .972, -.24, .10, .004, 22, 0); box(c, x, .52, -.463, .30, .22, .004, .001)
room('foyer', X0, 6.6, 10.35, 15.75, 0, 3.6, dict(W=BW, E=CO, S=BW, N='charcoal'), 'conc_polish', 'charcoal', None, None, .35, '', 'corridor', ev=.1)
room('wc_public', 6.9, X1, 10.35, 15.75, 0, 2.9, dict(W='tile_white', E='tile_white', S='tile_white', N='p_ox'), 'tile_floor', 'ceil_white', None, None, .55, 'wc_public', 'small', .3, 'p_white')
room('hall', X0, X1, 16.05, Z1_, 0, H_, dict(W=BW, E=BW, S=BW, N='blk_plaster'), 'floor_black', 'charcoal', None, None, .14, '', 'hall', ev=0)
room('lounge', X0, X1, 10.35, 15.75, BL, 7.6, dict(W='oak', E='oak', S=BW, N=BW), None, 'charcoal', None, None, .35, '', 'hall', ev=0)
room('load', 12.35, 14.7, 30.35, Z1_, 0, 5.6, 'block_grey', None, 'charcoal', None, ('p_yellow', .12), .4, 'stairs', 'corridor', ev=.1)
room('corridor', 14.95, 17.9, 30.35, Z1_, 0, 2.7, dict(W=W_, E=W_, S=W_, N='p_ox'), 'lino_grey', None, 'dark_grey', None, .6, 'corridor', 'corridor', ev=.15)
room('corridor', 14.95, 17.9, 30.35, Z1_, UP_, 5.6, dict(W=W_, E=W_, S=W_, N='p_ox'), None, 'ceil_white', 'dark_grey', None, .6, 'corridor', 'corridor', ev=.15, name='corridor_u')
room('resto', 18.05, 21.65, 30.35, 36.9, 0, 2.7, dict(W=W_, E='oak', S=W_, N='p_ox'), 'planks', 'ceil_white', 'oak', None, .5, 'resto', 'small', ev=.2)
room('kitchen', 18.05, 21.65, 37.05, 41.0, 0, 2.7, 'tile_white', 'tile_floor', 'ceil_white', None, None, .65, 'kitchen', 'small', ev=.2)
room('laundry', 18.05, 21.65, 41.15, 43.3, 0, 2.7, dict(W=W_, E='tile_white', S='tile_white', N='tile_white'), 'tile_floor', 'ceil_white', None, None, .65, 'corridor', 'small', ev=.2)
room('wc_back', 18.05, 21.65, 43.45, Z1_, 0, 2.7, 'tile_white', 'tile_floor', 'ceil_white', None, None, .62, 'wc_back', 'small', .8)
room('dressing', 18.05, 21.65, 30.35, 35.6, UP_, 5.6, dict(W='p_ox', E=W_, S='oak', N=W_), 'planks', 'ceil_white', 'oak', None, .5, 'dressing', 'small', .4)
room('dressing2', 18.05, 21.65, 35.75, 39.4, UP_, 5.6, dict(W='charcoal', E=W_, S=W_, N='oak'), 'planks', 'ceil_white', 'oak', None, .5, 'dressing2', 'small', .3)
room('shower', 18.05, 21.65, 39.55, 43.0, UP_, 5.6, 'tile_white', 'tile_floor', 'ceil_white', None, None, .65, 'shower', 'small', .8)
room('office', 18.05, 21.65, 43.15, Z1_, UP_, 5.6, W_, 'lino_grey', 'ceil_white', 'dark_grey', None, .62, 'office', 'small', .3)
outer(CO, 'z', 10, -10, 12, -.15, 11, -1, 'front'); outer(CO, 'x', -10, 10, 46, -.15, 11, -1, 'side'); outer(CO, 'x', 12, 10, 30, -.15, 11, 1, 'side'); outer(CO, 'x', 12, 30, 46, 5.7, 11, 1, 'side'); outer(CO, 'z', 46, -10, 12, -.15, 11, 1, 'side')
outer(CO, 'z', 30, 12, 22, -.15, 6, -1, 'annex'); outer(CO, 'x', 22, 30, 46, -.15, 6, 1, 'annex'); outer(CO, 'z', 46, 12, 22, -.15, 6, 1, 'annex')
def tag(item, side=1, w_=.28): return lambda s, w, h: sign(item, s * w / 2, 1.6, .023 * side, (0, 0, side), w_)
# ---- ways
door('public', 'z', 10.175, -4.0, 2.4, 2.6, 0, 'blk_metal', double=True, into=-1, maker=gleaf, en='Kofmehl', fr='Kofmehl', trim='blk_metal', room='outside')
door('hall', 'z', 15.9, -7.0, 2.2, 2.5, 0, 'dark_grey', double=True, into=1, style='port', en='Hall', fr='La salle', trim='steel', start=1, room='foyer')
door('wc', 'x', 6.75, 11.6, .95, 2.1, 0, 'p_ox', into=1, hinge=0, en='Toilets', fr='Toilettes', trim='steel', room='foyer', extra=lambda s, w, h: sign('wc', s * w / 2, 1.62, -.023, (0, 0, -1), .4))
hole('z', 15.9, 1.0, 20.4, BL, 7.3, 'hole', BW, step='planks')
door('load', 'z', 30.175, 13.5, 2.0, 3.0, 0, 'dark_grey', double=True, into=-1, style='fire', back='p_yellow', en='Load-in', fr='Chargement', trim='blk_metal', room='outside')
door('stage', 'x', 11.975, 43.2, 2.0, 2.6, 1.0, 'dark_grey', double=True, into=1, style='fire', back='p_yellow', en='Stage', fr='Scène', trim='steel', room='load', start=1)
door('backstage', 'z', 30.175, 17.0, 1.05, 2.2, 0, 'blk_metal', into=1, hinge=1, maker=gleaf, en='Artists', fr='Artistes', trim='blk_metal', room='outside', extra=lambda s, w, h: sign('private', s * w / 2, 1.62, -.006, (0, 0, -1), .3))
door('loadin', 'x', 14.825, 36.2, 1.0, 2.1, 0, 'dark_grey', into=-1, hinge=1, style='port', en='Stage', fr='Scène', trim='steel', start=1, room='corridor', extra=tag('stage_l', 1))
C_ = 17.975
hole('x', C_, 32.6, 1.3, 0, 2.3, 'hole', 'oak', step='planks'); hole('z', 36.975, 20.3, 1.9, 1.0, 2.1, 'hole', 'steel', step='steel')
for n_, z_, y_, it_, m_ in (('kitchen', 39.6, 0, 'kitchen', 'dark_grey'), ('laundry', 42.3, 0, None, 'dark_grey'), ('wc_back', 44.7, 0, None, 'dark_grey'), ('dressing', 33.9, UP_, 'dress1', 'p_ox'), ('dressing2', 36.6, UP_, 'dress2', 'p_ox'), ('shower', 41.3, UP_, 'shower', 'dark_grey'), ('office', 44.4, UP_, 'office', 'dark_grey')):
    door(n_, 'x', C_, z_, .9, 2.08, y_, m_, into=1, hinge=0, lock=n_ if n_ in ('wc_back', 'dressing', 'dressing2', 'shower') else None, room='corridor_u' if y_ else 'corridor', trim='steel', start=1 if n_ in ('kitchen', 'laundry', 'office') else 0, extra=(lambda it: lambda s, w, h: sign(it, s * w / 2, 1.6, -.023, (0, 0, -1), .28) if it else None)(it_))
for x in (.6, 4.2): window('z', 10.175, x, 2.8, .45, 2.85, 'blk_metal', 2, 1, 'glass', .7, sill='blk_metal', reveal=BW)
window('z', 10.175, 9.25, 2.6, 1.9, 2.5, 'blk_metal', 3, 1, 'glass_frost', .5, sill='blk_metal', reveal='tile_white')
for x in (-6.2, -1.4, 3.4, 8.2): window('z', 10.175, x, 4.2, BL + .5, 7.1, 'blk_metal', 3, 1, 'glass', .7, sill='blk_metal', reveal=BW)
window('z', 30.175, 20.0, 2.6, .5, 2.4, 'blk_metal', 2, 1, 'glass', .9, sill='blk_metal', reveal='oak'); window('x', 21.825, 34.2, 2.6, .8, 2.3, 'blk_metal', 2, 1, 'glass', .9, sill='blk_metal', reveal='oak'); window('x', 21.825, 39.0, 1.6, 1.5, 2.3, 'blk_metal', 2, 1, 'glass_frost', .8, sill='blk_metal', reveal='tile_white')
window('z', 30.175, 20.0, 2.2, UP_ + .9, UP_ + 2.15, 'blk_metal', 2, 1, 'glass', .9, sill='blk_metal', reveal='oak'); window('z', 30.175, 16.4, 1.8, UP_ + .5, UP_ + 2.15, 'blk_metal', 2, 1, 'glass', .8, sill='blk_metal', reveal=W_)
for z, w, g in ((32.9, 1.8, 'glass'), (37.6, 1.8, 'glass'), (41.3, 1.6, 'glass_frost'), (44.4, 1.4, 'glass')): window('x', 21.825, z, w, UP_ + (1.5 if g == 'glass_frost' else .95), UP_ + 2.15, 'blk_metal', 2, 1, g, .8, sill='blk_metal', reveal=W_)
raise_walls(); trims(); windows(); print('walls'); redraw()
# ================================================================ floors with openings
STZ = (38.0, 42.7)
def slab(id_, hole_, y_, up, mat):
    r = R_(id_)
    with obj('floor' if up else 'ceiling', room=id_, layer='Ground'): plate(mat, [(r.x0, r.z0), (r.x1, r.z0), (r.x1, r.z1), (r.x0, r.z1)], y_, up, [[(hole_[0], hole_[2]), (hole_[1], hole_[2]), (hole_[1], hole_[3]), (hole_[0], hole_[3])]])
VO = (14.95, 16.15, *STZ); slab('corridor', VO, 2.7, False, 'ceil_white'); slab('corridor_u', VO, UP_, True, 'lino_grey')
with obj('voidedge', room='corridor', col='none', layer='Ground'):
    for a, b, n in (((16.15, STZ[0]), (16.15, STZ[1]), (-1, 0, 0)), ((14.95, STZ[0]), (16.15, STZ[0]), (0, 0, 1)), ((14.95, STZ[1]), (16.15, STZ[1]), (0, 0, -1))): quad('p_ox', (a[0], 2.7, a[1]), (b[0], 2.7, b[1]), (b[0], UP_, b[1]), (a[0], UP_, a[1]), n)
St.room = 'corridor'
with at(15.55, 0, STZ[0]): stair(1.14, 17, UP_ / 17, (STZ[1] - STZ[0]) / 17, 'conc_floor', nose='tape_yellow', rails=(1,), rail='blk_metal')
with obj('voidrail', room='corridor_u', col='mesh'): railing('blk_metal', [(15.0, STZ[0] - .05), (16.22, STZ[0] - .05), (16.22, STZ[1] - .05)], UP_, 1.05, 'bars', 1.3)
with obj('loungefloor', room='lounge', layer='Ground'): plate('planks', [(X0, 10.35), (X1, 10.35), (X1, 16.05), (X0, 16.05)], BL)
# ================================================================ outside: a coat of steel
flat_roof((-10, 12, 10, 46), 10.65, 'conc', 'slate', .35, .3, 'blk_metal'); flat_roof((12, 22, 30, 46), 5.75, 'conc', 'slate', .25, .3, 'blk_metal'); St.room = 'outside'
with obj('joints', room='outside', col='none'):                                  # the plates: shadow gaps, to the centimetre
    for y in np.arange(1.35, 10.9, 1.375): box('corten_dark', 1, y - .008, 9.996, 22, .016, .02, 0); [box('corten_dark', s, y - .008, m, .02, .016, d, 0) for s, m, d in ((-10.0, 28, 36), (12.0, 20, 20))]; box('corten_dark', 1, y - .008, 46.0, 22, .016, .02, 0)
    for x in np.arange(-7.8, 11.9, 2.2): box('corten_dark', x, -.12, 9.996, .016, 11.1, .02, 0)
    for z in np.arange(12.25, 46, 2.25): box('corten_dark', -10.0, -.12, z, .02, 11.1, .016, 0); box('corten_dark', 12.0, -.12 if z < 30 else 6.1, z, .02, 11.1 if z < 30 else 4.9, .016, 0)
    for y in (1.35, 2.725, 4.1, 5.475): box('corten_dark', 17, y - .008, 29.996, 10, .016, .02, 0); box('corten_dark', 22.0, y - .008, 38, .02, .016, 16, 0)
    for x in (12.4, 14.75, 15.9, 18.3): box('corten_dark', x, -.12, 29.996, .016, 6.1, .02, 0)
    for z in np.arange(32.2, 46, 2.25): box('corten_dark', 22.0, -.12, z, .02, 6.1, .016, 0)
with obj('dress', room='outside', col='none'):
    box('blk_metal', -4.0, 2.95, 9.0, 4.4, .07, 2.0, .006); box('conc', -4.0, -.13, 9.0, 4.4, .125, 2.0, .01); box('L.court.3000', -4.0, 2.944, 9.0, 3.6, .008, .05, 0); box('blk_metal', 13.5, 3.15, 29.5, 2.9, .06, 1.0, .006); box('blk_metal', 17.0, 2.42, 29.55, 1.8, .06, .9, .006)
with obj('name', room='sign', col='none'):
    with at(3.4, 8.35, 9.9): letters('KOFMEHL', 'anton', 1.75, 'L.sign.3000', .10, 'blk_metal')
light('letters', 'point', 3.4, 8.8, 7.6, 'sign', 3000, 3000, 10, room='sign'); light('canopy', 'spot', -4.0, 2.9, 9.0, 'court', 2800, 3000, 7, (0, -1, 0), angle=135, inner=50, room='court')
with obj('wash', room='court', col='none'): [box('blk_metal', x, .0, 9.55, .22, .10, .14, .01) for x in (-8.6, 2.4, 7.2)]
for x in (-8.6, 2.4, 7.2): light('wash', 'spot', x, .15, 9.4, 'court', 2300, 2500, 9, (0, 1, .10), angle=60, inner=20, room='court')
with at(13.5, 3.75, 30.0): walllamp('bulkhead', 0, 0, 'court', 4500, 4000, 11, out=.6)
with at(17.0, 2.85, 30.0): walllamp('bulkhead', 0, 0, 'court', 1800, 3000, 7, out=.5)
put('sortbins', 19.6, 0, 29.95, 0, room='outside', col='box'); sign('waste', 19.6, 1.35, 29.99, (0, 0, -1), .5); sign('name', 15.35, 1.55, 29.99, (0, 0, -1), .5); print('steel coat'); redraw()
# ================================================================ foyer: nine metres of bar
view((-8.6, 1.65, 11), (5, 1.3, 15), 17); St.room = 'foyer'
with on('foyer', 'N', 1.6): bar_set(8.8, CO, 'steel', back='shelves', backmat='blk_metal', pend='pendant', pendy=1.9, drop=1.1, taps=4, workers=3, n=11, k=2700, seed=71, foot='steel', h=1.08, lum=900)
sign('drinks', -3.6, 1.95, 15.745, (0, 0, -1), .6); zone('hallbar', -3.2, 6.6, -.1, 3.3, 12.4, 15.75, 'corridor')
with on('foyer', 'S', -7.9): box_set('box', 1.6, z=-1.0)
sign('box', -7.9, 2.86, 10.354, (0, 0, 1), .75); zone('box', -9.0, -6.6, -.1, 2.7, 10.35, 12.2, 'small')
with on('foyer', 'W', 13.75):
    for i in range(2): put('number_rail', -.9 + i * 1.8, 0, -.42, 0, .95, col='box')
    q = random.Random(6); [put(q.choice(['shirt_grey', 'shirt_plain', 'tee3']), -1.65 + i * .22, 1.45, -.46, 90 + q.uniform(-3, 3), (.9, 1.1, 1.5), col='none') for i in range(16)]
sign('cloak', X0 + .005, 2.55, 13.75, (1, 0, 0), 1.2)
with obj('foyerwall', col='none', shadow=False): sign('hall', -7.0, 2.85, 15.745, (0, 0, -1), .8); sign('ears', -5.3, 2.2, 15.745, (0, 0, -1), .5); sign('evac', -5.3, 1.55, 15.745, (0, 0, -1), .4); [sign('poster%d' % i, 6.594, 1.75, 12.9 + k * .75, (-1, 0, 0), .55) for k, i in enumerate((0, 2, 4))]
put('sortbins', 2.4, 0, 10.4, 180, room='foyer', col='box')
with obj('foyerlines', col='none'): [box('L.foyer.3000', x, 3.585, 13.0, .04, .015, 4.4, 0) for x in (-8.2, -5.4, -2.6, .2, 3.0, 5.8)]
for x in (-8.2, -2.6, 3.0): light('foyer', 'point', x, 3.1, 12.6, 'foyer', 1300, 3000, 7, shadow=x == -2.6)
for x in (.4, 4.4): put('round_wooden_table_02', x, 0, 11.6, 0, 1, room='foyer')
put('exit', -4.0, 2.9, 10.4, 180, room='foyer', col='none'); put('extinguisher', -2.35, 0, 10.65, 180, room='foyer', col='none'); guards(-4.0, 10.0, -1, 3.0)
St.room = 'wc_public'
with on('wc_public', 'E', 13.0): [stall((i - 2) * .98, .98, 1.5, 'dark_grey', 2.1, 'wc_public', True, i == 1, 2, 210 + i, i == 4) for i in range(5)]
with on('wc_public', 'N', 8.4): urinals(0, 3, .74)
with on('wc_public', 'S', 8.4): basins(0, 3, .7, trough='steel')
for z in (11.8, 14.2): lamp('panel', 8.7, 2.895, z, 'wc', 1500, 4000, 6)
print('foyer'); redraw()
# ================================================================ the hall
view((1, 1.65, 21), (1, 3.4, 42), 18); St.room = 'hall'; GZ = 35.0; WG, EG = -7.3, 9.3; SG = 19.2; SZ = (20.2, 26.15)
with obj('gallery', layer='Ground'):
    def floors_(y, up, mat):
        for a, b, c, d in ((X0, X1, 16.05, SG), (X0, WG, SG, SZ[0]), (EG, X1, SG, SZ[0]), (-8.35, WG, *SZ), (EG, 10.35, *SZ), (X0, WG, SZ[1], GZ), (EG, X1, SZ[1], GZ)): plate(mat, [(a, c), (b, c), (b, d), (a, d)], y, up)
    floors_(BL, True, 'planks'); floors_(BL - .32, False, 'charcoal')
    for a, b, n in (((WG, SG), (EG, SG), (0, 0, 1)), ((WG, SG), (WG, GZ), (1, 0, 0)), ((EG, SG), (EG, GZ), (-1, 0, 0)), ((X0, GZ), (WG, GZ), (0, 0, 1)), ((EG, GZ), (X1, GZ), (0, 0, 1)), ((-8.35, SZ[0]), (-8.35, SZ[1]), (-1, 0, 0)), ((10.35, SZ[0]), (10.35, SZ[1]), (1, 0, 0)), ((X0, SZ[0]), (-8.35, SZ[0]), (0, 0, 1)), ((10.35, SZ[0]), (X1, SZ[0]), (0, 0, 1)), ((X0, SZ[1]), (-8.35, SZ[1]), (0, 0, -1)), ((10.35, SZ[1]), (X1, SZ[1]), (0, 0, -1))): quad('blk_metal', (a[0], BL - .32, a[1]), (b[0], BL - .32, b[1]), (b[0], BL, b[1]), (a[0], BL, a[1]), n)
with obj('galleryfront', col='mesh'):                                            # rusted plates again, an oak rail to lean on
    for p, q in (((WG, SG), (EG, SG)), ((WG, GZ), (WG, SG)), ((EG, SG), (EG, GZ)), ((X0, GZ), (WG, GZ)), ((EG, GZ), (X1, GZ))):
        p, q = np.array(p, float), np.array(q, float); L_ = np.linalg.norm(q - p); n = max(1, round(L_ / 1.45)); d = (q - p) / L_
        for i in range(n):
            m = p + d * L_ * (i + .5) / n
            with at(m[0], BL + .02, m[1], along(p, q)): box(CO, 0, 0, 0, L_ / n - .025, .92, .02, .002)
        m = (p + q) / 2
        with at(m[0], BL + 1.0, m[1], along(p, q)): box('oak', 0, 0, 0, L_ + .1, .05, .20, .01); box('blk_metal', 0, -.03, 0, L_, .03, .06, .002)
with obj('stairrail', col='mesh'):
    for s, x in ((1, -8.30), (-1, 10.30)): railing('blk_metal', [(x, SZ[0]), (x, SZ[1] + .05), (X0 + .05 if s > 0 else X1 - .05, SZ[1] + .05)], BL, 1.05, 'bars', 1.4)
for x, s in ((-8.96, -1), (10.96, 1)):
    with at(x, 0, SZ[1], 180): stair(1.18, 22, BL / 22, (SZ[1] - SZ[0]) / 22, 'conc_floor', side='blk_metal', nose='tape_yellow', rails=(s,), rail='blk_metal', closed=False)
    with obj('stringer', col='none'): [beam('blk_metal', (x + k * .60, .02, SZ[1]), (x + k * .60, BL - .02, SZ[0]), .02, .30) for k in (-1, 1)]
with obj('columns', col='mesh'):
    for z in (SG, 24.4, 29.7, GZ - .05):
        for x in (WG - .1, EG + .1): box('blk_metal', x, 0, z, .16, BL - .32, .16, .004); box('blk_metal', x, 0, z, .30, .02, .30, .002)
    for x in (-1.8, 3.8): box('blk_metal', x, 0, SG - .1, .16, BL - .32, .16, .004)
with obj('ledline', col='none'):
    box('L.hall_house.2700', 1, BL - .335, SG - .06, 16.4, .014, .04, 0); [box('L.hall_house.2700', x, BL - .335, (SG + GZ) / 2, .04, .014, GZ - SG, 0) for x in (WG - .06, EG + .06)]
for z in (18.9, 24.6, 31.6):
    for x in (-7.8, 9.8): light('ledline', 'point', x, BL - .85, z, 'hall_house', 1500, 2700, 8)
light('ledline', 'point', 1, BL - .85, 18.4, 'hall_house', 1700, 2700, 9)
for z in np.arange(18.2, 45, 3.8):
    with obj('truss', col='none'): steel_truss(X0 + .02, X1 - .02, z, 9.45, 9.45, 'blk_metal', 7, 8.5, .085)
with obj('ducts', col='none'):
    for x in (-8.7, 10.7): tube('galva', [(x, 7.7, 16.1), (x, 7.7, 36.5)], .30, 26); [box('blk_paint', x + (.29 if x < 0 else -.29), 7.6, z, .03, .16, .6, .002) for z in np.arange(17.5, 36, 2.6)]
with obj('acoustic', col='none'):                                                # acoustic plates in one exact row
    for z in np.arange(20.4, 35.5, 3.0): [box('foam_grey', x + s * .05, 5.4, z, .08, 1.6, 2.4, .012) for s, x in ((1, X0), (-1, X1))]
stage_set(XC, 38.7, 10.0, 6.4, 1.0, 0, 3.6, 8.45, mon=1, pa=6.2, rear=45.35, stick=3, truss=11.4, bright=1.7)
with at(XC, 0, 21.0): foh_set(4.0, 2.1, .25, 'velvet')
with obj('wingdeck', room='wings', layer='Ground'):
    for a, b in ((X0, -4.0), (6.0, X1)): plate('blk_ply', [(a, 38.7), (b, 38.7), (b, Z1_), (a, Z1_)], 1.0); quad('blk_ply', (a, 0, 38.72), (b, 0, 38.72), (b, 1, 38.72), (a, 1, 38.72), (0, 0, -1))
    with at(-8.6, 0, 37.3): stair(1.0, 5, .2, .28, 'blk_ply', nose='alu', rails=(1,))
with obj('blacks', room='wings', col='none'):
    for a, b in ((-8.0, -4.2), (6.2, X1 - .05)): curtain('velvet', (a, 38.8), (b, 38.8), 1.02, 7.6, .2, .055, 7, 9); tube('blk_metal', [(a, 7.63, 38.8), (b, 7.63, 38.8)], .024, 10)
with obj('wingblack', room='wings', col='box'): box('void', -6.1, 1, 38.83, 3.6, 2.3, .03, 0)
with obj('wingblack', room='wings', col='box'): box('void', 8.8, 1, 38.83, 5.0, 2.3, .03, 0)
for i in range(11): put('barrier', XC - 5.0 + i, 0, 37.3, 0, room='hall')
with on('hall', 'W', 29.2): merch_set(3.8, lampy=2.6)
with obj('floorlines', col='none'): [line_on_floor('tape_yellow', [(x, 27.0), (x, 36.8)], .06, .003) for x in (WG + .25, EG - .25)]
with obj('hallsigns', col='none', shadow=False): sign('way', X1 - .005, 2.4, 33.0, (-1, 0, 0), .6); sign('ears', X1 - .005, 1.8, 28.4, (-1, 0, 0), .8); sign('evac', X1 - .005, 1.6, 30.2, (-1, 0, 0), .5); sign('waste', X1 - .005, 1.45, 31.6, (-1, 0, 0), .5)
put('sortbins', X1 - .02, 0, 31.6, 90, room='hall', col='box'); put('hosereel', X0 + .01, 1.4, 33.0, -90, room='hall', col='none'); put('extinguisher', X0 + .2, 0, 33.6, -90, room='hall', col='none'); put('exit', -7.0, 2.8, 16.1, 180, room='hall', col='none')
stains([(-7, 9, 20, 37)], 16, 13, .002, (.1, .5)); mess([(-6.8, 8.8, 23, 37)], 6)
lk = (XC, 2.4, 41); q = random.Random(5)
for x, z in ((-5.4, 23.4), (-3.2, 24.6), (.2, 24.2), (3.4, 25.0), (5.8, 23.8), (7.4, 26.0), (-5.9, 27.4), (-1.4, 27.0), (4.6, 28.0)): spot('tiers', x, 0, z, q.uniform(-10, 10), 'stand', '', lk)
for i in range(6): spot('tiers', -5.6 + i * 2.6, BL, SG - .42, jit(8), 'lean', '', (1, 1.8, 40))
for z in (28.4, 30.6, 33.0): spot('tiers', WG - .42, BL, z, 62, 'lean', '', (1, 1.8, 41)); spot('tiers', EG + .42, BL, z, 298, 'lean', '', (1, 1.8, 41))
pit_spots(-4.6, 6.6, 31.0, 36.6, 20, 0, lk); zone('pit', WG, EG, -.2, 9, 30.4, 38.7, 'hall'); zone('tiers', X0, X1, -.2, 3.7, 16.05, 30.4, 'hall'); zone('tiers', X0, X1, BL - .1, 9, 16.05, GZ, 'hall')
crowd((-4.8, 6.8, 33.2, 36.9, 0, True, 0), (-6.6, 8.6, 27.6, 33.2, 0, False, .3), (-6.6, 8.6, 23.0, 27.6, 0, False, .65), (-6.8, 8.8, 17.4, 18.8, BL, False, .5)); Plan.site.update(crowdDoor=[-7.0, 0, 16.9], echo='hall')
for z in (22.4, 28.0, 33.6):
    for x in (-3.4, 5.4): put(relit('batten_x', 'hall_work', 4300), x, 8.3, z, 90, 1.3, room='hall', col='none')
    light('hall_work', 'point', XC, 7.0, z, 'hall_work', 14000, 4300, 17)
light('hall_work_s', 'spot', XC, 8.2, 28.2, 'hall_work', 24000, 4300, 20, (0, -1, .04), angle=150, inner=90, shadow=True)
for x, z in ((-8.4, 22), (-8.4, 31), (10.4, 22), (10.4, 31), (-3, 17.6), (5, 17.6)): put(relit('batten_x', 'hall_work', 4300), x, BL - .325, z, 90 if abs(x) > 6 else 0, room='hall', col='none')
for x, z in ((-8.2, 27), (10.2, 27), (1, 17.8)): light('hall_work_b', 'point', x, 2.9, z, 'hall_work', 2600, 4300, 8)
for z in (25.8, 33.4):
    for x in (-4.6, -.8, 2.8, 6.6): put(relit('par_x', 'hall_house', 2700), x, 8.35, z, 0, 1.2, room='hall', col='none')
    for x in (-2.7, 4.7): light('house', 'spot', x, 8.0, z, 'hall_house', 6000, 2700, 13, (0, -1, 0), angle=95, inner=30)
for x, y, z, ry, p in ((-5.2, 1, 41.4, 95, 'stand'), (-6.6, 1, 43.4, 105, 'lean'), (7.0, 1, 41.0, 260, 'stand'), (9.6, 1, 41.4, 255, 'lean'), (7.8, 1, 44.6, 240, 'stand'), (-5.0, 1, 44.4, 110, 'stand')): spot('wings', x, y, z, ry, p, '', (XC, 2.6, 41.5))
zone('wings', X0, -4.0, .5, 9, 38.7, Z1_, 'hall'); zone('wings', 6.0, X1, .5, 9, 38.7, Z1_, 'hall')
with at(0, 1, 0):
    cases([('case_long', -8.9, 40.4, 90, 2), ('case_long', -8.9, 41.8, 90, 2), ('case_cube', -8.95, 43.0, 90, 2), ('case_tall', 10.95, 39.6, 90, 1), ('case_tall', 10.95, 40.5, 90, 1)], 'wings'); things([('rack', 8.6, 39.4, 180), ('stepladder', -9.2, 45.0, 0)], 0, col='box', room='wings'); things([('towels', 8.6, 39.4, 0, 1.04), ('waterpack', 10.95, 39.6, 5, 1.3)], 0, room='wings')
    [put('coil_big', -7.7 + (i % 5) * .52, .0, 45.1 - (i // 5) * .52, 0, .9, room='wings', col='none') for i in range(10)]      # coiled like in the manual, in two rows
for x in (-6.4, 8.4): light('wing', 'point', x, 3.4, 42, 'running', 120, 6000, 6, room='wings', colour=(.12, .25, 1)); light('wing_work', 'point', x, 4.8, 42, 'stage_work', 2200, 4300, 8, room='wings'); put('batten_stage_work', x, 5.2, 42, 90, room='wings', col='none')
print('hall'); redraw()
# ================================================================ upstairs: the second bar and the window over the street
view((-8.6, BL + 1.65, 11), (7, BL + 1.1, 14), 17); St.room = 'lounge'; Plan.sees['hall'] = ['lounge', 'wings']; Plan.sees['lounge'] = ['hall', 'wings']
with on('lounge', 'E', 12.9): bar_set(4.4, 'oak', 'steel', panel='boards', pendy=1.9, pend='globe', taps=2, workers=1, n=5, k=2700, seed=15, foot='steel', rows=1, lum=800)
zone('hallbar', 8.2, X1, BL - .1, 7.6, 10.35, 15.75, 'hall')
for x in (-7.6, -4.4, -1.2, 2.0, 5.2):
    put('round_wooden_table_02', x, BL, 12.0, 0, room='lounge'); lamp('globe', x, 7.595, 12.0, 'hall_house', 650, 2700, 5.5, drop=2.0)
    for a, c in ((.5, 'p_ox'), (2.6, 'blk_paint'), (4.7, 'p_ox')): put(dyed('eames', p_orange=c), x + .74 * math.cos(a), BL, 12.0 + .74 * math.sin(a), math.degrees(-a) + 90, room='lounge')
with obj('loungewall', col='none', shadow=False): [sign('poster%d' % i, X0 + .005, BL + 1.6, 11.3 + i * .72, (1, 0, 0), .55) for i in range(6)]
put(relit('batten_x', 'hall_work', 4300), 1, 7.59, 13.4, 0, room='lounge', col='none'); light('lounge_work', 'point', 1, 6.9, 13.4, 'hall_work', 3000, 4300, 10); print('lounge'); redraw()
# ================================================================ behind: the loading corridor
St.room = 'load'; view((13.5, 1.65, 31), (13.5, 2, 44), 17)
with at(13.525, 0, 38.0): ramp(2.3, 1.0, 3.8, 'conc_polish', rails=(-1,), rail='p_yellow')
with obj('loadfloor', layer='Ground'): plate('conc_polish', [(12.35, 30.35), (14.7, 30.35), (14.7, 38.02), (12.35, 38.02)], 0); plate('conc_polish', [(12.35, 41.8), (14.7, 41.8), (14.7, Z1_), (12.35, Z1_)], 1.0)
with obj('loadlines', col='none'): [line_on_floor('tape_yellow', [(x, 30.5), (x, 37.9)], .08, .003) for x in (12.65, 14.4)]
for z in (32.4, 36.4, 40.4, 44.2): put(relit('batten_x', 'load', 4000), 13.5, 5.595, z, 90, 1.2, room='load', col='none')
for z in (33.6, 38.6, 43.4): light('load', 'point', 13.5, 4.8, z, 'load', 3000, 4000, 9, shadow=z == 38.6)
cases([('case_long', 12.75, 31.8, 90, 2), ('case_long', 12.75, 33.3, 90, 2)], 'load'); put('hand_truck', 14.4, 0, 32.2, 90, room='load', col='box')
with obj('loadsigns', col='none', shadow=False): sign('stage_r', 14.694, 1.9, 38.6, (-1, 0, 0), .5); sign('order', 14.694, 1.7, 34.2, (-1, 0, 0), .45); sign('day', 14.694, 1.65, 33.4, (-1, 0, 0), .22); sign('shoes', 12.354, 2.3, 35.6, (1, 0, 0), .4)
for x, z, y, ry, p in ((13.9, 31.4, 0, 0, 'stand'), (14.4, 34.8, 0, -90, 'lean'), (12.75, 36.6, 0, 90, 'lean'), (13.2, 44.9, 1, 200, 'stand'), (14.4, 43.4, 1, -90, 'lean')): spot('stairs', x, y, z, ry, p)
# corridors
St.room = 'corridor'; Plan.sees['corridor'] = ['corridor_u']; Plan.sees['corridor_u'] = ['corridor']
for z in (32.2, 36.2): lamp('panel', 16.6, 2.695, z, 'corridor', 1100, 4000, 5, shadow=z < 34)
for z in (40.0, 44.2): lamp('panel', 17.05, 2.695, z, 'corridor', 900, 4000, 5)
with obj('corwall', col='none', shadow=False): sign('order', 14.956, 1.65, 31.6, (1, 0, 0), .5); sign('day', 14.956, 1.65, 32.3, (1, 0, 0), .22); sign('wifi', 14.956, 1.65, 32.65, (1, 0, 0), .22); sign('shoes', 14.956, 1.6, 33.4, (1, 0, 0), .36); sign('evac', 14.956, 1.65, 34.3, (1, 0, 0), .4); sign('cater', 17.894, 1.65, 31.55, (-1, 0, 0), .3); [sign('poster%d' % i, 17.894, 1.65, 34.4 + k * .7, (-1, 0, 0), .5) for k, i in enumerate((1, 3, 5))]; sign('stage_l', 16.9, 1.8, 45.694, (0, 0, -1), .4)
put('bench_wood', 15.15, 0, 33.4, -90, room='corridor', col='box'); [put('coil_big', 15.35, 0, 44.0 + i * .55, 0, .85, room='corridor', col='none') for i in range(3)]
for x, y, z, ry, p in ((15.2, 0, 32.95, 90, 'sit'), (15.2, 0, 33.85, 90, 'sit'), (17.7, 0, 35.6, -90, 'lean'), (17.68, UP_, 39.9, -90, 'lean'), (15.6, UP_, 32.6, 160, 'stand'), (15.4, UP_, 36.4, 90, 'lean')): spot('corridor', x, y, z, ry, p)
St.room = 'corridor_u'
for z in (32.2, 36.2, 40.2, 44.2): lamp('panel', 17.05, 5.595, z, 'corridor', 1100, 4000, 5)
with on('corridor_u', 'W', 34.4):                                                # the famous shelf: a towel each, with a number on it
    with obj('towelshelf', col='box'): [box('oak', 0, .35 + i * .42, -.20, 2.4, .03, .38, .004) for i in range(4)]; [box('oak', x, 0, -.20, .03, 1.64, .38, .004) for x in (-1.2, -.6, 0, .6, 1.2)]
    for i in range(8): x, y = -.9 + (i % 4) * .6, .38 + (1 - i // 4) * .84; put('towels', x, y, -.2, 0, (.95, .8, .9), col='none'); sign('n%d' % (i + 1), x, y - .018, -.392, (0, 0, -1), .10)
    sign('towel', 0, 1.95, -.004, (0, 0, -1), .55)
put('potted_plant_01', 15.4, UP_, 31.0, 0, .9, room='corridor_u'); print('corridors'); redraw()
# the canteen, the kitchen with a cook
St.room = 'resto'; view((18.5, 1.65, 36.4), (20.5, .9, 31), 16)
dining(19.95, 32.6, 90, 6, tw=2.4, seed=5); dining(20.2, 34.9, 0, 4, seed=8)
with on('resto', 'W', 35.2):
    with obj('coffeebar'): box('oak', .3, 0, -.28, 2.2, .92, .52, .006); box('steel', .3, .92, -.29, 2.3, .04, .60, .006)
    things([('espresso', -.3, -.28, 0), ('mugs', .25, -.28, 0), ('mugs', .55, -.28, 90), ('urn', .95, -.28, 0)], .96); [spot('bar', x, 0, -.92, 0, 'stand' if i % 2 else 'lean', 'coffee beer water snack', (x, 1.2, 0)) for i, x in enumerate((-.6, 0, .6, 1.2))]
zone('bar', 18.05, 19.1, -.1, 2.7, 33.6, 36.9, 'small')
things([('plates', 19.7, 36.98, 0), ('plates', 19.95, 36.98, 0), ('bowls', 20.9, 36.98, 0)], 1.012, room='resto')
[spot('resto', x, 0, 36.25, 0, 'stand', 'breakfast lunch dinner snack hang meeting') for x in (19.1, 19.7, 20.3, 20.9)]
sign('menu', 21.42, 1.7, 36.894, (0, 0, -1), .36); sign('wifi', 18.4, 1.65, 30.354, (0, 0, 1), .22)
for x, z in ((19.95, 32.0), (19.95, 33.2), (20.2, 34.9)): lamp('globe', x, 2.695, z, 'resto', 850, 2700, 5.5, drop=.75, shadow=z == 33.2)
St.room = 'kitchen'
with on('kitchen', 'E', 39.0): kitchen_line(3.6, True, True, 9)
with on('kitchen', 'S', 20.3): put('kit_table', 0, 0, -.37, 0); things([('chafe_chicken', -.4, -.38, 0), ('salad', .3, -.38, 0)], .91)
with obj('kwall', col='none'): sign('menu', 18.056, 1.6, 38.2, (1, 0, 0), .36); sign('order', 18.8, 1.6, 40.994, (0, 0, -1), .3)
zone('kitchen', 18.05, 21.65, -.1, 2.7, 37.05, 41.0, 'small'); lamp('panel', 19.7, 2.695, 39.0, 'kitchen', 2000, 4000, 5.5, shadow=True)
St.room = 'laundry'
with on('laundry', 'N', 19.95): [put('washer', -1.25 + i * .64, 0, 0, 0, col='box') for i in range(4)]; [put('washer', -1.25 + i * .64, .88, 0, 0, col='none') for i in (0, 1)]; put('towels', .05, .88, -.3, 0, col='none'); put('towels', .60, .88, -.3, 0, col='none'); put('wicker_basket_01', 1.35, 0, -.4, 20, 1.2, col='none')
with on('laundry', 'S', 20.2): put('foldtable', 0, 0, -.38, 0, (.9, 1, .85)); [put('towels', -.6 + i * .4, .75, -.38, 0, col='none') for i in range(4)]; sign('towel', 0, 1.7, -.004, (0, 0, -1), .5)
lamp('panel', 19.8, 2.695, 42.2, 'laundry', 1100, 4000, 4.5)
St.room = 'wc_back'
with on('wc_back', 'E', 44.55): [stall((i - .5) * .98, .98, 1.5, 'dark_grey', 2.1, 'wc_back', True, False, 0, 310 + i, i == 1) for i in range(2)]
with on('wc_back', 'N', 19.0): basins(0, 2, .68, place='wc_back')
lamp('panel', 19.2, 2.695, 44.6, 'wc_back', 1100, 4000, 4.5); print('ground floor'); redraw()
# upstairs: dressing rooms, showers, office
St.room = 'dressing'; view((18.6, UP_ + 1.65, 35), (20.8, UP_ + .9, 31), 16)
with on('dressing', 'N', 19.95): mirror_table(0, 3.0, 3)
with on('dressing', 'E', 32.3): sofa('sofa_03', 0, -.5, 0, 3, s=.84)
with on('dressing', 'S', 19.6): sofa('sofa_02', 0, -.44, 0, 2, s=.88)
put('coffee_table_round_01', 20.0, UP_, 32.2, 0, (.62, .8, .62), room='dressing')
with at(0, UP_, 0): coffee_mess(20.0, 32.2, .39, 21, 4, .22)
with on('dressing', 'W', 32.1): snack_table(0, 1.6, seed=91)
with on('dressing', 'W', 35.1): put('fridge_small', 0, 0, -.3, 0)
with on('dressing', 'E', 34.4): hooks(0, 6, 1.7, .2, [('towel_hung', 1), ('towel_hung_b', 3)], 'oak'); [sign('n%d' % (i + 1), -.5 + i * .2, 1.86, -.004, (0, 0, -1), .07) for i in range(6)]
for x, z, ry, o in ((18.95, 31.8, -90, 'snack water beer coffee'), (18.95, 32.5, -90, 'water beer snack coffee'), (19.3, 33.6, 150, 'warmup stretch call_home'), (20.4, 33.9, 250, '')): spot('dressing', x, UP_, z, ry, 'stand', o)
lamp('globe', 20.0, 5.595, 32.4, 'dressing', 1300, 2700, 5.5, drop=.6, shadow=True); lamp('globe', 19.6, 5.595, 34.4, 'dressing', 900, 2700, 5, drop=.45)
with obj('drw', col='none', shadow=False): sign('poster4', 18.056, UP_ + 1.65, 30.85, (1, 0, 0), .5)
St.room = 'dressing2'
with on('dressing2', 'E', 38.0): sofa('sofa_02', 0, -.44, 0, 2, 'dressing2', .88)
with on('dressing2', 'N', 19.6): mirror_table(0, 1.9, 1, 'dressing2', kind='plain', lum=550, place='dressing2')
with on('dressing2', 'S', 20.4): hooks(0, 8, 1.7, .2, [('shirt_grey', 1), ('towel_hung', 4)], 'oak'); put('bench_wood', 0, 0, -.2, 0)
with on('dressing2', 'E', 36.3): put('fridge_small', 0, 0, -.3, 0)
[spot('dressing2', x, UP_, z, r, 'stand') for x, z, r in ((19.0, 37.6, 0), (19.8, 38.2, 270), (20.6, 36.9, 200))]; lamp('globe', 19.8, 5.595, 37.4, 'dressing2', 1200, 2700, 5.5, drop=.5, shadow=True)
St.room = 'shower'
with on('shower', 'E', 41.27): [shower_set(-1.12 + i * 1.12, 1.08, .95, 'curtain', 'cloth_white') for i in range(3)]
with on('shower', 'S', 19.3): put('bench_wood', 0, 0, -.2, 0); hooks(0, 8, 1.65, .24, [('towel_hung', 0), ('towel_hung', 2), ('towel_hung', 3), ('towel_hung', 5), ('towel_hung', 6)], 'oak'); [sign('n%d' % (i + 1), -.84 + i * .24, 1.84, -.004, (0, 0, -1), .08) for i in range(8)]
with on('shower', 'N', 19.2): put('sink', 0, .86, 0, 0, (.9, 1, .85)); put('tap', 0, .86, -.06, 0, (.9, .9, .9), col='none', kind='tap', args=dict(sound='tap', seconds=6, what='tap'))
for z in (40.4, 42.2): lamp('panel', 19.4, 5.595, z, 'shower', 1000, 4000, 4.5)
St.room = 'office'
with on('office', 'N', 20.4): office_set(2.0, 4)
with on('office', 'S', 20.6): put('foldtable', 0, 0, -.38, 0, (.8, 1, .8)); things([('printer', -.35, -.38, 0), ('chargers', .3, -.3, 0)], .75); put('dining_chair_02', 0, 0, -.95, 175, col='none'); spot('office', 0, 0, -.93, 0, 'sit', 'laptop settle')
spot('office', 18.7, UP_, 44.6, 90, 'stand'); lamp('panel', 19.8, 5.595, 44.4, 'office', 1500, 4000, 5, shadow=True)
finish_site()
V_ = [((XC, 1.65, 23.4), (XC, 3.4, 42)), ((XC, 2.65, 43.0), (XC, 4.2, 18)), ((-6.6, 1.65, 34), (8, 3.6, 20)), ((-6.2, BL + 1.65, 17.6), (6, 2.6, 40)), ((-8.8, 1.65, 11.2), (5, 1.4, 15)), ((-8.8, BL + 1.65, 11.0), (8, BL + 1.1, 14.5)), ((6.0, 1.65, 11.2), (-8, 1.5, 14.6)), ((18.4, 1.65, 36.5), (21, 1.0, 31)), ((18.4, 1.65, 40.6), (21.4, 1.1, 37.6)), ((17.4, 1.65, 31.0), (16.2, 1.3, 42)), ((17.4, UP_ + 1.65, 38.8), (15.2, UP_ + 1.0, 33)), ((18.5, UP_ + 1.65, 35.1), (21, UP_ + .9, 31)), ((18.5, UP_ + 1.65, 42.6), (21.2, UP_ + 1.1, 40.4)), ((8.5, 1.7, -6), (-1, 5.0, 10)), ((24, 1.7, 21), (15, 3.0, 31)), ((13.7, 1.65, 30.9), (13.3, 2.2, 44)), ((7.4, 1.65, 11.0), (11, 1.2, 14.8))]
shots('solothurn', V_)
looks(*[(s, m, *V_[i]) for s, m, i in (('work', 690, 0), ('doors', 1160, 0), ('show', 1290, 1), ('doors', 1160, 2), ('doors', 1160, 3), ('doors', 1160, 4), ('doors', 1160, 5), ('work', 690, 6), ('work', 690, 7), ('work', 690, 8), ('work', 690, 9), ('work', 690, 10), ('doors', 1160, 11), ('work', 690, 12), ('work', 690, 13), ('doors', 1200, 13), ('work', 690, 14), ('doors', 1200, 14), ('work', 690, 15))])
