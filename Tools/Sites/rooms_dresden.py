"""Club Puschkin, Dresden: a garage for delivery vans in a back courtyard. Three gates; you go in through the middle one and walk over the old workshop pit, under glass, lit from below. A red den with chess tables and a plaster poet on every shelf, none of them bareheaded; a black hall with a glass lantern in the roof and red theatre velvet behind the band; bunk beds in the lean-to."""
view((1, 1.65, 26.5), (1, 2.4, 40), 18); X0, X1, Z1_, XC = -5.6, 7.6, 41.7, 1.0; RD, BK, OUT_ = 'stucco_red', 'brick_black', 'brick_north'; HH = 5.4; LS = lambda x: 3.5 - (x - 8.3) * .129
mats(dict(velvet_red=_t('velvet', .6, (.60, .07, .08), (0, .3), double=True), plaster_w=_c((.93, .91, .86), (.15, .35)), floorglass=dict(tint=[.50, .58, .56], smooth=[.96, .96], alpha='glass', opacity=.10)))
with part('chesstable'):
    box('oak', 0, .715, 0, .80, .035, .80, .01); [quad('p_cream' if (i + j) % 2 else 'blk_paint', (-.28 + i * .07, .7512, -.28 + j * .07), (-.21 + i * .07, .7512, -.28 + j * .07), (-.21 + i * .07, .7512, -.21 + j * .07), (-.28 + i * .07, .7512, -.21 + j * .07), (0, 1, 0)) for i in range(8) for j in range(8)]
    cyl('iron', 0, .03, 0, .035, .69, 14); cyl('iron', 0, 0, 0, .24, .03, 24, .008)
def man_(c, x, z, h): lathe(c, [(0, 0), (.013, 0), (.013, .006), (.006, .012), (.005, h * .6), (.009, h * .72), (.008, h * .92), (0, h)], x, .752, z, 9)
with part('chessmen'):
    q = random.Random(8)
    for k in range(17): i, j = q.randrange(8), q.randrange(8); man_('p_cream' if k % 2 else 'blk_paint', -.245 + i * .07, -.245 + j * .07, q.choice([.045, .045, .06, .075, .085]))
    [man_('blk_paint', .32, -.2 + i * .035, .045) for i in range(4)]
with part('bunk'):                                                               # army steel, two storeys, nobody sleeps here
    for x in (-.45, .45):
        for z in (-1.0, 1.0): tube('p_green', [(x, 0, z), (x, 1.72, z)], .019, 10)
    for y in (.42, 1.32):
        [tube('p_green', [(x, y, -1), (x, y, 1)], .016, 8) for x in (-.45, .45)]; [tube('p_green', [(-.45, y, z), (.45, y, z)], .016, 8) for z in (-1, 1)]; box('cotton_grey' if 'cotton_grey' in MATS else 'cloth_white', 0, y, 0, .86, .13, 1.94, .045); box('cloth_white', 0, y + .13, .72, .62, .10, .36, .045); box('fabric_red' if y < 1 else 'fabric_blue', 0, y + .115, -.30, .90, .045, 1.24, .02)
    [tube('p_green', [(-.45, y + .30, s), (.45, y + .30, s)], .014, 8) for y in (.42, 1.32) for s in (-1, 1)]; [tube('p_green', [(-.45, .25 + i * .27, -.62 + .0), (-.45, .25 + i * .27, -.30)], .012, 7) for i in range(5)]; [tube('p_green', [(-.45, .1, z), (-.45, 1.6, z)], .014, 8) for z in (-.62, -.30)]
# what the poets wear; the bust looks to -z, its head is about .36 above its foot
with part('w_phones'): tube('blk_paint', [(.095 * math.cos(a), .40 + .115 * math.sin(a), -.01) for a in np.linspace(0, math.pi, 12)], .009, 8); [cyl('p_red', s * .085, .375, -.01, .038, .032, 18, .008, 'x') for s in (-1, 1)]
with part('w_shades'): [cyl('blk_gloss' if 'blk_gloss' in MATS else 'blk_paint', s * .036, .388, -.112, .027, .008, 18, .002, 'z') for s in (-1, 1)]; box('blk_paint', 0, .388, -.114, .03, .006, .006, 0); [tube('blk_paint', [(s * .062, .392, -.110), (s * .088, .392, -.02)], .003, 5) for s in (-1, 1)]
def wig_(name, c):
    with part(name):
        q = random.Random(4)
        for i in range(46): a, b = q.uniform(0, 6.283), q.uniform(.12, 1.45); ball_(c, .088 * math.cos(a) * math.cos(b), .405 + .105 * math.sin(b), .012 + .098 * math.sin(a) * math.cos(b), .033, .03, .033, 8, 6) if not (math.sin(a) < -.35 and b < .75) else None
        for i in range(18): a = q.uniform(-.2, 3.34); ball_(c, .10 * math.cos(a), q.uniform(.24, .39), .015 + .10 * math.sin(a), .03, .04, .03, 8, 6)
wig_('w_wig_p', 'p_pink'); wig_('w_wig_y', 'p_yellow'); wig_('w_wig_t', 'p_teal')
with part('w_scarf'): tube('fabric_red', [(.085 * math.cos(a), .235 + .012 * math.sin(3 * a), .0 + .085 * math.sin(a)) for a in np.linspace(0, 6.283, 20)], .028, 10); tube('fabric_red', [(.03, .23, -.10), (.045, .14, -.15), (.04, .03, -.155)], .026, 8, .02)
with part('w_hat'): cyl('blk_paint', 0, .445, 0, .155, .008, 28, .003); cyl('blk_paint', 0, .45, 0, .098, .15, 28, .008); cyl('p_red', 0, .456, 0, .100, .028, 28, 0)
with part('console'): box('plaster_w', 0, -.05, -.15, .36, .05, .30, .008); box('plaster_w', 0, -.12, -.12, .26, .07, .23, .01); box('plaster_w', 0, -.19, -.08, .16, .07, .15, .01)
def poet(x, y, z, ry, *wear, s=1.15, room=None, shelf=True):
    r = room or St.room
    with at(x, y, z, ry):
        shelf and put('console', 0, 0, 0, 0, 1, room=r, col='none'); put('marble_bust_01', 0, 0, -.16 if shelf else 0, 0, s, room=r, col='none'); [put('w_' + w, -.018 * s, -.046 * s, (-.16 if shelf else 0) - .005 * s, 14, s * 1.12, room=r, col='none') for w in wear]      # the head sits a little to one side and looks there
