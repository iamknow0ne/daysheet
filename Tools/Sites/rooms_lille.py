"""La Bulle Café, Lille: a community centre with a stage. What one remembers: the climbing wall beside the stacks, children's drawings all along the way to the dressing room, and the best coffee of the tour."""
view((3, 1.65, 15), (3, 1.2, 30), 18); BRK, BLK_ = 'brick_north', 'block_white'
# ---- plan: the hall (left) and the brick house (right)
room('foyer', -2.7, 5.6, 9.3, 13.8, 0, 2.9, dict(W='block_white', E='p_sky', S='block_white', N='block_yellow'), 'terrazzo', 'ceil_tile', 'dark_grey', None, .55, 'hallbar', 'corridor', ev=.15)
room('wc_public', 5.75, 8.7, 9.3, 13.8, 0, 2.7, 'tile_white', 'tile_floor', 'ceil_white', None, None, .65, 'wc_public', 'small', .3, 'p_sky')
room('hall', -2.7, 8.7, 14.0, 30.7, 0, 4.3, dict(W=BLK_, E=BLK_, S=BLK_, N='blk_plaster'), 'sport', 'woodwool', None, None, .42, '', 'hall', ev=.1)
room('resto', 9.35, 16.7, 4.3, 9.6, 0, 3.0, dict(W='stucco', E='p_mint', S='stucco', N='stucco'), 'tile_cement', 'ceil_white', 'oak', None, .6, 'resto', 'small', ev=.35)
room('corridor', 9.35, 10.75, 9.75, 23.7, 0, 2.8, 'stucco', 'lino_warm', 'ceil_white', None, ('p_sky', 1.15), .55, 'corridor', 'corridor', ev=.2)
room('stairs', 10.9, 11.95, 9.75, 15.2, 0, 5.7, 'stucco', 'lino_warm', 'ceil_white', None, None, .55, 'stairs', 'corridor', ev=.2)
room('kitchen', 12.1, 16.7, 9.75, 15.2, 0, 2.8, dict(W='tile_white', E='tile_white', S='stucco', N='tile_white'), 'tile_red', 'ceil_white', None, None, .62, 'kitchen', 'small', ev=.2)
room('office', 10.9, 16.7, 15.35, 17.9, 0, 2.8, dict(W='white_plaster', E='white_plaster', S='p_yellow', N='white_plaster'), 'lino_grey', 'ceil_tile', 'dark_grey', None, .6, 'office', 'small', .3, 'cream_paint')
room('wc_back', 10.9, 12.9, 18.05, 19.2, 0, 2.6, 'tile_white', 'tile_floor', 'ceil_white', None, None, .6, 'wc_back', 'small', .8, 'cream_paint')
room('shower', 10.9, 13.4, 19.35, 20.9, 0, 2.6, 'tile_green', 'tile_floor', 'ceil_white', None, None, .5, 'shower', 'small', .8, 'cream_paint')
room('dressing', 10.9, 16.7, 21.05, 23.7, 0, 2.8, dict(W='stucco', E='red_brick', S='stucco', N='red_brick'), 'planks', 'ceil_white', 'wood_dark', None, .42, 'dressing', 'small', .4, 'cream_paint')
room('dressing', 13.55, 16.7, 18.05, 21.05, 0, 2.8, dict(W='stucco', E='red_brick', S='stucco'), 'planks', 'ceil_white', 'wood_dark', None, .42, 'dressing', 'small', .4, name='dressing_b')
room('dressing2', 12.1, 16.7, 9.75, 15.2, 3.1, 5.9, dict(W='boards_white', E='boards_white', S='red_brick', N='red_brick'), 'planks', None, 'wood_dark', None, .55, 'dressing2', 'small', .3, 'cream_paint', top=True)
outer(BLK_, 'z', 9, -3, 9, -.15, 5.2, -1, 'front'); outer(BRK, 'x', -3, 9, 31, -.15, 5.2, -1, 'lane'); outer(BRK, 'z', 31, -3, 9, -.15, 5.2, 1, 'back'); outer(BRK, 'x', 9, 24, 31, -.15, 5.2, 1, 'back')
outer(BRK, 'z', 4, 9, 17, -.15, 5.6, -1, 'house'); outer(BRK, 'x', 9, 4, 9, -.15, 5.6, -1, 'house'); outer(BRK, 'x', 9, 9.0, 24, 5.2, 5.6, -1, 'house'); outer(BRK, 'x', 17, 4, 24, -.15, 5.6, 1, 'house'); outer(BRK, 'z', 24, 9, 17, -.15, 5.6, 1, 'house')
hole('z', 21.05, (13.55 + 16.7) / 2, 16.7 - 13.55 + .02, -.01, 2.81, 'hole', bare=True)
# ---- doors
door('public', 'z', 9.15, 3.0, 1.9, 2.25, 0, 'p_blue', double=True, into=-1, maker=gleaf, en='La Bulle Café', fr='La Bulle Café', trim='p_blue', start=0, room='outside')
door('hall', 'z', 13.9, 3.0, 1.8, 2.2, 0, 'p_red', double=True, into=-1, style='port', en='Hall', fr='La salle', trim='p_red', start=1, room='foyer')
door('wc', 'x', 5.675, 10.1, .9, 2.05, 0, 'p_white', into=1, hinge=1, en='Toilets', fr='Toilettes', trim='p_blue', room='foyer', extra=lambda s, w, h: sign('wc', s * w / 2, 1.62, -.023, (0, 0, -1), .34))
door('load', 'x', -2.85, 27.0, 1.9, 2.5, 0, 'galva', double=True, into=-1, style='fire', back='blk_paint', en='Load-in', fr='Quai', trim='dark_grey', room='outside')
door('backstage', 'x', 9.17, 6.0, .94, 2.1, 0, 'green_paint', into=1, hinge=1, back='cream_paint', en='Artists', fr='Artistes', trim='p_white', room='outside', extra=lambda s, w, h: sign('private', s * w / 2, 1.5, .023, (0, 0, 1), .30))
door('canteen', 'z', 9.675, 10.05, .9, 2.05, 0, 'cream_paint', into=1, hinge=0, en='Corridor', fr='Couloir', start=1, room='corridor')
door('kitchen', 'z', 9.675, 12.62, .86, 2.05, 0, 'cream_paint', into=1, hinge=0, style='port', en='Kitchen', fr='Cuisine', room='kitchen', extra=lambda s, w, h: sign('kitchen', s * w / 2, 1.12, -.023, (0, 0, -1), .22))
hole('z', 13.9, -1.62, 1.3, 1.05, 2.05, 'hole', 'oak')                              # a hatch from the bar through to the hall
hole('z', 9.675, 14.55, 2.2, 1.0, 2.0, 'hole', 'steel')
hole('x', 10.825, 10.15, .78, 0, 2.2, 'hole', 'cream_paint')
door('office', 'x', 10.825, 16.4, .88, 2.05, 0, 'p_yellow', into=1, hinge=0, en='Production', fr='Production', start=1, room='corridor', trim='p_white', extra=lambda s, w, h: sign('office', s * w / 2, 1.6, .023, (0, 0, 1), .26))
door('wc_back', 'x', 10.825, 18.65, .8, 2.05, 0, 'p_sky', into=1, hinge=1, lock='wc_back', room='corridor', trim='p_white', extra=lambda s, w, h: (sign('lock', s * w / 2, 1.35, .023, (0, 0, 1), .19, -4), paper('p_both', s * w / 2, 1.7, .023, (0, 0, 1), .13, 0)))
door('shower', 'x', 10.825, 20.0, .8, 2.05, 0, 'p_sky', into=1, hinge=1, lock='shower', room='corridor', trim='p_white', extra=lambda s, w, h: sign('shower', s * w / 2, 1.55, .023, (0, 0, 1), .25))
door('dressing', 'x', 10.825, 22.3, .88, 2.05, 0, 'p_red', into=1, hinge=1, lock='dressing', room='corridor', trim='p_white', extra=lambda s, w, h: (sign('dress1', s * w / 2, 1.6, .023, (0, 0, 1), .27), stick_wall((0, -.0225), (s * w, -.0225), .4, 1.95, 9, -s, seed=31, clump=2)))
door('wing', 'x', 9.02, 22.75, .95, 2.1, 0, 'dark_grey', into=-1, hinge=0, style='fire', back='blk_paint', en='Stage', fr='Scène', room='corridor', extra=lambda s, w, h: sign('stage_l', s * w / 2, 1.6, .025, (0, 0, 1), .27))
door('dressing2', 'x', 12.025, 14.65, .84, 2.0, 3.1, 'p_red', into=1, hinge=1, lock='dressing2', room='stairs', trim='p_white', extra=lambda s, w, h: (sign('dress2', s * w / 2, 1.6, .023, (0, 0, 1), .27), stick_wall((0, -.0225), (s * w, -.0225), .4, 1.95, 14, -s, seed=32, clump=3)))
# ---- windows
window('z', 9.15, -.9, 2.9, 1.0, 2.5, 'p_blue', 4, 2, lit=.8, sill='p_blue'); window('z', 9.15, 4.95, .9, 1.0, 2.5, 'p_blue', 1, 2, lit=.5, sill='p_blue')
for x in (11.0, 14.8): window('z', 4.15, x, 1.5, .95, 2.55, 'p_white', 2, 3, lit=.8, sill='lintel', reveal='stucco')
window('x', 9.17, 8.2, 1.1, .95, 2.4, 'p_white', 2, 3, lit=.5, sill='lintel', reveal='stucco')
for i, x in enumerate((11.0, 14.8)): window('z', 4.0, x, 1.15, 3.7, 5.15, 'p_white', 2, 3, fake=True, blind='curtain_cream' if i else None, sill='lintel', reveal=BRK)
window('x', -2.85, 15.1, 1.5, 2.5, 3.7, 'dark_grey', 3, 2, 'L.sky.40', lit=.35, sill='lintel', reveal=BLK_); window('x', -2.85, 24.4, 1.2, 2.6, 3.7, 'dark_grey', 2, 2, 'L.sky.30', lit=0, sill='lintel', reveal='blk_paint')
for z in (11.6, 14.0, 21.0): window('x', 17.0, z, .9, 1.2 if z > 20 else 1.4, 2.4, 'p_white', 2, 2, fake=True, sill='lintel', reveal=BRK)
raise_walls(); trims(); windows(); print('walls'); redraw()

