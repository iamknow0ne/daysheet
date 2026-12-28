"""Venue: the hall. A round basement in steps around a pit."""
module('hall'); St.room = 'hall'; look()
view((1, -1.2, 20.5), (1, -3.2, 34), 20)
UP = [-58., -122., 9., -189.]                                                   # the ways down through the steps
DOOR = (-63.5, -52.5); BAR = (-160., -112.); MERCH = (-42., -14.); EXIT = (-186., -174.)

with obj('floor', layer='Ground'):
    pa = [pol(5.2, a) for a in np.linspace(A1, A0, 49)]; pb = [pol(10, a) for a in np.linspace(A0, -207.4, 5)]; pc = [pol(10, a) for a in np.linspace(27.4, A1, 5)]
    poly = pa + pb + [(-7.88, 33.6), (9.88, 33.6)] + pc; tri = tessellate_polygon([[Vector((x, z, 0)) for x, z in poly]]); V = np.array([(x, PIT, z) for x, z in poly]); St.geo.add('pit_floor', V, np.tile((0, 1, 0), (len(V), 1)), np.stack([(V[:, 0] + 5) / 12, (V[:, 2] - 23.5) / 10.5], 1), [list(t) for t in tri])
    ring('floor_hall', 8.5 + .012, 10, A0, A1, RING); ring('floor_hall', 10, 12.9, *BAR, RING); ring('floor_hall', 10, 12.6, *MERCH, RING); ring('floor_hall', 10, 10.35, *DOOR, RING, step=2); ring('floor_hall', 10, 10.4, *EXIT, RING)
with obj('steps', layer='Ground'):
    for r0, r1, y0, y1 in ((8.5, 8.512, T3, RING), (7.4, 8.5, T2, T3), (6.3, 7.4, T1, T2), (5.2, 6.3, PIT, T1)): tier('blk_ply', 'blk_ply', 'worn_edge', r0, r1, A0, A1, y0, y1, 3, .014, False)
    for a, q in ((A0, -1), (A1, 1)):
        for r0, r1, y1 in ((8.5, 10, RING), (7.4, 8.5, T3), (6.3, 7.4, T2), (5.2, 6.3, T1)): quad('blk_ply', pol(r0, a, PIT), pol(r1, a, PIT), pol(r1, a, y1), pol(r0, a, y1), (-math.sin(rad(a)) * q, 0, math.cos(rad(a)) * q))
    for a in UP:                                                                # half steps, with worn white tape
        for r0, lo in ((8.5, T3), (7.4, T2), (6.3, T1), (5.2, PIT)):
            da = math.degrees(.62 / r0); tier('blk_ply', 'blk_paint', 'worn_edge', r0 - .30, r0 + .01, a - da, a + da, lo, lo + .175, 2, .012)
            ring('tape_w', r0 - .285, r0 - .255, a - da + .3, a + da - .3, lo + .1757, step=2); ring('tape_w', r0 + .016, r0 + .046, a - da + .3, a + da - .3, lo + .3507, step=2)
print('floor and steps'); redraw()

with obj('walls', layer='Ground'):
    H = [(*DOOR, RING, -.70), (*BAR, RING, -.62), (*MERCH, RING, -.62), (*EXIT, RING, -.85)]
    cwall('blk_brick', 10, A0, A1, RING, CEIL, H, 3, True, .30, 'blk_plaster'); cwall('blk_brick', 10, -207.4, A0, PIT, CEIL, (), 3); cwall('blk_brick', 10, A1, 27.4, PIT, CEIL, (), 3)
    for (a0, a1), r1, m, ym in ((BAR, 12.9, 'red_brick', -.45), (MERCH, 12.6, 'blk_plaster', -.45)):
        cwall(m, r1, a0, a1, RING, ym, (), 3); ring('conc_dark', 9.98, r1, a0, a1, ym, False)
        for a, q in ((a0, 1), (a1, -1)): quad(m, pol(10, a, RING), pol(r1, a, RING), pol(r1, a, ym), pol(10, a, ym), (-math.sin(rad(a)) * q, 0, math.cos(rad(a)) * q))
    cwall('blk_plaster', 10.4, *EXIT, RING, -.85); plate('conc_dark', [(-10.5, 18.2), (12.5, 18.2), (12.5, 39.4), (-10.5, 39.4)], CEIL, False)
with obj('skirt', col='none'):
    for a0, a1 in ((A0, EXIT[0]), (EXIT[1], BAR[0]), (BAR[1], DOOR[0]), (DOOR[1], MERCH[0]), (MERCH[1], A1)): cwall('blk_gloss', 9.985, a0, a1, RING, RING + .14, (), 3); ring('blk_gloss', 9.985, 10, a0, a1, RING + .14)
