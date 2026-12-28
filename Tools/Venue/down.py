"""Venue: the way down. The stairs from the courtyard, the foyer at their foot, and the public toilets."""
module('down'); F = RING; St.room = 'stairs'; view((-2, 1.65, 17.2), (5, -2.4, 17.2), 20)
rs, tr = 3 / 17, .28; Y0, Y1, SZ0, SZ1 = 0, 0, 16.2, 18.2; xa = -.6; xm = xa + 8 * tr; xb = xm + 1.2; xe = xb + 7 * tr      # first flight, landing, second flight
FP = [(4.8, 16.2), (9.6, 16.2), (9.6, 20.6), pol(10.4, -44)] + [pol(10.3, a) for a in np.linspace(-46, DOOR[1] + .2, 4)] + [pol(10.3, a) for a in np.linspace(DOOR[0] - .2, -67.2, 3)] + [(4.8, 18.2)]
def step_(m, x, y, n, dz):
    for i in range(n):
        xx = x + tr * i; yy = y - rs * (i + 1); quad(m, (xx, yy, SZ0), (xx, yy, SZ1), (xx, yy + rs, SZ1), (xx, yy + rs, SZ0), (1, 0, 0))
        if i < n - 1: plate(m, [(xx, SZ0), (xx + tr, SZ0), (xx + tr, SZ1), (xx, SZ1)], yy)
        box('worn_edge', xx - .022, yy + rs - .02, (SZ0 + SZ1) / 2, .045, .022, SZ1 - SZ0 - .02, .004); box('tape_y', xx - .055, yy + rs - .0002, (SZ0 + SZ1) / 2, .025, .0016, SZ1 - SZ0 - .1, 0)
with obj('stairs', layer='Ground'):
    plate('tile_red', [(-2.8, SZ0), (xa, SZ0), (xa, SZ1), (-2.8, SZ1)], 0); step_('conc_floor', xa, 0, 9, 1); plate('conc_floor', [(xm, SZ0), (xb, SZ0), (xb, SZ1), (xm, SZ1)], -9 * rs); step_('conc_floor', xb, -9 * rs, 8, 1)
    print('foot of the stairs at x', round(xe, 2))
    wall('cream_brick', None, (-2.8, 16.12), (6.22, 16.12), 0, 2.8, .16, [(.3, 2.0, 0, 2.15)], 'cream_paint'); wall('cream_brick', None, (xa, 16.12), (4.8, 16.12), F, 0, .16)
    wall(None, 'cream_brick', (-2.8, 18.28), (6.22, 18.28), F, 2.8, .16, [(7.6, 9.02, F, -.35)], 'cream_paint'); wall(None, 'cream_brick', (-2.88, 16.2), (-2.88, 18.2), 0, 2.8, .16); wall('cream_plaster', None, (6.14, 16.2), (6.14, 18.2), -.25, 2.8, .16)
    plate('ceil_white', [(-2.8, SZ0), (6.06, SZ0), (6.06, SZ1), (-2.8, SZ1)], 2.8, False); quad('cream_plaster', (4.8, -.35, 18.2), (6.06, -.35, 18.2), (6.06, -.25, 18.2), (4.8, -.25, 18.2), (0, 0, -1))
with obj('stair_fix', col='none'):
    for z in (16.27, 18.13): P = [(xa - .35, .95, z), (xa, .95, z), (xm, -9 * rs + .95, z), (xb, -9 * rs + .95, z), (xe, F + .95, z), (xe + .35, F + .95, z)]; tube('blk_metal', P, .021, 12, .08); [tube('blk_metal', [(x, y, z + (-.06 if z < 17 else .06)), (x, y, z)], .009, 7) for x, y in ((xa + .2, .80), (xm - .15, -.55), (xb + .2, -.80), (xe - .1, -1.95))]
    stick_wall((xa, SZ0), (4.8, SZ0), -.6, 1.9, 46, 1, seed=101, scr=8, clump=6); stick_wall((-2.6, SZ1), (4.6, SZ1), .2, 1.9, 40, -1, seed=102, scr=8, clump=5); [paper('poster%d' % (i % 8), x, y, SZ1, (0, 0, -1), .56, None, 0, 'posters', .003) for i, (x, y) in enumerate(((-2.1, 1.65), (-1.4, 1.65), (.3, .95), (1.1, .5), (2.4, .0), (3.6, -.8)))]
    conduit('galva', [(-2.7, 2.7, 16.23), (6.0, 2.7, 16.23)], .012); taped('evac', -2.798, 1.6, 17.1, (1, 0, 0), .3); paper('p_ears', 5.5, F + 1.7, SZ1 - .0, (0, 0, -1), .2, 0)