# ================================================================ outside
flat_roof((-3, 9, 9, 31), 5.0, 'conc', 'slate', .2, .3); pitched_roof((9, 17, 4, 24), 5.6, 8.9, 'tiles_red', .3, 'z', BRK)
St.room = 'outside'
with obj('front_dress', room='outside', layer='Ground'):
    box('sheet_blue', 3, 3.35, 8.955, 12.0, 1.8, .09, .006); box('p_white', 3, 3.28, 8.93, 12.1, .07, .16, .006); box('brick_north', -1.0, -.12, 8.965, 3.9, 1.0, .07, 0); box('brick_north', 6.6, -.12, 8.965, 4.7, 1.0, .07, 0)
    box('p_white', 3, 2.62, 8.2, 3.3, .10, 1.55, .008); box('p_blue', 3, 2.60, 7.44, 3.34, .16, .05, .006); [tube('p_white', [(x, -.02, 7.6), (x, 2.62, 7.6)], .035, 12) for x in (1.5, 4.5)]
    box('conc', 3, -.13, 8.35, 2.6, .125, 1.2, .01)
    for x, y0 in ((-2.85, 0), (8.8, 0)): tube('zinc', [(x, 5.05, 8.86), (x, y0, 8.86)], .045, 12); [box('zinc', x, y, 8.9, .13, .03, .1, .003) for y in (.6, 2.4, 4.3)]
with obj('name', room='outside', col='none'):
    with at(2.1, 3.85, 8.90): letters('LA BULLE', 'bungee', .82, 'p_cream', .06, 'p_orange')
    sign('cafe', 7.15, 4.18, 8.905, (0, 0, -1), 1.75, 5, .012); sign('ears', 5.0, .001, 0, (0, 0, -1), .001)
with obj('board_out', room='outside', col='none'): box('p_blue', 6.6, .95, 8.94, 1.5, 1.15, .05, .006); sign('judo', 6.25, 1.62, 8.912, (0, 0, -1), .55, 1); sign('poster5', 6.95, 1.55, 8.912, (0, 0, -1), .48, -1); sign('kid3', 6.25, 1.17, 8.912, (0, 0, -1), .30, 2)
with obj('house_dress', room='outside', col='none'):
    for x in (11.0, 14.8):
        box('lintel', x, 2.55, 3.965, 1.95, .26, .07, .006); box('lintel', x, 5.15, 3.965, 1.6, .24, .07, .006); [box('lintel', x + s * .84, .95 + j * .54, 3.975, .16 if j % 2 else .26, .27, .05, .004) for s in (-1, 1) for j in range(3)]
    box('lintel', 13, 3.12, 3.97, 8.06, .16, .07, .006); box('stone_base', 13, -.12, 3.965, 8.06, .62, .08, .008); box('stone_base', 8.965, -.12, 6.5, .08, .62, 5.0, .008) if False else None
    lathe('lintel', [(.42, -.04), (.60, -.04), (.60, .03), (.42, .03)], 13, 7.0, 3.97, 32, 'z', 30); lathe('void', [(0, 0), (.44, 0)], 13, 7.0, 3.985, 32, 'z'); [box('p_white', 13, 6.6, 3.965, .035, .8, .03, .003), box('p_white', 13, 6.98, 3.965, .8, .035, .03, .003)]
    tube('zinc', [(9.12, 5.5, 3.88), (9.12, 0, 3.88)], .045, 12); tube('zinc', [(16.88, 5.5, 3.88), (16.88, 0, 3.88)], .045, 12); box('p_blue', 9.5, 2.0, 3.99, .20, .15, .02, .004)
    sign('private', 8.99, 1.75, 5.2, (-1, 0, 0), .30)
