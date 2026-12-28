"""Venue: backstage. A corridor, two dressing rooms, one shower, one toilet, an office, and the stairs nobody likes with a case in their hands."""
module('back'); F, C = STAGE, -1.0; W = 'cream_brick'; view((11.6, F + 1.65, 34.8), (22, F + 1.4, 34.8), 20)
CX0, CX1, CZ0, CZ1 = 11.2, 23.8, 34.0, 35.6                                     # corridor A; corridor B runs from its end to the back stairs
DR = (11.2, 17.4, 35.8, 40.0); D2 = (17.6, 21.9, 35.8, 40.0); OF = (12.9, 17.0, 29.4, 33.8); SH = (17.2, 18.95, 30.9, 33.8); WC = (19.15, 20.45, 31.2, 33.8); LA = (20.65, 22.0, 31.9, 33.9)
dh = 2.08
def dr(u, w=.86): return (u - w / 2, u + w / 2, F, F + dh)
St.room = 'corridor'
with obj('corridor', layer='Ground'):
    plate('lino_grey', [(CX0 - .2, CZ0), (LA[0], CZ0), (LA[0], LA[2]), (LA[1], LA[2]), (LA[1], CZ0), (22.2, CZ0), (22.2, 24.7), (CX1, 24.7), (CX1, CZ1), (CX0 - .2, CZ1)], F); plate('ceil_tile', [(CX0 - .2, CZ0), (LA[0], CZ0), (LA[0], LA[2]), (LA[1], LA[2]), (LA[1], CZ0), (22.2, CZ0), (22.2, 24.7), (CX1, 24.7), (CX1, CZ1), (CX0 - .2, CZ1)], C, False)
    N = [dr(13.4 - CX0), dr(20.2 - CX0), dr(23.1 - CX0, .8)]; wall(None, W, (CX0, CZ1 + .08), (CX1, CZ1 + .08), F, C, .16, N, 'cream_paint')
    S_ = [dr(15.6 - CX0), dr(18.1 - CX0, .8), dr(19.8 - CX0, .76)]; wall(W, None, (CX0, CZ0 - .08), (LA[0], CZ0 - .08), F, C, .16, S_, 'cream_paint'); wall(W, None, (LA[1], CZ0 - .08), (22.2, CZ0 - .08), F, C, .16)
    wall(None, W, (LA[0] - .08, LA[2]), (LA[0] - .08, CZ0), F, C, .16); wall(W, None, (LA[1] + .08, LA[2]), (LA[1] + .08, CZ0), F, C, .16); wall(W, None, (LA[0], LA[2] - .08), (LA[1], LA[2] - .08), F, C, .16)
    wall(W, None, (CX1 + .08, 24.7), (CX1 + .08, CZ1), F, C, .16); wall(None, W, (22.2 - .08, 24.7), (22.2 - .08, CZ0), F, C, .16)
    wall(None, W, (CX0 - .1, CZ0), (CX0 - .1, CZ1), F, C, .2, [(.15, 1.55, F, F + 2.2)], 'cream_paint')
with obj('dado', col='none'):                                                   # a band of old green paint and the pipes above it
    for p0, p1, sd, hs in (((CX0, CZ1), (CX1, CZ1), -1, N), ((CX0, CZ0), (LA[0], CZ0), 1, S_), ((CX1, 24.7), (CX1, CZ1), 1, []), ((22.2, 24.7), (22.2, CZ0), -1, [])):
        L_ = math.hypot(p1[0] - p0[0], p1[1] - p0[1]); u = 0; d = ((p1[0] - p0[0]) / L_, (p1[1] - p0[1]) / L_)
        for a, b in sorted([(h[0] - .06, h[1] + .06) for h in hs]) + [(L_, L_)]:
            if a - u > .05: q0 = (p0[0] + d[0] * u, p0[1] + d[1] * u); q1 = (p0[0] + d[0] * a, p0[1] + d[1] * a); skirting('green_paint', q0, q1, F, .13, sd); n = (-d[1] * sd, 0, d[0] * sd); quad('green_paint', (q0[0] + n[0] * .0012, F + .13, q0[1] + n[2] * .0012), (q1[0] + n[0] * .0012, F + .13, q1[1] + n[2] * .0012), (q1[0] + n[0] * .0012, F + 1.08, q1[1] + n[2] * .0012), (q0[0] + n[0] * .0012, F + 1.08, q0[1] + n[2] * .0012), n)
            u = b
    for i, (m, r) in enumerate((('red_paint', .022), ('grey_paint', .035), ('cream_paint', .018), ('galva', .012), ('galva', .012))): z = CZ0 + .07 + i * .075; conduit(m, [(CX0, C - .12, z), (22.2 + .35 - i * .05, C - .12, z), (22.2 + .35 - i * .05, C - .12, 24.7)], r, 1.8)
    tube('grey_paint', [(CX0 + .4, C - .02, CZ1 - .09), (CX0 + .4, F, CZ1 - .09)], .05, 16); [lathe('grey_paint', [(.05, 0), (.062, 0), (.062, .06), (.05, .06)], CX0 + .4, y, CZ1 - .09, 16) for y in (F + .5, F + 1.9)]
