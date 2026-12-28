"""Lille. What one remembers: the narrow brick street in the drizzle, every house a cousin of the next, and the bakery light at the other side of it."""
from grounds_city import *
def build():
    look((-6, 3, 4), 60, 25, 20); r = random.Random(59)
    # ---- ground: road, two narrow pavements, the yard in old setts, the lane to the loading door
    road(); drop = ((-7.2, -2.8), (.8, 5.6)); kerbs(-62, 62, -2 + .002, 1, drop=drop) if False else None; ZF = -9.1
    pavement(-62, 62, -1.86, 0, walls=(0,)); pavement(-62, 62, ZF, -7.64, walls=(ZF,)); p = P('yard', 'ground', 'Ground', False)
    grid(p, -3, 9, 0, 9, 0, 'g_setts', .6, .6, lambda x, z: (np.clip(nz(x, z, .4, .4, 4) * 1.6 - .5, 0, 1), np.clip(.2 + .5 * nz(x, z, .7, .7, 6) + np.clip(1 - z * 1.5, 0, 1) * 0 + np.clip(z - 8.2, 0, 1) * .6, 0, 1), 0 * x, 0 * x + 1)); grid(p, -7, -3, 0, 40, 0, 'g_tarmac', .7, .7, wet((-60,), .9)); grid(p, 9, 17, 0, 4, .0, 'g_klinker', .8, .5, foot((4,))); solid(-7, 17, -.5, 0, 0, 40, 1); p.done()
    cross(-70, -62); cross(62, 70)
    for x, z in ((-29, -5.2), (4.5, -6.3), (24, -5.4), (-46, -4.6), (45, -5)): put('manhole', x, -.098, z)
    for x in (-26.6, 10.5, 31, -48): put('drain', x, -.122, -2.2)
    # ---- the terrace on our side: behind the bus and right of the yard
    row('a', 0, 1, -62, -7, 'lille', 21, {8: dict(floors=1), 5: 'garage', 9: dict(back=True)}); row('b', 0, 1, 17, 62, 'lille', 33, {2: 'garage', 4: dict(ground='shop', sign_='s_estam', dim=1)})
    # ---- across the road, with the bakery opposite the gate
    row('c', ZF, -1, -62, -1.5, 'lille', 47, {3: 'garage', 7: dict(floors=1), 9: dict(ground='shop', sign_='s_frit_fr', shut=True)}); M, L = face(-1.5, 6.3, ZF, -1); house('bakery', M, L, 'lille', 4, 'shop', 2, 's_boul_fr', 'row_c', roof='gable', awn=((.42, .05, .04), (.8, .77, .68)), around=('key',), painted=0, cols=((.78, .46, .36),)); row('d', ZF, -1, 6.3, 62, 'lille', 55, {1: 'garage', 5: dict(floors=1), 6: dict(ground='shop', sign_='s_auto', shut=True)}); redraw()
    # ---- the ends: a spinning mill with its chimney, a church
    M, L = facex(-46, 46, -70, 1); mill('w', M, L, 4, saw=True); M, L = facex(-46, 46, 70, -1); far_row('e', M, L, 'lille', 71, tops=(6.5, 9.5))
    for x, s in ((-70, -62), (62, 70)):
        for z, sd in ((46, 1), (-46, -1)): M, L = face(x - 6, s + 6, z, sd); far_row('x%d%d' % (x, sd), M, L, 'lille', x + sd, 'far_x', (6, 9))
    for x, sd, z0, z1 in ((-62, -1, 8.5, 46), (62, 1, 8.5, 46), (-62, -1, -46, -17.6), (62, 1, -46, -17.6)): M, L = facex(z0, z1, x, sd); far_row('s%d%d' % (x, z0), M, L, 'lille', int(x + z0), 'far_x', (6, 9))
    p = P('sky', 'sky', shadow=False); chimney(p, -88, 14, 41); chimney(p, 40, 96, 33, 1.1, col=(.5, .32, .28)); church(p, 104, -34, 46, 7, ry=-60); p.box((-92, 9, -12), (14, 18, 20), 'g_brick', col=(.6, .4, .34)); p.done()
    [closed(*q) for q in ((-70, -62, 21.8, 22), (-70, -62, -22, -21.8), (62, 70, 21.8, 22), (62, 70, -22, -21.8))]
    # ---- behind: garden walls, backs of the next street, trees over the walls
    garden_wall('lane', (-7, 8.4), (-7, 40), 2.6); garden_wall('laneend', (-7, 40), (-2.8, 40), 2.6); garden_wall('right', (17.1, 8.5), (17.1, 40), 2.4); earth(-62, -7, 8, 60); earth(17, 62, 8, 60); earth(-7, 17, 40, 60)
    backs('n1', -62, -8, 34, -1, seed=81); backs('n2', -8, 18, 52, -1, seed=82); backs('n3', 18, 62, 32, -1, seed=83)
    for i, (x, z, k) in enumerate(((-12, 17, 'linden'), (-19, 24, 'linden'), (-32, 20, 'young'), (24, 16, 'linden'), (31, 22, 'young'), (-10.5, 29, 'young'), (46, 18, 'linden'), (-44, 22, 'linden'))): put('tree.%s.%d' % (k, i % 3), x, 0, z, i * 71, 1)
    # ---- the front of the yard: a wall with a gate wide enough for people, a double leaf for cars at the lane
    garden_wall('f1', (-3, .13), (1.0, .13), 2.35); garden_wall('f2', (5.4, .13), (9, .13), 2.35); garden_wall('f3', (9, .13), (17, .13), .9); p = P('gate', 'walls')
    for x in (-6.8, -2.95, 1.0, 5.4): p.box((x, 1.35, .13), (.46, 2.7, .46), 'g_brick', col=(.66, .40, .32), off=(0, 0)); p.box((x, 2.75, .13), (.60, .12, .60), 'g_conc'); solid(x - .25, x + .25, 0, 2.7, -.12, .38)
    p.done(); put('gateleaf.2_1.2_1.g', -6.55, 0, .3, -86); put('gateleaf.2_1.2_1.g', -3.2, 0, .3, -95); put('gateleaf.2_1.2_1.g', 1.25, 0, .3, -100); put('gateleaf.2_1.2_1.g', 5.15, 0, .3, -84)
    p = P('paper', 'walls')
    for i, (n, x) in enumerate((('q_atelier', -2.2), ('q_braderie', -1.5), ('p_cendre', -.75), ('p_cendre', -.05), ('q_moth', 6.0), ('p_salt', 6.7), ('q_tin', 7.4), ('p_cendre', 8.1))): sign(p, n, T(x, 1.5 + .02 * (i % 3), .008) @ R('y', 180) @ R('z', (i * 37 % 5 - 2) * .5), 1.05)
    sign(p, 'b_sortie', T(-2.95, 1.6, -.104) @ R('y', 180), .5); sign(p, 'b_chut', T(5.4, 1.75, -.104) @ R('y', 180), .58); sign(p, 'b_livr', T(-6.8, 1.9, -.104) @ R('y', 180), .44); sign(p, 'g_t2', T(12.6, .5, .008) @ R('y', 180), .8); sign(p, 'g_t7', T(-6.88, 1.2, 14) @ R('y', 90), 1.1); sign(p, 'g_p3', T(-6.875, 1.1, 20) @ R('y', 90), 1)
    M, L = facex(0, 8.4, -7, 1); h = H(p, M, 2)
    with h.at(): sign(p, 'g_mural', T(4.3, 3.35, .02), .95)
    p.done(); put('nameplate.r_lille', -7.75, 2.75, -.01, 180); put('nameplate.r_lille', 17.8, 2.75, -.01, 180); put('nameplate.r_lille', -61.2, 2.8, ZF + .01, 0)
    # ---- things in the yard: a table, ash buckets, bicycles, plants in pallets, crates, bulbs on wires
    put('picnic', 6.9, 0, 2.3, 4); put('picnic.1_6', -1.3, 0, 6.6, 82); put('ashbucket', 6.4, .78, 2.4, solid=False); put('ashpost', 8.6, 0, 5.0); put('ashbucket', 8.55, 0, 7.2, solid=False); [put('bin.' + c, x, 0, .78, 180 + a) for c, x, a in (('g', -2.4, 3), ('y', -1.75, -4), ('g', -1.1, 2))]; put('skip.g', -6.0, 0, 37.5, 90); put('skip.k', -6.0, 0, 35.6, 88)
    bikes(10.3, 15.6, 2.5, 8, 90, 3); put('crates.5.r', 8.6, 0, 8.45); put('crates.3.y', 8.15, 0, 8.5, 5); put('crates.2.b', 8.6, 0, 8.05, 8); put('barrel.n', -2.4, 0, 8.4); put('barrel.b', -1.8, 0, 8.5); [put('pallet', -6.45, .0 + .145 * i, 24 + .02 * i, 88 + i) for i in range(5)]; solid(-6.9, -6, 0, .75, 23.3, 24.7); put('v:chairs_stacked', -2.35, 0, 7.5, 90); put('cable.4', -5, 0, 26.4, 90); put('v:hand_truck', -3.4, 0, 25.4, -80); put('v:wooden_ladder_02', -6.8, 0, 30, 90) if False else None
    for i, (x, z, a) in enumerate(((8.45, 3.9, 90), (.2, .62, 0), (6.1, .62, 0), (12.2, .55, 0), (15.6, .55, 0))): put('v:planter_box_01_0', x, 0, z, a); [put('v:shrub_0%d_%d' % (1 + (i + j) % 2, (i + j) % 2), x + (.28 * (j - 1) if a == 0 else 0), .33, z + (.28 * (j - 1) if a else 0), 40 * j + i * 60, .95) for j in range(3)]
    p = P('bulbs', 'bulbs', shadow=False); [fairy(p, a, b, .45) for a, b in (((-2.9, 3.3, 1.2), (8.9, 3.7, 4.6)), ((-2.9, 3.4, 5.0), (8.9, 3.6, 1.0)), ((-2.9, 3.4, 8.7), (8.9, 3.7, 6.4)))]; [p.box((x, 1.75, z), (.07, 3.5, .07), 'g_wood') for x, z in ((-2.9, 1.2), (-2.9, 5.0), (-2.9, 8.7), (8.9, 1.0))]; p.done()
    for x, z in ((.6, 3.0), (5.4, 3.4), (2, 6.6)): light('bulbs', x, 2.95, z, 210, (1, .64, .34), 7, night=True)
    # ---- poles, wires, lamps
    xs = (-19.5, 6.9, -46, 31, 55); [lamp('lamppole_fr', x, -7.8, 0, shadow=i < 2) for i, x in enumerate(xs)]; lamp('lampwall', 1.0, -.1, 180, -1.95, 1800, rng=11); lamp('lampwall', -6.87, 20, 90, -2.1, 1800, rng=11); p = P('wires', 'wires', shadow=False); xs = sorted(xs)
    for a, b in zip([-72] + xs, xs + [72]): [wires(p, (a, 7.42, -7.8 + z), (b, 7.42, -7.8 + z), .55) for z in (-.02, .0)]; wires(p, (a, 7.1, -7.74), (b, 7.0, -7.74), .7, .02)
    for i, x in enumerate(xs): [wires(p, (x, 7.35, -7.8), (x + dx, y, z), .25, .009) for dx, y, z in ((-9, 5.9, -.05), (3, 5.7, -.05), (-6, 5.8, ZF + .05), (8, 5.6, ZF + .05))]
    p.done(draw=False); [put('post.t_nopark.b_sortie' if False else 'post.t_nopark', x, 0, z, a) for x, z, a in ((-7.6, -1.62, 180), (30, -7.95, 0), (-52, -1.6, 180))]; put('post.t_30', 40, 0, -1.65, 180)
    # ---- cars half on the pavement, bins, bollards
    for k, x, c, pl, a in (('hatch', 14.2, 'grey', 'pl_fr0', 0), ('van', 20.6, 'white', 'pl_fr1', 0), ('hatch', 26.6, 'red', 'pl_fr1', 180), ('sedan', 38.8, 'black', 'pl_fr0', 0), ('hatch', -29.6, 'silver', 'pl_fr0', 0), ('hatch', -35.4, 'blue', 'pl_fr1', 0), ('van', -42.5, 'grey', 'pl_fr0', 0), ('hatch', 47, 'silver', 'pl_fr1', 0)): car_at(k, x, -3.0 + r.uniform(-.06, .06), c, pl, a + r.uniform(-1, 1))
    for x, z, c, a in ((-33.4, -.5, 'g', 180), (-34, -.48, 'y', 174), (21.6, -.5, 'g', 182), (34, -.5, 'y', 178), (-12, -8.7, 'g', 2), (-26, -8.72, 'y', -5), (12.8, -8.7, 'g', 0), (13.5, -8.66, 'y', 7)): put('bin.' + c, x, 0, z, a)
    [put('bollard', x, 0, -1.72) for x in (-8.6, -7.55, -2.4, -1.2, 0, 6.2, 7.4, 8.6)]; bikes(-3.6, -2.0, -8.7, 1, 4, 9, rack=False) if False else None; put('cabinet.g', 16.2, 0, -.28, 180); put('bike.2', 8.6, 0, ZF + .42, 2, solid=False); put('cafetable', 7.0, 0, ZF + .55); put('stool', 6.45, 0, ZF + .5); put('stool', 7.55, 0, ZF + .62)
    light('bakery', 2.6, 2.3, ZF + 1.3, 520, (1, .74, .46), 6.5); light('bakery', .4, 2.3, ZF + 1.2, 360, (1, .74, .46), 6)
    # ---- where people stand
    line_up([(2.6, 7.9), (2.6, .6), (3.4, -.9), (16.5, -.9)])
    for x, z, a, q in ((-8.4, -1.0, 170, 'stand'), (-6.0, -.9, 150, 'stand'), (-4.2, -1.3, 200, 'stand'), (-1.0, -.35, 180, 'lean'), (.2, -1.2, 120, 'stand'), (-12.5, -.4, 180, 'lean'), (-18.6, -.8, 180, 'stand'), (7.4, -1.3, -70, 'stand'), (-24.5, -.9, 90, 'stand'), (4.0, -8.3, 0, 'stand')): spot('street', x, z, a, q)
    for x, z, a, q, o in ((8.2, 4.7, -60, 'stand', ''), (7.4, 5.4, 60, 'stand', ''), (7.9, 6.6, 200, 'stand', ''), (8.75, 6.1, -90, 'lean', ''), (6.5, 1.58, 0, 'sit', ''), (7.3, 1.6, 0, 'sit', ''), (6.6, 3.02, 180, 'sit', ''), (7.5, 3.0, 180, 'sit', ''), (-.6, 5.9, -90, 'sit', ''), (-2.0, 7.0, 90, 'sit', ''), (.4, 4.2, 40, 'stand', ''), (-4.0, 26.4, 90, 'stand', 'load unload'), (-5.4, 27.6, 90, 'stand', 'load unload'), (-5.2, 22, 0, 'stand', 'load unload'), (-4.2, 17, 0, 'stand', 'load unload'), (-6.6, 12, 90, 'lean', '')): spot('court', x, z, a, q, o)
    for x, z, a in ((27.5, -.7, 90), (28.6, -.6, -80), (31.2, -.5, 180), (33, -1.2, 40), (28.4, -8.5, 10), (34.6, -8.4, -30), (36.2, -.7, -90)): spot('corner', x, z, a)
    for x, z, a in ((1.7, -8.2, 180), (2.9, -8.35, 180), (4.3, -8.0, 180)): spot('bakery', x, z, a)
    zone('street', -62, 62, ZF, 0); zone('court', -3, 9, 0, 9, room='court'); zone('court', -7, -3, 0, 40, room='court'); zone('corner', 25, 70, ZF, 0); zone('bakery', -.5, 6.3, ZF, -7.4, room='small', quiet=.1); G.probe = [0, 2.2, -4.5, 126, 26, 60]; look((0, 2, 2), 45, 20, 16)
