"""clubCANN, Stuttgart: a car workshop made into a hall where everything works and everything is labelled. Sectional doors for a front, a foyer with lockers, polished concrete, long lines of white light, black steel, a rubber floor. Two bars that only take cards. One car lift stayed: it holds the DJ. Catering is a glass box that hangs over the back of the hall, reached by a steel stair. In the dressing rooms a tablet on the wall controls the light; nobody knows how."""
view((.5, 1.65, 20), (.5, 2.4, 40), 20); X0, X1, FZ0, FZ1, HZ0, HZ1, XC, HY = -8.6, 9.6, 14.4, 18.6, 19.0, 45.6, .5, 6.6; ED, DK, GY = 37.6, 1.0, 3.4; CO, BS_, WH = 'fairface', 'blk_metal', 'p_white'
mats(dict(fairface=_t('concrete_wall_008', 2.4, (.92, .93, .95), (.05, .4)), polished=_t('concrete_floor_worn_001', 2.6, (.78, .79, .81), (.35, .75)), rubberf=_c((.040, .042, .046), (.18, .34)), clad=_t('box_profile_metal_sheet', 2.0, (.10, .10, .11), (.15, .5)), signal=_c((.92, .40, .02), (.3, .5)), liftyel=_c((.80, .52, .03), (.35, .6)), glassbox=dict(tint=[.70, .76, .76], smooth=[.96, .97], alpha='glass', opacity=.07), softblk=_c((.018, .018, .020), (.1, .3))))
def line(p, q_, circ, k=4000, w=.05, d=.03): beam(L(circ, k), p, q_, w, d, 0)
# ---- plan
room('foyer', X0, 4.2, FZ0, FZ1, 0, 3.8, dict(W=CO, E=CO, S=CO, N=CO), 'polished', 'fairface', None, None, .5, '', 'small', ev=.18)
room('wc_public', 4.4, X1, FZ0, FZ1, 0, 3.0, dict(W='signal', E='tile_white', S='tile_white', N='tile_white'), 'polished', 'ceil_white', None, None, .58, 'wc_public', 'small', .3, BS_)
room('hall', X0, X1, HZ0, HZ1, 0, HY, dict(W=CO, E=CO, S=CO, N='blk_plaster'), 'rubberf', 'charcoal', None, None, .34, '', 'hall', ev=.05)
room('kitchen', 3.7, 9.5, 19.2, 21.4, GY, 6.1, dict(W=WH, E='tile_white', S='tile_white', N=WH), 'lino_grey', 'ceil_white', None, None, .64, 'kitchen', 'small', ev=.2)
room('resto', 3.7, 9.5, 21.6, 26.2, GY, 6.1, dict(W=None, E=CO, S=WH, N=None), 'parquet', 'ceil_white', None, None, .5, 'resto', 'small', ev=.15)
# ---- plan: the annex
room('load', 10.4, 14.1, 32.4, 40.2, 0, 3.2, dict(W=CO, E=WH, S=CO, N=WH), 'polished', 'ceil_white', None, None, .56, 'stairs', 'corridor', ev=.15)
room('wc_back', 11.6, 14.1, 40.4, 41.7, 0, 2.6, 'tile_white', 'polished', 'ceil_white', None, None, .62, 'wc_back', 'small', .8)
room('shower', 11.6, 14.1, 41.9, 43.65, 0, 2.6, dict(W='tile_long', E=WH, S='tile_white', N='tile_white'), 'polished', 'ceil_white', None, None, .62, 'shower', 'small', .8); room('shower2', 11.6, 14.1, 43.85, HZ1, 0, 2.6, dict(W='tile_long', E=WH, S='tile_white', N='tile_white'), 'polished', 'ceil_white', None, None, .62, 'shower', 'small', .8)
room('corridor', 14.3, 15.7, 32.4, HZ1, 0, 2.8, dict(W=WH, E=WH, S=WH, N='signal'), 'polished', 'ceil_white', None, None, .6, 'corridor', 'corridor', ev=.16)
room('office', 15.9, 19.6, 32.4, 35.2, 0, 2.8, WH, 'polished', 'ceil_white', None, None, .6, 'office', 'small', .3, ev=.18)
room('dressing', 15.9, 19.6, 35.4, 40.4, 0, 2.8, dict(W=WH, E=WH, S=CO, N=CO), 'parquet', 'ceil_white', None, None, .55, 'dressing', 'small', .4, ev=.18)
room('dressing2', 15.9, 19.6, 40.6, HZ1, 0, 2.8, dict(W=WH, E=WH, S=CO, N=CO), 'parquet', 'ceil_white', None, None, .55, 'dressing2', 'small', .3, ev=.18)
for a in (('z', 14, -9, 10, -.15, 8.0, -1, 'front'), ('x', -9, 14, 46, -.15, 8.0, -1, 'side'), ('x', 10, 14, 32, -.15, 8.0, 1, 'side'), ('x', 10, 32, 46, 3.7, 8.0, 1, 'side'), ('z', 46, -9, 10, -.15, 8.0, 1, 'side'), ('z', 32, 10, 20, -.15, 3.7, -1, 'annex'), ('x', 20, 32, 46, -.15, 3.7, 1, 'annex'), ('z', 46, 10, 20, -.15, 3.7, 1, 'annex')): outer(CO, *a)
def tag(item, side=1, w_=.30): return lambda s, w, h: sign(item, s * w / 2, 1.6, .023 * side, (0, 0, side), w_)
door('public', 'z', 14.2, -3.0, 2.2, 2.6, 0, 'softblk', double=True, into=-1, style='port', back='softblk', en='clubCANN', fr='clubCANN', trim=BS_, room='outside')
hole('z', 18.8, -1.0, 3.2, 0, 2.7, 'hole', BS_, step='polished'); door('wc', 'x', 4.3, 16.6, 1.0, 2.1, 0, 'signal', into=1, hinge=1, en='Toilets', fr='Toilettes', trim=BS_, room='foyer', extra=lambda s, w, h: sign('wc', s * w / 2, 1.6, -.022, (0, 0, -1), .44))
door('load', 'z', 32.2, 12.0, 2.2, 2.6, 0, 'softblk', double=True, into=-1, style='fire', back='softblk', en='Load-in', fr='Chargement', trim=BS_, room='outside'); door('loadin', 'x', 10.0, 33.9, 1.6, 2.4, 0, 'softblk', double=True, into=-1, style='fire', back='softblk', en='Hall', fr='Salle', trim=BS_, room='load', start=1)
door('stage', 'x', 10.0, 39.0, 1.9, 2.1, DK, 'softblk', double=True, into=-1, style='fire', back='softblk', en='Stage', fr='Scène', trim=BS_, room='load', start=1); door('backstage', 'z', 32.2, 15.0, 1.05, 2.2, 0, 'signal', into=1, hinge=1, back='signal', en='Artists', fr='Artistes', trim=BS_, room='outside', extra=lambda s, w, h: sign('private', s * w / 2, 1.6, -.02, (0, 0, -1), .3))
hole('x', 14.2, 33.7, 1.3, 0, 2.3, 'hole', BS_, step='polished'); hole('x', 15.8, 33.2, 1.1, .9, 2.2, 'hole', BS_, step=BS_)
for n_, c_, z_, it_, sd, hi in (('office', 15.8, 34.5, 'office', -1, 0), ('dressing', 15.8, 36.4, 'dress1', -1, 0), ('dressing2', 15.8, 41.6, 'dress2', -1, 0), ('shower', 14.2, 42.8, 'shower', 1, 1), ('shower2', 14.2, 44.7, 'shower', 1, 1)): door(n_, 'x', c_, z_, .88, 2.1, 0, 'softblk', into=-sd, hinge=hi, lock=None if n_ == 'office' else n_, start=1 if n_ == 'office' else 0, room='corridor', trim=BS_, en='Production' if n_ == 'office' else '', fr='Production' if n_ == 'office' else '', extra=tag(it_, sd))
door('wc_back', 'x', 14.2, 41.05, .84, 2.1, 0, 'softblk', into=-1, hinge=1, lock='wc_back', room='corridor', trim=BS_, extra=lambda s, w, h: paper('p_both', s * w / 2, 1.6, .023, (0, 0, 1), .15, 0)); hole('z', 21.5, 5.4, 2.2, GY + 1.02, GY + 2.0, 'hole', BS_, step='steel'); hole('z', 21.5, 8.7, .95, GY, GY + 2.1, 'hole', BS_, step='steel')
for x, w in ((-6.9, 3.0), (.75, 3.0)): window('z', 14.2, x, w, .10, 3.3, BS_, 4, 4, 'glass', .9, sill=BS_, reveal=BS_, bar=.05)
window('z', 14.2, 7.0, 3.6, 2.0, 2.8, BS_, 5, 1, 'glass_frost', .8, sill=BS_, reveal=BS_, bar=.05)
for x in (-6.9, -3.0, .75, 4.6): window('z', 14.2, x, 3.0, 5.0, 6.4, BS_, 4, 1, 'glass_dirty', .5 if x in (-3.0, 4.6) else 0, sill=BS_, fake=True)
for z, w in ((33.8, 1.9), (37.9, 3.2), (43.1, 3.2)): window('x', 19.8, z, w, .75, 2.35, BS_, max(2, round(w)), 1, 'glass', .95, sill=BS_, reveal=WH)
for z in (21.8, 24.6): window('x', 9.8, z if z > 22 else 23.9, 2.6, GY + .85, GY + 2.2, BS_, 3, 1, 'glass', .8, sill=BS_, reveal=CO) if z > 22 else None
raise_walls(); trims(); windows(); print('walls'); redraw()
# ================================================================ outside: four workshop doors and a name
flat_roof((-9, 10, 14, 46), 8.0, CO, 'conc', .4, .35, BS_); flat_roof((10, 20, 32, 46), 3.7, CO, 'conc', .3, .3, BS_); St.room = 'outside'
with obj('front_dress', room='outside', col='none'):
    box('clad', .5, 3.55, 13.93, 19.1, 1.25, .14, .004); box('clad', .5, 6.65, 13.93, 19.1, 1.75, .14, .004); box(BS_, .5, 3.45, 13.90, 19.2, .10, .24, .004); box(BS_, .5, 8.32, 13.92, 19.3, .12, .30, .004); [box(BS_, x, 0, 13.94, .22, 3.5, .12, .004) for x in (-8.6, -5.1, -1.2, 2.55, 4.85, 9.2)]
    [box(BS_, x, y, 13.985, 3.0, .05, .05, 0) for x in (-6.9, .75) for y in (.10, .90, 1.70, 2.50)]; [box('liftyel', x, 0, 13.55, .14, .95, .14, .03) for x in (-5.2, -4.35, -1.65, 2.6)]
    for x in (4.6,): box(BS_, x + 2.4, .0, 13.96, 3.9, 1.9, .06, .003); [box('clad', x + 2.4, .05 + i * .46, 13.92, 3.8, .43, .03, .004) for i in range(4)]
