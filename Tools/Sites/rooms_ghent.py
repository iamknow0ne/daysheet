"""Chinastraat, Ghent: a dock warehouse, one bay of it. Everything that is not hall is a plywood cabin built inside: public below, backstage on the deck above, so that catering is a nine-metre table over the heads of the crowd. A swan is painted on the sliding door."""
view((6, 1.65, 15), (5, 2.5, 36), 18); FL, DK = 'conc_polish', 2.95; HX0, HX1 = -3.7, 12.7; ply = 'ply'
EAVE, RIDGE = 7.7, 9.9
# ---- plan
room('foyer', HX0, HX1, 8.3, 13.0, 0, 3.7, dict(W='brick_works', E='brick_works', S='brick_works', N=ply), FL, ply, None, None, .42, 'hallbar', 'corridor', ev=.1)
room('hall', HX0, HX1, 13.3, 39.4, 0, EAVE, dict(W='sheet_white', E='brick_works', S=ply, N=None), FL, None, None, None, .34, '', 'hall', ev=.05, top=True)
room('back', -.3, HX1, 39.6, 41.7, 0, EAVE, dict(W=None, E='brick_works', S='blk_ply', N='brick_works'), FL, None, None, None, .35, 'stairs', 'hall', ev=-.1, top=True)
room('wc_public', HX0, -.45, 22.7, 28.4, 0, 2.7, dict.fromkeys('WESN', 'p_ox'), 'tile_red', ply, None, None, .3, 'wc_public', 'small', .3, 'ply')
CAB = dict(W='sheet_white', E=ply, S=ply, N=ply)
room('kitchen', HX0, -.45, 22.7, 25.4, DK, DK + 2.45, CAB, 'lino_dark', ply, None, None, .5, 'kitchen', 'small')
room('office', HX0, -.45, 25.55, 28.3, DK, DK + 2.45, CAB, 'lino_dark', ply, None, None, .5, 'office', 'small', .3)
room('dressing2', HX0, -.45, 28.45, 32.4, DK, DK + 2.45, dict(CAB, E='p_teal'), 'planks', ply, None, None, .42, 'dressing2', 'small', .2)
room('dressing', HX0, -.45, 32.55, 38.0, DK, DK + 2.45, dict(CAB, S='p_ox'), 'planks', ply, None, None, .42, 'dressing', 'small', .4)
room('shower', HX0, -.45, 38.15, 40.1, DK, DK + 2.45, 'tile_white', 'tile_floor', ply, None, None, .55, 'shower', 'small', .8, 'ply')
room('wc_back', HX0, -.45, 40.25, 41.7, DK, DK + 2.45, dict(W='sheet_white', E=ply, S='p_yellow', N='p_yellow'), 'lino_dark', ply, None, None, .5, 'wc_back', 'small', .8)
panel(ply, 'x', -.3, 22.6, 41.7, 0, DK - .22, 1, 'hall'); panel(ply, 'x', -.3, 22.6, 41.7, DK, DK + 2.6, 1, 'hall'); panel(ply, 'z', 22.55, HX0, -.3, 0, DK - .22, -1, 'hall'); panel(ply, 'z', 22.55, HX0, -.3, DK, DK + 2.6, -1, 'hall')
panel('sheet_white', 'x', HX0, 39.4, 41.7, 5, EAVE, 1, 'hall'); panel('brick_works', 'z', 41.7, HX0, -.3, 5, EAVE, -1, 'hall')
H8 = 8.0
outer('brick_works', 'z', 8, -4, 13, -.15, H8, -1, 'front'); outer('brick_works', 'x', 13, 8, 42, -.15, H8, 1, 'dock'); outer('sheet_dark', 'x', -4, 8, 42, -.15, H8, -1, 'blind'); outer('sheet_dark', 'z', 42, -4, 13, -.15, H8, 1, 'blind')
# ---- ways in and through
door('public', 'z', 8.15, 2.0, 2.0, 2.4, 0, 'dark_grey', double=True, into=-1, maker=gleaf, en='Chinastraat', fr='Chinastraat', trim='dark_grey', room='outside')
hole('z', 13.15, 3.4, 3.6, 0, 3.1, 'hole', 'iron', step=FL)
door('load', 'x', 12.85, 36.0, 2.4, 3.0, 0, 'p_yellow', double=True, into=1, style='fire', back='blk_paint', en='Load-in', fr='Laadkade', trim='iron', room='outside')
door('backstage', 'x', 12.85, 40.35, .96, 2.15, 0, 'p_teal', into=1, hinge=1, style='fire', back='dark_grey', en='Crew', fr='Crew', trim='iron', room='outside', extra=lambda s, w, h: (sign('private', s * w / 2, 1.6, .025, (0, 0, 1), .30), sign('kick', s * w / 2, 1.2, .025, (0, 0, 1), .22, -3)))
hole('z', 39.5, .52, 1.6, 0, 2.6, 'hole', 'blk_ply', step=FL); hole('z', 39.5, .16, .92, DK, DK + 2.5, 'hole', 'blk_ply', step='planks')
door('wc', 'x', -.375, 24.0, .95, 2.1, 0, 'p_ox', into=-1, hinge=0, en='Toilets', fr='Toiletten', trim='iron', room='hall', extra=lambda s, w, h: sign('wc', s * w / 2, 1.65, .023, (0, 0, 1), .38))
for nm, z, m, lk, sg_ in (('kitchen', 23.3, 'galva', '', 'kitchen'), ('office', 27.6, 'p_yellow', '', 'office'), ('dressing2', 29.2, 'p_teal', 'dressing2', 'dress2'), ('dressing', 33.4, 'p_red', 'dressing', 'dress1'), ('shower', 39.3, 'p_sky', 'shower', 'shower'), ('wc_back', 41.0, 'p_sky', 'wc_back', None)):
    door(nm, 'x', -.375, z, .86, 2.05, DK, m, into=-1, hinge=0, lock=lk, room='hall', trim='oak', start=1 if nm == 'kitchen' else 0, extra=(lambda q, k: lambda s, w, h: ((sign(q, s * w / 2, 1.6, .023, (0, 0, 1), .27) if q else paper('p_both', s * w / 2, 1.65, .023, (0, 0, 1), .14, 0)), stick_wall((0, -.0225), (s * w, -.0225), .4, 1.95, 8, -s, seed=k, clump=2)))(sg_, int(z)))
