"""Rooms: new things that more than one house uses. Front is -z, the origin is on the floor, or on the wall or ceiling for things that hang."""
bringing = Plan.made
with part('crashmat'): rbox('mat_blue', 0, 0, 0, 2.0, .30, 1.2, .04, 3, .012); [box('tape_w', x, .06, -.602, .14, .05, .006, .001) for x in (-.6, .6)]
with part('gymbench'):
    box('oak', 0, .27, 0, 2.6, .035, .24, .008); box('oak', 0, .10, 0, 2.3, .08, .03, .004)
    for x in (-1.05, 1.05): box('oak', x, .04, 0, .05, .23, .20, .005); box('rubber', x, 0, 0, .06, .04, .34, .005)
with part('wallbars'):
    for x in (-.45, .45): box('oak', x, 0, -.09, .04, 2.5, .15, .005)
    for i in range(13): tube('oak', [(-.45, .16 + i * .175, -.10), (.45, .16 + i * .175, -.10)], .018, 10)
    [box('blk_metal', x, y, -.012, .05, .05, .024, .002) for x in (-.45, .45) for y in (.3, 2.2)]
with part('hoop'):                                                              # folded up under the ceiling for the show
    box('p_white', 0, -.95, -1.15, 1.2, .9, .03, .006); [box('tape_red', x, -.80, -1.168, .03, .36, .004, 0) for x in (-.29, .29)]; [box('tape_red', 0, y, -1.168, .61, .03, .004, 0) for y in (-.80, -.47)]
    lathe('p_orange', [(.215, -.01), (.235, -.01), (.235, .01), (.215, .01)], 0, -.80, -1.42, 28, sharp=30); [tube('net', [(.225 * math.cos(a), -.81, -1.42 + .225 * math.sin(a)), (.15 * math.cos(a + .35), -1.02, -1.42 + .15 * math.sin(a + .35)), (.13 * math.cos(a), -1.2, -1.42 + .13 * math.sin(a))], .004, 4, 0, False) for a in np.linspace(0, 6.283, 13)[:-1]]
    for x in (-.35, .35): beam('blk_metal', (x, -.1, 0), (x, -.55, -1.13), .05, .05); beam('blk_metal', (x, -.75, -.02), (x, -.75, -1.13), .05, .05)
    box('blk_metal', 0, -.9, -.02, .9, .9, .03, .004)
with part('barrier'):                                                           # one metre of crowd barrier; the crowd is at -z
    box('steel', 0, 0, -.52, .98, .012, .60, .002); box('steel', 0, 0, .10, .98, .025, .62, .003); quad('grating', (-.49, .013, -.82), (.49, .013, -.82), (.49, .013, -.24), (-.49, .013, -.24), (0, 1, 0)); box('alu', 0, .05, -.20, .96, 1.02, .012, .001); tube('alu', [(-.49, 1.13, -.19), (.49, 1.13, -.19)], .035, 14); [tube('alu', [(x, .02, -.18), (x, 1.12, -.18)], .024, 10) for x in (-.46, .46)]; [tube('alu', [(x, 1.05, -.17), (x, .03, .36)], .018, 8) for x in (-.46, .46)]
with part('locker3'):
    box('p_grey', 0, .1, 0, .90, 1.75, .48, .005)
    for i in range(3): x = -.3 + i * .3; box('p_teal' if i != 1 else 'p_grey', x, .13, -.245, .285, 1.69, .012, .003); [box('blk_paint', x, 1.62 + k * .035, -.253, .15, .008, .004, 0) for k in range(4)]; box('chrome', x + .10, .95, -.258, .02, .07, .014, .003)
    [box('dark_grey', x, 0, z, .05, .1, .05, .002) for x in (-.40, .40) for z in (-.18, .18)]
