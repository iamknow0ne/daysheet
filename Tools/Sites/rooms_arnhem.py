"""Willemeen, Arnhem: a Dutch youth venue where everything works and everything has a label. A balcony with its own bar, a wall of thirty years of posters, doors in primary colours, and backstage one big kitchen that is also the living room, and belongs to a cat."""
view((1, 1.65, 13), (1, 2.6, 30), 18); BL = 3.35; FLH = 'conc_black'; W_ = 'block_grey'; K_ = 'block_black'
room('foyer', -5.7, 7.7, 5.3, 10.85, 0, 3.1, dict(W=W_, E='p_yellow', S=W_, N='p_red'), 'lino_red', None, None, None, .5, '', 'corridor', ev=.15)
room('hall', -5.7, 7.7, 11.15, 33.7, 0, 6.6, dict(W=K_, E=K_, S=K_, N='blk_plaster'), FLH, None, None, None, .2, '', 'hall', ev=.05, top=True)
room('lounge', -5.7, 7.7, 5.3, 10.85, BL, 6.5, dict(W=W_, E='p_teal', S=W_, N=None), None, 'charcoal', None, None, .35, '', 'hall', ev=0)
room('wc_public', 4.3, 7.7, 11.15, 16.3, 0, 2.75, 'tile_white', 'tile_floor', 'ceil_white', None, None, .62, 'wc_public', 'small', .3, 'p_blue')
panel(K_, 'x', 4.15, 11.15, 16.45, 0, BL - .25, -1, 'hall'); panel(K_, 'z', 16.45, 4.15, 7.7, 0, BL - .25, 1, 'hall')
P3_ = 'white_plaster'
room('load', 8.3, 10.6, 14.3, 33.7, 0, 3.55, dict(W='block_white', E='block_white', S='block_white', N='block_white'), 'conc_polish', 'ceil_white', None, ('p_yellow', 1.2), .55, 'stairs', 'corridor', ev=.15)
room('living', 10.75, 17.7, 14.3, 22.0, 0, 3.0, dict(W='p_mint', E='tile_white', S=P3_, N='p_orange'), 'lino_warm', None, 'oak', None, .6, 'resto', 'small', .2, ev=.3)
room('corridor', 12.9, 14.1, 22.15, 33.7, 0, 2.7, P3_, 'lino_warm', 'ceil_tile', 'oak', None, .6, 'corridor', 'corridor', ev=.2)
room('corridor', 10.75, 12.75, 31.05, 33.7, 0, 3.5, P3_, 'lino_warm', 'ceil_tile', 'oak', None, .6, 'corridor', 'corridor', ev=.2, name='corridor_b')
room('office', 10.75, 12.75, 22.15, 25.6, 0, 2.7, P3_, 'lino_grey', 'ceil_tile', 'dark_grey', None, .6, 'office', 'small', .3)
room('shower', 10.75, 12.75, 25.75, 27.5, 0, 2.6, 'tile_white', 'tile_floor', 'ceil_white', None, None, .62, 'shower', 'small', .8)
room('shower2', 10.75, 12.75, 27.65, 29.4, 0, 2.6, 'tile_green', 'tile_floor', 'ceil_white', None, None, .5, 'shower', 'small', .8)
room('wc_back', 10.75, 12.75, 29.55, 30.9, 0, 2.6, 'tile_white', 'tile_floor', 'ceil_white', None, None, .62, 'wc_back', 'small', .8)
room('dressing', 14.25, 17.7, 22.15, 27.5, 0, 2.7, dict(W='p_cream', E='red_brick', S='p_cream', N='p_blue'), 'planks', 'ceil_white', 'oak', None, .45, 'dressing', 'small', .4)
room('dressing2', 14.25, 17.7, 27.65, 32.0, 0, 2.7, dict(W='p_cream', E='red_brick', S='p_blue', N='p_yellow'), 'lino_warm', 'ceil_white', 'oak', None, .5, 'dressing2', 'small', .3)
BR = 'brick_dutch'
outer(BR, 'z', 5, -6, 8, -.15, 7.2, -1, 'front'); outer(BR, 'x', -6, 5, 34, -.15, 7.2, -1, 'side'); outer(BR, 'x', 8, 5, 14, -.15, 7.2, 1, 'side'); outer(BR, 'x', 8, 14, 34, 4.1, 7.2, 1, 'side'); outer(BR, 'z', 34, -6, 8, -.15, 7.2, 1, 'side')
outer('block_white', 'z', 14, 8, 18, -.15, 4.2, -1, 'annex'); outer('block_white', 'x', 18, 14, 34, -.15, 4.2, 1, 'annex'); outer('block_white', 'z', 34, 8, 18, -.15, 4.2, 1, 'annex')
# ---- doors, each its own colour
door('public', 'z', 5.15, -1.0, 2.0, 2.5, 0, 'p_red', double=True, into=-1, maker=gleaf, en='Willemeen', fr='Willemeen', trim='p_red', room='outside')
door('hall', 'z', 11.0, -.6, 2.0, 2.3, 0, 'p_orange', double=True, into=1, style='port', en='Hall', fr='La salle', trim='oak', start=1, room='foyer')
hole('z', 11.0, 1.0, 13.3, BL, 6.45, 'hole', 'blk_plaster', step='planks')
door('wc', 'x', 4.225, 13.4, .95, 2.1, 0, 'p_blue', into=1, hinge=1, en='Toilets', fr='Toilettes', trim='p_white', room='hall', extra=lambda s, w, h: sign('wc', s * w / 2, 1.65, -.023, (0, 0, -1), .36))
door('load', 'z', 14.15, 9.45, 2.0, 2.7, 0, 'p_yellow', double=True, into=-1, style='fire', back='dark_grey', en='Load-in', fr='Chargement', trim='dark_grey', room='outside')
door('stage', 'x', 8.0, 30.2, 1.8, 2.35, .9, 'dark_grey', double=True, into=1, style='fire', back='p_red', en='Stage', fr='Scène', trim='dark_grey', room='load', start=1)
door('backstage', 'z', 14.15, 14.0, 1.0, 2.2, 0, 'p_green', into=1, hinge=1, maker=gleaf, en='Artists', fr='Artistes', trim='p_white', room='outside', extra=lambda s, w, h: sign('private', s * w / 2, 1.72, -.006, (0, 0, -1), .3))
def tag(item, side=1, w_=.28): return lambda s, w, h: sign(item, s * w / 2, 1.62, .023 * side, (0, 0, side), w_)
door('living', 'x', 10.675, 18.2, .95, 2.1, 0, 'p_green', into=1, hinge=0, en='Kitchen', fr='Cuisine', start=1, room='load', trim='oak', extra=tag('cater'))
door('hallway', 'z', 22.075, 13.5, .95, 2.1, 0, 'p_white', into=1, hinge=0, en='Dressing rooms', fr='Loges', start=1, room='corridor', trim='oak')
door('office', 'x', 12.825, 24.6, .88, 2.05, 0, 'p_yellow', into=-1, hinge=1, en='Production', fr='Production', start=1, room='corridor', trim='oak', extra=tag('office', -1))
door('shower', 'x', 12.825, 26.6, .82, 2.05, 0, 'p_blue', into=-1, hinge=1, lock='shower', room='corridor', trim='oak', extra=tag('shower', -1))
door('shower2', 'x', 12.825, 28.5, .82, 2.05, 0, 'p_blue', into=-1, hinge=1, lock='shower2', room='corridor', trim='oak', extra=tag('shower', -1))
door('wc_back', 'x', 12.825, 30.25, .82, 2.05, 0, 'p_blue', into=-1, hinge=1, lock='wc_back', room='corridor', trim='oak', extra=lambda s, w, h: paper('p_both', s * w / 2, 1.65, -.023, (0, 0, -1), .15, 0))
door('dressing', 'x', 14.175, 23.4, .88, 2.05, 0, 'p_red', into=1, hinge=1, lock='dressing', room='corridor', trim='oak', extra=tag('dress1', 1))
door('dressing2', 'x', 14.175, 30.6, .88, 2.05, 0, 'p_orange', into=1, hinge=1, lock='dressing2', room='corridor', trim='oak', extra=tag('dress2', 1))
hole('x', 12.825, 32.4, 1.2, 0, 2.3, 'hole', 'oak', step='lino_warm'); hole('x', 10.675, 32.4, 1.1, .9, 3.0, 'hole', 'oak', step='lino_warm')
# ---- windows: this is the Netherlands, so they are large
for x in (-4.4, 2.9, 5.6): window('z', 5.15, x, 1.7, .7, 2.8, 'p_white', 2, 2, 'glass', .7, sill='lintel', reveal=W_)
for x in (-4.4, -1.0, 2.4, 5.8): window('z', 5.15, x, 1.9, 3.9, 6.1, 'p_white', 3, 3, 'glass', .7, sill='lintel', reveal=W_)
window('z', 14.15, 11.85, 1.7, .9, 2.5, 'p_white', 2, 1, 'glass', .8, sill='lintel', reveal=P3_); window('z', 14.15, 16.2, 2.2, .9, 2.5, 'p_white', 3, 1, 'glass', .8, sill='lintel', reveal=P3_)
for z in (24.8, 29.8): window('x', 17.85, z, 1.5, 1.5, 2.4, 'p_white', 2, 1, 'glass_frost', .6, sill='lintel', reveal='p_cream')
raise_walls(); trims(); windows(); print('walls'); redraw()
def skylight(x, z, w, d, y, up, rm, share=.6):
    """A box in the flat roof with a clear dome."""
    St.room = rm
    with obj('skylight', col='none', shadow=False):
        for a, b, n in (((-1, -1), (1, -1), (0, 0, 1)), ((1, -1), (1, 1), (-1, 0, 0)), ((1, 1), (-1, 1), (0, 0, -1)), ((-1, 1), (-1, -1), (1, 0, 0))): quad('p_white', (x + a[0] * w / 2, y, z + a[1] * d / 2), (x + b[0] * w / 2, y, z + b[1] * d / 2), (x + b[0] * w / 2, y + up, z + b[1] * d / 2), (x + a[0] * w / 2, y + up, z + a[1] * d / 2), n)
        plate('L.sky.55', [(x - w / 2, z - d / 2), (x + w / 2, z - d / 2), (x + w / 2, z + d / 2), (x - w / 2, z + d / 2)], y + up, False); [box('p_white', x + s * w / 2, y - .012, z, .07, .03, d + .07, .003) for s in (-1, 1)]; [box('p_white', x, y - .012, z + s * d / 2, w, .03, .07, .003) for s in (-1, 1)]
    Plan.panes.append(dict(p=[x, y - .05, z], d=[0, -1, 0], size=[w, d], share=share, room=rm, area=w * d))
    with obj('dome', room='outside', col='none'): box('poly', x, y + up + .02, z, w + .1, .18, d + .1, .05)