with obj('lightline', room='sign', col='none', shadow=False): line((-9.0, 3.50, 13.76), (10.0, 3.50, 13.76), 'sign', 5200, .03, .03); line((10.06, 3.50, 13.8), (10.06, 3.50, 31.9), 'sign', 5200, .03, .03)
with obj('name', room='sign', col='none'):
    with at(5.6, 7.05, 13.84): letters('clubCANN', 'archivo', .92, 'L.sign.5400', .08, 'softblk')
[light('line', 'point', x, 3.3, 13.2, 'sign', 700, 5200, 6, room='sign') for x in (-6.5, -1.0, 4.5)]; light('name', 'point', 5.6, 7.4, 12.6, 'sign', 1200, 5400, 7, room='sign'); sign('hausnr', 3.0 + .7, 2.0, 13.995, (0, 0, -1), .5)
with at(12.0, 3.05, 32.0): walllamp('bulkhead', 0, 0, 'court', 3400, 4000, 9, out=.6)
with at(15.0, 2.6, 32.0): walllamp('bulkhead', 0, 0, 'court', 1100, 4000, 6, out=.4)
with obj('annexdress', room='outside', col='none'): [box('liftyel', x, 0, 31.75, .14, .95, .14, .03) for x in (10.7, 13.3)]; box('clad', 15, 2.95, 31.94, 10.1, .78, .12, .004)
sign('tor2', 12.0, 3.33, 31.872, (0, 0, -1), .9); sign('tor3', 15.0, 3.33, 31.872, (0, 0, -1), .9); sign('tor1', -3.0, 4.15, 13.852, (0, 0, -1), 1.5); print('outside'); redraw()
# ================================================================ the foyer with the lockers
view((-3, 1.65, 14.9), (0, 1.5, 19), 12); St.room = 'foyer'
with obj('lockers', col='box'):                                                  # 72 of them, numbered, all working
    for bank, (x0, n) in enumerate(((-8.2, 6), (1.0, 4))):
        for i in range(n):
            x = x0 + .25 + i * .5; box('softblk', x, .10, 18.33, .49, 1.98, .52, .006)
            for j in range(4): box('signal' if (i * 3 + j * 5 + bank) % 11 == 0 else 'fairface', x, .13 + j * .485, 18.06, .45, .455, .018, .006)
        box(BS_, x0 + n * .25, 0, 18.36, n * .5, .10, .44, .003)
