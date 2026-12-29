"""Instant-Fogas komplexum, Budapest: four old tenements knocked into one. A vaulted passage from the street, then a courtyard thirteen metres high under a glass roof: iron galleries, peeling plaster in five colours, a rabbit made of car parts, forty lamps of which no two match, baths to sit in, barbers' chairs, plants. The hall is at the back, five steps down, under brick caps between steel beams. The dressing rooms are two old flats on the first floor, with their stoves. The arrows are wrong."""
view((4.5, 1.65, 10), (4.5, 5, 24), 18); CX0, CX1, CZ0, CZ1, CH = -2.95, 11.95, 9.05, 23.95, 12.6; X0, X1, Z1_, XC, F = -2.6, 11.6, 43.6, 4.5, -1.0; HY, G1, G2, G3 = 5.9, 4.0, 7.3, 10.3
PT, PR, PO, PP, WG_, WR = 'peeling_teal', 'peeling_rose', 'peeling_ochre', 'peeling', 'wallpaper_green', 'wallpaper_rose'
mats(dict(brick_raw2=_t('red_bricks_04', 1.8, (1.0, .72, .62), (0, .35)), peel_blue=_t('peeling_painted_wall', 2.6, (.55, 1.10, 1.65), (0, .4)), peel_grey=_t('peeling_painted_wall', 2.6, (.78, 1.12, 1.10), (0, .35)), old_yellow=_t('painted_plaster_wall', 3, (.86, .66, .36), (0, .35)), old_grey=_t('painted_plaster_wall', 3, (.46, .44, .41), (0, .35)), old_rose=_t('painted_plaster_wall', 3, (.62, .40, .33), (0, .35)), enamel=_c((.93, .93, .90), (.55, .85)), stage_red=_t('velvet', .6, (.50, .06, .10), (0, .3), double=True)))
with part('tub'):                                                                # a bath with its front cut away and cushions in it
    rbox('enamel', 0, .14, .0 - .36, 1.72, .30, .72, .10, 4); rbox('enamel', 0, .30, -.06, 1.72, .52, .14, .06, 4); [rbox('enamel', s * .80, .30, -.38, .14, .46, .70, .06, 4) for s in (-1, 1)]; [ball_('brass', sx * .62, .07, -.36 + sz * .24, .07, .075, .07, 14, 8) for sx in (-1, 1) for sz in (-1, 1)]
    [rbox('fabric_red' if i % 2 else 'velvet_green' if 'velvet_green' in MATS else 'fabric_blue', -.50 + i * .50, .43, -.40, .50, .14, .58, .05, 3, .02) for i in range(3)]; [rbox('fabric_blue', -.42 + i * .84, .56, -.18, .56, .30, .14, .05, 3, .02) for i in range(2)]; tube('chrome', [(.72, .78, -.05), (.72, .96, -.05), (.72, .98, -.16), (.72, .92, -.20)], .016, 8, .03); [cyl('chrome', .64 + i * .16, .80, -.05, .028, .05, 12, .004) for i in range(2)]
with part('gymhorse'):
    rbox('leather_red', 0, .92, 0, 1.55, .36, .38, .13, 5); [tube('oak', [(sx * .55, .98, sz * .10), (sx * .70, 0, sz * .30)], .035, 10) for sx in (-1, 1) for sz in (-1, 1)]; [tube('oak', [(sx * .64, .4, -.22), (sx * .64, .4, .22)], .018, 8) for sx in (-1, 1)]; box('oak', 0, 1.275, 0, 1.2, .03, .34, .01)
with part('rabbit'):                                                             # exhausts, hubcaps, a bonnet, two springs; it hangs in the court
    ball_('p_red', 0, 0, 0, .62, .55, .95, 26, 16); ball_('galva', 0, .62, -.92, .40, .38, .44, 24, 14); [tube('galva', [(s * .16, .92, -.86), (s * .24, 1.45, -.70), (s * .20, 2.05, -.40), (s * .10, 2.25, -.22)], .085, 14, .25) for s in (-1, 1)]; [tube('p_red', [(s * .17, 1.0, -.90), (s * .24, 1.45, -.76), (s * .20, 1.95, -.50)], .045, 10, .2) for s in (-1, 1)]
    [lathe('chrome', [(0, .05), (.05, .05), (.09, .03), (.10, 0)], s * .17, .70, -1.27, 20, 'z') for s in (-1, 1)]; [cyl('L.foyer.2300', s * .17, .70, -1.335, .045, .02, 16, .004, 'z') for s in (-1, 1)]; box('chrome', 0, .43, -1.30, .34, .03, .05, .01); [box('enamel', s * .05, .32, -1.31, .08, .11, .02, .004) for s in (-1, 1)]; [tube('blk_metal', [(s * .1, .55, -1.32), (s * .62, .62 + k * .08, -1.40)], .006, 5) for s in (-1, 1) for k in (-1, 0, 1)]
    [lathe('chrome', [(0, .06), (.10, .055), (.16, .03), (.22, .035), (.24, 0)], s * .58, .02, -.1 + z, 24, 'x' if s > 0 else '-x') if False else ball_('chrome', s * .56, .02, -.1 + z, .06, .22, .22, 20, 10) for s in (-1, 1) for z in (0, .55)]
    [tube('galva', [(s * .42, -.25, -.45), (s * .62, -.72, -.85), (s * .60, -.80, -1.20)], .075, 12, .2) for s in (-1, 1)]; [tube('galva', [(s * .48, -.20, .45), (s * .80, -.65, .10), (s * .74, -1.05, .60), (s * .74, -1.08, .95)], .095, 12, .2) for s in (-1, 1)]; ball_('enamel', 0, .12, 1.02, .20, .20, .20, 16, 10); box('blk_metal', 0, -.56, 0, .5, .05, 1.0, .02); [tube('steel', [(0, .5, z), (0, 4.6, z * .3)], .008, 6) for z in (-.5, .6)]
def tw(ax, c, s, u, y, w, h, lit=0, mat='white_paint', shut=False):
    """An old casement on a courtyard wall. s: which way the wall looks."""
    with at(*((c, y, u) if ax == 'x' else (u, y, c)), {('x', 1): -90, ('x', -1): 90, ('z', 1): 180, ('z', -1): 0}[(ax, s)]):
        box('stucco', 0, -.10, -.05, w + .34, .10, .14, .01); box('stucco', 0, h, -.03, w + .30, .16, .09, .01); [box('stucco', k * (w / 2 + .08), 0, -.02, .15, h, .05, .004) for k in (-1, 1)]
        if shut: [box('p_green', k * w / 4, .02, -.045, w / 2 - .02, h - .04, .03, .004) for k in (-1, 1)]; [box('p_green', k * w / 4, .1 + i * .11, -.063, w / 2 - .12, .05, .012, .002) for k in (-1, 1) for i in range(int((h - .2) / .11))]; return
        quad('L.windows.%d' % lit if lit else 'glass_blk', (-w / 2, 0, -.006), (w / 2, 0, -.006), (w / 2, h, -.006), (-w / 2, h, -.006), (0, 0, -1)); [box(mat, x, 0, -.03, .055, h, .05, .004) for x in (-w / 2, 0, w / 2)]; [box(mat, 0, yy, -.03, w, .05, .045, .004) for yy in (0, h * .68, h - .05)]