with part('bench_wood'): [box('oak', 0, .42, z, 1.8, .03, .10, .005) for z in (-.13, 0, .13)]; [box('blk_metal', x, 0, 0, .04, .42, .34, .004) for x in (-.75, .75)]
with part('keg'): lathe('steel', [(.16, 0), (.19, 0), (.19, .05), (.18, .07), (.20, .12), (.20, .24), (.206, .26), (.20, .28), (.20, .42), (.206, .44), (.20, .46), (.18, .54), (.19, .56), (.19, .62), (.175, .62), (.175, .57), (0, .56)], 0, 0, 0, 24, sharp=30); cyl('blk_metal', 0, .56, 0, .03, .04, 12)
with part('panel_x'): box('p_white', 0, -.012, 0, .60, .012, .60, .002); quad(L('x', 4000), (-.27, -.0125, -.27), (.27, -.0125, -.27), (.27, -.0125, .27), (-.27, -.0125, .27), (0, -1, 0))
with part('batten_x'): St_put('batten_foyer', 0, 0, 0)
LIB['batten_x'] = Geo(); [LIB['batten_x'].by.setdefault('L.x.4300' if m.startswith('L.') else m, []).extend(ch) for m, ch in LIB['batten_foyer'].by.items()]
for a_, b_ in (('pendant_x', 'pendant_resto'), ('bulkhead_x', 'bulkhead_court')): LIB[a_] = Geo(); [LIB[a_].by.setdefault('L.x.2600' if m.startswith('L.') else m, []).extend(ch) for m, ch in LIB[b_].by.items()]
with part('sports_x'):                                                          # a tube behind a cage, for halls where balls fly
    St_put('batten_x', 0, 0, 0); [tube('p_white', [(x, 0, -.10), (x, -.14, -.09), (x, -.14, .09), (x, 0, .10)], .004, 5, .03) for x in np.arange(-.6, .61, .1)]; [tube('p_white', [(-.62, -.14, z), (.62, -.14, z)], .004, 5) for z in (-.08, 0, .08)]
with part('globe_x'): tube('blk_metal', [(0, 0, 0), (0, -.55, 0)], .008, 8); cyl('blk_metal', 0, -.03, 0, .05, .03, 16); cyl('brass', 0, -.60, 0, .045, .06, 16, .004); lathe(L('x', 2700), [(.14 * math.sin(t), -.735 - .14 * math.cos(t)) for t in np.linspace(.001, 2.80, 15)], 0, 0, 0, 32, sharp=80)
with part('bulb_x'): tube('rubber', [(0, 0, 0), (0, -.42, 0)], .004, 6); cyl('blk_metal', 0, -.50, 0, .02, .08, 12, .003); lathe(L('x', 2500), [(0, -.60), (.02, -.597), (.034, -.57), (.030, -.54), (.017, -.50)], 0, 0, 0, 14)
with part('shade_x'):                                                           # enamel dish of a workshop
    tube('blk_metal', [(0, 0, 0), (0, -.5, 0)], .009, 8); lathe('p_green', [(.03, -.50), (.05, -.52), (.06, -.58), (.12, -.62), (.23, -.70), (.235, -.715)], 0, 0, 0, 26, sharp=30); lathe('p_white', [(.23, -.712), (.115, -.63), (.05, -.60)], 0, 0, 0, 26); lathe(L('x', 3000), [(0, -.70), (.03, -.69), (.042, -.66), (.02, -.61)], 0, 0, 0, 14)