print('walls'); redraw()

COL = [-38., -142., -3., -177.]
with obj('iron'):                                                               # cast columns and the steel they carry
    for a in COL:
        x, z = pol(8.28, a); lathe('blk_metal', [(0, 0), (.17, 0), (.17, .05), (.135, .09), (.12, .20), (.105, .24), (.092, .30), (.085, 1.6), (.082, 2.9), (.095, 2.95), (.10, 3.0), (.09, 3.05), (.12, 3.16), (.17, 3.26), (.17, 3.30)], x, T3, z, 24, sharp=30); box('blk_metal', x, -.05 - .02, z, .36, .03, .36, .004)
    for z, x0, x1 in ((23.9, -8.2, 10.2), (28.6, -9.2, 11.1), (33.35, -8.2, 10.2)): ibeam('blk_metal', x0, z, x1, z, .30, .34, .20)
    for x in np.arange(-7.6, 10, 1.7): c = math.sqrt(max(0, 100 - (x - 1) ** 2)); ibeam('blk_metal', x, max(19, 29 - c), x, 39.2, CEIL, .18, .11, .010)
def duct(x0, z0, x1, z1, y, r, mat='galva'):
    L = math.hypot(x1 - x0, z1 - z0); tube(mat, [(x0, y, z0), (x1, y, z1)], r, 28); n = int(L / 1.2)
    for i in range(n + 1):
        t = (i + .02) / (n + .04)
        with at(x0 + (x1 - x0) * t, y, z0 + (z1 - z0) * t, math.degrees(math.atan2(x1 - x0, z1 - z0))): lathe(mat, [(r, -.015), (r + .012, -.015), (r + .012, .015), (r, .015)], 0, 0, 0, 28, 'z', 30)
with obj('above', col='none'):
    for x in (-4.9, 6.9):
        duct(x, 21.6, x, 32.9, -.17, .24)
        for z in (23.4, 26.2, 29.4, 31.6): s = 1 if x < 0 else -1; box('blk_metal', x + s * .215, -.36, z, .16, .10, .50, .006, ry=0); [box('blk_paint', x + s * .30, -.345, z - .2 + i * .05, .004, .07, .012, .001) for i in range(9)]
        [tube('galva', [(x + s * .25, -.42, z), (x + s * .25, .32, z)], .004, 5) for z in np.arange(22, 33, 1.8) for s in (-1, 1)]; [box('galva', x, -.425, z, .52, .012, .03, .001) for z in np.arange(22, 33, 1.8)]
    duct(-4.9, 21.9, 6.9, 21.9, -.17, .20)
    for x, m, r in ((-2.2, 'red_paint', .024), (4.3, 'red_paint', .024), (-2.45, 'blk_paint', .03), (8.6, 'grey_paint', .045)): conduit(m, [(x, .22, 20.2), (x, .22, 33.2)], r, 2.2)
    for x in (-2.2, 4.3): [(cyl('brass', x, .12, z, .012, .08, 10), cyl('brass', x, .11, z, .028, .006, 14, .001)) for z in np.arange(21, 33, 2.6)]
    box('galva', .35, -.10, 28, .34, .012, 11, .002); [box('galva', .35 + s * .17, -.10, 28, .010, .07, 11, .001) for s in (-1, 1)]; [box('galva', .35, -.10, z, .36, .018, .03, .002) for z in np.arange(23, 33.5, .6)]; [tube('galva', [(.35 + s * .18, -.10, z), (.35 + s * .18, .32, z)], .004, 5) for z in np.arange(23.3, 33.5, 2) for s in (-1, 1)]
    q = random.Random(3)
    for i in range(11): x = .22 + i * .026; r = q.choice([.006, .008, .011]); cable([(x + q.uniform(-.02, .02), -.08 + r + q.uniform(0, .02), z) for z in np.arange(22.6, 33.8, 1.2)], r, q.choice(['rubber', 'rubber', 'rubber', 'blue_paint', 'plast_grey']))
    for i in range(4): cable([(.25 + i * .05, -.08, 22.7), (.25 + i * .05, -.16, 21.4), (-.86 + i * .03, -.22 - .03 * i, 21.0), (-.90 + i * .03, -1.6, 20.98), (-.90 + i * .03, -3.25, 20.98)], .010)
print('ceiling'); redraw()

