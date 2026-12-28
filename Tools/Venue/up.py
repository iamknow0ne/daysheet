"""Venue: from the street gate to the courtyard: passage, box office, terrace, and the backs of the houses around it."""
module('up'); St.room = 'court'; view((2.4, 1.65, 4.6), (1.5, 2.2, 15), 18)
# ------ windows, one of each, used many times
def window(name, w, h, nx, ny, frame_, glass_='winglass', shutter=None):
    with part(name):
        quad(glass_, (-w / 2, 0, .02), (w / 2, 0, .02), (w / 2, h, .02), (-w / 2, h, .02), (0, 0, -1)); f = .06
        for s in (-1, 1): box(frame_, s * (w / 2 - f / 2), 0, 0, f, h, .05, .004)
        for y in (0, h - f): box(frame_, 0, y, 0, w, f, .05, .004)
        [box(frame_, -w / 2 + w / nx * i, 0, 0, .045 if nx < 4 else .022, h, .04, .003) for i in range(1, nx)]; [box(frame_, 0, h / ny * i - .015, 0, w, .03 if ny < 4 else .02, .035, .003) for i in range(1, ny)]; box('zinc', 0, -.05, -.07, w + .14, .05, .20, .004)
        if shutter: [(box(shutter, s * (w * .75 + .03), 0, -.05, w / 2, h, .035, .004), [box(shutter, s * (w * .75 + .03), .1 + k * .07, -.072, w / 2 - .12, .05, .012, .003) for k in range(int((h - .2) / .07))]) for s in (-1, 1)]
    PARTS_OF.setdefault('up_parts', []); name in PARTS_OF['up_parts'] or PARTS_OF['up_parts'].append(name)
MATS.setdefault('winglass', _p((.05, .06, .07), .94)); MATS.setdefault('ivy', _p((.10, .16, .05), .4))
window('win_flat', 1.05, 1.75, 2, 3, 'white_paint'); window('win_shut', 1.05, 1.75, 2, 3, 'white_paint', 'winglass', 'grey_paint'); window('win_work', 2.7, 2.1, 6, 4, 'blk_metal'); window('win_lit', 1.05, 1.75, 2, 3, 'white_paint', 'L.homes.2800')
def ledge(x0, z0, x1, z1, y, m='facade', d=.12, h=.14):
    with at((x0 + x1) / 2, y, (z0 + z1) / 2, along((x0, z0), (x1, z1))): box(m, 0, 0, 0, math.hypot(x1 - x0, z1 - z0) + .1, h, d * 2, .01)

with obj('yard', layer='Ground'):
    plate('cobble', [(-3, 4), (8.12, 4), (8.12, 16.05), (-3, 16.05)], 0); plate('cobble2', [(0, 0), (3, 0), (3, 4), (0, 4)], 0); box('conc', 2.5, -.03, 10, .22, .035, 11.6, .004); [box('blk_metal', 2.5, .004, 4.6 + i * .5, .14, .006, .44, .001) for i in range(23)]
    box('conc', -1.65, -.10, 15.85, 2.0, .115, .36, .01); box('conc', 7.0, -.10, 15.9, 1.2, .112, .26, .01)
with obj('faces', layer='Ground'):
    wall('facade', None, (-3, 4.0), (8.12, 4.0), 0, 9.6, .3, [(3, 6, 0, 3.05), (.6, 1.45, 0, 2.12)], 'facade')        # the street house, from behind
    wall('damaged', None, (-3.1, 4), (-3.1, 16.05), 0, .001, .2) if False else wall(None, 'damaged', (-3.1, 4), (-3.1, 16.05), 0, 7.2, .2)
    wall(None, 'facade_old', (-3, 16.12), (8.12, 16.12), 0, 7.6, .16, [(.5, 2.2, 0, 2.15), (9.55, 10.51, 0, 2.1)], 'cream_paint')
    wall('facade', None, (8.12, 4), (8.12, 16.05), 3.55, 7.0, .24) if False else wall('facade_grey', None, (8.24, 4), (8.24, 16.05), 3.5, 7.0, .24); quad('facade_grey', (8.12, 3.5, 4), (8.36, 3.5, 4), (8.36, 3.5, 16.05), (8.12, 3.5, 16.05), (0, -1, 0)); wall('facade_grey', None, (8.24, 4), (8.24, 5.0), 0, 3.5, .24); wall('facade_grey', None, (8.24, 15.0), (8.24, 16.05), 0, 3.5, .24)
    for p, d in ((((-3.3, 9.6, 4.3), (8.4, 9.6, 4.3), (8.4, 11.4, 1.2), (-3.3, 11.4, 1.2)), (0, 1, .6)), (((-3.3, 7.6, 15.85), (8.4, 7.6, 15.85), (8.4, 9.2, 19.5), (-3.3, 9.2, 19.5)), (0, 1, -.5)), (((7.95, 7.0, 4), (7.95, 7.0, 16.2), (12, 8.6, 16.2), (12, 8.6, 4)), (-.5, 1, 0))): quad('zinc', *p, d)
    quad('facade_grey', (8.36, 0, 4), (8.36, 0, 5), (8.36, 3.5, 5), (8.36, 3.5, 4), (1, 0, 0))