# the skylights need holes in the ceilings: they are drawn as a lid just above, so cut the plates by laying them anew
def ceiling_with(r, holes_, mat):
    with obj('ceiling', room=r.id, layer='Ground'): plate(mat, [(r.x0, r.z0), (r.x1, r.z0), (r.x1, r.z1), (r.x0, r.z1)], r.y1, False, [[(x - w / 2, z - d / 2), (x + w / 2, z - d / 2), (x + w / 2, z + d / 2), (x - w / 2, z + d / 2)] for x, z, w, d in holes_])
ceiling_with(R_('foyer'), [(-5.05, 8.6, 1.30, 3.8)], 'ceil_white'); ceiling_with(R_('living'), [(12.4, 18.2, 2.2, 1.4)], 'ceil_white')
with obj('loungefloor', room='lounge', layer='Ground'):
    r = R_('lounge'); plate('planks', [(r.x0, r.z0), (r.x1, r.z0), (r.x1, r.z1 + .31), (r.x0, r.z1 + .31)], BL, True, [[(-5.7, 6.7), (-4.4, 6.7), (-4.4, 10.5), (-5.7, 10.5)]])
    for a, b, n in (((-4.4, 6.7), (-4.4, 10.5), (-1, 0, 0)), ((-5.7, 6.7), (-4.4, 6.7), (0, 0, 1)), ((-5.7, 10.5), (-4.4, 10.5), (0, 0, -1))): quad('p_red', (a[0], 3.1, a[1]), (b[0], 3.1, b[1]), (b[0], BL, b[1]), (a[0], BL, a[1]), n)