with obj('rails', layer='Prop'):
    def post(r, a, y, h=1.0): x, z = pol(r, a); tube('blk_metal', [(x, y, z), (x, y + h, z)], .019, 10); cyl('blk_metal', x, y, z, .045, .008, 14, .002)
    for a0, a1 in ((-181, -166), (-154, -129), (-114, -105), (-75, -66), (-49.5, -5), (-172 + 180, 8.1)):
        if a1 - a0 < 1: continue
        an = np.linspace(a0, a1, max(3, int((a1 - a0) / 4))); tube('blk_metal', [pol(8.6, a, RING + 1.0) for a in an], .021, 12, 0); tube('blk_metal', [pol(8.6, a, RING + .5) for a in an], .012, 8, 0); [post(8.6, a, RING) for a in np.linspace(a0, a1, max(2, round((a1 - a0) / 12) + 1))]
    for a in UP:
        for s in (-1,):
            b = lambda r: a + s * math.degrees(.68 / r); P = [(8.75, RING), (7.95, T3), (6.85, T2), (5.75, T1), (4.75, PIT)]; tube('blk_metal', [pol(8.95, b(8.95), RING + .55), pol(8.95, b(8.95), RING + .94), pol(8.7, b(8.7), RING + .94), pol(4.9, b(4.9), PIT + 1.05), pol(4.75, b(4.75), PIT + .94), pol(4.75, b(4.75), PIT)], .021, 12, .06); [post(r, b(r), y, h) for r, y, h in ((8.75, RING, .93), (6.85, T2, .97))]
with obj('steplights', col='none'):
    for a in UP:
        for r, y in ((8.5, T3), (7.4, T2), (6.3, T1), (5.2, PIT)): x, z = pol(r - .006, a + math.degrees(.74 / r)); St_put(LIB['steplight'], x, y + .24, z, face_in(a))

# --------------------------------------------------------------- what hangs on the walls
with obj('panels', col='none'):
    for a in (-104, -96.5, -89, -81.5, -74, -168.5, -9, -2, 5, -192):
        x, z = pol(9.95, a)
        with at(x, 0, z, face_in(a)): box('blk_paint', 0, -2.02, -.02, 1.22, 2.02 if a not in (-9,) else 1.9, .07, .005); box('fabric_blk', 0, -1.98, -.045, 1.14, 1.94 if a not in (-9,) else 1.82, .07, .018)
    for a in np.arange(-203, 26, 8.2):
        if any(h[0] - 3 < a < h[1] + 3 for h in (BAR, MERCH, DOOR, EXIT)): continue
        x, z = pol(9.95, a)
        with at(x, .06, z, face_in(a)): box('fabric_blk', 0, 0, -.03, 1.30, .40, .10, .02)
for a in (-206, -200, 24, 26): pass
for a, y in ((-108, -1.15), (-70, -1.15), (-46.5, -1.15), (-10.5, -.5), (-170.5, -.5), (12, -1.15), (-193, -.4)): put('bulkhead_hall_house', *pol(9.98, a, y), face_in(a), col='none'); light('house_%d' % a, 'point', *pol(9.72, a, y), 'hall_house', 1500, 2300, 7.5)
with obj('wallstuff', col='none'):
    for a, it, w, y in ((-109.2, 'poster0', .60, -1.95), (-68.5, 'poster3', .60, -1.95), (-65.2, 'evac', .42, -1.5), (-65.2, 'p_nosmoke', .16, -1.13), (-45, 'p_ears', .18, -1.35), (-45, 'poster5', .5, -1.95), (-12, 'poster6', .5, -1.9)):
        x, z = pol(9.99, a); n = (-math.cos(rad(a)), 0, -math.sin(rad(a))); (card('posters' if it.startswith('poster') else 'papers', it, (x, y, z), n, w, jit(1.5), lift=.012))
    q = random.Random(5)
    for i in range(46):                                                         # the edges of doors and bays collect stickers
        a = q.choice([-64.6, -51.4, -43.0, -13.2, -111, -161, -173, -187]) + q.uniform(-.9, .9); y = q.gauss(-1.7, .35); x, z = pol(9.985, a); card('stickers', q.choice(STICK), (x, y, z), (-math.cos(rad(a)), 0, -math.sin(rad(a))), q.uniform(.07, .16), q.gauss(0, 10), lift=.004 + .0004 * (i % 7))
    for i in range(8): x, z = pol(9.985, -190.5 + i * .3); 
    for a in (-111.0, 14.5): x, z = pol(9.9, a); St_put(LIB['hosereel'], x, -1.75, z, face_in(a)) if a > 0 else None