window('x', -.375, 35.4, 2.6, DK + .95, DK + 2.05, 'oak', 3, 1, 'glass', 0, sill=None); window('x', -.375, 30.9, 1.2, DK + .95, DK + 2.05, 'oak', 2, 1, 'glass', 0, sill=None); window('x', -.375, 26.3, 1.2, DK + .95, DK + 2.05, 'oak', 2, 1, 'glass', 0, sill=None); hole('z', 22.625, -2.05, 2.0, DK + 1.0, DK + 2.05, 'hole', 'steel')
for z in (17.2, 21.9, 26.6, 31.3): window('x', 12.85, z, 2.9, 4.3, 6.2, 'dark_grey', 5, 3, 'glass_dirty', .55, sill='conc', reveal='brick_works', bar=.035)
for x in (8.2, 11.0): window('z', 8.15, x, 1.7, 1.1, 2.9, 'dark_grey', 3, 3, 'glass_dirty', .6, sill='conc', reveal='brick_works', bar=.035)
window('z', 8.15, -1.7, 1.9, 1.1, 2.9, 'dark_grey', 3, 3, 'glass_dirty', .6, sill='conc', reveal='brick_works', bar=.035)
for x in (-1.7, 2.0, 5.2, 8.2, 11.0): window('z', 8.0, x, 1.7, 4.6, 6.9, 'dark_grey', 3, 4, fake=True, sill='conc', reveal='brick_works', bar=.035, arch=.35)
hole('x', -3.85, 41.0, .6, DK + 1.5, DK + 2.0, 'hole', 'steel') if False else None
raise_walls(); trims(); windows(); print('walls'); redraw()

# ================================================================ steel and roof
pitched_roof((-4, 13, 8, 42), 8.0, 10.3, 'sheet_dark', .3, 'z', 'sheet_dark', 'galva')
MX = 4.5; BAY = [13.3 + i * 4.68 for i in range(7)]
with obj('sheets', room='hall', layer='Ground', col='none'): inner_roof(HX0, HX1, 13.3, 41.7, EAVE, RIDGE, 'sheet', None, (.30, .62), [(a + .7, b - .7) for a, b in zip(BAY[:4], BAY[1:5])], 'z', .55, 'hall'); [St.geo.add('sheet_white', [(HX0, EAVE, z), (HX1, EAVE, z), (MX, RIDGE, z)], [(0, 0, s)] * 3, [(HX0, 0), (HX1, 0), (MX, 2.2)], [[0, 1, 2]]) for z, s in ((13.3, 1), (41.7, -1))]
with obj('skylight', room='hall', col='none', shadow=False): [quad('L.sky.42', *q, n) for q, n in Plan.sky]; Plan.sky = []
St.room = 'hall'
for i, z in enumerate(BAY):
    zz = min(max(z, 13.45), 41.5)
    with obj('truss', col='none'): steel_truss(HX0 + .1, HX1 - .1, zz, EAVE - .12, RIDGE - .16, 'p_teal', 5, 7.05, .085)
    with obj('column', col='box'):
        for x in (HX1 - .13,): box('p_teal', x, 0, zz, .24, 7.1, .014, .001); [box('p_teal', x + s * .115, 0, zz, .014, 7.1, .22, .001) for s in (-1, 1)]; box('p_teal', x, 0, zz, .34, .03, .32, .003); box('p_yellow', x - .125, .0, zz, .012, 1.5, .225, .001)
    if z < 22:
        with obj('column', col='box'): x = HX0 + .13; box('p_teal', x, 0, zz, .24, 7.1, .014, .001); [box('p_teal', x + s * .115, 0, zz, .014, 7.1, .22, .001) for s in (-1, 1)]; box('p_teal', x, 0, zz, .34, .03, .32, .003)
with obj('purlins', col='none'):
    for s in (-1, 1):
        for t in (.02, .28, .64, .96): x = (HX0 if s < 0 else HX1) + (MX - (HX0 if s < 0 else HX1)) * t; y = EAVE + (RIDGE - EAVE) * t - .06; box('p_teal', x, y - .06, 27.5, .07, .12, 28.4, .002)
    [beam('p_teal', (HX0 + .3, 7.05, a), (HX1 - .3, 7.05, b), .05, .05) for a, b in ((13.45, 17.98), (27.34, 32.02))]
with obj('crane', col='none'):                                                  # the crane stayed because nobody could move it
    [ibeam('p_yellow', x, 13.5, x, 33, 6.95, .30, .15) for x in (HX0 + .45, HX1 - .45)]; ibeam('p_yellow', HX0 + .45, 15.2, HX1 - .45, 15.2, 7.0, .42, .18); box('p_yellow', 9.6, 6.15, 15.2, .8, .42, .5, .02); cyl('dark_grey', 9.6, 6.2, 14.9, .16, .5, 18, .01, 'x'); [tube('steel', [(9.6 + s * .05, 6.2, 15.2), (9.6 + s * .02, 4.95, 15.2)], .006, 6) for s in (-1, 1)]; box('p_red', 9.6, 4.72, 15.2, .2, .26, .12, .02); tube('iron', [(9.6, 4.74, 15.2), (9.6, 4.6, 15.2), (9.69, 4.5, 15.2), (9.6, 4.42, 15.2), (9.52, 4.5, 15.2)], .02, 10, .06); sign('load', 5.2, 6.79, 15.105, (0, 0, -1), .9)