# ================================================================ outside
flat_roof((-6, 8, 5, 34), 6.9, 'conc', 'slate', .3, .3); flat_roof((8, 18, 14, 34), 4.0, 'conc', 'slate', .2, .25); St.room = 'outside'
with obj('front_dress', room='outside', col='none'):
    for x in (-5.85, -2.72, .72, 4.1, 7.85): box(BR, x, -.12, 4.93, .30, 7.5, .16, .004)
    for y, h in ((3.05, .5), (6.45, .35)): box('lintel', 1, y, 4.95, 14.0, h * .35, .11, .006)
    box('lintel', 1, 7.18, 4.98, 14.2, .14, .5, .01); box('stone_base', 1, -.12, 4.95, 14.0, .6, .12, .008); box('p_red', -1.0, 2.75, 4.35, 2.9, .12, 1.3, .01); [tube('p_red', [(-1 + s * 1.3, 2.85, 3.8), (-1 + s * 1.3, 3.75, 4.95)], .012, 8) for s in (-1, 1)]; box('conc', -1.0, -.13, 4.5, 2.6, .125, .9, .01)
    for x in np.arange(-5.6, 7.7, .34): box(BR, x, 6.62, 4.93, .17, .40, .10, .003)                       # a band of brickwork
    [tube('zinc', [(x, 7.0, 4.88), (x, 0, 4.88)], .05, 12) for x in (-5.55, 7.55)]
with obj('name', room='sign', col='none'):
    with at(1.0, 6.42 - 3.32, 4.86): pass
    with at(-.98, 3.02, 3.72): letters('WILLEMEEN', 'anton', .66, 'L.sign.3000', .08, 'p_red')
    with at(7.95, 0, 0): pass
with obj('bikes_', room='outside', col='none'): sign('bikes', 4.95, 1.9, 4.996, (0, 0, -1), .001) if False else sign('poster2', 1.05, 1.5, 4.86, (0, 0, -1), .001)
with obj('annex_dress', room='outside', col='none'):
    box('p_yellow', 9.45, 2.86, 13.94, 2.5, .10, .14, .006); box('p_green', 14.0, 2.42, 13.7, 1.6, .06, .6, .006); [tube('zinc', [(x, 4.0, 13.9), (x, 0, 13.9)], .045, 12) for x in (10.95, 17.8)]; box('stone_base', 13, -.12, 13.97, 10, .35, .08, .006)
sign('bikes', 10.75 + .35, 2.0, 13.994, (0, 0, -1), .001) if False else None; sign('bikes', 8.23, 1.5, 13.994, (0, 0, -1), .34)
with at(9.45, 3.25, 14.0): walllamp('bulkhead', 0, 0, 'court', 4500, 3600, 11, out=.6)
with at(14.0, 2.75, 14.0): walllamp('bulkhead', 0, 0, 'court', 1800, 2700, 7, out=.5)
light('canopy', 'spot', -1.0, 2.7, 4.3, 'court', 2600, 3000, 7, (0, -1, 0), angle=130, inner=50); light('letters', 'point', -.98, 3.5, 3.1, 'sign', 1500, 3000, 7)
print('outside'); redraw()
# ================================================================ foyer: cloakroom, tickets, merch, the stair
view((4, 1.65, 10.3), (-4, 1.4, 6), 17); St.room = 'foyer'
with at(-5.05, 0, 5.75): stair(1.2, 17, BL / 17, .28, 'planks', 'p_red', 'steel', rails=(1,), rail='p_yellow')
with obj('stairhole', room='foyer', layer='Ground', col='none'): face('blk_plaster', 'x', -4.4, 7.2, 10.85, 2.6, 2.61, 1)
with on('foyer', 'E', 8.1):
    with obj('cloakcounter'): box('p_yellow', 0, 0, -2.6, 5.2, 1.0, .5, .006); box('oak', 0, 1.0, -2.62, 5.3, .05, .62, .008)
    for i in range(3): [put(dyed('number_rail') if False else 'number_rail', -1.75 + i * 1.8, 0, -.45 - j * .85, 0, .95, col='box' if j == 0 else 'none') for j in range(2)]
    q = random.Random(4)
    for i in range(26): put(q.choice(['shirt_grey', 'shirt_plain', 'tee3', 'shirt_grey']), -2.5 + i * .19, 1.45, -.52 - (i % 2) * .85, 90 + q.uniform(-6, 6), (.9, 1.15, 1.6), col='none')
    things([('till', 1.4, -2.55, 180), ('cardreader', 1.0, -2.75, 0), ('wicker_basket_01', -1.3, -2.6, 0)], 1.05)
sign('cloak', 7.695, 2.45, 8.1, (-1, 0, 0), 1.3)
with on('foyer', 'N', 2.7): merch_set(3.1, tables=1, lampy=2.5); 
with on('foyer', 'S', .95): box_set('box', 1.5, z=-1.0)
sign('box', .95, 2.86, 5.304, (0, 0, 1), .75); zone('box', .1, 2.0, -.1, 2.7, 5.3, 7.0, 'small')
with obj('foyerwall', room='foyer', col='none', shadow=False): sign('hall', -.6, 2.72, 10.845, (0, 0, -1), .8); [sign('poster%d' % i, x, 1.65, 10.845, (0, 0, -1), .5, r) for i, x, r in ((0, -2.35, 1), (3, -2.95, -1), (5, -3.6, 0))]; sign('ears', -2.7, 2.35, 10.845, (0, 0, -1), .55); sign('evac', -1.95, 1.6, 5.304, (0, 0, 1), .001)
for x, sh in ((-3.4, 0), (-.4, 1), (3.2, 0), (6.4, 0)): lamp('tubeline', x, 3.095, 8.2, 'foyer', 1500, 3600, 6.5, ry=30 if x < 5 else 0, shadow=bool(sh), drop=.25)
put('exit', -1.0, 2.8, 5.36, 180, room='foyer', col='none'); put('extinguisher', -2.35, 0, 5.6, 180, room='foyer', col='none'); put('potted_plant_01', -3.3, 0, 5.8, 0, .9, room='foyer'); guards(-1.0, 5.0, -1, 2.7)
with obj('underbeam', room='foyer', col='none'): [box('p_red', x, 2.86, 8.07, .16, .24, 5.5, .004) for x in (-2.2, 1.0, 4.2)]
print('foyer'); redraw()
# ================================================================ hall, stage, balcony
view((-4.5, 1.65, 19), (3, 2.6, 30), 17); XC = 1.0
stage_set(XC, 27.7, 9.0, 6.0, .9, 0, 3.7, 6.55, mon=1, pa=5.45, rear=33.45, stick=6, drape='velvet', truss=10.0, bright=1.6)
with obj('wingdeck', room='wings', layer='Ground'):
    for s, a, b in ((-1, -5.7, -3.5), (1, 5.5, 7.7)): plate('blk_ply', [(a, 27.7), (b, 27.7), (b, 33.7), (a, 33.7)], .9); quad('blk_ply', (a, 0, 27.72), (b, 0, 27.72), (b, .9, 27.72), (a, .9, 27.72), (0, 0, -1))
    with at(-5.26, 0, 26.3): stair(.86, 5, .18, .28, 'blk_ply', nose='alu', rails=(1,))
    with at(9.45, 0, 22.6): ramp(2.28, .9, 5.0, 'conc_polish', rails=(-1,), rail='p_yellow')
    plate('conc_polish', [(8.3, 27.6), (10.6, 27.6), (10.6, 33.7), (8.3, 33.7)], .9)
    with at(12.35, 0, 32.4, -90): stair(1.2, 5, .18, .26, 'lino_warm', nose='steel', rails=(-1,), rail='p_blue')
    plate('lino_warm', [(10.6, 31.05), (11.06, 31.05), (11.06, 33.7), (10.6, 33.7)], .9)