with part('tubeline_x'): box('blk_metal', 0, -.05, 0, 1.5, .05, .06, .004); box(L('x', 3000), 0, -.062, 0, 1.44, .013, .035, .004)
with part('sconce_x'): box('brass', 0, -.09, -.012, .10, .18, .024, .006); tube('brass', [(0, -.02, -.02), (0, -.05, -.09), (0, .02, -.13)], .008, 8, .03); lathe('brass', [(.0, .02), (.045, .025), (.05, .04)], 0, 0, -.13, 16); lathe(L('x', 2500), [(.045, .04), (.075, .09), (.07, .15), (.045, .19)], 0, 0, -.13, 18)
with part('hoist'): cyl('yellow_paint', 0, 0, 0, .10, .26, 18, .012); box('dark_grey', .13, .03, 0, .10, .18, .16, .01); tube('galva', [(0, .26, 0), (0, .32, 0)], .02, 8); cyl('canvas' if 'canvas' in MATS else 'cloth_blk', .02, -.36, .05, .085, .30, 14, .01)
with part('par'): lathe('blk_metal', [(0, .32), (.07, .31), (.085, .26), (.10, .10), (.105, 0), (.112, 0), (.112, -.02), (.10, -.02), (.098, .09), (0, .1)], 0, -.42, 0, 20, sharp=30); tube('blk_metal', [(-.13, -.22, 0), (-.13, -.03, 0), (.13, -.03, 0), (.13, -.22, 0)], .010, 7, .03); cyl('blk_metal', 0, -.04, 0, .025, .06, 10)
with part('par_x'): St_put('par', 0, 0, 0); cyl(L('x', 2700), 0, -.39, 0, .095, .008, 18, .001)
with part('stage_curtain_track'): box('blk_metal', 0, -.05, 0, 2, .05, .05, .003)
with part('school_table'): box('oak', 0, .70, 0, 1.3, .03, .65, .008); box('p_yellow', 0, .685, 0, 1.302, .014, .652, .004); [tube('p_grey', [(sx * .58, 0, sz * .26), (sx * .58, .69, sz * .26)], .016, 10) for sx in (-1, 1) for sz in (-1, 1)]; [tube('p_grey', [(sx * .58, .64, -.26), (sx * .58, .64, .26)], .012, 8) for sx in (-1, 1)]
for c_ in ('p_red', 'p_blue', 'p_green', 'p_yellow'):
    with part('school_chair_' + c_[2:]):
        rbox(c_, 0, .43, -.01, .40, .018, .38, .009, 2); rbox(c_, 0, .62, .19, .38, .20, .016, .008, 2); [tube('p_grey', [(s * .17, 0, -.18), (s * .16, .43, -.15), (s * .16, .43, .15), (s * .17, 0, .20)], .010, 8, .03) for s in (-1, 1)]; [tube('p_grey', [(s * .16, .43, .15), (s * .15, .80, .20)], .010, 8) for s in (-1, 1)]
with part('ball'): lathe('p_orange', [(.12 * math.sin(a), .12 - .12 * math.cos(a)) for a in np.linspace(0, math.pi, 11)], 0, 0, 0, 18, sharp=60); [lathe('blk_paint', [(.1205, .118), (.1205, .122)], 0, 0, 0, 20)]
with part('boiler'): cyl('p_white', 0, 0, 0, .27, 1.05, 24, .03); [tube('brass', [(x, .02, -.05), (x, -.28, -.05), (x, -.28, .22)], .011, 8, .04) for x in (-.12, .12)]; cyl('plast_grey', 0, .16, -.262, .04, .02, 16, .003, 'z')
with part('extinguisher'): St_put('korean_fire_extinguisher_01', 0, 0, 0)
with part('trolley'): [box('steel', 0, y, 0, .9, .025, .55, .004) for y in (.18, .52, .86)]; [tube('steel', [(sx * .43, .08, sz * .25), (sx * .43, .98, sz * .25)], .012, 8) for sx in (-1, 1) for sz in (-1, 1)]; [cyl('rubber', sx * .43 - .012, .04, sz * .25, .04, .024, 12, .003, 'x') for sx in (-1, 1) for sz in (-1, 1)]
def ball_(mat, x, y, z, a, b, c, n=16, m=9, ry=0, rx=0):
    """An ellipsoid."""
    with at(x, y, z, ry, (a, b, c), rx): lathe(mat, [(math.sin(t), -math.cos(t)) for t in np.linspace(0, math.pi, m)], 0, 0, 0, n, sharp=80)
with part('cat'):                                                                # asleep, as always
    fur = 'cloth_grey'; ball_(fur, 0, .095, 0, .21, .095, .165); ball_(fur, .11, .085, -.07, .10, .08, .11); ball_(fur, -.12, .085, -.05, .11, .085, .12); ball_(fur, .165, .085, -.135, .065, .056, .062); [cyl(fur, .165 + s * .036, .125, -.13, .020, .035, 8, .002, 'y', .003) for s in (-1, 1)]; ball_('cloth_white', .175, .07, -.185, .028, .022, .022); tube(fur, [(-.20, .05, .06), (-.24, .035, -.06), (-.16, .03, -.17), (.0, .035, -.21), (.11, .04, -.20)], .024, 10, .1)