for x in (12.6, 15.2, 17.8, 20.4, 23.0): put('batten_corridor', x, C, 34.8, 0, col='none')
for z in (31.2, 27.8): put('batten_corridor', 23.0, C, z, 90, col='none')
light('cor_a', 'point', 13.8, C - .25, 34.8, 'corridor', 1500, 4300, 6); light('cor_b', 'point', 17.6, C - .25, 34.8, 'corridor', 1500, 4300, 6); light('cor_c', 'point', 21.6, C - .25, 34.7, 'corridor', 1500, 4300, 6); light('cor_d', 'point', 23.0, C - .25, 29.6, 'corridor', 1500, 4300, 6.5)
with obj('cor_stuck', col='none', shadow=False):
    stick_wall((CX0, CZ1), (CX1, CZ1), F + .75, F + 2.35, 150, -1, seed=21, scr=16, holes=N, clump=9); stick_wall((CX0, CZ0), (LA[0], CZ0), F + .75, F + 2.35, 120, 1, seed=22, scr=14, holes=S_, clump=8); stick_wall((CX1, 25.4), (CX1, CZ1), F + .8, F + 2.3, 90, 1, seed=23, scr=12, clump=6); stick_wall((22.2, 25.4), (22.2, CZ0), F + .8, F + 2.3, 80, -1, seed=24, scr=10, clump=6)
    q = random.Random(6)
    for i in range(16): it = 'set%d' % (i % 5); s = i % 2; x = 11.9 + i * .66; z = (CZ0, CZ1)[s]; hs = (S_, N)[s]; (any(h[0] - .15 < x - CX0 < h[1] + .15 for h in hs) or paper(it, x, F + q.uniform(1.35, 1.85), z, (0, 0, 1 if s == 0 else -1), .19, q.gauss(0, 5), .02, lift=.006))
    for i, x in enumerate((14.6, 16.6, 21.4)): paper('poster%d' % (i * 2 + 1), x, F + 1.62, CZ1, (0, 0, -1), .52, None, 0, 'posters', .003)
    for i, z in enumerate((26.6, 29.4, 32.0)): paper('poster%d' % (i * 2), CX1, F + 1.6, z, (-1, 0, 0), .52, None, 0, 'posters', .003)
    taped('loge1', 13.4 + .72, F + 1.62, CZ1 - .004, (0, 0, -1), .24); taped('loge2', 20.2 - .72, F + 1.62, CZ1 - .004, (0, 0, -1), .24); taped('prod', 15.6 + .70, F + 1.62, CZ0 + .004, (0, 0, 1), .24); taped('shower', 18.1 + .60, F + 1.60, CZ0 + .004, (0, 0, 1), .21); taped('day', 14.45, F + 1.55, CZ0 + .004, (0, 0, 1), .21); taped('wifi', 14.18, F + 1.6, CZ0 + .004, (0, 0, 1), .21); taped('stage_l', 12.2, F + 1.75, CZ1 - .004, (0, 0, -1), .24); taped('cater', 23.795, F + 1.65, 34.4, (-1, 0, 0), .24); paper('p_both', 19.8 + .55, F + 1.65, CZ0, (0, 0, 1), .13, 0); taped('evac', 17.0, F + 1.6, CZ0 + .004, (0, 0, 1), .28)
for n, x, z, ry, y in (('case_long', 21.0, 35.27, 0, 0), ('case_cube', 11.62, 35.2, 90, 0), ('case_lid', 21.0, 35.27, 2, .72), ('korean_fire_extinguisher_01', 14.95, 34.15, 0, 0), ('chairs_stacked', 23.5, 33.0, -90, 0), ('crate_red', 23.55, 31.6, 90, 0), ('crate_yellow', 23.55, 31.6, 84, .285), ('crate_red', 23.56, 31.6, 93, .57), ('case_tall', 23.45, 28.5, 90, 0), ('case_low', 23.45, 26.9, 90, 0), ('trashbag', 23.5, 25.7, 40, 0), ('trashbag', 23.35, 26.05, 120, 0)): put(n, x, F + y, z, ry, col='box')
for n, x, z, ry, y in (('metal_toolbox', 21.2, 35.25, 170, .94), ('coil_big', 20.7, 35.3, 0, .94), ('exit', 11.24, 34.85, -90, 2.42), ('hosereel', 16.7, 35.57, 0, 1.45), ('security_camera_01', 23.5, 35.4, 45, 2.2)): put(n, x, F + y, z, ry, col='none')
empty('Corridor', 17, F, 34.8, 90)
for x, z, ry, p in ((12.1, 35.3, 180, 'lean'), (14.9, 35.35, 180, 'lean'), (16.4, 35.3, 170, 'stand'), (18.9, 35.35, 180, 'lean'), (17.4, 34.3, 0, 'stand'), (22.9, 30.2, 90, 'stand'), (23.45, 29.9, -90, 'lean'), (22.6, 33.2, 45, 'stand')): spot('corridor', x, F, z, ry, p)
zone('corridor', CX0 - .1, CX1, F - .1, C, CZ0, CZ1, 'corridor'); zone('corridor', 22.1, CX1, F - .1, C, 24.6, CZ0 + .1, 'corridor')
leaf('dressing', 13.4 - .43, F, CZ1 + .08, 0, .86, dh, 'green_paint', 'flush', 92, 'cream_paint', lock='dressing', extra=lambda s, w, h: stick_wall((0, -.0225), (w, -.0225), .4, 1.95, 13, -1, seed=31, clump=3)); leaf('dressing2', 20.2 - .43, F, CZ1 + .08, 0, .86, dh, 'green_paint', 'flush', 92, 'cream_paint', lock='dressing2', extra=lambda s, w, h: stick_wall((0, -.0225), (w, -.0225), .4, 1.95, 18, -1, seed=32, clump=3)); leaf('elec', 23.1 - .4, F, CZ1 + .08, 0, .8, dh, 'grey_paint', 'flush', 0, lock='x', en='Electrical room. No.', fr='Local électrique. Non.', auto=False)
leaf('office', 15.6 + .43, F, CZ0 - .08, 180, .86, dh, 'green_paint', 'flush', 92, 'cream_paint', start=1, extra=lambda s, w, h: stick_wall((0, -.0225), (w, -.0225), .4, 1.95, 7, -1, seed=33, clump=2)); leaf('shower', 18.1 + .4, F, CZ0 - .08, 180, .8, dh, 'cream_paint', 'flush', 92, lock='shower', extra=lambda s, w, h: (stick_wall((0, -.0225), (w, -.0225), .4, 1.95, 16, -1, seed=34, clump=3, scr=4), paper('shower', w * .5, 1.5, -.0225, (0, 0, -1), .21, 1.5, 0, lift=.007))); leaf('wc_back', 19.8 + .38, F, CZ0 - .08, 180, .76, dh, 'cream_paint', 'flush', 92, lock='wc_back', extra=lambda s, w, h: stick_wall((0, -.0225), (w, -.0225), .4, 1.95, 22, -1, seed=35, clump=3, scr=6))
with obj('cor_frames', col='none'):
    for x, w, z in ((13.4, .86, CZ1 + .08), (20.2, .86, CZ1 + .08), (23.1, .8, CZ1 + .08), (15.6, .86, CZ0 - .08), (18.1, .8, CZ0 - .08), (19.8, .76, CZ0 - .08)): frame('cream_paint', (x - w / 2, z), (x + w / 2, z), F, dh, .16)
    frame('cream_paint', (CX0 - .1, 34.15), (CX0 - .1, 35.55), F, 2.2, .20)