# ================================================================ the deck: plywood on steel, over the public
with obj('deck', room='hall', layer='Ground'):
    plate('planks', [(HX0, 17.5), (1.05, 17.5), (1.05, 32.9), (.62, 32.9), (.62, 41.7), (-.45, 41.7), (-.45, 22.6), (HX0, 22.6)], DK); plate(ply, [(HX0, 17.5), (1.05, 17.5), (1.05, 32.9), (.62, 32.9), (.62, 41.7), (-.3, 41.7), (-.3, 22.55), (HX0, 22.55)], DK - .24, False)
    for a, b in (((1.05, 17.5), (1.05, 32.9)), ((.62, 32.9), (.62, 41.7))): quad(ply, (a[0], DK - .24, a[1]), (b[0], DK - .24, b[1]), (b[0], DK, b[1]), (a[0], DK, a[1]), (1, 0, 0))
    quad(ply, (HX0, DK - .24, 17.5), (1.05, DK - .24, 17.5), (1.05, DK, 17.5), (HX0, DK, 17.5), (0, 0, -1)); quad(ply, (.62, DK - .24, 32.9), (1.05, DK - .24, 32.9), (1.05, DK, 32.9), (.62, DK, 32.9), (0, 0, 1))
with obj('deckposts', col='mesh'):
    for z in (17.62, 21.2, 25.0, 28.8, 32.75): box('p_teal', .93, 0, z, .10, DK - .24, .10, .004); beam('timber', (.93, DK - .34, z), (HX0, DK - .34, z), .08, .18)
with obj('cabtop', room='hall', col='none', layer='Ground'): plate(ply, [(HX0, 22.55), (-.3, 22.55), (-.3, 41.7), (HX0, 41.7)], DK + 2.6)
with obj('rails', col='mesh'):
    railing('timber', [(1.0, 17.55), (1.0, 32.9)], DK, 1.06, 'boards', 1.6, .03, fill=ply); railing('blk_metal', [(.58, 32.95), (.58, 40.75)], DK, 1.06, 'rails', 1.5); railing('timber', [(HX0 + 1.2, 17.55), (1.0, 17.55)], DK, 1.06, 'boards', 1.4, .03, fill=ply)
# stairs: one from the back passage, one from the hall behind a gate
with at(4.29, 0, 41.12, -90): stair(1.05, 15, DK / 15, .245, 'grating', nose=None, rails=(-1, 1), rail='p_yellow', closed=False)
with obj('stairside', room='back', col='none'): [beam('p_yellow', (4.29, .06, z), (.63, DK - .02, z), .02, .22) for z in (40.60, 41.64)]
with at(HX0 + .62, 0, 13.88): stair(1.05, 15, DK / 15, .245, 'timber', nose='tape_yellow', rails=(1,), rail='timber', closed=True, side='ply')
pleaf('gate', HX0 + .09, 0, 13.74, 0, 1.06, 1.12, 'p_red', room='hall', open=-95, en='Private', fr='Privé', auto=True, start=0, lock='', extra=lambda s, w, h: sign('private', s * w / 2, .72, -.02, (0, 0, -1), .34)); print('steel and deck'); redraw()

# ================================================================ the sliding door with the swan
with obj('slidingdoor', room='hall', col='box'):
    x = -.02 + 7.2; [box('p_teal', x - 1.86 + i * .285, .05, 13.42, .281, 3.42, .045, .004) for i in range(14)]; [box('iron', x, y, 13.455, 4.0, .10, .02, .003) for y in (.25, 1.75, 3.2)]; [box('iron', x + s * 1.97, .05, 13.45, .05, 3.42, .03, .003) for s in (-1, 1)]
with obj('doorrail', col='none'): box('iron', 5.4, 3.60, 13.40, 8.2, .10, .06, .004); [(cyl('iron', x, 3.58, 13.44, .09, .03, 18, .004, 'z'), box('iron', x, 3.3, 13.46, .06, .34, .012, .002)) for x in (5.6, 8.7)]
sign('swan', 7.15, 1.78, 13.468, (0, 0, 1), 3.7, 0, .004); sign('bite', 9.55, 1.55, 13.302, (0, 0, 1), .42, -3)

# ================================================================ outside
St.room = 'outside'
with obj('dress_out', room='outside', col='none'):
    for x in np.linspace(-3.85, 12.85, 6): box('brick_works', x, -.12, 7.93, .42, 7.9, .16, .004)
    box('conc', 4.5, 7.68, 7.92, 17.1, .30, .22, .008); box('stone_base', 4.5, -.12, 7.95, 17.0, .55, .12, .008); [box('lintel', x, 2.9, 7.95, 2.1, .26, .10, .006) for x in (-1.7, 8.2, 11.0)]; box('p_teal', 2.0, 2.52, 7.72, 3.6, .22, .5, .01); ibeam('p_teal', -.1, 7.9, 4.1, 7.9, 3.62, .30, .2)
    for z in np.linspace(12.7, 41.9, 7): box('brick_works', 13.07, -.12, z, .16, 7.9, .42, .004)
    box('conc', 13.06, 7.68, 25, .22, .3, 34.1, .008); [tube('zinc', [(13.13, 7.6, z), (13.13, .1, z)], .05, 12) for z in (14.9, 29.4)]; box('conc', 13.35, -.12, 36, .8, .115, 3.4, .01)
    beam('p_yellow', (13.0, 5.6, 36), (14.9, 5.6, 36), .14, .26); beam('p_yellow', (13.0, 6.6, 36), (14.8, 5.72, 36), .06, .06); tube('steel', [(14.6, 5.5, 36), (14.6, 4.3, 36)], .008, 6); box('p_red', 14.6, 4.15, 36, .14, .2, .1, .02)
with obj('name', room='outside', col='none'):
    with at(4.5, 7.05, 7.90): box('iron', 0, -.11, .03, 9.6, .03, .05, .003); letters('CHINASTRAAT', 'ops', .72, 'p_cream', .07, 'iron')
sign('gate', 13.004, 3.35, 33.9, (1, 0, 0), 1.3); sign('gate', 5.1, 2.2, 7.998, (0, 0, -1), .9)
with at(13.15, 3.75, 36, -90): walllamp('bulkhead', 0, 0, 'court', 4500, 3600, 11, out=.6)
with at(13.15, 2.6, 40.35, -90): walllamp('bulkhead', 0, 0, 'court', 1800, 2600, 7, out=.5)
for x in (.4, 3.6): lamp('shade', x, 3.45, 7.5, 'court', 2600, 2700, 9, drop=.75)
print('outside'); redraw()