# ---- plan
room('foyer', X0, 4.6, 16.35, 25.0, 0, 3.3, dict(W=RD, E=RD, S=RD, N='p_ox'), None, 'boards_dark', 'wood_dark', ('p_ox', 1.1), .35, '', 'small', ev=.15)
room('wc_public', 4.85, X1, 16.35, 21.9, 0, 2.8, dict(W='tile_white', E='tile_white', S='tile_white', N='p_ox'), 'tile_floor', 'ceil_white', None, None, .5, 'wc_public', 'small', .3, 'p_ox')
room('shop', 4.85, X1, 22.1, 25.0, 0, 2.8, dict(W=RD, E='p_ox', S=RD, N=RD), 'planks', 'boards_dark', None, None, .35, '', 'small', ev=.1)
room('hall', X0, X1, 25.3, Z1_, 0, HH, dict(W=BK, E=BK, S=BK, N='blk_plaster'), 'conc_polish', None, None, ('p_ox', 1.4), .2, '', 'hall', ev=.05, top=True)
room('corridor', 8.3, 12.9, 30.35, 32.45, 0, 3.55, 'p_cream', 'conc_polish', None, None, ('p_green', 1.25), .5, 'corridor', 'corridor', ev=.15)
room('corridor', 8.3, 9.7, 32.65, 41.65, 0, 3.55, 'p_cream', None, None, None, ('p_green', 1.25), .5, 'corridor', 'corridor', ev=.15, name='corridor_b')
room('office', 13.1, 15.65, 30.35, 32.45, 0, 3.0, 'p_cream', 'lino_warm', None, None, None, .55, 'office', 'small', .3, ev=.1)
room('dressing', 9.9, 15.65, 32.65, 37.4, 0, 3.4, dict(W='p_ox', E='p_cream', S='p_cream', N='p_cream'), 'planks', None, 'wood_dark', None, .45, 'dressing', 'small', .4, ev=.15)
room('dressing2', 9.9, 13.2, 37.6, 41.65, 0, 3.4, dict(W='p_teal', E='p_teal', S='p_cream', N='p_teal'), 'planks', None, 'wood_dark', None, .4, 'dressing2', 'small', .3, ev=.15)
room('shower', 13.4, 15.65, 37.6, 39.6, 0, 2.95, 'tile_white', 'tile_floor', None, None, None, .6, 'shower', 'small', .8)
room('wc_back', 13.4, 15.65, 39.8, 41.65, 0, 2.95, 'tile_green', 'tile_floor', None, None, None, .5, 'wc_back', 'small', .8)
outer(OUT_, 'z', 16, -6, 8, -.15, 6.4, -1, 'front'); outer(OUT_, 'x', -6, 16, 42, -.15, 6.4, -1, 'side'); outer(OUT_, 'x', 8, 16, 30, -.15, 6.4, 1, 'side'); outer(OUT_, 'x', 8, 30, 42, 3.8, 6.4, 1, 'side'); outer(OUT_, 'z', 42, -6, 8, -.15, 6.4, 1, 'side')
outer('stucco', 'z', 30, 8, 16, -.15, 4.0, -1, 'annex'); outer('stucco', 'x', 16, 30, 42, -.15, 4.0, 1, 'annex'); outer('stucco', 'z', 42, 8, 16, -.15, 4.0, 1, 'annex')
def tag(item, side=1, w_=.28): return lambda s, w, h: sign(item, s * w / 2, 1.6, .023 * side, (0, 0, side), w_)
door('public', 'z', 16.175, 1.0, 2.0, 2.45, 0, 'p_ox', double=True, into=-1, style='port', maker=pleaf, back='p_ox', en='Puschkin', fr='Pouchkine', trim='iron', room='outside')
door('hall', 'z', 25.15, 1.9, 1.9, 2.35, 0, 'blk_paint', double=True, into=1, style='port', en='Hall', fr='La salle', trim='wood_dark', start=1, room='foyer')
door('wc', 'x', 4.725, 20.7, .95, 2.05, 0, 'p_ox', into=1, hinge=0, en='Toilets', fr='Toilettes', trim='wood_dark', room='foyer', maker=pleaf, extra=lambda s, w, h: sign('wc', s * w / 2, 1.62, -.02, (0, 0, -1), .4))
hole('x', 4.725, 23.55, 2.2, 0, 2.4, 'hole', 'wood_dark', step='planks')
door('load', 'x', -5.8, 36.0, 1.9, 2.6, 0, 'p_green', double=True, into=1, maker=pleaf, back='iron', en='Load-in', fr='Chargement', trim='iron', room='outside')
door('backstage', 'z', 30.175, 12.0, 1.0, 2.1, 0, 'p_green', into=1, hinge=1, maker=pleaf, back='p_cream', en='Artists', fr='Artistes', trim='wood_dark', room='outside', extra=lambda s, w, h: sign('private', s * w / 2, 1.6, -.02, (0, 0, -1), .3))
door('stage', 'x', 7.95, 40.4, 1.5, 2.2, .8, 'dark_grey', double=True, into=-1, style='fire', back='p_red', en='Stage', fr='Scène', trim='dark_grey', room='corridor_b', start=1)
door('office', 'x', 13.0, 31.5, .84, 2.02, 0, 'p_white', into=1, hinge=1, room='corridor', trim='wood_dark', en='Production', fr='Production', start=1, extra=lambda s, w, h: sign('office', s * w / 2, 1.6, -.023, (0, 0, -1), .27))
door('dressing', 'z', 32.55, 11.0, .9, 2.05, 0, 'p_red', into=1, hinge=0, lock='dressing', room='corridor', trim='wood_dark', extra=lambda s, w, h: (sign('dress1', s * w / 2, 1.6, -.023, (0, 0, -1), .28), stick_wall((0, -.0235), (s * w, -.0235), .3, 1.4, 16, -s, seed=71, clump=3)))
hole('z', 32.55, 9.0, 1.2, 0, 2.3, 'hole', 'wood_dark', step='conc_polish'); hole('z', 37.5, 11.5, 1.5, 0, 2.2, 'hole', 'wood_dark', step='planks')
door('shower', 'z', 37.5, 14.55, .82, 2.02, 0, 'p_white', into=1, hinge=1, lock='shower', room='dressing', trim='wood_dark', extra=lambda s, w, h: sign('shower', s * w / 2, 1.6, -.023, (0, 0, -1), .26))
door('wc_back', 'x', 13.3, 40.8, .8, 2.02, 0, 'p_white', into=1, hinge=1, lock='wc_back', room='dressing2', trim='wood_dark', extra=lambda s, w, h: paper('p_both', s * w / 2, 1.6, -.023, (0, 0, -1), .15, 0))
window('z', 16.175, -3.5, 2.6, .35, 2.75, 'p_ox', 5, 4, 'glass_dirty', .7, sill='lintel', reveal=RD); window('z', 16.175, 6.2, 1.5, 1.75, 2.45, 'p_ox', 3, 1, 'glass_frost', .5, sill='lintel', reveal='tile_white')
for x in (-3.5, 1.0, 5.5): window('z', 16.175, x, 1.5, 4.15, 5.25, 'p_white', 3, 2, 'glass_dirty', .35, sill='lintel', fake=True)
window('z', 30.175, 14.4, 1.2, 1.1, 2.1, 'p_white', 2, 2, 'glass', .8, sill='lintel', reveal='p_cream'); window('z', 30.175, 9.5, 1.2, 1.1, 2.1, 'p_white', 2, 2, 'glass', .7, sill='lintel', reveal='p_cream')
window('x', 15.825, 38.6, 1.1, 1.35, 2.15, 'p_white', 2, 1, 'glass_frost', .8, sill='lintel', reveal='tile_white'); window('z', 41.825, 11.0, 1.4, 1.1, 2.2, 'p_white', 2, 2, 'glass', .6, sill='lintel', reveal='p_teal')
raise_walls(); trims(); windows(); print('walls'); redraw()
# ================================================================ lean-to ceilings, the pit, the lantern
for id_ in ('corridor', 'corridor_b', 'office', 'dressing', 'dressing2', 'shower', 'wc_back'):
    r = R_(id_)
    with obj('leanto', room=id_, col='none'): quad('boards_white', (r.x0, LS(r.x0), r.z0), (r.x1, LS(r.x1), r.z0), (r.x1, LS(r.x1), r.z1), (r.x0, LS(r.x0), r.z1), (-.128, -.99, 0)); [beam('timber', (r.x0, LS(r.x0) - .05, z), (r.x1, LS(r.x1) - .05, z), .09, .12) for z in np.arange(r.z0 + .45, r.z1, 1.0)] if id_ not in ('shower', 'wc_back') else None