with part('baffle'): rbox('p_x', 0, -.62, 0, 1.8, .60, .06, .02, 2); [tube('galva', [(x, 0, 0), (x, -.03, 0)], .004, 5) for x in (-.7, .7)]
with part('column_round'): cyl('conc', 0, 0, 0, .16, 1, 28, .002)
with part('number_rail'): tube('steel', [(-.9, 1.55, 0), (.9, 1.55, 0)], .016, 10); [tube('steel', [(x, 0, 0), (x, 1.9, 0)], .018, 10) for x in (-.9, .9)]; box('steel', 0, 1.88, 0, 1.8, .03, .30, .003); [tube('steel', [(-.85 + i * .1, 1.55, -.02), (-.85 + i * .1, 1.50, -.06), (-.85 + i * .1, 1.54, -.08)], .006, 6, .02) for i in range(18)]; [box('p_white', -.85 + i * .1, 1.575, -.02, .045, .045, .003, 0) for i in range(18)]; [box('steel', x, 0, 0, .04, .03, .5, .003) for x in (-.9, .9)]
with part('eames'): rbox('p_orange', 0, .42, .0, .44, .02, .42, .01, 2); rbox('p_orange', 0, .52, .20, .42, .30, .02, .01, 2); [tube('steel', [(sx * .20, 0, sz * .20), (sx * .13, .42, sz * .12)], .009, 8) for sx in (-1, 1) for sz in (-1, 1)]
def rivet(x, y, z, n, r=.013, mat='p_x'):
    """A round head on a plate; n: the way it looks ('x', 'z' or minus)."""
    ax = n[-1]; s = -1 if n[0] == '-' else 1; lathe(mat, [(r, 0), (r * .75, s * r * .6), (0, s * r * .85)] if s > 0 else [(0, s * r * .85), (r * .75, s * r * .6), (r, 0)], x, y, z, 6, ax, 60)
with part('rivcol'):                                                             # a riveted column, 5.5 m, flanges to -x and +x
    for s in (-1, 1): box('p_x', s * .14, 0, 0, .016, 5.5, .26, .002); [box('p_x', s * .11, 0, z, .055, 5.5, .012, .001) for z in (-.10, .10)]
    box('p_x', 0, 0, 0, .27, 5.5, .012, .001); box('p_x', 0, 0, 0, .52, .03, .46, .003); box('p_x', 0, .03, 0, .40, .34, .012, .002); box('p_x', 0, 5.42, 0, .50, .08, .34, .003); [box('p_x', s * .16, 5.0, 0, .12, .42, .014, .002) for s in (-1, 1)]
    for s in (-1, 1):
        for i in range(27): [rivet(s * .148, .12 + i * .2, z, 'x' if s > 0 else '-x') for z in (-.095, .095)]
        [rivet(s * .2, .032, z, 'x') for z in (-.16, .16)][:0]
    [cyl('p_x', sx * .21, .03, sz * .17, .02, .03, 6, .002) for sx in (-1, 1) for sz in (-1, 1)]
with part('girder'):                                                             # 4.5 m of riveted girder, runs along z, its top at y = 0
    box('p_x', 0, -.55, 0, .014, .55, 4.5, .001); [box('p_x', 0, y, 0, .24, .016, 4.5, .002) for y in (-.55, -.016)]; [box('p_x', s * .03, y, 0, .05, .05, 4.5, .001) for s in (-1, 1) for y in (-.53, -.07)]; [box('p_x', s * .03, -.5, z, .05, .45, .05, .001) for s in (-1, 1) for z in (-1.5, 0, 1.5)]
    for s in (-1, 1): [rivet(s * .056, y, -2.15 + i * .195, 'x' if s > 0 else '-x', .011) for i in range(23) for y in (-.505, -.045)]