with obj('trim', col='none'):
    ledge(-3, 4.15, 8.1, 4.15, 3.4); ledge(-3, 4.15, 8.1, 4.15, 6.5, d=.08, h=.10); ledge(-3, 4.15, 8.1, 4.15, 9.45, d=.2, h=.16); ledge(-3, 16.0, 8.1, 16.0, 3.3, 'zinc', .08, .06); ledge(8.1, 4, 8.1, 16, 6.9, 'zinc', .14, .1); ledge(-3.05, 4, -3.05, 16, 7.2, 'zinc', .16, .06)
    for x, z, h in ((-2.85, 4.3, 9.5), (7.95, 4.35, 7.0), (7.9, 15.9, 7.0), (5.85, 15.93, 7.5)): tube('zinc', [(x, h, z), (x, .0, z)], .045, 14); [lathe('zinc', [(.045, 0), (.056, 0), (.056, .05), (.045, .05)], x, y, z, 14) for y in (.6, 2.6, 4.6, 6.4) if y < h]
    [box('red_brick', x, 0, 16.0, .44, 3.3, .12, .006) for x in (.2, 5.4)]; frame('dark_grey', (0, 4.0), (3, 4.0), 0, 3.05, .34, .09)
    card('scrawl', 'name', (2.9, 5.6, 16.04), (0, 0, -1), 5.6, 0, lift=.006) if False else card('scrawl', 'name', (2.8, 2.90, 16.04), (0, 0, -1), 3.6, 0, lift=.006); card('scrawl', 'name2', (-3.0, 5.9, 10), (1, 0, 0), 7.5, 0, lift=.006); box('blk_paint', -1.65, 2.34, 15.98, 1.7, .42, .05, .006); card('papers', 'salle', (-1.65, 2.55, 15.955), (0, 0, -1), .56, 0, lift=.004)
    for x, b in ((-2.25, 'men'), ): pass
for i, x in enumerate((-1.9, .9, 3.9, 6.6)): put(['win_flat', 'win_shut', 'win_flat', 'win_shut'][i], x, 4.0, 4.185, 180, col='none', room='houses'); put(['win_lit', 'win_flat', 'win_shut', 'win_flat'][i], x, 7.1, 4.185, 180, col='none', room='houses')
for i, x in enumerate((-1.3, 2.5, 6.2)): put('win_work', x, 4.3, 16.005, 0, col='none', room='houses')
put('win_work', 2.8, .72, 16.005, 0, (.8, .85, 1), col='none', room='houses')
for i, z in enumerate((5.6, 8.2, 11, 13.8)): put(['win_shut', 'win_lit', 'win_shut', 'win_flat'][i], 8.085, 4.3, z, -90 + 180, col='none', room='houses')
put('exterior_aircon_unit', -2.75, 3.6, 13.6, -90, col='none', room='houses') ; put('exterior_aircon_unit', 5.6, 3.5, 15.75, 0, col='none', room='houses')
print('walls'); redraw()

