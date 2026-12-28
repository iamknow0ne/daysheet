"""Venue: the stage, its wings and the steel above it."""
module('stage'); St.room = 'stage'; view((1, -2.2, 25), (1, -2.4, 38), 20)
X0, X1, Z0, Z1 = -3.2, 5.2, 33.5, 38.9; WX0, WX1 = -6.6, 11.0; TOP = CEIL
with obj('deck', layer='Ground'):
    V = [(X0, STAGE, Z0 + .012), (X1, STAGE, Z0 + .012), (X1, STAGE, Z1), (X0, STAGE, Z1)]; St.geo.add('stage_top', V, [(0, 1, 0)] * 4, [(0, 0), (1, 0), (1, 1), (0, 1)], [[0, 1, 2], [0, 2, 3]])
    plate('blk_ply', [(X1, 33.6), (WX1 + .2, 33.6), (WX1 + .2, 39.0), (X1, 39.0)], STAGE); plate('blk_ply', [(WX0, 33.6), (X0, 33.6), (X0, 39.0), (WX0, 39.0)], STAGE); plate('blk_ply', [(5.35, 33.4), (6.75, 33.4), (6.75, 33.6), (5.35, 33.6)], STAGE)
with obj('front', layer='Ground'):
    quad('blk_ply', (X0, PIT, Z0 + .03), (X1, PIT, Z0 + .03), (X1, STAGE - .05, Z0 + .03), (X0, STAGE - .05, Z0 + .03), (0, 0, -1)); box('alu', 1, STAGE - .055, Z0 + .012, X1 - X0, .054, .024, .004); [box('blk_paint', x, PIT, Z0 + .018, .05, .745, .03, .003) for x in np.arange(X0 + .025, X1 + .1, 1.2)]
    for x in (-1.4, 3.4): box('blk_metal', x, PIT + .22, Z0 + .014, .62, .30, .03, .004); [box('blk_paint', x, PIT + .245 + i * .028, Z0 - .006, .56, .012, .012, .002, ) for i in range(9)]
    q = random.Random(9)
    for i in range(26): it = q.choice(STICK); card('stickers', it, (q.uniform(X0 + .2, X1 - .2), q.uniform(PIT + .12, STAGE - .16), Z0 + .028), (0, 0, -1), q.uniform(.08, .16), q.gauss(0, 12), lift=.001 + .0005 * (i % 6))
for x in (.2, 1.9): put('steplight', x, STAGE - .28, Z0 + .02, 0, col='none')
with obj('stairs', layer='Ground'):
    for i in range(3): y = PIT + .2 * (i + 1); box('blk_ply', 6.05, PIT, 32.62 + i * .28 + .14, 1.2, .2 * (i + 1), .28, .008); box('tape_w', 6.05, y - .0005, 32.62 + i * .28 + .02, 1.1, .0015, .03, 0)
    box('blk_ply', 6.05, PIT, 33.52, 1.4, .8, .24, .006); box('blk_ply', 7.3, PIT, 33.5, 1.3, .8, .1, .004)
with obj('stairrail'):
    for x in (5.42, 6.70): tube('blk_metal', [(x, PIT, 32.66), (x, PIT + 1.0, 32.66), (x, STAGE + 1.0, 33.5), (x, STAGE, 33.5)], .019, 12, .07)

with obj('walls', layer='Ground'):
    wall(None, 'blk_plaster', (X1 + .1, 33.55), (10.0, 33.55), PIT, TOP, .10, [(.15, 1.45, STAGE, -1.35)], 'blk_plaster'); wall('blk_plaster', None, (X1 + .1, 33.55), (10.0, 33.55), PIT, TOP, .10, [(.15, 1.45, STAGE, -1.35)], 'blk_plaster')
    wall('blk_plaster', 'blk_plaster', (-8.0, 33.55), (X0 - .1, 33.55), PIT, TOP, .10, (), 'blk_plaster', ends=True); quad('blk_plaster', (X1 + .1, PIT, 33.5), (X1 + .1, PIT, 33.6), (X1 + .1, TOP, 33.6), (X1 + .1, TOP, 33.5), (-1, 0, 0))
    wall(None, 'blk_brick', (WX0 - .1, 39.1), (WX1 + .2, 39.1), STAGE, TOP, .2); wall(None, 'blk_brick', (WX0 - .1, 33.6), (WX0 - .1, 39.1), STAGE, TOP, .2)
    wall('blk_plaster', None, (WX1 + .1, 33.6), (WX1 + .1, 39.1), STAGE, TOP, .2, [(.55, 1.95, STAGE, STAGE + 2.2)], 'blk_plaster'); wall('blk_plaster', None, (10.0, 33.6), (WX1 + .1, 33.6), STAGE, TOP, .02)
    wall(None, 'blk_plaster', (X1, 33.6), (X1, 33.62), PIT, STAGE, .01)