with part('lore'):                                                               # a coal tub
    prof = [(-.38, .34), (-.62, 1.15), (.62, 1.15), (.38, .34)]
    for (a, b), (c, d) in zip(prof, prof[1:] + prof[:1]):
        if b == d == 1.15: continue
        n = np.array([b - d, c - a]); n = n / np.linalg.norm(n); n = n if n[0] * (a + c) + n[1] * (b + d - 1.5) > 0 else -n
        for sg, o in ((1, 0), (-1, .012)): quad('rusty', (a - n[0] * o, b - n[1] * o, -.75), (c - n[0] * o, d - n[1] * o, -.75), (c - n[0] * o, d - n[1] * o, .75), (a - n[0] * o, b - n[1] * o, .75), (n[0] * sg, n[1] * sg, 0))
    for z in (-.75, .75):
        for sg, o in ((1, 0), (-1, -.012)): St.geo.add('rusty', [(x, y, z + (o if z > 0 else -o)) for x, y in prof], [(0, 0, sg * (1 if z > 0 else -1))] * 4, [(x, y) for x, y in prof], [[0, 1, 2], [0, 2, 3]])
    [box('iron', 0, y, z, w, .05, .05, .004) for y, w in ((1.12, 1.30), (.70, 1.04)) for z in (-.77, .77)]; [box('iron', s * .63, 1.12, 0, .05, .05, 1.58, .004) for s in (-1, 1)]; box('iron', 0, .26, 0, .7, .09, 1.7, .006); [cyl('iron', sx * .36 - .03, .17, sz * .45, .17, .06, 20, .01, 'x') for sx in (-1, 1) for sz in (-1, 1)]; [tube('iron', [(-.36, .17, z), (.36, .17, z)], .03, 8) for z in (-.45, .45)]; tube('iron', [(0, .3, -.85), (0, .3, -1.0), (0, .22, -1.04)], .025, 8, .03)
with part('kaue_hook'):                                                          # a miner's clothes hanger: up and down on a chain. y = 0 is the ring it hangs by
    tube('steel', [(0, 0, 0), (0, -.10, 0)], .008, 6); lathe('steel', [(.13, -.30), (.15, -.30), (.17, -.12), (.155, -.12)], 0, 0, 0, 14, sharp=30); lathe('steel', [(0, -.29), (.14, -.29)], 0, 0, 0, 14); [tube('steel', [(.15 * math.cos(a), -.27, .15 * math.sin(a)), (.21 * math.cos(a), -.36, .21 * math.sin(a)), (.23 * math.cos(a), -.32, .23 * math.sin(a))], .007, 6, .02) for a in (0, 1.57, 3.14, 4.71)]