St.room = 'court'
with at(9.0, 2.45, 6.0, 90): walllamp('bulkhead', 0, 0, 'court', 1800, 2700, 7, out=.5)
for x in (1.8, 4.2): lamp('panel', x, 2.61, 8.2, 'court', 1600, 3000, 6, drop=.15)
with at(-3.0, 2.95, 27.0, 90): walllamp('bulkhead', 0, 0, 'court', 2600, 3800, 9, out=.5)
for x in (-1.6, 5.9): light('letters', 'spot', x, 5.7, 7.6, 'court', 5200, 3000, 7, (0, -.72, .69), angle=110, inner=40)
with obj('gooseneck', room='outside', col='none'): [(tube('blk_metal', [(x, 5.2, 9.05), (x, 5.75, 8.8), (x, 5.75, 7.9), (x, 5.55, 7.7)], .016, 8, .15), lathe('blk_metal', [(.03, .10), (.06, .08), (.15, 0), (.14, 0), (0, .06)], x, 5.45, 7.66, 18)) for x in (-1.6, 5.9)]
print('outside'); redraw()

# ================================================================ foyer and bar
view((5, 1.65, 12.8), (-2, 1.2, 11), 18); St.room = 'foyer'
with on('foyer', 'W', 11.95):
    bar_set(3.4, 'p_blue', 'oak', panel='boards', back='shelves', backmat='oak', pend='shade', pendy=2.05, seed=4, foot='steel', workers=2, n=7, rows=2, k=2700)
    with obj('bardrinks', col='none'): sign('drinks', 1.05, 2.3, -.03, (0, 0, -1), .62); sign('ears', -.9, 2.32, -.02, (0, 0, -1), .5)
with on('foyer', 'E', 12.6): box_set('box', 1.6)
with on('foyer', 'E', 13.0):
    with obj('boxsign', col='none'): sign('box', .35, 2.2, 0, (0, 0, -1), .9)
with on('foyer', 'N', 4.9):
    with obj('pinfoyer', col='none'): box('cork', -.35, 1.05, -.012, 1.1, 1.1, .02, .003); [sign(k, -.35 + dx, 1.05 + dy, -.024, (0, 0, -1), w, r) for k, dx, dy, w, r in (('judo', -.25, .82, .5, 2), ('kid7', .28, .88, .3, -3), ('poster2', .26, .42, .36, 1), ('kid4', -.3, .28, .3, 4), ('evac', -.22, .50, .30, 0))]
    paper('p_nosmoke', .5, 1.7, 0, (0, 0, -1), .16, 0)
with on('foyer', 'N', 1.35): hooks(0, 6, 1.75, .13, ()); 
with on('foyer', 'S', .55): put('radiator', 1.0, 0, 0, 0, col='box'); put('potted_plant_01', -.35, 0, -.4, 20, .8, col='none')
things([('wooden_display_shelves_01', 5.0, 9.55, 180), ('SchoolChair_01', 1.95, 13.2, 200)], 0, col='box', room='foyer'); things([('book_encyclopedia_set_01_%d' % i, 4.72 + i * .045, 9.5, 90, 1.08) for i in range(8)], 0, room='foyer')
with obj('foyer_hall', col='none'): sign('hall', 3.0, 2.42, 13.8, (0, 0, -1), .75); [sign('poster%d' % i, x, 1.62, 13.8, (0, 0, -1), .48, r) for i, x, r in ((1, 1.62, 1), (0, -.35, -1))]
for x, z in ((1.6, 11.5), (4.2, 11.5)): lamp('panel', x, 2.895, z, 'foyer', 1900, 3500, 7, shadow=x < 3)
put('exit', 3.0, 2.62, 9.36, 180, room='foyer', col='none'); put('extinguisher', 5.35, 0, 9.65, 90, room='foyer', col='none')
guards(3.0, 9.0, -1, 2.6)
# toilets
with on('wc_public', 'N', 7.22): [stall((i - 1) * .95, .95, 1.55, 'p_sky', 2.0, 'wc_public', True, False, 5, 40 + i, i == 2) for i in range(3)]
with on('wc_public', 'E', 10.75): basins(0, 2, .75)
with on('wc_public', 'W', 11.55): urinals(0, 1)
with on('wc_public', 'S', 7.6): put('dryer', -.55, 1.15, 0, 0, col='none'); put('bin', .75, 0, -.25, 0, col='none'); put('radiator', 0, 0, 0, 0, (.7, 1, 1), col='none')
lamp('panel', 7.2, 2.695, 10.9, 'wc', 1500, 4000, 6); lamp('panel', 7.2, 2.695, 13.0, 'wc', 700, 4000, 4)
print('foyer'); redraw()

# ================================================================ the hall
view((5.5, 1.65, 15), (0, 1.3, 28), 17); St.room = 'hall'
stage_set(3.0, 25.1, 8.4, 5.6, .6, 0, 3.1, 4.3, mon_x=7.58, pa=3.75, rear=30.42, stick=16)
S_ = Plan.stage
with obj('wingdeck', room='wings', layer='Ground'):
    plate('blk_ply', [(7.2, 25.1), (8.7, 25.1), (8.7, 30.7), (7.2, 30.7)], .6); quad('blk_ply', (7.2, 0, 25.1), (8.7, 0, 25.1), (8.7, .6, 25.1), (7.2, .6, 25.1), (0, 0, -1)); plate('blk_ply', [(-2.7, 29.7), (-1.2, 29.7), (-1.2, 30.7), (-2.7, 30.7)], .6)
    with at(7.98, 0, 24.2): stair(1.3, 3, .2, .3, 'blk_ply', nose='alu', rails=(1,))
    with at(-1.95, 0, 27.95): ramp(1.44, .6, 1.75, 'blk_ply', rails=())
with obj('passage', col='none'):
    for a, b in (((7.44, 24.95), (7.44, 21.95)), ((7.5, 21.85), (8.05, 21.85)), ((-2.65, 25.0), (-1.25, 25.0))): curtain('velvet', a, b, .02, 3.3, .2, .05, 5, 6); tube('blk_metal', [(a[0], 3.33, a[1]), (b[0], 3.33, b[1])], .02, 10)
    tube('blk_metal', [(8.7, 3.33, 21.85), (7.44, 3.33, 21.85), (7.44, 3.33, 25.1)], .02, 10); sign('private', 7.75, 1.6, 21.77, (0, 0, -1), .3)