print('corridor'); redraw()

# --------------------------------------------------------------- band dressing room
St.room = 'dressing'; x0, x1, z0, z1 = DR; view((16.8, F + 1.65, 36.2), (12.4, F + .8, 39.5), 20)
with obj('dressing', layer='Ground'): room_box(x0, x1, z0, z1, F, C, dict(W='red_brick', E='cream_plaster', N=W, S='cream_plaster'), 'floor_wood', 'ceil_white', dict(S=[dr(13.4 - x0)]), base='wood_dark', reveal='cream_paint')
with obj('dr_fix', col='none'):
    ibeam('cream_paint', x0, 37.9, x1, 37.9, C, .18, .12); tube('cream_paint', [(x1 - .1, C, 39.9), (x1 - .1, F, 39.9)], .045, 14); conduit('galva', [(x0 + .03, C - .1, 36.2), (x0 + .03, C - .1, 39.96), (13.2, C - .1, 39.96), (13.2, F + 1.9, 39.96)], .010)
    stick_wall((x1, 36.2), (x1, 39.8), F + .9, F + 2.3, 44, 1, seed=41, scr=9, clump=4); stick_wall((14.4, z0), (17.3, z0), F + .9, F + 2.3, 34, 1, seed=42, scr=7, clump=3); taped('day2', 14.25, F + 1.6, z0 + .004, (0, 0, 1), .21); taped('rider', 14.5, F + 1.58, z0 + .004, (0, 0, 1), .19); paper('set1', 16.0, F + 1.55, z0, (0, 0, 1), .2, 3, .015); paper('p_nosmoke', 12.6, F + 1.9, z0, (0, 0, 1), .15, 0); paper('poster4', x0, F + 1.75, 36.9, (1, 0, 0), .6, None, 0, 'posters', .012); paper('poster7', x0, F + 1.7, 37.75, (1, 0, 0), .6, None, 0, 'posters', .012)
    for i, y in enumerate((F + 2.0,)): box('wood_dark', 16.0, y, z0 + .03, 1.9, .10, .025, .004); [tube('blk_metal', [(15.2 + k * .27, y + .05, z0 + .04), (15.2 + k * .27, y + .02, z0 + .11), (15.2 + k * .27, y + .07, z0 + .12)], .007, 7, .02) for k in range(7)]
    box('wood_counter', 12.9, F + .74, 39.72, 3.1, .05, .52, .006); [box('wood_dark', x, F, 39.72, .05, .74, .46, .004) for x in (11.45, 12.95, 14.4)]
    box('wood_dark', 15.95, F + 1.15, 39.86, 1.3, .03, .26, .003)
for x in (12.2, 13.75): put('mirror_bulbs', x, F + .98, 39.97, 0, col='none')
put('sofa_03', 12.0, F, 37.55, -90, .86); put('sofa_02', 15.75, F, 39.42, 0); put('WoodenTable_01', 13.65, F, 37.6, 90, (.9, .86, .9))
put('foldtable', 16.98, F, 37.6, 90, (.92, 1, .92)); put('cloth_white', 16.98, F, 37.6, 90, (.92, 1, .92), col='none'); put('fridge_small', 17.08, F, 36.35, 90); put('rail', 15.0, F, 36.3, 0, col='none'); put('coffee_table_round_01', 14.35, F, 38.45, 0, (.75, .85, .75))
ty = F + .765
for n, x, y, z, ry in (('vintage_electric_kettle', 16.95, ty, 36.95, 60), ('mugs', 17.05, ty, 37.25, 90), ('chips', 16.9, ty, 37.75, 80), ('hummus', 16.75, ty, 38.0, 60), ('bowl_couscous', 17.05, ty, 38.05, 0), ('baguettes', 17.1, ty, 38.35, 0), ('wooden_cutting_board', 16.75, ty, 37.45, 80), ('bananas', 17.05, ty, 37.5, 20), ('food_apple_01', 16.7, ty, 37.2, 0), ('food_apple_01', 16.78, ty, 37.14, 60), ('lemon', 16.72, ty + .04, 37.46, 0), ('waterpack', 16.9, F, 38.65, 5), ('wine', 17.18, ty, 37.62, 0), ('can_volt', 16.62, ty, 37.75, 0), ('can_volt', 16.68, ty, 37.82, 40), ('can_beer', 16.66, ty, 38.25, 70), ('pet', 16.6, ty, 37.95, 0),
        ('pint', 13.7, F + .445, 37.2, 0), ('can_beer', 13.55, F + .445, 37.9, 0), ('can_dead', 13.8, F + .445, 38.0, 60), ('cigarette_pack', 13.6, F + .445, 37.55, 25), ('clipboard', 13.7, F + .445, 37.65, -20), ('plate_used', 13.55, F + .445, 37.35, 0), ('towels', 15.6, F + 1.18, 39.86, 90), ('towels_b', 16.15, F + 1.18, 39.86, 90), ('medical_tape', 12.5, F + .79, 39.65, 0), ('gaffer', 13.0, F + .79, 39.6, 0), ('can_kola', 11.8, F + .79, 39.7, 0), ('mug', 14.1, F + .79, 39.66, 100), ('laptop_daw', 13.2, F + .79, 39.62, 4), ('pet', 12.95, F + .79, 39.8, 0), ('throw_pillows_01', 15.6, F + .42, 39.45, 10), ('book_encyclopedia_set_01_0', 0, -50, 0, 0), ('bin', 16.95, F, 39.35, 0), ('case_small', 11.75, F, 36.15, 20), ('vintage_suitcase', 0, -50, 0, 0), ('coil', 14.9, F, 36.7, 0), ('potted_plant_04', 16.45, F + 1.18, 39.86, 0), ('boombox', 0, -50, 0, 0)):
    if y > -20: put(n, x, y, z, ry, col='none')