# ================================================================ foyer
view((0, 1.65, 9), (10, 1.2, 12), 17); St.room = 'foyer'
with on('foyer', 'N', 9.5):
    bar_set(5.6, 'boards', 'planks', back='crates', backmat='ply', fridge=False, pend='shade', pendy=2.15, taps=3, foot='galva', workers=3, n=9, k=2700, panel='boards', seed=6, h=1.1, deep=.7)
    with obj('barcards', col='none'): sign('drinks', -1.9, 2.55, -.004, (0, 0, -1), .75); sign('poster3', 2.3, 2.5, -.004, (0, 0, -1), .55, 1); box('timber', 0, 2.08, -.16, 4.4, .035, .28, .004)
    with at(0, 0, -.16): [St_put(k, x, 2.115, 0, a) for x, k, a in ((-1.9, 'keg', 0), (-1.0, 'crate_red', 0), (.2, 'crate_yellow', 4), (1.0, 'spirit', 0), (1.1, 'spirit2', 20), (1.21, 'spirit3', 0), (1.33, 'wine', 0), (1.45, 'wine', 40), (1.9, 'potted_plant_04', 0))]
with on('foyer', 'W', 11.4): box_set('box', 1.7); 
with obj('boxsign', col='none'): sign('box', HX0 + .004, 2.3, 11.4, (1, 0, 0), 1.0); sign('cloak', HX0 + .004, 2.3, 9.7, (1, 0, 0), .8); sign('evac', HX0 + .004, 1.6, 9.0, (1, 0, 0), .42)
with on('foyer', 'N', .2): put('rail', -.8, 0, -.4, 0, 1, col='box'); [put(k, -.8 + i * .2, 1.52, -.4, 90, 1, col='none') for i, k in zip(range(-3, 4), ('shirt_grey', 'shirt_plain', 'tee3', 'shirt_grey', 'shirt_plain', 'tee1', 'shirt_grey'))]
with obj('foyerjoists', col='none'): [box('timber', x, 3.52, 10.65, .07, .18, 4.7, .003) for x in np.arange(-3.2, 12.6, .82)]; tube('galva', [(HX0, 3.3, 9.1), (HX1, 3.3, 9.1)], .13, 20)
things([('old_tyre', 12.2, 8.75, 20), ('old_tyre', 12.2, 8.75, 60, .17), ('potted_plant_02', 12.2, 8.75, 0, .34), ('painted_wooden_bench', 6.1, 8.62, 180), ('hand_truck', -3.2, 8.7, 200)], 0, col='box', room='foyer')
posters('foyer', 'S', (4.0, 4.6, 6.75), 1.75, .52, seed=3); put('exit', 2.0, 2.75, 8.36, 180, room='foyer', col='none'); put('extinguisher', .55, 0, 8.6, 180, room='foyer', col='none')
for x, sh in ((-1.6, 0), (2.0, 1), (6.0, 0)): lamp('shade', x, 3.52, 10.3, 'foyer', 1900, 3000, 7, shadow=bool(sh), drop=.8)
guards(2.0, 8.0, -1, 2.7); zone('box', HX0, -.6, -.1, 2.7, 9.8, 13, 'small'); print('foyer'); redraw()

# ================================================================ hall and stage
view((6, 1.65, 15), (6, 2, 36), 18)
XC = 6.3; stage_set(XC, 33.3, 9.4, 6.0, 1.0, 0, 3.6, 7.0, mon_x=1.98, mon=-1, pa=5.35, rear=39.1, stick=9, front='blk_ply', drape='velvet', truss=10.4, bright=1.8)
with obj('wingdeck', room='wings', layer='Ground'):
    plate('blk_ply', [(.68, 33.3), (1.6, 33.3), (1.6, 37.6), (.68, 37.6)], 1.0); quad('blk_ply', (.68, 0, 33.3), (1.6, 0, 33.3), (1.6, 1, 33.3), (.68, 1, 33.3), (0, 0, -1)); quad('blk_ply', (.68, 0, 33.3), (.68, 0, 37.6), (.68, 1, 37.6), (.68, 1, 33.3), (-1, 0, 0)); quad('blk_ply', (.68, 0, 37.6), (1.6, 0, 37.6), (1.6, 1, 37.6), (.68, 1, 37.6), (0, 0, 1))
    with at(.3, 0, 38.28, 90): stair(1.2, 5, .2, .26, 'blk_ply', nose='alu')
    with at(11.85, 0, 37.2): ramp(1.6, 1.0, 1.95, 'blk_ply', rails=())
    plate('blk_ply', [(11.0, 39.15), (12.7, 39.15), (12.7, 39.42), (11.0, 39.42)], 1.0)
with obj('wingrail', room='wings'): railing('blk_metal', [(.72, 33.35), (.72, 37.55)], 1.0, 1.0, 'rails', 1.4)
with obj('blackwall', room='hall', col='box'): box('velvet', 11.86, 0, 33.42, 1.62, 5.4, .03, 0)
curtain('velvet', (11.05, 33.35), (12.65, 33.35), .02, 5.4, .2, .05, 5, 6); curtain('velvet', (-.25, 33.0), (.6, 33.0), .02, 2.65, .2, .05, 8, 5); curtain('velvet', (1.05, 33.1), (1.6, 33.2), 1.02, 5.4, .2, .05, 9, 6)
with obj('backwall', room='wings', col='none'): curtain('velvet', (1.65, 39.25), (12.6, 39.25), 1.02 if False else .02, 5.6, .2, .05, 15, 6); tube('blk_metal', [(1.2, 5.63, 39.25), (12.7, 5.63, 39.25)], .024, 10)
with obj('blackback', room='wings', layer='Ground', col='none'): face('blk_ply', 'z', 39.4, -.3, HX1, 0, EAVE, -1, [(-.28, 1.32, 0, 2.6), (-.3, .62, DK, DK + 2.5)])
sign('private', .18, 1.6, 32.94, (0, 0, -1), .3)
with obj('tracks', room='hall', col='none', shadow=False):                       # wagons came in here
    for x in (7.6, 9.035): [quad(m, (x + a, .0025, 13.3), (x + b, .0025, 13.3), (x + b, .0025, 33.3), (x + a, .0025, 33.3), (0, 1, 0)) for m, a, b in (('rubber', -.075, -.03), ('steel', -.03, .035), ('rubber', .035, .075))]
    line_on_floor('tape_yellow', [(1.5, 13.6), (1.5, 32.8)], .1, .003); line_on_floor('tape_yellow', [(12.0, 13.6), (12.0, 32.8)], .1, .003)