with obj('wingcurtains', room='wings', col='none'):
    for a, b in (((-5.65, 27.8), (-3.6, 27.8)), ((5.6, 27.8), (7.65, 27.8))): curtain('velvet', a, b, .92, 5.6, .2, .05, 5, 6); tube('blk_metal', [(a[0], 5.63, a[1]), (b[0], 5.63, b[1])], .02, 10)
with obj('wingblack', room='wings', col='box'): box('void', -4.6, .9, 27.83, 2.0, 2.3, .03, 0)
with obj('wingblack', room='wings', col='box'): box('void', 6.6, .9, 27.83, 2.0, 2.3, .03, 0)
# the balcony: a slab on two round columns, a front of yellow boards, a line of light under it
with obj('balcony', room='hall', layer='Ground'):
    plate('planks', [(-5.7, 11.15), (7.7, 11.15), (7.7, 17.5), (-5.7, 17.5)], BL); plate('charcoal', [(-5.7, 11.15), (7.7, 11.15), (7.7, 17.5), (-5.7, 17.5)], BL - .30, False); quad('p_yellow', (-5.7, BL - .30, 17.5), (7.7, BL - .30, 17.5), (7.7, BL + .02, 17.5), (-5.7, BL + .02, 17.5), (0, 0, 1))
with obj('balconyfront', room='hall'): [box('p_yellow' if i % 5 else 'oak', -5.62 + i * .1675, BL, 17.44, .155, .98, .03, .004) for i in range(80)]; box('oak', 1, BL + .98, 17.42, 13.4, .045, .22, .008); tube('steel', [(-5.6, BL + 1.12, 17.5), (7.6, BL + 1.12, 17.5)], .018, 10); [tube('steel', [(x, BL + 1.0, 17.46), (x, BL + 1.12, 17.5)], .010, 7) for x in np.arange(-5.2, 7.6, 1.6)]
for x in (-1.35, 3.75): cyl('conc', x, 0, 17.0, .15, BL - .3, 28, .002) if False else None
for x in (-1.35, 3.75):
    with obj('column', room='hall', col='mesh'): cyl('conc', x, 0, 17.0, .15, BL - .3, 28, .002)
for y_, z_ in ((BL + .5, 13.2), (BL + .5, 15.4)): pass
with obj('balconysteps', room='hall', layer='Ground', col='mesh'): plate('planks', [(-5.7, 11.2), (7.7, 11.2), (7.7, 13.4), (-5.7, 13.4)], BL + .30) if False else box('blk_ply', 1.0, BL, 14.1, 9.0, .28, .9, .006)
St.room = 'hall'
# the black ceiling: concrete, a steel grid, coloured baffles
with obj('ceiling', layer='Ground'): plate('charcoal', [(-5.7, 11.15), (7.7, 11.15), (7.7, 33.7), (-5.7, 33.7)], 6.6, False)
with obj('grid', col='none'):
    for x in (-3.4, 1.0, 5.4): ibeam('blk_metal', x, 11.2, x, 33.6, 6.58, .26, .14)
    for z in (18.6, 21.9, 25.2): tube('alu', [(-5.5, 6.0, z), (7.5, 6.0, z)], .025, 12); [tube('galva', [(x, 6.0, z), (x, 6.55, z)], .006, 6) for x in (-4.5, -1.5, 1, 3.5, 6.5)]
    for x in (-5.2, 7.2): tube('galva', [(x, 6.05, 11.3), (x, 6.05, 27)], .20, 22); [box('blk_paint', x + (.2 if x < 0 else -.2), 5.98, z, .02, .14, .4, .002) for z in (13, 16, 19, 22, 25)]
for i, (x, z) in enumerate([(x, z) for z in (13.4, 19.8, 23.4) for x in (-3.6, -1.2, 1.2, 3.6, 6.0)]): put(dyed('baffle', p_x=['fabric_red', 'fabric_blue', 'foam_grey', 'fabric_red', 'foam_grey', 'fabric_blue', 'foam_grey'][i % 7]), x, 6.5, z, 90 if False else 0, 1, room='hall', col='none')
# thirty years of posters: the whole right-hand wall
q = random.Random(30); every = ['old%d' % i for i in range(6)] + ['poster%d' % i for i in range(6)]
with obj('posters', col='none', shadow=False):
    k = 0
    for layer_ in range(3):
        for j in range(5):
            for i in range(20):
                if q.random() < (.06, .45, .72)[layer_]: continue
                it = q.choice(every[:6] if layer_ == 0 and q.random() < .7 else every); w = q.choice([.44, .48, .52, .40]); sign(it, 7.698, .85 + j * .72 + q.uniform(-.08, .08), 17.0 + i * .49 + q.uniform(-.08, .08), (-1, 0, 0), w, q.gauss(0, 1.8), .001 + layer_ * .0025 + (k % 5) * .0004); k += 1
    stick_wall((7.692, 16.8), (7.692, 26.6), .3, 1.4, 90, 1, seed=77, scr=8, clump=14)
