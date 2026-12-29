"""The hotels of the days off, from the inside, made with the Rooms builder's kit (rooms_kit.py). One plan; signs, colours and the front change with SPEC['style'].
What one remembers: a real bed, a door that locks, a bathroom of one's own, a fire that is only a film, and the same carpet as in every hotel of one's life."""
ST_ = SPEC.get('style', 'nl'); NL = ST_ == 'nl'; FLAT = ST_ in ('nl', 'de', 'mo'); HB = SPEC['building'][0]['r']; HH = SPEC['building'][0]['h']; DAY = ST_ in ('be', 'mo'); PLAIN = ST_ in ('nl', 'de', 'mo')
DX, DZ = HB[0] - 2, HB[2] - 13          # everything below is written for a house that stands at x 2..30, z 13..27; shift() carries it to its place at the end. The bistro stays where it is
_h = dict(sofa=('hsofa', 'harm'), table='htable', bchair='bistro_wood', lampk='shade', bath='tile_white', roof='tiles_red')
C = dict(nl=dict(wall='gypsum', warm='p_grey', carpet='h_carpet', floor='h_planks', head='h_oak', runner='p_teal', cur='curtain_blue', door='h_oak', trim='p_anthracite', out='gypsum', low='p_anthracite', frame='dark_grey', accent='p_orange', bistro='brick_dutch', bfront='p_green', bwall='stucco_warm', desk='h_oak'),
         cz=dict(wall='stucco', warm='stucco_green', carpet='h_carpet_red', floor='parquet', head='wood_dark', runner='p_ox', cur='curtain_green', door='wood_dark', trim='wood_dark', out='stucco_warm', low='stone_base', frame='p_white', accent='p_ox', bistro='stucco', bfront='wood_dark', bwall='stucco_green', desk='wood_dark', sofa=('Sofa_01', 'GreenChair_01'), table='CoffeeTable_01', lampk='globe', bath='tile_cement'),
         de=dict(wall='gypsum', warm='h_walnut', carpet='h_carpet_brown', floor='h_marble', head='h_walnut', runner='p_orange', cur='curtain_cream', door='h_walnut', trim='h_walnut', out='conc_light', low='p_brown', frame='p_brown', accent='brass', bistro='stucco', bfront='p_ox', bwall='stucco_warm', desk='h_walnut', lampk='globe'),
         fr=dict(wall='gypsum', warm='gypsum', carpet='tile_red', floor='tile_red', head='timber', runner='p_blue', cur='curtain_cream', door='p_blue', trim='p_white', out='gypsum', low='gypsum', frame='p_blue', accent='p_blue', bistro='stucco_warm', bfront='p_blue', bwall='gypsum', desk='timber', bath='tile_white'),
         be=dict(wall='stucco', warm='stucco_green', carpet='planks', floor='tile_cement', head='wood_dark', runner='p_blue', cur='curtain_cream', door='wood_dark', trim='wood_dark', out='brick_dutch', low='brick_dutch', frame='p_white', accent='p_blue', bistro='brick_dutch', bfront='p_red', bwall='tile_white', desk='wood_dark', sofa=('Sofa_01', 'GreenChair_01'), table='CoffeeTable_01', lampk='globe'),
         mo=dict(wall='gypsum', warm='p_sky', carpet='h_carpet', floor='lino_grey', head='h_oak', runner='p_sky', cur='curtain_blue', door='p_sky', trim='p_white', out='boards_white', low='boards_white', frame='p_white', accent='p_sky', bistro='boards_white', bfront='p_red', bwall='p_cream', desk='h_oak'))[ST_]
