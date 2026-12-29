"""SO36, Berlin: behind a five-storey house in Kreuzberg a hall as long and low as a tunnel, once a cinema. Bars down both sides, wall lamps left from the film days, thirty layers of posters, and lavatory doors that are an archive. Backstage is an annex at the end of the yard; dinner is what the kebab shop brings."""
view((0, 1.65, 12), (0, 1.8, 40), 18); X0, X1, C = -5.7, 5.7, 5.0; BKW = 'black_wall'; ST = 'stucco_kreuz'
mats(dict(stucco_kreuz=_t('painted_plaster_wall', 3, (.62, .55, .42), (0, .4)), stucco_base=_t('concrete_wall_008', 2.5, (.62, .58, .52), (0, .35)), scar=_t('damaged_plaster', 2.6, (.34, .33, .34), (0, .45)), scar_red=_t('damaged_plaster', 2.6, (.62, .12, .11), (0, .5)), floor_so=_t('concrete_floor_worn_001', 2.2, (.36, .33, .32), (.15, .95))))
room('foyer', X0, 1.0, .35, 9.95, 0, 3.5, dict(W='scar_red', E='scar_red', S=BKW, N=BKW), 'terrazzo', BKW, None, None, .28, '', 'corridor', ev=.1)
room('box', 1.15, X1, .35, 3.05, 0, 2.7, 'scar', 'lino_dark', 'ceil_white', None, None, .4, 'box', 'small')
room('wc_public', 1.15, X1, 3.2, 9.95, 0, 2.8, 'tile_white', 'tile_floor', 'charcoal', None, None, .5, 'wc_public', 'small', .3, 'p_anthracite')
room('hall', X0, X1, 10.3, 45.7, 0, C, dict(W='scar', E='scar', S=BKW, N='blk_brick'), 'floor_so', BKW, None, None, .17, '', 'hall', ev=.05)
room('load', 6.3, 8.5, 30.3, 40.0, 0, 3.2, 'block_grey', 'conc_polish', 'charcoal', None, None, .4, 'stairs', 'corridor', ev=.15)
room('resto', 8.65, 13.7, 30.3, 36.2, 0, 3.0, dict(W='p_yellow', E='brick_white', S='brick_white', N='p_teal'), 'lino_red', 'ceil_white', None, None, .5, 'resto', 'small', ev=.25)
room('corridor', 8.65, 9.85, 36.35, 45.7, 0, 2.7, 'scar_red', 'lino_dark', 'charcoal', None, None, .3, 'corridor', 'corridor', ev=.2)
room('dressing', 10.0, 13.7, 36.35, 40.9, 0, 2.7, dict(W=BKW, E='brick_white', S='scar', N='p_ox'), 'planks', 'ceil_white', 'dark_grey', None, .38, 'dressing', 'small', .4)
room('dressing2', 10.0, 13.7, 41.05, 43.85, 0, 2.7, dict(W='scar', E='brick_white', S='p_teal', N='scar'), 'lino_dark', 'ceil_white', 'dark_grey', None, .42, 'dressing2', 'small', .2)
room('office', 10.0, 13.7, 44.0, 45.7, 0, 2.7, 'grey_plaster', 'lino_grey', 'ceil_white', 'dark_grey', None, .55, 'office', 'small', .3)
room('shower', 6.3, 8.5, 40.15, 42.2, 0, 2.6, 'tile_white', 'tile_floor', 'ceil_white', None, None, .6, 'shower', 'small', .8)
room('wc_back', 6.3, 8.5, 42.35, 43.9, 0, 2.6, 'tile_green', 'tile_floor', 'ceil_white', None, None, .4, 'wc_back', 'small', .8)
H0, F1, FL_ = 18.9, 4.25, 3.55
outer(ST, 'z', 0, -14, 14, F1, H0, -1, 'house'); outer('stucco_base', 'z', 0, -14, 14, -.15, F1, -1, 'house'); outer('brick_works', 'z', 10, -14, -6, -.15, H0, 1, 'housebackl'); outer('brick_works', 'z', 10, -6, 6, 6.2, H0, 1, 'housebackl'); outer('brick_works', 'z', 10, 6, 14, -.15, H0, 1, 'housebackr'); outer('scar', 'x', -14, 0, 10, -.15, H0, -1, 'gable'); outer('scar', 'x', 14, 0, 10, -.15, H0, 1, 'gable')
outer('brick_works', 'x', 6, 10, 30, -.15, 6.2, 1, 'hallwall'); outer('brick_works', 'x', 6, 30, 46, 3.9, 6.2, 1, 'hallwall'); outer('brick_works', 'x', -6, 10, 46, -.15, 6.2, -1, 'hallwall'); outer('brick_works', 'z', 46, -6, 6, -.15, 6.2, 1, 'hallwall')
outer('stucco_base', 'z', 30, 6, 14, -.15, 4.0, -1, 'annex'); outer('stucco_base', 'x', 14, 30, 46, -.15, 4.0, 1, 'annex'); outer('stucco_base', 'z', 46, 6, 14, -.15, 4.0, 1, 'annex')
# the way through to the yard
PX0, PX1 = 6.5, 10.1
hole('z', 0, (PX0 + PX1) / 2, PX1 - PX0, -.15, 3.7, 'hole', bare=True, arch=.7); hole('z', 10, (PX0 + PX1) / 2, PX1 - PX0, -.15, 3.7, 'hole', bare=True, arch=.7)
door('public', 'z', .17, -1.0, 1.9, 2.45, 0, 'dark_grey', double=True, into=-1, style='fire', back='p_red', en='SO36', fr='SO36', trim='iron', room='outside', extra=lambda s, w, h: stick_wall((0, -.0225), (s * w, -.0225), .3, 2.2, 40, -s, seed=5, scr=6, clump=5))
door('hall', 'z', 10.12, -3.0, 2.0, 2.4, 0, 'dark_grey', double=True, into=1, style='port', en='Hall', fr='La salle', trim='iron', start=1, room='foyer', extra=lambda s, w, h: stick_wall((0, -.0225), (s * w, -.0225), .3, 2.2, 30, -s, seed=6, scr=6, clump=4))
hole('x', 1.075, 1.75, 1.5, 1.0, 2.1, 'hole', 'steel'); door('boxdoor', 'z', 3.125, 5.0, .8, 2.0, 0, 'dark_grey', into=-1, room='wc_public', trim='iron')
door('wc', 'x', 1.075, 5.2, .95, 2.1, 0, 'dark_grey', into=1, hinge=0, en='Toilets', fr='Toilettes', trim='iron', room='foyer', extra=lambda s, w, h: (sign('wc', s * w / 2, 1.75, -.023, (0, 0, -1), .4), stick_wall((0, -.0225), (s * w, -.0225), .3, 1.6, 26, -s, seed=7, scr=10, clump=4)))
door('stage', 'x', 6.0, 38.0, 1.9, 2.6, 0, 'iron', double=True, into=1, style='fire', back='p_red', en='Hall', fr='La salle', trim='iron', room='load', start=1)
door('load', 'z', 30.15, 7.35, 1.9, 2.6, 0, 'p_red', double=True, into=-1, style='fire', back='iron', en='Load-in', fr='Chargement', trim='iron', room='outside', extra=lambda s, w, h: stick_wall((0, -.0225), (s * w, -.0225), .4, 2.0, 20, -s, seed=9, scr=6, clump=3))
door('backstage', 'z', 30.15, 10.0, .95, 2.15, 0, 'p_teal', into=1, hinge=0, style='fire', back='p_teal', en='Backstage', fr='Coulisses', trim='iron', room='outside', extra=lambda s, w, h: (sign('door', s * w / 2, 1.6, -.025, (0, 0, -1), .3, -2), sign('private', s * w / 2, 1.2, -.025, (0, 0, -1), .26)))
door('restol', 'x', 8.575, 34.9, .9, 2.05, 0, 'p_red', into=1, hinge=1, en='Kitchen', fr='Cuisine', room='load', start=1, trim='iron')
door('restoc', 'z', 36.275, 9.25, .88, 2.05, 0, 'p_red', into=1, hinge=0, en='Dressing rooms', fr='Loges', room='corridor', start=1, trim='iron')
door('stagec', 'x', 8.575, 39.2, .9, 2.05, 0, 'iron', into=-1, hinge=0, en='Stage', fr='Scène', room='corridor', trim='iron', extra=lambda s, w, h: sign('stage_l', s * w / 2, 1.6, .023, (0, 0, 1), .3))
def B_(item, side, k): return lambda s, w, h: (sign(item, s * w / 2, 1.62, .023 * side, (0, 0, side), .27), stick_wall((0, -.0225 if side < 0 else .0225), (s * w, -.0225 if side < 0 else .0225), .3, 1.95, 16, -s * -side if False else (-s if side < 0 else s), seed=k, scr=4, clump=3))
door('dressing', 'x', 9.925, 37.3, .86, 2.05, 0, 'dark_grey', into=1, hinge=0, lock='dressing', room='corridor', trim='iron', extra=B_('dress1', 1, 41)); door('dressing2', 'x', 9.925, 42.0, .86, 2.05, 0, 'dark_grey', into=1, hinge=0, lock='dressing2', room='corridor', trim='iron', extra=B_('dress2', 1, 42)); door('office', 'x', 9.925, 44.7, .84, 2.05, 0, 'p_yellow', into=1, hinge=0, room='corridor', trim='iron', en='Production', fr='Production', start=1, extra=B_('office', 1, 43))
door('shower', 'x', 8.575, 41.6, .8, 2.05, 0, 'p_teal', into=-1, hinge=1, lock='shower', room='corridor', trim='iron', extra=B_('shower', -1, 44)); door('wc_back', 'x', 8.575, 43.2, .8, 2.05, 0, 'p_teal', into=-1, hinge=1, lock='wc_back', room='corridor', trim='iron', extra=lambda s, w, h: stick_wall((0, -.0225), (s * w, -.0225), .3, 1.95, 30, -s, seed=45, scr=10, clump=4))
# the house: nine windows on each of four floors, somebody at home in some of them
AXES = [-12.45 + i * 3.11 for i in range(9)]; q = random.Random(36)
for f in range(4):
    for i, x in enumerate(AXES):
        lit = q.random(); window('z', 0, x, 1.25, F1 + .85 + f * FL_, F1 + 2.95 + f * FL_ - (f == 3) * .25, 'p_white', 2, 3, fake=True, blind='L.windows.2700' if lit < .22 else 'curtain_cream' if lit < .6 else None, sill='stucco_base', reveal=ST, arch=.18 if f == 1 else 0)