for i, (n, sc) in enumerate((('shirt_plain', 1), ('towel_hung', 1), ('shirt_grey', 1), ('tee3', 1), ('shirt_plain', 1), ('towel_hung_b', 1))): x = 14.45 + i * .21; (put(n, x, F + 1.62 - (.10 if 'towel' not in n else -.02), 36.3, 90 + jit(8), sc, col='none'), 'towel' in n or put('hanger', x, F + 1.525, 36.3, 90, col='none'))
for k, n in ((1, 'shirt_plain'), (3, 'shirt_grey'), (5, 'shirt_plain')): put(n, 15.2 + k * .27, F + 1.98, z0 + .10, 180, (.8, 1, 1.6), col='none')
for z in (36.9, 39.0): put('pendant_dressing', 14.4, F + 2.05 - .28, z, 0, (1, 1, 1), col='none')
light('dress_a', 'point', 14.4, F + 1.72, 36.9, 'dressing', 1500, 2700, 5.5); light('dress_b', 'point', 14.4, F + 1.72, 39.0, 'dressing', 1500, 2700, 5.5); light('dress_m', 'point', 12.95, F + 1.45, 39.45, 'mirror', 1300, 2700, 4.5)
for x, z, ry, p, y in ((12.12, 36.75, 90, 'sit', 0), (12.12, 37.55, 90, 'sit', 0), (12.12, 38.35, 90, 'sit', 0), (15.45, 39.25, 180, 'sit', 0), (16.15, 39.25, 180, 'sit', 0)): spot('dressing', x, F, z, ry, p)
for x, z, ry in ((12.4, 39.0, 0), (13.8, 39.0, 0)): put('folding_wooden_stool' if x > 13 else 'metal_stool_02', x, F, z, 20, col='none'); spot('dressing', x, F, z, ry, 'sit', '', (x, F + 1.4, 39.9))
spot('dressing', 16.2, F, 37.5, 90, 'stand', 'snack water beer coffee'); spot('dressing', 16.4, F, 36.6, 90, 'stand', 'water beer snack coffee'); spot('dressing', 14.9, F, 37.7, -100, 'stand'); spot('dressing', 13.0, F, 36.4, 150, 'stand', 'warmup stretch call_home')
zone('dressing', x0, x1, F - .1, C, z0, z1, 'small', .4); put('switch', 13.98, F + 1.15, z0 + .006, 180, col='none', kind='switch', args=dict(circuit='dressing')); put('radiator', x1 - .12, F, 36.9 + 2.55, 90, (.8, 1, 1), col='none') if False else None
print('dressing room'); redraw()

# --------------------------------------------------------------- support dressing room: what is left
St.room = 'dressing2'; x0, x1, z0, z1 = D2; view((21.6, F + 1.65, 36.2), (18.2, F + .8, 39.5), 20)
with obj('dressing2', layer='Ground'): room_box(x0, x1, z0, z1, F, C, 'grey_plaster', 'lino_grey', 'ceil_tile', dict(S=[dr(20.2 - x0)]), base='dark_grey', reveal='cream_paint')
with obj('dr2_fix', col='none'):
    stick_wall((x0, 36.2), (x0, 39.8), F + .6, F + 2.3, 70, -1, seed=51, scr=14, clump=5); stick_wall((x0 + .2, z1), (x1 - .2, z1), F + .9, F + 2.3, 40, -1, seed=52, scr=12, clump=4); stick_wall((x1, 36.2), (x1, 39.8), F + .8, F + 2.3, 40, 1, seed=53, scr=10, clump=4); taped('day', 19.4, F + 1.6, z0 + .004, (0, 0, 1), .21); box('plast_white', 18.6, F + .72, 39.74, 1.7, .03, .46, .004); [box('dark_grey', x, F, 39.74, .03, .72, .4, .003) for x in (17.85, 19.35)]; box('mirror', 18.6, F + 1.0, 39.985, .9, .7, .01, .001); box('dark_grey', 18.6, F + .98, 39.992, .94, .74, .01, .001)
    for m, r, x in (('grey_paint', .055, 21.7), ('red_paint', .024, 21.55), ('cream_paint', .03, 21.45)): conduit(m, [(x, C - .01 - r, z0), (x, C - .01 - r, z1)], r, 1.5)