# ---- plan
room('passage', 2.6, 6.4, .5, 8.6, 0, 4.1, dict(W=PO, E=PO, S=PO, N=PO), 'mosaic', 'stucco', None, ('old_grey', 1.3), .4, '', 'corridor', ev=.15)
room('foyer', CX0, CX1, CZ0, CZ1, 0, CH, dict(W=PT, E=PR, S=PO, N=PP), 'mosaic', None, None, None, .42, '', 'hall', ev=.1)
room('wc_public', -8.4, -3.45, 9.4, 13.4, 0, 3.1, dict(W='tile_green', E='tile_white', S='tile_white', N='tile_white'), 'tile_red', 'ceil_white', None, None, .5, 'wc_public', 'small', .3, 'p_green')
room('shop', -8.0, -3.45, 15.0, 19.4, 0, 3.2, dict(W=WR, E=PT, S=WR, N=WR), 'parquet_dark', 'stucco', 'wood_dark', None, .4, '', 'small', ev=.1)
room('hall', X0, X1, 24.4, Z1_, F, HY, dict(W='peel_grey', E='peel_grey', S=PP, N='blk_brick'), 'conc_polish', None, None, None, .24, '', 'hall', ev=.05, top=True)
room('stairwell', 12.45, 20.6, 14.0, 20.3, 0, 7.3, dict(W=PO, E=PO, S=PO, N=PO), 'mosaic', 'stucco', None, ('peeling_teal', 1.4), .45, 'corridor', 'corridor', ev=.15)
room('load', 12.45, 15.0, 20.6, Z1_, 0, 3.55, dict(W='old_grey', E='old_grey', S='old_grey', N='old_grey'), 'tile_red', 'stucco', None, ('p_ox', 1.3), .42, 'stairs', 'corridor', ev=.15)
room('kitchen', 15.25, 20.6, 20.6, 24.2, 0, 3.3, dict(W='tile_white', E='tile_white', S='tile_white', N='tile_white'), 'tile_floor', 'ceil_white', None, None, .6, 'kitchen', 'small', ev=.2)
room('resto', 15.25, 20.6, 24.45, 32.8, 0, 3.4, dict(W='peel_blue', E='brick_cellar', S=PO, N='peel_blue'), 'parquet_dark', 'stucco', None, None, .42, 'resto', 'small', ev=.2)
room('wc_back', 15.25, 18.6, 33.05, 35.4, 0, 2.9, 'tile_green', 'tile_red', 'ceil_white', None, None, .5, 'wc_back', 'small', .8)
room('corridor', 12.45, 14.2, 20.6, 38.4, G1, 7.2, dict(W=PT, E=PT, S=PT, N=PR), 'planks', 'stucco', 'wood_dark', None, .42, 'corridor', 'corridor', ev=.15, name='corridor_u')
room('dressing', 14.45, 20.6, 20.6, 27.2, G1, 7.3, dict(W=WG_, E=WG_, S=WG_, N=WG_), 'parquet', 'stucco', 'wood_dark', None, .45, 'dressing', 'small', .4, ev=.15)
room('dressing2', 14.45, 20.6, 27.45, 32.0, G1, 7.3, dict(W=WR, E=WR, S=WR, N=WR), 'parquet', 'stucco', 'wood_dark', None, .45, 'dressing2', 'small', .3, ev=.15)
room('shower', 14.45, 20.6, 32.25, 34.9, G1, 7.0, dict(W='tile_white', E='tile_white', S='tile_white', N='tile_green'), 'tile_floor', 'ceil_white', None, None, .58, 'shower', 'small', .8)
room('office', 14.45, 20.6, 35.15, 38.4, G1, 7.2, dict(W=PO, E=PO, S=PO, N=PO), 'parquet_dark', 'stucco', 'wood_dark', None, .45, 'office', 'small', .3, ev=.15)
FA, FB, FC, RE = 'old_grey', 'old_yellow', 'old_rose', 'old_grey'
outer(FA, 'z', 0, -12, -3, -.15, 14, -1, 'front_a'); outer(FB, 'z', 0, -3, 12, -.15, 14, -1, 'front_b'); outer(FC, 'z', 0, 12, 21, -.15, 14, -1, 'front_c')
outer(RE, 'x', -12, 0, 40, -.15, 14, -1, 'side'); outer(RE, 'z', 40, -12, -3, -.15, 14, 1, 'side'); outer(RE, 'x', 21, 0, 44, -.15, 14, 1, 'side'); outer(RE, 'z', 44, 12, 21, -.15, 14, 1, 'side'); outer(RE, 'z', 44, -3, 12, -.15, 9, 1, 'side'); outer(RE, 'x', -3, 40, 44, -.15, 9, -1, 'side')
outer(FB, 'z', 9, -3, 12, 13.0, 14, 1, 'inner'); outer(RE, 'x', -3, 9, 40, 13.0, 14, 1, 'inner'); outer(RE, 'x', 12, 9, 44, 13.0, 14, -1, 'inner'); outer(RE, 'x', -3, 24, 40, 8.8, 13.0, 1, 'inner'); outer(RE, 'x', 12, 24, 44, 8.8, 13.0, -1, 'inner')
def tag(item, side=1, w_=.28): return lambda s, w, h: sign(item, s * w / 2, 1.6, .023 * side, (0, 0, side), w_)
door('public', 'z', .25, 4.0, 2.6, 3.1, 0, 'timber_dark', double=True, into=1, maker=pleaf, back='timber_dark', en='The passage', fr='Le passage', trim='stone_base', room='outside', start=1)
hole('z', 8.82, 4.5, 3.2, 0, 3.5, 'hole', PO, arch=.6, step='mosaic')
door('hall', 'z', 24.18, -.4, 2.2, 2.6, 0, 'p_red', double=True, into=-1, style='port', maker=pleaf, back='p_red', en='The hall', fr='La grande salle', trim='wood_dark', start=1, room='foyer')
door('wc', 'x', -3.2, 11.4, .95, 2.1, 0, 'p_green', into=-1, hinge=0, en='Toilets', fr='Toilettes', trim='wood_dark', room='foyer', maker=pleaf, extra=lambda s, w, h: sign('wc', s * w / 2, 1.62, -.023, (0, 0, -1), .42)); hole('x', -3.2, 17.2, 3.0, 0, 2.9, 'hole', PT, arch=.5, step='mosaic')
door('backstage', 'x', 12.2, 18.6, 1.1, 2.3, 0, 'p_green', into=1, hinge=0, maker=pleaf, back='p_green', en='Stairs', fr='Escalier', trim='wood_dark', room='foyer', extra=lambda s, w, h: sign('private', s * w / 2, 1.62, -.02, (0, 0, -1), .3))
door('load', 'x', 12.2, 22.3, 2.2, 2.7, 0, 'iron', double=True, into=1, style='fire', back='iron', en='The long corridor', fr='Le long couloir', trim='iron', room='foyer', start=1)
door('stage', 'x', 12.03, 40.6, 2.0, 2.6, 0, 'p_ox', double=True, into=1, style='fire', back='iron', en='Stage', fr='Scène', trim='iron', room='load', start=1)
door('inner', 'z', 20.45, 13.7, 1.1, 2.2, 0, 'p_green', into=-1, hinge=1, style='port', en='The corridor', fr='Le couloir', trim='wood_dark', room='stairwell', start=1); door('upper', 'z', 20.45, 13.3, 1.0, 2.2, G1, 'p_green', into=1, hinge=0, maker=pleaf, en='The flats', fr='Les appartements', trim='wood_dark', room='stairwell', start=1)
door('galeria', 'x', 12.2, 15.2, 1.0, 2.2, G1, 'white_paint', into=1, hinge=1, maker=pleaf, en='The gallery', fr='La galerie', trim='wood_dark', room='foyer', start=1)
hole('x', 15.13, 27.0, 1.5, 0, 2.4, 'hole', 'wood_dark', step='parquet_dark'); door('kitchen', 'z', 24.33, 19.7, .9, 2.05, 0, 'white_paint', into=-1, hinge=1, room='resto', trim='wood_dark', en='Kitchen', fr='Cuisine', start=1, extra=tag('kitchen', 1)); hole('z', 24.33, 17.0, 2.0, 1.0, 2.1, 'hole', 'wood_dark', step='oak')
door('wc_back', 'x', 15.13, 34.2, .84, 2.05, 0, 'white_paint', into=1, hinge=0, lock='wc_back', room='load', trim='wood_dark', extra=lambda s, w, h: paper('p_both', s * w / 2, 1.6, -.023, (0, 0, -1), .15, 0))
for n_, z_, it_, m_ in (('dressing', 24.4, 'dress1', 'p_ox'), ('dressing2', 30.6, 'dress2', 'p_ox'), ('shower', 33.6, 'shower', 'white_paint'), ('office', 36.8, 'office', 'p_ox')): door(n_, 'x', 14.33, z_, .92, 2.2, G1, m_, into=1, hinge=0, maker=pleaf, lock=n_ if n_ != 'office' else None, start=1 if n_ == 'office' else 0, room='corridor_u', trim='wood_dark', en='Production' if n_ == 'office' else None, fr='Production' if n_ == 'office' else None, extra=(lambda it, k: lambda s, w, h: (sign(it, s * w / 2, 1.62, -.023, (0, 0, -1), .28), stick_wall((0, -.0235), (s * w, -.0235), .3, 1.4, 14, -s, seed=k, clump=3)))(it_, int(z_ * 3)))
# ---- windows: three street fronts, the back of the flats
for a, b, m_, xs in ((-12, -3, 'white_paint', (-10.4, -7.5, -4.6)), (-3, 12, 'timber_dark', (-1.4, 1.5, 7.4, 10.4)), (12, 21, 'white_paint', (13.6, 16.5, 19.4))):
    for i, x in enumerate(xs): window('z', .25, x, 1.7, .6, 3.1, 'timber_dark', 2, 1, 'glass_dirty', .3, sill='stone_base', fake=True, bar=.06)
