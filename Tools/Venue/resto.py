"""Venue: upstairs. The restaurant, its bar, crew catering along the wall, and the kitchen behind."""
module('resto'); St.room = 'resto'; X0, X1, Z0, Z1, C = 8.36, 21.0, 2.2, 15.9, 3.4; view((9, 1.65, 9.6), (18, 1.2, 8), 18)
with obj('room', layer='Ground'):
    room_box(X0, X1, Z0, Z1, 0, C, dict(S='cream_plaster', N='red_brick', E='cream_plaster'), 'planks', 'ceil_white', dict(E=[(5.0 - Z0, 5.95 - Z0, 0, 2.1), (6.9 - Z0, 8.5 - Z0, 1.02, 1.95)]), base='wood_dark', reveal='steel'); plate('tile_cement', [(12.3, 12.55), (X1, 12.55), (X1, Z1), (12.3, Z1)], .002)
    quad('cream_plaster', (X0, 0, Z0), (X0, 0, 5.0), (X0, C, 5.0), (X0, C, Z0), (1, 0, 0)); quad('cream_plaster', (X0, 0, 15.0), (X0, 0, Z1), (X0, C, Z1), (X0, C, 15.0), (1, 0, 0)); quad('cream_plaster', (X0, 3.12, 5), (X0, 3.12, 15), (X0, C, 15), (X0, C, 5), (1, 0, 0)); quad('cream_plaster', (8.12, 3.12, 5), (8.36, 3.12, 5), (8.36, 3.12, 15), (8.12, 3.12, 15), (0, -1, 0)); quad('facade_grey', (8.12, 3.12, 5), (8.12, 3.12, 15), (8.12, 3.5, 15), (8.12, 3.5, 5), (-1, 0, 0))
    box('conc', 8.24, 0, 7.0, .24, .42, 4.0, .006); box('conc', 8.24, 0, 13.0, .24, .42, 4.0, .006); box('conc', 8.24, -.05, 10, .24, .062, 2.0, .004)
with obj('glazing'):
    fr_ = 'green_paint'; gx = 8.24
    for a, b, y0 in ((5.0, 9.05, .42), (10.95, 15.0, .42)):
        n = 4; s = (b - a) / n
        for i in range(n + 1): box(fr_, gx, y0, a + s * i, .07, 3.12 - y0, .055, .004)
        for y in (y0, 2.32, 3.06): box(fr_, gx, y, (a + b) / 2, .065, .06, b - a, .004)
        [box(fr_, gx, 1.35, a + s * (i + .5), .045, .025, s, .003) for i in range(n)]
        for sd in (-1, 1): quad('glass', (gx + sd * .004, y0, a), (gx + sd * .004, y0, b), (gx + sd * .004, 3.12, b), (gx + sd * .004, 3.12, a), (sd, 0, 0))
    box(fr_, gx, 2.20, 10, .07, .07, 1.9, .004); box(fr_, gx, 3.06, 10, .065, .06, 1.9, .004); box(fr_, gx, 2.27, 10, .05, .8, .04, .003); [quad('glass', (gx + sd * .004, 2.27, 9.05), (gx + sd * .004, 2.27, 10.95), (gx + sd * .004, 3.06, 10.95), (gx + sd * .004, 3.06, 9.05), (sd, 0, 0)) for sd in (-1, 1)]
def gl(s, w, h):
    for sz in (-1, 1): quad('glass', (s * .10, .42, sz * .004), (s * (w - .10), .42, sz * .004), (s * (w - .10), h - .12, sz * .004), (s * .10, h - .12, sz * .004), (0, 0, sz))