# ------ the terrace
q = random.Random(17); T_ = [(-1.9, 6.4, 'bistro_green', 3), (-1.7, 9.0, 'bistro_red', 3), (-1.9, 11.7, 'bistro_wood', 4), (.6, 7.4, 'bistro_wood', 2), (.5, 12.9, 'bistro_green', 3), (5.0, 6.2, 'bistro_green', 3), (6.4, 8.0, 'bistro_red', 2), (5.2, 12.6, 'bistro_wood', 4)]
for i, (x, z, ch, n) in enumerate(T_):
    put('bistro_table', x, 0, z, q.uniform(0, 360)); a0 = q.uniform(0, 360)
    for k in range(n):
        a = a0 + k * 360 / n + q.uniform(-14, 14); r = .62 + q.uniform(-.02, .10); cx, cz = x + r * math.sin(rad(a)), z + r * math.cos(rad(a)); put(ch if q.random() < .75 else q.choice(['bistro_green', 'bistro_red', 'bistro_wood']), cx, 0, cz, a + q.uniform(-12, 12)); spot('court', cx, 0, cz, a + 180, 'sit', '', (x, 1.1, z)) if k < 3 else None
    if i in (0, 2, 5, 7): put('ashbin', x + .1, .73, z, 0, (.45, .12, .45), col='none')
    if i in (1, 4): put('mug', x - .1, .73, z + .08, 40, col='none'); put('can_dead', x + .12, .73, z - .05, 40, col='none')
put('parasol_shut', -.6, 0, 10.4, 0); put('parasol_shut', 3.9, 0, 11.4, 0); put('parasol_shut', 6.6, 0, 6.4, 0); put('heater', -2.5, 0, 7.7, 0); put('heater', 4.0, 0, 7.4, 0); put('ashbin', 1.6, 0, 15.6, 0); put('ashbin', -.3, 0, 4.6, 0); put('ashbin', 7.6, 0, 11.9, 0); put('standing_chalkboard_01', 6.9, 0, 9.0, 60); put('painted_wooden_bench', 2.9, 0, 15.55, 0)
with obj('boards', col='none'):
    pass
sh = [k for k in LIB if re_.match(k)] if (re_ := __import__('re').compile(r'shrub_0[12]_\d')) else []; lv = [k for k in LIB if __import__('re').match(r'(shrub_01|calathea_orbifolia_01|fern_02)_\d', k)]
def planter(x, z, ry, n=3, box_='planter_box_01_0'):
    put(box_, x, 0, z, ry, col='box'); c, s = math.cos(rad(ry)), math.sin(rad(ry))
    for i in range(n): o = (i - (n - 1) / 2) * .28; k = q.choice(sh or ['potted_plant_01']); sz = SIZE.get(k, [1, 1, 1]); f = q.uniform(.75, 1.15) / max(sz[1], .3) if sz[1] > 1.3 else q.uniform(.9, 1.25); put(k, x + o * c, .33, z - o * s, q.uniform(0, 360), min(f, 1.6), col='none')
for x, z, ry in ((-2.62, 5.2, 90), (-2.62, 8.0, 90), (-2.62, 10.3, 90), (-2.62, 13.4, 90), (-2.62, 14.7, 90), (.3, 15.5, 0), (4.6, 15.55, 0), (7.72, 5.6, 90), (7.72, 7.1, 90), (7.72, 13.6, 90), (4.4, 4.5, 0), (6.6, 4.5, 0)): planter(x, z, ry, 3, q.choice(['planter_box_01_0', 'planter_box_02_0']))
for n, x, z, s in (('potted_plant_01', -2.5, 15.6, 1.1), ('potted_plant_02', 5.9, 15.5, 1), ('potted_plant_01', 7.6, 8.8, 1), ('potted_plant_02', 7.65, 11.3, .9), ('potted_plant_04', .3, 7.4, 1)): put(n, x, 0 if n != 'potted_plant_04' else .73, z, q.uniform(0, 360), s, col='none')
with obj('trellis', col='none'): [tube('galva', [(-2.97, .4, z), (-2.97, 6.4, z)], .003, 4) for z in np.arange(4.6, 15.8, .8)]; [tube('galva', [(-2.97, y, 4.3), (-2.97, y, 15.8)], .003, 4) for y in np.arange(.8, 6.5, .9)]
for i in range(74):                                                             # what climbs the west wall, thicker towards the ground
    z = q.uniform(4.6, 15.6); y = .3 + 5.2 * q.random() ** 1.7; k = q.choice(lv); sz = max(SIZE.get(k, [1, 1, 1])); put(k, -2.96, y, z, q.uniform(-30, 30) + 90, q.uniform(.55, .85) / sz, rx=q.uniform(35, 75), col='none', shadow=i % 3 == 0)