stains([(1.4, 12.2, 14, 33)], 60, 7, .003, (.2, .9)); mess([(1.4, 12.2, 17, 33)], 22)
with at(6.3, 0, 20.4): foh_set(3.6, 2.1, .3, 'cloth_blk')
with on('hall', 'W', 20.0): merch_set(3.9, lampy=2.35)
put('poster_', 0, 0, 0) if False else None
with obj('hallpaint', room='hall', col='none'): face('p_teal', 'x', HX1, 13.3, 33.3, 0, 1.3, -1, [(17.2 - 9, 0, 0, 0)][:0], .002); sign('gate', HX1 - .004, 2.6, 24.2, (-1, 0, 0), 2.2); sign('way', HX1 - .004, 2.45, 32.3, (-1, 0, 0), .45); [sign('poster%d' % i, HX1 - .004, 1.75, z, (-1, 0, 0), .52, r) for i, z, r in ((0, 19.6, 1), (4, 20.25, -1), (2, 29.0, 1), (5, 29.65, 0))]
for i, z in enumerate((15.4, 19.0, 23.6, 28.2, 31.2)): put('painted_wooden_bench' if i % 2 else 'plastic_crate_02', 12.25, 0, z, 90, 1 if i % 2 else 1.0, room='hall') if i % 2 else None
with obj('pallets', col='mesh'):
    for z in (16.6, 24.2, 27.0):
        for j in range(3): [box('timber', 12.15 + dx, .144 * j, z, .10, .10, 1.2, .003) for dx in (-.35, 0, .35)]; [box('timber', 12.15, .144 * j + .10, z - .55 + k * .183, .8, .022, .13, .002) for k in range(7)]
for z in (16.2, 17.0, 23.8, 24.6, 26.6, 27.4): spot('tiers', 11.95, 0, z, -90, 'sit', '', (6.3, 2.2, 34))
q = random.Random(3)
for x, z in ((2.6, 16.6), (3.8, 17.4), (5.2, 16.8), (7.4, 17.0), (8.8, 16.4), (10.2, 17.2), (2.2, 19.6), (3.4, 20.6), (9.2, 20.2), (10.4, 21.0), (2.4, 22.8), (10.6, 23.4)): spot('tiers', x, 0, z, q.uniform(-10, 10), 'stand', '', (6.3, 2.2, 34))
pit_spots(2.4, 11.2, 26.8, 32.2, 20, 0, (6.3, 2.2, 34)); zone('pit', 1.1, 11.6, -.2, 5, 24.5, 33.3, 'hall'); zone('tiers', 11.6, HX1, -.2, 5, 24.5, 33.0, 'hall'); zone('tiers', 1.1, HX1, -.2, 5, 13.3, 24.5, 'hall'); zone('merch', HX0, 1.1, -.2, 2.7, 17.5, 22.5, 'hall')
crowd((2.4, 11.4, 29.4, 32.8, 0, True, 0), (2.0, 11.6, 24.0, 29.4, 0, False, .3), (1.8, 11.6, 22.0, 24.0, 0, False, .6), (8.8, 11.6, 17.0, 22.0, 0, False, .85)); Plan.site.update(crowdDoor=[3.4, 0, 14.0], echo='big')
for x, z in ((1.9, 15.6), (4.5, 18.0), (9.2, 18.0), (4.5, 22.7), (9.2, 22.7), (4.5, 27.4), (9.2, 27.4), (4.5, 31.8), (9.2, 31.8)): put(relit('shade_x', 'hall_work', 4200), x, 7.0, z, 0, 1.9, room='hall', col='none')
for x, z in ((5.5, 16.6), (6.8, 23.0), (6.8, 29.6)): light('hall_work', 'point', x, 5.7, z, 'hall_work', 15000, 4200, 17)
light('hall_work_s', 'spot', 6.6, 6.4, 24, 'hall_work', 24000, 4200, 20, (0, -1, .05), angle=150, inner=90, shadow=True)
for z in (18.6, 21.8, 25.0, 28.2, 31.4):                                         # ship's lamps along the edge of the deck
    with at(1.06, DK - .12, z, -90): walllamp('bulkhead', 0, 0, 'hall_house', 1100, 2300, 8, out=.45)
for z in (17.98, 27.34):
    with at(HX1 - .26, 3.4, z, 90): walllamp('bulkhead', 0, 0, 'hall_house', 1300, 2300, 8, out=.4)