with at(.6, 0, 20.1): foh_set(3.6, 2.0, .3, 'velvet')
# hall bar under the balcony
with on('hall', 'W', 14.6):
    bar_set(5.0, 'p_orange', 'oak', panel='frames', pendy=1.75, drop=.9, pend='shade', taps=3, workers=2, n=8, k=2700, seed=8, foot='steel')
    with obj('bardrinks', col='none'): sign('drinks', 1.55, 2.35, -.03, (0, 0, -1), .6)
sign('ears', -5.69, 2.62, 13.6, (1, 0, 0), .9); zone('hallbar', -5.7, -1.9, -.1, 3.0, 11.5, 17.4, 'hall')
stains([(-3.4, 7.0, 17.6, 27.4)], 40, 3, .002); mess([(-3.4, 7.2, 17.8, 27.4)], 14)
things([('metal_stool_01', 3.55, 16.55, 0), ('metal_stool_01', 3.95, 17.3, 0)], 0, col='box', room='hall')
lk = (1, 2.2, 29); pit_spots(-3.4, 6.2, 22.2, 26.8, 20, 0, lk); zone('pit', -5.7, 7.7, -.2, 3, 21.4, 27.7, 'hall'); zone('tiers', -5.7, 7.7, -.2, 3, 11.15, 21.4, 'hall'); zone('tiers', -5.7, 7.7, BL - .1, 6.5, 5.3, 17.5, 'hall')
for i in range(9): spot('tiers', -4.9 + i * 1.37, BL, 16.9, jit(8), 'lean', '', (1, 1.8, 29))
for x, z in ((-1.4, 18.2), (3.2, 18.4), (4.6, 18.9), (5.8, 18.2), (3.4, 20.4), (5.2, 20.6), (-2.8, 19.6), (-2.2, 21.0)): spot('tiers', x, 0, z, jit(10), 'stand', '', lk)
crowd((-4.0, 6.8, 24.0, 27.1, 0, True, 0), (-4.6, 6.9, 21.4, 24.0, 0, False, .3), (2.7, 6.9, 17.8, 21.4, 0, False, .6), (-3.2, -1.5, 17.8, 21.4, 0, False, .7), (-5.2, 7.2, 15.9, 17.1, BL, False, .5)); Plan.site.update(crowdDoor=[-.6, 0, 11.8], echo='hall')
for x, z in ((-2.4, 20.2), (4.4, 20.2), (-2.4, 24.6), (4.4, 24.6)): put(relit('batten_x', 'hall_work', 4300), x, 6.2, z, 90, room='hall', col='none'); light('hall_work', 'point', x, 5.8, z, 'hall_work', 6500, 4300, 13)
light('hall_work_s', 'spot', 1, 6.2, 22.4, 'hall_work', 14000, 4300, 16, (0, -1, .03), angle=152, inner=90, shadow=True)
for x in (-3.4, 1.0, 5.4): put(relit('batten_x', 'hall_work', 4300), x, BL - .3, 14.0, 90, room='hall', col='none')
light('hall_work_b', 'point', 1, 2.7, 14.5, 'hall_work', 3000, 4300, 8)
with obj('ledline', room='hall', col='none'): box('L.hall_house.2700', 1, BL - .325, 17.42, 13.2, .02, .05, .003)
for x in (-3.4, 1.0, 5.4): light('ledline', 'point', x, BL - .75, 17.6, 'hall_house', 900, 2700, 7)
for x in (-3.8, .0, 3.8): put(relit('par_x', 'hall_house', 2700), x, 6.0, 21.9, 0, room='hall', col='none'); light('house', 'spot', x, 5.5, 21.9, 'hall_house', 1300, 2700, 9, (0, -1, 0), angle=95, inner=30)
for z in (18.8, 22.0, 25.0): light('posterwash', 'spot', 5.7, 5.4, z, 'hall_house', 1100, 3200, 6, (.62, -.78, 0), angle=85, inner=40); put('par', 5.6, 6.0, z, 0, .8, room='hall', col='none', rz=-32)
with obj('hallstuff', room='hall', col='none'): sign('way', -5.695, 2.5, 25.6, (1, 0, 0), .5); sign('stage_r', -3.0, 1.75, 27.812, (0, 0, -1), .001)
put('exit', -.6, 2.62, 11.2, 180, room='hall', col='none'); put('hosereel', -5.69, 1.4, 19.2, -90, room='hall', col='none'); put('extinguisher', -5.4, 0, 18.4, -90, room='hall', col='none')
for x, z, ry, p in ((6.4, 30.9, 250, 'stand'), (7.2, 32.2, 240, 'lean'), (6.2, 32.8, 230, 'stand'), (-4.6, 30.0, 95, 'stand'), (-5.2, 31.4, 100, 'lean'), (-4.4, 32.6, 110, 'stand')): spot('wings', x, .9, z, ry, p, '', (1, 2.2, 30))
zone('wings', 5.5, 7.7, .7, 6, 27.7, 33.7, 'hall'); zone('wings', -5.7, -3.5, .7, 6, 27.7, 33.7, 'hall')
cases([('case_long', -4.9, 33.2, 0, 3), ('case_cube', -3.9, 33.25, 0, 2), ('case_tall', -5.3, 28.6, 90, 1), ('case_long', -5.3, 29.8, 90, 1)][:0], 'wings')
with at(0, .9, 0): cases([('case_long', -4.9, 33.2, 0, 3), ('case_cube', -3.95, 33.2, 0, 2), ('case_tall', -5.3, 28.5, 90, 1)], 'wings'); things([('rack', 7.35, 28.4, 90), ('case_low', 7.3, 33.2, 90)], 0, col='box', room='wings'); things([('towels', 7.35, 28.4, 0, 1.04), ('waterpack', 7.3, 33.1, 5, .43), ('coil_big', -4.2, 28.6, 0)], 0, room='wings')
light('wing_a', 'point', 6.7, 3.2, 31.5, 'running', 110, 6000, 5, room='wings', colour=(.12, .25, 1)); light('wing_b', 'point', -4.7, 3.2, 31, 'running', 110, 6000, 5, room='wings', colour=(.12, .25, 1))
for x in (6.6, -4.6): put('batten_stage_work', x, 5.4, 30.6, 90, room='wings', col='none'); light('wing_work', 'point', x, 5.0, 30.6, 'stage_work', 1700, 4300, 7, room='wings')
print('hall'); redraw()
# upstairs: the lounge with a second bar
St.room = 'lounge'; view((-3, BL + 1.65, 10), (6, BL + 1, 7), 17); Plan.sees['hall'] = ['lounge', 'wings', 'mess']; Plan.sees['lounge'] = ['hall', 'wings', 'foyer']; Plan.sees['foyer'] = ['lounge']
with on('lounge', 'E', 8.1): bar_set(4.4, 'oak', 'p_orange', panel='boards', pendy=1.9, pend='globe', taps=2, workers=1, n=5, k=2700, seed=5, foot='steel', rows=1, lum=800)
zone('hallbar', 4.2, 7.7, BL - .1, 6.5, 5.3, 11, 'hall')
with obj('stairwell', room='lounge', col='mesh'): railing('p_yellow', [(-5.6, 6.62), (-4.34, 6.62), (-4.34, 10.45)], BL, 1.05, 'bars', 1.2)
for x, z in ((-2.4, 7.4), (.2, 8.6), (1.6, 6.6)): put('round_wooden_table_02', x, BL, z, 0, room='lounge'); [put(dyed('eames', p_orange=c), x + .72 * math.cos(a), BL, z + .72 * math.sin(a), math.degrees(-a) + 90 + 0, room='lounge') for a, c in ((.4, 'p_orange'), (2.5, 'p_teal'), (4.4, 'p_yellow'))]
for x, z in ((-2.4, 7.4), (1.6, 6.6)): lamp('globe', x, 6.49, z, 'hall_house', 700, 2700, 6, drop=.95)
put('potted_plant_01', -3.7, BL, 5.8, 0, room='lounge')
print('lounge'); redraw()
# toilets
St.room = 'wc_public'
with on('wc_public', 'E', 13.9): [stall((i - 1.5) * .96 + .3, .96, 1.5, ['p_red', 'p_yellow', 'p_blue', 'p_green'][i], 2.0, 'wc_public', True, False, 4, 50 + i, i == 3) for i in range(4)]
with on('wc_public', 'N', 5.05): urinals(0, 2, .7)
with on('wc_public', 'W', 15.2): basins(0, 2, .7)
for z in (12.4, 15.0): lamp('panel', 5.4, 2.745, z, 'wc', 1300, 4000, 5)
# ================================================================ backstage: the ramp corridor
view((9.4, 1.65, 15), (9.4, 1.6, 30), 17); St.room = 'load'
for z in (16.2, 20.2, 24.4, 29.0, 32.4): put(relit('batten_x', 'load', 3900), 9.45, 3.545, z, 90, room='load', col='none')
for i, z in enumerate((17.4, 23.6, 30.4)): light('load', 'point', 9.45, 3.2, z, 'load', 2000, 3900, 7.5, shadow=i == 1)
with obj('floorpaint', col='none'): [line_on_floor('tape_yellow', [(x, 14.4), (x, 22.6)], .08, .003) for x in (8.55, 10.35)]
with obj('loadwall', col='none', shadow=False):
    sign('stage_l', 8.304, 1.9, 21.6, (1, 0, 0), .5); sign('day', 10.596, 1.62, 17.3, (-1, 0, 0), .22); sign('wifi', 10.596, 1.62, 17.0, (-1, 0, 0), .22); sign('bikes', 8.304, 1.6, 16.2, (1, 0, 0), .34); sign('light', 10.596, 1.5, 14.6, (-1, 0, 0), .24, 2); [sign('old%d' % i, 10.596, 1.75, 19.6 + i * .52, (-1, 0, 0), .44, r) for i, r in ((0, 1), (1, -1), (2, 2), (3, 0), (4, -1))]; stick_wall((8.302, 17), (8.302, 27), 1.25, 2.2, 60, -1, seed=21, scr=6, clump=7)