for nm, z, s, o in (('resto_l', 9.09, 1, 100), ('resto_r', 10.91, -1, -100)):       # glass doors: a frame, not a slab
    w, h = .90, 2.18
    with obj('door_' + nm, col='mesh', layer='Use', kind='door', args=dict(open=o, en='Restaurant', fr='Restaurant', auto=True, start=0, lock=''), pivot=(gx, 0, z, -90)):
        for x in (.045, w - .045): box(fr_, s * x, .006, 0, .09, h - .01, .045, .004)
        for y, hh in ((.006, .42), (h - .12, .11), (1.12, .05)): box(fr_, s * w / 2, y, 0, w - .1, hh, .045, .004)
        gl(s, w, h); [tube('brass', [(s * (w - .06), .95, sz * .022), (s * (w - .06), .95, sz * .07), (s * (w - .06), 1.35, sz * .07), (s * (w - .06), 1.35, sz * .022)], .011, 10, .02) for sz in (-1, 1)]
with obj('letters', col='none'): card('scrawl', 'resto', (8.20, 2.72, 7.0), (-1, 0, 0), 1.7, 0, lift=.0); card('posters', 'menu', (8.215, 1.62, 11.4), (-1, 0, 0), .42, 0, lift=.0)
with obj('bones', col='none'):
    [ibeam('cream_paint', X0, z, X1, z, C, .20, .14) for z in (4.6, 8.2, 11.8)]; [lathe('green_paint', [(0, 0), (.13, 0), (.13, .05), (.09, .12), (.075, .3), (.065, 2.7), (.075, 2.75), (.12, 3.0), (.15, 3.18), (.15, 3.2)], x, 0, z, 22, sharp=30) for x in (12.4, 16.8) for z in (8.2, 11.8)]
    for x, m, r in ((10.3, 'galva', .15),): tube(m, [(x, C - .36, 2.3), (x, C - .36, 15.8)], r, 24)
    box('wood_dark', (X0 + X1) / 2, 1.12, Z0 + .012, X1 - X0, .05, .03, .005); box('green_paint', (X0 + X1) / 2, .1, Z0 + .006, X1 - X0, 1.02, .014, 0)
with obj('cols'): [box('green_paint', x, 0, z, .2, 1.8, .2, 0) for x in (12.4, 16.8) for z in (8.2, 11.8)] if False else [lathe('green_paint', [(.09, .13), (.075, 1.8)], x, 0, z, 12) for x in (12.4, 16.8) for z in (8.2, 11.8)]
print('room'); redraw()

# ------ the bar
St.room = 'bar'; view((14, 1.65, 11), (17, 1.1, 15.5), 18)
with obj('bar'):
    box('wood_dark', 16.0, 0, 13.75, 7.0, 1.03, .56, .004, front='tile_green'); box('wood_counter', 16.0, 1.03, 13.70, 7.2, .055, .78, .012); box('wood_dark', 12.78, 0, 14.4, .56, 1.03, .75, .004); box('wood_counter', 12.78, 1.03, 14.45, .74, .055, .75, .012); tube('brass', [(12.5, .2, 13.36), (19.5, .2, 13.36)], .02, 12); [tube('brass', [(x, .2, 13.36), (x, .12, 13.48)], .009, 8) for x in np.arange(12.8, 19.6, 1.1)]
    box('wood_dark', 16.4, 0, 15.62, 7.4, .92, .5, .004); box('steel', 16.4, .92, 15.62, 7.4, .035, .52, .004)
    for y in (1.42, 1.82, 2.22): box('oak', 16.9, y, 15.74, 5.6, .035, .28, .004)
    [box('blk_metal', x, .95, 15.76, .03, 1.45, .24, .003) for x in (14.1, 15.5, 16.9, 18.3, 19.7)]; box('mirror', 16.9, 1.0, 15.885, 5.6, 1.4, .01, .001)
with obj('bottles', col='none'):
    for i, x in enumerate((14.8, 16.2, 17.6, 19.0)):
        with at(x, 0, 15.70): rowof(['spirit', 'spirit2', 'spirit3', 'wine'], 1.3, 0, 1.455, .092, i); rowof(['wine', 'spirit3', 'spirit'], 1.3, 0, 1.855, .092, i + 9); rowof(['wine', 'spirit2'], 1.3, 0, 2.255, .1, i + 20); rowof(['spirit3', 'spirit2', 'spirit'], 1.2, -.08, 1.455, .12, i + 30)