C = dict(_h, **C)
mats(dict(h_walnut=_t('rosewood_veneer1', 1.2, (.95, .80, .62), (.15, .75)), h_marble=_t('terrazzo_tiles', 2, (1.25, 1.12, .92), (.35, .95)), h_carpet_brown=_t('dirty_carpet', 1.6, (.62, .42, .26), (0, .2)), conc_light=_t('concrete_wall_008', 2.5, (1.25, 1.22, 1.12), (0, .35)), h_planks=_t('wood_floor_worn', 2.4, (1.25, 1.12, .98), (.15, .8)), h_felt=_t('hessian_230', .4, (.42, .46, .50), (0, .15)), h_carpet=_t('dirty_carpet', 1.6, (.42, .52, .72), (0, .2)), h_carpet_red=_t('dirty_carpet', 1.6, (.95, .26, .22), (0, .2)), h_oak=_t('oak_veneer_01', 1.2, (.86, .74, .60), (.1, .6)), h_linen=_t('cotton_jersey', .4, (1.55, 1.85, 1.9), (0, .25), double=True), h_screen=_p((.02, .02, .022), .92), h_flame=dict(tint=[1, .45, .1], smooth=[0, 0], emit=[1, .42, .08]), h_flame2=dict(tint=[1, .7, .2], smooth=[0, 0], emit=[1, .74, .25])))
view((6, 1.65, 15), (10, 1.4, 22), 18); F1, F2 = 3.2, 6.35; H1 = 2.55
# ================================================================ the plan
room('hotel_lobby', 2.3, 13.5, 13.3, 22.4, 0, 2.85, dict(W=C['warm'], E=C['wall'], S=C['wall'], N=C['wall']), C['floor'], 'ceil_white', C['trim'], None, .55, 'hotel_lobby', 'small', ev=.25)
room('stairs', 13.7, 15.05, 13.6, 22.4, 0, 5.75, C['wall'], C['floor'], 'ceil_white', C['trim'], None, .55, 'hotel_lobby', 'corridor', ev=.2)
room('cafe', 15.25, 24.2, 13.3, 18.9, 0, 2.85, dict(W=C['wall'], E=C['warm'], S=C['wall'], N=C['warm']), C['floor'], 'ceil_white', C['trim'], None, .55, 'cafe', 'small', ev=.3)
room('laundrette', 24.4, 29.7, 13.3, 17.2, 0, 2.7, 'tile_white', 'tile_floor', 'ceil_white', None, None, .62, 'laundrette', 'small', ev=.25)
room('lobby_wc', 15.25, 19.2, 19.1, 22.4, 0, 2.6, 'tile_white', 'tile_floor', 'ceil_white', None, None, .62, 'hotel_lobby', 'small', .3)
room('corridor', 2.3, 29.7, 19.2, 20.8, F1, F1 + 2.5, C['wall'], C['carpet'], 'ceil_white', C['trim'], (C['warm'], 1.0) if ST_ in ('cz', 'de') else None, .5, 'hotel_lobby', 'corridor', .2, ev=.15)
hole('z', 19.12, 14.375, 1.35, F1 - .01, F1 + 2.5, 'hole', bare=True)
# the corridor runs on through the walls of the stair shaft, to the left and to the right
[hole('x', x, 20.0, 1.6, F1, F1 + 2.5, 'hole', bare=True) for x in (13.6, 15.15)]
XS = [2.3, 6.02, 9.78, 13.5]; XT = [15.25, 18.85, 22.45, 26.05, 29.7]; GUESTS = [('204', XS[2], XS[3], 1, 'hotel_room')] + [(n, a, b, 1, 'hotel_room%d' % (i + 2)) for i, (n, a, b) in enumerate((('202', XS[0], XS[1]), ('203', XS[1], XS[2]), ('205', XT[0], XT[1]), ('206', XT[1], XT[2]), ('207', XT[2], XT[3]), ('208', XT[3], XT[4])))] + [('201', 2.3, 5.9, 0, 'hotel_room8'), ('209', 6.1, 9.7, 0, 'hotel_room9')]
if DAY: GUESTS = [('1', XS[2], XS[3], 1, 'hotel_room'), ('2', XS[1], XS[2], 1, 'hotel_room')]
for n, a, b, fr, pl in GUESTS:
    a, b = a + (.08 if a not in (2.3, XT[0]) else 0), b - (.08 if b not in (XS[3], XT[4]) else 0); z0, z1 = (13.3, 19.05) if fr else (20.95, 26.7); zb0, zb1 = (17.0, 19.05) if fr else (20.95, 23.0)
    room('r' + n, a, b, z0, z1, F1, F1 + H1, {'W': C['wall'], 'E': C['wall'], 'S': C['warm'] if not fr else C['wall'], 'N': C['wall'] if not fr else C['warm']}, C['carpet'], 'ceil_white', C['trim'], None, .5, pl, 'small', .8, ev=.25)
    panel(C['wall'], 'x', a + 1.74, zb0, zb1, F1, F1 + H1, 1, 'r' + n); panel(C['wall'], 'z', zb0 if fr else zb1, a, a + 1.74, F1, F1 + H1, -1 if fr else 1, 'r' + n)
    room('b' + n, a + .02, a + 1.66, zb0 + .08, zb1 - .02, F1, F1 + 2.35, C['bath'], 'tile_floor', 'ceil_white', None, None, .62, '', 'small', .9, ev=.25)
    door('r' + n, 'z', 19.125 if fr else 20.875, a + 2.3, .88, 2.05, F1, C['door'], into=-1 if fr else 1, hinge=0, lock=pl, en='Room ' + n, fr='Chambre ' + n, trim=C['trim'], room='corridor'); door('b' + n, 'x', a + 1.70, (zb0 + zb1) / 2 + .1, .90, 2.02, F1, 'p_white', into=1, hinge=0, en='Bathroom', fr='Salle de bains', trim='p_white', room='r' + n)
    window('z', 13.15 if fr else 26.85, a + 2.0, 1.9 if PLAIN else 1.3, F1 + (.72 if PLAIN else .55), F1 + 2.35, C['frame'], 2, 1 if PLAIN else 2, glass='glass', lit=1.0, sill='zinc')
# the outside walls
outer(C['low'], 'z', 13, 2, 30, -.15, 3.05, -1, 'front'); outer(C['out'], 'z', 13, 2, 30, 3.05, HH, -1, 'front'); outer(C['out'], 'z', 27, 2, 30, -.15, HH, 1, 'back'); outer(C['out'], 'x', 2, 13, 27, -.15, HH, -1, 'side'); outer(C['out'], 'x', 30, 13, 27, -.15, HH, 1, 'side')
window('z', 13.15, 5.3, 5.0, .12, 2.6, C['frame'], 4, 1, glass='glass', lit=1, sill=None) if NL else [window('z', 13.15, x, 1.5, .8, 2.6, 'p_white', 2, 2, glass='glass', lit=1, sill='zinc') for x in (3.6, 6.2)]
door('entrance', 'z', 13.15, 10.4, 2.0, 2.4, 0, C['frame'] if NL else 'wood_dark', double=True, into=1, maker=gleaf, en='Hotel', fr='Hôtel', trim=C['frame'], room='outside')
for x in (16.9, 19.7, 22.5): window('z', 13.15, x, 2.0 if NL else 1.4, .8, 2.6, C['frame'], 2, 1 if NL else 2, glass='glass', lit=1, sill='zinc')
window('z', 13.15, 27, 2.4, 1.1, 2.4, C['frame'], 2, 1, glass='glass', lit=.8, sill='zinc')
W2 = [a + 2.0 + (.08 if a not in (2.3, XT[0]) else 0) for a in XS[:3] + XT[:4]]
UP = [F2 + 3.15 * k for k in range(int((HH - F2 + .4) / 3.15))]; HAVE = [g_[1] + 2.0 + (.08 if g_[1] not in (2.3, XT[0]) else 0) for g_ in GUESTS if g_[3]]
for k, y in enumerate([F1] + UP):
    for i, x in enumerate(W2):
        if k == 0 and any(abs(x - q) < .2 for q in HAVE): continue
        window('z', 13.0, x, 1.9 if PLAIN else 1.3, y + (.72 if PLAIN else .55), y + 2.35, C['frame'], 2, 1 if PLAIN else 2, fake=True, blind=(C['cur'] if (i + k) % 3 == 1 else None), sill='zinc', reveal=C['out'])