cases([('case_long', 8.72, 15.6, 90, 1), ('case_cube', 8.68, 24.6 - 5.0, 90, 2)], 'load'); things([('hand_truck', 10.3, 21.4, 90), ('stepladder', 10.35, 15.3, 90), ('extinguisher', 8.55, 18.4, -90)], 0, room='load')
for x, z, y, ry, p in ((9.2, 15.4, 0, 0, 'stand'), (10.3, 16.6, 0, -90, 'lean'), (8.6, 21.0, 0, 90, 'lean'), (9.6, 21.8, 0, 200, 'stand'), (8.65, 32.0, .9, 90, 'lean'), (9.8, 33.0, .9, 210, 'stand')): spot('stairs', x, y, z, ry, p)
# the living room
view((11.2, 1.65, 14.9), (17, 1, 21), 16); St.room = 'living'
with on('living', 'E', 18.2):
    kitchen_line(6.4, True, True, 6)
    with obj('labels', col='none'): [sign('label%d' % k, x, 1.49, -.318, (0, 0, -1), .16) for k, x in ((1, 2.0), (3, 2.55), (2, 1.7))]
    things([('electric_stove', 0, 0, 0)][:0])
with at(14.75, 0, 18.4, 90):                                                   # the island, where everybody stands: bar
    with obj('island', room='living'): box('p_green', 0, 0, 0, 2.6, .9, .8, .006); box('oak', 0, .9, 0, 2.8, .05, 1.0, .012); [box('p_mint', x, .1, -.408, .8, .72, .016, .006) for x in (-.86, 0, .86)]
    things([('espresso', .85, .1, 180), ('mugs', .3, .15, 0), ('mugs', .1, -.05, 90), ('plastic_thermos', -.2, .2, 0), ('bananas', -.7, .1, 20), ('wooden_cutting_board', -.75, -.2, 5), ('baguettes', -1.15, .05, 0), ('potted_plant_04', 1.2, -.2, 0)], .95, room='living')
    for i in range(4): x = -1.0 + i * .66; put('stool_bar', x, 0, -.95, 0, room='living'); spot('bar', x, 0, -.93, 0, 'stool', '', (x, 1.4, 2)); 
    for x in (-.9, .4): spot('bar', x, 0, .92, 180, 'stand', 'coffee beer water snack', (x, 1.4, -2))
    for x in (-.85, 0, .85): put(relit('shade_x', 'bar', 2700), x, 2.6, 0, 0, room='living', col='none')
    light('island', 'spot', -.5, 1.85, 0, 'bar', 800, 2700, 5, (0, -1, 0), angle=130, inner=50, shadow=True); light('island', 'spot', .6, 1.85, 0, 'bar', 800, 2700, 5, (0, -1, 0), angle=130, inner=50)
