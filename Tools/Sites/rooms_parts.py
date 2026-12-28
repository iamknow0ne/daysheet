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
with part('globe_x'): tube('blk_metal', [(0, 0, 0), (0, -.55, 0)], .008, 8); cyl('blk_metal', 0, -.03, 0, .05, .03, 16); cyl('brass', 0, -.60, 0, .045, .06, 16, .004); lathe(L('x', 2700), [(0, -.86), (.08, -.845), (.125, -.80), (.14, -.735), (.125, -.67), (.08, -.625), (.04, -.60)], 0, 0, 0, 22)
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