for y0, y1, lit in ((5.0, 7.0, .6), (8.3, 10.2, .3), (11.4, 12.9, .5)):
    for i, x in enumerate((-10.4, -7.5, -4.6, -1.4, 1.5, 4.5, 7.4, 10.4, 13.6, 16.5, 19.4)): window('z', .25, x, 1.25 if x != 4.5 else 1.9, y0, y1, 'white_paint', 2 if x != 4.5 else 3, 2, 'glass_dirty', [0, lit, 0, 0, lit, .8, 0, lit, 0, lit, 0][(i + int(y0)) % 11], sill='stucco', fake=True)
for z, r_ in ((22.4, 'tile_white'), (26.6, 'brick_cellar'), (30.6, 'brick_cellar')): window('x', 20.8, z, 1.3, 1.1, 2.6, 'white_paint', 2, 2, 'glass_dirty', .8, sill='stucco', reveal=r_)
for z, r_ in ((22.2, WG_), (25.4, WG_), (29.7, WR), (36.8, PO)): window('x', 20.8, z, 1.3, G1 + .8, G1 + 2.8, 'white_paint', 2, 2, 'glass_dirty', .8, sill='stucco', reveal=r_)
window('x', 20.8, 33.6, .9, G1 + 1.4, G1 + 2.5, 'white_paint', 1, 2, 'glass_frost', .7, sill='stucco', reveal='tile_white'); window('x', 20.8, 17.2, 1.3, 4.9, 6.8, 'white_paint', 2, 3, 'glass_dirty', .8, sill='stucco', reveal=PO); window('x', 20.8, 17.2, 1.3, 1.1, 2.8, 'white_paint', 2, 2, 'glass_dirty', .8, sill='stucco', reveal=PO)
raise_walls(); trims(); windows(); print('walls'); redraw()
# ================================================================ roofs and street fronts
pitched_roof((-12, -3, 0, 40), 14.0, 17.2, 'tiles_red', .3, 'z', RE); pitched_roof((12, 21, 0, 44), 14.0, 17.2, 'tiles_red', .3, 'z', RE); pitched_roof((-3, 12, 0, 9), 14.0, 17.0, 'tiles_red', .3, 'x', FB); flat_roof((-3, 12, 24, 44), 8.7, RE, 'slate', .2, .3); St.room = 'outside'
with obj('front_dress', room='outside', col='none'):
    for a, b, m, t in ((-12, -3, FA, 'stucco'), (-3, 12, FB, 'stone_base'), (12, 21, FC, 'stucco')):
        c, w = (a + b) / 2, b - a; box('stone_base', c, -.12, -.06, w - .04, .75, .14, .01); box(t, c, 4.05, -.10, w - .02, .26, .24, .012); box(t, c, 13.35, -.16, w - .02, .22, .34, .012); box(t, c, 13.62, -.30, w + .02, .26, .60, .02); [box(t, x, 13.30, -.30, .16, .34, .42, .01) for x in np.arange(a + .4, b - .1, .72)]
        for x in (a + .28, b - .28): [box(m, x, .7 + i * .66, -.05, .5, .60, .10, .012) for i in range(5)]; box(m, x, 4.35, -.04, .44, 8.9, .09, .006)
    for y0, h in ((5.0, 2.0), (8.3, 1.9)):
        for i, x in enumerate((-10.4, -7.5, -4.6, -1.4, 1.5, 7.4, 10.4, 13.6, 16.5, 19.4)): box('stucco', x, y0 + h + .12, -.09, 1.75, .12, .20, .008); [box('stucco', x + s * .82, y0 - .1, -.05, .16, h + .2, .09, .006) for s in (-1, 1)]; (St.geo.add('stucco', [(x - .85, y0 + h + .24, -.12), (x + .85, y0 + h + .24, -.12), (x, y0 + h + .66, -.12)], [(0, 0, -1)] * 3, [(0, 0), (1.7, 0), (.85, .42)], [[0, 1, 2]]) if i % 2 == 0 and y0 < 6 else None)
    # the balcony with the iron belly, over the gate, held by two tired men who have lost their faces
    box('stone_base', 4.5, 4.72, -.62, 3.4, .16, 1.1, .02); [box('stone_base', 4.5 + s * 1.35, 3.5, -.28, .42, 1.2, .5, .06) for s in (-1, 1)]; [ball_('stone_base', 4.5 + s * 1.35, 3.95, -.55, .17, .21, .17, 14, 9) for s in (-1, 1)]; [tube('blk_metal', [(4.5 - 1.6 + i * .16, 4.88, -1.10), (4.5 - 1.6 + i * .16, 5.2, -1.24), (4.5 - 1.6 + i * .16, 5.55, -1.12), (4.5 - 1.6 + i * .16, 5.85, -1.12)], .009, 5, .1) for i in range(21)]; box('blk_metal', 4.5, 5.84, -1.12, 3.4, .04, .05, .004); [box('blk_metal', 4.5 + s * 1.68, 5.84, -.6, .05, .04, 1.05, .004) for s in (-1, 1)]
    [box('stone_base', 4.0 + s * 1.62, 0, -.10, .42, 3.5, .26, .02) for s in (-1, 1)]; box('stone_base', 4.0, 3.32, -.12, 3.6, .32, .30, .02); [tube('zinc', [(x, 13.6, -.12), (x, 0, -.12)], .055, 12) for x in (-3.0, 12.0)]
with obj('name', room='sign', col='none'):
    with at(4.0, 3.0, -.42): letters('INSTANT', 'bungee', .46, 'L.neon.1', .07, 'blk_metal')
    with at(4.0, 2.55, -.42) if False else at(8.9, 3.42, -.14): letters('FOGAS', 'pacifico', .55, 'L.neon.4', .05, 'blk_metal')