for a, y in ((-50.6, RING), (-172.5, RING), (-162.2, RING)): put('korean_fire_extinguisher_01', *pol(9.80, a, y + .0), face_in(a), col='none')
for a, y in ((-58, -.52), (-180, -.66), (22.5, -1.55)): put('exit', *pol(9.93, a, y), face_in(a), col='none')

# --------------------------------------------------------------- the bar
b0, b1 = -157., -118.
with obj('bar'):
    cwall('tile_green', 10.18, b0, b1, RING, RING + 1.04, (), 2, True); cwall('wood_dark', 10.72, b0, b1, RING, RING + 1.04, (), 2, False)
    for a, q in ((b0, -1), (b1, 1)): quad('wood_dark', pol(10.18, a, RING), pol(10.72, a, RING), pol(10.72, a, RING + 1.04), pol(10.18, a, RING + 1.04), (-math.sin(rad(a)) * q, 0, math.cos(rad(a)) * q))
    an = np.linspace(b0 - .4, b1 + .4, 40); y = RING + 1.04
    for i in range(len(an) - 1):                                                # one thick top with round edges
        for r0, r1, yy, n in ((10.03, 10.80, y + .055, 1), (10.03, 10.80, y, -1)): St.geo.add('wood_counter', [pol(r0, an[i], yy), pol(r1, an[i], yy), pol(r1, an[i + 1], yy), pol(r0, an[i + 1], yy)], [(0, n, 0)] * 4, [(rad(a) * 10.4, r) for a, r in ((an[i], r0), (an[i], r1), (an[i + 1], r1), (an[i + 1], r0))], [[0, 1, 2], [0, 2, 3]])
    P = [(math.cos(t), math.sin(t)) for t in np.linspace(-math.pi / 2, math.pi / 2, 7)]
    for r, s in ((10.03, -1), (10.80, 1)):
        for j in range(6): (c0, s0), (c1, s1) = P[j], P[j + 1]; V = []; N = []; U = []; F = []; [(V.append(pol(r + s * .0275 * c, a, y + .0275 + .0275 * d)), N.append((s * c * math.cos(rad(a)), d, s * c * math.sin(rad(a)))), U.append((rad(a) * 10.4, .02 * k + j * .015))) for a in an for k, (c, d) in enumerate(((c0, s0), (c1, s1)))]; [F.extend([[2 * i, 2 * i + 1, 2 * i + 3], [2 * i, 2 * i + 3, 2 * i + 2]]) for i in range(len(an) - 1)]; St.geo.add('wood_counter', V, N, U, F)
    tube('brass', [pol(9.98, a, RING + .20) for a in np.linspace(b0 + .5, b1 - .5, 26)], .02, 12, 0); [tube('brass', [pol(9.98, a, RING + .20), pol(10.18, a, RING + .12)], .009, 8) for a in np.linspace(b0 + 2, b1 - 2, 7)]
    box('steel', 0, 0, 0, .001, .001, .001, 0)
    for a in np.linspace(-153, -124, 4):                                        # working shelf under the counter, seen from behind
        x, z = pol(11.02, a)
        with at(x, RING, z, face_in(a)): box('steel', 0, .82, 0, 1.45, .04, .5, .004); [tube('steel', [(s * .66, 0, .2), (s * .66, .82, .2)], .016, 8) for s in (-1, 1)]; box('steel', 0, .3, 0, 1.4, .02, .46, .003)
for a in (-154.2, -147.6, -141, -134.4, -127.8): put('fridge_bar', *pol(12.5, a, RING), face_in(a))
put('fridge_tall', *pol(12.45, -121.3, RING), face_in(-121.3)); put('fridge_tall', *pol(12.45, -118.2, RING), face_in(-118.2))
with obj('barback', col='none'):
    for a in (-151, -141, -131):
        x, z = pol(12.7, a)
        with at(x, RING, z, face_in(a)):
            for yy in (1.28, 1.62): box('wood_dark', 0, yy, 0, 1.95, .035, .26, .003); [tube('blk_metal', [(s * .85, yy - .12, .10), (s * .85, yy, .10), (s * .85, yy, -.12)], .008, 6) for s in (-1, 1)]
            rowof(['spirit', 'spirit2', 'spirit3', 'wine', 'spirit', 'wine'], 1.8, .04, 1.315, .088, int(-a)); rowof(['wine', 'spirit3', 'spirit2'], 1.8, .02, 1.655, .095, int(-a) + 1); rowof(['spirit2', 'spirit'], 1.4, -.07, 1.315, .11, int(-a) + 2)
    x, z = pol(12.86, -124.5); card('posters', 'drinks', (x, -1.42, z), (-math.cos(rad(-124.5)), 0, -math.sin(rad(-124.5))), .62, 1, lift=.03)
    box('wood_dark', x, -1.42 - .44, z, .68, .88, .05, .006, ry=face_in(-124.5))
