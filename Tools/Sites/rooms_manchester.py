"""Rebellion Rock Bar, Manchester: two railway arches, one behind the other, and a step down each time. The first is the bar: booths, pinball, a brick box for the toilets. The second has the stage. Under the brick hang bands of corrugated iron that catch the drips and send them down pipes. Cases roll in at street height along a gangway straight onto the stage. Backstage is the end of the arch where it drips the most: a dressing room with a bucket called Gerald, a second one that is a corridor, one shower, an office with a safe and a cat."""
view((-.5, .65, 11), (-.5, .6, 25), 18); X0, X1, XC, F, B0, BS = -8.6, 7.6, -.5, -1.0, -.2, -.3; HZ0, HZ1, SPR, CRN, ED = 10.1, 27.7, 2.4, 5.0, 21.4; BW, BD, IW = 'brick_works', 'brick_cellar_dark', 'iron_wave'
mats(dict(rustiron=_t('corrugated_iron', 1.8, (.62, .40, .30), (0, .45)), blueb=_t('brown_brick_02', 1.6, (.42, .46, .56), (.05, .5)), ballast=_t('concrete_floor_worn_001', 1.2, (.42, .40, .37), (0, .2)), wetdark=_c((.012, .013, .015), (.75, .95)), safegreen=_c((.05, .10, .07), (.3, .5)), pinred=_c((.55, .03, .03), (.5, .8))))
with part('pinball'):                                                            # a table that takes coins and gives nothing: 'STEAM LORD'
    q_ = random.Random(6); [tube('chrome', [(x, 0, z), (x, .62 if z < 0 else .74, z)], .022, 8) for x in (-.26, .26) for z in (-.62, .50)]; [lathe('rubber', [(0, 0), (.03, .004), (.03, .02), (0, .025)], x, 0, z, 10) for x in (-.26, .26) for z in (-.62, .50)]
    for x in (-.30, .30): quad('pinred', (x, .62, -.70), (x, .74, .62), (x, 1.06, .62), (x, .86, -.70), (math.copysign(1, x), 0, 0))
    quad('pinred', (-.30, .62, -.70), (.30, .62, -.70), (.30, .86, -.70), (-.30, .86, -.70), (0, 0, -1)); quad('blk_paint', (-.30, .62, -.70), (.30, .62, -.70), (.30, .74, .62), (-.30, .74, .62), (0, -1, 0)); quad('dark_grey', (-.28, .845, -.68), (.28, .845, -.68), (.28, 1.035, .60), (-.28, 1.035, .60), (0, 1, -.14)); [beam('chrome', (x, .865, -.70), (x, 1.065, .62), .035, .02, .003) for x in (-.30, .30)]
    for i in range(16): x, t = q_.uniform(-.22, .22), q_.uniform(.12, .95); y = .85 + .19 * t; z = -.68 + 1.28 * t; cyl('L.gear.%d' % (1 + i % 4) if i % 3 else 'creamp_' if False else 'L.gear.%d' % (1 + i % 4), x, y, z, .016, .02, 10, .002)
    [cyl('p_white', x, .97 + .02 * i, .16 + .13 * i, .045, .035, 14, .004) for i, x in enumerate((-.10, .10, 0))]; box('pinred', 0, 1.06, .48, .62, .74, .20, .012); box('L.gear.4', 0, 1.14, .376, .52, .18, .006, 0); [cyl('chrome', s * .315, .80, -.62, .014, .03, 10, .002, 'x') for s in (-1, 1)]; cyl('chrome', .22, .73, -.74, .016, .05, 10, .003, 'z'); box('chrome', -.10, .66, -.712, .14, .11, .012, .003)