sign('bells', 1.75, 1.5, -.004 - .16, (0, 0, -1), .001) if False else sign('bells', 6.05, 1.55, -.012, (0, 0, -1), .24); light('neon', 'point', 4.0, 3.1, -1.3, 'sign', 700, 2700, 6, room='sign', colour=(1, .3, .6)); light('neon', 'point', 8.9, 3.4, -1.1, 'sign', 420, 2700, 5, room='sign', colour=(1, .65, .2)); light('gate', 'spot', 4.0, 2.9, -.3, 'court', 1500, 2700, 6, (0, -1, -.2), angle=120, inner=50, room='court')
print('street'); redraw()
# ================================================================ the passage
view((4.2, 1.65, 1.2), (4.5, 2.2, 14), 17); St.room = 'passage'
with obj('passvault', col='none'): [box('stucco', 4.5, 3.80, z, 3.8, .30, .42, .06) for z in (1.6, 4.4, 7.2)]; [box('stucco', x, 0, z, .18, 3.9, .42, .03) for x in (2.68, 6.32) for z in (1.6, 4.4, 7.2)]
with on('passage', 'E', 2.95): box_set('box', 1.5, z=-1.0)
sign('box', 6.395, 2.5, 2.95, (-1, 0, 0), .85); zone('box', 4.4, 6.4, -.1, 3, 1.9, 4.1, 'small')
with obj('passwall', col='none', shadow=False): sign('ar0', 2.606, 2.4, 6.0, (1, 0, 0), 1.7); sign('ar1', 6.394, 2.5, 5.9, (-1, 0, 0), 1.6); [sign('poster%d' % i, 2.606, 1.35 + (k % 2) * .06, 2.4 + k * .56, (1, 0, 0), .5, r) for k, (i, r) in enumerate(((0, 2), (3, -1), (1, 1)))]; sign('evac', 6.394, 1.55, 5.0, (-1, 0, 0), .38); stick_wall((6.392, 7.4), (6.392, 8.5), .5, 2.1, 30, 1, seed=81, scr=6, clump=4)
for z, k in ((3.0, 'shade'), (5.8, 'globe')): lamp(k, 4.5, 4.09, z, 'foyer', 1100, 2500, 6, drop=.8, shadow=z < 4)
put('exit', 4.0, 3.35, .56, 180, room='passage', col='none'); guards(4.0, 0, -1, 3.2)
# ================================================================ the courtyard
view((4.5, 1.65, 10), (4.5, 5, 24), 18); St.room = 'foyer'
def gallery(y, solid):
    w = 1.3; a0, a1, b0, b1 = CX0, CX1, CZ0, CZ1
    with obj('gallery', layer='Ground', col='mesh' if solid else 'none'):
        for p in ((a0, a0 + w, b0, b1), (a1 - w, a1, b0, b1), (a0 + w, a1 - w, b0, b0 + w), (a0 + w, a1 - w, b1 - w, b1)): plate('stone_base', [(p[0], p[2]), (p[1], p[2]), (p[1], p[3]), (p[0], p[3])], y); plate('stucco', [(p[0], p[2]), (p[1], p[2]), (p[1], p[3]), (p[0], p[3])], y - .16, False)
        for p, q, n in (((a0 + w, b0 + w), (a0 + w, b1 - w), (1, 0, 0)), ((a1 - w, b0 + w), (a1 - w, b1 - w), (-1, 0, 0)), ((a0 + w, b0 + w), (a1 - w, b0 + w), (0, 0, 1)), ((a0 + w, b1 - w), (a1 - w, b1 - w), (0, 0, -1))): quad('blk_metal', (p[0], y - .16, p[1]), (q[0], y - .16, q[1]), (q[0], y, q[1]), (p[0], y, p[1]), n)
    with obj('galleryrail', col='mesh' if solid else 'none'): railing('blk_metal', [(a0 + w - .04, b0 + w - .04), (a1 - w + .04, b0 + w - .04), (a1 - w + .04, b1 - w + .04), (a0 + w - .04, b1 - w + .04), (a0 + w - .04, b0 + w - .04)], y, 1.02, 'bars', 1.8, .018, .13)
    with obj('consoles', col='none'):
        for z in np.arange(b0 + 1.0, b1, 2.15): [(beam('blk_metal', (x, y - .85, z), (x + s * (w - .1), y - .2, z), .05, .07), box('blk_metal', x + s * w / 2, y - .22, z, w, .06, .06, .004)) for s, x in ((1, a0), (-1, a1))]
        for x in np.arange(a0 + 2.2, a1 - 1.5, 2.15): [(beam('blk_metal', (x, y - .85, z), (x, y - .2, z + s * (w - .1)), .05, .07), box('blk_metal', x, y - .22, z + s * w / 2, .06, .06, w, .004)) for s, z in ((1, b0), (-1, b1))]
gallery(G1, True); gallery(G2, False); gallery(G3, False)
with obj('tenement', col='none'):
    q = random.Random(7)
    for y in (G1, G2, G3):
        for ax, c, s, us in (('x', CX0, 1, (10.6, 13.4, 16.4, 19.4, 22.4)), ('x', CX1, -1, (10.6, 13.0, 17.4, 19.8, 22.4)), ('z', CZ0, 1, (-1.0, 2.0, 4.5, 7.0, 10.0)), ('z', CZ1, -1, (-1.0, 2.0, 4.5, 7.0, 10.0))):
            if ax == 'z' and s < 0 and y > 8: continue
            for u in us: h = 1.75 if y < G3 else 1.5; k = q.random(); tw(ax, c, s, u, y + (.06 if q.random() < .3 else .55), 1.05, h + (.35 if False else 0), 0 if k < .45 else q.choice([2400, 2700, 3000]), q.choice(['white_paint', 'p_green', 'wood_dark']), k > .86)
    for u in (13.6, 21.6): tw('x', CX0, 1, u, .8, 1.3, 1.9, 2500 if u > 20 else 0, 'p_green')
    tw('z', CZ0, 1, -.9, .8, 1.3, 1.9, 0, 'p_green', True); tw('z', CZ0, 1, 9.6, .8, 1.3, 1.9, 2700, 'wood_dark'); tw('x', CX1, -1, 11.4, .8, 1.3, 1.9, 2500, 'wood_dark')
    for y in (G1 - .5, G2 - .42): [box('stucco', x, y + .30, 16.5, .10, .10, 14.9, .01) for x in (CX0 + .05, CX1 - .05)]
# the glass roof and the glazed end
RX, RY = 4.5, 13.7
with obj('glassroof', room='foyer', layer='Ground', col='none', shadow=False):
    for a, s in ((CX0, 1), (CX1, -1)): n = (s * (RY - CH), -abs(a - RX), 0); quad('L.sky.50', (a, CH, CZ0), (RX, RY, CZ0), (RX, RY, CZ1), (a, CH, CZ1), n)
    for z, s in ((CZ0, 1), (CZ1, -1)): St.geo.add('L.sky.40', [(CX0, CH, z), (CX1, CH, z), (RX, RY, z)], [(0, 0, s)] * 3, [(0, 0), (14.9, 0), (7.4, 1.1)], [[0, 1, 2]])
    quad('L.sky.40', (CX0, 9.1, CZ1 - .012), (CX1, 9.1, CZ1 - .012), (CX1, CH, CZ1 - .012), (CX0, CH, CZ1 - .012), (0, 0, -1))
for a, s in ((CX0, 1), (CX1, -1)): Plan.panes.append(dict(p=[(a + RX) / 2, 13.0, 16.5], d=[s * .15, -.98, 0], size=[14.9, 7.5], share=.5, room='foyer', area=112))
with obj('roofsteel', room='foyer', col='none'):
    for z in np.linspace(CZ0 + .1, CZ1 - .1, 9): [beam('p_green', (a, CH - .05, z), (RX, RY - .06, z), .06, .14) for a in (CX0, CX1)]; tube('blk_metal', [(CX0, CH - .1, z), (CX1, CH - .1, z)], .012, 6)
    for t in (.25, .5, .75): [beam('p_green', (a + (RX - a) * t, CH + (RY - CH) * t - .05, CZ0), (a + (RX - a) * t, CH + (RY - CH) * t - .05, CZ1), .04, .06) for a in (CX0, CX1)]
    box('p_green', RX, RY - .16, 16.5, .12, .14, 14.9, .01); [box('p_green', x, 9.1, CZ1 - .05, .06, CH - 9.1, .08, .004) for x in np.linspace(CX0, CX1, 10)]; [box('p_green', RX, y, CZ1 - .05, 14.9, .06, .08, .004) for y in (9.1, 10.3, 11.5, CH - .05)]
with obj('glassout', room='outside', layer='Ground', col='none'): [quad('glass_dirty', (a, CH + .32, 8.9), (RX, RY + .32, 8.9), (RX, RY + .32, 24.1), (a, CH + .32, 24.1), (-s * (RY - CH), abs(a - RX), 0)) for a, s in ((CX0 - .05, 1), (CX1 + .05, -1))]; box('zinc', RX, RY + .28, 16.5, .3, .08, 15.3, .02)
put('rabbit', 4.5, 8.0, 17.4, 24, 1.35, room='foyer', col='none')
# the bar under the gallery
with on('foyer', 'W', 21.0) if False else on('foyer', 'S', 9.0): None
with on('foyer', 'E', 12.2): bar_set(5.4, 'timber_dark', 'oak', panel='boards', back='crates', backmat='wood_dark', pend='shade', pendy=1.9, drop=.95, taps=4, workers=3, n=8, k=2400, seed=63, foot='brass', h=1.1, lum=900, circ='hallbar')
sign('drinks', CX1 - .006, 1.95, 15.35, (-1, 0, 0), .5); zone('hallbar', 8.6, CX1, -.1, 3.7, 9.05, 15.4, 'hall')
q = random.Random(21); LAMPS = [('shade', 2400), ('globe', 2500), ('pendant', 2300), ('shade', 2700), ('globe', 2200), ('bulb', 2300)]
for i in range(38):
    x, z, y = q.uniform(CX0 + 1.9, CX1 - 1.9), q.uniform(CZ0 + 1.9, CZ1 - 1.9), q.uniform(3.3, 9.4); k, c = LAMPS[i % 6]
    if abs(x - 4.5) < 1.4 and abs(z - 17.4) < 2.4 and y > 6.2: continue
    s = q.uniform(.7, 1.5); put(relit(k + '_x', 'foyer', c), x, y, z, q.uniform(0, 360), s, room='foyer', col='none'); tube('rubber', [(x, y, z), (x + .02, (y + CH) / 2, z + .02), (x, CH + .5, z)], .005, 4, .1, False)