for x in (-11.9, -8.6): window('z', 0, x, 2.7, .55, 3.0, 'p_red', 2, 1, 'glass', fake=True, blind='tile_white', sill='steel', reveal='p_red')
window('z', .17, 3.4, 1.6, 1.9, 2.75, 'iron', 4, 1, 'glass_frost', .2, sill='stucco_base'); window('z', 0, 12.2, 1.7, 1.1, 3.0, 'dark_grey', 2, 2, fake=True, blind='sheet_dark', sill='stucco_base', reveal='stucco_base')
for x in (11.4, 12.9): window('z', 30.15, x, 1.2, 1.0, 2.4, 'p_white', 2, 2, 'glass_dirty', .7, sill='stucco_base', reveal='brick_white')
for z in (33.2, 38.6, 42.4): window('x', 13.85, z, 1.3, 1.3, 2.4, 'p_white', 2, 2, 'glass_frost', .55, sill='stucco_base', reveal='brick_white')
raise_walls(); trims(); windows(); print('walls'); redraw()
# ================================================================ the house from the street
flat_roof((-14, 14, 0, 10), H0, 'conc', 'slate', .3, .3); flat_roof((-6, 6, 10, 46), 6.0, 'conc', 'slate', .2, .25); flat_roof((6, 14, 30, 46), 3.85, 'conc', 'slate', .15, .25); St.room = 'outside'
with obj('stucco', room='outside', col='none'):
    moulding('stucco_base', [(0, 0), (.12, .02), (.16, .12), (.10, .2), (.14, .32), (0, .36)], [(-14, 0), (14, 0)], F1 - .2, False, -1); moulding(ST, [(0, -.5), (.08, -.45), (.12, -.2), (.35, -.05), (.48, 0), (.50, .18), (0, .22)], [(-14, 0), (14, 0)], H0 - .1, False, -1); moulding(ST, [(0, 0), (.07, .02), (.07, .12), (0, .15)], [(-14, 0), (14, 0)], F1 + FL_ * 1 + .1, False, -1)
    for x in np.arange(-13.7, 13.8, .55): box(ST, x, H0 - .42, -.17, .16, .30, .30, .02)
    for f in range(4):
        for i, x in enumerate(AXES):
            y = F1 + .85 + f * FL_; h = 2.1 - (f == 3) * .25; [box(ST, x + s * .75, y - .02, -.035, .20, h + .1, .08, .006) for s in (-1, 1)]
            if f in (0, 1): box(ST, x, y + h + .12, -.05, 1.75, .16, .12, .008); box(ST, x, y + h + .28, -.11, 1.95, .07, .24, .008); [box(ST, x + s * .72, y + h - .12, -.08, .14, .28, .16, .02) for s in (-1, 1)]
            else: box(ST, x, y + h + .08, -.05, 1.75, .10, .12, .008)
            if f == 1 and i % 2 == 0: St.geo.add(ST, [(x - .95, y + h + .35, -.13), (x + .95, y + h + .35, -.13), (x, y + h + .78, -.13)], [(0, 0, -1)] * 3, [(0, 0), (1.9, 0), (.95, .43)], [[0, 1, 2]]); [beam(ST, (x + s * 1.0, y + h + .35, -.10), (x, y + h + .82, -.10), .22, .07) for s in (-1, 1)]
    for y in np.arange(.55, F1 - .5, .52): [box('void', (a + b) / 2, y, -.001, b - a, .035, .006, 0) for a, b in ((-14, -13.6), (-6.8, -2.3), (.3, 2.3), (4.5, 6.3), (10.3, 11.1), (13.2, 14))]
    for x in (-13.8, 6.2, 13.8): tube('zinc', [(x, H0 - .3, -.09), (x, 0, -.09)], .055, 12); [box('zinc', x, y, -.06, .14, .03, .12, .003) for y in np.arange(1, H0 - 1, 2.4)]