with part('bucket'): lathe('galva', [(.105, 0), (.112, .006), (.15, .26), (.157, .265), (.152, .272), (.143, .262), (.106, .012), (0, .012)], 0, 0, 0, 24); lathe('wetdark', [(0, .11), (.121, .11)], 0, 0, 0, 24); tube('steel', [(-.152, .255, 0), (-.14, .15, .10), (0, .10, .165), (.14, .15, .10), (.152, .255, 0)], .004, 6, .06)
# ---- plan: the arches
room('foyer', X0, X1, 1.4, 9.6, B0, CRN, dict(W=BW, E=BW, S=BW, N=BW), None, None, None, None, .32, '', 'hall', ev=.08, top=True)
room('wc_public', 3.6, 7.5, 1.6, 6.4, B0, 2.2, dict(W='tile_white', E='tile_white', S='tile_white', N='p_ox'), 'tile_floor', 'charcoal', None, None, .5, 'wc_public', 'small', .3, 'iron')
room('hall', X0, X1, HZ0, HZ1, F, CRN, dict(W=BD, E=BD, S=BW, N='blk_brick'), 'conc_polish', None, None, None, .26, '', 'hall', ev=.05, top=True)
room('dressing', X0, -1.4, 28.1, 33.6, BS, CRN, dict(W=BW, E='p_ox', S='p_cream', N=BW), 'planks', None, None, None, .4, 'dressing', 'small', .4, ev=.14, top=True)
room('dressing2', -1.2, X1, 28.1, 30.4, BS, CRN, dict(W='p_ox', E=BW, S='p_ox', N='p_cream'), 'planks', None, None, None, .4, 'dressing2', 'corridor', .2, ev=.12, top=True)
room('shower', -1.2, 1.0, 30.6, 33.6, BS, 2.1, dict(W='tile_white', E='tile_white', S='tile_white', N=BW), 'tile_floor', 'ceil_white', None, None, .58, 'shower', 'small', .8)
room('wc_back', 1.2, 3.4, 30.6, 33.6, BS, 2.1, dict(W='tile_white', E='tile_white', S='tile_white', N=BW), 'tile_floor', 'ceil_white', None, None, .58, 'wc_back', 'small', .8)
room('office', 3.6, X1, 30.6, 33.6, BS, 2.2, dict(W='p_cream', E=BW, S='p_cream', N=BW), 'planks', 'boards_white', None, None, .52, 'office', 'small', .3, ev=.12)
# ---- plan: the lean-to beside them
PC = 'block_white'
room('corridor', 10.3, 11.7, 20.4, 30.3, 0, 2.7, dict(W=PC, E=PC, S=PC, N='p_ox'), 'conc_polish', 'ceil_white', None, None, .5, 'corridor', 'corridor', ev=.15)
room('corridor', 8.4, 10.1, 28.3, 30.3, BS, 2.7, dict(W=BW, E=PC, S=PC, N=PC), None, 'ceil_white', None, None, .5, 'corridor', 'corridor', ev=.12, name='corridor_b')
room('kitchen', 11.9, 14.6, 20.4, 23.6, 0, 2.7, 'tile_white', 'tile_red', 'ceil_white', None, None, .6, 'kitchen', 'small', ev=.2)
room('resto', 11.9, 14.6, 23.8, 30.3, 0, 2.7, dict(W=PC, E=PC, S='p_ox', N='p_ox'), 'lino_dark', 'boards_white', None, None, .5, 'resto', 'small', ev=.18)
for a in (('z', 1, -9, 8, -.15, 8, -1, 'front'), ('x', -9, 1, 34, -.15, 8, -1, 'side'), ('x', 8, 1, 20, -.15, 8, 1, 'side'), ('x', 8, 20, 34, 3.4, 8, 1, 'side'), ('z', 34, -9, 8, -.15, 8, 1, 'side')): outer(BW, *a)
for a in (('z', 20, 8, 15, -.15, 3.4, -1, 'annex'), ('x', 15, 20, 34, -.15, 3.4, 1, 'annex'), ('z', 34, 8, 15, -.15, 3.4, 1, 'annex')): outer('block_grey', *a)
def tag(item, side=1, w_=.28): return lambda s, w, h: sign(item, s * w / 2, 1.6, .023 * side, (0, 0, side), w_)
door('public', 'z', 1.2, -3.0, 1.8, 2.3, 0, 'iron', double=True, into=-1, style='port', back='p_ox', en='Rebellion', fr='Rebellion', trim='iron', room='outside')
hole('z', 9.85, XC, 4.4, B0, 2.7, 'hole', BW, arch=.8, step='planks'); door('wc', 'x', 3.5, 5.6, .95, 2.0, B0, 'p_ox', into=1, hinge=1, en='Toilets', fr='Toilettes', trim='iron', room='foyer', extra=lambda s, w, h: sign('wc', s * w / 2, 1.58, -.022, (0, 0, -1), .4))
door('load', 'x', 7.8, 16.0, 1.8, 2.25, 0, 'iron', double=True, into=1, style='fire', back='p_ox', en='Load-in', fr='Chargement', trim='iron', room='outside')
door('backstage', 'z', 20.2, 11.0, 1.0, 2.1, 0, 'p_ox', into=1, hinge=1, back=PC, en='Artists', fr='Artistes', trim='iron', room='outside', extra=lambda s, w, h: sign('private', s * w / 2, 1.6, -.02, (0, 0, -1), .3))
door('stage', 'z', 27.9, 5.7, 1.1, 2.05, BS, 'dark_grey', into=1, hinge=0, style='fire', back='p_ox', en='Stage', fr='Scène', trim='iron', room='dressing2', start=1)
hole('x', 8.0, 29.3, 1.3, BS, 1.85, 'hole', BW, step='planks'); hole('x', 10.2, 29.3, 1.3, 0, 2.15, 'hole', PC, step='conc_polish'); hole('x', 11.8, 21.8, .95, 0, 2.1, 'hole', PC, step='tile_red'); hole('x', 11.8, 25.0, 1.1, 0, 2.1, 'hole', PC, step='lino_dark'); hole('z', 23.7, 13.4, 1.3, 1.0, 1.95, 'hole', 'steel', step='steel')
door('dressing', 'x', -1.3, 29.3, .88, 2.02, BS, 'p_ox', into=-1, hinge=1, lock='dressing', room='dressing2', trim='iron', extra=tag('dress1', 1)); door('shower', 'z', 30.5, .4, .8, 2.0, BS, 'p_cream', into=1, hinge=1, lock='shower', room='dressing2', trim='iron', extra=tag('shower', -1)); door('wc_back', 'z', 30.5, 1.75, .8, 2.0, BS, 'p_cream', into=1, hinge=0, lock='wc_back', room='dressing2', trim='iron', extra=lambda s, w, h: paper('p_both', s * w / 2, 1.6, -.023, (0, 0, -1), .15, 0)); door('office', 'z', 30.5, 4.5, .84, 2.0, BS, 'p_cream', into=1, hinge=0, room='dressing2', trim='iron', en='Production', fr='Production', start=1, extra=tag('office', -1))
window('z', 1.2, -6.6, 1.9, 1.05, 2.15, 'iron', 4, 2, 'glass_frost', .8, sill='blueb', reveal=BW); window('z', 1.2, 1.2, 1.9, 1.05, 2.15, 'iron', 4, 2, 'glass_frost', .8, sill='blueb', reveal=BW); window('z', 1.2, 5.6, 1.7, 1.45, 2.0, 'iron', 4, 1, 'glass_frost', .7, sill='blueb', reveal='tile_white')
for x, h in ((-5.7, 4.05), (-3.1, 4.75), (-.5, 4.95), (2.1, 4.75), (4.7, 4.05)): window('z', 1.2, x, 2.2, 2.95, h, 'iron', 4, 3, 'glass_dirty', .5, sill='iron', fake=True)
for z, w, v0 in ((21.9, 1.2, 1.1), (25.6, 1.6, 1.0), (28.4, 1.6, 1.0)): window('x', 14.8, z, w, v0, 2.1, 'iron', 3, 2, 'glass_dirty', .8, sill='conc', reveal=PC if z > 23 else 'tile_white')
window('z', 20.2, 13.2, 1.2, 1.1, 2.1, 'iron', 3, 2, 'glass_dirty', .7, sill='conc', reveal='tile_white')
panel('p_ox', 'x', 3.4, 1.4, 6.6, B0, 2.45, -1, 'foyer'); panel('p_ox', 'z', 6.6, 3.4, X1, B0, 2.45, 1, 'foyer'); raise_walls(); trims(); windows(); print('walls'); redraw()
# ================================================================ outside: the viaduct
flat_roof((-9, 8, 1, 34), 7.35, BW, 'ballast', .65, .45, 'blueb'); pitched_roof((8, 15, 20, 34), 3.4, 4.6, 'sheet_dark', .2, 'z', 'block_grey'); St.room = 'outside'
def ring(z, s):                                                                  # three rings of blue brick round the arch
    for k, (d, m) in enumerate(((0, 'blueb'), (.26, BW), (.52, 'blueb'))): cv = curve(-8.35 - d, 7.35 + d, 2.35, 5.45 + d, 34); [beam(m, (*p, z - s * (.02 + .03 * (k != 1))), (*q_, z - s * (.02 + .03 * (k != 1))), .20, .26, .002) for p, q_ in zip(cv, cv[1:])]