with obj('earth', col='none', shadow=False):                                     # black all round, so that no gap ever shows the sky
    x0_, x1_, y0_, y1_, z0_, z1_ = -16, 27, -5.2, .62, 9.5, 43
    for p_, n_ in ((((x0_, y0_, z0_), (x1_, y0_, z0_), (x1_, y0_, z1_), (x0_, y0_, z1_)), (0, 1, 0)), (((x0_, y1_, 18.35), (x1_, y1_, 18.35), (x1_, y1_, z1_), (x0_, y1_, z1_)), (0, -1, 0)), (((x0_, y0_, z0_), (x0_, y0_, z1_), (x0_, y1_, z1_), (x0_, y1_, z0_)), (1, 0, 0)), (((x1_, y0_, z0_), (x1_, y0_, z1_), (x1_, y1_, z1_), (x1_, y1_, z0_)), (-1, 0, 0)), (((x0_, y0_, z1_), (x1_, y0_, z1_), (x1_, y1_, z1_), (x0_, y1_, z1_)), (0, 0, -1)), (((x0_, y0_, z0_), (x1_, y0_, z0_), (x1_, -.3, z0_), (x0_, -.3, z0_)), (0, 0, 1))): quad('void', *p_, n_)
    for x_, w_ in ((X0 - .05, .14), (X1 + .05, .14)): box('blk_ply', x_, PIT, Z0 + .06, w_, STAGE - PIT, .10, .003)
with obj('drapes', col='none'):
    for s in (0,): curtain('velvet', (X0 - .35, 38.72), (X1 + .3, 38.72), STAGE + .01, .16, .19, .055, 2, 8)
    curtain('velvet', (X0 - .22, 35.55), (X0 - .05, 34.2), STAGE + .01, .16, .19, .05, 3, 8); curtain('velvet', (X0 - .22, 38.4), (X0 - .05, 36.7), STAGE + .01, .16, .19, .05, 4, 8); curtain('velvet', (X1 + .05, 34.2), (X1 + .22, 35.1), STAGE + .01, .16, .19, .05, 5, 8); curtain('velvet', (X1 + .05, 37.2), (X1 + .22, 38.5), STAGE + .01, .16, .19, .05, 6, 8)
    curtain('velvet', (X1 + .22, 33.72), (X1 + .62, 33.70), STAGE + .01, -1.3, .13, .05, 7, 6)
    for p in ([(X0 - .5, .20, 38.72), (X1 + .5, .20, 38.72)], [(X0 - .13, .20, 33.8), (X0 - .13, .20, 38.6)], [(X1 + .13, .20, 33.8), (X1 + .13, .20, 38.6)]): tube('blk_metal', p, .024, 12)
print('deck and drapes'); redraw()

# --------------------------------------------------------------- steel: the Show builder hangs lamps on "Rig"
for nm, z in (('front', 33.98), ('back', 38.05)):
    y = -.30; put('truss3', 1 - 2.5, y, z, col='none', args=None); put('truss3', 1 + 2.5, y, z, col='none'); put('truss2', 1, y, z, col='none'); empty('Rig', 1, y - .145, z, 180, 'Truss_' + nm)