T0 = RING + 1.095
for n, a, r, ry in (('taps', -146, 10.42, 180), ('taps', -129, 10.42, 180), ('till', -138, 10.6, 180), ('cardreader', -137, 10.25, 0), ('cups', -141.5, 10.55, 0), ('cups', -141, 10.62, 0), ('cups', -142, 10.63, 0), ('cups', -124.5, 10.6, 0), ('cups', -124, 10.52, 0), ('cup', -133, 10.2, 0), ('cup', -152.5, 10.3, 0), ('can_beer', -151.7, 10.25, 30), ('beer', -122.4, 10.3, 0), ('wicker_basket_01', -153.5, 10.5, 0), ('food_lime_01', -153.6, 10.5, 0), ('food_lime_01', -153.1, 10.47, 50), ('lemon', -153.4, 10.55, 20)): put(n, *pol(r, a, T0 + (.02 if n in ('food_lime_01', 'lemon') else 0)), face_in(a) + ry, col='none')
for a in (-150, -141, -132, -123): put('pendant_hallbar', *pol(10.42, a, -1.36), 0, col='none'); light('bar_%d' % a, 'spot', *pol(10.42, a, -1.32), 'hallbar', 1300, 2400, 4.5, (0, -1, 0), angle=130, inner=60)
light('barback', 'point', *pol(11.9, -141, -1.5), 'hallbar', 1100, 2600, 4.5); light('barfront', 'point', *pol(8.9, -138, -.75), 'hallbar', 900, 2500, 5); light('fridges', 'point', *pol(11.7, -137, -2.45), 'fridge', 160, 5200, 3.2)
for n, a, r, ry in (('crate_red', -114, 12.4, 5), ('crate_yellow', -114, 12.4, 0), ('crate_red', -114.4, 12.38, 12), ('bin', -116.5, 12.45, 0)): put(n, *pol(r, a, RING + {5: 0, 0: 0 if n == 'bin' else .285, 12: .57}[ry]), face_in(a) + ry)
[spot('hallbar', *pol(9.55, a, RING), face_out(a), 'lean' if i % 2 else 'stand') for i, a in enumerate(np.linspace(-155, -119, 11))]
[spot('hallbar', *pol(11.45, a, RING), face_in(a), 'work', 'pour', pol(9.6, a, RING + 1.5)) for a in (-148, -138, -128)]
print('bar'); redraw()

# --------------------------------------------------------------- merch
for i, a in enumerate((-37, -31.7, -26.4, -21.1)):
    x, z = pol(12.35, a); put('gridwall', x, RING, z, face_in(a), col='none')
    for j, (dx, dy) in enumerate(((-.24, 1.92), (.25, 1.90), (-.24, 1.18), (.24, 1.16))):
        k = (i * 3 + j) % 6; c, s = math.cos(rad(face_in(a))), math.sin(rad(face_in(a))); put('tee%d' % k, x + dx * c - (-.05) * -s * 1, RING + dy, z - dx * s + (-.05) * c, face_in(a), .74, col='none'); put('hanger', x + dx * c - .05 * s, RING + dy - .005, z - dx * s - .05 * c, face_in(a), .74, col='none')
for a, cl in ((-33.6, 1), (-23.1, 1)): put('foldtable', *pol(10.95, a, RING), face_in(a)); put('cloth_black', *pol(10.95, a, RING), face_in(a), col='none')
def ontable(a, r, items):
    for n, dx, dz, ry, dy in items:
        x, z = pol(r, a); f = face_in(a); c, s = math.cos(rad(f)), math.sin(rad(f)); put(n, x + dx * c + dz * s, RING + .762 + dy, z - dx * s + dz * c, f + ry, col='none')