with obj('shiplights', col='none'): [(cyl('iron', x, 4.6, 13.42, .10, .05, 16), lathe(m, [(.085, 0), (.09, .11), (.0, .16)], x, 4.4, 13.45, 16), cyl('brass', x, 4.55, 13.45, .1, .03, 16)) for x, m in ((1.2, 'L.neon.0'), (11.2, 'L.neon.3'))]
put('exit', 3.4, 3.3, 13.36, 180, room='hall', col='none'); put('hosereel', HX1 - .01, 1.4, 22.0, 90, room='hall', col='none'); put('extinguisher', HX1 - .3, 0, 18.5, 90, room='hall', col='none')
for x, z, y, ry, p in ((1.3, 36.6, 1.0, 95, 'stand'), (1.25, 37.3, 1.0, 110, 'lean'), (11.4, 36.6, 0, 250, 'stand'), (12.3, 34.6, 0, 260, 'lean'), (11.5, 34.6, 0, 270, 'stand')): spot('wings', x, y, z, ry, p, '', (6.3, 2.4, 35.5))
zone('wings', -.3, 1.6, -.1, 5, 33.3, 39.4, 'hall'); zone('wings', 11.0, HX1, -.1, 5, 33.3, 39.4, 'hall')
cases([('case_cube', 11.45, 33.85, 0, 1), ('case_tall', .2, 34.0, 90, 1), ('case_red', .25, 35.1, 90, 1), ('case_long', .2, 36.4, 90, 2)], 'wings'); things([('rack', 1.3, 33.75, 0, 1.0), ('towels', 1.35, 33.75, 0, 2.03), ('waterpack', 11.45, 33.95, 5, .73)], 0, room='wings')
light('wing_a', 'point', 1.1, 2.4, 36.2, 'running', 90, 6000, 5, room='wings', colour=(.12, .25, 1)); light('wing_b', 'point', 11.9, 3.0, 36.2, 'running', 110, 6000, 5, room='wings', colour=(.12, .25, 1)); put('batten_stage_work', 11.9, 4.6, 36, 90, room='wings', col='none'); light('wing_work', 'point', 11.9, 4.3, 36, 'stage_work', 1700, 4300, 7, room='wings'); put('batten_stage_work', .15, DK - .24, 36, 90, room='wings', col='none'); light('wing_work2', 'point', .3, 2.4, 36, 'stage_work', 900, 4300, 5, room='wings')
# toilets under the deck
St.room = 'wc_public'
with on('wc_public', 'W', 25.55): [stall((i - 1.5) * .95 + .35, .95, 1.5, 'ply', 2.0, 'wc_public', True, i == 3, 6, 60 + i, i == 3) for i in range(4)]
with on('wc_public', 'N', -2.0): urinals(0, 3)
with on('wc_public', 'S', -2.2): basins(0, 2, .75, trough='steel')
with on('wc_public', 'E', 26.2): put('radiator', 0, 0, 0, 0); 
with obj('wcwall', col='none', shadow=False): stick_wall((-.452, 25), (-.452, 28.2), .9, 2.2, 60, 1, seed=71, scr=24, clump=5)
for z in (24.0, 27.0): lamp('bulkhead' if False else 'batten', -1.5, 2.695, z, 'wc', 1300, 3600, 5)
print('hall'); redraw()

# ================================================================ the back passage: this house's stairs
St.room = 'back'
for x in (3.6, 9.4): put(relit('batten_x', 'back', 3800), x, 5.2, 40.7, 0, room='back', col='none'); light('back', 'point', x, 4.8, 40.7, 'back', 1900, 3800, 7, room='back', shadow=x < 5)
for x, z, y, ry, p in ((9.0, 40.6, 0, 180, 'lean'), (7.6, 40.4, 0, 160, 'stand'), (10.6, 40.3, 0, 90, 'stand'), (6.2, 40.5, 0, 200, 'stand'), (11.8, 41.2, 0, 230, 'stand')): spot('stairs', x, y, z, ry, p)
cases([('case_low', 8.6, 41.3, 0, 3), ('case_long', 6.9, 41.3, 0, 1), ('case_cube', 2.6, 41.3, 0, 1)], 'back'); things([('trashbag_0', 10.2, 41.2, 0), ('crate_red', 5.6, 41.45, 0), ('crate_yellow', 5.6, 41.45, 5, .285), ('plastic_broom', 12.45, 41.5, 120)], 0, col='box', room='back')
with obj('backwall_', room='back', col='none', shadow=False): sign('day', 11.55, 1.6, 41.698, (0, 0, -1), .24); sign('stage_l', 10.9, 1.7, 39.602, (0, 0, 1), .3); sign('cater', 4.2, 2.2, 41.698, (0, 0, -1), .3); sign('bite', 9.9, 1.7, 41.698, (0, 0, -1), .36, 2); stick_wall((5.2, 41.698), (12.5, 41.698), .9, 2.2, 50, -1, seed=91, scr=10, clump=6)
# ================================================================ on the deck
view((-1, 4.6, 18), (-2, 3.8, 24), 17); St.room = 'deck'
room_ = Rm(id='deck', name='deck', x0=HX0, x1=1.05, z0=17.5, z1=22.55, y0=DK, y1=6.4); Plan.sees['hall'] = ['deck', 'back', 'wings', 'mess']; zone('resto', HX0, 1.05, DK - .1, 6.6, 17.5, 22.5, 'hall'); zone('corridor', -.4, 1.05, DK - .1, 6.6, 22.5, 41.7, 'hall')
with at(-1.0, DK, 19.9, 0):
    with obj('longtable', room='deck'):
        box('planks', 0, .72, 0, .95, .05, 3.5, .008); [(box('timber', s * .36, 0, z, .09, .72, .09, .004), box('timber', 0, .62, z, .8, .10, .07, .004)) for s in (-1, 1) for z in (-1.5, 1.5)]
    for i in range(5):
        for s in (-1, 1): z = -1.38 + i * .69; put(['chair_cafe', 'chair_cafe2', 'bistro_wood', 'SchoolChair_01', 'chair_cafe3'][(i * 2 + s) % 5], s * .74, 0, z, 90 * s + jit(10), room='deck'); spot('resto', s * .72, 0, z, -90 * s, 'sit')
    q = random.Random(8)
    for i in range(16): put(q.choice(['plate_used', 'plate', 'pint', 'mug', 'beer', 'pet', 'bowls', 'jug_01', 'wine', 'lemon', 'baguettes']), q.uniform(-.34, .34), .77, -1.62 + i * .21, q.uniform(0, 360), col='none', room='deck')