PT = (.42, 1.58, 18.4, 23.2); PD = -1.35; Plan.deep = -1.6
with obj('barfloor', room='foyer', layer='Ground'):
    plate('planks', [(X0, 16.35), (4.6, 16.35), (4.6, 25.0), (X0, 25.0)], 0, True, [[(PT[0], PT[2]), (PT[1], PT[2]), (PT[1], PT[3]), (PT[0], PT[3])]])
with obj('pit', room='foyer', col='none'):
    for a, b, n in (((PT[0], PT[2]), (PT[0], PT[3]), (1, 0, 0)), ((PT[1], PT[2]), (PT[1], PT[3]), (-1, 0, 0)), ((PT[0], PT[2]), (PT[1], PT[2]), (0, 0, 1)), ((PT[0], PT[3]), (PT[1], PT[3]), (0, 0, -1))): quad('tile_white', (a[0], PD, a[1]), (b[0], PD, b[1]), (b[0], 0, b[1]), (a[0], 0, a[1]), n)
    plate('conc_worn' if 'conc_worn' in MATS else 'conc_floor', [(PT[0], PT[2]), (PT[1], PT[2]), (PT[1], PT[3]), (PT[0], PT[3])], PD); [box('L.hallbar.2000', x, -.22, 20.8, .03, .03, 4.3, .004) for x in (PT[0] + .03, PT[1] - .03)]
    for i in range(6): box('iron', 1.0, -.075, PT[2] + .02 + i * (PT[3] - PT[2] - .04) / 5, 1.16, .05, .045, .003)
    [box('brass', x, -.004, 20.8, .05, .009, PT[3] - PT[2] + .1, .001) for x in PT[:2]]; [box('brass', 1.0, -.004, z, 1.2, .009, .05, .001) for z in PT[2:]]
with obj('pitglass', room='foyer', layer='Ground', shadow=False): box('floorglass', 1.0, -.024, 20.8, 1.15, .024, 4.78, 0)
with at(0, PD, 0): things([('old_tyre', .78, 19.0, 20), ('old_tyre', .80, 19.1, 70, .2), ('metal_tool_chest', 1.25, 20.1, -90), ('keg', .72, 22.7, 0), ('coil_big', 1.2, 22.3, 0)], 0, room='foyer'); poet(1.0, 0, 21.2, 8, 'shades', 'scarf', s=1.5, room='foyer', shelf=False); poet(.85, .0, 19.75, -14, 'hat', s=1.2, room='foyer', shelf=False)
light('pit', 'point', 1.0, -.45, 19.6, 'hallbar', 700, 2100, 4.5, room='foyer'); light('pit', 'point', 1.0, -.45, 22.0, 'hallbar', 700, 2100, 4.5, room='foyer')
LX, LZ, LT = (-1.0, 3.0), (27.4, 34.6), 6.75; St.room = 'hall'
with obj('hallceil', room='hall', layer='Ground', col='none'): plate('conc', [(X0, 25.3), (X1, 25.3), (X1, Z1_), (X0, Z1_)], HH, False, [[(LX[0], LZ[0]), (LX[1], LZ[0]), (LX[1], LZ[1]), (LX[0], LZ[1])]])
with obj('lantern', room='hall', col='none'):
    for x, s in ((LX[0], 1), (LX[1], -1)):
        quad('boards_white', (x, HH, LZ[0]), (x, HH, LZ[1]), (x, 5.95, LZ[1]), (x, 5.95, LZ[0]), (s, 0, 0)); quad('boards_white', (x, 6.62, LZ[0]), (x, 6.62, LZ[1]), (x, LT, LZ[1]), (x, LT, LZ[0]), (s, 0, 0)); quad('L.sky.45', (x, 5.95, LZ[0]), (x, 5.95, LZ[1]), (x, 6.62, LZ[1]), (x, 6.62, LZ[0]), (s, 0, 0))
        for z in np.linspace(*LZ, 11): box('p_ox', x + s * .02, 5.95, z, .05, .67, .05, .003)
        [box('p_ox', x + s * .025, y, 31.0, .06, .05, 7.2, .004) for y in (5.93, 6.60)]; Plan.panes.append(dict(p=[x + s * .1, 6.28, 31.0], d=[s, 0, 0], size=[7.2, .67], share=.45, room='hall', area=4.8))
    [quad('boards_white', (LX[0], HH, z), (LX[1], HH, z), (LX[1], LT, z), (LX[0], LT, z), (0, 0, s)) for z, s in ((LZ[0], 1), (LZ[1], -1))]; plate('boards_white', [(LX[0], LZ[0]), (LX[1], LZ[0]), (LX[1], LZ[1]), (LX[0], LZ[1])], LT, False)