for i in range(8):
    for y in [.0, F1] + UP:
        x = 4.0 + i * 3.4
        if y == F1 and x < 10 and not DAY: continue
        window('z', 27.0, x, 1.2, y + .9, y + 2.2, C['frame'], 2, 1, fake=True, blind=C['cur'] if (i + int(y)) % 3 == 0 else None, sill='zinc', reveal=C['out'])
hole('x', 13.6, 21.3, 1.7, 0, 2.3, 'hole', C['trim']); hole('x', 15.15, 21.0, .001, 0, .001, 'hole', bare=True) if False else None
door('cafe', 'x', 13.6, 14.6, .001, .001) if False else None
hole('x', 13.6, 14.4, 1.0, 0, 2.2, 'hole', C['trim']); door('breakfast', 'x', 15.15, 14.4, 1.0, 2.15, 0, C['frame'], into=1, hinge=0, maker=gleaf, en='Breakfast room', fr='Petit déjeuner', start=1, trim=C['trim'], room='stairs')
door('laundry', 'x', 24.3, 16.4, .88, 2.05, 0, 'p_white', into=1, hinge=1, en='Laundrette', fr='Laverie', start=1, trim=C['trim'], room='cafe', extra=lambda s, w, h: paper('laundry', s * w / 2, 1.55, -.023, (0, 0, -1), .24)); door('lobby_wc', 'x', 15.15, 21.6, .88, 2.05, 0, C['door'], into=1, hinge=1, en='Toilets', fr='Toilettes', trim=C['trim'], room='stairs', extra=lambda s, w, h: paper('p_both', s * w / 2, 1.6, -.023, (0, 0, -1), .16))
# next door
bx0, bx1, bz0, bz1 = -29.7, -19.8, 5.3, 13.2
room('bistro', bx0, bx1, bz0, bz1, 0, 3.0, C['bwall'], 'planks' if NL else 'tile_cement', 'ceil_white', 'wood_dark', ('wood_dark', 1.05), .42, 'bistro', 'small', ev=.35)
outer(C['bistro'], 'z', 5, -30, -19.5, -.15, 4.2, -1, 'bistro_front'); outer(C['bistro'], 'z', 13.5, -30, -19.5, -.15, 4.2, 1, 'bistro_back'); outer(C['bistro'], 'x', -30, 5, 13.5, -.15, 4.2, -1, 'bistro_side'); outer(C['bistro'], 'x', -19.5, 5, 13.5, -.15, 4.2, 1, 'bistro_side')
door('bistro', 'z', 5.15, -21.0, 1.0, 2.2, 0, C['bfront'], into=1, hinge=0, maker=gleaf, en='Bistro', fr='Bistrot', trim=C['bfront'], room='outside'); [window('z', 5.15, x, 2.1, .75, 2.55, C['bfront'], 3, 2, glass='glass', lit=1, sill='wood_dark') for x in (-28.0, -25.2, -22.9 + .1)]; window('x', -19.65, 9.4, 2.2, .75, 2.55, C['bfront'], 3, 2, glass='glass', lit=.8, sill='wood_dark')
raise_walls(); trims(); windows(); print('walls'); redraw()

# ================================================================ things that only hotels have
with part('hbed'):      # the head at +z
    box(C['head'], 0, 0, 0, .98, .26, 2.0, .01); rbox('h_linen', 0, .24, 0, .96, .24, 1.98, .06, 3); rbox('h_linen', 0, .40, -.22, 1.02, .15, 1.60, .06, 3, .03); rbox(C['runner'], 0, .415, -.72, 1.04, .145, .46, .05, 3, .02); rbox('h_linen', 0, .47, .74, .66, .15, .40, .07, 4, .05); box(C['head'], 0, 0, 1.02, 1.04, 1.12, .05, .006)
with part('hnight'): box(C['head'], 0, .28, .0, .42, .26, .36, .006); box('blk_paint', 0, .40, -.182, .16, .012, .006, .002)
with part('hdesk'):     # against the wall at +z: a long top, a fridge in a cupboard, the kettle, the television
    box(C['head'], 0, .72, -.27, 2.3, .035, .52, .006); box(C['head'], .82, 0, -.27, .62, .72, .5, .006); box('blk_paint', .82, .40, -.525, .18, .014, .01, .003); box(C['head'], -1.12, 0, -.27, .035, .72, .5, .004); box('h_screen', .1, 1.12, -.05, 1.10, .64, .05, .01); box('p_white', -.78, 1.0, -.012, .56, .9, .012, .003); box('mirror', -.78, 1.02, -.020, .52, .86, .003, 0)
    box('plast_white', .95, .755, -.24, .34, .012, .24, .004); cyl('steel', .88, .767, -.24, .075, .17, 20, .01); [cyl('porcelain', 1.02 + i * .08, .767, -.20 - i * .05, .036, .08, 14, .006) for i in range(2)]; tube('blk_metal', [(-.42, .755, -.2), (-.42, 1.08, -.2), (-.42, 1.12, -.28)], .009, 8, .03); lathe('p_white', [(.05, 0), (.09, -.13)], -.42, 1.16, -.29, 18)