with obj('hoists', col='none'):
    for z in (33.98, 38.05):
        for x in (-1.9, 1, 3.9):
            cyl('yellow_paint' if x == 1 else 'dark_grey', x, .02, z, .075, .20, 20, .01); tube('galva', [(x, .22, z), (x, .48, z)], .012, 8); [tube('blk_paint', [(x + s * .10, -.44, z + t * .12), (x, -.05, z)], .012, 8) for s in (-1, 1) for t in (-1, 1)]; [tube('blk_paint', [(x + s * .10, -.44, z - .13), (x + s * .10, -.44, z + .13)], .012, 8) for s in (-1, 1)]; cable([(x, .1, z), (x + .1, -.10, z + .02), (x + .7, -.13, z), (X1 + .4, -.13, z)], .007)
    q = random.Random(4)
    for z in (33.98, 38.05):
        for i in range(7): cable([(X0 + .4 + i * .9 + q.uniform(0, .5), -.13, z - .05 + i * .015), (X0 + 1.5 + i * .9, -.15 - q.uniform(0, .05), z - .04 + i * .012), (X1 - .2, -.13, z - .04 + i * .012), (X1 + .45, .1, z)], q.choice([.006, .008]))
        for i in range(9): cable([(X1 + .45, .1, z), (X1 + .62, -.3 - .03 * i, 38.9 - .02 * i), (X1 + .7 + .03 * i, -1.2, 38.95), (X1 + .7 + .03 * i, STAGE, 38.95)], .007) if z > 36 else None
for x in (-1.3, 3.3): put('batten_stage_work', x, .30, 35.9, 0, col='none')
put('flood', -2.2, -.35, 33.3, 160, rx=30, col='none'); put('flood', 4.2, -.35, 33.3, 200, rx=30, col='none')
light('stage_work', 'spot', 1, .15, 35.6, 'stage_work', 9000, 4700, 11, (0, -1, .1), angle=150, inner=90, shadow=True); light('stage_flood_l', 'spot', -2.2, -.35, 33.4, 'stage_work', 5000, 4800, 9, (.35, -.72, .6), angle=100, inner=50); light('stage_flood_r', 'spot', 4.2, -.35, 33.4, 'stage_work', 5000, 4800, 9, (-.35, -.72, .6), angle=100, inner=50)
print('steel'); redraw()