with obj('string', col='none', shadow=False):
    for j, (a, b) in enumerate((((-2.95, 3.9, 5.2), (8.05, 3.45, 8.6)), ((-2.95, 3.7, 9.4), (8.05, 3.45, 6.2)), ((-2.95, 3.9, 9.8), (8.05, 3.45, 13.8)), ((-2.95, 3.8, 14.6), (8.05, 3.45, 10.6)))):
        P = [(a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t - .55 * math.sin(math.pi * t), a[2] + (b[2] - a[2]) * t) for t in np.linspace(0, 1, 23)]; tube('rubber', P, .005, 5, 0)
        for p in P[1:-1]: cyl('plast_blk', p[0], p[1] - .055, p[2], .015, .05, 8, .002); rbox(L('court', 2300), p[0], p[1] - .115, p[2], .052, .066, .052, .0259, 2)
for x, z in ((-.3, 7), (4.8, 7.2), (1, 10.5), (5.2, 13), (-1.2, 13)): light('string_%d_%d' % (x, z), 'point', x, 3.0, z, 'court', 260, 2300, 6.5, room='court')
for x, y, z, ry in ((-2.98, 2.3, 12.5, -90), (3.4, 2.45, 16.03, 0), (8.1, 2.9, 4.6, 90)): put('bulkhead_court', x, y, z, ry, col='none')
for n, x, z, ry in (('crate_yellow', 7.7, 15.1, 90), ('crate_red', 7.72, 14.75, 90)): put(n, x, 0, z, ry)
put('crate_yellow', 7.7, .285, 15.1, 84, col='none'); put('chairs_stacked', 3.6, 0, 15.6, 180)
for x, z, ry, p in ((1.6, 5.0, 20, 'stand'), (2.2, 14.6, 170, 'stand'), (3.1, 13.9, 220, 'stand'), (1.4, 14.9, 160, 'lean'), (6.6, 14.6, 200, 'stand'), (6.0, 15.0, 190, 'lean'), (3.4, 5.0, -30, 'stand'), (4.0, 9.6, 90, 'stand'), (2.1, 9.4, 0, 'stand'), (2.9, 9.9, 230, 'stand'), (-.8, 5.2, 40, 'stand'), (7.1, 10.0, -90, 'stand'), (1.7, 11.2, 60, 'stand'), (2.6, 11.9, 200, 'stand'), (3.0, 7.0, 300, 'stand'), (2.2, 7.7, 120, 'stand')): spot('court', x, 0, z, ry, p, 'smoke air call_home stretch hang coffee beer' if p == 'stand' and x < 3.2 and z > 13 else '')
spot('court', 2.6, 0, 15.45, 180, 'sit'); spot('court', 3.2, 0, 15.45, 180, 'sit')
zone('court', -3, 8.1, -.2, 9, 4, 16.05, 'court')
print('terrace'); redraw()

# ------ passage and box office
St.room = 'box'; view((1.5, 1.65, .4), (.6, 1.4, 4), 18)
with obj('passage', layer='Ground'):
    wall(None, 'cream_plaster', (-.08, 0), (-.08, 3.85), 0, 3.05, .16, [(1.45, 2.75, 1.02, 2.08)], 'wood_dark'); wall('cream_plaster', None, (3.08, 0), (3.08, 3.85), 0, 3.05, .16, [(2.2, 3.1, 0, 2.08)], 'cream_paint'); plate('cream_plaster', [(0, 0), (3, 0), (3, 3.85), (0, 3.85)], 3.05, False)
    room_box(-3, -.16, .3, 3.85, 0, 2.6, 'white_plaster', 'planks', 'ceil_white', dict(E=[(1.15, 2.45, 1.02, 2.08)], N=[(.6, 1.45, 0, 2.12)]), base='wood_dark', reveal='wood_dark'); box('dark_grey', 3.12, 0, 2.65, .06, 2.08, .9, .004)