put('exit', -1.65, 2.42, 16.24, 180, col='none')
for x, y in ((-2.0, 1.95), (2.2, .75), (4.3, -.75)): put('bulkhead_stairs', x, y, 18.19, 0, col='none'); light('stair_%d' % x, 'point', x, y, 17.9, 'stairs', 700, 2700, 5.5)
leaf('salle_l', -2.5, 0, 16.12, 0, .845, 2.13, 'green_paint', 'port', -95, 'cream_paint', en='Hall', fr='Salle', start=1, extra=lambda s, w, h: stick_wall((0, -.0225), (w, -.0225), .4, 1.25, 8, -1, seed=103, clump=2)); leaf('salle_r', -.8, 0, 16.12, 0, -.845, 2.13, 'green_paint', 'port', 95, 'cream_paint', en='Hall', fr='Salle', start=1)
with obj('salle_frame', col='none'): frame('cream_paint', (-2.5, 16.12), (-.8, 16.12), 0, 2.15, .16)
for x, y, z, ry, p in ((-1.7, 0, 17.4, 160, 'stand'), (-2.4, 0, 17.0, 120, 'lean'), (2.0, -9 * rs, 16.75, 10, 'lean'), (2.5, -9 * rs, 17.6, 200, 'stand')): spot('stairs', x, y, z, ry, p)
zone('stairs', -2.8, 6.1, -3.1, 2.8, 16.2, 18.2, 'corridor')
print('stairs'); redraw()

# --------------------------------------------------------------- foyer
St.room = 'foyer'; view((5.2, F + 1.65, 17), (8.4, F + 1.3, 20.5), 18)
with obj('foyer', layer='Ground'):
    plate('tile_cement', FP, F); plate('conc_dark', FP, -.35, False); wall('blk_plaster', None, (4.8, 16.12), (9.6, 16.12), F, -.35, .16, [(2.55, 3.5, F, F + 2.1)], 'blk_paint'); wall('red_brick', None, (9.68, 16.2), (9.68, 20.6), F, -.35, .16); wall('blk_plaster', None, (9.6, 20.6), pol(10.4, -44), F, -.35, .02)
    cwall('blk_brick', 10.3, -67.4, -43.8, F, -.35, [(DOOR[0], DOOR[1], F, -.70)], 2, False, .3, 'blk_plaster'); quad('cream_brick', (4.8, F, 18.2), (4.8, F, 19.55), (4.8, -.35, 19.55), (4.8, -.35, 18.2), (1, 0, 0))
with obj('foy_fix', col='none'):
    stick_wall((9.6, 16.4), (9.6, 20.4), F + .8, F + 2.2, 60, 1, seed=111, scr=10, clump=5); [paper('poster%d' % ((i * 3 + 1) % 8), 9.6, F + 1.6, 17.0 + i * .75, (-1, 0, 0), .56, None, 0, 'posters', .004) for i in range(4)]; paper('p_both', 7.05, F + 1.75, 16.2, (0, 0, 1), .22, 0, 0); paper('evac', 5.6, F + 1.6, 16.2, (0, 0, 1), .36, 0, 0); paper('vest', 5.7, F + 2.2, 16.2, (0, 0, 1), .7, 0, 0)
    for z in (17.2, 19.2): ibeam('blk_metal', 4.8, z, 9.6, z, -.35, .16, .1)
    conduit('red_paint', [(5.2, -.55, 16.3), (5.2, -.55, 19.4)], .022); box('blk_paint', 5.6, F + 1.75, 16.24, 1.4, .08, .03, .004); [tube('blk_metal', [(5.0 + i * .17, F + 1.79, 16.25), (5.0 + i * .17, F + 1.76, 16.33), (5.0 + i * .17, F + 1.81, 16.35)], .007, 7, .02) for i in range(8)]
for x, z in ((6.2, 17.2), (8.4, 17.2), (8.0, 19.4)): put('batten_foyer', x, -.36, z, 0, col='none')
light('foy_a', 'point', 6.2, -.7, 17.4, 'foyer', 1000, 3900, 5.5); light('foy_b', 'point', 8.3, -.7, 18.7, 'foyer', 1000, 3900, 5.5)
for n, x, z, ry, col_ in (('metal_trash_can_0', 9.3, 16.55, 0, 'box'), ('painted_wooden_bench', 9.25, 18.6, 90, 'box'), ('korean_fire_extinguisher_01', 5.05, 19.2, -90, 'none'), ('ashbin', 4.98, 18.6, 0, 'box')): put(n, x, F, z, ry, col=col_)
for x, z, ry, p in ((5.6, 17.2, 60, 'stand'), (6.6, 17.0, 20, 'stand'), (8.9, 17.4, -60, 'lean'), (9.0, 18.4, -90, 'sit'), (9.0, 18.9, -90, 'sit'), (7.2, 18.8, 200, 'stand'), (8.3, 19.6, 215, 'stand'), (5.9, 18.9, 150, 'lean')): spot('stairs', x, F, z, ry, p, '' if p != 'sit' else '')
zone('stairs', 4.8, 9.6, F - .1, -.3, 16.2, 21.4, 'corridor')
print('foyer'); redraw()