with obj('lockerdress', col='none', shadow=False):
    for bank, (x0, n) in enumerate(((-8.2, 6), (1.0, 4))):
        for i in range(n):
            for j in range(4): x = x0 + .25 + i * .5; y = .13 + j * .485; box('dark_grey', x + .15, y + .20, 18.047, .07, .10, .012, .002); box('L.gear.%d' % (2 if (i * 7 + j * 3) % 5 else 1), x + .15, y + .275, 18.040, .012, .008, .004, 0)
[sign('num%d' % (i + 1), x0 + .25 + i * .5 - .06 - (0 if b else 0), .13 + 3 * .485 + .30, 18.049, (0, 0, -1), .11) for b, x0 in ((0, -8.2),) for i in range(6)]; sign('schloss', -5.0 + .55, 1.7, FZ1 - .006, (0, 0, -1), .42); zone('box', .0, 4.2, -.1, 3.6, FZ0, 16.6, 'small')
with on('foyer', 'S', 2.6 + .4): box_set('box', 1.5, desk='kit_table' if False else 'foldtable', z=-1.0)
sign('big_kasse', 4.194, 2.9, 15.4, (-1, 0, 0), 1.7); sign('big_wc', 4.194, 2.75, 17.6, (-1, 0, 0), .9); sign('big_halle', -1.0, 3.18, FZ1 - .006, (0, 0, -1), 2.6)
with on('foyer', 'W', 16.65): merch_set(2.6, lampy=2.5)
zone('merch', X0, -5.8, -.1, 3.6, FZ0, 18.0, 'small'); sign('big_merch', X0 + .006, 3.05, 16.4, (1, 0, 0), 2.0)
with obj('foyerlines', col='none', shadow=False): line((-8.0, 3.78, 15.4), (3.6, 3.78, 17.6), 'foyer'); line((-8.0, 3.78, 17.4), (3.6, 3.78, 15.4), 'foyer'); line((3.6, 3.78, 17.6), (4.19, 3.70, 17.72), 'foyer')
for x, z, sh in ((-6.0, 16.4, 0), (-2.2, 16.5, 1), (1.8, 16.5, 0)): light('foyerline', 'point', x, 3.3, z, 'foyer', 1200, 4000, 6.5, shadow=bool(sh))
put('exit', -3.0, 2.75, 14.46, 180, room='foyer', col='none'); put('extinguisher', -1.55, 0, 14.65, 180, room='foyer', col='none'); sign('l_loescher', -1.55, 1.0, 14.406, (0, 0, 1), .26); guards(-3.0, 14.0, -1, 2.8); sign('evac', -.95, 1.6, 14.406, (0, 0, 1), .001)
St.room = 'wc_public'
with on('wc_public', 'N', 7.2): [stall((i - 2) * .98, .98, 1.5, 'softblk', 2.1, 'wc_public', True, i == 3, 0, 1810 + i, i == 4) for i in range(5)]
with on('wc_public', 'E', 15.6): basins(0, 3, .7)
with on('wc_public', 'S', 7.0): urinals(0, 3, .72)
with obj('wclines', col='none', shadow=False): line((4.8, 2.985, 16.2), (9.2, 2.985, 16.2), 'wc')
[light('wc', 'point', x, 2.5, 16.0, 'wc', 1300, 4000, 5.5) for x in (5.8, 8.2)]; print('foyer'); redraw()
# ================================================================ the hall
view((.5, 1.65, 20), (.5, 2.4, 40), 20); St.room = 'hall'
with obj('steelroof', col='none'): [ibeam(BS_, X0, z, X1, z, HY - .01, .42, .20) for z in np.arange(21.4, 45, 4.2)]; [box(BS_, x + s * .12, 0, z, .22, HY - .4, .22, .003) for s, x in ((1, X0), (-1, X1)) for z in np.arange(21.4, 36, 4.2) if not (x > 0 and z < 34)]
with obj('halllines', col='none', shadow=False): [line((x, HY - .50, 20.2), (x, HY - .50, 35.6), 'hall_house', 4000, .045, .03) for x in (-5.4, -1.4, 2.6)]
with obj('halllinebody', col='none'): [box(BS_, x, HY - .485, 27.9, .09, .06, 15.6, .003) for x in (-5.4, -1.4, 2.6)]; [hang(BS_, x, z, HY - .43, HY - .05) for x in (-5.4, -1.4, 2.6) for z in (21.4, 25.6, 29.8, 34.0)]
for x, z, sh in ((-5.4, 22.6, 0), (-1.4, 25.2, 1), (2.6, 29.0, 0), (-5.4, 29.4, 0), (-1.4, 33.2, 0), (2.6, 34.2, 1)): light('hallline', 'point', x, HY - .9, z, 'hall_house', 760, 4000, 8, shadow=bool(sh))
with obj('floormarks', col='none', shadow=False): box('tape_yellow', 8.0, .0015, 31.0, .08, .003, 8.0, 0); [box('tape_yellow', 7.2 + i * .0, .0015, 34.95 - .0, 1.6, .003, .08, 0) for i in range(1)]
sign('big_bar1', X0 + .006, 3.3, 28.4, (1, 0, 0), 2.6); sign('big_buehne', X1 - .006, 4.9, 34.0, (-1, 0, 0), 3.6); sign('big_bar2', X1 - .006 - .0, 2.85, 25.2, (-1, 0, 0), .001); sign('big_ausgang', -1.0, 3.25, HZ0 + .006, (0, 0, 1), 2.4)
with on('hall', 'W', 28.4): bar_set(6.2, CO, 'softblk', back='shelves', backmat='softblk', pend=None, taps=4, workers=4, n=9, k=3600, seed=201, foot='chrome', panel=None, h=1.1, lum=700)
with on('hall', 'E', 22.9): bar_set(4.6, CO, 'softblk', back='shelves', backmat='softblk', pend=None, taps=2, workers=2, n=5, k=3600, seed=207, foot='chrome', panel=None, h=1.1, lum=650)
with obj('barlines', col='none', shadow=False): line((X0 + 2.0, 2.62, 25.3), (X0 + 2.0, 2.62, 31.5), 'hallbar', 3600, .03, .03); line((X1 - 2.0, 3.0, 20.6), (X1 - 2.0, 3.0, 25.2), 'hallbar', 3600, .03, .03); [hang(BS_, X0 + 2.0, z, 2.64, HY) for z in (25.6, 28.4, 31.2)]
zone('hallbar', X0, -5.4, -.1, 3.6, 25.0, 31.8, 'hall'); zone('hallbar', 6.0, X1, -.1, 3.1, 20.4, 25.6, 'hall'); [sign('nurkarte', *p, .46) for p in ((X0 + .006, 2.0, 32.4, (1, 0, 0)), (X1 - .006, 1.7, 25.9, (-1, 0, 0)))]
with at(-6.0, 0, 21.9):                                                          # the lift
    with obj('carlift', col='box'): [box('liftyel', s * 1.55, 0, 0, .34, 2.9, .42, .012) for s in (-1, 1)]; box('blk_ply', 0, 1.12, 0, 2.5, .07, 1.7, .006)
    with obj('liftdress', col='none'):
        [box('softblk', s * 1.36, .25, 0, .06, 2.5, .22, .002) for s in (-1, 1)]; [box('liftyel', s * 1.32, 1.0, 0, .30, .34, .40, .01) for s in (-1, 1)]; [beam('liftyel', (s * 1.28, 1.06, e * .12), (s * .55, 1.06, e * .72), .11, .10, .006) for s in (-1, 1) for e in (-1, 1)]; [cyl('softblk', s * .55, 1.06, e * .72, .07, .06, 16, .004) for s in (-1, 1) for e in (-1, 1)]; box('liftyel', 0, 2.88, 0, 3.4, .12, .30, .008); box('dark_grey', 1.78, 1.2, -.05, .14, .34, .22, .006); [box('L.gear.%d' % c, 1.855, y, -.05, .006, .03, .03, 0) for c, y in ((1, 1.44), (2, 1.36))]; [box('softblk' if i % 2 else 'liftyel', 0 - 1.1 + i * .22, 1.045, -.86, .22, .075, .012, 0) for i in range(11)]
    put('case_low', -.45, 1.19, -.35, 0, room='hall', col='none'); put('case_low', .45, 1.19, -.35, 0, room='hall', col='none'); things([('laptop_mail', .5, -.38, 180), ('cardreader', .02, -.4, 0)], 1.19 + size('case_low')[1])