with obj('front_dress', room='outside', col='none'):
    ring(.92, 1); [box('blueb', x, -.12, .90, .62, 2.55, .24, .008) for x in (-8.68, 7.68)]; box('blueb', XC, 6.35, .92, 17.2, .22, .20, .01); box(BW, XC, 6.57, .95, 17.1, .16, .14, .004); box('blueb', XC, 7.92, 1.15, 17.2, .14, .60, .02); [box(BW, x, 6.7, .93, .50, 1.3, .18, .006) for x in (-8.7, -4.6, -.5, 3.6, 7.7)]
    box('iron', XC, 2.40, .90, 15.4, .34, .18, .006); [box('rivets' if False else 'iron', -7.9 + i * .62, 2.52, .805, .035, .035, .012, .004) for i in range(25)]; box('blueb', XC, -.12, .95, 15.2, .55, .12, .008); [box('corten', x, .43, .97, w, 1.97, .05, .002) for x, w in ((-4.9, 1.3), (-1.0, 1.9), (3.35, 1.9), (7.0, .9))]
    [tube('zinc', [(x, 6.4, .72), (x, 0, .72)], .06, 12) for x in (-8.35, 7.35)]; tube('zinc', [(-8.35, 3.6, .72), (-8.35, 3.45, .60), (-8.35, 3.3, .72)], .05, 10, .05)
    for x, z in ((-6.5, 4.0), (5.5, 4.0), (-6.5, 15.5), (5.5, 15.5)): [box('galva', x + s * .16, 7.4, z, .05, 5.2, .10, .002) for s in (-1, 1)]; [beam('galva', (x - .16, 7.8 + i * .62, z), (x + .16, 8.1 + i * .62, z), .03, .03, 0) for i in range(8)]       # masts of the railway
    for z in (4.0, 15.5): beam('galva', (-6.5, 12.2, z), (5.5, 12.2, z), .12, .22, .004); [tube('blk_metal', [(x, 12.1, z), (x, 11.2, z)], .02, 6) for x in (-3.4, 2.4)]
    [tube('blk_metal', [(-30, 11.2 + d, z), (30, 11.2 + d, z)], .010, 5) for z in (4.0, 15.5) for d in (0, .9)]
with obj('tracks', room='outside', col='none'):
    for z in (3.2, 6.6, 12.5, 16.0): [box('corten', XC, 7.46, z + s * .72, 16.4, .12, .07, 0) for s in (-1, 1)]; [box('timber_dark', -8.2 + i * .9, 7.36, z, .24, .10, 2.4, 0) for i in range(18)]
with obj('name', room='sign', col='none'):
    with at(XC, 5.15 - .02, .70): letters('REBELLION', 'archivo', .62, 'L.neon.0', .05, 'blk_metal')
    box('blk_metal', XC, 5.02, .80, 5.2, .05, .10, .003); [box('blk_metal', XC + s * 2.2, 5.02, .86, .05, .8, .05, .002) for s in (-1, 1)]
light('name', 'point', XC - 1.4, 5.2, -.2, 'sign', 900, 3000, 7, room='sign', colour=(1, .05, .03)); light('name', 'point', XC + 1.6, 5.2, -.2, 'sign', 900, 3000, 7, room='sign', colour=(1, .05, .03))
sign('arches', -4.9, 1.75, .934, (0, 0, -1), .8); sign('trains', -1.0, 1.7, .934, (0, 0, -1), .5, 1)
with at(-3.0, 2.95, .90): walllamp('bulkhead', 0, 0, 'court', 900, 2800, 6, out=.4)
with at(8.0, 2.75, 16.0, -90): walllamp('bulkhead', 0, 0, 'court', 3200, 3600, 9, out=.6)
with at(11.0, 2.55, 20.0): walllamp('bulkhead', 0, 0, 'court', 1100, 2800, 6, out=.4)
with obj('sidedress', room='outside', col='none'):                               # the next arch along, bricked up long ago
    for z0, z1 in ((2.0, 9.0), (10.6, 19.2)):
        cv = curve(z0, z1, 2.6, 5.4, 18); [beam('blueb', (8.03, y0, a), (8.03, y1, b), .10, .34, .002) for (a, y0), (b, y1) in zip(cv, cv[1:])]
    box('blueb', 8.02, 6.35, 17.5, .16, .22, 33, .01); [box(BW, 8.04, -.12, z, .16, 7.6, .7, .006) for z in (1.5, 9.8, 19.7)]
sign('loadsign', 8.012, 2.6, 14.6, (1, 0, 0), .5); print('viaduct'); redraw()
# ================================================================ the first arch
St.room = 'foyer'; LX0, LX1 = X0 + .05, X1 - .05
def lining(z0, z1, mat=IW, name='lining', drain=None):
    """Corrugated iron under the brick, a gutter on both sides, and a pipe down."""
    with obj(name, layer='Ground', col='none'): soffit(mat, 'z', z0, z1, LX0, LX1, SPR + .04, CRN - .20, 30)
    with obj(name + '_edge', col='none'):
        for z in (z0 + .03, (z0 + z1) / 2, z1 - .03): cv = curve(LX0 + .04, LX1 - .04, SPR + .04, CRN - .235, 20); [beam('iron', (*p, z), (*q_, z), .05, .035, 0) for p, q_ in zip(cv, cv[1:])]
        for x, s in ((X0, 1), (X1, -1)): tube('zinc', [(x + s * .09, SPR + .02, z0), (x + s * .09, SPR - .02, z1)], .062, 10); drain is not None and s == drain[0] and tube('zinc', [(x + s * .09, SPR, drain[1]), (x + s * .09, drain[2], drain[1])], .036, 10)
def brickvault(z0, z1, name):
    with obj(name, layer='Ground', col='none'): soffit(BD, 'z', z0, z1, X0, X1, SPR, CRN, 30)
brickvault(1.4, 9.6, 'vault'); lining(1.7, 4.1, IW, 'lining', (1, 3.9, B0 + .1)); lining(5.6, 8.6, 'rustiron', 'lining', (-1, 8.4, B0 + .1))
with obj('barfloor', layer='Ground', col='mesh'):
    plate('blueb', [(X0, 1.4), (3.4, 1.4), (3.4, 3.4), (X0, 3.4)], 0); quad('blueb', (X0, B0, 3.4), (3.4, B0, 3.4), (3.4, 0, 3.4), (X0, 0, 3.4), (0, 0, 1)); plate('planks', [(X0, 3.4), (3.4, 3.4), (3.4, 6.6), (X1, 6.6), (X1, 9.6), (X0, 9.6)][:0] or [(X0, 3.4), (3.4, 3.4), (3.4, 9.6), (X0, 9.6)], B0); plate('planks', [(3.4, 6.6), (X1, 6.6), (X1, 9.6), (3.4, 9.6)], B0); box('tape_yellow', (X0 + 3.4) / 2, -.004, 3.37, 11.9, .008, .05, 0)