with obj('traeger', room='hall', col='none'):
    for z in np.arange(26.6, 41.6, 2.4): ibeam('p_ox', X0, z, X1, z, HH - .005, .34, .17)
flat_roof((-6, 8, 16, 42), 6.0, OUT_, 'slate', .4, .35); flat_roof((8, 16, 30, 42), 3.8, 'stucco', 'slate', .2, .25); St.room = 'outside'
with obj('lanternout', room='outside', col='none'):
    for x, s in ((LX[0] - .16, -1), (LX[1] + .16, 1)): box('zinc', x, 5.9, 31.0, .1, .2, 7.5, .004); quad('glass_dirty', (x, 6.08, LZ[0]), (x, 6.08, LZ[1]), (x, 6.72, LZ[1]), (x, 6.72, LZ[0]), (s, 0, 0)); [box('p_ox', x, 6.05, z, .06, .7, .06, .003) for z in np.linspace(*LZ, 11)]
    [box('zinc', 1.0, 5.9, z, 4.4, .95, .1, .004) for z in (LZ[0] - .12, LZ[1] + .12)]; box('slate', 1.0, 6.78, 31.0, 4.9, .10, 8.0, .02)
# ================================================================ the front: three gates
with obj('front_dress', room='outside', col='none'):
    for x in (-5.75, -1.25, 3.25, 7.75): box(OUT_, x, -.12, 15.93, .5, 6.5, .16, .004); box('lintel', x, 3.15, 15.92, .58, .16, .20, .006)
    box('lintel', 1.0, 3.34, 15.95, 13.9, .14, .12, .006); box('lintel', 1.0, 6.36, 15.98, 14.2, .12, .5, .01); box('stone_base', 1.0, -.12, 15.95, 13.9, .42, .10, .008)
    for x in (-3.5, 1.0, 5.5): box('iron', x, 2.80, 15.93, 3.6, .24, .10, .006); [rivet('iron', x + k * .4, 2.92, 15.875, (0, 0, -1)) for k in range(-4, 5)] if False else None
    [box('corten_dark', x + s * 1.55, 0, 15.9, .22, .55, .22, .05) for x in (-3.5, 1.0, 5.5) for s in (-1, 1)]                      # stones that kept the wheels off the walls
    for i in range(6): box('p_ox', 4.42 + i * .43, .25, 15.965, .41, 1.42, .05, .004)                                              # the third gate has not been opened for a while
    box('iron', 5.5, 1.0, 15.93, 2.6, .07, .03, .003); [tube('zinc', [(x, 6.0, 15.88), (x, .1, 15.88)], .05, 12) for x in (-5.35, 7.35)]
    box('p_ox', 1.0, 2.96, 15.3, 3.4, .08, 1.4, .006); [tube('iron', [(1 + s * 1.5, 3.0, 14.65), (1 + s * 1.5, 3.9, 15.96)], .012, 8) for s in (-1, 1)]
with obj('name', room='sign', col='none'):
    with at(1.0, 3.62, 15.90): pass
    with at(1.0, 3.08, 14.62): letters('Puschkin', 'abril', .78, 'L.sign.2700', .09, 'p_red')