for f in (1, 2):
    for i in (2, 6):
        y = F1 + .62 + f * FL_
        with obj('balcony', room='outside', col='none'): box('stucco_base', AXES[i], y - .16, -.55, 2.6, .16, 1.1, .02); [box('stucco_base', AXES[i] + s * 1.0, y - .55, -.35, .16, .4, .7, .03) for s in (-1, 1)]
        railing('iron', [(AXES[i] - 1.25, -.02), (AXES[i] - 1.25, -1.05), (AXES[i] + 1.25, -1.05), (AXES[i] + 1.25, -.02)], y, 1.0, 'bars', 2.4, .016, .12, col='none')
        for k in range(3): put(['planter_box_01_0', 'planter_box_02_0', 'potted_plant_02'][k], AXES[i] - .75 + k * .75, y, -.82, 0, .75, room='outside', col='none')
with obj('durchfahrt', room='outside', layer='Ground'):                         # under the house, through to the yard
    for x, s in ((PX0, 1), (PX1, -1)): face('scar', 'x', x, 0, 10, -.15, 3.0, s)
    soffit('scar', 'z', 0, 10, PX0, PX1, 3.0, 3.7, 12); [box('stone_base', x + s * .16, -.15, z, .3, .5, .3, .08) for x, s in ((PX0, 1), (PX1, -1)) for z in (.3, 9.7)]
with obj('tags', room='outside', col='none', shadow=False):
    q = random.Random(3); k = 0
    for x in np.arange(-13.4, 13.4, .8):
        if PX0 - .3 < x < PX1 + .3 or -2.2 < x < .2 or -13.3 < x < -7.1 or 11.2 < x < 13.2: continue
        for _ in range(3): sign('tag%d' % (k * 5 % 14), x + q.uniform(-.2, .2), q.uniform(.7, 3.0), -.003, (0, 0, -1), q.uniform(.7, 1.5), q.gauss(0, 9), .001 + .0008 * (k % 5)); k += 1
    for x, s in ((PX0, 1), (PX1, -1)):
        for z in np.arange(.9, 9.6, .6): sign('tag%d' % (k * 3 % 14), x + s * .003, q.uniform(.8, 2.6), z, (s, 0, 0), q.uniform(.6, 1.4), q.gauss(0, 10), .001 + .0008 * (k % 5)); k += 1; k % 3 == 0 and sign('poster%d' % (k % 7), x + s * .003, 1.6, z, (s, 0, 0), .5, q.gauss(0, 2), .006)
    for z in np.arange(11, 29.5, .9): sign('tag%d' % (k * 3 % 14), 6.003, q.uniform(.8, 2.6), z, (1, 0, 0), q.uniform(.8, 1.7), q.gauss(0, 8), .001 + .0008 * (k % 5)); k += 1
with obj('name', room='sign', col='none'):
    with at(-1.0, 3.05, -.22): letters('SO 36', 'anton', .92, 'L.neon.0', .07, 'iron')
    box('iron', -1.0, 2.98, -.12, 2.9, .05, .22, .004)
    for x in (-13.35, -7.15): pass
    with at(-10.25, 3.32, -.10): letters('IMBISS', 'bungee', .42, 'L.sign.3600', .05, 'p_red')