with on('foyer', 'W', 6.6): bar_set(5.4, 'corten', 'timber', back='shelves', backmat='blk_ply', pend=None, taps=4, workers=3, n=8, k=2300, seed=181, foot='brass', panel='steel' if False else 'boards', h=1.1, lum=700)
with obj('barneon', col='none', shadow=False): tube('L.neon.0', [(X0 + .20, 2.12, 4.1), (X0 + .20, 2.12, 9.1)], .010, 8); tube('L.neon.0', [(X0 + .20, 2.20, 4.1), (X0 + .20, 2.20, 9.1)], .010, 8)
light('barneon', 'point', X0 + 1.0, 2.1, 6.6, 'hallbar', 420, 2300, 5, colour=(1, .10, .06)); [lamp('shade', -6.1, 3.7, z, 'hallbar', 560, 2350, 4.5, drop=1.75, shadow=z == 6.6, s=.8) for z in (4.8, 6.6, 8.4)]; [tube('blk_metal', [(-6.1, 3.7, z), (-6.1, 4.45, z)], .006, 5) for z in (4.8, 6.6, 8.4)]
zone('hallbar', X0, -4.6, B0 - .1, CRN, 3.6, 9.6, 'hall'); sign('drinks', X0 + .006 + .0, 1.75, 3.0, (1, 0, 0), .5)
with on('foyer', 'S', .9, .2): box_set('box', 1.4, z=-.95)
zone('box', -.4, 2.4, -.1, 2.9, 1.4, 3.4, 'small'); sign('box', 2.55, 2.15, 1.406, (0, 0, 1), .001); sign('box', -1.2, 1.95, 1.406, (0, 0, 1), .7)
for x in (2.75, 3.65, 4.55): put('pinball', x, B0, 9.6 - .72, 0, room='foyer', col='box'); light('pin', 'point', x, 1.35, 8.35, 'gear', 45, 4000, 1.6, colour=(1, .4, .25)); sign('pin', x, B0 + 1.52, 9.6 - .72 + .376 - .004, (0, 0, -1), .50)
def booth(x, y, z, s, w=1.7, room='foyer', place='tiers', what='', table='kit_x'):
    """Two high-backed benches and a table between them, end on to a wall. s: which way it opens."""
    with obj('booth', col='box', room=room):
        for k in (-1, 1): rbox('leather_red', x + s * .62, y, z + k * .74, 1.16, .44, .50, .05, 3); rbox('leather_red', x + s * .62, y + .38, z + k * .96, 1.16, .78, .13, .05, 3); box('blk_ply', x + s * .62, y, z + k * 1.05, 1.20, 1.22, .04, .006)
    put('case_low', x + s * .60, y, z, 90, (.62, .72 / size('case_low')[1], .95), room=room, col='box'); y_ = y + .725; put('pint', x + s * .8, y_, z + .1, 0, room=room, col='none'); put('pint', x + s * .45, y_, z - .12, 60, room=room, col='none'); put('ashtray' if False else 'mug', x + s * .3, y_, z + .15, 20, room=room, col='none')
    [spot(place, x + s * u, y, z + k * .70, 180 if k > 0 else 0, 'sit', what) for k in (-1, 1) for u in (.40, .88)]; box('L.neon.0', x + s * .03, y + 1.52, z, .012, .02, 1.3, 0) if False else None
booth(X1 - .15, B0, 7.9 - .2, -1); lamp('shade', 6.7, 3.4, 7.7, 'foyer', 420, 2350, 3.6, drop=1.6, s=.8)
put('case_long', 5.0, 2.45, 2.6, 4, room='foyer', col='none'); put('case_cube', 6.6, 2.45, 2.8, -8, room='foyer', col='none'); put('case_low', 4.6, 2.45, 5.2, 88, room='foyer', col='none'); put('guitar_case' if False else 'case_cube', 6.8, 2.45, 5.2, 20, room='foyer', col='none'); with_top = None
with obj('boxtop', layer='Ground', col='none'): plate('blk_ply', [(3.36, 1.4), (X1, 1.4), (X1, 6.64), (3.36, 6.64)], 2.45); [box('iron', *p) for p in ((3.38, 2.38, 4.0, .06, .10, 5.2, .003), (5.5, 2.38, 6.62, 4.3, .10, .06, .003))]
for x, z in ((-3.0, 5.4), (.6, 5.0), (.8, 7.4), (-2.6, 8.2)): put('barrel_table', x, B0, z, 0, room='foyer'); put(['pint', 'beer'][int(x > 0)], x + .1, B0 + size('barrel_table')[1] + .002, z, 0, room='foyer', col='none')
for x, z, sh in ((-3.0, 5.4, 1), (.7, 6.2, 0), (-2.6, 8.4, 0)): lamp('shade', x, 4.0, z, 'foyer', 760, 2350, 5.5, drop=1.9, shadow=bool(sh), s=1.0); tube_ = None
light('bounce_ox', 'point', -3.0, 2.6, 2.6, 'foyer', 420, 2500, 5); put(relit('bulkhead_x', 'foyer', 2500), -3.0, 2.5, 1.44, 0, 1.1, room='foyer', col='none', ry=180) if False else None
with obj('barwalls', col='none', shadow=False): [sign('poster%d' % i, 3.394, B0 + 1.65, z, (-1, 0, 0), .5, r) for i, z, r in ((0, 3.9, 1), (3, 4.5, -1), (5, 6.35, 0))]; sign('evac', 3.394, 1.6, 2.4, (-1, 0, 0), .34); [sign('poster%d' % i, x, B0 + 1.7, 9.594, (0, 0, -1), .5, r) for i, x, r in ((1, 5.6, 1), (4, 6.2, -2), (2, -3.3, 1), (0, -3.95, -1))]; sign('step', XC, 2.98, 9.594, (0, 0, -1), 1.5); sign('ears', -3.7, B0 + 2.35, 9.594, (0, 0, -1), .001)
put('exit', -3.0, 2.52, 1.46, 180, room='foyer', col='none'); put('extinguisher', -1.55, 0, 1.65, 180, room='foyer', col='none'); guards(-3.0, 1.0, -1, 2.6)
St.room = 'wc_public'
with on('wc_public', 'E', 3.6): [stall((i - 1.5) * .98, .98, 1.5, 'iron', 1.95, 'wc_public', True, i == 1, 8, 1510 + i, i == 3) for i in range(4)]
with on('wc_public', 'W', 2.9): basins(0, 3, .7)
with on('wc_public', 'N', 4.6): urinals(0, 2, .72)
for z in (2.8, 5.0): put(relit('panel_x', 'wc', 3300), 4.9, 2.195, z, 0, 1, room='wc_public', col='none'); light('wc', 'point', 4.9, 1.75, z, 'wc', 1000, 3300, 4.5)
print('bar'); redraw()
# ================================================================ the second arch
view((-.5, .65, 11), (-.5, .6, 25), 18); St.room = 'hall'
brickvault(HZ0, HZ1, 'vault'); lining(10.4, 14.0, IW, 'lining', (1, 13.8, F + .1)); lining(14.9, 18.9, 'rustiron', 'lining', (1, 18.6, F + .1)); lining(19.8, 27.5, IW, 'lining', (-1, 27.2, BS + .1))
with obj('steps', layer='Ground', col='mesh'): plate('blueb', [(XC - 2.25, HZ0), (XC + 2.25, HZ0), (XC + 2.25, 10.4), (XC - 2.25, 10.4)], B0)
with at(XC, F, 10.4 + 4 * .32, 180): stair(4.5, 4, .2, .32, 'blueb', nose='tape_yellow', rails=(-1, 1), rail='iron')
with obj('gangway', layer='Ground', col='mesh'):                                 # cases never see the floor
    GX = 5.85; plate('grating', [(GX, 14.6), (X1, 14.6), (X1, 17.0), (GX, 17.0)], 0); quad('grating', (GX, 0, 17.0), (X1, 0, 17.0), (X1, BS, ED), (GX, BS, ED), (0, 1, .07), [(GX, 17), (X1, 17), (X1, ED), (GX, ED)]); quad('corten', (GX, F, 14.6), (GX, F, ED), (GX, BS, ED), (GX, 0, 17.0), (-1, 0, 0)); quad('corten', (GX, F, 14.6), (GX, F, 17.0), (GX, 0, 17.0), (GX, 0, 14.6), (-1, 0, 0)); quad('corten', (GX, F, 14.6), (X1, F, 14.6), (X1, 0, 14.6), (GX, 0, 14.6), (0, 0, -1)); box('iron', GX + .02, -.06, 15.8, .06, .07, 2.4, .004)