for x, y, z, ck in ((1.2, 6.6, 12.6, 2.0), (8.2, 7.4, 21.0, 1.7), (1.4, 5.6, 21.4, 1.5)): put('Chandelier_03', x, y, z, 30 * x, ck, room='foyer', col='none'); hang('brass', x, z, y + .9 * ck, CH + .4); [put(relit('bulb_x', 'foyer', 2300), x + .30 * ck * math.cos(a), y + .95 * ck * .62 + .3, z + .30 * ck * math.sin(a), 0, .7, room='foyer', col='none') for a in np.linspace(0, 6.283, 7)[:-1]]
for x, y, z, lm, sh in ((1.4, 4.6, 12.8, 2600, 1), (7.6, 4.4, 20.4, 2600, 1), (1.6, 4.4, 20.6, 1900, 0), (8.0, 5.4, 13.0, 1900, 0), (4.5, 8.8, 14.6, 2600, 0), (4.5, 9.4, 20.4, 2200, 0)): light('courtlamp', 'point', x, y, z, 'foyer', lm, 2350, 11, shadow=bool(sh))
for x, z in ((-2.0, 13.0), (-2.0, 19.8), (11.0, 18.4), (4.5, 9.9), (4.0, 23.2)): put(relit('bulkhead_x', 'foyer', 2400), x, G1 - .165, z, 0, 1, room='foyer', col='none', rx=-90); light('under', 'point', x, G1 - .6, z, 'foyer', 520, 2400, 5)
# baths, barbers' chairs, a gym horse to lean on
for x, z, ry in ((.2, 13.2, 60), (1.6, 16.0, 150)): put('tub', x, 0, z, ry, room='foyer')
for x, z, ry in ((7.2, 17.8, -30), (8.5, 19.2, -100), (6.4, 20.6, 200)): put('BarberShopChair_01', x, 0, z, ry, .9, room='foyer')
put('gymhorse', 3.4, 0, 21.4, 12, room='foyer'); put('gymhorse', 6.0, 0, 12.6, 80, room='foyer'); put('barrel_table', 1.5, 0, 14.5, 0, (.8, .62, .8), room='foyer'); put('small_wooden_table_01', 7.5, 0, 19.3, 20, room='foyer')
things([('beer', 3.1, 21.4, 0, 1.31), ('beer2', 3.7, 21.45, 40, 1.31), ('pint', 6.0, 12.3, 0, 1.31), ('pint', 6.05, 12.9, 70, 1.31), ('pint', 1.5, 14.45, 0, .575), ('mug', 1.62, 14.6, 40, .575)], 0, room='foyer')
things([('pachira_aquatica_01_0', -1.9, 22.6, 0), ('potted_plant_01', 5.0, 23.2, 40), ('potted_plant_02', 10.9, 19.9, 0), ('potted_plant_01', -2.3, 14.4, 80), ('calathea_orbifolia_01_0', 2.0, 9.7, 10)], 0, col='box', room='foyer'); things([('potted_plant_02', -2.35, 12.0, 0), ('fern_02_0', 11.4, 20.4, 0), ('potted_plant_04', 6.0, 9.7, 0), ('fern_02_1', -2.3, 18.0, 50), ('potted_plant_01', 8.0, 23.4, 30)], G1, room='foyer')
things([('old_bed_frame', 10.0, 23.2, 90), ('covered_car', 0, 0, 0)][:0], G1, room='foyer'); put('vintage_radio_transceiver', 10.6, G1, 9.7, 0, room='foyer', col='none'); put('Television_01', 9.6, G1, 9.7, 10, room='foyer', col='none'); put('Rockingchair_01', -2.2, G1, 20.6, 100, room='foyer', col='none')
with obj('courtwall', col='none', shadow=False):
    sign('rom', 4.5, 3.05, CZ1 - .006, (0, 0, -1), 5.4) if False else sign('rom', 4.6, 3.2, CZ1 - .006, (0, 0, -1), 5.0); sign('ar4', 3.3, 1.75, CZ1 - .006, (0, 0, -1), 1.6); sign('ar5', CX0 + .006, 2.35, 14.6, (1, 0, 0), 1.2) if False else sign('ar5', 6.6, 2.4, CZ1 - .006, (0, 0, -1), 1.2, 2); sign('ar2', CX1 - .006, 2.5, 16.9, (-1, 0, 0), 1.3); sign('ar3', CX0 + .006, 2.6, 22.6, (1, 0, 0), 1.3); sign('hall', -.4, 2.98, CZ1 - .006, (0, 0, -1), .8); sign('lost', 5.4, 1.5, CZ1 - .006, (0, 0, -1), .4, -2); sign('tub', CX0 + .006, 1.5, 12.7, (1, 0, 0), .34, 1); sign('nyul', 8.2, 1.7, CZ1 - .006, (0, 0, -1), .42, 1); sign('ears', 1.6, 2.6, CZ1 - .006, (0, 0, -1), .5)
    [sign('poster%d' % i, x, 1.55 + dy, CZ1 - .006, (0, 0, -1), .52, r) for i, x, dy, r in ((2, 9.2, 0, 1), (5, 9.8, .1, -2), (0, 10.4, 0, 1), (4, 11.0, .08, 0))]; stick_wall((CX0 + .004, 14.9), (CX0 + .004, 15.6), .4, 1.9, 24, -1, seed=83, scr=6, clump=4)
with at(0, 0, 0): stains([(-2, 11, 10, 23)], 50, 41, .002, (.15, .8)); mess([(-2, 11, 10, 23)], 16, 7)
for x, z, ry, p in ((-1.9, 15.8, 90, 'lean'), (11.5, 16.4, 270, 'lean')): spot('corridor', 11.3 if x > 0 else -2.0, G1, z, ry, p, '', (4.5, 4, 16.5))
zone('corridor', CX0, CX1, G1 - .1, G1 + 2.4, CZ0, CZ1, 'hall')
print('courtyard'); redraw()
St.room = 'shop'
with on('shop', 'W', 16.75): merch_set(3.1, lampy=2.6)
lamp('globe', -5.6, 3.195, 17.2, 'foyer', 900, 2500, 5, drop=.6); put('number_rail', -4.5, 0, 19.0, 0, .9, room='shop'); sign('cloak', -4.5, 2.35, 19.394, (0, 0, -1), .9)
St.room = 'wc_public'
with on('wc_public', 'W', 11.4): [stall((i - 1.5) * .98, .98, 1.5, 'p_green', 2.1, 'wc_public', True, i == 1, 14, 710 + i, i == 3) for i in range(4)]
with on('wc_public', 'S', -4.8): basins(0, 2, .7)
with on('wc_public', 'N', -4.9): urinals(0, 2, .72)
for z in (10.4, 12.4): lamp('shade', -5.0, 3.095, z, 'wc', 1000, 2900, 5, drop=.5, s=.8)
# ================================================================ the hall: five steps down, brick caps between beams
view((4.5, .65, 26), (4.5, 1.6, 40), 18); St.room = 'hall'; BM = np.arange(24.4, 43.7, 2.4)
with obj('kappen', layer='Ground', col='none'):
    for a, b in zip(BM, BM[1:]): soffit('brick_raw2', 'x', X0, X1, a, b, HY - .30, HY + .12, 10)
    for x, s in ((X0, 1), (X1, -1)): [arch_over(PP if False else 'peel_grey', 'x', x, s, a, b, HY - .30, HY + .12, HY + .12, 10) if False else None for a, b in zip(BM, BM[1:])]
with obj('beams', col='none'): [ibeam('p_ox', X0, z, X1, z, HY - .02, .34, .16) for z in BM[1:-1]]
with obj('hallsteps', layer='Ground', col='mesh'):
    plate('stone_base', [(-2.0, 24.4), (1.2, 24.4), (1.2, 25.3), (-2.0, 25.3)], 0); [quad('stone_base', (x, F, 24.4), (x, F, 25.3), (x, 0, 25.3), (x, 0, 24.4), (s, 0, 0)) for x, s in ((-2.0, -1), (1.2, 1))]