for x in (14.8, 16.2, 17.6): put('fridge_bar', x, .0, 15.34, 0, (1, 1, .3), col='none') if False else None
yb = 1.087
for n, x, y, z, ry in (('espresso', 14.0, .955, 15.6, 0), ('grinder', 14.62, .955, 15.6, 0), ('taps', 17.6, yb, 13.78, 180), ('till', 19.0, yb, 13.9, 180), ('CashRegister_01', 0, -50, 0, 0), ('mugs', 13.3, yb, 13.7, 0), ('mugs', 13.62, yb, 13.74, 90), ('plastic_thermos', 13.95, yb, 13.7, 30), ('wicker_basket_01', 14.6, yb, 13.7, 0), ('croissant', 14.52, yb + .05, 13.68, 20), ('croissant', 14.66, yb + .05, 13.72, 70), ('croissant', 14.60, yb + .09, 13.66, 140), ('carrot_cake', 15.3, yb, 13.7, 0), ('jug_01', 15.8, yb, 13.75, 40), ('cups', 18.3, yb, 13.95, 0), ('cups', 18.4, yb, 13.9, 0), ('pint', 16.6, yb, 13.55, 0), ('beer', 16.75, yb, 13.62, 0), ('food_lime_01', 18.6, yb, 13.62, 0), ('lemon', 18.68, yb, 13.66, 0), ('potted_plant_04', 12.75, yb, 14.5, 0), ('cardreader', 18.75, yb, 13.52, 0), ('tart', 13.1, .955, 15.6, 0), ('fridge_tall', 20.65, 0, 15.5, 0), ('crate_red', 20.6, 0, 14.5, 0)):
    if y > -20: put(n, x, y, z, ry, col='box' if n == 'fridge_tall' else 'none')
with obj('bar_cards', col='none'): card('posters', 'drinks', (13.1, 2.0, Z1), (0, 0, -1), .72, 0, lift=.02); box('wood_dark', 13.1, 1.52, Z1 - .01, .78, .97, .02, .004); stick_wall((19.9, Z1), (20.9, Z1), 1.9, 2.9, 12, -1, seed=301, clump=1)
for i, x in enumerate((13.4, 14.5, 15.6, 16.7, 17.8, 18.9)): put('stool_bar', x, 0, 12.92, 0, col='box'); spot('bar', x, 0, 12.90, 0, 'stool', '', (x, 1.5, 15))
for x in (12.6, 14.0, 15.05, 19.4): spot('bar', x, 0, 12.75, 8, 'stand', 'coffee beer water snack', (x, 1.4, 14.6))
spot('bar', 15.2, 0, 14.65, 180, 'work', 'pour', (15.2, 1.5, 12.8)); spot('bar', 17.8, 0, 14.65, 180, 'work', 'pour', (17.8, 1.5, 12.8))
for x in (13.6, 15.4, 17.2, 19.0): put('pendant_bar', x, 1.95, 13.65, 0, (1, 1.45, 1), col='none')
for x in (14.4, 18.0): light('bar_%d' % x, 'spot', x, 2.0, 13.65, 'bar', 700, 2500, 4.5, (0, -1, 0), angle=140, inner=60)
light('barback2', 'point', 16.6, 2.7, 15.0, 'bar', 420, 2600, 5); zone('bar', 12.3, X1, -.1, C, 12.2, Z1, 'small')
print('bar'); redraw()