with at((GX + X1) / 2, F, 14.6 - 5 * .28): stair(1.6, 5, .2, .28, 'grating', side='corten', nose='tape_yellow', rails=(-1,), rail='p_yellow')
with obj('gangrail', col='mesh'): tube('p_yellow', [(GX + .05, .95, 14.65), (GX + .05, .95, 17.0), (GX + .05, BS + .95, ED - .05)], .022, 10, .05); tube('p_yellow', [(GX + .05, .48, 14.65), (GX + .05, .48, 17.0), (GX + .05, BS + .48, ED - .05)], .014, 8, .05); [tube('p_yellow', [(GX + .05, 0 if z < 17 else BS * (z - 17) / 4.4, z), (GX + .05, (0 if z < 17 else BS * (z - 17) / 4.4) + .95, z)], .017, 8) for z in (14.65, 15.8, 17.0, 18.4, 19.8, 21.3)]
stage_set(XC, ED, 8.4, 5.6, .7, F, 3.0, 4.0, mon=-1, pa=4.75, rear=26.85, stick=60, front='corten', truss=8.9, legs=True, bright=1.0)
with at(XC, F, 14.0): foh_set(3.2, 1.9, .2, None)
zone('foh', -2.5, 1.5, F - .1, 2.8, 12.7, 15.4, 'hall')
with obj('wingdeck', room='wings', layer='Ground', col='mesh'):
    for a, b in ((X0, -4.7), (3.7, X1)): plate('blk_ply', [(a, ED), (b, ED), (b, HZ1), (a, HZ1)], BS); quad('blk_ply', (a, F, ED + .02), (b, F, ED + .02), (b, BS, ED + .02), (a, BS, ED + .02), (0, 0, -1))
    plate('blk_ply', [(-4.7, 26.98), (3.7, 26.98), (3.7, HZ1), (-4.7, HZ1)], BS)
with at(-7.4, F, ED - 4 * .28): stair(1.1, 4, .175, .28, 'blk_ply', nose='alu', rails=(1,))
with obj('blacks', room='wings', col='none'): curtain('velvet', (-6.6, ED + .1), (-4.75, ED + .1), BS + .02, 2.95, .2, .055, 6, 8); curtain('velvet', (3.75, ED + .1), (5.7, ED + .1), BS + .02, 2.95, .2, .055, 6, 8); [tube('blk_metal', [(a, 2.98, ED + .1), (b, 2.98, ED + .1)], .022, 10) for a, b in ((X0 + .6, -4.7), (3.7, X1 - .6))]
for z in (16.9, 19.3): booth(X0 + .1, F, z, 1, room='hall', place='tiers'); lamp('shade', X0 + .9, 2.55, z, 'hall_house', 330, 2350, 3.4, drop=1.45, s=.75)
with on('hall', 'W', 12.5): merch_set(3.6, lampy=2.35)
sign('cloak', -4.4, F + 2.0, HZ0 + .006, (0, 0, 1), .7); zone('merch', X0, -5.6, F - .1, 2.6, HZ0, 14.6, 'hall')
with on('hall', 'S', -4.4): put('number_rail', 0, 0, -.40, 0, .85, col='box'); [put(k, -.6 + j * .24, 1.31, -.44, 90 + jit(5), (.9, 1.0, 1.5), col='none') for j, k in enumerate(('shirt_grey', 'shirt_plain', 'tee3', 'shirt_grey'))]
for i, (x, z) in enumerate(((4.4, 12.2), (3.6, 16.5), (-4.8, 20.2))): put('barrel_table', x, F, z, 0, room='hall'); put(['pint', 'cup', 'beer'][i], x + .1, F + size('barrel_table')[1] + .002, z, 0, room='hall', col='none')
with obj('hallsigns', col='none', shadow=False): sign('rebel', XC + 4.2, F + 2.5, HZ0 + .006, (0, 0, 1), 2.0); [sign('poster%d' % i, X0 + .006, F + 1.6, z, (1, 0, 0), .5, r) for i, z, r in ((2, 15.3, 1), (5, 21.0, -1))]; sign('ears', X1 - .006, F + 1.7, 12.0, (-1, 0, 0), .5); sign('caseway', X1 - .006, 1.5, 17.8, (-1, 0, 0), .46); sign('way', XC, 2.92, HZ0 + .006, (0, 0, 1), .6)
put('exit', XC + 1.5, 2.78, HZ0 + .06, 180, room='hall', col='none'); put('extinguisher', 2.2, F, HZ0 + .25, 180, room='hall', col='none')
with obj('drips', col='none', shadow=False): [cyl('wetdark', x, F + .0012, z, r_, .001, 26, 0) for x, z, r_ in ((1.6, 14.5, .30), (1.95, 14.3, .13), (-4.4, 19.4, .34), (-4.0, 19.2, .11), (3.0, 19.35, .20))]
with at(0, F, 0): stains([(-6, 5, 12, 21)], 60, 111, .002, (.15, .8)); mess([(-6, 5, 12, 21)], 20)
lk = (XC, BS, 24); q = random.Random(41)
for x, z in ((2.8, 12.6), (4.8, 13.4), (2.6, 14.4), (4.2, 15.2), (-3.4, 13.4), (-4.0, 15.2), (-2.2, 16.2), (.8, 16.2)): spot('tiers', x, F, z, q.uniform(-12, 12), 'stand', '', lk)
for x, z, ry in ((3.8, 12.2, 25), (3.0, 16.4, 20)): spot('tiers', x, F, z, ry, 'lean', '', lk)
pit_spots(-4.8, 4.2, 16.9, 20.6, 20, F, lk); zone('pit', -6.9, GX, F - .2, CRN, 16.6, ED, 'hall'); zone('tiers', X0, X1, F - .2, CRN, 11.7, 16.6, 'hall'); zone('tiers', X0, -6.9, F - .2, CRN, 16.6, ED, 'hall'); zone('tiers', X0, X1, B0 - .1, CRN, 3.4, 9.6, 'hall')
crowd((-4.0, 3.2, 17.9, 21.0, F, True, 0), (-5.6, 5.0, 16.0, 17.9, F, False, .3), (2.2, 5.0, 12.0, 16.0, F, False, .55), (-5.0, -2.8, 12.6, 16.0, F, False, .55), (-3.8, 2.6, 4.2, 8.8, B0, False, .8)); Plan.site.update(crowdDoor=[XC, F, 12.3], echo='low')
for z in (12.4, 16.6, 20.4):
    for x in (-3.6, 2.6): put(relit('batten_x', 'hall_work', 4100), x, 4.12, z, 90, room='hall', col='none'); hang('blk_metal', x, z, 4.12, 4.6)
    light('hall_work', 'point', XC, 3.6, z, 'hall_work', 5600, 4100, 11)