put('batten_dressing2', 19.7, C, 37.9, 90, col='none'); light('dress2', 'point', 19.7, C - .25, 37.9, 'dressing2', 1900, 4400, 6.5)
put('sofa_02', 21.35, F, 38.6, 90, .92); put('foldtable', 18.0, F, 37.2, 90, (.8, 1, .75)); put('fridge_white', 21.5, F, 36.45, 90); put('metal_trash_can_0', 21.5, F, 37.35, 0) if 'metal_trash_can_0' in LIB else None
for n, x, y, z, ry in (('SchoolChair_01', 18.7, F, 39.1, 10), ('SchoolChair_01', 19.15, F, 37.55, -80), ('plastic_monobloc_chair_01', 19.3, F, 36.5, 160), ('chips', 18.0, F + .755, 37.0, 100), ('can_beer', 18.1, F + .755, 37.4, 0), ('can_beer', 18.2, F + .755, 37.45, 0), ('can_dead', 17.9, F + .755, 37.6, 0), ('pet', 18.05, F + .755, 36.7, 0), ('pet', 18.15, F + .755, 36.62, 0), ('plate_used', 18.0, F + .755, 37.8, 0), ('waterpack', 18.0, F, 36.3, 90), ('case_small', 18.4, F, 38.3, 15), ('case_tall', 21.45, F, 37.7 - .0 + 2.0, 90), ('towel_hung_b', 18.7, F + .92, 39.42, 10), ('gaffer', 18.3, F + .75, 39.7, 0), ('mug', 19.0, F + .75, 39.7, 0), ('laptop_mail', 18.65, F + .75, 39.68, -8), ('coil', 20.3, F, 39.5, 0), ('trashbag', 20.7, F, 36.1, 30), ('cardboard_box_01', 20.4, F, 39.65, 8)): put(n, x, y, z, ry, col='box' if n in ('SchoolChair_01', 'case_tall', 'plastic_monobloc_chair_01', 'cardboard_box_01') else 'none')
for x, z, ry, p in ((21.25, 38.2, -90, 'sit'), (21.25, 38.95, -90, 'sit'), (18.7, 39.0, 0, 'sit'), (19.15, 37.55, -90, 'sit'), (19.3, 36.6, -10, 'sit'), (19.9, 38.9, 200, 'stand'), (20.2, 37.4, 230, 'stand')): spot('dressing2', x, F, z, ry, p)
zone('dressing2', x0, x1, F - .1, C, z0, z1, 'small', .2); put('switch', 20.8, F + 1.15, z0 + .006, 180, col='none', kind='switch', args=dict(circuit='dressing2'))
print('support dressing room'); redraw()

# --------------------------------------------------------------- production office
St.room = 'office'; x0, x1, z0, z1 = OF; view((16.6, F + 1.65, 33.4), (13.4, F + .9, 30), 20)
with obj('office', layer='Ground'): room_box(x0, x1, z0, z1, F, C, 'white_plaster', 'lino_grey', 'ceil_tile', dict(N=[dr(15.6 - x0)]), base='dark_grey', reveal='cream_paint')
with obj('of_fix', col='none'):
    box('cork', x0 + .012, F + 1.15, 31.3, .02, .95, 1.5, .003); [box('oak', x0 + .014, y, 31.3, .03, .03, 1.56, .003) for y in (F + 1.13, F + 2.09)]; [box('oak', x0 + .014, F + 1.13, z, .03, .99, .03, .003) for z in (30.54, 32.06)]
    for it, z, y, w, a in (('day', 30.75, 1.62, .21, -1), ('day2', 31.0, 1.66, .21, 2), ('rider', 31.28, 1.60, .20, -2), ('evac', 31.62, 1.75, .30, 1), ('set2', 31.55, 1.42, .16, 5), ('wifi', 31.9, 1.55, .2, -3), ('laundry', 31.05, 1.32, .2, 3), ('nopublic', 31.88, 1.36, .15, -4)): paper(it, x0 + .024, F + y, z, (1, 0, 0), w, a, .008); [cyl(m, x0 + .024, F + y + .10, z, .006, .012, 8, .002, 'x') for m in ('red_paint',)]
    for i, (t) in enumerate((0, 1, 2)): paper('day', 13.3 + i * .23, F + 1.62, z0, (0, 0, 1), .21, None, .006)
    taped('stage_r', 14.6, F + 1.7, z0 + .003, (0, 0, 1), .26); stick_wall((14.9, z0), (16.9, z0), F + 1.0, F + 2.2, 16, 1, seed=61, clump=2); conduit('plast_white', [(x1 - .015, F + .3, 31.0), (x1 - .015, F + .3, 33.6)], .012); box('grey_paint', 16.86, F, 30.0, .28, 1.95, .9, .006); [box('grey_paint', 16.71, F + .06 + k * .47, 30.0, .012, .44, .84, .004) for k in range(4)]; [box('chrome', 16.70, F + .30 + k * .47, 30.0, .012, .015, .12, .003) for k in range(4)]