with at(-.4, F, 26.8, 180): stair(3.2, 5, .2, .30, 'stone_base', nose='tape_yellow', rails=(-1, 1), rail='blk_metal')
with obj('landrail', col='mesh'): railing('blk_metal', [(1.16, 24.45), (1.16, 25.3)], 0, 1.0, 'bars', .8); railing('blk_metal', [(-1.96, 24.45), (-1.96, 25.3)], 0, 1.0, 'bars', .8)
stage_set(XC, 37.1, 9.4, 6.0, 1.0, F, 3.45, HY - .35, drape='stage_red', mon=1, mon_x=10.05, pa=5.35, rear=43.2, stick=24, truss=10.2, bright=1.4)
with at(XC + .6, F, 28.6): foh_set(3.6, 2.0, .25, 'velvet')
zone('foh', 3.2, 7.0, F - .1, 3.2, 27.2, 30.0, 'hall')
with obj('wingdeck', room='wings', layer='Ground'):
    for a, b in ((X0, -.2), (9.2, X1)): plate('blk_ply', [(a, 37.1), (b, 37.1), (b, Z1_), (a, Z1_)], 0); quad('blk_ply', (a, F, 37.12), (b, F, 37.12), (b, 0, 37.12), (a, 0, 37.12), (0, 0, -1))
    plate('blk_ply', [(X1, 39.5), (12.46, 39.5), (12.46, 41.7), (X1, 41.7)], 0)
    with at(-2.0, F, 35.7): stair(1.05, 5, .2, .28, 'blk_ply', nose='alu', rails=(1,))
with obj('blacks', room='wings', col='none'):
    for a, b in ((-1.35, -.35), (9.35, X1 - .05)): curtain('stage_red', (a, 37.2), (b, 37.2), .02, 4.7, .2, .055, 6, 8); tube('blk_metal', [(a - .1, 4.73, 37.2), (b, 4.73, 37.2)], .024, 10)
with obj('wingblack', room='wings', col='box'): box('void', 10.4, 0, 37.23, 2.3, 2.3, .03, 0)
with obj('wingblack', room='wings', col='box'): box('void', -.85, 0, 37.23, 1.1, 2.3, .03, 0)
for i in range(10): put('barrier', XC - 4.5 + i, F, 35.7, 0, room='hall') if i > 0 else None
for z in (30.6, 33.4): put('gymbench', X1 - .3, F, z, 90, room='hall'); [spot('tiers', X1 - .34, F, z + d, 270, 'sit', '', (XC, 1.4, 40)) for d in (-.5, .5)]
with obj('hallsigns', col='none', shadow=False):
    sign('ar1', X0 + .006, .9, 29.2, (1, 0, 0), 2.0, -3); sign('ar0', X1 - .006, 1.4, 28.2, (-1, 0, 0), 1.9, 2); sign('way', X1 - .006, 1.6, 26.0, (-1, 0, 0), .5); sign('ears', 3.2, .7, 24.406, (0, 0, 1), .5); [sign('poster%d' % i, x, .75 + dy, 24.406, (0, 0, 1), .52, r) for i, x, dy, r in ((1, 4.6, 0, 1), (3, 5.2, .06, -2), (5, 5.8, 0, 0), (0, 7.9, .1, 1), (2, 8.5, 0, -1))]
    stick_wall((X0 + .004, 26.6), (X0 + .004, 36.0), F + .4, F + 1.7, 80, -1, seed=87, scr=12, clump=12)
put('exit', -.4, 2.72, 24.46, 180, room='hall', col='none'); put('extinguisher', 1.7, F, 24.7, 180, room='hall', col='none'); put('hosereel', X1 - .01, .4, 35.2, 90, room='hall', col='none')
with at(0, F, 0): stains([(-2, 11, 27, 36)], 60, 43, .002, (.15, .9)); mess([(-2, 11, 27, 36)], 24); mess([(-2, 11, 27, 36)], 8, 5, what=('beer', 'beer2'))
lk = (XC, 1.4, 40); q = random.Random(6)
for x, z in ((1.0, 28.0), (2.2, 29.8), (0, 30.4), (8.0, 28.0), (9.4, 29.2), (8.2, 30.6), (2.6, 27.6), (-1.6, 29.0), (-1.4, 31.4), (10.2, 27.4), (3.0, 31.2)): spot('tiers', x, F, z, q.uniform(-10, 10), 'stand', '', lk)
pit_spots(.2, 8.8, 31.8, 34.6, 20, F, lk); zone('pit', X0, 10.6, F - .2, 5, 31.6, 37.1, 'hall'); zone('tiers', X0, X1, F - .2, 5, 24.4, 31.6, 'hall'); zone('tiers', 10.6, X1, F - .2, 5, 31.6, 35.4, 'hall')
crowd((-.2, 9.2, 33.0, 35.2, F, True, 0), (-1.8, 10.4, 30.2, 33.0, F, False, .3), (-1.8, 3.0, 27.4, 30.2, F, False, .65), (7.4, 11.0, 26.0, 30.2, F, False, .7)); Plan.site.update(crowdDoor=[-.4, 0, 24.9], echo='hall')
for z in (28.0, 32.8):
    for x in (.6, 8.4): put(relit('batten_x', 'hall_work', 4100), x, HY - .36, z, 90, 1.2, room='hall', col='none'); light('hall_work', 'point', x, 4.7, z, 'hall_work', 5600, 4100, 12)
light('hall_work_s', 'spot', XC, 5.2, 30.4, 'hall_work', 14000, 4100, 15, (0, -1, .04), angle=150, inner=90, shadow=True); q = random.Random(31)
for i, (x, z) in enumerate([(x, z) for z in (26.6, 29.2, 31.6, 34.0) for x in (-.8, 2.8, 6.4, 10.0)]): k, c = LAMPS[(i * 5) % 6]; y = q.uniform(3.6, 4.7); put(relit(k + '_x', 'hall_house', c), x, y, z, i * 40, q.uniform(.9, 1.4), room='hall', col='none'); hang('rubber', x, z, y, HY - .1)
for x, z in ((1.0, 27.8), (8.0, 27.8), (1.0, 32.6), (8.0, 32.6)): light('house', 'point', x, 3.6, z, 'hall_house', 1500, 2350, 8, shadow=x > 5 and z > 30)
for x, z, ry, p in ((9.9, 41.6, 250, 'stand'), (10.9, 42.6, 235, 'lean'), (11.0, 38.6, 262, 'lean'), (-1.0, 40.4, 95, 'stand'), (-1.8, 42.2, 105, 'lean')): spot('wings', x, 0, z, ry, p, '', (XC, 1.4, 40))
zone('wings', X0, -.2, -.3, 5, 37.1, Z1_, 'hall'); zone('wings', 9.2, X1, -.3, 5, 37.1, Z1_, 'hall')
cases([('case_long', -2.1, 39.4, 90, 2), ('case_cube', -2.15, 40.8, 90, 1)], 'wings'); things([('towels', -2.15, 40.8, 0, .62), ('waterpack', -2.1, 39.4, 5, .86), ('stepladder', -2.2, 43.1, 0)], 0, room='wings')
for x in (-1.4, 10.4): light('wing', 'point', x, 2.2, 40.6, 'running', 100, 6000, 5, room='wings', colour=(.12, .25, 1)); light('wing_work', 'point', x, 4.2, 40.6, 'stage_work', 1700, 4200, 7, room='wings'); put('batten_stage_work', x, HY - .36, 40.6, 90, room='wings', col='none')
print('hall'); redraw()
# ================================================================ the east house: stone stairs, the long corridor
St.room = 'stairwell'; view((13.0, 1.65, 14.6), (19, 2.6, 20), 16)
with obj('stairfloor', layer='Ground'):
    plate('stone_base', [(12.45, 14.0), (20.6, 14.0), (20.6, 15.25), (16.3, 15.25), (16.3, 20.3), (12.45, 20.3)], G1); plate('stucco', [(12.45, 14.0), (20.6, 14.0), (20.6, 15.25), (16.3, 15.25), (16.3, 20.3), (12.45, 20.3)], G1 - .24, False); quad('stucco', (16.3, G1 - .24, 15.25), (16.3, G1 - .24, 20.3), (16.3, G1, 20.3), (16.3, G1, 15.25), (1, 0, 0)); quad('stucco', (16.3, G1 - .24, 15.25), (20.6, G1 - .24, 15.25), (20.6, G1, 15.25), (16.3, G1, 15.25), (0, 0, 1))
    plate('stone_base', [(16.3, 18.8), (20.6, 18.8), (20.6, 20.3), (16.3, 20.3)], G1 / 2); plate('stucco', [(16.3, 18.8), (20.6, 18.8), (20.6, 20.3), (16.3, 20.3)], G1 / 2 - .2, False); quad('stucco', (16.3, G1 / 2 - .2, 18.8), (20.6, G1 / 2 - .2, 18.8), (20.6, G1 / 2, 18.8), (16.3, G1 / 2, 18.8), (0, 0, -1)); quad('stucco', (16.3, G1 / 2 - .2, 18.8), (16.3, G1 / 2 - .2, 20.3), (16.3, G1 / 2, 20.3), (16.3, G1 / 2, 18.8), (-1, 0, 0))