light('hall_work_s', 'spot', XC, 4.3, 16.6, 'hall_work', 11000, 4100, 14, (0, -1, .04), angle=154, inner=90, shadow=True)
for x, z, sh in ((-3.2, 12.6, 1), (3.0, 15.0, 0), (-3.0, 18.6, 0), (2.8, 19.0, 1)): put(relit('bulb_x', 'hall_house', 2300), x, 3.75, z, 0, 1, room='hall', col='none'); hang('blk_metal', x, z, 3.75, 4.75); light('hall_house', 'point', x, 3.4, z, 'hall_house', 480, 2300, 7, shadow=bool(sh))
with obj('hallneon', col='none', shadow=False): [tube('L.neon.0', [(x, SPR - .16, 11.0), (x, SPR - .16, 20.8)], .011, 8) for x in (X0 + .05,)]
light('hallneon', 'point', X0 + 1.0, 2.0, 14.0, 'hall_house', 300, 2300, 6, colour=(1, .06, .04)); light('hallneon', 'point', X0 + 1.0, 2.0, 18.4, 'hall_house', 300, 2300, 6, colour=(1, .06, .04))
Plan.sees['foyer'] = ['hall']; Plan.sees['hall'] = ['foyer', 'wings', 'dressing2']; Plan.sees['dressing2'] = ['wings', 'corridor_b', 'stage']; Plan.sees['corridor'] = ['corridor_b', 'kitchen', 'resto']; Plan.sees['corridor_b'] = ['corridor', 'dressing2']; Plan.sees['kitchen'] = ['resto', 'corridor']; Plan.sees['resto'] = ['kitchen', 'corridor']
for x, z, ry, p in ((4.3, 23.0, 262, 'stand'), (4.5, 24.8, 250, 'lean'), (6.4, 25.0, 250, 'stand'), (4.6, 26.8, 235, 'stand'), (-5.6, 25.8, 100, 'stand'), (-7.0, 26.6, 110, 'lean')): spot('wings', x, BS, z, ry, p, '', (XC, BS, 24))
zone('wings', X0, -4.7, F, CRN, ED, HZ1, 'hall'); zone('wings', 3.7, X1, F, CRN, ED, HZ1, 'hall')
with at(0, BS, 0): cases([('case_cube', -8.0, 24.2, 0, 2), ('case_cube', -8.0, 25.1, 0, 1), ('case_cube', 7.1, 26.6, 0, 2)], 'wings')
for x, z in ((5.6, 25.6), (-6.6, 25.0)): light('wing', 'point', x, 1.7, z, 'running', 100, 6000, 5, room='wings', colour=(.12, .25, 1)); light('wing_work', 'point', x, 2.7, z, 'stage_work', 1500, 4200, 6, room='wings')
for x, y, z, ry, p in ((6.2, 0, 15.0, 60, 'stand'), (6.3, 0, 16.7, 100, 'stand'), (6.6, BS * .45, 19.0, 180, 'stand'), (6.6, F, 12.4, 0, 'stand'), (9.0, 0, 14.4, 60, 'lean'), (9.6, 0, 17.6, 120, 'stand')): spot('stairs', x, y, z, ry, p)
zone('stairs', GX, X1, F - .1, 3.2, 11.7, 21.3, 'hall'); zone('stairs', 8.0, 11.0, -.2, 3.2, 13.4, 18.6, 'court'); print('hall'); redraw()
# ================================================================ the end of the arch, where it drips
view((6.4, 1.35, 29.2), (-4, .8, 30), 16); St.room = 'dressing2'
with obj('vaultends', room='dressing2', layer='Ground', col='none'): soffit(BD, 'z', 28.1, 30.4, X0, X1, SPR, CRN, 30)
with obj('vaultends', room='dressing', layer='Ground', col='none'): soffit(BD, 'z', 30.4, 33.6, X0, X1, SPR, CRN, 30)
St.room = 'dressing'
with obj('catch', col='none'):                                                   # a sheet of iron, a gutter and a funnel, all for Gerald
    cv = curve(LX0, LX1, SPR + .04, CRN - .3, 30); sub = [p for p in cv if -7.6 < p[0] < -2.2]; [St.geo.add('rustiron', [(a[0], a[1], 30.0), (b[0], b[1], 30.0), (b[0], b[1] - .10, 33.2), (a[0], a[1] - .10, 33.2)], [(0, -1, 0)] * 4, [(30, a[0]), (30, b[0]), (33.2, b[0]), (33.2, a[0])], [[0, 1, 2], [0, 2, 3]]) for a, b in zip(sub, sub[1:])]
    lowx, lowy = sub[0]; tube('zinc', [(lowx - .02, lowy - .02, 30.0), (lowx - .02, lowy - .14, 33.25)], .06, 10); tube('zinc', [(lowx - .02, lowy - .14, 33.2), (lowx + .3, lowy - .5, 33.0), (lowx + .3, 1.35, 33.0)], .032, 10, .08); [hang('iron', x, z, y - .1, y + .28) for x, y in (sub[1], sub[-2]) for z in (30.2, 33.0)]