light('neon', 'point', -1.0, 3.4, -1.1, 'neon', 1400, 2000, 8, room='sign', colour=(1, .16, .10)); light('imbiss', 'point', -10.2, 2.9, -1.0, 'sign', 900, 3600, 6, room='sign')
for x, z in ((8.3, 2.5), (8.3, 7.5)): put(relit('bulkhead_x', 'court', 3000), x, 3.68, z, 0, 1, room='court', col='none', rx=-90); light('through', 'point', x, 3.2, z, 'court', 1500, 3000, 7, room='court')
with at(7.35, 2.95, 30.0): walllamp('bulkhead', 0, 0, 'court', 4000, 3400, 10, out=.6)
with at(10.0, 2.5, 30.0): walllamp('bulkhead', 0, 0, 'court', 1500, 2700, 6, out=.5)
print('street house'); redraw()
# ================================================================ way in
view((-2, 1.65, 9.4), (-2, 1.7, .6), 17); St.room = 'foyer'
def layers(r, side, u0, u1, y0, y1, n, seed, w=(.42, .56), tags=8):
    """Posters on posters on posters."""
    r = R_(r); q = random.Random(seed); c, nx = {'W': (r.x0, (1, 0, 0)), 'E': (r.x1, (-1, 0, 0)), 'S': (r.z0, (0, 0, 1)), 'N': (r.z1, (0, 0, -1))}[side]; f = (lambda u, y: (c, y, u)) if side in 'WE' else (lambda u, y: (u, y, c))
    with obj('layers', room=r.id, col='none', shadow=False):
        for i in range(n): p = f(q.uniform(u0 + .3, u1 - .3), q.uniform(y0 + .35, y1 - .35)); sign('poster%d' % q.randint(0, 6), *p, nx, q.uniform(*w), q.gauss(0, 3.5), .0015 + i * .00016)
        for i in range(tags): p = f(q.uniform(u0 + .5, u1 - .5), q.uniform(y0, y1 + .4)); sign('tag%d' % q.randint(0, 13), *p, nx, q.uniform(.6, 1.4), q.gauss(0, 10), .002 + n * .00016 + i * .0004)
layers('foyer', 'W', .5, 9.8, .3, 2.6, 60, 1, tags=16); layers('foyer', 'N', -1.9, .9, .3, 2.6, 16, 2, tags=5); layers('foyer', 'E', 5.9, 9.8, .3, 2.6, 22, 3, tags=8)
sign('rules', 1.0 - .004, 1.7, 3.6, (-1, 0, 0), .62); sign('box', .996, 2.42, 1.75, (-1, 0, 0), .9); sign('long', -1.45, 2.75, 9.945, (0, 0, -1), .5, -2)
with obj('foyerpipes', col='none'): [tube(m, [(x, 3.35, .4), (x, 3.35, 9.9)], r, 12) for x, m, r in ((-5.4, 'galva', .11), (-5.05, 'p_red', .03), (.7, 'blk_metal', .05))]
for z in (2.4, 5.2, 8.2): lamp('bulkhead', -2.3, 3.45, z, 'foyer', 900, 2600, 6, light_=False) if False else (put(relit('bulkhead_x', 'foyer', 2500), -2.3, 3.49, z, 0, 1.3, col='none', rx=-90), light('foyer', 'point', -2.3, 3.0, z, 'foyer', 1200, 2500, 6, shadow=z == 5.2))
guards(-1.0, 0.0, -1, 2.5); put('exit', -1.0, 2.8, .41, 180, room='foyer', col='none'); put('extinguisher', -5.4, 0, 9.4, -90, room='foyer', col='none'); put('bistro_table', -4.9, 0, 4.0, 0, (.8, 1.45, .8), room='foyer')
St.room = 'box'
with on('box', 'W', 1.75):
    with obj('boxcounter'): box('steel', 0, .72, -.25, 2.2, .04, .55, .004)
    things([('metal_toolbox', -.6, -.25, 0), ('laptop_mail', .1, -.28, 0), ('clipboard', .6, -.28, 10), ('gaffer_w', .85, -.2, 0)], .76); [(put('SchoolChair_01', x, 0, -1.0, 175, .9, col='none'), spot('box', x, 0, -.98, 0, 'sit', 'tickets' if x < 0 else '', (x, 1.4, 2))) for x in (-.5, .5)]
put('steel_frame_shelves_01', 5.35, 0, 1.6, 90, (1, .9, .9), room='box'); lamp('batten', 3.2, 2.695, 1.7, 'box', 1100, 3500, 5)
St.room = 'wc_public'
with on('wc_public', 'E', 6.9): [stall((i - 1.5) * .95 + .1, .95, 1.5, ['p_red', 'dark_grey', 'dark_grey', 'p_olive'][i], 2.0, 'wc_public', True, i == 1, 22, 80 + i, i == 3) for i in range(4)]
with on('wc_public', 'N', 2.4): urinals(0, 3, .7, div=False)
with on('wc_public', 'W', 7.9): basins(0, 3, .7, trough='steel')
with obj('wcscrawl', col='none', shadow=False):
    stick_wall((X1 - 1.5 - .016, 5.0), (X1 - 1.5 - .016, 8.9), .4, 1.9, 150, 1, seed=88, scr=46, clump=11); stick_wall((1.152, 3.4), (1.152, 9.8), 1.95, 2.6, 60, -1, seed=89, scr=20, clump=8, holes=[(1.2, 2.5, 0, 2.3)]); q = random.Random(8); [sign('tag%d' % (i * 3 % 14), 1.152, q.uniform(.9, 2.4), 8.6 + i * .11, (1, 0, 0), .8, q.gauss(0, 12), .003 + i * .0006) for i in range(6)]