with part('hrack'): tube('blk_metal', [(-.42, 1.75, -.02), (-.42, 1.75, -.30), (.42, 1.75, -.30), (.42, 1.75, -.02)], .012, 10, .04); [St_put('hanger', x, 1.74, -.30, 90) for x in (-.25, -.12, .02, .24)]; box(C['head'], 0, .32, -.24, .95, .03, .46, .004); [box(C['head'], s * .46, 0, -.24, .03, .32, .44, .004) for s in (-1, 1)]
with part('hsink'): box('p_white' if NL else 'marble' if 'marble' in MATS else 'p_white', 0, .80, -.24, .92, .05, .46, .006); lathe('porcelain', [(.0, .02), (.12, .025), (.185, .09), (.20, .10), (.20, .11), (.18, .10)], 0, .845, -.24, 24); box('mirror', 0, 1.12, -.012, .86, .78, .012, .002); St_put('towels', -.32, .85, -.14, 0, .55) if 'towels' in LIB else None; box('p_white', 0, .62, -.02, .92, .18, .03, .003)
with part('hfire'):     # a fire that is a film
    box('blk_metal', 0, .30, -.03, 1.9, 1.15, .06, .008); box('h_screen', 0, .36, -.064, 1.78, 1.02, .01, .002); q_ = random.Random(3)
    for i in range(26):
        x = -.72 + 1.44 * i / 25 + q_.uniform(-.03, .03); h_ = (.50 - abs(x) * .32) * q_.uniform(.45, 1.1); w_ = q_.uniform(.05, .11); m_ = 'h_flame' if i % 3 else 'h_flame2'; St.geo.add(m_, [(x - w_, .46, -.071 - .0004 * (i % 4)), (x + w_, .46, -.071 - .0004 * (i % 4)), (x + w_ * .5, .46 + h_ * .55, -.071 - .0004 * (i % 4)), (x + q_.uniform(-.05, .05), .46 + h_, -.071 - .0004 * (i % 4)), (x - w_ * .6, .46 + h_ * .5, -.071 - .0004 * (i % 4))], [(0, 0, -1)] * 5, [(0, 0)] * 5, [(0, 1, 2), (0, 2, 4), (4, 2, 3)])
    [cyl('blk_paint', x, .42, -.072, .02, .001, 6, 0, 'z') for x in (-.5, .5)]; box(C['desk'], 0, 0, -.2, 2.1, .28, .4, .008)
with part('hlift'): box('steel', 0, 0, .02, 1.12, 2.2, .05, .003); [box('steel', s * .27, .02, -.012, .53, 2.08, .02, .002) for s in (-1, 1)]; box('blk_paint', 0, .02, -.0235, .006, 2.08, .003, 0); box('steel', .76, 1.02, -.006, .10, .22, .012, .003); cyl(L('always', 2), .76, 1.12, -.016, .014, .006, 14, .001, 'z')
with part('hrug'): box('dirty_x' if 'dirty_x' in MATS else 'carpet', 0, 0, 0, 3.0, .012, 2.0, .004); box(C['runner'], 0, .004, 0, 2.7, .012, 1.7, .003)
with part('hsofa'):
    for x in (-.86, .86): rbox('h_felt', x, .10, -.02, .18, .52, .84, .05, 3)
    rbox('h_felt', 0, .10, .32, 1.62, .72, .20, .06, 3); [rbox('h_felt', x, .24, -.10, .80, .20, .74, .06, 3, .02) for x in (-.40, .40)]; [rbox('h_felt', x, .42, .20, .78, .40, .16, .06, 3, .03) for x in (-.40, .40)]; rbox(C['runner'], -.62, .44, .02, .40, .36, .14, .06, 3, .04); [box('blk_metal', x, 0, z, .04, .11, .04, .002) for x in (-.85, .85) for z in (-.36, .34)]
with part('harm'):
    for x in (-.40, .40): rbox('h_felt', x, .14, 0, .13, .46, .74, .05, 3)
    rbox('h_felt', 0, .14, .30, .74, .66, .16, .06, 3); rbox('h_felt', 0, .24, -.06, .68, .20, .66, .06, 3, .02); [cyl('h_oak', x, 0, z, .018, .15, 10, .002) for x in (-.36, .36) for z in (-.30, .30)]