put('bucket', lowx + .3, BS, 33.0, 30, room='dressing', col='box'); put('bucket', -3.1, BS, 30.9, 80, room='dressing', col='box'); sign('gerald', lowx + .3 + .0, 1.05, 33.594, (0, 0, -1), .36, -2); sign('gerald2', -1.406, 1.35, 30.9, (-1, 0, 0), .32, 2)
with obj('damp', col='none', shadow=False): [cyl('wetdark', x, BS + .0012, z, r_, .001, 24, 0) for x, z, r_ in ((lowx + .55, 32.8, .16), (-3.3, 31.2, .15), (-3.0, 30.55, .08))]
with on('dressing', 'W', 30.4): sofa('sofa_03', 0, -.52, 0, 3)
with on('dressing', 'S', -5.2): mirror_table(0, 2.7, 2)
with on('dressing', 'N', -5.0): sofa('sofa_02', 0, -.44, 0, 2)
put('gallinera_table', -6.6, BS, 30.7, 90, room='dressing', col='none');
with at(0, BS, 0): coffee_mess(-6.6, 30.7, .46, 191, 5, .22)
with on('dressing', 'N', -2.6): snack_table(0, 1.6, seed=89)
for x, z, ry, o in ((-3.0, 32.55, 0, 'snack water beer coffee'), (-2.2, 32.55, 0, 'water beer snack coffee'), (-4.6, 31.4, 120, 'warmup stretch call_home'), (-2.6, 29.5, 250, '')): spot('dressing', x, BS, z, ry, 'stand', o)
lamp('shade', -5.6, 3.9, 30.5, 'dressing', 1500, 2500, 6.5, drop=1.9, shadow=True); lamp('shade', -3.0, 4.2, 31.6, 'dressing', 900, 2500, 5.5, drop=2.2)
St.room = 'dressing2'
with on('dressing2', 'S', 2.0): sofa('sofa_02', 0, -.44, 0, 2, 'dressing2')
with on('dressing2', 'S', 4.05): sofa('sofa_02', 0, -.44, 0, 2, 'dressing2', .9) if False else None
with on('dressing2', 'N', 2.95): hooks(0, 5, 1.75, .18, [('shirt_grey', 1), ('towel_hung', 3)], 'timber_dark')
with on('dressing2', 'S', .2): put('fridge_small', 0, 0, -.31, 0);
with obj('narrowmirror', col='none'): box('mirror', 6.4, .9 + BS + .1, 30.392, .7, 1.1, .010, .002); box('timber_dark', 6.4, .85 + BS + .1, 30.396, .80, 1.2, .006, .002)
[spot('dressing2', x, BS, z, r, 'stand') for x, z, r in ((3.6, 28.6, 20), (-.6, 30.0, 140), (3.0, 30.0, 180), (6.6, 29.8, 200))]
for x in (.6, 4.4): lamp('shade', x, 4.3, 29.3, 'dressing2', 780, 2500, 5.5, drop=2.3, shadow=x > 1)
with obj('d2signs', col='none', shadow=False): sign('thisis', 4.0, 1.35, 28.106, (0, 0, 1), .5, 1); sign('stage_r', 4.75, 1.75, 28.106, (0, 0, 1), .30); sign('dress2', 7.594, 1.95, 29.3, (-1, 0, 0), .36); [sign('poster%d' % i, x, 1.35, 30.394, (0, 0, -1), .48, r) for i, x, r in ((4, 3.75, 1), (1, 5.4, -1))]
St.room = 'shower'
with on('shower', 'N', -.4): shower_set(0, 1.05, .95, 'curtain', 'cloth_white')
with on('shower', 'W', 31.6): hooks(0, 5, 1.65, .2, [('towel_hung', 1), ('towel_hung_b', 3)], 'timber_dark')
put(relit('bulkhead_x', 'shower', 3000), -.1, 2.09, 32.0, 0, 1, room='shower', col='none', rx=-90); light('shower', 'point', -.1, 1.75, 32.0, 'shower', 850, 3000, 4)
St.room = 'wc_back'
with on('wc_back', 'N', 2.7): put('wc', 0, 0, -.34, 0, col='box'); spot('wc_back', 0, 0, -.98, 0, 'stand', 'toilet')
with on('wc_back', 'E', 31.6): put('sink', 0, .86, 0, 0, (.8, 1, .8)); put('tap', 0, .86, -.06, 0, (.9, .9, .9), col='none', kind='tap', args=dict(sound='tap', seconds=6, what='tap')); spot('wc_back', 0, 0, -.62, 0, 'stand', 'wash_face')
put(relit('bulkhead_x', 'wc_back', 3000), 2.3, 2.09, 32.0, 0, 1, room='wc_back', col='none', rx=-90); light('wc_back', 'point', 2.3, 1.75, 32.0, 'wc_back', 750, 3000, 4)
St.room = 'office'
with on('office', 'N', 5.4): office_set(1.8, 47)
with on('office', 'E', 31.4):
    with obj('safe', col='box'): box('safegreen', 0, .06, -.36, .78, 1.02, .68, .03); box('safegreen', 0, .14, -.71, .64, .86, .03, .012); [box('blk_metal', x, 0, z, .10, .06, .10, .004) for x in (-.3, .3) for z in (-.1, -.6)]; cyl('brass', .10, .66, -.755, .055, .03, 24, .004, 'z'); [tube('brass', [(-.14 + .09 * math.cos(a), .60 + .09 * math.sin(a), -.75), (-.14, .60, -.75)], .009, 7) for a in (.5, 2.6, 4.7)]
    put('concrete_cat_statue', .05, 1.08, -.36, 24, .8, col='none'); sign('cat', -.55, 1.55, -.004, (0, 0, -1), .34, -1)
[spot('office', x, BS, z, r, 'stand') for x, z, r in ((4.2, 31.5, 60), (6.2, 31.2, 300))]; lamp('shade', 5.6, 2.195, 31.9, 'office', 1000, 2700, 4.5, drop=.3, shadow=True, s=.8)
print('drips'); redraw()
# ================================================================ the lean-to
view((11, 1.65, 21), (11, 1.2, 30), 14); St.room = 'corridor'
with obj('twosteps', room='corridor_b', layer='Ground', col='mesh'): plate('conc_polish', [(9.0, 28.3), (10.1, 28.3), (10.1, 30.3), (9.0, 30.3)], 0)
with at(8.4, BS, 29.3, 90):
    with obj('twosteps', room='corridor_b', layer='Ground', col='mesh'): stair(2.0, 2, .15, .30, 'conc_polish', nose='tape_yellow')