put('metal_office_desk', 13.7, F, 30.05, 180, col='box'); put('foldtable', 13.35, F, 32.0, -90, (.92, 1, .9)); put('batten_office', 15.0, C, 31.6, 0, col='none'); light('office', 'point', 15.0, C - .25, 31.6, 'office', 2300, 4100, 6.5)
print('desk', SIZE.get('metal_office_desk')); dy = F + SIZE['metal_office_desk'][1]
for n, x, y, z, ry in (('laptop_mail', 13.7, dy, 30.1, 180), ('desk_lamp_arm_01', 14.35, dy, 29.75, 150), ('mug', 13.3, dy, 30.15, 0), ('clipboard', 14.1, dy, 30.2, 160), ('office_notepads_5', 14.35, dy, 30.2, 10), ('printer', 13.3, F + .75, 32.5, -90), ('chargers', 13.25, F + .75, 31.75, -90), ('radio', 13.5, F + .75, 31.35, 200), ('gaffer', 13.2, F + .75, 31.3, 0), ('gaffer_w', 13.2, F + .80, 31.3, 0), ('binder_notebook', 13.5, F + .75, 32.0, 80), ('medical_box', 13.3, F + .75, 32.95 - .1, -80), ('towels', 13.3, F, 32.6, 0), ('towels_b', 13.3, F, 32.15, 5), ('waterpack', 13.35, F, 31.6, 90), ('cardboard_box_01', 16.6, F, 31.1, 90), ('cardboard_box_01', 16.62, F + .29, 31.12, 84), ('wall_clock', 16.0, F + 2.15, z0 + .03, 180), ('bin', 14.9, F, 29.75, 0), ('case_small', 16.55, F, 32.6, 90), ('coil_blue', 16.55, F + .34, 32.6, 0), ('tee3', 16.93, F + 1.9, 32.9, 90)): put(n, x, y, z, ry, col='box' if n == 'cardboard_box_01' else 'none')
put('chair_cafe2', 13.75, F, 30.85, 0, col='none'); put('SchoolChair_01', 14.9, F, 30.6, 230, col='none'); put('dining_chair_02', 14.35, F, 32.1, -90, col='none'); put('korean_fire_extinguisher_01', 16.85, F, 33.6, 45, col='none')
spot('office', 13.75, F, 30.85, 180, 'sit', 'settle laptop', (13.7, F + .95, 30.1)); spot('office', 14.9, F, 30.6, 230, 'sit', 'settle laptop'); spot('office', 14.35, F, 32.1, -90, 'sit', 'laptop settle'); spot('office', 15.6, F, 32.3, 220, 'stand')
zone('office', x0, x1, F - .1, C, z0, z1, 'small', .3); put('switch', 16.4, F + 1.15, z1 - .006, 0, col='none', kind='switch', args=dict(circuit='office'))
print('office'); redraw()

# --------------------------------------------------------------- the shower, the toilet, the washing machine
St.room = 'shower'; x0, x1, z0, z1 = SH; view((18.6, F + 1.65, 33.6), (17.8, F + 1.1, 31), 18)
with obj('shower', layer='Ground'):
    room_box(x0, x1, z0, z1, F, C, 'tile_metro', 'tile_floor', 'ceil_white', dict(N=[dr(18.1 - x0, .8)]), reveal='cream_paint'); box('porcelain', (x0 + x1) / 2, F, z0 + .52, x1 - x0, .11, .10, .02)
with obj('sh_fix', col='none'):
    cyl('chrome', 18.0, F + .001, z0 + .28, .055, .004, 24, .001); tube('chrome', [(x0, F + 1.98, z0 + .98), (x1, F + 1.98, z0 + .98)], .012, 10); curtain('cloth_white', (x0 + .06, z0 + .98), (x0 + .74, z0 + .98), F + .10, F + 1.95, .12, .035, 6, 6); [box('steel', x1 - .012, F + 1.65, 32.4 + i * .16, .02, .03, .03, .004) for i in range(6)]; [tube('steel', [(x1 - .02, F + 1.67, 32.415 + i * .16), (x1 - .07, F + 1.65, 32.415 + i * .16), (x1 - .08, F + 1.69, 32.415 + i * .16)], .006, 7, .02) for i in range(6)]
    box('oak', x0 + .19, F + .42, 32.85, .34, .03, 1.1, .004); [box('oak', x0 + .19, F, z, .30, .42, .04, .004) for z in (32.4, 33.3)]; box('plast_grey', 18.4, F + .001, 32.35, .75, .012, .5, .004)
    stick_wall((x1, 32.0), (x1, 33.7), F + 1.0, F + 1.55, 6, 1, seed=71, clump=2)
put('shower', 17.95, F, z0 + .001, 180, col='none', kind='tap', args=dict(seconds=600, sound='shower', what='shower'))
for n, x, y, z, ry in (('towel_hung', x1 - .09, F + 1.66, 32.6, 90), ('towel_hung_b', x1 - .09, F + 1.66, 33.05, 90), ('towels', x0 + .19, F + .45, 33.1, 0), ('bleach_bottle', x0 + .12, F, 32.0, 40), ('plastic_broom', x0 + .12, F, 31.7, 90), ('cup', x0 + .2, F + .45, 32.5, 0)): put(n, x, y, z, ry, col='none')
put('batten_shower', 18.07, C, 32.2, 90, (.8, 1, 1), col='none'); light('shower', 'point', 18.07, C - .25, 32.2, 'shower', 1300, 4300, 4.5); put('vent', 18.6, C - .25, z0 + .012, 180, col='none')
spot('shower', 17.98, F, z0 + .45, 20, 'stand', 'shower'); zone('shower', x0, x1, F - .1, C, z0, z1, 'small', .8); put('switch', 18.72, F + 1.15, z1 - .006, 0, col='none', kind='switch', args=dict(circuit='shower'))
St.room = 'wc_back'; x0, x1, z0, z1 = WC
with obj('wcb', layer='Ground'): room_box(x0, x1, z0, z1, F, C, 'cream_plaster', 'tile_floor', 'ceil_white', dict(N=[dr(19.8 - x0, .76)]), reveal='cream_paint')
with obj('wcb_t', col='none'):
    for p, q0, n in (((x0, z0), (x0, z1), (1, 0, 0)), ((x1, z0), (x1, z1), (-1, 0, 0)), ((x0, z0), (x1, z0), (0, 0, 1))): a, b = p, q0; quad('tile_white', (a[0] + n[0] * .006, F, a[1] + n[2] * .006), (b[0] + n[0] * .006, F, b[1] + n[2] * .006), (b[0] + n[0] * .006, F + 1.35, b[1] + n[2] * .006), (a[0] + n[0] * .006, F + 1.35, a[1] + n[2] * .006), n)
    stick_wall((x0 + .006, z0), (x0 + .006, z1), F + 1.0, F + 2.3, 44, -1, seed=81, scr=16, clump=4); stick_wall((x1 - .006, z0), (x1 - .006, z1), F + 1.0, F + 2.3, 50, 1, seed=82, scr=18, clump=4); stick_wall((x0, z0 + .006), (x1, z0 + .006), F + 1.4, F + 2.35, 22, 1, seed=83, scr=8, clump=3); paper('flush', 19.8, F + 1.32, z0 + .006, (0, 0, 1), .2, 2, 0, lift=.004)