# --------------------------------------------------------------- the wings
with obj('mons'): box('case', 6.55, STAGE, 36.15, .62, .82, 1.15, .006, ry=0); [box('alu', 6.55 + sx * .30, STAGE, 36.15 + sz * .565, .03, .82, .03, .004) for sx in (-1, 1) for sz in (-1, 1)]; [box('alu', 6.55 + sx * .30, STAGE + y, 36.15, .03, .03, 1.1, .004) for sx in (-1, 1) for y in (.0, .79)]; card('stickers', 's44', (6.862, STAGE + .45, 36.0), (1, 0, 0), .22, 6); card('stickers', 's19', (6.862, STAGE + .3, 36.35), (1, 0, 0), .17, -9)
put('desk_mon', 6.55, STAGE + .82, 36.15, -90, col='none'); put('stool_bar', 7.55, STAGE, 36.3, 0, col='none'); put('rack', 6.6, STAGE, 37.3, -90); put('rack', 7.3, STAGE, 38.55, 0); put('laptop_daw', 7.3, STAGE + 1.02, 38.5, 0, col='none')
for n, x, z, ry, y in (('case_long', 9.2, 38.55, 0, 0), ('case_long', 9.2, 38.55, 0, .72), ('case_cube', 10.45, 38.5, 90, 0), ('case_cube', 10.45, 38.5, 88, .72), ('case_tall', 8.15, 38.55, 0, 0), ('case_low', 10.55, 36.9, 90, 0), ('case_small', 10.5, 36.7, 80, .42), ('case_red', -5.9, 38.3, 0, 0), ('case_long', -4.6, 38.5, 0, 0), ('case_lid', -4.6, 38.5, 2, .72), ('case_lid', -4.6, 38.48, -1, .94), ('case_low', -6.15, 36.4, 90, 0), ('case_cube', -6.1, 35.2, 90, 0)): put(n, x, STAGE + y, z, ry, room='wings')
with obj('dimmers', room='wings'): box('grey_paint', 9.7, STAGE + .4, 33.85, 1.2, 1.5, .28, .008); [box('blk_metal', 9.3 + (i % 3) * .4, STAGE + .5 + (i // 3) * .33, 34.0, .34, .28, .02, .004) for i in range(12)]; [box('L.gear.%d' % (1 if i % 5 else 3), 9.17 + (i % 3) * .4, STAGE + .73 + (i // 3) * .33, 34.012, .012, .008, .004, .001) for i in range(12)]; card('papers', 'p_volt', (9.7, STAGE + 1.98, 33.62), (0, 0, 1), .2); [cable([(9.2 + i * .1, STAGE + .4, 33.9), (9.2 + i * .1, STAGE + .12, 33.95), (8.9 - i * .05, STAGE + .02, 34.3 + i * .03), (8.0, STAGE + .02, 34.2 + i * .04), (7.4 - i * .1, STAGE + .02, 34.8 + i * .1)], .012, 'rubber') for i in range(6)]
for n, x, z, ry, y in (('stagebox', 4.6, 38.2, 0, 0), ('stagebox', -2.6, 38.2, 0, 0), ('socketbox', -2.5, 34.5, 60, 0), ('socketbox', 4.7, 34.4, -70, 0), ('socketbox', 1.9, 38.35, 10, 0), ('socketbox', -.6, 38.4, 190, 0), ('coil', 5.7, 38.2, 0, 0), ('coil_big', 5.9, 34.6, 0, 0), ('coil_blue', 5.75, 38.3, 30, .04), ('gaffer', 6.4, 35.55, 0, .82), ('gaffer_w', 6.4, 35.55, 0, .87), ('waterpack', 8.35, 34.1, 90, 0), ('waterpack', 8.35, 34.1, 88, .21), ('towels', 8.15, 38.5, 5, 1.30), ('towels_b', 10.5, 36.7, 0, .76), ('hand_truck', 10.7, 37.7, 60, 0), ('stepladder', -5.2, 34.3, 90, 0), ('plastic_broom', -6.4, 37.3, 90, 0), ('cablerun', 7.0, 34.6, 20, 0), ('cablerun', 3.4, 38.3, 4, 0), ('metal_toolbox', 9.4, 38.5, 185, 1.44), ('mug', 9.0, 38.45, 0, 1.44)): put(n, x, STAGE + y, z, ry, room='wings', col='none')
with obj('wingstuff', room='wings', col='none'):
    taped('set0', 7.8, STAGE + 1.55, 38.995, (0, 0, -1), .21); taped('day', 8.8, STAGE + 1.62, 38.995, (0, 0, -1), .21); paper('quiet', 10.99, STAGE + 1.7, 36.2, (-1, 0, 0), .28); paper('stage_l', 10.99, STAGE + 1.75, 35.9 + .0, (-1, 0, 0), .001)
    stick_wall((10.985, 35.7), (10.985, 38.9), STAGE + .5, STAGE + 2.1, 40, 1, seed=3, scr=5); stick_wall((5.4, 38.99), (10.9, 38.99), STAGE + .8, STAGE + 2.2, 36, -1, seed=4, scr=6, clump=4); [tube('blk_metal', [(x, STAGE + 2.35, 38.98), (x, STAGE + 2.35, 38.88), (x, STAGE + 2.42, 38.86)], .007, 7, .02) for x in np.arange(8.2, 10.8, .3)]
    for x, n in ((8.5, 'coil'), (9.1, 'coil'), (9.7, 'coil_big'), (10.3, 'coil_blue')):
        with at(x, STAGE + 2.2, 38.90, rx=88): St_put(LIB[n], 0, 0, 0)
put('hosereel', 10.98, STAGE + 1.25, 36.45, 90, room='wings', col='none'); put('korean_fire_extinguisher_01', 10.8, STAGE, 36.0, 90, room='wings', col='none'); put('exit', 10.96, STAGE + 2.42, 34.85, 90, room='wings', col='none')
for x, z, ry in ((10.96, 38.2, 90), (8.6, 33.66, 180), (5.6, 38.96, 0)): put('bulkhead_running', x, STAGE + 1.95, z, ry, room='wings', col='none')
light('wing_a', 'point', 8.7, STAGE + 2.0, 34.4, 'running', 110, 6000, 5, room='wings', colour=(.12, .25, 1)); light('wing_b', 'point', 8.9, STAGE + 2.0, 38.2, 'running', 110, 6000, 5, room='wings', colour=(.12, .25, 1)); light('wing_c', 'point', -4.9, STAGE + 2.4, 36.4, 'running', 90, 6000, 4.5, room='wings', colour=(.12, .25, 1))
put('batten_stage_work', 8.6, .10, 36.4, 90, room='wings', col='none'); light('wing_work', 'point', 8.6, -.2, 36.4, 'stage_work', 1700, 4600, 7, room='wings'); put('batten_stage_work', -5, .10, 36.4, 90, room='wings', col='none'); light('wing_work2', 'point', -5, -.2, 36.4, 'stage_work', 1000, 4600, 6, room='wings')
print('wings'); redraw()

# --------------------------------------------------------------- positions
crowd = (1, -2.6, 24)
spot('stage', 1, STAGE, 34.45, 180, 'play', 'play soundcheck vocals', crowd); spot('stage', 3.55, STAGE, 34.95, 186, 'play', 'play soundcheck lead', crowd); spot('stage', -1.55, STAGE, 34.95, 174, 'play', 'play soundcheck rhythm', crowd); spot('stage', -2.2, STAGE, 36.7, 168, 'play', 'play soundcheck bass', crowd); spot('stage', 1, STAGE, 37.45, 180, 'play', 'play soundcheck drums', crowd)
for x, z, ry in ((-.3, 36.6, 140), (2.5, 36.3, 220), (4.3, 37.4, 260), (-2.4, 35.7, 90), (3.1, 34.2, 300), (-.6, 34.2, 60), (4.4, 35.8, 270)): spot('stage', x, STAGE, z, ry, 'work', 'build check_rig')
empty('DrumRiser', 1, STAGE, 37.55, 180); empty('PA_L', 6.9, PIT, 32.9, 180); empty('PA_R', -4.9, PIT, 32.9, 180); empty('Backdrop', 1, -1.7, 38.6, 180)
for x, z, ry in ((6.0, 35.2, 250), (6.2, 34.4, 235), (7.2, 35.0, 262), (9.0, 35.6, 268), (8.2, 37.2, 265), (9.6, 37.0, 250)): spot('wings', x, STAGE, z, ry, 'stand' if x < 8 else 'lean', '', (1, -2.6, 36))
spot('mons', 7.25, STAGE, 36.15, -90, 'work', 'monitors', (1, -2.4, 36)); spot('mons', 7.25, STAGE, 35.45, -80, 'stand', '', (1, -2.4, 36))
zone('stage', X0, X1, STAGE - .2, .5, Z0, 38.9, 'hall'); zone('wings', X1, WX1, STAGE - .2, .5, 33.6, 39.0, 'hall'); zone('mons', 5.9, 7.8, STAGE - .1, -1.5, 35.3, 37.0, 'hall'); zone('wings', WX0, X0, STAGE - .2, .5, 33.6, 39.0, 'hall')
leaf('wings', WX1 + .1, STAGE, 34.16, -90, .68, 2.18, 'blk_paint', 'fire', 100, 'cream_paint', room='corridor', en='Stage door', fr='Accès scène'); leaf('wings2', WX1 + .1, STAGE, 35.54, -90, -.68, 2.18, 'blk_paint', 'fire', -100, 'cream_paint', room='corridor', en='Stage door', fr='Accès scène')
finish(); write_mats()
snap('s0', (1, PIT + 1.65, 28), (1, -2.7, 36), 18); snap('s1', (1, STAGE + 1.65, 37.6), (1, -2.9, 25), 16); snap('s2', (10.3, STAGE + 1.65, 34.6), (4, -2.6, 37.4), 18); snap('s3', (3.5, STAGE + 1.65, 34.2), (9.5, -2.9, 38), 18)