with at(17.2, 0, 15.3): stair(1.6, 12, G1 / 24, 3.5 / 12, 'stone_base', side='stucco', nose=None, rails=(1,), rail='blk_metal')
with at(19.6, G1 / 2, 18.8, 180): stair(1.6, 12, G1 / 24, 3.5 / 12, 'stone_base', side='stucco', nose=None, rails=(1,), rail='blk_metal', closed=False)
with obj('wellrail', col='mesh'): railing('blk_metal', [(16.26, 20.25), (16.26, 15.29), (18.75, 15.29)], G1, 1.02, 'bars', 1.5); railing('blk_metal', [(16.34, 20.2), (16.34, 18.84)], G1 / 2, 1.0, 'bars', 1.0)
put('vintage_day_bed' if False else 'wooden_bookshelf_worn', 14.6, 0, 14.4, 180, room='stairwell'); put('concrete_cat_statue', 12.8, G1, 14.3, 200, 1.6, room='stairwell', col='none')
sign('nagy', 13.3, G1 + 2.6, 20.294, (0, 0, -1), 1.2); sign('ar4', 14.6, 2.4, 20.294, (0, 0, -1), 1.2, 2) if False else sign('ar1', 15.4, 1.9, 20.294, (0, 0, -1), 1.2, 3); sign('bells', 12.456, 1.5, 17.4, (1, 0, 0), .26)
for x, y, z, sh in ((14.4, 7.29, 17.2, 1), (14.4, G1 - .25, 16.6, 0), (18.4, 7.29, 17.4, 0)): lamp('globe', x, y, z, 'corridor', 1200, 2500, 6.5, drop=.9 if y > 5 else .3, shadow=bool(sh))
St.room = 'load'
for z in (23.0, 28.2, 33.4, 38.6): lamp('shade', 13.7, 3.545, z, 'load', 1500, 3000, 6.5, drop=.45, shadow=z == 28.2)
with obj('loadwall', col='none', shadow=False): sign('stage_l', 14.994, 1.9, 38.8, (-1, 0, 0), .4); sign('ar0', 12.456, 2.0, 30.0, (1, 0, 0), 1.6, -2); sign('ar5', 14.994, 2.1, 30.8, (-1, 0, 0), 1.2, 1); sign('day', 14.994, 1.65, 25.4, (-1, 0, 0), .22); sign('cater', 14.994, 1.65, 25.9, (-1, 0, 0), .28); [sign('poster%d' % i, 12.456, 1.6, z, (1, 0, 0), .5, r) for i, z, r in ((0, 25.0, 1), (4, 25.7, -2), (2, 33.2, 1))]; stick_wall((14.998, 35.6), (14.998, 42.8), .9, 2.4, 60, 1, seed=91, scr=12, clump=8)
cases([('case_long', 12.85, 35.6, 90, 2), ('case_low', 12.85, 37.3, 90, 2), ('case_cube', 14.6, 42.9, 90, 2)], 'load'); things([('hand_truck', 14.8, 32.0, 90), ('keg', 12.75, 27.4, 0), ('keg', 12.75, 27.9, 0), ('keg', 12.75, 27.65, 0, .62)], 0, col='box', room='load')
for x, z, ry, p in ((11.0, 21.0, 200, 'stand'), (13.4, 24.0, 180, 'stand'), (14.7, 29.2, 270, 'lean'), (12.75, 32.0, 90, 'lean'), (14.0, 37.6, 200, 'stand')): spot('stairs', x, 0, z, ry, p)
zone('stairs', 10.2, 12.45, -.1, 3.5, 20.2, 23.9, 'hall'); [spot('corridor', x, y, z, ry, p) for x, y, z, ry, p in ((13.0, 0, 16.2, 90, 'lean'), (15.6, 0, 18.6, 200, 'stand'), (13.0, G1, 27.2, 90, 'lean'), (13.9, G1, 32.4, 270, 'lean'))]
# ================================================================ baths to eat in
St.room = 'resto'; view((15.8, 1.65, 32.2), (19.4, .7, 25.4), 16)
for x, z, ry in ((19.95, 26.2, 90), (19.95, 31.0, 90), (17.6, 32.35, 0)):
    with at(x, 0, z, ry): put('tub', 0, 0, .0, 0, room='resto'); [spot('resto', dx, 0, -.44, 0, 'sit') for dx in (-.42, .42)]
put('industrial_coffee_table', 18.7, 0, 26.2, 90, (.8, 1, .8), room='resto'); put('CoffeeTable_01', 18.6, 0, 31.0, 90, (.8, .85, .8), room='resto'); coffee_mess(18.7, 26.2, size('industrial_coffee_table')[1] + .004, 33, 6, .26); coffee_mess(18.6, 31.0, .445, 34, 6, .26)
dining(17.6, 28.6, 0, 6, table='wooden_table_02', chairs=['painted_wooden_chair_01', 'chair_cafe', 'painted_wooden_chair_01', 'SchoolChair_01', 'chair_cafe2'], tw=2.3, seed=15)
[spot('resto', x, 0, 25.15, 180, 'stand', 'breakfast lunch dinner snack hang meeting') for x in (16.3, 17.0, 17.7)]
things([('plates', 16.3, 24.33, 0), ('chafe_veg', 17.0, 24.33, 0), ('bowls', 17.7, 24.33, 0)], 1.012, room='resto')
with on('resto', 'W', 30.6):
    with obj('teebar'): box('wood_dark', 0, 0, -.25, 2.2, .92, .46, .006); box('oak', 0, .92, -.26, 2.3, .04, .54, .008)
    things([('espresso', -.6, -.26, 0), ('mugs', 0, -.26, 0), ('mugs', .28, -.26, 90), ('urn', .75, -.26, 0)], .96); [spot('bar', x, 0, -.80, 0, 'stand' if i % 2 else 'lean', 'coffee beer water snack', (x, 1.2, 0)) for i, x in enumerate((-.85, -.3, .25, .8))]