for z in (4.4, 7.6): lamp('batten', 2.6, 2.795, z, 'wc', 1300, 3500, 5.5)
print('foyer'); redraw()
# ================================================================ the tunnel
view((0, 1.65, 12), (0, 1.8, 40), 18); St.room = 'hall'
stage_set(0, 39.5, 9.0, 6.2, 1.1, 0, 3.05, C, mon=-1, mon_x=-4.1, pa=4.55, rear=45.35, stick=34, truss=9.4, legs=False, bright=1.3)
with obj('wingdeck', room='wings', layer='Ground'):
    plate('blk_ply', [(X0, 39.5), (-4.5, 39.5), (-4.5, 45.7), (X0, 45.7)], 1.1); quad('blk_ply', (X0, 0, 39.52), (-4.5, 0, 39.52), (-4.5, 1.1, 39.52), (X0, 1.1, 39.52), (0, 0, -1)); plate('blk_ply', [(4.5, 41.9), (X1, 41.9), (X1, 45.7), (4.5, 45.7)], 1.1)
    with at(5.1, 0, 39.5): ramp(1.18, 1.1, 2.4, 'blk_ply', rails=())
for i in range(11): put('barrier', -5.05 + i * 1.01, 0, 36.8, 0, room='hall') if i != 9 else None
with obj('bones', col='none'):                                                  # beams of poured concrete, and what hangs from them
    for z in np.arange(12.4, 39, 2.45): box('scar', 0, C - .42, z, 11.4, .42, .30, .02)
    tube('galva', [(-4.6, 4.2, 10.4), (-4.6, 4.2, 38.6)], .24, 24); [lathe('galva', [(.24, -.02), (.255, -.02), (.255, .02), (.24, .02)], -4.6, 4.2, z, 24, 'z') for z in np.arange(11.5, 38, 1.8)]; [box('blk_paint', -4.36, 4.12, z, .02, .16, .5, .002) for z in np.arange(13, 38, 3.4)]
    [conduit(m, [(x, y, 10.4), (x, y, 38.8)], r, 2.2) for x, y, m, r in ((5.3, 4.3, 'p_red', .035), (5.1, 4.42, 'blk_paint', .05), (4.9, 4.4, 'galva', .016))]
    for z in np.arange(12.4 + 1.22, 38, 4.9): [box('scar_red', x, 0, z, .16, C - .42, .55, .02) for x in (X0 + .08, X1 - .08)]
for z in np.arange(13.62, 38, 4.9):                                             # the lamps of the cinema
    for s, r in ((-1, -90), (1, 90)):
        with at(s * (5.7 - .16), 2.75, z, r): walllamp('sconce', 0, 0, 'hall_house', 620, 2100, 6.5, out=.35)
        with obj('sconcered', room='hall', col='none'): pass
put('mirrorball', 0, C - .42, 27.1, 0, 1.3, room='hall', col='none')
layers('hall', 'W', 24.0, 36.0, .2, 2.7, 96, 4, tags=22); layers('hall', 'E', 24.6, 36.4, .2, 2.7, 92, 5, tags=22); layers('hall', 'S', -1.7, 5.4, .3, 2.7, 40, 6, tags=12); layers('hall', 'W', 10.6, 13.2, .3, 2.6, 14, 7, tags=4); layers('hall', 'E', 10.6, 15.8, .3, 2.6, 26, 8, tags=7)
with obj('cinema', room='hall', col='none'): sign('tag1', 2.0, 3.6, 10.306, (0, 0, 1), 3.2, 0, .004)
with obj('n36', room='hall', col='none'):
    with at(-3.0, 3.0, 10.36, 180): letters('36', 'anton', .8, 'L.neon.0', .05, 'iron')
light('n36', 'point', -3.0, 3.3, 11.2, 'neon', 500, 2000, 6, room='hall', colour=(1, .16, .1))
with on('hall', 'W', 18.7):
    bar_set(7.6, 'steel', 'steel', back='shelves', backmat='iron', pend='bulb', pendy=2.4, taps=3, workers=3, n=11, k=2300, seed=17, foot='chrome', panel='steel', h=1.12, stools=0, lum=800)
    sign('drinks', 2.9, 2.55, -.004, (0, 0, -1), .7)
with on('hall', 'E', 19.9): bar_set(5.6, 'steel', 'steel', back='crates', backmat='iron', pend='bulb', pendy=2.4, taps=2, workers=2, n=8, k=2300, seed=18, foot='chrome', panel='steel', h=1.12, lum=800, fridge=False)
zone('hallbar', X0, -2.9, -.1, 3, 14.6, 23, 'hall'); zone('hallbar', 2.9, X1, -.1, 3, 16.6, 23.2, 'hall')
with obj('strips', room='hall', col='none'): [box('L.hallbar.2100', s * 3.45, 1.02, z, .02, .02, L_, 0) for s, z, L_ in ((-1, 18.7, 7.4), (1, 19.9, 5.4))]
with at(0, 0, 26.2): foh_set(3.2, 2.0, .2, 'velvet')
with on('hall', 'S', 2.6): merch_set(3.2, lampy=2.5, tables=1)
stains([(-3, 3, 11, 38), (-5.4, 5.4, 24, 38)], 130, 9, .002, (.2, 1.3)); mess([(-3, 3, 13, 24), (-5.2, 5.2, 24, 36)], 40)
with obj('patches', room='hall', col='none', shadow=False): q = random.Random(1); [quad(m, (x - w / 2, .0016 + i * .0002, z - d / 2), (x + w / 2, .0016 + i * .0002, z - d / 2 + .05), (x + w / 2, .0016 + i * .0002, z + d / 2), (x - w / 2, .0016 + i * .0002, z + d / 2 - .06), (0, 1, 0)) for i in range(9) for m, x, z, w, d in [(q.choice(['terrazzo', 'conc_black', 'tile_red', 'blk_ply']), q.uniform(-2.4, 2.4), 12.5 + i * 2.7, q.uniform(.8, 2.4), q.uniform(.7, 2.2))]]
lk = (0, 2.2, 41); q = random.Random(4)
for z in (25.2, 28.4, 31.4, 34.2):
    for s in (-1, 1):
        with obj('ledge'): box('wood_dark', s * 5.52, 1.06, z, .30, .04, 1.7, .005); [box('iron', s * 5.6, .86, z + d, .16, .2, .02, .002) for d in (-.6, .6)]
        spot('tiers', s * 5.1, 0, z - .4, -90 * s if False else (20 if s < 0 else -20), 'lean', '', lk)