with obj('passage_wall'): box('void', 7.44, .02, 23.45, .03, 2.0, 3.0, 0); box('void', -1.95, .02, 25.0, 1.4, 2.0, .03, 0)
with obj('bones', col='none'):                                                  # the steel of 1974
    for z in (16.6, 19.9, 23.2): ibeam('p_cream', -2.7, z, 8.7, z, 4.28, .34, .18); [box('p_cream', x, 0, z, .18, 4.1, .20, .004) for x in (-2.60, 8.60)]
    for x in (-1.0, 6.9): conduit('galva', [(x, 4.2, 14.1), (x, 4.2, 25)], .014, 1.6)
    tube('galva', [(8.35, 3.85, 14.2), (8.35, 3.85, 24.9)], .17, 22); [box('blk_paint', 8.17, 3.80, z, .02, .10, .34, .002) for z in (16, 18.5, 21, 23.5)]; conduit('p_red', [(-2.45, 4.12, 14.1), (-2.45, 4.12, 25)], .024, 1.8)
    face('p_blue', 'x', 8.7, 14.0, 25.0, 0, 1.2, -1, off=.002); face('p_blue', 'x', -2.7, 14.0, 16.0, 0, 1.2, 1, off=.002); face('p_blue', 'z', 14.0, -2.7, -2.3, 0, 1.2, 1, off=.002) if False else None
# the climbing wall
q = random.Random(11); CW0, CW1 = 16.75, 23.05
with obj('climb', layer='Prop', col='mesh'):
    n = 5; w_ = (CW1 - CW0) / n
    for i in range(n):
        for j in range(3): m = ['p_teal', 'ply', 'p_yellow', 'ply', 'p_sky', 'ply', 'p_orange', 'ply', 'p_mint', 'ply', 'ply', 'p_blue', 'p_pink', 'ply', 'p_yellow'][i * 3 + j]; box(m, -2.665, .02 + j * 1.36, CW0 + w_ * (i + .5), .05, 1.35, w_ - .012, .004)
with obj('holds', col='none'):
    for i in range(150):
        y, z = q.uniform(.35, 4.0), q.uniform(CW0 + .15, CW1 - .15); s = q.uniform(.05, .12); c = q.choice(['p_red', 'p_yellow', 'p_green', 'p_blue', 'p_orange', 'p_pink', 'p_white', 'p_grey'])
        with at(-2.64, y, z, 0, (q.uniform(.7, 1.3), q.uniform(.6, 1.2), q.uniform(.8, 1.7)), 0, 0): rbox(c, s * .3, -s * .5, 0, s * .95, s, s * 1.1, s * .42, 3)
    for z in np.arange(CW0 + .2, CW1, .42): [lathe('steel', [(0, 0), (.012, 0), (.010, .004), (0, .005)], -2.638, y, z + (.2 if k % 2 else 0), 6, 'x') for k, y in enumerate(np.arange(.3, 4.0, .34))]
    with at(-2.635, 0, 0): sign('mats', 0, 1.55, 18.35, (1, 0, 0), .55, 2, .004)
    tube('p_red', [(-2.55, 4.05, 19.0), (-2.35, 3.0, 19.05), (-2.42, 1.3, 19.2), (-2.3, .03, 19.6), (-1.9, .02, 19.9), (-2.1, .02, 20.3)], .006, 6, .2)
for i in range(4): put('crashmat', -2.0, .305 * i, 15.35, 90 + jit(2), room='hall')
put('crashmat', -2.03, 0, 21.9, 90, room='hall')
with on('hall', 'E', 18.0):
    for i in (-1, 0, 1): put('wallbars', i * .98, .02, 0, 0, col='box')
for z in (18.0, 20.65): put('gymbench', 7.95 if z < 19 else 8.2, 0, z, 90, room='hall')
with on('hall', 'S', 3.0): put('hoop', 0, 4.28 - .0, 0, 0, col='none') if False else None
put('hoop', 3.0, 4.22, 14.02, 180, room='hall', col='none', rx=0); put('ball', -1.45, .0, 23.6, 0, room='hall', col='none')
with obj('lines', col='none', shadow=False):
    Z = lambda z: min(z, 25.0)
    for m, x0, x1, z0, z1, w in (('tape_white', -1.7, 7.7, 15.0, 25.05, .05), ('tape_blue', -.6, 6.6, 16.0, 25.05, .05)): line_on_floor(m, [(x0, z1), (x0, z0), (x1, z0), (x1, z1)], w)
    line_on_floor('tape_yellow', [(3 + 3.2 * math.cos(a), 15.0 + 3.2 * math.sin(a)) for a in np.linspace(0, math.pi, 29)], .05, .0026); line_on_floor('tape_red', [(3 + 1.8 * math.cos(a), 21.2 + 1.8 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 33)], .05, .0028); line_on_floor('tape_white', [(-1.7, 21.2), (7.7, 21.2)], .05, .0024)
    line_on_floor('tape_w', [(1.55, 15.3), (1.55, 17.7), (-1.6, 17.7)], .05, .003)
stains([(-2.2, 7.2, 14.5, 24.6)], 26, 5, .003)
with at(-.05, 0, 16.7): foh_set(3.0, 1.9, 0, 'velvet')
with on('hall', 'S', 6.25): merch_set(3.6, lampy=2.6)
with obj('hatch', room='hall', col='box'): box('oak', -1.62, 1.03, 14.02, 1.5, .035, .34, .004); box('galva', -1.62, 2.05, 14.05, 1.42, .2, .2, .01); box('galva', -1.62, 1.86, 14.06, 1.3, .2, .02, .002)
with obj('hallstuff', col='none'): sign('way', 8.695, 2.35, 22.75, (-1, 0, 0), .42); [sign('poster%d' % i, 8.698, 1.75, z, (-1, 0, 0), .5, r) for i, z, r in ((3, 20.05, 1), (4, 20.75, -1), (1, 15.0, 1))]
put('exit', 3.0, 2.42, 14.05, 180, room='hall', col='none'); put('extinguisher', 1.75, 0, 14.25, 180, room='hall', col='none'); put('hosereel', 8.68, 1.4, 21.45, 90, room='hall', col='none')
for z in (15.4, 18.2, 21.6, 24.2):
    for x in (-.4, 3.0, 6.4): put(relit('sports_x', 'hall_work', 4300), x, 4.28, z, 90, room='hall', col='none', shadow=False)