with part('barrel_table'): lathe('oak', [(.26, 0), (.31, .2), (.335, .45), (.31, .72), (.27, .92)], 0, 0, 0, 24, sharp=60); [lathe('iron', [(r, y), (r + .006, y), (r + .006, y + .05), (r, y + .05)], 0, 0, 0, 24, sharp=30) for r, y in ((.283, .08), (.327, .32), (.330, .56), (.292, .80))]; cyl('oak', 0, .92, 0, .38, .04, 28, .008)
with part('washbasin_round'): lathe('porcelain', [(.12, 0), (.14, .05), (.10, .3), (.12, .55), (.52, .72), (.58, .84), (.55, .86), (.48, .76), (.10, .66), (0, .66)], 0, 0, 0, 30, sharp=50); cyl('steel', 0, .66, 0, .05, .55, 16, .004); [tube('chrome', [(.05 * math.cos(a), 1.1, .05 * math.sin(a)), (.26 * math.cos(a), 1.12, .26 * math.sin(a)), (.28 * math.cos(a), 1.04, .28 * math.sin(a))], .011, 8, .03) for a in np.arange(0, 6.28, 1.047)]
with part('mirrorball'): lathe('chrome', [(.25 * math.sin(a), -.25 * math.cos(a)) for a in np.linspace(0, math.pi, 13)], 0, -.55, 0, 22, sharp=5); tube('steel', [(0, 0, 0), (0, -.3, 0)], .006, 6); cyl('blk_metal', 0, -.31, 0, .04, .05, 12)
with part('kebab'): cyl('steel', 0, 0, 0, .24, .03, 22); lathe('food_meat', [(.05, .06), (.13, .10), (.19, .32), (.20, .46), (.17, .56), (.05, .60)], 0, 0, 0, 18, sharp=60); tube('steel', [(0, .03, 0), (0, .75, 0)], .012, 8); box('steel', 0, 0, .27, .4, .8, .05, .006); [box('L.gear.3', 0, .12 + i * .15, .243, .3, .05, .004, 0) for i in range(4)]
with part('dishrack'): rbox('food_bread', 0, 0, 0, .2, .07, .13, .03, 2, .01)
with part('chandelier'):                                                         # 2.6 m across, three crowns of lights; y = 0 is the hook in the ceiling rose, lights about 4 m below
    tube('brass', [(0, 0, 0), (0, -3.3, 0)], .014, 8); lathe('brass', [(0, -4.9), (.05, -4.86), (.10, -4.72), (.05, -4.6), (.07, -4.4), (.18, -4.2), (.10, -4.0), (.05, -3.8), (.09, -3.6), (.14, -3.5), (.04, -3.3)], 0, 0, 0, 18, sharp=50)
    for r_, y_, n_ in ((1.3, -4.25, 16), (.85, -3.75, 10), (.45, -3.35, 6)):
        lathe('brass', [(r_ - .02, y_ - .05), (r_ + .03, y_ - .05), (r_ + .035, y_ + .03), (r_ - .02, y_ + .03)], 0, 0, 0, 40, sharp=30)
        for i in range(n_):
            a = i * 6.2832 / n_; c, s = math.cos(a), math.sin(a); tube('brass', [(.06 * c, y_ - .12, .06 * s), (r_ * .55 * c, y_ - .26, r_ * .55 * s), (r_ * c, y_ - .06, r_ * s)], .010, 6, .25); cyl('brass', r_ * c, y_ + .03, r_ * s, .045, .02, 12, .004); cyl('cloth_white', r_ * c, y_ + .05, r_ * s, .013, .10, 8, .002); lathe('L.x.2300', [(0, .15), (.016, .165), (.017, .19), (.0, .235)], r_ * c, y_, r_ * s, 8)
            b = a + 3.1416 / n_; tube('crystal', [(r_ * math.cos(a), y_ - .05, r_ * math.sin(a)), (r_ * .98 * math.cos(b), y_ - .24, r_ * .98 * math.sin(b)), (r_ * math.cos(a + 6.2832 / n_), y_ - .05, r_ * math.sin(a + 6.2832 / n_))], .013, 5, .2, False); lathe('crystal', [(0, -.16), (.022, -.10), (0, -.02)], r_ * math.cos(b), y_ - .22, r_ * math.sin(b), 6, sharp=5)
    for i in range(16): a = i * .3927; tube('crystal', [(.12 * math.cos(a), -3.32, .12 * math.sin(a)), (.6 * math.cos(a), -3.75, .6 * math.sin(a)), (1.28 * math.cos(a), -4.2, 1.28 * math.sin(a))], .010, 5, .3, False)
with part('kachelofen'):                                                         # a tiled stove
    box('tile_green', 0, .18, -.45, 1.0, 1.15, .75, .015); box('tile_green', 0, 1.33, -.42, .82, .75, .6, .015); [box('p_green', 0, y, -.44, w, .07, d, .015) for y, w, d in ((.12, 1.08, .82), (1.28, 1.08, .82), (2.05, .92, .70))]; [box('iron', s * .42, 0, -.45 + z, .08, .13, .08, .01) for s in (-1, 1) for z in (-.28, .28)]; box('iron', 0, .42, -.835, .38, .34, .03, .01); box('L.gear.3', 0, .47, -.852, .22, .07, .004, 0); box('iron', 0, .82, -.835, .30, .12, .03, .008); cyl('iron', 0, 2.1, -.42, .07, .7, 16)