ontable(-33.6, 10.95, [('stack_tee', -.7, 0, 3, 0), ('stack_tee', -.4, .02, -4, 0), ('stack_tee2', -.1, 0, 2, 0), ('stack_tee', .2, .02, 0, 0), ('stack_tee2', .5, -.02, 5, 0), ('cardreader', .78, -.12, 12, 0)]); ontable(-23.1, 10.95, [('metal_toolbox', -.55, .1, 180, 0), ('laptop_mail', .0, .12, 168, 0), ('can_kola', .30, .2, 0, 0), ('stack_tee2', .62, 0, 4, 0), ('gaffer', .36, -.12, 0, 0), ('pint', -.2, .2, 0, 0)])
with obj('merchstuff', col='none'):
    x, z = pol(10.52, -28.3); card('papers', 'merchp', (x, RING + .98, z), (-math.cos(rad(-28.3)), 0, -math.sin(rad(-28.3))), .31, 0, lift=.014); box('wood_dark', x, RING + .76, z, .34, .45, .02, .003, ry=face_in(-28.3)); box('wood_dark', x, RING, z, .05, .76, .02, .003, ry=face_in(-28.3))
    for a in (-38, -18): x, z = pol(10.2, a); tube('chrome', [(x, -.62, z), (x, -.80, z)], .01, 8); lathe('blk_metal', [(.02, .1), (.05, .08), (.06, 0), (.055, 0), (0, .06)], x, -.92, z, 18); lathe(L('merch', 3200), [(0, 0), (.03, .01), (.03, .04)], x, -.915, z, 12)
for n, a, r, ry, y in (('cardboard_box_01', -15.6, 12.28, 0, 0), ('cardboard_box_01', -15.7, 12.28, 6, .30), ('cardboard_box_01', -40, 11.9, -6, 0), ('case_small', -40.6, 12.15, 0, 0), ('wooden_stool_01', -28.5, 12.0, 0, 0)):
    if n in LIB: put(n, *pol(r, a, RING + y), face_in(a) + ry)
[light('merch_%d' % a, 'spot', *pol(10.15, a, -.95), 'merch', 1800, 3200, 5, (math.cos(rad(a)) * .75, -.65, math.sin(rad(a)) * .75), angle=95, inner=50, shadow=False) for a in (-38, -28, -18)]
[spot('merch', *pol(11.6, a, RING), face_in(a), 'stand' if i < 2 else 'work', 'sell count_merch') for i, a in enumerate((-33, -25, -21))]; [spot('merch', *pol(10.05, a, RING), face_out(a)) for a in (-37, -30, -23, -17)]
print('merch'); redraw()

# --------------------------------------------------------------- front of house
FY = -3.30
with obj('foh', layer='Ground'):
    box('blk_ply', 1, FY - .06, 21.80, 4.0, .06, 2.66, .004); quad('blk_ply', (-1, PIT, 23.12), (3, PIT, 23.12), (3, FY - .05, 23.12), (-1, FY - .05, 23.12), (0, 0, 1)); [quad('blk_ply', (x, PIT, 20.6), (x, PIT, 23.12), (x, FY - .05, 23.12), (x, FY - .05, 20.6), (s, 0, 0)) for x, s in ((-1, -1), (3, 1))]; box('carpet', 1, FY, 21.85, 3.5, .008, 2.2, .003); box('blk_ply', 1, RING - .155, 20.62, 1.4, .01, .28, .002)
with obj('fohrail'):
    tube('blk_metal', [(-.95, FY, 20.95), (-.95, FY + 1.02, 20.95), (-.95, FY + 1.02, 23.05), (2.95, FY + 1.02, 23.05), (2.95, FY + 1.02, 20.95), (2.95, FY, 20.95)], .021, 12, .08); [tube('blk_metal', [(x, FY, 23.05), (x, FY + 1.02, 23.05)], .019, 10) for x in (-.95, .35, 1.65, 2.95)]
    curtain('velvet', (-.93, 23.09), (2.93, 23.09), FY - .45, FY + 1.0, .24, .018, 4, 4)