for x, z in ((.6, 16.6), (5.6, 16.6), (.6, 22.6), (5.6, 22.6)): light('hall_work', 'point', x, 3.95, z, 'hall_work', 7000, 4300, 13)
light('hall_work_s', 'spot', 3.0, 4.1, 19.6, 'hall_work', 9000, 4300, 13, (0, -1, .04), angle=155, inner=90, shadow=True)
for i, (a, b) in enumerate((((-2.6, 3.95, 16.7), (8.6, 3.95, 18.4)), ((8.6, 3.95, 18.5), (-2.6, 3.95, 20.4)), ((-2.6, 3.95, 20.5), (8.6, 3.95, 22.4)), ((8.6, 3.95, 22.5), (-2.6, 3.95, 24.4)))):
    with obj('festoon', col='none'): festoon(a, b, 'hall_house', sag=.38, lumen=1000, rng=8, every=.62)
for z in (18.4, 21.4): put(relit('par_x', 'hall_house', 2700), .4, 4.25, z, 90, room='hall', col='none', rx=0, rz=38); light('climb', 'spot', .3, 3.9, z, 'hall_house', 1500, 3000, 6, (-.80, -.58, 0), angle=80, inner=40)
print('hall'); redraw()
for x, z, ry in ((8.3, 25.9, 250), (8.25, 29.3, 260), (7.75, 30.05, 230), (8.35, 28.4, 270)): spot('wings', x, .6, z, ry, 'lean' if z > 28 else 'stand', '', (3, 1.8, 27))
spot('wings', -2.0, .6, 30.2, 100, 'stand', '', (3, 1.8, 27)); spot('wings', 8.2, 0, 23.4, 260, 'stand', '', (3, 1.4, 25))
zone('wings', 7.2, 8.7, -.1, 4.2, 21.85, 30.7, 'hall'); zone('wings', -2.7, -1.2, -.1, 4.2, 25.0, 30.7, 'hall')
cases([('case_long', -2.05, 25.5, 0, 2)], 'wings'); things([('case_lid', 7.9, 30.35, 2, .0), ('rack', 8.35, 30.3, 0)], .6, col='box', room='wings'); things([('towels', 8.3, 30.25, 0, 1.63), ('waterpack', 8.45, 27.0, 90, .6), ('hand_truck', -1.55, 28.0 - 1.0, 60)], 0, room='wings')
with obj('wing_hang', room='wings', col='none'): taped('set0', 8.698, 2.2, 26.4, (-1, 0, 0), .21); sign('day', 8.698, 2.2, 26.8, (-1, 0, 0), .21); stick_wall((8.698, 25.3), (8.698, 30.5), 1.2, 2.6, 26, 1, seed=3, scr=5)
for x, z, y in ((8.66, 28.0, 2.6), (-2.66, 28.6, 2.6)): put('bulkhead_running', x, y, z, 90 if x > 0 else -90, room='wings', col='none')
light('wing_a', 'point', 8.0, 2.7, 27.8, 'running', 110, 6000, 5, room='wings', colour=(.12, .25, 1)); light('wing_b', 'point', -2.0, 2.4, 27.6, 'running', 90, 6000, 4.5, room='wings', colour=(.12, .25, 1)); put('batten_stage_work', -1.95, 4.28, 28.0, 90, room='wings', col='none'); light('wing_work', 'point', -1.95, 3.9, 27.6, 'stage_work', 1300, 4500, 6, room='wings'); put('batten_stage_work', 8.0, 4.28, 28.0, 90, room='wings', col='none'); light('wing_work2', 'point', 8.0, 3.9, 26.6, 'stage_work', 1300, 4500, 6, room='wings')
lk = (3, 1.7, 28); pit_spots(-.6, 6.9, 20.6, 24.3, 20, 0, lk); zone('pit', -2.7, 7.44, -.2, 3, 19.6, 25.1, 'hall'); zone('tiers', -2.7, 8.7, -.2, 3, 14.0, 19.6, 'hall'); zone('tiers', 7.4, 8.7, -.2, 3, 19.6, 21.8, 'hall')
for z in (17.1, 18.0, 18.9): spot('tiers', 7.93, 0, z, -90, 'sit', '', lk)
for z in (19.8, 20.65, 21.5): spot('tiers', 8.18, 0, z, -90, 'sit', '', lk)
for x, z in ((2.2, 15.6), (2.6, 17.0), (3.6, 17.6), (4.6, 17.9), (5.7, 17.7), (-1.5, 18.4), (-.6, 18.6), (.6, 18.7), (1.8, 18.6), (3.0, 19.0), (4.2, 19.2), (5.6, 19.1)): spot('tiers', x, 0, z, jit(12), 'stand', '', lk)
crowd((-2.0, 7.1, 21.6, 24.7, 0, True, 0), (-2.2, 7.2, 18.3, 21.6, 0, False, .35), (2.0, 7.4, 17.2, 18.3, 0, False, .8)); Plan.site.update(crowdDoor=[3.0, 0, 14.6], echo='low'); mess([(-2.2, 7.2, 18, 24.8)], 12)

# ================================================================ the house: canteen, coffee
view((10, 1.65, 9.2), (15.5, 1.0, 5), 17); St.room = 'resto'
with on('resto', 'E', 7.45):
    St.room = 'bar'; bar_set(3.1, 'p_yellow', 'oak', 'bar', 'bar', back='none', pend='globe', pendy=1.75, taps=0, fridge=False, panel='frames', foot=None, n=5, workers=1, h=1.0, gap=.95, only='coffee beer water snack', k=2700, lum=650, backmat='oak')
    things([('espresso', -.35, -.3, 0), ('grinder', .22, -.28, 0), ('mugs', .62, -.28, 0), ('mugs', .9, -.26, 90), ('mugs', -1.0, -.3, 10), ('plastic_thermos', -1.3, -.25, 30)], .90); things([('croissant', .2, -1.85, 20, .06), ('croissant', .32, -1.9, 70, .06), ('wicker_basket_01', .26, -1.87, 0), ('carrot_cake', -.6, -1.85, 0), ('potted_plant_04', 1.35, -1.8, 0)], 1.005)
    with obj('barwall', col='none'): sign('coffee', -.35, 1.72, -.004, (0, 0, -1), .46, -2); sign('menu', .75, 1.95, -.004, (0, 0, -1), .7); sign('kid1', -1.1, 1.75, -.004, (0, 0, -1), .3, 3); box('oak', -1.1, 1.38, -.12, .8, .03, .24, .003)
    things([('mugs', -1.25, -.12, 0), ('potted_plant_04', -.85, -.12, 0)], 1.41)
zone('box', 3.4, 5.6, -.1, 2.7, 11.4, 13.8, 'small'); zone('bar', 13.4, 16.7, -.1, 3, 5.9, 9.2, 'small'); St.room = 'resto'
with on('resto', 'S', 12.9): buffet(3.5, 2, ('chafe_veg', 'chafe_dal'), menu=False)
SCH = ['school_chair_red', 'school_chair_blue', 'school_chair_green', 'school_chair_yellow', 'SchoolChair_01']
dining(11.05, 7.2, 90, 6, 'foldtable', chairs=SCH, seed=1); dining(13.0, 7.2, 90, 6, 'foldtable', chairs=SCH, seed=2); dining(15.75, 5.0, 180, 1, 'round_wooden_table_02', chairs=['chair_cafe', 'chair_cafe2'], seed=3)
with on('resto', 'N', 14.55):
    with obj('hatchtop'): box('steel', 0, .97, -.1, 2.4, .035, .5, .004)
    things([('stockpot', -.6, 0, 0), ('plates', .3, .02, 0), ('jug_01', .75, -.05, 30)], 1.005)