with at(-6.45, 1.19 + size('case_low')[1], 21.55):                               # two decks and a mixer
    with obj('djdesk', col='none'):
        for x in (-.27, .27): box('softblk', x, 0, 0, .32, .075, .36, .008); cyl('dark_grey', x, .075, .02, .125, .012, 34, .003); cyl('chrome', x, .087, .02, .03, .006, 20, .002); box('L.gear.%d' % (3 if x < 0 else 4), x, .076, -.15, .20, .003, .05, 0)
        box('softblk', 0, 0, 0, .20, .08, .36, .006); [cyl('chrome', -.06 + (i % 3) * .06, .08, -.12 + (i // 3) * .05, .011, .016, 12, .002) for i in range(12)]; [box('p_white', -.05 + i * .05, .08, .12, .012, .012, .03, .002) for i in range(3)]; [box('L.gear.%d' % (1 + i % 2), .085, .081, -.10 + i * .03, .008, .002, .018, 0) for i in range(7)]
sign('lift', -6.0, 1.75, HZ0 + .006, (0, 0, 1), .56); sign('liftband', -6.0, 2.94, 22.056, (0, 0, 1), 1.5)
stage_set(XC, ED, 9.6, 6.2, DK, 0, 3.9, HY - .45, mon=-1, pa=5.85, rear=43.6, stick=2, front='softblk', truss=10.2, legs=True, bright=1.45)
with at(XC - .6, 0, 28.8): foh_set(3.8, 2.1, .2, None)
zone('foh', -2.2, 2.0, -.1, 3.6, 27.4, 30.2, 'hall')
with obj('wingdeck', room='wings', layer='Ground', col='mesh'):
    for a, b in ((X0, -4.3), (5.3, X1)): plate('blk_ply', [(a, ED), (b, ED), (b, HZ1), (a, HZ1)], DK); quad('softblk', (a, 0, ED + .02), (b, 0, ED + .02), (b, DK, ED + .02), (a, DK, ED + .02), (0, 0, -1))
    plate('blk_ply', [(-4.3, 43.78), (5.3, 43.78), (5.3, HZ1), (-4.3, HZ1)], DK)
with at(-7.6, 0, ED - 5 * .29): stair(1.2, 5, DK / 5, .29, 'grating', side='softblk', nose='tape_yellow', rails=(1,), rail=BS_)
with at(8.6, 0, ED - 5 * .29): stair(1.2, 5, DK / 5, .29, 'grating', side='softblk', nose='tape_yellow', rails=(-1,), rail=BS_)
with obj('blacks', room='wings', col='none'): [curtain('velvet', (a, ED + .1), (b, ED + .1), DK + .02, 5.7, .2, .055, 6 + k, 8) for k, (a, b) in enumerate(((-6.9, -4.35), (5.35, 7.9)))]; [tube(BS_, [(a, 5.73, ED + .1), (b, 5.73, ED + .1)], .022, 10) for a, b in ((X0, -4.3), (5.3, X1))]
for i in range(9): put('barrier', XC - 4.0 + i, 0, ED - 1.2, 0, room='hall')
# the glass box
with obj('glassfloor', layer='Ground', col='none'): plate('softblk', [(3.5, HZ0), (X1, HZ0), (X1, 26.4), (3.5, 26.4)], GY - .30, False); [quad('softblk', a, b, (b[0], GY + .02, b[2]), (a[0], GY + .02, a[2]), n) for a, b, n in (((3.5, GY - .30, HZ0), (3.5, GY - .30, 26.4), (-1, 0, 0)), ((3.5, GY - .30, 26.4), (X1, GY - .30, 26.4), (0, 0, 1)))]; plate('softblk', [(3.5, HZ0), (X1, HZ0), (X1, 26.4), (3.5, 26.4)], 6.38); quad('softblk', (3.5, 6.1, HZ0), (3.5, 6.1, 26.4), (3.5, 6.38, 26.4), (3.5, 6.38, HZ0), (-1, 0, 0)); quad('softblk', (3.5, 6.1, 26.4), (X1, 6.1, 26.4), (X1, 6.38, 26.4), (3.5, 6.38, 26.4), (0, 0, 1)); quad('softblk', (3.5, GY, HZ0), (3.5, GY, 21.5), (3.5, 6.1, 21.5), (3.5, 6.1, HZ0), (-1, 0, 0)); plate('ceil_white', [(3.5, 21.5), (3.7, 21.5), (3.7, 26.4), (3.5, 26.4)], 6.1, False); plate('ceil_white', [(3.5, 26.2), (X1, 26.2), (X1, 26.4), (3.5, 26.4)], 6.1, False)
with obj('glasspanes', room='resto', col='box', shadow=False): box('glassbox', 3.58, GY, 23.95, .02, 2.7, 4.9, 0); box('glassbox', 5.85, GY, 26.32, 4.5, 2.7, .02, 0)
with obj('glassframe', room='resto', col='none'): [box(BS_, 3.58, GY, z, .07, 2.7, .07, .003) for z in np.linspace(21.53, 26.33, 5)]; [box(BS_, x, GY, 26.32, .07, 2.7, .07, .003) for x in (4.75, 5.95, 7.1, 8.12, 9.42)]; [box(BS_, 3.58, y, 23.95, .07, .06, 4.9, .003) for y in (GY, 6.03)]; box(BS_, 5.85, GY, 26.32, 4.6, .06, .07, .003); box(BS_, 6.5, 6.03, 26.32, 5.8, .06, .07, .003); box(BS_, 8.77, GY + 2.15, 26.32, 1.3, .06, .07, .003); box(BS_, 6.5, GY + 1.0, 26.27, 0, 0, 0, 0) if False else None; [tube(BS_, [(4.0 + .0, GY + 1.02, 26.24), (8.1, GY + 1.02, 26.24)], .018, 8), tube(BS_, [(3.66, GY + 1.02, 21.6), (3.66, GY + 1.02, 26.2)], .018, 8)]
with obj('glasspost', col='box'): [box(BS_, x, 0, z, .16, GY - .3, .16, .003) for x, z in ((3.6, 26.3), (3.6, 21.4))]
with at(8.8, 0, 27.5 + 18 * .27 - .0, 180): stair(1.3, 18, GY / 18, .27, 'grating', nose='tape_yellow', rails=(1,), rail=BS_, closed=False)
with obj('boxlanding', layer='Ground', col='mesh'): plate('grating', [(8.13, 26.2), (X1, 26.2), (X1, 27.52), (8.13, 27.52)], GY); plate('softblk', [(8.13, 26.4), (X1, 26.4), (X1, 27.52), (8.13, 27.52)], GY - .1, False); quad('softblk', (8.13, GY - .1, 26.4), (8.13, GY - .1, 27.52), (8.13, GY, 27.52), (8.13, GY, 26.4), (-1, 0, 0))
with obj('boxlandrail', col='mesh'): railing(BS_, [(8.17, 26.45), (8.17, 27.5)], GY, 1.0, 'rails', .6)
with obj('stairbeams', col='none'): [beam(BS_, (x, .04, 27.5 + 18 * .27), (x, GY - .02, 27.5), .03, .24) for x in (8.13, 9.47)]
sign('l_treppe', X1 - .006, 1.7, 32.85, (-1, 0, 0), .5)
print('glass box'); redraw()
for i, (x, z) in enumerate(((-2.6, 24.4), (1.2, 24.6), (6.2, 28.4), (-4.4, 33.4), (6.4, 31.6))):                # high tables of steel, numbered
    with obj('hightable', col='box'): cyl('softblk', x, 0, z, .26, .02, 26, .004); cyl(BS_, x, .02, z, .035, 1.06, 14, 0); cyl('fairface', x, 1.08, z, .34, .035, 30, .006)
    sign('num%d' % (i + 1), x, 1.118, z + .16, (0, 1, 0), .10); put(['pint', 'can_beer', 'cup', 'pint', 'beer'][i], x + .1, 1.118, z - .08, 0, room='hall', col='none')
put('exit', .95, 2.82, HZ0 + .06, 180, room='hall', col='none'); put('extinguisher', 1.2, 0, HZ0 + .25, 180, room='hall', col='none'); sign('l_loescher', 1.2, 1.0, HZ0 + .006, (0, 0, 1), .26); sign('ears', 2.2, 1.7, HZ0 + .006, (0, 0, 1), .5); [sign('poster%d' % i, x, 1.75, HZ0 + .006, (0, 0, 1), .5, 0) for i, x in ((1, -3.6), (4, 3.0))]; mess([(-4, 6, 24, 35)], 4)
lk = (XC, DK, 41); q = random.Random(71)
for x, z in ((1.0, 21.4), (-1.6, 21.8), (2.8, 22.8), (-3.4, 23.4), (4.6, 24.0), (-.6, 24.0), (4.4, 26.6), (-3.6, 27.2), (3.6, 28.0), (5.4, 29.8), (-3.6, 30.4), (3.2, 30.4)): spot('tiers', x, 0, z, q.uniform(-8, 8), 'stand', '', lk)
for x, z, ry in ((-2.0, 24.5, -20), (1.8, 24.7, -20), (5.6, 28.5, 20)): spot('tiers', x, 0, z, ry, 'lean', '', lk)
pit_spots(-4.6, 5.8, 31.6, 35.6, 20, 0, lk); zone('pit', X0, 8.1, -.2, HY, 31.0, ED, 'hall'); zone('tiers', X0, 8.1, -.2, 3.0, HZ0, 31.0, 'hall'); zone('tiers', X0, 3.4, 3.0, HY, HZ0, 31.0, 'hall')
crowd((-4.4, 5.4, 32.8, 36.0, 0, True, 0), (-5.4, 6.6, 30.6, 32.8, 0, False, .3), (-5.0, -2.6, 24.8, 30.6, 0, False, .5), (2.4, 5.8, 21.6, 30.6, 0, False, .5), (-3.4, 2.4, 20.4, 26.8, 0, False, .8)); Plan.site.update(crowdDoor=[-1.0, 0, 19.7], echo='hall')
for z in (23.6, 28.4, 33.2):
    for x in (-3.4, .6, 4.8): (x > 4 and z < 27) or put(relit('batten_x', 'hall_work', 4600), x, HY - .45, z, 90, room='hall', col='none')
    light('hall_work', 'point', 0, 5.4, z, 'hall_work', 8000, 4600, 13)
light('hall_work_s', 'spot', 0, 6.0, 29.4, 'hall_work', 15000, 4600, 16, (0, -1, .03), angle=150, inner=90, shadow=True)
Plan.sees['foyer'] = ['hall']; Plan.sees['hall'] = ['foyer', 'resto', 'wings', 'load']; Plan.sees['resto'] = ['hall', 'kitchen', 'wings', 'stage']; Plan.sees['kitchen'] = ['resto', 'hall']; Plan.sees['load'] = ['hall', 'wings', 'corridor']; Plan.sees['corridor'] = ['load', 'office']; Plan.sees['office'] = ['corridor']
for x, z, ry, p in ((6.0, 39.4, 262, 'stand'), (6.4, 41.2, 250, 'lean'), (8.4, 43.4, 235, 'stand'), (-5.1, 42.2, 100, 'stand'), (-6.8, 43.4, 110, 'lean'), (6.2, 43.2, 240, 'stand')): spot('wings', x, DK, z, ry, p, '', (XC, DK, 41))
zone('wings', X0, -4.3, -.1, HY, ED, HZ1, 'hall'); zone('wings', 5.3, X1, -.1, HY, ED, HZ1, 'hall')
with at(0, DK, 0): cases([('case_cube', -8.0, 39.4, 0, 2), ('case_cube', -8.0, 40.3, 0, 2), ('case_long', -7.9, 42.0, 90, 1), ('case_cube', 9.0, 45.0, 0, 2)], 'wings')
for x, z in ((7.6, 41.6), (-6.4, 41.4)): light('wing', 'point', x, 3.0, z, 'running', 130, 6000, 6, room='wings', colour=(.12, .25, 1)); light('wing_work', 'point', x, 4.6, z, 'stage_work', 2200, 4600, 8, room='wings')
print('hall'); redraw()
# ================================================================ dinner over the hall
view((4.2, 5.05, 25.6), (8, 4.2, 22), 10); St.room = 'kitchen'
with on('kitchen', 'S', 6.9): kitchen_line(5.0, True, True, 67, 'steel')
lamp('panel', 6.6, 6.095, 20.3, 'kitchen', 2200, 3900, 5.5, shadow=True); sign('l_kueche', 7.4, GY + 2.25, 21.606, (0, 0, 1), .8)
St.room = 'resto'
with at(0, GY, 0):
    dining(5.9, 24.55, 0, 10, tw=3.8, table='wooden_table_02', chairs=['eames'], seed=81, ccol='none')
[spot('resto', x, GY, z, r, 'stand', 'breakfast lunch dinner snack hang meeting') for x, z, r in ((4.0, 23.0, 270), (4.05, 25.7, 330), (8.6, 25.4, 260), (7.4, 22.6, 200), (9.0, 24.4, 270))]; [spot('bar', x, GY, 22.15, 180, 'stand', 'coffee beer water snack', (x, GY + 1.1, 21.5)) for x in (4.6, 5.3, 6.0)]
with on('resto', 'E', 22.6):
    with obj('coffeepoint'): box('softblk', 0, 0, -.22, 1.3, .92, .40, .006); box('fairface', 0, .92, -.23, 1.34, .035, .46, .004)
    things([('vintage_electric_kettle', -.4, -.2, 20), ('mugs', -.05, -.2, 0), ('mugs', .25, -.2, 90)], .957); spot('bar', 0, 0, -.72, 0, 'stand', 'coffee beer water snack', (0, 1.2, 0))
zone('bar', 4.0, 9.5, GY - .1, 6.1, 21.6, 22.95, 'small')
with obj('boxlines', col='none', shadow=False): line((4.2, 6.08, 24.55), (8.6, 6.08, 24.55), 'resto', 3200, .05, .02)
light('boxline', 'point', 5.2, 5.6, 24.5, 'resto', 1100, 3200, 5.5, shadow=True); light('boxline', 'point', 7.8, 5.6, 24.2, 'resto', 900, 3200, 5.5); sign('menu', 9.494, GY + 1.75, 25.6, (-1, 0, 0), .46); sign('l_glas', 4.35, GY + 1.55, 26.305, (0, 0, -1), .40)
print('catering'); redraw()
# ================================================================ the annex: labelled
view((15, 1.65, 33), (15, 1.3, 45), 16); St.room = 'load'
with at(12.25, 0, 34.5): ramp(3.6, DK, 3.3, 'polished', side=WH, rails=(1,), rail=BS_)
with obj('platform', layer='Ground', col='mesh'): plate('polished', [(10.4, 37.8), (14.1, 37.8), (14.1, 40.2), (10.4, 40.2)], DK)
with obj('loadlines', col='none', shadow=False): line((11.2, 3.185, 32.8), (11.2, 3.185, 39.8), 'stairs', 4400); line((13.2, 3.185, 32.8), (13.2, 3.185, 39.8), 'stairs', 4400)
light('loadline', 'point', 12.2, 2.8, 34.2, 'stairs', 2200, 4400, 7, shadow=True); light('loadline', 'point', 12.2, 2.9, 38.4, 'stairs', 1700, 4400, 6); sign('big_rampe', 14.094, 2.1, 36.0, (-1, 0, 0), 1.6)
[spot('stairs', x, y, z, r, p) for x, y, z, r, p in ((11.0, 0, 33.0, 30, 'stand'), (13.6, 0, 34.2, 270, 'lean'), (12.0, DK * .5, 36.15, 180, 'stand'), (13.6, DK, 39.7, 230, 'stand'), (11.2, 0, 30.8, 160, 'stand'), (13.4, 0, 30.6, 200, 'lean'))]; zone('stairs', 10.0, 14.2, -.2, 3.2, 29.4, 32.3, 'court')
St.room = 'corridor'
with obj('corlines', col='none', shadow=False): line((14.55, 2.785, 32.8), (14.55, 2.785, 45.2), 'corridor', 4000); box('signal', 14.9 + .1, .0015, 39.0, .10, .003, 12.6, 0)
for z in (33.8, 37.6, 41.4, 44.6): light('corline', 'point', 14.9, 2.4, z, 'corridor', 620, 4000, 5.5, shadow=z in (37.6,))
with obj('corsigns', col='none', shadow=False): sign('day', 14.306, 1.65, 35.0, (1, 0, 0), .22); sign('wifi', 14.306, 1.65, 35.35, (1, 0, 0), .22); sign('evac', 14.306, 1.65, 36.0, (1, 0, 0), .34); sign('l_wand', 14.306, 1.65, 37.6, (1, 0, 0), .30); sign('big_stage', 14.306, 2.3, 39.2, (1, 0, 0), 1.8); sign('l_ende', 15.0, 1.75, HZ1 - .006, (0, 0, -1), .5); [sign('poster%d' % i, 15.694, 1.65, z, (-1, 0, 0), .46, 0) for i, z in ((3, 38.4), (0, 39.0), (5, 43.6))]; sign('l_licht', 15.694, 1.35, 35.35, (-1, 0, 0), .16)
for x, z, ry, p in ((14.55, 32.9 + .4, 60, 'stand'), (15.45, 37.4, 270, 'lean'), (14.55, 38.6, 90, 'lean'), (15.45, 40.2, 270, 'lean'), (14.6, 39.9, 90, 'stand'), (15.4, 44.6, 250, 'stand')): spot('corridor', x, 0, z, ry, p)
St.room = 'office'
with obj('officeglass', col='none'): box('glassbox', 15.8, .9, 33.2, .012, 1.3, 1.1, 0); [box(BS_, 15.8, .9, z, .05, 1.3, .04, .002) for z in (32.67, 33.73)]
with on('office', 'E', 33.8): office_set(2.0, 71, board=False)
with on('office', 'S', 17.4): put('kit_table', 0, 0, -.37, 0, (1.1, 1, 1), col='box'); things([('laptop_mail', -.3, -.38, 0), ('clipboard', .3, -.4, 12), ('mug', .55, -.3, 0)], .91)
[spot('office', x, 0, z, r, 'stand') for x, z, r in ((16.6, 34.6, 60), (17.4, 33.55, 190), (17.9, 34.9, 190))]; lamp('panel', 17.75, 2.795, 33.8, 'office', 1700, 4000, 5, shadow=True)
def tablet(r_, side, u):
    """The tablet that controls the light."""
    with on(r_, side, u):
        with obj('tablet', col='none', shadow=False): box('softblk', 0, 1.36, -.012, .30, .21, .022, .008); [box('L.gear.%d' % c, -.09 + i * .06, 1.41 + .05 * (i % 2), -.0245, .042, .03, .002, 0) for i, c in enumerate((3, 2, 4, 1))]
        sign('tablet', 0, 1.62, -.004, (0, 0, -1), .30, 1)
St.room = 'dressing'; tablet('dressing', 'W', 37.35)
with on('dressing', 'E', 37.9): sofa('sofa_03', 0, -.52, 0, 3)
with on('dressing', 'N', 17.9): mirror_table(0, 2.7, 2)
with on('dressing', 'S', 18.0): sofa('sofa_02', 0, -.44, 0, 2)
with on('dressing', 'W', 39.3): snack_table(0, 1.4, seed=107)
with obj('ctable', col='box'): box('fairface', 17.9, .34, 37.8, .9, .05, .9, .006); [box(BS_, 17.9 + a * .4, 0, 37.8 + b * .4, .04, .34, .04, .002) for a in (-1, 1) for b in (-1, 1)]
coffee_mess(17.9, 37.8, .392, 221, 5, .25)
for x, z, ry, o in ((16.85, 39.0, -90, 'snack water beer coffee'), (16.85, 39.6, -90, 'water beer snack coffee'), (16.6, 37.5, 270, ''), (17.2, 36.7, 60, 'warmup stretch call_home')): spot('dressing', x, 0, z, ry, 'stand', o)
with obj('dlines', col='none', shadow=False): line((16.3, 2.785, 36.2), (19.2, 2.785, 39.6), 'dressing', 3200, .05, .02)
light('dline', 'point', 17.6, 2.4, 37.8, 'dressing', 1500, 3200, 6, shadow=True)
St.room = 'dressing2'; tablet('dressing2', 'W', 42.55)
with on('dressing2', 'E', 43.1): sofa('sofa_03', 0, -.52, 0, 3, 'dressing2')
with on('dressing2', 'N', 17.9): mirror_table(0, 2.4, 2, 'dressing2', place='dressing2')
with on('dressing2', 'W', 44.4): hooks(0, 6, 1.7, .18, [('towel_hung', 1), ('shirt_grey', 3), ('towel_hung_b', 4)], BS_)
put('fridge_small', 19.2, 0, 40.95, 180, room='dressing2'); [spot('dressing2', x, 0, z, r, 'stand', o) for x, z, r, o in ((18.7, 41.6, 150, 'water beer'), (16.8, 42.7, 270, ''), (17.0, 44.0, 60, ''))]
with obj('d2lines', col='none', shadow=False): line((16.3, 2.785, 44.8), (19.2, 2.785, 41.4), 'dressing2', 3200, .05, .02)
light('d2line', 'point', 17.6, 2.4, 43.0, 'dressing2', 1400, 3200, 6, shadow=True)
St.room = 'wc_back'
with on('wc_back', 'W', 41.05): put('wc', 0, 0, -.34, 0, col='box'); spot('wc_back', 0, 0, -.98, 0, 'stand', 'toilet')
with on('wc_back', 'S', 13.2): put('sink', 0, .86, 0, 0, (.7, 1, .7)); put('tap', 0, .86, -.05, 0, (.8, .8, .8), col='none', kind='tap', args=dict(sound='tap', seconds=6, what='tap')); spot('wc_back', 0, 0, -.60, 0, 'stand', 'wash_face')
lamp('panel', 12.9, 2.595, 41.05, 'wc_back', 900, 3900, 4)
for i, (r_, z) in enumerate((('shower', 42.8), ('shower2', 44.7))):
    St.room = r_
    with on(r_, 'W', z): shower_set(0, 1.2, 1.0, 'curtain', 'cloth_white')
    with on(r_, 'N', 13.2): hooks(0, 4, 1.65, .2, [('towel_hung', 1), ('towel_hung_b', 2)], BS_)
    sign('l_wasser', 12.55 + .4, 1.75, (41.906, 43.856)[i], (0, 0, 1), .26); put(relit('bulkhead_x', 'shower', 3800), 12.9, 2.59, z, 0, 1, room=r_, col='none', rx=-90); light(r_, 'point', 12.9, 2.2, z, 'shower', 900, 3800, 4, room=r_)
finish_site()
V_ = [((XC, 1.65, 20.4), (XC, 2.6, 40)), ((XC, DK + 1.65, 41.2), (.5, 2.6, 19)), ((-6.0, 1.65, 34.6), (7, 3.4, 22)), ((6.8, 1.65, 34.6), (-8, 1.6, 24)), ((-2.4, 1.65, 25.4), (-7, 1.6, 20.6)), ((4.3, GY + 1.65, 22.2), (3.0, 2.0, 38)), ((9.1, GY + 1.65, 25.8), (4.4, GY + .8, 22)), ((-4.6, 1.65, 15.0), (2, 1.5, 18.6)), ((2.0, 1.65, 17.4), (-8, 1.4, 16)), ((15.0, 1.65, 32.8), (15.0, 1.3, 45)), ((16.3, 1.65, 35.8), (19.2, .8, 39.8)), ((16.3, 1.65, 41.0), (19.2, .8, 45)), ((13.7, 1.65, 32.8), (11.0, 1.4, 39.6)), ((8.6, 1.65, 34.6), (8.9, 3.4, 26.4)), ((-7.5, 1.7, 2), (2, 4.0, 14)), ((30, 1.7, 21), (13, 2.6, 33)), ((5.0, 1.65, 14.9), (9.2, .9, 18.2)), ((16.5, 1.65, 34.9), (19.2, 1.0, 32.9))]
shots('stuttgart', V_)
looks(*[(s, m, *V_[i]) for s, m, i in (('work', 690, 0), ('doors', 1160, 0), ('doors', 1160, 1), ('doors', 1160, 2), ('doors', 1160, 3), ('doors', 1160, 4), ('doors', 1160, 5), ('doors', 1160, 6), ('doors', 1160, 7), ('doors', 1160, 8), ('work', 690, 9), ('doors', 1160, 10), ('doors', 1160, 11), ('work', 690, 12), ('work', 690, 14), ('doors', 1200, 14), ('work', 690, 15), ('doors', 1160, 13), ('show', 1290, 1))])