with obj('frontsigns', room='outside', col='none', shadow=False): sign('drive', 5.5, 2.15 - .55, 15.90, (0, 0, -1), .62, -1); [sign('bay%d' % (i + 1), x, 3.72, 15.93, (0, 0, -1), .001) for i, x in ((0, -3.5),)]; [sign('poster%d' % i, x, 1.25, 15.93, (0, 0, -1), .5, r) for i, x, r in ((0, -1.45, 1), (3, 3.1, -2))]
poet(1.0, 3.95 - .42, 15.96 - .0, 0, 'wig_p', 'shades', s=1.6, room='outside') if False else poet(-1.25, 3.6, 15.86, 0, 'wig_p', s=1.7, room='outside'); poet(3.25, 3.6, 15.86, 0, 'hat', 'scarf', s=1.7, room='outside')
light('letters', 'point', 1.0, 3.6, 13.8, 'sign', 1700, 2700, 7, room='sign'); light('canopy', 'spot', 1.0, 2.93, 15.2, 'court', 2200, 2700, 7, (0, -1, 0), angle=130, inner=50, room='court'); put(relit('bulkhead_x', 'court', 2700), 1.0, 2.955, 15.2, 0, 1, room='court', col='none', rx=-90)
with at(12.0, 2.7, 30.0): walllamp('bulkhead', 0, 0, 'court', 1500, 2700, 7, out=.5)
with at(-6.0, 3.1, 36.0, 90): walllamp('bulkhead', 0, 0, 'court', 3200, 3400, 9, out=.6)
print('outside'); redraw()
# ================================================================ the red den
view((3.9, 1.65, 17.2), (-4, 1.2, 24), 16); St.room = 'foyer'
with obj('balken', col='none'): [box('wood_dark', -.5, 3.02, z, 10.2, .27, .18, .012) for z in (17.6, 19.6, 21.6, 23.6)]
with on('foyer', 'N', -2.75): bar_set(5.1, 'p_ox', 'oak', panel='boards', back='shelves', backmat='wood_dark', pend='shade', pendy=1.85, drop=.8, taps=3, workers=2, n=8, k=2400, seed=33, foot='brass', lum=800, fridge=False)
sign('drinks', .42, 1.8, 24.994, (0, 0, -1), .52); zone('hallbar', X0, .4, -.1, 3.2, 21.6, 23.6, 'small'); zone('hallbar', -4.3, .4, -.1, 3.2, 23.6, 25.0, 'small')
things([('stockpot', -5.2, 24.75, 0), ('bowls', -4.85, 24.8, 0)], .95, room='foyer'); [spot('kitchen', x, 0, 24.35, 180, 'work', o) for x, o in ((-5.15, 'cook'), (-4.6, ''))]; zone('kitchen', X0, -4.3, -.1, 3.2, 23.6, 25.0, 'small')
CH = ['painted_wooden_chair_01', 'chair_cafe', 'painted_wooden_chair_01', 'chair_cafe2', 'SchoolChair_01', 'chair_cafe', 'dining_chair_02']; k = 0
for t, (x, z) in enumerate(((-3.3, 18.0), (-3.3, 20.7), (-1.1, 18.0), (-1.1, 20.7))):
    put('chesstable', x, 0, z, 0, room='foyer'); put('chessmen', x, 0, z, t * 90, room='foyer', col='none')
    for dx, dz, ry in ((0, -.74, 0), (0, .74, 180), (-.74, 0, 90), (.74, 0, 270)): put(CH[k % 7], x + dx, 0, z + dz, ry + 180 + jit(9), room='foyer', col='none'); spot('resto', x + dx, 0, z + dz, ry, 'sit'); k += 1
    lamp('shade', x, 3.02, z, 'resto', 620, 2300, 4.2, drop=1.05, shadow=t == 3, s=.85); put(['pint', 'mug', 'beer', 'pint'][t], x + .33, .752, z + .3, 40 * t, room='foyer', col='none'); put('mug', x - .34, .752, z - .1, 70 * t, room='foyer', col='none')
zone('resto', -4.4, .2, -.1, 3.2, 16.6, 21.6, 'small')
with on('foyer', 'W', 19.35):                                                    # tea with jam, all day
    with obj('teeshelf'): box('wood_dark', 0, .82, -.19, 2.2, .05, .38, .008); [box('wood_dark', x, 0, -.17, .05, .82, .32, .004) for x in (-1.0, 0, 1.0)]
    things([('urn', -.55, -.19, 0), ('mugs', -.05, -.19, 0), ('mugs', .25, -.19, 90), ('jug_01', .62, -.19, 30), ('bananas', .92, -.19, 20)], .87); [spot('bar', x, 0, -.72, 0, 'stand' if i % 2 else 'lean', 'coffee beer water snack', (x, 1.2, 0)) for i, x in enumerate((-.85, -.3, .3, .85))]
zone('bar', X0, -4.4, -.1, 3.2, 18.2, 20.5, 'small')
with on('foyer', 'E', 18.2): box_set('box', 1.5, z=-.95)
sign('box', 4.595, 2.5, 18.2, (-1, 0, 0), .62); zone('box', 2.9, 4.6, -.1, 2.9, 17.3, 19.4, 'small')
for (x, z, ry), w in (((X0, 17.2, -90), ('phones',)), ((X0, 21.8, -90), ('wig_y', 'shades')), ((4.6, 22.0, 90), ('scarf', 'phones')), ((4.6, 16.95, 90), ('hat',))): poet(x, 1.75, z, ry, *w)
with obj('denwalls', col='none', shadow=False):
    sign('verse', -1.6, 2.62, 16.355, (0, 0, 1), .001); sign('wig', X0 + .004, 1.38, 21.8, (1, 0, 0), .24, 2); sign('poet', X0 + .004, 1.38, 17.2, (1, 0, 0), .22, -2); sign('chess', X0 + .004, 1.75, 20.75, (1, 0, 0), .26, 1); sign('pit', 2.3, 1.7, 16.356, (0, 0, 1), .26, -1); sign('hall', 1.9, 2.66, 24.994, (0, 0, -1), .55); sign('ears', 3.5, 2.2, 24.994, (0, 0, -1), .5); sign('evac', 3.5, 1.6, 24.994, (0, 0, -1), .36); [sign('poster%d' % i, -1.35 - k * .56, 1.75, 16.356, (0, 0, 1), .5, r) for k, (i, r) in enumerate(((1, 1), (4, -1)))]; sign('menu', X0 + .004, 1.75, 22.75, (1, 0, 0), .42)
for x, z, r in ((2.6, 21.4, 0),): put('barrel_table', x, 0, z, 0, room='foyer')
put('exit', 1.0, 2.6, 16.4, 180, room='foyer', col='none'); put('extinguisher', 2.35, 0, 16.6, 180, room='foyer', col='none'); light('foyer', 'point', 1.0, 2.6, 17.4, 'foyer', 800, 2500, 5); light('foyer', 'point', 2.8, 2.6, 22.8, 'foyer', 700, 2500, 5, shadow=True); [put(relit('globe_x', 'foyer', 2500), x, 3.0, z, 0, .8, room='foyer', col='none') for x, z in ((1.0, 17.4), (2.8, 22.8))]; guards(1.0, 16.0, -1, 2.6)
St.room = 'shop'
with on('shop', 'E', 23.55): merch_set(2.5, tables=1, lampy=2.4)
St.room = 'wc_public'
with on('wc_public', 'E', 18.0): [stall((i - 1) * .96, .96, 1.45, 'p_ox', 2.0, 'wc_public', True, False, 9, 400 + i, i == 2) for i in range(3)]
with on('wc_public', 'N', 6.9): urinals(0, 1, .7, div=False)
with on('wc_public', 'W', 19.0): basins(0, 2, .66)
for z in (17.8, 20.6): lamp('batten', 5.8, 2.795, z, 'wc', 1100, 3300, 5)
print('den'); redraw()
# ================================================================ the hall
view((1, 1.65, 26.5), (1, 2.6, 40), 18); St.room = 'hall'
stage_set(XC, 35.4, 8.4, 5.6, .8, 0, 3.35, HH, drape='velvet_red', mon=1, pa=4.85, rear=41.35, stick=26, truss=8.8, bright=1.35)
with at(XC - .6, 0, 28.2): foh_set(3.4, 1.9, .25, 'velvet')
zone('foh', -1.6, 1.9, -.1, 3.4, 26.9, 29.5, 'hall')
with obj('wingdeck', room='wings', layer='Ground'):
    plate('blk_ply', [(5.2, 35.4), (X1, 35.4), (X1, Z1_), (5.2, Z1_)], .8); quad('blk_ply', (5.2, 0, 35.42), (X1, 0, 35.42), (X1, .8, 35.42), (5.2, .8, 35.42), (0, 0, -1)); plate('blk_ply', [(X1, 39.6), (8.3, 39.6), (8.3, 41.2), (X1, 41.2)], .8)
    with at(-4.4, 0, 37.0): ramp(2.38, .8, 2.3, 'blk_ply')
    plate('blk_ply', [(X0, 39.3), (-3.2, 39.3), (-3.2, Z1_), (X0, Z1_)], .8)