for x, z in ((-1.2, 13.0), (.8, 14.2), (-.6, 16.4), (1.0, 18.8), (-1.1, 21.2), (.5, 23.4), (-3.2, 25.6), (3.2, 27.0)): spot('tiers', x, 0, z, q.uniform(-12, 12), 'stand', '', lk)
pit_spots(-4.6, 4.6, 29.2, 36.0, 20, 0, lk); zone('pit', -4.7, 4.7, -.2, 4.9, 28.4, 37.2, 'hall'); zone('tiers', X0, X1, -.2, 4.9, 10.3, 28.4, 'hall'); zone('tiers', X0, -4.7, -.2, 4.9, 28.4, 35.5, 'hall'); zone('tiers', 4.7, X1, -.2, 4.9, 28.4, 35.5, 'hall')
crowd((-5.2, 5.2, 32.6, 36.4, 0, True, 0), (-5.2, 5.2, 27.6, 32.6, 0, False, .25), (-5.0, -1.9, 24.2, 27.6, 0, False, .5), (1.9, 5.0, 24.2, 27.6, 0, False, .5), (-2.6, 2.6, 14.0, 24.0, 0, False, .8)); Plan.site.update(crowdDoor=[-3.0, 0, 11.2], echo='low')
for z in np.arange(13.6, 38, 4.9): put(relit('batten_x', 'hall_work', 4100), 0, C - .44, z - 1.2, 0, (1.4, 1, 1), room='hall', col='none')
for z in (15.5, 23.0, 30.5): light('hall_work', 'point', 0, 4.1, z, 'hall_work', 7000, 4100, 13)
light('hall_work_s', 'spot', 0, 4.4, 27, 'hall_work', 9000, 4100, 13, (0, -1, .04), angle=155, inner=90, shadow=True)
put('exit', 5.62, 2.9, 38.0, 90, room='hall', col='none'); put('exit', -3.0, 2.72, 10.36, 180, room='hall', col='none'); put('hosereel', -5.69, 1.4, 37.6, -90, room='hall', col='none')
for x, y, z, ry, p in ((-5.1, 1.1, 43.2, 95, 'lean'), (-5.2, 1.1, 41.6 + 2.6, 100, 'stand'), (5.1, 1.1, 42.6, 260, 'stand'), (5.2, 1.1, 44.2, 255, 'lean'), (3.4, 0, 38.4, 340, 'stand')): spot('wings', x, y, z, ry, p, '', (0, 2.4, 42))
zone('wings', X0, -4.5, -.1, 4.9, 39.5, 45.7, 'hall'); zone('wings', 4.5, X1, -.1, 4.9, 37, 45.7, 'hall'); zone('wings', -4.5, 4.5, -.1, 1.0, 37.2, 39.5, 'hall')
with at(0, 1.1, 0): cases([('case_long', -5.05, 45.3, 0, 2), ('case_cube', 5.1, 45.3, 0, 2)], 'wings'); things([('towels', -5.05, 45.3, 0, 1.45), ('waterpack', 5.1, 45.3, 5, 1.45)], 0, room='wings')
with obj('wingcloth', room='wings', col='none'): curtain('velvet', (-4.52, 40.0), (-4.5, 41.2), 1.12, 4.5, .2, .05, 5, 7); curtain('velvet', (4.55, 42.8), (4.52, 45.2), 1.12, 4.5, .2, .05, 6, 7)
for x in (-5.1, 5.1): light('wing', 'point', x, 3.0, 42.5, 'running', 100, 6000, 4.5, room='wings', colour=(.12, .25, 1)); light('wing_work', 'point', x, 4.2, 42, 'stage_work', 1300, 4300, 6, room='wings')
print('tunnel'); redraw()
# ================================================================ the annex in the yard
view((9.2, 1.65, 30.9), (13, 1, 35.6), 17); St.room = 'load'
for z in (32.4, 37.2): put(relit('batten_x', 'load', 3900), 7.4, 3.19, z, 90, room='load', col='none')
light('load', 'point', 7.4, 2.8, 34.6, 'load', 2300, 3900, 8, shadow=True); layers('load', 'W', 30.5, 36.8, .4, 2.5, 30, 11, tags=9); layers('load', 'E', 30.5, 34.2, .4, 2.5, 14, 12, tags=5)
cases([('case_long', 6.7, 39.4 - 4.6, 90, 2), ('case_cube', 8.15, 32.4, 90, 2), ('case_low', 6.75, 32.2, 90, 1)], 'load'); things([('hand_truck', 8.1, 33.6, 90), ('trashbag_0', 6.7, 39.6, 0), ('crate_yellow', 8.25, 36.6, 90), ('crate_yellow', 8.25, 36.6, 86, .285)], 0, col='box', room='load')
for x, z, ry, p in ((7.5, 31.0, 0, 'stand'), (8.2, 35.9, -90, 'lean'), (7.5, 36.4, 160, 'stand'), (7.2, 39.4, 200, 'stand'), (7.6, 33.3, 180, 'stand')): spot('stairs', x, 0, z, ry, p)
St.room = 'resto'
with obj('kebabtable', room='resto'):
    box('wood_counter', 11.35, .72, 33.35, .95, .05, 3.6, .01); [box('iron', 11.35 + sx * .38, 0, 33.35 + sz * 1.55, .06, .72, .06, .004) for sx in (-1, 1) for sz in (-1, 1)]