# ------ catering
St.room = 'resto'; view((15, 1.65, 5.6), (12.6, .9, 2.4), 18); yt = .765
for i, x in enumerate((10.7, 12.6, 14.5, 16.4)): put('foldtable', x, 0, 2.75, 0); put('cloth_white', x, 0, 2.75, 0, col='none')
for n, x, z, ry in (('urn', 10.1, 2.85, 0), ('urn', 10.5, 2.87, 5), ('mugs', 10.85, 2.68, 0), ('mugs', 11.2, 2.72, 0), ('plastic_thermos', 11.35, 2.95, 40), ('jug_01', 10.85, 2.98, 130), ('plates', 11.85, 2.75, 0), ('plates', 12.15, 2.80, 0), ('bowls', 12.0, 3.0, 0), ('cutlery', 12.45, 2.62, 0), ('salad', 12.9, 2.70, 0), ('bowl_couscous', 13.25, 2.78, 0), ('chafe_rice', 13.85, 2.75, 0), ('chafe_dal', 14.5, 2.75, 0), ('chafe_chicken', 15.15, 2.75, 0), ('chafe_veg', 15.8, 2.75, 0), ('baguettes', 16.35, 2.82, 0), ('wooden_cutting_board', 16.7, 2.68, 5), ('CheeseBox_01', 16.65, 2.95, 10), ('tart', 17.05, 2.75, 0), ('wooden_bowl_01', 17.05, 3.02, 0), ('food_apple_01', 17.0, 3.0, 0), ('food_apple_01', 17.1, 3.04, 50), ('bananas', 12.62, 2.98, 30), ('waterpack', 9.95, 2.62, 90)): put(n, x, yt + (.05 if n == 'food_apple_01' else 0), z, ry, col='none')
with obj('cater', col='none'):
    for x, t in ((13.85, 'VEGAN'), (14.5, ''), (15.15, ''), (15.8, '')): 
        with at(x, yt, 2.43, rx=18): box('card', 0, 0, 0, .10, .06, .002, 0)
    card('posters', 'menu', (12.6, 1.98, Z0), (0, 0, 1), .86, 0, lift=.03); box('wood_dark', 12.6, 1.40, Z0 + .012, .92, 1.17, .024, .005); [card('posters', 'poster%d' % i, (x, 1.98, Z0), (0, 0, 1), .62, 0, lift=.026) for i, x in ((2, 9.6), (5, 15.4), (3, 17.6), (6, 18.6))]; [box('blk_metal', x, 1.52, Z0 + .010, .66, .92, .02, .003) for x in (9.6, 15.4, 17.6, 18.6)]
    for i, (z, k) in enumerate(((2.9, 0), (3.7, 4), (4.4, 7))): card('posters', 'poster%d' % k, (X1, 1.9, z), (-1, 0, 0), .52, 0, lift=.02)
for n, x, z, ry in (('metal_trash_can_0', 18.0, 2.65, 0), ('metal_trash_can_1', 9.2, 2.65, 0)): put(n, x, 0, z, ry)
q = random.Random(31); CH = ['chair_cafe', 'chair_cafe', 'chair_cafe2', 'chair_cafe3', 'painted_wooden_chair_01', 'painted_wooden_chair_02', 'dining_chair_02', 'SchoolChair_01', 'chair_cafe']; ns = 0
for x, z, big, ry in ((9.95, 6.0, 1, 90), (9.95, 8.4, 1, 90), (9.95, 12.4, 1, 90), (9.95, 14.4, 0, 0), (12.6, 5.6, 1, 0), (12.9, 9.8, 1, 0), (15.4, 5.7, 0, 0), (15.3, 8.1, 1, 0), (18.0, 5.6, 1, 0), (18.6, 8.3, 1, 90), (16.2, 10.4, 0, 45), (19.4, 10.7, 0, 0)):
    put('table4' if big else 'table2', x, 0, z, ry); seats = [(-.33, -.62, 0), (.33, -.62, 0), (-.33, .62, 180), (.33, .62, 180)] if big else [(0, -.60, 0), (0, .60, 180)]
    with at(x, 0, z, ry):
        for sx, sz, a in seats:
            k = q.random(); sx += q.uniform(-.05, .05); sz += q.uniform(-.03, .10) * (1 if sz > 0 else -1); put(q.choice(CH), sx, 0, sz, a + 180 + q.uniform(-14, 14), 1, col='box'); ns < 34 and spot('resto', sx, 0, sz * .97, a, 'sit', '', (sx * .5, 1.2, -sz)); ns += 1
        items = [('mug', .2, .1), ('plate_used', -.3, -.18), ('pint', .02, -.15), ('jug_01', 0, .02)] if big else [('mug', .12, .08), ('wine', -.05, .02)]
        for n, dx, dz in q.sample(items, 2): put(n, dx, .762, dz, q.uniform(0, 360), col='none')