with obj('wingcurtain', room='wings', col='none'):
    curtain('velvet_red', (X0 + .05, 35.35), (-4.35, 35.35), .02, 4.6, .19, .05, 3, 7); curtain('velvet_red', (5.3, 35.45), (X1 - .05, 35.45), .82, 4.6, .19, .05, 5, 7); [tube('blk_metal', [(a, 4.63, z), (b, 4.63, z)], .022, 10) for a, b, z in ((X0, -3.2, 35.35), (5.2, X1, 35.45))]
with obj('wingblack', room='wings', col='box'): box('void', 6.4, .8, 35.47, 2.3, 2.3, .03, 0)
for i in range(8): put('barrier', XC - 3.5 + i, 0, 34.2, 0, room='hall')
for i, z in enumerate((27.8, 30.2, 32.6)):                                       # the bays still have their numbers
    sign('bay%d' % (i + 1), X0 + .006, 2.9, z, (1, 0, 0), 1.05); sign('bay%d' % (6 - i), X1 - .006, 2.9, z, (-1, 0, 0), 1.05)
for z, w in ((29.0, ('phones', 'shades')), (31.4, ('wig_t',)), (33.8, ('hat', 'shades'))): poet(X0, 2.2, z, -90, *w, s=1.35)
for z, w in ((29.0, ('wig_y',)), (31.4, ('phones', 'scarf')), (33.8, ('wig_p', 'shades'))): poet(X1, 2.2, z, 90, *w, s=1.35)
with obj('verse', col='none', shadow=False): sign('verse', 1.0 - 4.0, 3.55, 25.306, (0, 0, 1), 3.6); sign('way', X1 - .006, 2.35, 26.4, (-1, 0, 0), .5); sign('ears', 4.0, 1.9, 25.306, (0, 0, 1), .5); [sign('poster%d' % i, x, 1.8, 25.306, (0, 0, 1), .5, r) for i, x, r in ((2, 4.9, 1), (5, 5.5, -1), (0, 6.1, 1), (1, -1.3, 0))]
for z in (28.2, 31.0): put('bench_wood', X0 + .25, 0, z, 90, (1.3, 1, 1), room='hall')
for z in (28.4, 31.2): put('barrel_table', X1 - .5, 0, z, 0, room='hall')
put('Chandelier_03', 1.0, 4.35, 31.0, 0, 1.55, room='hall', col='none'); hang('brass', 1.0, 31.0, 5.9, LT); light('chandelier', 'point', 1.0, 4.75, 31.0, 'hall_house', 2600, 2400, 10, shadow=True); [put(relit('bulb_x', 'hall_house', 2300), 1.0 + .46 * math.cos(a), 5.25, 31.0 + .46 * math.sin(a), 0, .6, room='hall', col='none') for a in np.linspace(0, 6.283, 7)[:-1]]
for x in (-4.4, 6.4):
    for z in (28.0, 32.4): put(relit('shade_x', 'hall_house', 2300), x, 4.2, z, 0, 1.0, room='hall', col='none'); hang('blk_metal', x, z, 4.9, HH); light('house', 'point', x, 4.1, z, 'hall_house', 520, 2300, 6)