with on('resto', 'W', 7.1): hooks(0, 8, 1.35, .15, [('shirt_grey', 1), ('towel_hung', 5)], 'p_yellow')
with obj('resto_kids', col='none'): [sign('kid%d' % (i % 12), 9.352, 1.85 + .23 * (i % 2), 6.75 + (i // 2) * .34, (1, 0, 0), .26, jit(4)) for i in range(4)]; [sign('kid%d' % (i + 4), 10.75 + i * .33, 2.35, 9.598, (0, 0, -1), .27, jit(4)) for i in range(3)]; sign('evac', 11.1, 1.6, 9.598, (0, 0, -1), .34); sign('wifi', 11.55, 1.6, 9.598, (0, 0, -1), .22)
for x, z in ((11.05, 7.2), (13.0, 7.2), (15.4, 5.1)): lamp('globe', x, 2.995, z, 'resto', 1300, 2800, 6, drop=.95, shadow=x < 12)
put('radiator', 11.0, .05, 4.32, 180, room='resto', col='none')
print('canteen'); redraw()

# ================================================================ kitchen, corridor, stairs
view((12.6, 1.65, 14.6), (16, 1, 10.5), 17); St.room = 'kitchen'
with on('kitchen', 'E', 12.9): kitchen_line(4.4, True, True, 3)
with on('kitchen', 'N', 13.9): put('kit_table', .6, 0, -.4, 0, (1.2, 1, 1)); things([('plates', .2, -.35, 0), ('wicker_basket_01', .9, -.4, 0), ('salad', .55, -.45, 0), ('tart', 1.2, -.4, 0)], .91); put('steel_frame_shelves_01', -.95, 0, -.3, 0, (.95, .85, .9)); things([('cardboard_box_01_0', -1.15, -.3, 5, .42), ('stockpot', -.7, -.3, 0, .42), ('multi_cleaner_5_litre', -1.2, -.3, 0, 1.05), ('waterpack', -.8, -.3, 0, 1.05)])
with on('kitchen', 'W', 11.9): put('sink', -.3, .86, 0, 0, (1.3, 1, 1.1)); put('tap', -.3, .86, -.08, 0, col='none', kind='tap', args=dict(sound='tap', seconds=6, what='tap')); put('trolley', .8, 0, -.4, 0); things([('plates', .6, -.4, 0, .885), ('bowls', 1.0, -.4, 0, .885), ('mugs', .8, -.4, 0, .545)])
for z in (11.4, 13.7): lamp('batten', 14.2, 2.795, z, 'kitchen', 2100, 4000, 6.5, shadow=z < 12)
spot('kitchen', 14.6, 0, 10.35, 180, 'stand', '', (14.5, 1.2, 8)); St.room = 'corridor'
with obj('kids', col='none', shadow=False):                                      # low on the wall, where children reach
    k = 0
    for ax_, u0, u1 in (('W', 11.0, 21.9), ('E', 11.3, 15.8)):
        u = u0
        while u < u1:
            c = (9.352, 1, 0, 0) if ax_ == 'W' else (10.748, -1, 0, 0); sign('kid%d' % (k * 5 % 12), c[0], 1.42 + .10 * math.sin(k * 2.1), u, (c[1], 0, 0), .28, 5 * math.sin(k * 3.3), .002 + .0006 * (k % 3)); k += 1; u += .36 + .06 * (k % 3)
    stick_wall((9.35, 21.0), (9.35, 23.6), .9, 2.3, 22, -1, seed=21, scr=4, clump=3); sign('day', 9.352, 1.62, 22.15 - .0, (1, 0, 0), .21) ; sign('stage_l', 9.352, 2.12, 21.5, (1, 0, 0), .26); sign('cater', 10.05, 2.35, 23.698, (0, 0, -1), .3); sign('poster2', 10.05, 1.55, 23.698, (0, 0, -1), .5, 1)
with on('corridor', 'W', 13.0):
    with obj('pegs', col='none'): box('oak', 0, 1.02, -.012, 3.2, .10, .024, .004); [tube(['p_red', 'p_blue', 'p_green', 'p_yellow'][i % 4], [(-1.5 + i * .2, 1.07, -.02), (-1.5 + i * .2, 1.06, -.07), (-1.5 + i * .2, 1.10, -.08)], .009, 7, .02) for i in range(16)]
    put('gymbench', 0, 0, -.17, 0, (1.1, 1, 1)); put('shirt_grey', -.9, 1.06, -.09, 0, (.6, .7, 1.2), col='none')
things([('case_cube', 10.4, 21.25 - .15, 90), ('crate_red', 9.62, 17.4, 90), ('crate_yellow', 9.62, 17.4, 86, .285)], 0, col='box', room='corridor'); put('extinguisher', 9.6, 0, 16.2, -90, room='corridor', col='none'); put('exit', 10.05, 2.62, 9.80, 180, room='corridor', col='none')
for z in (11.6, 14.6, 17.6, 20.6, 22.9): put(relit('batten_x', 'corridor', 3800), 10.05, 2.795, z, 90, room='corridor', col='none', shadow=False)
for i, z in enumerate((12.0, 16.6, 21.3)): light('corridor', 'point', 10.05, 2.5, z, 'corridor', 1500, 3800, 6, room='corridor', shadow=i == 1)
for x, z, ry, p in ((9.62, 12.4, 90, 'sit'), (9.62, 13.4, 90, 'sit'), (10.45, 13.0, -90, 'lean'), (9.65, 18.3, 90, 'lean'), (10.2, 19.3, 200, 'stand'), (9.7, 21.6, 60, 'stand'), (10.3, 23.2, 200, 'stand')): spot('corridor', x, 0, z, ry, p)
St.room = 'stairs'
with at(11.425, 0, 10.62): stair(1.05, 16, .19375, .2175, 'planks', 'stucco', 'steel', rails=(1,), rail='p_blue')
with obj('landing', layer='Ground'): plate('planks', [(10.9, 14.1), (11.95, 14.1), (11.95, 15.2), (10.9, 15.2)], 3.1); quad('stucco', (10.9, 0, 14.1), (11.95, 0, 14.1), (11.95, 3.1, 14.1), (10.9, 3.1, 14.1), (0, 0, 1))
with obj('stairpics', col='none'): [sign(k, 10.902, y, z, (1, 0, 0), w) for k, y, z, w in (('poster0', 2.6, 11.4, .5), ('kid9', 3.4, 12.4, .32), ('poster4', 4.2, 13.4, .5))]; sign('dress2', 10.902, 1.65, 10.3, (1, 0, 0), .25)
lamp('globe', 11.4, 5.69, 12.6, 'stairs', 1300, 2900, 6, drop=.9)
for x, z, y, ry, p in ((11.4, 10.2, 0, 180, 'stand'), (11.2, 14.7, 3.1, 180, 'lean'), (11.62, 14.45, 3.1, 200, 'stand')): spot('stairs', x, y, z, ry, p)
for i in (3, 7): spot('stairs', 11.3, .19375 * i, 10.62 + .2175 * i + .02, 180, 'sit')
print('kitchen, corridor'); redraw()

# ================================================================ office, wet rooms, dressing rooms
view((11.3, 1.65, 17.4), (16, 1, 15.6), 17); St.room = 'office'
with on('office', 'S', 14.0): office_set(2.0, 3)
with on('office', 'E', 16.7): put('foldtable', 0, 0, -.42, 0, (.9, 1, .85)); things([('printer', .45, -.42, 0), ('chargers', -.35, -.3, 0), ('binder_notebook', 0, -.5, 10), ('medical_box', -.4, -.6, 5)], .75); put('chair_cafe', 0, 0, -1.12, 170, col='none'); spot('office', 0, 0, -1.1, 0, 'sit', 'laptop settle')
with on('office', 'N', 12.6): put('sofa_02', 0, 0, -.45, 0, .85); put('drawer_cabinet', 1.75, 0, -.27, 0, (.8, .85, .85)); things([('ball', 1.5, -.27, 0, 1.6), ('wicker_basket_01', 1.95, -.27, 0, 1.6)])
with obj('officewall', col='none'): sign('judo', 13.9 - 1.6, 1.8, 17.898, (0, 0, -1), .4, 1); sign('kid11', 11.55, 1.75, 17.898, (0, 0, -1), .3, -2); put_ = 0
spot('office', 12.4, 0, 16.75, 180, 'stand'); lamp('panel', 13.0, 2.795, 16.6, 'office', 1500, 3900, 5.5, shadow=True); lamp('panel', 15.4, 2.795, 16.6, 'office', 900, 3900, 5); put('wall_clock', 14.95, 2.3, 15.38, 180, room='office', col='none')
St.room = 'wc_back'
with on('wc_back', 'E', 18.62): put('wc', 0, 0, -.34, 0, col='box'); put('paperroll', .55, .8, -.5, 90, (.8, .8, .8), col='none'); spot('wc_back', 0, 0, -1.0, 0, 'stand', 'toilet')
with on('wc_back', 'S', 11.95): put('sink', 0, .86, 0, 0, (.75, 1, .7)); put('tap', 0, .86, -.06, 0, (.9, .9, .9), col='none', kind='tap', args=dict(sound='tap', seconds=6, what='tap')); spot('wc_back', .15, 0, -.62, 0, 'stand', 'wash_face')
with obj('wcb', col='none'): stick_wall((10.92, 19.198), (12.88, 19.198), 1.0, 2.3, 30, -1, seed=81, scr=12, clump=3); box('mirror', 11.95, 1.25, 18.058, .45, .6, .01, .001); sign('kid2', 12.898, 1.5, 18.9, (-1, 0, 0), .26, 3)
lamp('bulb', 11.8, 2.595, 18.6, 'wc_back', 800, 2900, 3.5, drop=.6)
St.room = 'shower'
with on('shower', 'E', 20.12): shower_set(0, 1.1, .95, 'curtain', 'cloth_white')
with on('shower', 'S', 11.7): put('bench_wood', .1, 0, -.22, 0, (.75, 1, 1)); hooks(0, 5, 1.7, .2, [('towel_hung', 0), ('towel_hung_b', 1), ('towel_hung', 3)], 'oak')
with on('shower', 'N', 12.5): put('boiler', -.75, 1.42, -.30, 0, col='none'); 
with obj('sh_notes', col='none'): sign('tilt', 12.35, 1.75, 20.898, (0, 0, -1), .30, -2); box('mirror', 11.35, 1.25, 20.892, .5, .7, .01, .001)
put('towels', 11.55, .45, 19.57, 0, room='shower', col='none'); put('plastic_broom', 13.2, 0, 19.5, 40, room='shower', col='none'); lamp('bulkhead', 12.0, 2.55, 20.15, 'shower', 1000, 3800, 4, light_=False) if False else lamp('batten', 11.9, 2.595, 20.1, 'shower', 1200, 3800, 4)
St.room = 'dressing'; view((11.3, 1.65, 23.3), (16, .9, 19), 16)
with on('dressing', 'N', 15.05): mirror_table(0, 2.9, 2)
with on('dressing', 'N', 12.2): snack_table(0, 1.9, seed=5)
put('fridge_small', 13.38, 0, 23.38, 0, room='dressing'); sofa('sofa_03', 14.75, 18.62, 180, 3, s=.86); sofa('ArmChair_01', 16.15, 19.95, 90, 1, s=.88); sofa('sofa_02', 12.0, 21.5, 180, 2, s=.92)
put('CoffeeTable_01', 15.0, 0, 20.0, 8, .72, room='dressing'); coffee_mess(15.0, 20.0, size('CoffeeTable_01')[1] * .72, 4)
with on('dressing', 'E', 21.6): rail_set(0, -.36, 4)
with obj('dress_wall', col='none', shadow=False):
    stick_wall((13.6, 21.052 - 3.0), (16.6, 21.052 - 3.0), 1.2, 2.4, 22, 1, seed=41, scr=7, clump=3); sign('day2', 13.552, 1.62, 20.4, (1, 0, 0), .21); taped('set1', 13.554, 1.6, 20.05, (1, 0, 0), .2); [sign('poster%d' % i, 13.552, 1.7, z, (1, 0, 0), .5, r) for i, z, r in ((5, 19.0, 1), (3, 18.4, -2))]; sign('kid5', 13.3, 1.75, 21.052, (0, 0, 1), .3, -3); sign('wifi', 12.95, 1.72, 21.052, (0, 0, 1), .22)
    conduit('galva', [(10.95, 2.7, 23.6), (16.6, 2.7, 23.6)], .012); box('p_cream', 13.6, 2.62, 21.05, .14, .18, .14, 0)
    ibeam('p_cream', 13.55, 21.05, 16.7, 21.05, 2.8, .18, .12)
for x, z in ((13.0, 22.4), (15.2, 20.0)): put(relit('pendant_x', 'dressing', 2700), x, 1.90, z, 0, room='dressing', col='none', shadow=False); light('dressing', 'point', x, 1.82, z, 'dressing', 1400, 2700, 5.5, shadow=x > 14)
for x, z, ry, o in ((11.9, 22.55, 0, 'snack water beer coffee'), (12.7, 22.5, 0, 'water beer snack coffee'), (14.2, 21.9, 200, ''), (13.4, 22.4, 160, 'warmup stretch call_home')): spot('dressing', x, 0, z, ry, 'stand', o)
things([('case_small', 16.4, 22.85, 90), ('coil', 13.9, 21.4, 0), ('throw_pillows_01', 14.1, 18.75, 185, .36), ('bin', 11.2, 22.9 - .1, 0)], 0, room='dressing')
# upstairs
St.room = 'dressing2'; view((12.6, 4.7, 14.6), (16, 4, 10.5), 16); Y2 = 3.1
with obj('attic', layer='Ground', col='none'):
    n = (-(5.9 - 4.45), -(16.7 - 14.4), 0); quad('boards_white', (16.7, 4.45, 9.75), (16.7, 4.45, 15.2), (14.4, 5.9, 15.2), (14.4, 5.9, 9.75), n, [(9.75, 0), (15.2, 0), (15.2, 2.72), (9.75, 2.72)]); plate('boards_white', [(12.1, 9.75), (14.4, 9.75), (14.4, 15.2), (12.1, 15.2)], 5.899, False)
    for z in (10.9, 12.5, 14.1): beam('timber_dark', (16.75, 4.38, z), (14.4, 5.84, z), .14, .16); beam('timber_dark', (14.45, 5.82, z), (12.1, 5.82, z), .14, .16)
    beam('timber_dark', (14.4, 5.80, 9.75), (14.4, 5.80, 15.2), .16, .18)
with obj('skylight', col='none'): M_ = T(15.62, 5.08, 13.3, 0, 1, 0, 0); quad('L.sky.55', (16.05, 4.845, 12.8), (16.05, 4.845, 13.8), (15.05, 5.475, 13.8), (15.05, 5.475, 12.8), (-1.45, -2.3, 0)); [beam('p_white', a, b, .07, .05) for a, b in (((16.05, 4.84, 12.8), (15.05, 5.47, 12.8)), ((16.05, 4.84, 13.8), (15.05, 5.47, 13.8)), ((16.05, 4.84, 12.8), (16.05, 4.84, 13.8)), ((15.05, 5.47, 12.8), (15.05, 5.47, 13.8)))]
Plan.panes.append(dict(p=[15.4, 5.0, 13.3], d=[-.53, -.85, 0], size=[1.0, 1.1], share=.9, room='dressing2', area=1.1))
with on('dressing2', 'E', 12.5): sofa('sofa_02', 1.4, -.55, 0, 2, 'dressing2', .95); sofa('GreenChair_01', -.2, -.7, -10, 1, 'dressing2', .95); put('gallinera_table', .75, 0, -1.55, 15, col='none'); coffee_mess(.75, -1.55, .49, 7, 4, .2)
with on('dressing2', 'S', 13.6): snack_table(-.4, 1.5, seed=8); put('fridge_small', .75, 0, -.32, 0, col='box'); hooks(1.0, 5, 1.75, .18, [('shirt_plain', 1), ('towel_hung_b', 3)])
with on('dressing2', 'N', 13.7): mirror_table(.2, 2.0, 1, 'dressing2', kind='plain', lum=600, place='dressing2')
things([('school_chair_red', 13.0, 11.9, 120), ('case_tall', 16.3, 14.75, 90), ('school_chair_blue', 13.4, 13.2, 60), ('trashbag_0', 12.5, 10.2, 30)], Y2, col='box', room='dressing2')
with obj('d2wall', col='none', shadow=False): stick_wall((12.102, 10.0), (12.102, 14.0), Y2 + .8, Y2 + 2.3, 40, -1, seed=51, scr=9, clump=4); [sign('poster%d' % i, 12.102, Y2 + 1.7, z, (1, 0, 0), .5, r) for i, z, r in ((1, 11.0, 2), (4, 12.6, -1))]
for z in (11.2, 13.6): lamp('bulb', 13.6, 5.72, z, 'dressing2', 900, 2700, 5.5, drop=.65)
for x, z, ry, p in ((13.1, 11.85, 120, 'sit'), (13.5, 13.15, 60, 'sit'), (14.2, 11.6, 90, 'stand'), (13.0, 14.3, 180, 'stand')): spot('dressing2', x, Y2, z, ry, p)
finish_site()
V_ = [((3, 1.65, 15.0), (3, 1.4, 30)), ((6.6, 1.65, 24.0), (-1.5, 1.4, 17)), ((4.8, 1.65, 13.2), (-2.5, 1.1, 10.6)), ((14.4, 1.65, 9.2), (10.6, .9, 5.2)), ((10.05, 1.65, 10.2), (10.05, 1.3, 23)), ((11.4, 1.65, 23.2), (15.6, .9, 19.4)), ((12.6, 4.75, 14.5), (15.8, 3.7, 10.6)), ((13.0, 1.65, 14.6), (16, 1.1, 10.4)), ((3, 1.7, -3), (4.5, 2.7, 9)), ((3, 2.25, 29.5), (3, 1.2, 15)), ((11.4, 1.65, 17.5), (16, .9, 15.6)), ((7.8, 1.65, 9.7), (7.0, 1.2, 13.5))]
shots('lille', V_)
looks(('work', 690, (3, 1.65, 15.0), (3, 1.4, 30)), ('work', 690, (6.6, 1.65, 24.0), (-1.5, 1.4, 17)), ('doors', 1150, (6.8, 1.65, 15.6), (0, 1.5, 25)), ('doors', 1150, (4.8, 1.65, 13.2), (-2.5, 1.1, 10.6)), ('work', 690, (14.2, 1.65, 9.2), (10.6, .9, 5.2)), ('work', 690, (10.6, 1.65, 5.0), (16.2, 1.1, 8.0)), ('work', 690, (10.05, 1.65, 10.2), (10.05, 1.3, 23)), ('doors', 1150, (11.4, 1.65, 23.2), (15.6, .9, 19.4)),
    ('work', 690, (12.6, 4.75, 14.5), (15.8, 3.7, 10.6)), ('work', 690, (13.0, 1.65, 14.6), (16, 1.1, 10.4)), ('work', 690, (3, 1.7, -4), (4.5, 2.7, 9)), ('doors', 1190, (3, 1.7, -4), (4.5, 2.7, 9)), ('show', 1290, (3, 2.25, 29.5), (3, 1.2, 15)), ('work', 690, (11.4, 1.65, 17.5), (16, .9, 15.6)), ('doors', 1150, (7.8, 1.65, 9.7), (7.0, 1.2, 13.5)), ('work', 690, (12.7, 1.65, 19.6), (12.6, 1.2, 20.9)), ('show', 1290, (3, 1.65, 17), (3, 1.7, 30)), ('work', 690, (8.0, 2.25, 29.9), (2, 1.2, 24)))