with part('rosette'): lathe('p_x', [(.0, -.09), (.05, -.085), (.09, -.05), (.16, -.06), (.22, -.03), (.30, 0)], 0, 0, 0, 18, sharp=60); [lathe('p_x', [(0, -.05), (.05, -.035), (.07, 0)], .15 * math.cos(a), 0, .15 * math.sin(a), 8) for a in np.arange(0, 6.2, .7854)]
with part('capital'):                                                            # on a pilaster .7 wide; the wall is at z = 0
    box('p_x', 0, 0, -.09, .74, .07, .18, .012); box('p_x', 0, .07, -.08, .64, .34, .15, .01); [lathe('p_x', [(0, 0), (.05, .02), (.08, 0), (.13, .02), (.15, -.02)], s * .30, .28, -.17, 16, 'z') for s in (-1, 1)]; [ball_('p_x', x, .16, -.15, .06, .11, .05, 10, 7) for x in (-.18, 0, .18)]; box('p_x', 0, .41, -.11, .86, .08, .24, .014)
with part('crate_bench'):                                                        # a board on beer crates; somebody meant to replace it in 2009
    [St_put(['crate_red', 'crate_yellow'][i % 2], -.62 + i * .62, 0, 0, i * 3 - 3) for i in range(3)]; box('timber', 0, .285, 0, 1.75, .04, .30, .006)
with part('crate_table'): [St_put(['crate_yellow', 'crate_red'][(i + j) % 2], -.21 + i * .42, .285 * j, 0, 2 - j * 3) for i in range(2) for j in range(2)]; box('timber', 0, .57, 0, 1.1, .04, .62, .006)
with part('woodstove'):
    cyl('iron', 0, .14, -.45, .30, .72, 26, .02); cyl('iron', 0, .86, -.45, .34, .04, 26, .008); cyl('iron', 0, .90, -.45, .075, 1.9, 16); [cyl('iron', .2 * math.cos(a), 0, -.45 + .2 * math.sin(a), .02, .15, 8) for a in (.8, 2.4, 3.9, 5.5)]; box('iron', 0, .36, -.755, .30, .28, .03, .01); box('L.gear.3', 0, .42, -.772, .20, .12, .004, 0); tube('steel', [(.13, .5, -.77), (.13, .5, -.80), (.13, .42, -.80), (.13, .42, -.77)], .007, 6, .01); box('blk_metal', 0, .0, -.5, .95, .012, 1.1, .002)
with part('robot'):                                                              # what a stage carpenter does in February
    cyl('rusty', 0, .95, 0, .30, .82, 24, .03); box('rusty', 0, 1.86, 0, .42, .34, .36, .02); [cyl('L.neon.4', s * .10, 2.03, -.185, .045, .02, 14, .004, 'z') for s in (-1, 1)]; box('iron', 0, 1.92, -.19, .22, .03, .02, .002); cyl('iron', 0, 1.77, 0, .08, .10, 14); [tube('galva', [(s * .30, 1.68, 0), (s * .55, 1.55, -.05), (s * .62, 1.1, -.18), (s * .55, .92, -.40)], .045, 10, .15) for s in (-1, 1)]; [tube('galva', [(s * .14, .97, 0), (s * .17, .5, -.05), (s * .16, .12, 0)], .06, 12, .1) for s in (-1, 1)]; [box('iron', s * .17, 0, -.06, .20, .12, .36, .02) for s in (-1, 1)]; [lathe('brass', [(.06, 0), (.09, .005), (.09, .02), (.06, .025)], 0, 1.35, -.305, 18, 'z')]; tube('iron', [(0, 2.2, 0), (0, 2.38, 0)], .01, 6); ball_('p_red', 0, 2.41, 0, .035, .035, .035, 10, 7); St_put('old_tyre', 0, 0, .0, 0, .001) if False else None
with part('wedge_board'): box('timber', 0, 0, 0, 1, .03, .2, .004)
with part('downlight_x'): cyl('blk_metal', 0, -.16, 0, .085, .16, 20, .006); cyl(L('x', 3000), 0, -.165, 0, .07, .008, 20, .001)