with obj('fohdesk'): box('ply', .85, FY + .74, 22.45, 2.9, .03, .85, .004); [box('case', x, FY, 22.5, .52, .74, .62, .006) for x in (-.25, 1.95)]; [box('alu', x + s * .25, FY, 22.19, .025, .74, .02, .003) for x in (-.25, 1.95) for s in (-1, 1)]; [quad('stickers', (x - w / 2, y - w / a / 2, 22.187), (x + w / 2, y - w / a / 2, 22.187), (x + w / 2, y + w / a / 2, 22.187), (x - w / 2, y + w / a / 2, 22.187), (0, 0, -1), [(u[0], u[1]), (u[2], u[1]), (u[2], u[3]), (u[0], u[3])]) for x, y, w, it in ((-.3, -2.8, .15, 's5'), (-.15, -2.95, .12, 's22'), (1.9, -2.75, .16, 's34'), (2.05, -3.0, .13, 's70'), (1.85, -3.05, .1, 's90')) for u in [ATLAS['stickers'][it]] for a in [u[4]]]
put('desk_foh', .55, FY + .77, 22.45, 0, col='none'); put('desk_lx', 1.72, FY + .77, 22.42, -6, col='none'); put('laptop_spl', -.42, FY + .77, 22.35, 14, col='none'); put('rack', 2.55, FY + .008, 21.6, 90); put('bar_chair_round_01', 1.75, FY + .008, 21.55, 20, col='none'); put('stool_bar', .35, FY + .008, 21.3, 0, col='none')
for n, x, y, z, ry in (('gaffer', -.72, .77, 22.2, 0), ('gaffer_w', -.72, .82, 22.2, 0), ('can_volt', -.02 - .2, .77, 22.72, 0), ('mug', 1.32, .77, 22.72, 60), ('pet', 1.38, .77, 22.2, 0), ('radio', 2.2, .74, 22.2, 200), ('coil', 2.4, .02, 22.6, 0), ('coil_big', -.7, .02, 21.4, 0), ('trashbag', -.72, .01, 21.0, 0), ('clipboard', 1.28, .775, 22.3, 12), ('small_wooden_table_01', 9, 0, 0, 0)):
    if x < 9: put(n, x, FY + y, z, ry, col='none')
light('foh_lamp', 'spot', .3, FY + 1.33, 22.5, 'foh', 40, 2700, 2.2, (0, -1, 0), angle=110, inner=60); light('foh_glow', 'point', .6, FY + 1.35, 22.2, 'foh', 26, 6500, 2.6)
spot('foh', .55, FY, 21.72, 0, 'work', 'mix', (1, -2.2, 35)); spot('foh', 1.72, FY, 21.72, 0, 'work', 'lights mix', (1, -2.2, 35)); spot('foh', -.45, FY, 21.75, 10, 'stand', '', (1, -2.2, 35)); spot('foh', 2.45, FY, 22.3, -20, 'lean', '', (1, -2.2, 35))
print('front of house'); redraw()

# --------------------------------------------------------------- light
for x, z, ry in ((-2.9, 22.7, 0), (4.9, 22.7, 0), (-5.6, 26.3, 90), (-1.2, 26.3, 90), (3.2, 26.3, 90), (7.6, 26.3, 90), (-5.2, 30.6, 90), (-1.2, 30.6, 90), (3.2, 30.6, 90), (7.2, 30.6, 90)): put('batten_hall_work', x, -.02 + .30, z, ry, col='none')
for x, z, s in ((-3.2, 26.3, False), (5.2, 26.3, False), (-3.0, 30.8, False), (5.0, 30.8, False)): light('work_%d_%d' % (x, z), 'point', x, .02, z, 'hall_work', 9000, 4600, 14)
light('work_a', 'spot', 1.0, .1, 27.5, 'hall_work', 9000, 4600, 14, (0, -1, .05), angle=150, inner=90, shadow=True); light('work_back', 'point', 1, -.1, 20.9, 'hall_work', 4200, 4600, 9)
for a in (-150, -128, -28): put('batten_hall_work', *pol(11.4, a, -.47), face_in(a), col='none')
light('work_bar', 'point', *pol(11.4, -138, -.8), 'hall_work', 2600, 4600, 6); light('work_merch', 'point', *pol(11.3, -28, -.8), 'hall_work', 2200, 4600, 5)
for a in UP: x, z = pol(6.9, a); light('aisle_%d' % a, 'point', x, -3.25, z, 'aisle', 14, 3000, 2.4)

# --------------------------------------------------------------- doors
fr = 'blk_metal'
with obj('frames', col='none'): p, q = pol(10.02, DOOR[0]), pol(10.02, DOOR[1]); frame(fr, p, q, RING, 2.24, .16); p, q = pol(10.05, EXIT[0]), pol(10.05, EXIT[1]); frame(fr, p, q, RING, 2.09, .10)
p, q = pol(10.02, DOOR[0]), pol(10.02, DOOR[1]); w = math.hypot(q[0] - p[0], q[1] - p[1]) / 2 - .01
def st(s, w, h): stick_wall((0, -.0235), (s * w, -.0235) if s > 0 else (s * w, -.0235), .5, 1.9, 9, -s, seed=int(w * 100) + (s > 0), clump=2)
leaf('hall_l', p[0], RING, p[1], along(p, q), w, 2.22, 'blk_paint', 'port', 100, room='foyer', en='Hall door', fr='Porte de la salle', start=1); leaf('hall_r', q[0], RING, q[1], along(p, q), -w, 2.22, 'blk_paint', 'port', -100, room='foyer', en='Hall door', fr='Porte de la salle', start=1)
p, q = pol(10.05, EXIT[0]), pol(10.05, EXIT[1]); w = math.hypot(q[0] - p[0], q[1] - p[1]) / 2 - .01; leaf('exit_l', p[0], RING, p[1], along(p, q), w, 2.08, 'dark_grey', 'bar', 0, en='Emergency exit. Alarmed.', fr='Issue de secours. Sous alarme.', auto=False, lock='x'); leaf('exit_r', q[0], RING, q[1], along(p, q), -w, 2.08, 'dark_grey', 'bar', 0, en='Emergency exit. Alarmed.', fr='Issue de secours. Sous alarme.', auto=False, lock='x')