zone('bar', 13.2, 16.0, -.1, 3, 16.8, 20.0, 'small'); zone('kitchen', 15.9, 17.7, -.1, 3, 14.9, 21.6, 'small')
with at(12.45, 0, 20.2, 0):
    with obj('bigtable', room='living'): box('oak', 0, .71, 0, 2.5, .05, 1.05, .008); [box('p_white', sx * 1.05, 0, sz * .36, .08, .71, .08, .004) for sx in (-1, 1) for sz in (-1, 1)]
    k = 0
    for s in (-1, 1):
        for i in range(4): x = -.93 + i * .62; put(dyed('eames', p_orange=['p_orange', 'p_teal', 'p_yellow', 'p_white', 'p_red'][k % 5]), x, 0, s * .82, 180 if s < 0 else 0, room='living'); spot('resto', x, 0, s * .80, 0 if s < 0 else 180, 'sit'); k += 1
    q = random.Random(2); [put(q.choice(['plate_used', 'plate', 'mug', 'pint', 'bowls', 'jug_01', 'salad']), q.uniform(-1.1, 1.1), .76, q.uniform(-.38, .38), q.uniform(0, 360), col='none', room='living') for _ in range(11)]
with on('living', 'S', 12.05): sofa('sofa_03', 0, -.55, 0, 3, 'resto', .84)
with at(11.62, .36, 15.0): put('cat', 0, 0, 0, 15, room='living', col='none')
sofa('ArmChair_01', 11.35, 16.75, 200 + 60, 1, 'resto', .86); put('coffee_table_round_01', 12.75, 0, 16.35, 0, (.62, .8, .62), room='living'); coffee_mess(12.75, 16.35, .39, 3, 5, .25)
with on('living', 'N', 15.6): buffet(1.8, 3, ('chafe_veg',), coffee=False, menu=False)
sign('menu', 11.35, 1.75, 21.995, (0, 0, -1), .6); sign('cat', 12.25, 1.7, 21.995, (0, 0, -1), .34, -2); sign('day', 14.5, 1.62, 21.995, (0, 0, -1), .22); sign('wifi', 14.85, 1.62, 21.995, (0, 0, -1), .22); sign('evac', 15.3, 1.62, 21.995, (0, 0, -1), .36)
with on('living', 'W', 20.6): hooks(0, 7, 1.7, .16, [('shirt_grey', 1), ('shirt_plain', 3), ('towel_hung', 5)], 'oak')
things([('bowls', 11.15, 14.65, 0, 0, .8), ('potted_plant_02', 13.15, 14.7, 0), ('book_encyclopedia_set_01_3', 12.7, 16.3, 0, .39)], 0, room='living'); None
skylight(12.4, 18.2, 2.2, 1.4, 2.999, .75, 'living', .8); St.room = 'living'
for x, z in ((12.2, 16.2), (12.45, 20.2)): lamp('globe', x, 2.995, z, 'resto', 1100, 2700, 6, drop=.95, shadow=z > 18)
light('kitchenlight', 'point', 16.4, 2.5, 18.2, 'kitchen', 1500, 3500, 5); put(relit('batten_x', 'kitchen', 3500), 16.6, 2.995, 18.2, 90, room='living', col='none')
print('living room'); redraw()
# corridor and the small rooms
view((13.5, 1.65, 22.6), (13.5, 1.4, 33), 17); St.room = 'corridor'
for z in (23.8, 27.4, 31.0): lamp('panel', 13.5, 2.695, z, 'corridor', 1200, 3700, 5, shadow=z < 24)
light('corridor', 'point', 11.8, 3.0, 32.4, 'corridor', 900, 3700, 4.5); put(relit('panel_x', 'corridor', 3700), 11.8, 3.495, 32.4, 0, room='corridor', col='none')
with obj('corwall', col='none', shadow=False):
    [sign(it, 14.096, 1.65, z, (-1, 0, 0), .46, r) for it, z, r in (('old5', 24.6, 1), ('poster1', 25.3, -1), ('old2', 26.0, 1), ('poster4', 28.6, 0), ('old1', 29.3, -1))]; sign('stage_l', 13.5, 1.75, 33.695, (0, 0, -1), .34); stick_wall((14.098, 31.4), (14.098, 33.5), .8, 2.1, 26, 1, seed=61, scr=5, clump=3)
    [box(m, 13.5, .0022, z, 1.18, .0012, .06, 0) for z, m in ((23.4, 'tape_red'), (24.6, 'tape_yellow'), (26.6, 'tape_blue'), (28.5, 'tape_blue'), (30.25, 'tape_blue'), (30.6, 'tape_red'))]
for x, z, ry, p in ((13.9, 24.9, -90, 'lean'), (13.05, 25.6, 90, 'lean'), (13.6, 27.5, 180, 'stand'), (13.9, 29.0, -90, 'lean'), (13.4, 31.6, 200, 'stand'), (13.7, 33.0, 240, 'stand')): spot('corridor', x, 0, z, ry, p)
put('extinguisher', 13.9, 0, 32.0, 90, room='corridor', col='none'); put('exit', 13.5, 2.55, 22.2, 180, room='corridor', col='none')
with on('office', 'W', 23.9): office_set(2.0, 4)
with on('office', 'S', 12.05): put('steel_frame_shelves_01', -.0, 0, -.27, 0, (.95, .9, .85)); things([('printer', -.2, -.28, 0, .45), ('towels', .25, -.28, 90, .45), ('chargers', .1, -.28, 0, 1.12), ('medical_box', -.25, -.28, 0, 1.12), ('gaffer', .35, -.28, 0, 1.12)])
with on('office', 'N', 11.6): put('dining_chair_02', 0, 0, -.55, 170, col='none'); spot('office', 0, 0, -.55, 0 + 180, 'sit', 'laptop settle')
spot('office', 12.2, 0, 24.3, 230, 'stand'); lamp('panel', 11.75, 2.695, 23.9, 'office', 1700, 3900, 5, shadow=True)
for rm, z, m in (('shower', 26.6, 'cloth_blk'), ('shower2', 28.5, 'cloth_white')):
    St.room = rm
    with on(rm, 'W', z + .2): shower_set(0, 1.0, .95, 'glass' if rm == 'shower' else 'curtain', m)
    with on(rm, 'S' if rm == 'shower2' else 'N', 12.2): hooks(0, 4, 1.7, .2, [('towel_hung', 0), ('towel_hung_b', 2)], 'oak'); put('bench_wood', 0, 0, -.2, 0, (.5, 1, .9))
    lamp('panel', 11.9, 2.595, z, rm, 1100, 3800, 4)