for x, z in ((-3.4, 29.0), (5.4, 29.0), (-3.4, 33.0), (5.4, 33.0)): put(relit('batten_x', 'hall_work', 4100), x, HH - .35, z, 90, room='hall', col='none'); light('hall_work', 'point', x, 4.7, z, 'hall_work', 5200, 4100, 11)
light('hall_work_s', 'spot', 1.0, 5.2, 30.5, 'hall_work', 12000, 4100, 14, (0, -1, .04), angle=150, inner=90, shadow=True)
stains([(-5, 7, 26, 35)], 50, 21, .002, (.15, .8)); mess([(-5, 7, 26.4, 34)], 18); mess([(-5, 7, 27, 34)], 6, 5, what=('beer', 'beer2'))
lk = (XC, 2.2, 37.6); q = random.Random(9)
for x, z in ((-3.6, 27.4), (-2.9, 29.6), (3.0, 27.2), (4.0, 28.6), (5.6, 27.0), (2.8, 29.4), (5.2, 30.2), (-4.0, 26.3), (6.4, 26.2), (4.4, 26.2)): spot('tiers', x, 0, z, q.uniform(-10, 10), 'stand', '', lk)
for z in (28.2, 31.0): [spot('tiers', X0 + .3, 0, z + d, 90, 'sit', '', lk) for d in (-.42, .42)]
for z in (28.4, 31.2): spot('tiers', X1 - 1.05, 0, z, -20, 'lean', '', lk)
pit_spots(-3.4, 5.4, 30.6, 33.1, 20, 0, lk); zone('pit', X0, X1, -.2, 5, 30.3, 35.4, 'hall'); zone('tiers', X0, X1, -.2, 5, 25.3, 30.3, 'hall')
zone('tiers', X0, -4.6, -.2, 5, 30.3, 32.2, 'hall'); zone('tiers', 6.2, X1, -.2, 5, 30.3, 32.2, 'hall')
crowd((-3.0, 5.0, 31.6, 33.9, 0, True, 0), (-3.8, 5.8, 29.8, 31.6, 0, False, .3), (2.4, 5.6, 26.4, 29.8, 0, False, .6), (-4.4, -2.6, 26.4, 29.8, 0, False, .7)); Plan.site.update(crowdDoor=[1.9, 0, 26.0], echo='hall')
for x, z, ry, p in ((6.9, 36.3, 265, 'lean'), (6.1, 40.7, 240, 'stand'), (7.1, 39.0, 260, 'stand'), (-4.2, 40.3, 95, 'stand'), (-4.9, 41.2, 105, 'lean')): spot('wings', x, .8, z, ry, p, '', (XC, 2.2, 38))
zone('wings', 5.2, X1, .5, 5, 35.4, Z1_, 'hall'); zone('wings', X0, -3.2, .5, 5, 39.2, Z1_, 'hall')
with at(0, .8, 0): cases([('case_long', -5.15, 40.3, 90, 2), ('case_cube', 7.2, 41.3, 0, 1)], 'wings'); things([('towels', 7.2, 41.3, 0, .62), ('waterpack', -5.15, 40.3, 5, .86)], 0, room='wings')
for x, z in ((6.4, 38.6), (-4.4, 38.6)): light('wing', 'point', x, 2.9, z, 'running', 100, 6000, 5, room='wings', colour=(.12, .25, 1)); light('wing_work', 'point', x, 4.4, z, 'stage_work', 1700, 4300, 7, room='wings'); put('batten_stage_work', x, HH - .36, z, 90, room='wings', col='none')
for x, z, ry, p in ((-7.0, 34.4, 80, 'lean'), (-7.4, 37.6, 120, 'stand'), (-7.9, 36.5, 90, 'stand'), (-3.75, 36.4, 270, 'stand'), (-5.25, 36.75, 60, 'lean')): spot('stairs', x, 0, z, ry, p)
zone('stairs', -9.5, -3.2, -.2, 3.2, 33.6, 39.2, 'court'); put('extinguisher', X0 + .2, 0, 34.7, -90, room='hall', col='none'); put('exit', 1.9, 2.58, 25.36, 180, room='hall', col='none'); put('hosereel', X1 - .01, 1.3, 27.4, 90, room='hall', col='none')
print('hall'); redraw()
# ================================================================ the lean-to
St.room = 'corridor'; view((12.4, 1.65, 31.9), (8.6, 1.5, 31), 16)
with obj('corfloor', room='corridor_b', layer='Ground'):
    plate('conc_polish', [(8.3, 32.65), (9.7, 32.65), (9.7, 38.05), (8.3, 38.05)], 0); plate('blk_ply', [(8.3, 39.02), (9.7, 39.02), (9.7, 41.65), (8.3, 41.65)], .8)
with at(9.0, 0, 38.0): stair(1.38, 4, .2, .26, 'blk_ply', nose='tape_yellow', rails=(1,), rail='p_ox')
for x, z, r, n in ((10.6, 31.4, 'corridor', 1), (9.0, 35.2, 'corridor_b', 0), (9.0, 39.6, 'corridor_b', 0)): put(relit('bulb_x', 'corridor', 2700), x, LS(x) - .1, z, 0, 1.2, room=r, col='none'); light('corridor', 'point', x, LS(x) - .5, z, 'corridor', 800, 2700, 5, shadow=bool(n), room=r)
with obj('corsigns', col='none', shadow=False):
    sign('stage_l', 8.304, 1.8, 31.7, (1, 0, 0), .3); sign('day', 10.1, 1.65, 32.444, (0, 0, -1), .22); sign('wifi', 12.3, 1.65, 32.444, (0, 0, -1), .22); [sign('poster%d' % i, 9.694, 1.65, z, (-1, 0, 0), .5, r) for i, z, r in ((3, 34.0, 1), (0, 34.7, -1), (4, 36.4, 1))]; stick_wall((8.302, 33.4), (8.302, 37.6), .9, 2.3, 44, -1, seed=91, scr=9, clump=5)