with obj('pass_fix', col='none'):
    skirting('dark_grey', (0, 0), (0, 3.85), 0, .22, -1); skirting('dark_grey', (3, 0), (3, 2.15), 0, .22, 1); [ibeam('cream_paint', 0, z, 3, z, 3.05, .16, .12) for z in (1.0, 2.9)]; box('wood_counter', -.06, .98, 2.1, .42, .045, 1.4, .006); [box('wood_dark', .006, y, 2.1, .03, .07, 1.42, .004) for y in (2.06,)]; card('papers', 'billets', (.0, 2.33, 2.1), (1, 0, 0), .95, 0, lift=.006)
    for i, z in enumerate((.55, 1.35)): box('blk_metal', 2.985, .85, z, .03, 1.16, .74, .004); card('posters', 'poster%d' % (i * 2 + 1), (2.968, 1.43, z), (-1, 0, 0), .70, 0, lift=.002)
    taped('p_nosmoke', .003, 1.7, .9, (1, 0, 0), .16); stick_wall((3, .2), (3, 2.1), .5, 2.2, 22, 1, seed=201, scr=5, clump=3); stick_wall((0, .1), (0, 1.35), .5, 2.1, 16, -1, seed=202, scr=4, clump=2); paper('nopublic', 3.085, 1.6, 2.65, (-1, 0, 0), .3, 0, 0, lift=.006)
    box('oak', -.40, .76, 2.1, .56, .03, 1.7, .004); [box('oak', -.62, 0, z, .05, .76, .05, .004) for z in (1.3, 2.9)]; box('blk_metal', -2.85, 0, 1.4, .3, 1.7, .9, .006); taped('day', -2.99, 1.5, 2.6, (1, 0, 0), .21); taped('rider', -2.99, 1.5, 2.9, (1, 0, 0), .19)
for n, x, y, z, ry in (('laptop_mail', -.42, .79, 2.4, -90), ('till', -.36, .79, 1.75, -90), ('cardreader', -.05, 1.026, 2.45, 90), ('metal_toolbox', -.42, .79, 2.8, -90), ('clipboard', -.40, .79, 2.08, -80), ('mug', -.58, .79, 2.65, 0), ('gaffer_w', -.55, .79, 1.45, 0), ('radio', -.3, .76, 1.42, 200), ('chair_cafe', -1.0, 0, 1.75, 90), ('SchoolChair_01', -1.0, 0, 2.5, 90), ('bin', -.4, 0, .6, 0), ('cardboard_box_01', -2.6, 0, 3.4, 0)): put(n, x, y, z, ry, col='box' if n == 'cardboard_box_01' else 'none')
put('pendant_resto', -1.4, 1.95, 2.0, 0, col='none'); light('box', 'point', -1.4, 1.9, 2.0, 'box', 500, 2700, 4.5); put('bulkhead_court', 1.5, 3.03, 2.0, 0, rx=-90, col='none'); light('pass', 'point', 1.5, 2.75, 2.0, 'court', 420, 2600, 5.5)
spot('box', -1.0, 0, 1.75, 90, 'sit', 'tickets', (.8, 1.6, 1.9)); spot('box', -1.0, 0, 2.5, 90, 'sit', '', (.8, 1.6, 2.4))
for x, z, ry, p in ((.55, .75, 160, 'stand'), (2.45, .8, 200, 'stand'), (2.6, 3.3, -90, 'lean'), (.5, 3.35, 90, 'stand'), (1.5, 1.5, 180, 'stand')): spot('door', x, 0, z, ry, p, 'guard' if z < 1 else '')
zone('box', -3, -.16, -.1, 2.6, .3, 3.85, 'small'); zone('door', 0, 3, -.1, 3.05, 0, 4.0, 'corridor')
leaf('box', -2.4, 0, 4.0, 0, .85, 2.1, 'dark_grey', 'flush', -92, 'cream_paint', room='box', en='Box office', fr='Billetterie')
with obj('box_frame', col='none'): frame('dark_grey', (-2.4, 4.0), (-1.55, 4.0), 0, 2.12, .30)
print('box office'); redraw()
finish(); own = PARTS_OF['up_parts']; write_dsm(ART + '/Mesh/up_parts.dsm', [(n, LIB[n]) for n in own]); write_mats()
snap('u0', (1.5, 1.65, 1.2), (1.6, 2.4, 15), 16); snap('u1', (7.2, 1.65, 14.8), (-1.5, 1.9, 5), 15); snap('u2', (2.0, 1.65, 4.8), (-3, 2.2, 12), 15); snap('u3', (2.3, 1.65, .6), (-.4, 1.4, 2.6), 16)