q = random.Random(6)
for i in range(5):
    for s in (-1, 1): z = 31.93 + i * .71; put(['bistro_wood', 'SchoolChair_01', 'chair_cafe', 'plastic_monobloc_chair_01', 'metal_stool_01'][(i * 2 + (s > 0)) % 5], 11.35 + s * .76, 0, z, 90 * s + q.uniform(-14, 14), room='resto'); spot('resto', 11.35 + s * .74, 0, z, -90 * s, 'sit')
for i in range(15): put(q.choice(['dishrack', 'plate_used', 'can_beer', 'can_kola', 'pet', 'dishrack', 'can_volt', 'plate_used', 'lemon']), 11.35 + q.uniform(-.34, .34), .77, 31.8 + i * .22, q.uniform(0, 360), col='none', room='resto')
with on('resto', 'E', 34.9): put('kit_table', 0, 0, -.37, 0, (1.4, 1, 1)); put('kebab', -.55, .91, -.36, 0, .9, col='none'); things([('salad', .1, -.4, 0), ('bowl_couscous', .5, -.38, 0), ('dishrack', .85, -.4, 20), ('dishrack', .84, -.38, 60, .07)], .91); spot('kitchen', -.4, 0, -1.02, 0, 'work', 'cook'); spot('kitchen', .55, 0, -1.02, 0, 'work', '')
with on('resto', 'N', 12.5): put('sink', .4, .86, 0, 0, (1.2, 1, 1)); put('tap', .4, .86, -.08, 0, col='none', kind='tap', args=dict(sound='tap', seconds=6, what='tap')); put('fridge_white', -.55, 0, -.35, 0)
with on('resto', 'W', 32.2):
    with obj('coffee'): box('wood_dark', 0, 0, -.28, 2.4, .9, .52, .006); box('oak', 0, .9, -.29, 2.5, .04, .58, .008)
    things([('urn', -.85, -.28, 0), ('mugs', -.35, -.28, 0), ('mugs', 0, -.28, 90), ('vintage_electric_kettle', .4, -.28, 0), ('crate_red', .9, -.28, 0)], .94); [spot('bar', x, 0, -.95, 0, 'stand' if i % 2 else 'lean', 'coffee beer water snack', (x, 1.2, 0)) for i, x in enumerate((-.9, -.3, .3, .9))]