with at(-1.95, DK, 22.55):                                                      # the hatch from the kitchen: food comes out here
    with obj('hatchtop', room='deck'): box('steel', 0, .97, -.16, 2.3, .035, .42, .004)
    things([('chafe_dal', -.75, -.2, 0), ('chafe_veg', -.1, -.2, 0), ('plates', .4, -.18, 0), ('bowls', .68, -.2, 0), ('cutlery', .95, -.2, 0)], 1.005, room='deck'); [spot('resto', x, 0, -.85, jit(6), 'stand', 'breakfast lunch dinner coffee snack hang meeting') for x in (-.95, -.3, .35, .95)]
sign('menu', -.62, DK + 1.62, 22.545, (0, 0, -1), .5); sign('table', -3.35, DK + 1.7, 22.545, (0, 0, -1), .42, 2)
with at(HX0, DK, 19.75, -90):                                                   # coffee against the outer wall
    with obj('coffee', room='deck'): box('timber', 0, 0, -.3, 2.6, .88, .55, .006); box('planks', 0, .88, -.31, 2.7, .045, .62, .008)
    things([('urn', -1.0, -.3, 0), ('espresso', -.3, -.34, 0), ('mugs', .3, -.25, 0), ('mugs', .62, -.25, 90), ('plastic_thermos', .9, -.3, 0), ('bananas', 1.1, -.35, 20)], .925, room='deck'); put('fridge_small', 1.62, 0, -.33, 0, room='deck')
    for i in range(4): spot('bar', -1.0 + i * .66, 0, -1.02, jit(5), 'stand' if i % 2 else 'lean', 'coffee beer water snack', (0, 1.2, 0))
zone('bar', HX0, HX0 + 1.5, DK - .1, 6.4, 18.2, 21.4, 'hall')
for z in (18.5, 20.0, 21.5): put(relit('shade_x', 'resto', 2700), -1.0, 6.05, z, 0, room='deck', col='none'); hang('blk_metal', -1.0, z, 6.05, 8.6); light('table', 'spot', -1.0, 5.3, z, 'resto', 1300, 2700, 5.5, (0, -1, 0), angle=125, inner=55, room='deck', shadow=z == 20)
light('deckfill', 'point', -1.6, 5.5, 20, 'resto', 700, 2700, 6, room='deck')
St.room = 'deck'
for z in (24.6, 28.4, 32.0, 35.6, 39.2):
    with at(-.29, DK + 2.28, z, -90): walllamp('bulkhead', 0, 0, 'corridor', 420, 2700, 4.5, room='deck')