for x, z, ry in ((11.9, 3.75, 180), (13.8, 3.75, 180), (15.2, 3.75, 180), (10.4, 3.75, 180), (16.7, 3.8, 175), (11.6, 7.3, 30)): spot('resto', x, 0, z, ry, 'stand', 'breakfast lunch dinner coffee snack hang meeting', (x, .9, 2.6))
for n, x, z, s in (('potted_plant_01', 8.8, 2.8, 1.25), ('potted_plant_02', 8.85, 15.3, 1.1), ('potted_plant_01', 20.5, 11.9, 1.2)): put(n, x, 0, z, 40, s, col='none')
put('painted_wooden_cabinet', 20.6, 0, 3.4, 90); put('boombox', 20.6, 1.18, 3.4, 90, col='none') if 'boombox' in LIB else None; put('radiator', X1 - .05, 0, 10.0, 90, col='box'); put('dartboard', X1 - .02, 1.73, 9.9 + 1.4, 90, col='none')
for x, z in ((9.95, 6.0), (9.95, 8.4), (9.95, 12.4), (12.6, 5.6), (12.9, 9.8), (15.3, 8.1), (18.0, 5.6), (18.6, 8.3), (15.4, 5.7)): put('pendant_resto', x, 1.72, z, 0, (1, 1.85, 1), col='none')
for x, z, sd in ((9.95, 7.2, False), (9.95, 13.0, False), (12.7, 5.6, False), (13.6, 9.0, True), (18.2, 6.8, False)): light('resto_%d_%d' % (x, z), 'point', x, 1.95, z, 'resto', 760, 2650, 6.5, shadow=False)
for x in (11.4, 14.8): light('cater_%d' % x, 'spot', x, 3.1, 3.8, 'resto', 1100, 2800, 5, (0, -.92, -.45), angle=95, inner=50)
zone('resto', 8.2, X1, -.1, C, Z0, Z1, 'small')
print('catering'); redraw()

# ------ kitchen
St.room = 'kitchen'; KX0, KX1, KZ0, KZ1, KC = 21.16, 25.9, 4.0, 12.0, 3.0; view((21.6, 1.65, 11.6), (25, 1, 6), 18)
with obj('kitchen', layer='Ground'): room_box(KX0, KX1, KZ0, KZ1, 0, KC, 'tile_white', 'tile_red', 'ceil_white', dict(W=[(5.0 - KZ0, 5.95 - KZ0, 0, 2.1), (6.9 - KZ0, 8.5 - KZ0, 1.02, 1.95)]), reveal='steel')
put('range', 25.45, 0, 7.2, 90); put('range', 25.45, 0, 8.2, 90); put('hood', 25.4, 2.0, 7.7, 90, col='none'); put('fridge_steel', 24.9, 0, 11.55, 0); put('kit_table', 23.3, 0, 7.4, 90); put('kit_table', 23.3, 0, 8.85, 90); put('kit_table', 25.5, 0, 5.3, 90); put('kit_table', 21.6, 0, 7.7, -90, (1.15, 1, .75)); put('steel_frame_shelves_01', 22.4, 0, 11.65, 0) if 'steel_frame_shelves_01' in LIB else None
with obj('kit_fix', col='none'):
    box('steel', 25.7, 1.5, 5.3, .34, .025, 1.7, .003); box('steel', 23.3, .0, 4.35, 1.7, .9, .65, .006); [box('blk_metal', x, .87, 4.33, .5, .035, .42, .004) for x in (22.95, 23.65)]; tube('chrome', [(23.3, .9, 4.12), (23.3, 1.3, 4.12), (23.3, 1.3, 4.34), (23.3, 1.18, 4.36)], .012, 10, .07); box('steel', 21.35, 2.0, 7.7, .3, .025, 1.8, .003); [tube('steel', [(23.3, 2.0, z), (23.3, KC, z)], .010, 8) for z in (6.8, 9.4)]; tube('steel', [(23.3, 2.0, 6.8), (23.3, 2.0, 9.4)], .014, 8); [tube('steel', [(23.3, 2.0, z), (23.3, 1.93, z), (23.33, 1.91, z)], .004, 6, .01) for z in np.arange(7.0, 9.4, .3)]; paper('p_nosmoke', KX0, 1.8, 6.5, (1, 0, 0), .15, 0); taped('rider', KX0 + .002, 1.6, 9.2, (1, 0, 0), .2); taped('day', KX0 + .002, 1.6, 9.5, (1, 0, 0), .21)