zone('bar', 8.65, 10.3, -.1, 3, 30.7, 33.8, 'small'); zone('kitchen', 12.2, 13.7, -.1, 3, 33.6, 36.2, 'small')
for x, z in ((11.0, 30.95), (12.2, 31.0), (10.4, 35.6), (10.0, 34.4)): spot('resto', x, 0, z, 30, 'stand', 'breakfast lunch dinner coffee snack hang meeting')
with obj('restowall', col='none', shadow=False): sign('menu', 11.2, 1.75, 36.195, (0, 0, -1), .6); sign('wifi', 10.65, 1.7, 36.195, (0, 0, -1), .22); sign('day', 10.35, 1.7, 36.195, (0, 0, -1), .22); sign('rules', 13.696, 1.75, 31.4, (-1, 0, 0), .5)
layers('resto', 'E', 31.7, 32.6, 1.0, 2.5, 3, 15, tags=1)
for z in (32.4, 34.4): lamp('shade', 11.35, 2.995, z, 'resto', 1300, 2800, 6, shadow=z < 33, drop=.8)
St.room = 'corridor'
for z in (38, 41, 44.2): put(relit('bulkhead_x', 'corridor', 2700), 9.25, 2.69, z, 0, 1.2, room='corridor', col='none', rx=-90); light('corridor', 'point', 9.25, 2.4, z, 'corridor', 900, 2700, 5, shadow=z == 41)
layers('corridor', 'E', 37.9, 41.5, .3, 2.3, 24, 21, tags=8); layers('corridor', 'W', 39.8, 41.1, .3, 2.3, 8, 22, tags=3); layers('corridor', 'N', 8.7, 9.8, .3, 2.3, 8, 23, tags=3); layers('corridor', 'W', 36.4, 38.6, .3, 2.3, 12, 24, tags=4)
for x, z, ry, p in ((8.9, 37.6, 90, 'lean'), (9.6, 38.9, -90, 'lean'), (9.6, 40.6, -90, 'lean'), (8.9, 40.4, 90, 'lean'), (9.2, 43.0 + .9, 180, 'stand'), (9.2, 45.2, 180, 'stand')): spot('corridor', x, 0, z, ry, p)
St.room = 'dressing'; view((10.5, 1.65, 37), (13.2, .9, 40.4), 16)
with on('dressing', 'N', 12.0): mirror_table(0, 3.0, 2)
with on('dressing', 'E', 38.2): sofa('sofa_03', -.05, -.52, 0, 3, s=.84)
with on('dressing', 'S', 12.5): snack_table(-.1, 1.9, seed=41); 
with on('dressing', 'W', 39.3): sofa('sofa_02', 0, -.44, 0, 2, s=.86)
put('industrial_coffee_table', 11.75, 0, 38.5, 0, (.9, .7, .9), room='dressing'); coffee_mess(11.75, 38.5, .44, 12, 7, .28); put('fridge_small', 13.4, 0, 39.85, 90, room='dressing') if False else None
for x, z, ry, o in ((11.9, 37.35, 180, 'snack water beer coffee'), (12.6, 37.35, 180, 'water beer snack coffee'), (11.0, 38.0, 120, 'warmup stretch call_home'), (12.4, 39.3, 200, '')): spot('dressing', x, 0, z, ry, 'stand', o)
layers('dressing', 'W', 37.9, 40.8, .9, 2.4, 12, 31, tags=6)
with obj('drs', col='none', shadow=False): stick_wall((10.2, 40.898), (13.5, 40.898), 1.95, 2.5, 30, -1, seed=44, scr=6, clump=4); stick_wall((13.698, 36.5), (13.698, 38.0), 1.0, 2.4, 20, 1, seed=45, scr=5, clump=2); sign('day2', 13.0, 1.7, 36.355, (0, 0, 1), .001)
for z in (37.6, 39.6): put(relit('pendant_x', 'dressing', 2600), 11.9, 1.8, z, 0, room='dressing', col='none'); light('dressing', 'point', 11.9, 1.72, z, 'dressing', 1200, 2600, 5, shadow=z < 38)
St.room = 'dressing2'
with on('dressing2', 'E', 42.4): sofa('sofa_02', 0, -.46, 0, 2, 'dressing2', .92)
with on('dressing2', 'S', 12.0): snack_table(0, 1.6, seed=43)
with on('dressing2', 'N', 11.9): mirror_table(0, 1.9, 1, 'dressing2', kind='plain', lum=500, place='dressing2')
things([('plastic_monobloc_chair_01', 10.45, 42.95, -100), ('SchoolChair_01', 12.6, 43.25, 20)], 0, col='none', room='dressing2'); spot('dressing2', 10.5, 0, 42.95, 90, 'sit'); spot('dressing2', 12.6, 0, 43.2, 200, 'sit'); spot('dressing2', 11.4, 0, 42.5, 0, 'stand'); layers('dressing2', 'W', 42.6, 43.8, .8, 2.3, 6, 33, tags=3); lamp('bulb', 11.9, 2.695, 42.4, 'dressing2', 1200, 2700, 5, drop=.65, shadow=True)
with on('office', 'N', 12.4): office_set(2.0, 6, board=False); 
with on('office', 'E', 44.85): put('steel_frame_shelves_01', 0, 0, -.25, 0, (.9, .9, .8)); things([('printer', -.1, -.26, 0, .42), ('chargers', .1, -.26, 0, 1.08)])
with on('office', 'S', 11.2): sign('evac', .0, 1.7, -.003, (0, 0, -1), .34); put('chair_cafe', .0, 0, -.35, 0, col='none'); spot('office', 0, 0, -.36, 180, 'sit', 'laptop settle')
spot('office', 10.5, 0, 45.2, 120, 'stand'); lamp('batten', 11.9, 2.695, 44.85, 'office', 1400, 3800, 5)
St.room = 'shower'
with on('shower', 'W', 41.6): shower_set(0, 1.0, .95, 'curtain', 'cloth_blk')
with on('shower', 'S', 7.7): put('bench_wood', 0, 0, -.2, 0, (.6, 1, .9)); hooks(0, 4, 1.7, .2, [('towel_hung', 1), ('towel_hung_b', 2)], 'oak'); put('towels', .2, .45, -.2, 90, col='none')
sign('tag12', 6.8, 1.9, 40.156, (0, 0, 1), .8); lamp('batten', 7.6, 2.595, 41.2, 'shower', 1000, 3700, 4)
St.room = 'wc_back'
with on('wc_back', 'W', 43.1): put('wc', 0, 0, -.34, 0, col='box'); spot('wc_back', 0, 0, -1.0, 0, 'stand', 'toilet')
with on('wc_back', 'N', 7.8): put('sink', 0, .86, 0, 0, (.8, 1, .75)); put('tap', 0, .86, -.06, 0, (.9, .9, .9), col='none', kind='tap', args=dict(sound='tap', seconds=6, what='tap')); spot('wc_back', 0, 0, -.62, 0, 'stand', 'wash_face')
with obj('wcb', col='none', shadow=False): stick_wall((6.4, 42.352), (8.4, 42.352), .5, 2.3, 60, 1, seed=85, scr=30, clump=6); stick_wall((6.302, 42.4), (6.302, 43.8), 1.0, 2.3, 26, -1, seed=86, scr=12, clump=3)
lamp('bulb', 7.4, 2.595, 43.1, 'wc_back', 700, 2600, 3.5, drop=.6)
finish_site()
V_ = [((-1.5, 1.65, 11.0), (.5, 1.8, 40)), ((0, 2.75, 42.8), (0, 1.8, 11)), ((2.2, 1.65, 24.6), (-4.4, 1.5, 16)), ((-1.5, 1.65, 9.5), (-1.2, 1.6, .6)), ((3.0, 1.65, 9.6), (4.3, 1.2, 4)), ((13.2, 1.65, 30.8), (9.2, 1.0, 36)), ((9.25, 1.65, 36.7), (9.25, 1.4, 45)), ((10.4, 1.65, 36.8), (13.2, .8, 40.6)), ((1.6, 1.7, -9), (-3, 6.5, 0)), ((8.3, 1.7, -5), (8.3, 1.9, 9)), ((10.5, 1.7, 21), (8.6, 1.8, 30)), ((-4.6, 1.65, 34.5), (4.2, 1.7, 40.5)), ((10.6, 1.65, 43.4), (13.2, .8, 41.4)), ((7.4, 1.65, 30.8), (7.2, 1.6, 40)), ((4.6, 1.65, 28), (-5.6, 1.5, 33)), ((-9, 1.7, -8), (4, 10, 0))]
shots('berlin', V_)
looks(*[(s, m, *V_[i]) for s, m, i in (('work', 690, 0), ('doors', 1160, 0), ('show', 1290, 1), ('doors', 1160, 2), ('doors', 1160, 3), ('doors', 1160, 4), ('work', 690, 5), ('work', 690, 6), ('doors', 1160, 7), ('work', 690, 8), ('doors', 1200, 8), ('work', 690, 9), ('work', 690, 10), ('work', 690, 11), ('doors', 1160, 12), ('work', 690, 13), ('doors', 1160, 14), ('work', 690, 15))])