# --------------------------------------------------------------- the toilets
St.room = 'wc'; x0, x1, z0, z1 = 3.2, 9.6, 11.0, 16.04; C = -.45; view((7.8, F + 1.65, 15.6), (5, F + 1, 11.5), 18)
with obj('wc', layer='Ground'): room_box(x0, x1, z0, z1, F, C, 'tile_metro', 'tile_floor', 'ceil_white', dict(N=[(7.35 - x0, 8.3 - x0, F, F + 2.1)]), reveal='cream_paint')
P = 1.45; xs = [3.2, 4.12, 5.04, 5.96]                                          # three cubicles against the far wall
with obj('cubs'):
    for x in xs[1:]: box('green_paint', x, F + .14, z0 + P / 2, .03, 1.96, P, .003); box('steel', x, F, z0 + P - .08, .03, .14, .03, .003)
    for a, b in zip(xs, xs[1:]): box('green_paint', a + .10, F + .14, z0 + P, .17 if a > 3.3 else .2, 1.96, .03, .003); box('green_paint', b - .045, F + .14, z0 + P, .06, 1.96, .03, .003)
    box('steel', (xs[0] + xs[-1]) / 2, F + 2.10, z0 + P, xs[-1] - xs[0], .03, .035, .003)
for i, (a, b) in enumerate(zip(xs, xs[1:])):
    m = (a + b) / 2; put('wc', m, F, z0 + .42, 180, col='box'); put('paperroll', a + .002 + (.0 if i == 0 else .015), F + .78, z0 + .95, -90, (.8, .8, .8), col='none')
    leaf('cub%d' % i, b - .075, F, z0 + P, 180, b - a - .075 - .185, 2.09, 'green_paint', 'cubicle', 82 if i != 1 else 0, en=['', "Out of order", ''][i], fr=['', 'Hors service', ''][i], lock='x' if i == 1 else 'wc_public', auto=False, extra=(lambda s, w, h, i=i: (stick_wall((.02, .0155), (w - .02, .0155), .5, 1.95, 16, 1, seed=120 + i, scr=11, clump=2, size=(.06, .11)), stick_wall((.02, -.0155), (w - .02, -.0155), .5, 1.95, 7, -1, seed=130 + i, scr=2, clump=2, size=(.06, .12)), i == 1 and paper('wcout', w * .5, 1.45, .0155, (0, 0, 1), .26, 3, 0, lift=.006))))
    if i != 1: put('switch', m, F + .8, z0 + .28, 180, (.01, .01, .01), col='none', kind='thing', args=dict(what='flush', en='Flush', fr='Tirer la chasse', sound='flush', rest=9))
    spot('wc_public', m, F, z0 + 1.05, 180, 'stand', 'toilet') if i != 1 else None
for i, x in enumerate((6.75, 7.5, 8.25, 9.0)):
    put('urinal', x, F + .42, z0 + .0, 180, col='box'); i < 3 and spot('wc_public', x, F, z0 + .62, 180, 'stand', 'toilet')
with obj('uri', col='none'): [box('glass_frost' if False else 'plast_grey', x, F + .75, z0 + .2, .02, .75, .40, .004) for x in (7.125, 7.875, 8.625)]
with obj('sinks'): box('terrazzo', x1 - .25, F + .80, 13.75, .50, .06, 2.7, .006); box('terrazzo', x1 - .01, F + .86, 13.75, .02, .12, 2.7, .003); [box('steel', x1 - .25, F, z, .06, .80, .06, .004) for z in (12.55, 14.95)]
for i, z in enumerate((12.85, 13.75, 14.65)):
    put('sink', x1 - .04, F + .885, z, 90, (.9, 1, .9), col='none'); put('tap', x1 - .10, F + .885, z, 90, col='none', kind='tap', args=dict(sound='tap', seconds=7, what='tap')); spot('wc_public', x1 - .78, F, z, 90, 'stand', 'wash_face', (x1, F + 1.5, z))