for z, ry, p in ((25.6, 90, 'lean'), (27.0, 90, 'lean'), (30.6, 85, 'stand'), (32.2, 95, 'lean'), (36.4, 100, 'stand'), (37.6, 90, 'lean')): spot('corridor', .62 if z < 32.5 else .22, DK, z, ry, p, '', (6, 1.5, z + 1))
with obj('gallerywall', room='deck', col='none', shadow=False): stick_wall((-.298, 23.9), (-.298, 41.5), DK + .8, DK + 2.2, 120, -1, seed=22, scr=16, clump=12, holes=[(z - 23.9 - .5, z - 23.9 + .5, DK, DK + 2.2) for z in (23.3, 27.6, 29.2, 33.4, 39.3, 41.0)] + [(z - 23.9 - w / 2, z - 23.9 + w / 2, DK + .9, DK + 2.1) for z, w in ((35.4, 2.6), (30.9, 1.2), (26.3, 1.2))]); sign('wifi', -.297, DK + 1.6, 28.2, (1, 0, 0), .22); sign('day', -.297, DK + 1.6, 32.6, (1, 0, 0), .22)
# ---- cabins
view((-.8, DK + 1.65, 33), (-3.2, DK + .9, 37), 16)
with on('kitchen', 'W', 24.05): kitchen_line(2.6, True, False, 5)
with on('kitchen', 'E', 24.7): put('fridge_white', .3, 0, -.34, 0); put('steel_frame_shelves_01', -.0, 0, -.3, 0, (.01, .01, .01)) if False else None
with on('kitchen', 'N', -1.7): put('sink', 0, .86, 0, 0, (1.3, 1, 1)); put('tap', 0, .86, -.08, 0, col='none', kind='tap', args=dict(sound='tap', seconds=6, what='tap')); put('trolley', -1.15, 0, -.32, 0, (.8, 1, .9)); things([('plates', -1.3, -.3, 0, .885), ('bowls', -1.0, -.3, 0, .885)])
lamp('batten', -2.0, DK + 2.445, 24.0, 'kitchen', 2000, 3900, 5, shadow=True)
with on('office', 'W', 26.9): office_set(1.9, 5)
with on('office', 'S', -1.35): put('foldtable', -.0, 0, -.40, 0, (.7, 1, .8)); things([('printer', -.25, -.4, 0), ('chargers', .3, -.35, 0)], .75); put('chair_cafe', -.05, 0, -1.05, 175, col='none'); spot('office', -.05, 0, -1.03, 0, 'sit', 'laptop settle')
spot('office', -1.0, DK, 27.7, 230, 'stand'); lamp('batten', -2.0, DK + 2.445, 26.9, 'office', 1800, 3900, 5, shadow=True)
with on('dressing2', 'W', 30.5): sofa('sofa_02', -.9, -.45, 0, 2, 'dressing2', .95); sofa('GreenChair_01', .75, -.5, 15, 1, 'dressing2', .95)
with on('dressing2', 'N', -2.2): snack_table(0, 1.7, seed=12)
with on('dressing2', 'S', -2.4): mirror_table(0, 1.9, 1, 'dressing2', kind='plain', lum=500, place='dressing2')
things([('gallinera_table', -2.2, 30.4, 5), ('case_small', -1.0, 31.9, 15), ('plastic_monobloc_chair_01', -1.05, 30.0, 100)], DK, room='dressing2'); [spot('dressing2', x, DK, z, r, p) for x, z, r, p in ((-1.1, 30.0, -90, 'sit'), (-1.6, 31.2, 0, 'stand'), (-1.2, 29.4, 180, 'stand'))]
lamp('bulb', -2.0, DK + 2.445, 30.4, 'dressing2', 1300, 2700, 5, shadow=True, drop=.65)
with obj('d2', room='dressing2', col='none', shadow=False): stick_wall((HX0 + .002, 28.6), (HX0 + .002, 32.2), DK + 1.2, DK + 2.3, 26, -1, seed=51, scr=10, clump=4); sign('poster1', -.452, DK + 1.6, 30.0, (-1, 0, 0), .5, -1) if False else None
with on('dressing', 'N', -2.1): mirror_table(0, 2.9, 2)
with on('dressing', 'W', 35.2): sofa('sofa_03', -1.0, -.50, 0, 3, s=.86); sofa('sofa_02', 1.15, -.45, 0, 2, s=.9)
with on('dressing', 'S', -2.45): snack_table(0, 2.0, seed=7); put('fridge_small', 1.0, 0, -.32, 0) if False else None
put('fridge_small', -3.4, DK, 33.55, -90, room='dressing'); put('CoffeeTable_01', -2.25, DK, 35.1, 88, .70, room='dressing')
with at(0, DK, 0): coffee_mess(-2.25, 35.1, size('CoffeeTable_01')[1] * .70, 9)
with on('dressing', 'E', 34.45): hooks(0, 6, 1.75, .16, [('shirt_plain', 1), ('towel_hung', 3), ('shirt_grey', 4)])
for x, z, ry, o in ((-1.45, 33.8, 180, 'snack water beer coffee'), (-2.0, 34.0, 200, 'water beer snack coffee'), (-1.0, 36.6, 60, 'warmup stretch call_home'), (-1.1, 35.2, 90, '')): spot('dressing', x, DK, z, ry, 'stand', o)
for z in (34.3, 36.6): put(relit('pendant_x', 'dressing', 2700), -2.2, DK + 1.55, z, 0, room='dressing', col='none'); light('dressing', 'point', -2.2, DK + 1.48, z, 'dressing', 1300, 2700, 5, shadow=z < 35, room='dressing')
with obj('dresswall', room='dressing', col='none', shadow=False): sign('day2', -.452, DK + 1.6, 33.0 + 1.0 - .1, (-1, 0, 0), .001) if False else None; stick_wall((HX0 + .1, 32.552), (-1.0, 32.552), DK + 1.3, DK + 2.2, 18, 1, seed=41, scr=5, clump=3); sign('poster0', HX0 + .003, DK + 1.75, 33.6 + 1.0, (1, 0, 0), .5, 1); sign('poster5', HX0 + .003, DK + 1.75, 36.5, (1, 0, 0), .5, -1)
with on('shower', 'W', 39.1): shower_set(-.35, 1.0, .95, 'curtain', 'cloth_blk'); shower_set(.7 if False else -.35, .001, .001, 'none') if False else None
with on('shower', 'N', -1.6): put('bench_wood', 0, 0, -.22, 0, (.75, 1, 1)); hooks(0, 5, 1.7, .2, [('towel_hung', 1), ('towel_hung_b', 3)], 'oak')
put('towels', -1.8, DK + .45, 39.9, 90, room='shower', col='none'); put('sink', -1.6, DK + .86, 38.15, 180, (.9, 1, .8), room='shower'); lamp('batten', -2.0, DK + 2.445, 39.1, 'shower', 1200, 3700, 4)
with on('wc_back', 'W', 41.0): put('wc', 0, 0, -.34, 0, col='box'); spot('wc_back', 0, 0, -1.0, 0, 'stand', 'toilet')
with on('wc_back', 'N', -1.5): put('sink', 0, .86, 0, 0, (.75, 1, .7)); put('tap', 0, .86, -.06, 0, (.9, .9, .9), col='none', kind='tap', args=dict(sound='tap', seconds=6, what='tap')); spot('wc_back', 0, 0, -.62, 0, 'stand', 'wash_face')
with obj('wcb', room='wc_back', col='none', shadow=False): stick_wall((HX0 + .1, 40.252), (-.6, 40.252), DK + .9, DK + 2.2, 36, 1, seed=81, scr=16, clump=4)
lamp('bulb', -2.0, DK + 2.445, 40.95, 'wc_back', 700, 2800, 3.5, drop=.65)
finish_site()
V_ = [((3.4, 1.65, 14.2), (6.5, 2.6, 34)), ((11.8, 1.65, 31.5), (1, 2.6, 17)), ((0, 1.65, 9.2), (9, 1.2, 12.6)), ((9.6, 1.65, 30), (6.5, 1.8, 13.3)), ((.6, DK + 1.65, 18.0), (-2.4, DK + .6, 22.4)), ((-3.0, DK + 1.65, 21.4), (5.5, 1.6, 33)), ((.25, DK + 1.65, 40.8), (.3, DK + 1.2, 28)), ((-.9, DK + 1.65, 33.2), (-3.2, DK + .7, 37.6)), ((-.9, DK + 1.65, 28.9), (-3.2, DK + .7, 32)), ((11.8, 1.65, 40.4), (2, 2.4, 41)), ((3, 1.7, -4), (4.5, 4, 8)), ((20, 1.7, 26), (13, 2.6, 38)), ((6.3, 2.65, 37.9), (6.3, 1.8, 16)), ((-.8, 1.65, 23.4), (-3, 1.0, 28)), ((-1.0, DK + 1.65, 25.0), (-3.4, DK + 1, 22.9)), ((11.9, 1.65, 34.0), (11.6, 1.2, 39.5))]
shots('ghent', V_)
looks(('work', 690, *V_[0]), ('work', 690, *V_[1]), ('doors', 1160, *V_[0]), ('doors', 1160, *V_[2]), ('doors', 1160, *V_[3]), ('work', 780, *V_[4]), ('soundcheck', 960, *V_[5]), ('work', 690, *V_[6]), ('doors', 1160, *V_[7]), ('work', 690, *V_[8]), ('work', 690, *V_[9]), ('work', 690, *V_[10]), ('doors', 1200, *V_[11]), ('show', 1290, *V_[12]), ('doors', 1160, *V_[13]), ('work', 690, *V_[14]), ('work', 690, *V_[15]), ('show', 1290, (6.3, 1.65, 18.6), (6.3, 2.2, 34)))