with part('htable'): box('h_oak', 0, .36, 0, 1.1, .035, .6, .008); box('h_oak', 0, .14, 0, 1.0, .02, .5, .004); [box('blk_metal', x, 0, z, .03, .37, .03, .002) for x in (-.5, .5) for z in (-.25, .25)]; [box(m_, x, .395, z, .21, .008, .28, .001, ry=a) for m_, x, z, a in (('p_white', -.2, .05, 20), ('p_orange', .22, -.04, -14), ('p_sky', .25, -.02, -30))]
with part('hflyers'): box(C['desk'], 0, 0, -.12, .6, 1.5, .03, .004); [box(m_, -.2 + .2 * (i % 3), .55 + .3 * (i // 3), -.15, .105, .21, .02, .002) for i, m_ in enumerate(('p_orange', 'p_sky', 'p_green', 'p_white', 'p_red', 'p_yellow', 'p_teal', 'p_cream', 'p_pink'))]; [box(C['desk'], 0, .52 + .3 * j, -.17, .6, .06, .012, .002) for j in range(3)]
# ================================================================ the guests' rooms
for k_, (n, a, b, fr, pl) in enumerate(GUESTS):
    r = R_('r' + n); q = random.Random(int(n) + 200); far, near = (13.3, 17.0) if fr else (26.7, 23.0); sg = 1 if fr else -1; circ = 'r' + n; zz = lambda d: far + sg * d; St.room = r.id
    with on(r, 'E', zz(.64)): put('hbed', 0, 0, -1.04, 0, col='box'); spot(pl, 0, .50, -.42, 180, 'lie')
    with on(r, 'E', zz(2.30)): put('hbed', 0, 0, -1.04, 0, col='box'); spot(pl, 0, .50, -.42, 180, 'lie'); spot(pl, sg * -.75, 0, -1.5, 180, 'stand', 'call_home stretch')
    with on(r, 'E', zz(1.47)):
        put('hnight', 0, 0, -.18, 0, col='box'); put('hanging_picture_frame_01', 0, 1.35, -.02, 0, .8, col='none') if n != '204' else None; walllamp('sconce', 0, 1.12, circ, 260, 2500, 3.6, .30)
    with on(r, 'W', zz(1.65)): put('hdesk', 0, 0, 0, 0, col='box'); put('dining_chair_02', -.35, 0, -.66, 180 + q.uniform(-25, 25), col='none'); spot(pl, -.35, 0, -.66, 0, 'sit', 'laptop scroll alone hang'); light('desk_' + n, 'point', -.42, 1.08, -.30, circ, 180, 2600, 3, room=r.id)
    with on(r, 'E', zz(4.4)): put('hrack', 0, 0, 0, 0, col='box')
    lamp(C['lampk'], (r.x0 + r.x1) / 2 + .2, r.y1, zz(2.0), circ, 700, 2700, 6.5, drop=.75, room=r.id); lamp('panel', r.x0 + 2.4, r.y1, zz(4.8), circ, 300, 3000, 4, room=r.id, s=.5)
    with obj('curtain', room=r.id, col='none'):
        zc = far + sg * .16; w_ = .55; xc = r.x0 + 2.0; [curtain(C['cur'], (xc + s * 1.05 - .02, zc), (xc + s * (1.05 + w_ * .5) if s > 0 else xc + s * 1.6, zc), F1 + .06, F1 + 2.45, .14, .05, k_ * 2 + s + 3, 6) for s in (-1, 1)]; tube('blk_metal', [(r.x0 + .3, F1 + 2.46, zc), (r.x1 - .06, F1 + 2.46, zc)], .012, 8)
    spot(pl, r.x0 + 1.05, 0 + F1, zz(.34), 180 if fr else 0, 'stand', '')
    b_ = R_('b' + n); St.room = b_.id; side = 'W'; zc = (b_.z0 + b_.z1) / 2; u = lambda d: zc + sg * d
    with on(b_, 'N' if fr else 'S', (b_.x0 + b_.x1) / 2): St.room = b_.id; put('hsink', 0, 0, 0, 0, col='box'); put('tap', 0, .85, -.04, 0, col='none', kind='tap', args=dict(sound='tap', seconds=6, what='tap')); spot(pl, 0, 0, -.62, 0, 'stand', 'wash_face'); walllamp('tubeline' if PLAIN else 'sconce', 0, 1.98, circ, 520, 3000, 3.4, .28)
    with on(b_, 'W', zc): St.room = b_.id; put('wc', sg * -.62, 0, 0, 0, col='box'); spot(pl, sg * -.62, 0, -.75, 0, 'stand', 'toilet')
    with on(b_, 'S' if fr else 'N', b_.x0 + .48): St.room = b_.id; shower_set(0, .92, .82, 'curtain', 'cloth_white', None, 600); St.extra['spots'] = [q for q in St.extra['spots'] if q['place'] != 'shower']; spot(pl, 0, .035, -.42, 0, 'stand', 'shower')
print('rooms'); redraw()
# ================================================================ corridor and stairs
St.room = 'corridor'; [lamp('panel', x, F1 + 2.5, 20.0, 'corridor', 520, 3000, 5.5, room='corridor', s=.6) for x in (4.2, 8.2, 12.2, 16.4, 20.6, 24.8, 28.4)]
with obj('fakedoors', room='corridor', col='none'):
    for x in (11.6, 17.2, 20.6, 24.0, 27.4): box(C['door'], x, F1, 20.79, .88, 2.05, .03, .004); [box(C['trim'], x + s * .47, F1, 20.79, .07, 2.12, .05, .004) for s in (-1, 1)]; box(C['trim'], x, F1 + 2.05, 20.79, 1.0, .07, .05, .004); tube('chrome', [(x + .36, F1 + 1.05, 20.77), (x + .36, F1 + 1.05, 20.71), (x + .25, F1 + 1.05, 20.71)], .009, 8, .012)
put('korean_fire_extinguisher_01', 12.9, F1, 20.62, 0, col='none'); put('pachira_aquatica_01_1', 29.3, F1, 20.0, 0, col='none'); put('towels', 28.0, F1 + .9, 20.5, 10, col='none'); put('hand_truck', 28.9, F1, 20.5, 20); put('exit', 14.4, F1 + 2.25, 20.76, 180, col='none') if False else None
with obj('stair', room='stairs', col='mesh', layer='Ground'):
    with at(14.375, 0, 14.95): stair(1.34, 15, F1 / 15, .272, C['carpet'], C['wall'], 'brass' if not NL else 'alu', rails=(1,), rail=C['trim'] if NL else 'wood_dark')
    box(C['wall'], 14.375, F1 - .28, 19.12, 1.35, .28, .16, 0)
St.room = 'stairs'; lamp('globe', 14.375, 5.75, 16.6, 'lobby', 700, 2800, 6, drop=.8, room='stairs'); lamp('panel', 14.375, 2.75 if False else 5.75, 20.9, 'lobby', 10, 3000, 1, room='stairs') if False else None; light('under', 'point', 14.375, 2.4, 21.6, 'lobby', 300, 2900, 4, room='stairs')
spot('hotel_lobby', 14.5, 0, 21.7, 180, 'lean'); [spot('hotel_lobby', x, F1, 20.45, 180, 'lean') for x in (7.6, 18.9)]
# ================================================================ lobby
St.room = 'hotel_lobby'; lob = R_('hotel_lobby')
with on(lob, 'N', 8.4):
    with obj('desk'):
        box(C['desk'], 0, 0, -1.55, 3.6, 1.05, .55, .008); box('p_white' if NL else 'marble' if 'marble' in MATS else 'p_cream', 0, 1.05, -1.60, 3.8, .045, .72, .008); box('dark_grey', 0, 0, -1.83, 3.56, .10, .02, .002); box(C['accent'], 0, .62, -1.832, 3.58, .10, .012, .002)
        box(C['desk'], 0, .9, -.02, 3.4, 1.3, .04, .004); [box('p_white', -1.4 + (i % 10) * .31, 1.75 - .28 * (i // 10), -.045, .22, .18, .012, .003) for i in range(30)]; [box('brass', -1.4 + (i % 10) * .31, 1.80 - .28 * (i // 10), -.06, .02, .07, .008, .001) for i in range(30) if i % 4]
    things((('laptop_mail', -.7, -1.45, 180, 1.095), ('printer', 1.2, -.35, 180, .74) if False else ('radio', 1.4, -1.4, 160, 1.095), ('cardreader', .15, -1.72, 0, 1.095), ('binder_notebook', .7, -1.5, 200, 1.095), ('mug', -1.2, -1.42, 30, 1.095), ('office_notepads_1', .35, -1.4, 10, 1.095), ('potted_plant_04', 1.68, -1.6, 0, 1.095))); put('chair_cafe2', -.6, 0, -.75, 180); spot('hotel_lobby', .2, 0, -.95, 180, 'work', 'guard'); [spot('hotel_lobby', x, 0, -2.45, 0) for x in (-1.0, .1, 1.2)]; lamp('tubeline', 0, 2.83, -1.7, 'lobby', 700, 2900, 5, room='hotel_lobby')
with on(lob, 'W', 17.8): put('hfire', 0, 0, 0, 0, col='box'); light('fire', 'point', 0, .8, -.5, 'lobby', 220, 1900, 4.5, room='hotel_lobby'); put('potted_plant_02', 1.5, 0, -.35, 0, 1.1); put('hflyers', -1.9, 0, 0, 0, col='box')
put('hrug', 5.2, 0, 17.8, 90, col='none'); put(C['table'], 5.3, 0, 17.8, 90); sofa(C['sofa'][0], 7.15, 17.8, 90, 2, 'hotel_lobby'); sofa(C['sofa'][1], 5.2, 16.1, 180 + 8, 1, 'hotel_lobby'); sofa(C['sofa'][1], 5.4, 19.8, -6, 1, 'hotel_lobby'); 
[(put(C['sofa'][1], x, 0, 14.0, a_, col='box'), spot('hotel_lobby', x, 0, 14.26, 0, 'sit')) for x, a_ in ((3.1, 186), (5.3, 173))]; put('coffee_table_round_01', 4.2, 0, 13.9, 0); put('pachira_aquatica_01_4', 12.9, 0, 13.9, 0, col='none'); put('pachira_aquatica_01_6', 2.8, 0, 21.8, 40, col='none')
with on(lob, 'E', 18.3): put('hlift', 0, 0, 0, 0, col='box'); put('p_x', 0, 0, 0) if False else None
with on(lob, 'E', 16.2):
    with obj('coffee_corner'): box(C['desk'], 0, 0, -.32, 1.9, .9, .6, .008); box('p_white', 0, .9, -.34, 1.96, .035, .66, .006)
    things((('espresso', -.35, -.30, 0, .935), ('mugs', .35, -.28, 0, .935), ('cups', .62, -.3, 0, .935), ('croissant', .78, -.42, 40, .935))); [spot('hotel_lobby', x, 0, -1.05, 0, 'stand', 'coffee water') for x in (-.4, .4)]
for x, z in ((4.2, 15.2), (4.2, 18.6), (8.0, 15.2), (8.0, 18.6), (11.4, 15.2), (11.6, 18.8)): lamp('panel' if NL else 'globe', x, 2.85, z, 'lobby', 620, 2900, 5.5, room='hotel_lobby', drop=.3 if NL else .8)
for x, z, a in ((9.4, 15.6, 200), (10.6, 16.9, 30), (11.4, 14.4, 180), (12.2, 20.4, -120), (8.6, 17.0, 90)): spot('hotel_lobby', x, 0, z, a)
put('metal_trash_can_0', 12.9, 0, 21.9, 0, col='box') if False else None
# ------ toilets
wc_ = R_('lobby_wc')
with on(wc_, 'E', 20.75): [stall(-1.05 + i * .98, .98, 1.5, 'p_grey', place='hotel_lobby', seed=5 + i) for i in range(3)]
with on(wc_, 'S', 16.3): basins(0, 2, .72, place='hotel_lobby')
lamp('panel', 16.6, 2.6, 20.8, 'wc', 700, 3600, 4.5, room='lobby_wc')
# ------ breakfast room and the bar in its corner
St.room = 'cafe'; caf = R_('cafe')
for i, (x, z) in enumerate(((17.0, 14.6), (19.7, 14.6), (22.4, 14.6), (18.6, 16.7))): dining(x, z, 90, 4, 'table4', 'chair_cafe' if NL else 'bistro_wood', 'cafe', seed=i); lamp('shade' if NL else 'globe', x, 2.85, z, 'cafe', 420, 2600, 4.5, room='cafe', drop=.8)
with on(caf, 'N', 17.4): buffet(3.4, 4, (), 'cafe'); [spot('cafe', x, 0, -1.25, 0, 'stand', 'breakfast coffee snack water') for x in (-1.1, 0, 1.1)]
with on(caf, 'N', 21.9): bar_set(3.4, C['desk'], 'wood_counter', 'bar', 'bar', stools=4, n=5, workers=1, seed=8, taps=1)
zone_here('bar', -1.9, 1.9, -3.4, 0) if False else zone('bar', 20.0, 24.2, 0, 2.8, 15.9, 18.9, 'small')
# ------ laundrette
St.room = 'laundrette'; lau = R_('laundrette')
with on(lau, 'E', 15.25): [put('washer', -1.2 + i * .66, 0, -.32, 0) for i in range(4)]; [put('towels', -1.2 + i * .9, .87, -.35, i * 40, col='none') for i in range(3)]; spot('laundrette', -.8, 0, -1.1, 0, 'stand'); spot('laundrette', .5, 0, -1.1, 0, 'stand')
with on(lau, 'N', 26.6): put('bench_wood', 0, 0, -.3, 0); put('bench_wood', -1.9 + .02, 0, -.3, 0) if False else None; [spot('laundrette', x, 0, -.30, 180, 'sit') for x in (-.55, 0, .55)]; paper('laundry', .9, 1.6, -.004, (0, 0, -1), .3)
with on(lau, 'S', 25.3): put('foldtable', 0, 0, -.45, 0, (.7, 1, 1)); put('towels', .2, .76, -.4, 20, col='none'); spot('laundrette', 0, 0, -1.2, 0, 'stand')
lamp('panel', 27, 2.7, 15.2, 'laundry', 1300, 4000, 6, room='laundrette')
# ================================================================ the bistro
St.room = 'bistro'; bi = R_('bistro')
for i, (x, z, a) in enumerate(((-28.2, 6.9, 90), (-25.6, 6.9, 90), (-23.0, 6.9, 90), (-28.2, 9.6, 90), (-25.6, 9.6, 90), (-21.4, 9.6, 90))):
    dining(x, z, a, 4 if i != 5 else 2, 'table4', C['bchair'], 'bistro', seed=20 + i, stuff=False); put('cloth_white', x, 0, z, a, (size('table4')[0] / size('cloth_white')[0] * 1.02, size('table4')[1] / max(size('cloth_white')[1], .1), size('table4')[2] / size('cloth_white')[2] * 1.05), col='none') if False else None; things((('wine', x + .1, z - .1, 0, .75), ('mug', x - .15, z + .2, 30, .75), ('plate', x, z + .32, 0, .75), ('plate', x, z - .34, 0, .75))); lamp('shade', x, 3.0, z, 'bistro', 420, 2400, 4.2, room='bistro', drop=.8)
with on(bi, 'N', -25.0): bar_set(5.0, 'wood_dark', 'wood_counter', 'bistro', 'bistro', stools=4, n=4, workers=2, seed=31, taps=2)
with on(bi, 'W', 7.6): put('hanging_picture_frame_01', 0, 1.7, -.02, 0, 1.2, col='none'); walllamp('sconce', 1.3, 1.75, 'bistro', 240, 2400, 3.5); walllamp('sconce', -1.3, 1.75, 'bistro', 240, 2400, 3.5)
put('standing_chalkboard_01', -20.4, 0, 6.2, 200); put('potted_plant_01', -29.2, 0, 12.4, 0, 1.1) if False else None
[spot('bistro', x, 0, z, a) for x, z, a in ((-21.4, 7.2, 200), (-23.4, 8.3, 90))]
# ================================================================ roofs and the front
if FLAT: flat_roof((2, 30, 13, 27), HH - .35, 'conc', 'slate', .3, .3)
if ST_ in ('nl', 'mo', 'de'): flat_roof((-30, -19.5, 5, 13.5), 3.95, 'conc', 'slate', .2, .3)
else: pitched_roof((-30, -19.5, 5, 13.5), 4.2, 6.6, 'tiles_red', .3, 'x', C['bistro'])
if ST_ == 'cz': pitched_roof((2, 30, 13, 27), HH, HH + 4.6, 'tiles_red', .4, 'x', C['out'])
if ST_ == 'fr': pitched_roof((2, 30, 13, 27), HH, HH + 2.0, 'tiles_red', .5, 'x', C['out'])
FL = [F1] + UP
with obj('front_dress', room='outside', col='none'):
    if ST_ == 'nl':
        for k, y in enumerate(FL): [box('p_orange' if (i + k) % 3 == 0 else 'p_anthracite', x + 1.38, y + .72, 12.985, .62, 1.63, .05, .004) for i, x in enumerate(W2)]
        [box('p_anthracite', 16, y, 12.98, 28.1, .10, .06, .004) for y in (3.02, 6.2, 9.55)]
    elif ST_ == 'de':
        for y in FL: box('p_brown', 16, y + .20, 12.97, 28.05, .48, .07, .004); box('brass', 16, y + .69, 12.955, 28.05, .025, .06, .002); [box('p_brown', x + 1.80, y + .72, 12.985, 1.35, 1.63, .05, .004) for x in W2]
        box('p_brown', 16, HH - .9, 12.94, 28.1, .9, .12, .006)
    elif ST_ in ('cz', 'be'):
        m_ = 'lintel' if ST_ == 'cz' else 'conc'; [box(m_, 16, y, 12.95, 28.3, h_, d_ * 2, .01) for y, h_, d_ in [(3.0, .22, .12), (HH - .3, .34, .26), (HH - .7, .14, .10)] + [(q - .2, .12, .07) for q in UP]]
        for y in FL:
            for x in W2: [box(m_, x + s_ * .76, y + .55, 12.965, .16, 1.8, .09, .006) for s_ in (-1, 1)]; box(m_, x, y + 2.35, 12.955, 1.9, .16, .12, .006); ST_ == 'cz' and box(m_, x, y + 2.55, 12.93, 2.05, .10, .24, .008)
    elif ST_ == 'fr':
        for y in FL:
            for x in W2:
                for s_ in (-1, 1): box('p_blue', x + s_ * 1.0, y + .55, 12.975, .62, 1.8, .035, .004); [box('p_blue', x + s_ * 1.0, y + .65 + .1 * j, 12.95, .52, .03, .02, .002) for j in range(16)]
                box('gypsum', x, y - .12, 12.55, 2.3, .12, .9, .008)
    elif ST_ == 'mo':
        box('conc', 16, F1 - .16, 12.2, 28.2, .16, 1.6, .006); [box('p_white', x, 0, 11.5, .12, HH - .3, .12, .006) for x in np.arange(2.3, 30.2, 4.6)]; box('p_white', 16, HH - .45, 12.2, 28.6, .14, 2.0, .006); [box('p_sky', x + 1.55, F1, 12.975, .9, 2.05, .05, .004) for x in W2]
    if ST_ in ('nl', 'de', 'mo'): box(C['low'] if ST_ != 'mo' else 'p_sky', 10.4, 2.75, 11.9, 4.6, .24, 2.3, .01); [tube('steel' if ST_ != 'de' else 'brass', [(x, 0, 10.95), (x, 2.75, 10.95)], .05, 14) for x in (8.4, 12.4)]; box('conc', 10.4, -.02, 11.9, 4.4, .035, 2.2, .004)
    else: box(C['door'], 10.4, 2.72, 12.3, 3.2, .16, 1.5, .01); [box('stone_base' if ST_ != 'fr' else 'p_white', x, 0, 12.97, .34, 2.9, .12, .01) for x in (8.9, 11.9)]
if ST_ == 'fr': [railing('p_blue', [(x - 1.1, 12.95), (x - 1.1, 12.15), (x + 1.1, 12.15), (x + 1.1, 12.95)], y, 1.0, 'bars', 1.1, .014, .11, col='none') if False else None for y in FL for x in W2]
if ST_ == 'fr':
    with obj('balconies', room='outside', col='none'):
        for y in FL:
            for x in W2: box('p_blue', x, y + .98, 12.13, 2.24, .04, .04, .003); [box('p_blue', x - 1.1 + .1375 * i, y, 12.13, .014, .98, .014, 0) for i in range(17)]; [box('p_blue', x + s_ * 1.1, y + .98, 12.55, .04, .04, .85, .003) for s_ in (-1, 1)]; [box('p_blue', x + s_ * 1.1, y, 12.2 + .13 * i, .014, .98, .014, 0) for s_ in (-1, 1) for i in range(6)]
if ST_ == 'mo':
    with obj('gallery', room='outside', col='none'): [box('p_white', 16, F1 + y, 11.5, 28, .04, .05, .003) for y in (.35, .65, 1.0)]
if ST_ == 'be':         # three stepped gables side by side
    for k in range(3):
        a_ = 2 + k * 28 / 3; w_ = 28 / 3; pitched_roof((a_, a_ + w_, 13, 27), HH, HH + 4.6, 'tiles_red', .02, 'z', C['out'], gutter=None)
        with obj('steps', room='outside', col='none'):
            for i in range(6): t_ = w_ / 2 * i / 6; box(C['out'], a_ + w_ / 2, HH + .85 * i, 13.0, w_ - 2 * t_ - .02, .86, .42, 0); [box('conc', a_ + w_ / 2 + s_ * (w_ / 2 - t_ - w_ / 24), HH + .85 * (i + 1), 13.0, w_ / 12 + .08, .08, .52, .006) for s_ in (-1, 1)]
light('porch', 'point', 10.4, 2.5, 11.9, 'lobby', 700, 2900, 6, room='outside'); light('bistro_door', 'point', -21, 2.7, 4.6, 'bistro', 300, 2500, 4.5, room='outside')

def shift():
    """The big house goes to where the spec wants it; the bistro (everything left of x = -15) stays."""
    if not DX and not DZ: return
    mv = lambda p: [round(p[0] + DX, 4), p[1], round(p[2] + DZ, 4)] if p[0] > -15 else p; own = {n: g for n, g in St.own}
    for q in St.nodes:
        x = q['p'][0]
        if q['m'] in own and abs(q['p'][0]) < 1e-6 and abs(q['p'][2]) < 1e-6: lo, hi = own[q['m']].bounds(); x = (lo[0] + hi[0]) / 2
        if x > -15: q['p'] = [round(q['p'][0] + DX, 4), q['p'][1], round(q['p'][2] + DZ, 4)]
    for l in St.extra['lights']: l['p'] = mv(l['p'])
    for q in St.extra['spots']: q['look'] = mv(q['look']) if q['look'] else q['look']; q['p'] = mv(q['p'])
    for z in St.extra['zones']:
        if z['lo'][0] > -15: z['lo'], z['hi'] = [z['lo'][0] + DX, z['lo'][1], z['lo'][2] + DZ], [z['hi'][0] + DX, z['hi'][1], z['hi'][2] + DZ]
    for q in St.extra['empties']: q['p'] = mv(q['p'])
    for q in Plan.rooms:
        if q.x0 > -15: q.x0 += DX; q.x1 += DX; q.z0 += DZ; q.z1 += DZ
    for q in Plan.panes: q['p'] = mv(q['p'])
shift(); Plan.site = dict(front=[10, 0, 30], width=8, depth=6, head=3, echo='small', crowdDoor=[10, 0, 14], crowd=[]); finish_site()