St.room = 'wc_back'
with on('wc_back', 'W', 30.3): put('wc', 0, 0, -.34, 0, col='box'); spot('wc_back', 0, 0, -1.0, 0, 'stand', 'toilet')
with on('wc_back', 'S', 12.2): put('sink', 0, .86, 0, 0, (.75, 1, .7)); put('tap', 0, .86, -.06, 0, (.9, .9, .9), col='none', kind='tap', args=dict(sound='tap', seconds=6, what='tap')); spot('wc_back', 0, 0, -.62, 0, 'stand', 'wash_face')
sign('cat', 11.3, 1.5, 30.896, (0, 0, -1), .26, 3); lamp('panel', 11.75, 2.595, 30.2, 'wc_back', 800, 3800, 3.5)
St.room = 'dressing'; view((14.6, 1.65, 22.5), (17.2, .9, 27), 16)
with on('dressing', 'N', 16.0): mirror_table(0, 2.9, 2)
with on('dressing', 'E', 24.55): sofa('sofa_02', 1.05, -.45, 0, 2, s=.95); sofa('sofa_02', -.95, -.45, 0, 2, s=.95)
sofa('GreenChair_01', 14.75, 25.6, -90, 1, s=.92); sofa('GreenChair_01', 14.75, 24.75, -90, 1, s=.92)
put('CoffeeTable_01', 16.05, 0, 24.6, 90, .62, room='dressing'); coffee_mess(16.05, 24.6, size('CoffeeTable_01')[1] * .62, 6, 6, .25)
with on('dressing', 'S', 16.4): snack_table(0, 1.9, seed=15); put('fridge_small', -1.35, 0, -.32, 0) if False else None
put('fridge_small', 14.62, 0, 26.6, -90, room='dressing'); spot('dressing', 16.0, 0, 23.25, 180, 'stand', 'snack water beer coffee'); spot('dressing', 15.4, 0, 23.15, 180, 'stand', 'water beer snack coffee'); spot('dressing', 15.3, 0, 23.6, 30, 'stand', 'warmup stretch call_home'); spot('dressing', 15.2, 0, 26.0, 160, 'stand')
with obj('drw', col='none', shadow=False): stick_wall((14.252, 24.0), (14.252, 27.3), .9, 2.2, 26, -1, seed=41, scr=5, clump=3); sign('day2', 14.253, 1.6, 24.15, (1, 0, 0), .22); sign('wifi', 14.253, 1.6, 24.45, (1, 0, 0), .2); sign('poster0', 17.696, 1.85, 23.0, (-1, 0, 0), .46, 1)
for z in (23.6, 25.6): lamp('shade', 16.0, 2.695, z, 'dressing', 1200, 2700, 5, shadow=z < 24, drop=.8)
St.room = 'dressing2'
with on('dressing2', 'N', 16.0): snack_table(0, 1.8, seed=21); 
with on('dressing2', 'S', 15.6): mirror_table(0, 2.0, 1, 'dressing2', kind='plain', lum=600, place='dressing2')
with on('dressing2', 'E', 29.8): sofa('sofa_02', .3, -.45, 0, 2, 'dressing2', .95)
things([('fridge_small', 17.35, 31.6, 90), ('case_small', 14.6, 29.2, 90), ('bistro_table', 16.1, 29.9, 0, 0, (.9, .65, .9))], 0, col='box', room='dressing2')
for x, z, ry in ((15.4, 29.2, 40), (15.2, 30.6, 120)): put('chair_cafe2', x, 0, z, ry, room='dressing2', col='none'); spot('dressing2', x, 0, z, ry + 180, 'sit')
spot('dressing2', 15.6, 0, 31.0, 0, 'stand'); spot('dressing2', 14.8, 0, 31.2, 90, 'stand'); lamp('shade', 16.0, 2.695, 29.9, 'dressing2', 1300, 2700, 5.5, shadow=True, drop=.8)
finish_site()
V_ = [((-.6, 1.65, 12), (2.0, 2.4, 30)), ((-4.6, 1.65, 25.6), (6.5, 2.2, 17)), ((3.2, 1.65, 10.4), (-5, 1.7, 7)), ((-3.6, 1.65, 9.8), (7, 1.4, 7.6)), ((-1.6, 1.65, 17.4), (-5.6, 1.3, 13)), ((-3.2, BL + 1.65, 9.6), (6.5, BL + .8, 7.2)), ((1.6, BL + 1.65, 16.6), (1, 1.6, 30)), ((11.2, 1.65, 21.4), (16.8, .9, 16.2)), ((17.0, 1.65, 21.5), (11.2, .9, 15.4)), ((9.45, 1.65, 14.9), (9.45, 1.7, 30)), ((13.5, 1.65, 22.7), (13.5, 1.3, 33)), ((14.6, 1.65, 22.6), (17, .8, 27)), ((0, 1.7, -5), (1.2, 3.4, 5)), ((15, 1.7, 5), (12.4, 1.8, 14)), ((1, 2.55, 32), (1, 2.2, 17)), ((14.6, 1.65, 31.6), (17, .9, 28)), ((5.0, 1.65, 11.6), (6.6, 1.2, 16)), ((11.1, 1.65, 25.2), (12.2, .9, 22.6))]
shots('arnhem', V_)
looks(('work', 690, *V_[0]), ('doors', 1160, *V_[0]), ('work', 690, *V_[1]), ('doors', 1160, *V_[1]), ('doors', 1160, *V_[2]), ('doors', 1160, *V_[3]), ('doors', 1160, *V_[4]), ('doors', 1160, *V_[5]), ('soundcheck', 960, *V_[6]), ('work', 690, *V_[7]), ('work', 690, *V_[8]), ('work', 690, *V_[9]), ('work', 690, *V_[10]), ('doors', 1160, *V_[11]), ('work', 690, *V_[12]), ('doors', 1200, *V_[12]), ('work', 690, *V_[13]), ('show', 1290, *V_[14]), ('work', 690, *V_[15]), ('doors', 1160, *V_[16]), ('work', 690, *V_[17]))