zone('bar', 15.25, 16.3, -.1, 3.3, 29.4, 31.8, 'small')
with obj('restowall', col='none', shadow=False): sign('menu', 15.256, 1.7, 25.4, (1, 0, 0), .5); sign('tub', 20.594, 1.55, 28.6, (-1, 0, 0), .34, -2); sign('poster3', 15.256, 1.75, 32.3, (1, 0, 0), .5, 1); sign('wifi', 18.9, 1.6, 24.456, (0, 0, 1), .24)
for x, z, k in ((18.9, 26.2, 'shade'), (17.6, 28.6, 'globe'), (18.8, 31.0, 'pendant')): lamp(k, x, 3.395, z, 'resto', 1100, 2450, 5.5, drop=1.0, shadow=z == 28.6)
St.room = 'kitchen'
with on('kitchen', 'S', 17.9): kitchen_line(4.4, True, True, 16)
with on('kitchen', 'N', 17.0): put('kit_table', 0, 0, -.37, 0); things([('stockpot', -.45, -.38, 0), ('salad', .1, -.38, 0), ('wooden_cutting_board', .5, -.36, 6)], .91)
zone('kitchen', 15.25, 20.6, -.1, 3.2, 20.6, 24.2, 'small'); lamp('batten', 17.9, 3.295, 22.4, 'kitchen', 2000, 3600, 5.5, shadow=True)
St.room = 'wc_back'
with on('wc_back', 'E', 34.2): put('wc', 0, 0, -.34, 0, col='box'); spot('wc_back', 0, 0, -.98, 0, 'stand', 'toilet')
with on('wc_back', 'N', 16.6): put('sink', 0, .86, 0, 0); put('tap', 0, .86, -.06, 0, (.9, .9, .9), col='none', kind='tap', args=dict(sound='tap', seconds=6, what='tap')); put('ornate_mirror_01', 0, 1.3, -.03, 0, col='none'); spot('wc_back', 0, 0, -.62, 0, 'stand', 'wash_face')
lamp('shade', 16.9, 2.895, 34.2, 'wc_back', 900, 2700, 4.5, drop=.4, s=.8)
# ================================================================ the flats
St.room = 'corridor_u'
for z in (22.6, 28.4, 34.6): lamp('globe', 13.3, 7.195, z, 'corridor', 850, 2400, 5.5, drop=.9)
[sign(i, 12.456, G1 + 1.75, z, (1, 0, 0), w, r) for i, z, w, r in (('poster1', 23.4, .5, 1), ('poster5', 24.1, .5, -2), ('ar3', 29.6, 1.3, 2), ('poster2', 35.2, .5, 0))]; put('vintage_suitcase', 12.75, G1, 31.4, 95, (.6, .9, 1.4), room='corridor_u', col='none'); put('vintage_telephone_wall_clock', 14.18, G1 + 1.45, 28.6, 90, room='corridor_u', col='none')
St.room = 'dressing'; view((15.0, G1 + 1.65, 21.2), (19.6, G1 + .9, 26.6), 16)
put('kachelofen', 20.05, G1, 26.7, 135 if False else 90, (.8, 1, .8), room='dressing'); sign('stove', 19.3, G1 + 1.6, 27.194, (0, 0, -1), .3, 2)
with on('dressing', 'S', 17.4): mirror_table(0, 3.4, 3)
with on('dressing', 'E', 23.8): sofa('sofa_03', 0, -.55, 0, 3, s=.88)
with on('dressing', 'N', 17.4): sofa('Sofa_01', 0, -.55, 0, 3, s=.9)
put('round_wooden_table_01', 18.1, G1, 24.4, 0, (.8, .62, .8), room='dressing')
with at(0, G1, 0): coffee_mess(18.1, 24.4, size('round_wooden_table_01')[1] * .62 + .003, 91, 7, .3)
with on('dressing', 'W', 26.2): snack_table(0, 1.5, seed=37)
put('vintage_grandfather_clock_01', 14.72, G1, 22.6, -90, (.95, 1, .95), room='dressing'); put('ornate_mirror_01', 16.0, G1 + 1.5, 27.16, 0, 1.5, room='dressing', col='none') if False else None
for x, z, ry, o in ((15.45, 25.9, -90, 'snack water beer coffee'), (15.45, 26.5, -90, 'water beer snack coffee'), (16.2, 23.4, 60, 'warmup stretch call_home'), (17.0, 25.2, 100, '')): spot('dressing', x, G1, z, ry, 'stand', o)
put('Chandelier_03', 17.6, G1 + 2.15, 24.0, 0, 1.1, room='dressing', col='none'); light('dressing', 'point', 17.6, G1 + 2.35, 24.0, 'dressing', 1900, 2450, 7, shadow=True); [put(relit('bulb_x', 'dressing', 2400), 17.6 + .33 * math.cos(a), G1 + 2.86, 24.0 + .33 * math.sin(a), 0, .6, room='dressing', col='none') for a in np.linspace(0, 6.283, 7)[:-1]]
St.room = 'dressing2'
put('kachelofen', 14.95, G1, 31.55, -90 if False else 0, (.75, .95, .75), room='dressing2') if False else put('barrel_stove', 0, 0, 0) if False else None
with on('dressing2', 'E', 28.2): put('painted_wooden_sofa', 0, 0, -.42, 0, (.8, .9, .9), col='box'); [spot('dressing2', dx, 0, -.42, 0, 'sit') for dx in (-.4, .4)]
with on('dressing2', 'S', 17.0): mirror_table(0, 1.9, 1, 'dressing2', kind='plain', lum=520, place='dressing2')
with on('dressing2', 'N', 17.6): hooks(0, 9, 1.7, .2, [('shirt_grey', 1), ('towel_hung', 4), ('shirt_plain', 7)], 'wood_dark'); put('bench_wood', 0, 0, -.2, 0)
with on('dressing2', 'E', 31.4): put('fridge_small', 0, 0, -.3, 0)
put('BarberShopChair_01', 16.2, G1, 30.4, 150, .9, room='dressing2'); [spot('dressing2', x, G1, z, r, 'stand') for x, z, r in ((15.4, 28.9, 60), (17.6, 29.8, 300), (18.6, 30.9, 200))]; lamp('shade', 17.6, 7.295, 29.7, 'dressing2', 1300, 2450, 6, drop=1.0, shadow=True)
St.room = 'shower'
with on('shower', 'S', 18.6): shower_set(0, 1.1, .95, 'curtain', 'curtain_green')
with on('shower', 'N', 17.6): put('tub', 0, 0, -.02, 0, col='box');
with on('shower', 'N', 15.7): put('sink', 0, .86, 0, 0); put('tap', 0, .86, -.06, 0, (.9, .9, .9), col='none', kind='tap', args=dict(sound='tap', seconds=6, what='tap')); put('ornate_mirror_01', 0, 1.3, -.03, 0, col='none')
with on('shower', 'S', 16.4): hooks(0, 5, 1.65, .22, [('towel_hung', 1), ('towel_hung_b', 3)], 'wood_dark')
lamp('globe', 17.0, 6.995, 33.6, 'shower', 1100, 2700, 5, drop=.8, shadow=True)
St.room = 'office'
with on('office', 'E', 35.9 + .6): None
with on('office', 'N', 18.2): office_set(2.0, 12)
with on('office', 'S', 18.0): put('drawer_cabinet', 0, 0, -.3, 0); put('wooden_bookshelf_worn', -1.6, 0, -.32, 0)
[spot('office', x, G1, z, r, 'stand') for x, z, r in ((16.2, 36.6, 120), (17.2, 36.4, 40))]; lamp('shade', 17.6, 7.195, 36.8, 'office', 1500, 2900, 5.5, drop=.9, shadow=True)
finish_site()
V_ = [((4.2, 1.65, 9.6), (4.6, 5.4, 24)), ((10.6, G1 + 1.65, 10.0), (0, 4.2, 23)), ((-1.8, 1.65, 23.0), (9, 3.2, 10)), ((4.2, 1.65, .9), (4.6, 2.2, 14)), ((XC, F + 1.65, 30.8), (XC, 1.4, 42)), ((XC, 1.65, 40.6), (3.6, 1.6, 24)), ((9.8, F + 1.65, 35.0), (-1.4, 1.2, 25)), ((15.8, 1.65, 32.0), (19.8, .6, 25.6)), ((13.0, 1.65, 14.6), (19.6, 2.8, 20)), ((13.7, 1.65, 21.4), (13.7, 1.4, 40)), ((15.0, G1 + 1.65, 21.3), (20, G1 + .7, 26.4)), ((15.0, G1 + 1.65, 31.6), (19.8, G1 + .7, 28)), ((4.5, 1.7, -6.2), (4.5, 6.4, 0)), ((-6.0, 1.7, -7.2), (12, 7, 0)), ((6.4, 1.65, 15.4), (4.5, 8.3, 17.8)), ((-3.9, 1.65, 13.0), (-8, 1.2, 9.8)), ((15.0, G1 + 1.65, 34.5), (19.6, G1 + .8, 32.6))]
shots('budapest', V_)
looks(*[(s, m, *V_[i]) for s, m, i in (('work', 690, 0), ('doors', 1160, 0), ('doors', 1200, 1), ('doors', 1160, 2), ('doors', 1160, 3), ('work', 690, 4), ('doors', 1160, 4), ('show', 1290, 5), ('doors', 1160, 6), ('doors', 1160, 7), ('work', 690, 8), ('work', 690, 9), ('doors', 1160, 10), ('doors', 1160, 11), ('work', 690, 12), ('doors', 1200, 13), ('doors', 1200, 14), ('work', 690, 15), ('work', 690, 16))])