put('wc', 19.8, F, z0 + .42, 180, col='box'); put('paperroll', x1 - .006, F + .78, 31.95, 90, (.8, .8, .8), col='none'); put('sink', x0 + .002, F + .86, 33.0, -90, (.75, 1, .75), col='box'); put('tap', x0 + .08, F + .86, 33.0, -90, (.9, .9, .9), col='none', kind='tap', args=dict(sound='tap', seconds=6, what='tap')); put('soap', x0 + .006, F + 1.25, 33.35, -90, col='none')
put('switch', x0 + .006, F + 1.30, z0 + .33, 180, (.001, .001, .001), col='none', kind='thing', args=dict(what='flush', en='Flush', fr="Tirer la chasse", sound='flush', rest=9)) if False else None
put('batten_wc_back', 19.8, C, 32.5, 90, (.6, 1, 1), col='none'); light('wcb', 'point', 19.8, C - .25, 32.5, 'wc_back', 1100, 4300, 4); put('plunger', x1 - .16, F, 31.35, 0, col='none'); put('all_purpose_cleaner', x1 - .12, F, 31.55, 0, col='none')
with obj('wcb_m', col='none'): box('mirror', x0 + .014, F + 1.15, 33.0, .008, .55, .42, .001)
spot('wc_back', 19.8, F, z0 + 1.02, 180, 'stand', 'toilet'); spot('wc_back', x0 + .62, F, 33.0, -90, 'stand', 'wash_face'); zone('wc_back', x0, x1, F - .1, C, z0, z1, 'small', .8); put('switch', 20.33, F + 1.15, z1 - .006, 0, col='none', kind='switch', args=dict(circuit='wc_back'))
St.room = 'laundry'; put('washer', 21.33 - .33, F, 32.24, 180); put('washer', 21.33 + .33, F, 32.24, 180)
with obj('laun', col='none'): taped('laundry', 21.33, F + 1.35, LA[2] + .003, (0, 0, 1), .24); box('oak', 21.33, F + 1.65, 32.05, 1.3, .03, .28, .004); tube('blk_metal', [(LA[0], F + 1.55, 32.75), (LA[1], F + 1.55, 32.75)], .012, 10)
for n, x, y, z, ry in (('multi_cleaner_5_litre', 20.95, F + 1.68, 32.05, 175), ('bleach_bottle', 21.2, F + 1.68, 32.03, 200), ('towels', 21.65, F + 1.68, 32.05, 90), ('shirt_grey', 21.0, F + 1.53, 32.75, 4), ('towel_hung', 21.5, F + 1.56, 32.75, 0), ('wicker_basket_01', 21.0, F + .87, 32.2, 10), ('cup', 21.6, F + .87, 32.1, 0)): put(n, x, y, z, ry, col='none')
print('wet rooms'); redraw()

# --------------------------------------------------------------- back stairs and the passage to the courtyard
St.room = 'stairs_back'; view((23, F + 1.65, 28), (23, -1.2, 20), 20); rs, tr = .18, .27
def flight_(m, x0, x1, z, y, n, dz, side='conc'):
    """n risers going up along dz (+1 or -1) from (z, y)."""
    for i in range(n):
        zz = z + dz * tr * i; yy = y + rs * (i + 1); a, b = sorted((zz, zz + dz * (tr if i < n - 1 else .02))); quad(m, (x0, yy - rs, zz), (x1, yy - rs, zz), (x1, yy, zz), (x0, yy, zz), (0, 0, -dz)); plate(m, [(x0, a), (x1, a), (x1, b), (x0, b)], yy); box('alu', (x0 + x1) / 2, yy - .012, zz + dz * .018, x1 - x0 - .04, .0145, .04, .001)