poet(8.3, 1.7, 36.9, -90, 'phones', room='corridor_b'); poet(8.9, 1.75, 41.65, 180, 'wig_t', 'shades', room='corridor_b') if False else None
put('bench_wood', 10.35, 0, 30.6, 180, room='corridor')
for x, z, ry, p in ((9.95, 30.62, 0, 'sit'), (10.75, 30.62, 0, 'sit'), (8.6, 31.0, 80, 'lean'), (9.5, 33.4, 270, 'lean'), (8.55, 35.6, 90, 'lean'), (12.5, 32.15, 200, 'stand')): spot('corridor', x, 0, z, ry, p)
St.room = 'office'
with on('office', 'E', 31.4): office_set(1.7, 6)
sign('envelope', 14.0, 1.6, 32.444, (0, 0, -1), .34, 1); put('drawer_cabinet', 15.2, 0, 32.2, 0, room='office') if False else None
spot('office', 13.55, 0, 32.0, 120, 'stand'); spot('office', 13.6, 0, 30.75, 80, 'stand'); lamp('shade', 14.4, LS(14.4) - .02, 31.4, 'office', 1100, 3000, 4.5, drop=.35, shadow=True, s=.9)
St.room = 'dressing'; view((10.3, 1.65, 33), (15, .9, 36.5), 16)
for z in (33.75, 36.0): put('bunk', 15.13, 0, z, 0, room='dressing')
sign('bunk', 15.644, 2.12, 34.88, (-1, 0, 0), .3, 1)
with on('dressing', 'S', 13.05): sofa('sofa_03', 0, -.5, 0, 3, s=.84)
with on('dressing', 'N', 13.15): sofa('sofa_02', 0, -.44, 0, 2, s=.82)
with on('dressing', 'W', 35.6): mirror_table(0, 2.8, 2)
with on('dressing', 'W', 33.45): snack_table(0, 1.25, seed=17)
put('vintage_suitcase', 13.0, 0, 34.95, 8, (.75, .8, 2.0), room='dressing') if False else put('CoffeeTable_01', 13.0, 0, 34.8, 0, (.75, .85, .75), room='dressing'); coffee_mess(13.0, 34.8, .44, 14, 7, .24)
for x, z, ry, o in ((10.95, 33.2, -90, 'snack water beer coffee'), (10.95, 33.8, -90, 'water beer snack coffee'), (11.6, 34.6, 150, 'warmup stretch call_home'), (12.0, 36.4, 200, '')): spot('dressing', x, 0, z, ry, 'stand', o)
for x, z in ((11.6, 34.9), (13.7, 35.2)): lamp('shade', x, LS(x) - .02, z, 'dressing', 850, 2500, 5, drop=.55, shadow=x < 12, s=.9)
poet(12.6, 1.62, 37.4, 180, 'wig_y', 'phones'); sign('wig', 13.05, 1.35, 37.394, (0, 0, -1), .2, 2)
with obj('drwall', col='none', shadow=False): stick_wall((14.0, 32.652), (15.6, 32.652), 1.9, 2.4, 14, 1, seed=93, scr=4, clump=2); sign('day2', 10.35, 1.65, 37.394, (0, 0, -1), .2); sign('poster5', 12.0, 1.75, 32.656, (0, 0, 1), .46, 1)
with obj('vorhang', room='dressing', col='none'): curtain('velvet_red', (10.72, 37.36), (11.35, 37.36), .03, 2.3, .16, .05, 4, 7); tube('brass', [(10.6, 2.32, 37.36), (12.4, 2.32, 37.36)], .012, 10)
St.room = 'dressing2'
with on('dressing2', 'W', 40.3): sofa('sofa_02', 0, -.44, 0, 2, 'dressing2', .9)
with on('dressing2', 'N', 12.55): put('mirror', 0, 0, 0, 0, col='none') if 'mirror' in LIB else None
with on('dressing2', 'E', 38.8): mirror_table(0, 1.7, 1, 'dressing2', kind='plain', lum=450, place='dressing2')
with on('dressing2', 'S', 12.75): hooks(0, 4, 1.7, .16, [('shirt_grey', 1), ('towel_hung', 3)], 'wood_dark')
with on('dressing2', 'N', 12.4): put('fridge_small', .4, 0, -.3, 0)
put('Rockingchair_01', 11.9, 0, 40.4, 200, .95, room='dressing2'); spot('dressing2', 11.9, 0, 40.4, 200, 'sit'); [spot('dressing2', x, 0, z, r, 'stand') for x, z, r in ((11.2, 38.6, 30), (12.2, 39.7, 300))]
poet(11.0 + .95, 1.7, 41.65, 180, 'scarf', 'hat', room='dressing2'); lamp('shade', 11.4, LS(11.4) - .02, 39.6, 'dressing2', 900, 2400, 5, drop=.55, shadow=True, s=.9)
St.room = 'shower'
with on('shower', 'N', 14.9): shower_set(0, 1.1, .95, 'curtain', 'curtain_red')
with on('shower', 'W', 38.3): hooks(0, 4, 1.65, .2, [('towel_hung', 1), ('towel_hung_b', 2)], 'wood_dark')
put('bench_wood', 13.62, 0, 38.3, 90, (.7, 1, .8), room='shower'); put(relit('bulkhead_x', 'shower', 3000), 14.5, LS(14.5) - .01, 38.2, 0, room='shower', col='none', rx=-90); light('shower', 'point', 14.5, 2.35, 38.2, 'shower', 900, 3000, 4)
St.room = 'wc_back'
with on('wc_back', 'E', 41.0): put('wc', 0, 0, -.34, 0, col='box'); spot('wc_back', 0, 0, -.98, 0, 'stand', 'toilet')
with on('wc_back', 'S', 14.6): put('sink', 0, .86, 0, 0, (.8, 1, .75)); put('tap', 0, .86, -.06, 0, (.9, .9, .9), col='none', kind='tap', args=dict(sound='tap', seconds=6, what='tap')); spot('wc_back', 0, 0, -.62, 0, 'stand', 'wash_face')
put(relit('bulkhead_x', 'wc_back', 3000), 14.5, LS(14.5) - .01, 40.7, 0, room='wc_back', col='none', rx=-90); light('wc_back', 'point', 14.5, 2.35, 40.7, 'wc_back', 750, 3000, 3.5)
finish_site()
V_ = [((XC, 1.65, 30.4), (XC, 2.4, 41)), ((XC, 2.45, 39.4), (XC, 2.6, 25)), ((-4.8, 1.65, 26.2), (6, 2.6, 36)), ((4.0, 1.65, 17.0), (-4.5, 1.1, 23.5)), ((1.0, 1.65, 17.2), (1.05, -.6, 21.4)), ((-4.9, 1.65, 21.9), (3, 1.2, 17.5)), ((7.0, 1.65, 26.0), (-5.6, 2.5, 33.5)), ((-1.1, 1.65, 22.3), (-5.6, 1.7, 17.4)), ((12.6, 1.65, 32.1), (8.5, 1.4, 30.9)), ((9.0, 1.65, 33.0), (9.0, 1.5, 41)), ((10.2, 1.65, 32.9), (15.2, .9, 37)), ((12.9, 1.65, 41.3), (10.4, 1.0, 38)), ((1.0, 1.7, 5.5), (1.0, 3.2, 16)), ((-10, 1.7, 26), (-5, 2.4, 38)), ((14, 1.7, 22), (11, 2.0, 31)), ((14.0, 1.65, 37.9), (15.3, 1.2, 39.6)), ((-4.35, 1.95, 21.3), (-5.5, 2.1, 21.9))]
shots('dresden', V_)
looks(*[(s, m, *V_[i]) for s, m, i in (('work', 690, 0), ('doors', 1160, 0), ('show', 1290, 1), ('doors', 1160, 2), ('doors', 1160, 3), ('doors', 1160, 4), ('doors', 1160, 5), ('work', 690, 6), ('doors', 1160, 7), ('work', 690, 8), ('work', 690, 9), ('doors', 1160, 10), ('doors', 1160, 11), ('work', 690, 12), ('doors', 1200, 12), ('work', 690, 13), ('work', 690, 14), ('work', 690, 15), ('doors', 1160, 16))])