with obj('mirrors', col='none'):
    box('mirror', x1 - .008, F + 1.08, 13.75, .010, .85, 2.6, .001); stick_wall((x1 - .014, 12.5), (x1 - .014, 15.0), F + 1.08, F + 1.93, 26, 1, seed=141, scr=9, clump=3, size=(.05, .11))
    stick_wall((x0, 12.6), (x0, 15.9), F + .9, F + 2.3, 90, -1, seed=142, scr=34, clump=5); stick_wall((6.1, z0), (9.4, z0), F + 1.45, F + 2.35, 60, 1, seed=143, scr=22, clump=5); stick_wall((3.4, z1), (7.1, z1), F + .9, F + 2.3, 70, -1, seed=144, scr=26, clump=4); stick_wall((x0 + .001, z0 + .1), (x0 + .001, z0 + 1.4), F + .8, F + 2.0, 26, -1, seed=145, scr=14, clump=3); stick_wall((3.3, z0 + .001), (5.8, z0 + .001), F + 1.25, F + 2.1, 30, 1, seed=146, scr=14, clump=4)
    [stick_wall((x - .016, z0 + .1), (x - .016, z0 + 1.35), F + .5, F + 1.95, 22, 1, seed=int(150 + x), scr=12, clump=3) for x in xs[1:]]; [stick_wall((x + .016, z0 + .1), (x + .016, z0 + 1.35), F + .5, F + 1.95, 22, -1, seed=int(160 + x), scr=12, clump=3) for x in xs[1:]]
    for i, (m, r) in enumerate((('cream_paint', .055), ('galva', .02), ('red_paint', .022))): conduit(m, [(x0, C - .02 - r, z0 + .12 + i * .13), (x1, C - .02 - r, z0 + .12 + i * .13)], r, 1.6)
    tube('cream_paint', [(x0 + .1, C, z1 - .1), (x0 + .1, F, z1 - .1)], .055, 16)
put('dryer', 6.6, F + 1.22, z1 - .001, 0, col='none', kind='thing', args=dict(what='dryer', en='Hand dryer', fr='Sèche-mains', sound='dryer_sad', rest=6)); put('soap', x1 - .02, F + 1.22, 13.3, 90, col='none'); put('soap', x1 - .02, F + 1.22, 14.2, 90, col='none')
for n, x, y, z, ry in (('bin', 9.3, F, 15.6, 0), ('WetFloorSign_01', 5.5, F, 13.6, 25), ('plastic_broom', 3.4, F, 15.5, 90), ('multi_cleaner_5_litre', 3.4, F, 15.1, 90), ('plunger', 5.8, F, 11.3, 0), ('cup', 9.35, F + .86, 13.3, 0), ('can_dead', 9.4, F + .86, 14.35, 40), ('can_beer', 6.9, F + 1.25, z0 + .07, 0), ('cup', 7.55, F + 1.25, z0 + .07, 0), ('vent', 5.0, C - .22, z1 - .012, 0)): put(n, x, y, z, ry, col='none')
for x, z in ((4.9, 13.6), (7.8, 13.6)): put('batten_wc', x, C, z, 90, col='none'); light('wc_%d' % x, 'point', x, C - .22, z, 'wc', 1500, 4600, 6)
light('wc_cub', 'point', 4.6, C - .2, z0 + .8, 'wc', 420, 4600, 3); leaf('wc', 7.35, F, 16.08, 0, .95, 2.08, 'cream_paint', 'flush', 95, 'cream_paint', en='Toilets', fr='Toilettes', extra=lambda s, w, h: (paper('p_both', w * .5, 1.62, -.0225, (0, 0, -1), .2, 0, 0, lift=.004), stick_wall((0, .0225), (w, .0225), .5, 1.95, 22, 1, seed=171, scr=4, clump=4)))
with obj('wc_frame', col='none'): frame('blk_paint', (7.35, 16.08), (8.3, 16.08), F, 2.1, .16)
zone('wc_public', x0, x1, F - .1, C, z0, z1, 'small', .3); put('switch', 7.05, F + 1.2, z1 - .006, 0, col='none', kind='switch', args=dict(circuit='wc'))
finish(); write_mats()
snap('d0', (-2.2, 1.65, 17.3), (4.8, -2.2, 17.2), 17); snap('d1', (5.1, F + 1.65, 17.0), (8.4, F + 1.4, 21), 16); snap('d2', (8.0, F + 1.65, 15.6), (4.4, F + .9, 11.6), 16); snap('d3', (4.4, F + 1.65, 15.2), (9.4, F + 1.0, 12.4), 16)