# --------------------------------------------------------------- the day after yesterday
q = random.Random(12)
for i in range(34):
    a = q.uniform(A0 + 4, A1 - 4); r, y = q.choice([(8.0, T3), (6.9, T2), (5.8, T1), (9.6, RING), (9.75, RING)]); put(q.choice(['can_dead', 'cup', 'cup', 'can_beer', 'pet']), *pol(r + q.uniform(-.3, .25), a, y + .0), q.uniform(0, 360), rx=0, col='none', shadow=False, room='mess')
for i in range(16): x, z = q.uniform(-3.4, 5.4), q.uniform(25, 32.6); n = q.choice(['can_dead', 'cup', 'cup']); put(n, x, PIT + .035, z, q.uniform(0, 360), rx=90, col='none', shadow=False, room='mess')
with obj('gum', col='none', shadow=False):
    for i in range(60): a = q.uniform(A0 + 3, A1 - 3); r, y = q.choice([(7.95, T3), (6.85, T2), (5.75, T1), (9.3, RING)]); x, z = pol(r + q.uniform(-.4, .4), a); card('scrawl', 'm%d' % q.randint(0, 9), (x, y, z), (0, 1, 0), q.uniform(.12, .5), q.uniform(0, 360), lift=.002)
for n, a, r, ry in (('plastic_broom', -48.4, 9.7, 0), ('dustpan', -47.6, 9.6, 30), ('WetFloorSign_01', -128, 9.2, 20)): put(n, *pol(r, a, RING), face_in(a) + ry, col='none', room='mess')

# --------------------------------------------------------------- where people stand
q = random.Random(2); n = 0
for r, y, k in ((8.06, T3, 11), (6.96, T2, 9), (5.86, T1, 8)):                   # sitting on the edge, feet on the step below
    for i in range(k):
        a = -186 + (i + .5) * (192 / k)
        if any(abs(a - u) < 7.5 for u in UP) or (-109 < a < -71): continue
        spot('tiers', *pol(r - .50, a, y), face_in(a) + q.uniform(-12, 12), 'sit', '', (1, -2.4, 35)); n += 1
for i in range(40 - n): a = -192 + (i + .5) * (206 / (40 - n)); r, y = [(9.05, RING), (7.95, T3), (6.85, T2)][i % 3]; r = r if not (-108 < a < -72) else 9.3; y = RING if r > 9 else y; spot('tiers', *pol(r, a, y), face_in(a) + q.uniform(-10, 10), 'stand', '', (1, -2.2, 35))
for i in range(40): x = -2.6 + (i % 8) * 1.03 + q.uniform(-.25, .25); z = 26 + (i // 8) * 1.45 + q.uniform(-.3, .3); spot('pit', x, PIT, z, q.uniform(-14, 14), 'stand', '', (1, -2.2, 35))
zone('tiers', -9.6, 11.6, -4.5, .5, 18.6, 31.6, 'hall'); zone('pit', -4.2, 6.2, -4.5, .5, 23.9, 33.5, 'hall'); zone('foh', -1, 3, -3.6, .5, 20.6, 23.1, 'hall'); zone('hallbar', -10.4, -3.4, -3.2, .5, 17.6, 24.6, 'hall'); zone('merch', 8.2, 12.6, -3.2, .5, 20.4, 26.8, 'hall')
finish(); write_mats()
snap('h0', (1, RING + 1.65, 20.2), (1, -2.9, 35), 17); snap('h1', (6.5, RING + 1.65, 22.3), (-6, -2.6, 25), 17); snap('h2', (1, PIT + 1.65, 32), (1, -2.4, 20), 17); snap('h3', (-3.2, RING + 1.65, 26.4), (-8.5, -2.2, 21.5), 20); snap('h4', (6.9, RING + 1.65, 26.2), (11.5, -2.1, 24), 20)