for n, x, y, z, ry in (('stockpot', 25.4, .925, 7.05, 0), ('stockpot', 25.45, .925, 8.1, 40), ('pan', 25.35, .925, 7.42, 200), ('pan', 25.35, .925, 8.42, 160), ('wooden_cutting_board', 23.2, .90, 7.2, 80), ('yellow_onion', 23.25, .94, 7.1, 0), ('yellow_onion', 23.4, .90, 6.95, 90), ('food_lime_01', 23.4, .90, 7.6, 0), ('salad', 23.3, .90, 8.6, 0), ('bowls', 23.2, .90, 9.2, 0), ('plates', 21.55, .90, 7.2, 0), ('plates', 21.55, .90, 7.6, 0), ('plate', 21.6, .90, 8.1, 0), ('plate', 21.6, .912, 8.1, 0), ('bowl_couscous', 23.45, .90, 8.05, 0), ('hamburger_buns', 25.45, .90, 5.0, 0), ('baguettes', 25.5, .90, 5.6, 0), ('pot_enamel_01', 25.7, 1.525, 5.0, 0), ('brass_pot_01', 25.7, 1.525, 5.4, 0), ('jug_01', 25.7, 1.525, 5.75, 0), ('mugs', 21.35, 2.025, 7.2, 90), ('mugs', 21.35, 2.025, 7.6, 90), ('plastic_crate_02', 24.2, 0, 4.4, 0), ('plastic_crate_03', 22.0, 0, 11.4, 90), ('trashbag', 21.7, 0, 4.5, 0), ('metal_trash_can_0', 22.1, 0, 4.45, 0), ('multi_cleaner_5_litre', 24.2, 0, 4.3, 0), ('wall_clock', 25.87, 2.4, 10.2, 90), ('korean_fire_extinguisher_01', 21.35, 0, 6.35, -90)): put(n, x, y, z, ry, col='none')
for z in (6.2, 9.6): put('batten_kitchen', 23.3, KC, z, 0, col='none'); light('kit_%d' % z, 'point', 23.3, KC - .28, z, 'kitchen', 2400, 4500, 6.5)
spot('kitchen', 24.55, 0, 7.6, 90, 'work', 'cook', (25.6, 1.1, 7.6)); spot('kitchen', 22.55, 0, 7.4, 90, 'work', 'cook'); spot('kitchen', 23.3, 0, 5.15, 180, 'work', ''); zone('kitchen', KX0, KX1, -.1, KC, KZ0, KZ1, 'small')
leaf('kitchen', 21.08, 0, 5.03, -90, .89, 2.08, 'steel', 'port', 95, en='Kitchen', fr='Cuisine')
finish(); write_mats()
snap('r0', (9.0, 1.65, 10.0), (17, 1.2, 6.5), 15); snap('r1', (14.6, 1.65, 10.9), (16.6, 1.3, 15.2), 16); snap('r2', (14.4, 1.65, 5.2), (12.9, 1.0, 2.6), 16); snap('r3', (22.0, 1.65, 11.2), (24.6, .9, 5.5), 15)