for z in (22.0, 26.0, 29.6): lamp('batten', 11.0, 2.695, z, 'corridor', 900, 3300, 5.5, shadow=z == 26.0)
lamp('bulkhead', 9.4, 2.695, 29.3, 'corridor', 520, 3000, 4, room='corridor_b', light_=False) if False else light('corridor_b', 'point', 9.5, 2.2, 29.3, 'corridor', 420, 3000, 4, room='corridor_b')
with obj('corsigns', col='none', shadow=False): sign('day', 10.306, 1.65, 22.6, (1, 0, 0), .22); sign('wifi', 10.306, 1.65, 23.0, (1, 0, 0), .22); sign('evac', 11.694, 1.65, 20.9, (-1, 0, 0), .001); sign('stage_l', 11.694, 1.8, 29.3, (-1, 0, 0), .34); [sign('poster%d' % i, 10.306, 1.65, z, (1, 0, 0), .48, r) for i, z, r in ((3, 24.6, 1), (0, 25.2, -1), (5, 26.6, 1))]
cases([('case_low', 10.62, 27.6, 90, 2)], 'corridor')
for x, z, ry, p in ((10.55, 21.6, 90, 'lean'), (11.45, 23.6, 270, 'lean'), (10.55, 25.9, 90, 'lean'), (11.45, 27.0, 270, 'lean'), (11.3, 30.0, 220, 'stand'), (10.6, 20.8, 30, 'stand')): spot('corridor', x, 0, z, ry, p)
St.room = 'kitchen'
with on('kitchen', 'E', 22.0): put('range', -1.0, 0, -.42, 0, col='box'); put('kit_table', .1, 0, -.37, 0, (.95, 1, 1), col='box'); things([('stockpot', -1.15, -.35, 0), ('pan', -.8, -.5, 30)], .92); things([('wooden_cutting_board', -.1, -.42, 5), ('yellow_onion', 0, -.4, 0), ('plates', .4, -.3, 0), ('bowls', .6, -.3, 0)], .91); put('fridge_small', 1.18, 0, -.31, 0); spot('kitchen', -1.0, 0, -1.12, 0, 'work', 'cook'); spot('kitchen', .1, 0, -1.05, 0, 'work', '')
lamp('panel', 13.1, 2.695, 22.0, 'kitchen', 1500, 3600, 5, shadow=True)
St.room = 'resto'
dining(13.5, 27.5, 90, 10, tw=3.9, table='wooden_table_02', chairs=['school_chair' if False else 'SchoolChair_01', 'chair_cafe', 'folding_wooden_stool', 'chair_cafe2'], seed=61, ccol='none')
with on('resto', 'W', 27.0):
    with obj('teashelf'): box('timber_dark', 0, 0, -.20, 1.7, .90, .36, .008); box('steel', 0, .90, -.20, 1.76, .03, .42, .004)
    things([('vintage_electric_kettle', -.6, -.2, 20), ('mugs', -.25, -.2, 0), ('mugs', .05, -.2, 90), ('wicker_basket_01', .5, -.2, 0)], .932); [spot('bar', x, 0, -.68, 0, 'stand' if i % 2 else 'lean', 'coffee beer water snack', (x, 1.2, 0)) for i, x in enumerate((-.65, -.2, .25, .7))]
zone('bar', 11.9, 12.7, -.1, 2.7, 26.0, 28.0, 'small')
[spot('resto', x, 0, z, r, 'stand', 'breakfast lunch dinner snack hang meeting') for x, z, r in ((12.3, 24.4, 60), (13.4, 24.5, 0), (12.4, 28.6, 80), (12.4, 29.4, 100), (13.4, 29.95, 180))]
with obj('restowall', col='none', shadow=False): sign('menu', 12.5, 1.75, 30.294, (0, 0, -1), .5); sign('tea', 11.906, 1.45, 27.0, (1, 0, 0), .4, 1); [sign('poster%d' % i, 11.906, 1.65, z, (1, 0, 0), .46, r) for i, z, r in ((2, 28.6, 1), (4, 29.2, -1))]
[lamp('shade', 13.4, 2.695, z, 'resto', 1000, 2550, 5, drop=.6, shadow=z < 27, s=.95) for z in (26.4, 28.6)]
finish_site()
V_ = [((XC, .85, 11.2), (XC, .9, 25)), ((XC, BS + 1.65, 24.6), (XC, 1.0, 9)), ((4.6, F + 1.65, 20.6), (-6.4, 0.4, 13)), ((-5.6, F + 1.65, 20.6), (7.0, .6, 14)), ((-3.0, 1.65, 1.9), (-1.6, 1.6, 10)), ((.8, B0 + 1.65, 9.2), (-6.4, 1.2, 4.6)), ((-3.4, B0 + 1.65, 4.6), (6.4, 1.0, 8.6)), ((6.7, 1.65, 14.9), (6.4, .8, 24)), ((6.8, BS + 1.65, 29.4), (-2, .8, 29.2)), ((-1.9, BS + 1.65, 28.6), (-7, .4, 32.6)), ((11.0, 1.65, 20.8), (11.0, 1.2, 30)), ((12.3, 1.65, 24.2), (13.8, .8, 29.4)), ((4.0, BS + 1.65, 31.0), (7, .5, 32.6)), ((-7.5, 1.7, -8), (.5, 4.0, 2)), ((21, 1.7, 7), (9, 2.6, 20)), ((4.0, B0 + 1.65, 6.0), (6.6, .7, 2.0)), ((-6.2, F + 1.65, 14.6), (-8, F + 1.2, 11.2)), ((9.8, 1.65, 28.8), (6.6, 1.0, 29.4))]
shots('manchester', V_)
looks(*[(s, m, *V_[i]) for s, m, i in (('work', 690, 0), ('doors', 1160, 0), ('doors', 1160, 1), ('doors', 1160, 2), ('doors', 1160, 3), ('doors', 1160, 4), ('doors', 1160, 5), ('doors', 1160, 6), ('work', 690, 7), ('doors', 1160, 8), ('doors', 1160, 9), ('work', 690, 10), ('doors', 1160, 11), ('doors', 1160, 12), ('work', 690, 13), ('doors', 1200, 13), ('work', 690, 14), ('doors', 1160, 16), ('show', 1290, 1))])