with obj('bstairs', layer='Ground'):
    flight_('conc_floor', 22.2, 23.8, 24.7, F, 10, -1); zl = 24.7 - tr * 9; plate('conc_floor', [(22.2, zl - 1.1), (23.8, zl - 1.1), (23.8, zl + .02), (22.2, zl + .02)], F + 1.8); z2 = zl - 1.1; flight_('conc_floor', 22.2, 23.8, z2, F + 1.8, 10, -1); zt = z2 - tr * 9; print('top of the back stairs at z', round(zt, 2))
    plate('conc_floor', [(6.3, 16.2), (23.8, 16.2), (23.8, zt + .02), (22.2, zt + .02), (22.2, 17.8), (6.3, 17.8)], 0)
    for a, m in ((23.88, 'A'), (22.12, 'B')): wall(W if m == 'A' else None, W if m == 'B' else None, (a, 17.8 if m == 'B' else 16.2), (a, 24.7), F if m == 'x' else -3.6, 2.6, .16)
    wall('cream_plaster', None, (6.3, 16.12), (23.8, 16.12), 0, 2.6, .16, [(.25, 1.21, 0, 2.1)], 'cream_paint'); wall(None, 'cream_plaster', (6.3, 17.88), (22.2, 17.88), 0, 2.6, .16); wall(None, 'cream_plaster', (6.22, 16.2), (6.22, 17.8), 0, 2.6, .16); plate('ceil_white', [(6.3, 16.2), (23.8, 16.2), (23.8, 22), (22.2, 22), (22.2, 17.8), (6.3, 17.8)], 2.6, False)
    V = [(22.2, 2.6, 22), (23.8, 2.6, 22), (23.8, C, 24.72), (22.2, C, 24.72)]; quad('ceil_white', *V, (0, -1, -.6)); quad(W, (22.2, F, 24.71), (22.2, F, 24.70), (22.2, C, 24.70), (22.2, C, 24.71), (1, 0, 0))
with obj('bs_rail'):
    for x in (22.28, 23.72): tube('red_paint', [(x, F + .95, 25.1), (x, F + .95, 24.75), (x, F + 1.8 + .95, zl), (x, F + 1.8 + .95, z2), (x, .95, zt), (x, .95, zt - .3)], .021, 12, .08); [tube('blk_metal', [(x + (-.06 if x < 23 else .06), F + h, z), (x, F + h, z)], .009, 7) for z, h in ((24.7, .95), (23.5, 1.75), (zl - .5, 2.75), (20.2, 3.35), (zt, 4.55))]
with obj('bs_wall', col='none', shadow=False):
    stick_wall((23.8, 17), (23.8, 24.6), .6, 2.0, 40, 1, seed=91, scr=8, clump=4); stick_wall((22.2, zl - 1), (22.2, 24.6), -2.2, -.7, 30, -1, seed=92, scr=6, clump=3); stick_wall((8, 17.8), (22, 17.8), .8, 2.1, 70, -1, seed=93, scr=12, clump=7); [paper('poster%d' % i, 9.5 + i * 2.1, 1.55, 17.8, (0, 0, -1), .5, None, 0, 'posters', .003) for i in range(6)]; taped('stage_r', 7.9, 1.65, 16.204, (0, 0, 1), .26); taped('cater', 21.0, 1.6, 17.796, (0, 0, -1), .24)
    for i, (m, r) in enumerate((('red_paint', .022), ('grey_paint', .03), ('galva', .012))): conduit(m, [(6.4, 2.48, 16.28 + i * .08), (23.7 - i * .06, 2.48, 16.28 + i * .08), (23.7 - i * .06, 2.48, 21.5)], r, 1.9)
St.room = 'passage'
for x in (8.6, 12.6, 16.6, 20.6): put('batten_passage', x, 2.6, 17.0, 0, col='none')
light('pass_a', 'point', 9.6, 2.3, 17.0, 'passage', 1500, 4000, 6.5); light('pass_b', 'point', 15, 2.3, 17.0, 'passage', 1500, 4000, 6.5); light('pass_c', 'point', 20.5, 2.3, 17.0, 'passage', 1500, 4000, 6.5); St.room = 'stairs_back'
put('batten_stairs_back', 23.0, 2.55, 19.6, 90, col='none'); light('bs_a', 'point', 23.0, 2.0, 19.9, 'stairs_back', 1700, 4300, 6.5); put('bulkhead_stairs', 23.78, -.4, 23.0, 90, col='none'); light('bs_b', 'point', 23.4, -.3, 23.0, 'stairs_back', 800, 3200, 5)
for n, x, z, ry in (('crate_yellow', 19.2, 17.55, 0), ('crate_red', 18.75, 17.55, 5), ('hand_truck', 17.5, 17.6, 180), ('case_low', 12.2, 17.45, 0), ('trashbag', 21.8, 16.6, 0), ('metal_trash_can_1', 21.3, 17.45, 0), ('chairs_stacked', 14.0, 17.5, 180), ('plastic_crate_02', 11.2, 17.55, 0), ('painted_wooden_cabinet', 15.8, 17.48, 0)): put(n, x, 0, z, ry)
for i, n in enumerate(('crate_yellow', 'crate_red')): put(n, 19.2, .285 * (i + 1), 17.55, 3 - i * 5, col='none')
leaf('backdoor', 6.55, 0, 16.12, 0, .94, 2.1, 'green_paint', 'fire', -95, 'cream_paint', room='passage', en='Staff', fr='Personnel', extra=lambda s, w, h: (paper('nopublic', w * .5, 1.55, -.0225, (0, 0, -1), .3, 0, 0, lift=.004), stick_wall((0, -.0225), (w, -.0225), .5, 1.95, 16, -1, seed=94, clump=3)))
zone('corridor', 22.1, 23.8, F - .1, 2.6, 17.8, 24.7, 'corridor'); zone('corridor', 6.3, 23.8, -.1, 2.6, 16.2, 17.8, 'corridor')
finish(); write_mats()
snap('b0', (11.9, F + 1.65, 34.9), (22, F + 1.3, 34.7), 17); snap('b1', (16.9, F + 1.65, 36.2), (12.6, F + .8, 39.2), 16); snap('b2', (21.6, F + 1.65, 36.2), (18.2, F + .9, 39.4), 16); snap('b3', (16.6, F + 1.65, 33.5), (13.4, F + 1.0, 30.2), 16); snap('b4', (18.5, F + 1.65, 33.6), (17.8, F + 1.0, 31), 15); snap('b5', (23, F + 1.65, 29.5), (23, -1.4, 21), 18)
