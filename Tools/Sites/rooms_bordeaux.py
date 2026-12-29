"""L'Heretic Club, Bordeaux: a wine cellar under a street of pale stone. The bar at street level is no wider than a corridor; a straight stair and a spiral go down into two barrel vaults, black with candle smoke, which somebody knocked into one at the far end and holds up with steel. Barrel ends are the tables, candles stand in bottles, and in the crown of one vault hangs an iron ring that nobody can explain. Upstairs behind the bar: one dressing room, a landing with a sofa, one ring to cook on, an office in a cupboard and a shower the size of a coffin."""
view((.5, -1.75, 12), (.5, -2.2, 30), 18); X0, X1, Z0_, Z1_, XC, F, CE, SPR = -5.6, 6.6, 8.0, 33.4, .5, -3.4, -.2, -1.2; ZE, DK = 21.2, -2.9; VA, VB = (X0, .15), (.85, X1); LS, SO, SB, FL = 'limestone', 'limestone_sooty', 'stone_brown', 'slabs'; Plan.deep = -3.7
mats(dict(stone_brown=_t('white_sandstone_bricks', 2.2, (.58, .50, .40), (0, .4)), slabs=_t('white_sandstone_bricks', 3.4, (.40, .36, .31), (.1, .5)), oxblood=_c((.24, .045, .04), (.3, .6)), glass_green=_c((.03, .10, .045), (.7, .95)), wax=_c((.86, .80, .64), (.3, .5)), oldcork=_t('hessian_230', .5, (.92, .72, .50), (0, .25))))
with part('candle_x'):                                                           # a candle in a bottle that has had many
    lathe('glass_green', [(0, 0), (.037, .002), (.038, .02), (.038, .17), (.030, .205), (.0145, .235), (.0145, .285), (.017, .287), (.017, .30), (.012, .302)], 0, 0, 0, 16); lathe('wax', [(.012, .296), (.021, .29), (.023, .25), (.018, .235), (.0105, .30), (.0105, .372), (0, .374)], 0, 0, 0, 14); [tube('wax', [(.019 * math.cos(a), .29, .019 * math.sin(a)), (.026 * math.cos(a), .235, .026 * math.sin(a)), (.040 * math.cos(a), .20 - d, .040 * math.sin(a))], .0045, 6, .01) for a, d in ((.3, .04), (1.9, .09), (3.2, .02), (4.9, .07))]; lathe(L('x', 1900), [(0, .378), (.0058, .388), (.0045, .402), (0, .420)], 0, 0, 0, 8)
def candle(x, y, z, circ='hall_house', lm=0, room=None, rng=3.2):
    put(relit('candle_x', circ, 1900), x, y, z, 40 * x, 1, room=room or St.room, col='none'); lm and light('candle', 'point', x, y + .46, z, circ, lm, 1900, rng, room=room or St.room)
# ---- plan: under the ground
room('hall', X0, X1, Z0_, Z1_, F, CE, dict(W=SB, E=SB, S=SB, N=SO), FL, None, None, None, .4, '', 'low', ev=.04, top=True)
room('shop', X0, -.7, 3.4, 7.8, F, -.32, dict(W=SB, E=LS, S=SB, N=SB), FL, 'charcoal', None, None, .35, '', 'small', ev=.08)
room('wc_public', -.5, 4.7, 5.1, 7.8, F, -.32, dict(W='tile_white', E='tile_white', S='tile_white', N=LS), 'tile_floor', 'ceil_white', None, None, .5, 'wc_public', 'small', .3, 'timber_dark')
room('passage', 4.9, X1, 5.1, 7.8, F, -.32, dict(W=SB, E=SB, S=SB, N=SB), FL, 'charcoal', None, None, .35, '', 'corridor', ev=.06)
room('stairhall', -.8, X1, 3.4, 4.9, F, 3.2, dict(W=LS, E=LS, S=LS, N=LS), FL, 'white_plaster', None, None, .5, '', 'corridor', ev=.12)
# ---- plan: the street floor
room('foyer', X0, -1.0, 3.4, 18.6, 0, 3.2, dict(W=LS, E='oxblood', S=LS, N='oxblood'), None, 'boards', 'timber_dark', None, .42, '', 'small', ev=.14)
room('loadin', 4.9, X1, 10.9, 17.35, CE, 2.9, dict(W=SB, E=LS, S=LS, N=SB), None, 'boards', None, None, .4, '', 'corridor', ev=.1)
CR = 'p_cream'
room('corridor', 5.2, X1, 17.7, 26.9, 0, 2.8, dict(W=CR, E=LS, S=CR, N=CR), 'tile_red', 'ceil_white', None, ('oxblood', 1.2), .55, 'corridor', 'corridor', ev=.15)
room('office', 2.8, 5.0, 17.9, 19.6, 0, 2.6, CR, 'planks', 'ceil_white', None, None, .6, 'office', 'small', .3, ev=.1)
room('kitchen', 2.6, 5.0, 19.8, 21.7, 0, 2.6, dict(W='tile_white', E=CR, S='tile_white', N='tile_white'), 'tile_red', 'ceil_white', None, None, .6, 'kitchen', 'small', ev=.15)
room('dressing', .2, 5.0, 21.9, 25.7, 0, 2.8, dict(W=LS, E=CR, S='oxblood', N=CR), 'planks', 'boards_white', None, None, .45, 'dressing', 'small', .4, ev=.16)
room('dressing2', .8, 5.0, 25.9, 28.6, 0, 2.8, dict(W=LS, E=CR, S=CR, N=CR), 'planks', 'boards_white', None, None, .48, 'dressing2', 'small', .2, ev=.14)
room('wc_back', .8, 2.3, 28.8, 30.6, 0, 2.5, 'tile_white', 'tile_floor', 'ceil_white', None, None, .6, 'wc_back', 'small', .8)
room('shower', 2.5, 3.5, 28.8, 30.8, 0, 2.3, 'tile_white', 'tile_floor', 'ceil_white', None, None, .6, 'shower', 'small', .8)
room('corridor', 5.3, X1, 27.1, 31.4, CE, 2.8, dict(W=CR, E=LS, S=CR, N=CR), None, 'ceil_white', None, None, .45, 'corridor', 'corridor', ev=.12, name='corridor_b')
outer(LS, 'z', 3, -6, 7, -.15, 9, -1, 'front'); outer(LS, 'x', -6, 3, 34, -.15, 9, -1, 'side'); outer(LS, 'x', 7, 3, 34, -.15, 9, 1, 'side'); outer(LS, 'z', 34, -6, 7, -.15, 9, 1, 'side')
def tag(item, side=1, w_=.26): return lambda s, w, h: sign(item, s * w / 2, 1.6, .023 * side, (0, 0, side), w_)
door('public', 'z', 3.2, -3.0, 1.6, 2.4, 0, 'oxblood', double=True, into=-1, maker=pleaf, back='oxblood', en="L'Heretic", fr="L'Heretic", trim=LS, room='outside')
hole('x', -.9, 4.15, 1.3, 0, 2.35, 'hole', LS, arch=.3, step='planks'); hole('z', 5.0, 5.75, 1.45, F, F + 2.25, 'hole', LS, arch=.25, step=FL); hole('z', 7.9, 5.75, 1.45, F, F + 2.12, 'hole', LS, arch=.25, step=FL); hole('z', 7.9, -2.9, 3.0, F, F + 2.3, 'hole', LS, arch=.35, step=FL)
door('wc', 'x', 4.8, 7.1, .92, 2.0, F, 'oxblood', into=-1, hinge=1, en='Toilets', fr='Toilettes', trim='timber_dark', room='passage', maker=pleaf, extra=lambda s, w, h: sign('wc', s * w / 2, 1.58, .022, (0, 0, 1), .38))
door('load', 'x', 6.8, 12.0, 1.6, 2.4, 0, 'timber_dark', double=True, into=1, maker=pleaf, back='iron', en='Load-in', fr='Chargement', trim=LS, room='outside')
door('backstage', 'x', 6.8, 22.0, 1.0, 2.15, 0, 'oxblood', into=1, hinge=1, maker=pleaf, back=CR, en='Artists', fr='Artistes', trim=LS, room='outside')
door('stage', 'z', 27.0, 5.95, .98, 2.1, 0, 'dark_grey', into=-1, hinge=1, style='fire', back='oxblood', en='Stage', fr='Scène', trim='iron', room='corridor', start=1)
door('office', 'x', 5.1, 18.7, .82, 2.02, 0, 'timber_dark', into=-1, hinge=0, room='corridor', trim='timber_dark', en='Production', fr='Production', start=1, extra=tag('office', 1)); hole('x', 5.1, 20.75, .9, 0, 2.1, 'hole', 'timber_dark', step='tile_red'); hole('x', 5.1, 26.4, .86, 0, 2.1, 'hole', 'timber_dark', step='planks')
door('dressing', 'x', 5.1, 25.0, .88, 2.05, 0, 'timber_dark', into=-1, hinge=1, maker=pleaf, lock='dressing', room='corridor', trim='timber_dark', extra=tag('dress1', 1)); hole('x', 5.1, 23.1, 1.3, 1.15, 2.1, 'hole', 'timber_dark', step='timber_dark')
door('wc_back', 'z', 28.7, 1.55, .8, 2.02, 0, CR, into=1, hinge=1, lock='wc_back', room='dressing2', trim='timber_dark', extra=lambda s, w, h: paper('p_both', s * w / 2, 1.6, -.023, (0, 0, -1), .15, 0)); door('shower', 'z', 28.7, 3.0, .76, 2.0, 0, CR, into=-1, hinge=1, lock='shower', room='dressing2', trim='timber_dark', extra=lambda s, w, h: sign('shower', s * w / 2, 1.6, -.023, (0, 0, -1), .26))
WX = (-4.35, -1.0, 2.3, 5.3)
window('z', 3.2, -4.95, .85, .9, 2.6, 'white_paint', 2, 3, 'glass', .8, sill=LS, reveal=LS, arch=.14)
for x in (1.0, 3.2, 5.4): window('z', 3.2, x, 1.15, .9, 2.6, 'white_paint', 2, 3, 'glass', .8, sill=LS, reveal=LS, arch=.14)
for x in WX: window('z', 3.2, x, 1.2, 4.35, 6.75, 'white_paint', 2, 4, 'glass_dirty', .5 if x in (-1.0, 5.3) else 0, sill=LS, fake=True, arch=.14); window('z', 3.2, x, 1.0, 7.45, 8.45, 'white_paint', 2, 2, 'glass_dirty', .4 if x == 2.3 else 0, sill=LS, fake=True)
for z in (19.6, 24.6): window('x', 6.8, z, .95, 1.0, 2.2, 'white_paint', 2, 2, 'glass', .9, sill=LS, reveal=LS)
for z, l in ((8.0, 0), (15.0, .4), (19.6, 0), (24.6, .4), (29.6, 0)): window('x', 6.8, z, 1.0, 4.6, 6.2, 'white_paint', 2, 3, 'glass_dirty', l, sill=LS, fake=True)
raise_walls(); trims(); windows(); print('walls'); redraw()
# ================================================================ outside: the pale house with faces on it
pitched_roof((-6, 7, 3, 34), 9.0, 10.7, 'slate', .3, 'z', LS); St.room = 'outside'
with obj('front_dress', room='outside', col='none'):
    for y in (.30, .72, 1.14, 1.56, 1.98, 2.40, 2.82, 3.24):                     # banded stone round the ground floor
        for a, b in ((-6.04, -5.45), (-4.45, -3.88), (-2.12, .36), (1.64, 2.56), (3.84, 4.76), (6.04, 7.04)): box(LS, (a + b) / 2, y, 2.965, b - a, .37, .07, .012)
    moulding(LS, [(0, 0), (.06, .02), (.10, .10), (.22, .14), (.24, .26), (0, .30)], [(7.04, 3.0), (-6.04, 3.0)], 3.72, False, 1); box(LS, .5, 3.74, 2.93, 13.1, .24, .16, .02); box(LS, .5, 6.98, 2.95, 13.1, .16, .12, .015); box(LS, .5, 8.74, 2.86, 13.3, .34, .32, .03); box(LS, .5, -.15, 2.94, 13.06, .40, .14, .012)
    [box(LS, .5 + s * 6.32, 3.98, 2.96, .42, 4.8, .08, .006) for s in (-1, 1)]; [(box(LS, x + s * .74, 4.3, 2.965, .20, 2.55, .07, .008)) for x in WX for s in (-1, 1)]; [box(LS, x, 6.80, 2.93, 1.74, .13, .16, .02) for x in WX]; [box(LS, x, 9.0, 3.10, .46, 1.0, .40, .02) for x in (-5.77, .5, 6.77)]; [box(LS, (a + b) / 2, 9.0, 3.05, b - a, .16, .28, .01) or box(LS, (a + b) / 2, 9.76, 3.05, b - a, .14, .34, .02) for a, b in ((-5.54, .27), (.73, 6.54))]
    [lathe(LS, [(.05, 0), (.075, .02), (.04, .08), (.085, .24), (.085, .32), (.04, .50), (.075, .57), (.05, .60)], x, 9.16, 3.05, 12) for x in list(np.arange(-5.3, .2, .30)) + list(np.arange(.95, 6.5, .30))]
    for x in WX:                                                                  # iron balconies
        box(LS, x, 4.12, 2.72, 1.72, .10, .62, .015); [box(LS, x + s * .62, 3.90, 2.80, .16, .24, .42, .04) for s in (-1, 1)]; tube('blk_metal', [(x - .82, 5.16, 3.0), (x - .82, 5.16, 2.45), (x + .82, 5.16, 2.45), (x + .82, 5.16, 3.0)], .018, 10, .05); tube('blk_metal', [(x - .82, 4.30, 3.0), (x - .82, 4.30, 2.45), (x + .82, 4.30, 2.45), (x + .82, 4.30, 3.0)], .011, 8, .05)
        for i in range(9): u = x - .80 + i * .2; tube('blk_metal', [(u, 4.22, 2.45), (u + .05, 4.45, 2.42), (u - .05, 4.75, 2.40), (u, 5.16, 2.45)], .008, 6, .08)
        [lathe('blk_metal', [(0, -.045), (.045, 0), (0, .045)], x + s * .4, 4.72, 2.415, 10, 'z') for s in (-1, 0, 1)]
    for x in (1.0, 3.2, 5.4): box('void', x, .06, 2.985, .7, .34, .02, 0); [box('blk_metal', x - .3 + i * .1, .06, 2.955, .018, .34, .018, .002) for i in range(7)]      # the cellar's breathing holes
    [tube('zinc', [(x, 8.7, 2.90), (x, 0, 2.90)], .05, 12) for x in (-5.95, 6.95)]; box(LS, -3.0, .0, 2.80, 1.9, .06, .5, .015) if False else None
for x, y, s in ((-3.0, 2.62, 1.0), (1.0, 2.70, .62), (3.2, 2.70, .62), (5.4, 2.70, .62)): put('marble_bust_01', x, y, 2.90, 0, s, room='outside', col='none')
with obj('name', room='sign', col='none'):
    with at(-3.0, 3.44, 2.72): letters("L'HERETIC", 'abril', .34, 'L.sign.2300', .05, 'blk_metal')
light('letters', 'point', -3.0, 3.3, 2.1, 'sign', 900, 2300, 5.5, room='sign'); put('wooden_lantern_01', -4.05, 2.02, 2.72, 0, .8, room='outside', col='none') if False else None
with at(-2.0, 2.45, 2.93): walllamp('bulkhead', 0, 0, 'court', 700, 2400, 5, out=.4)
with at(7.0, 2.9, 12.0, -90): walllamp('bulkhead', 0, 0, 'court', 3000, 3200, 9, out=.6)
with at(7.0, 2.6, 22.0, -90): walllamp('bulkhead', 0, 0, 'court', 1500, 2700, 7, out=.5)
with obj('eastdress', room='outside', col='none'): box(LS, 7.03, 3.74, 18.5, .12, .24, 31, .01); box(LS, 7.03, 8.74, 18.5, .22, .34, 31, .01); [box(LS, 7.03, -.12, z, .10, 8.9, .5, .006) for z in (3.3, 33.7)]; [tube('zinc', [(7.08, 8.7, z), (7.08, 0, z)], .05, 12) for z in (9.6, 27.4)]; sign('gare', 7.012, 1.7, 10.4, (1, 0, 0), .42)
print('outside'); redraw()
# ================================================================ the vaults
view((-2.4, -1.75, 9), (1, -2.2, 26), 18); St.room = 'hall'; HV = CE - SPR; RV = ((VA[1] - VA[0]) ** 2 / 4 + HV * HV) / (2 * HV)
def vy(x, v): m = (v[0] + v[1]) / 2; return CE - RV + math.sqrt(max(0, RV * RV - (x - m) ** 2))
def barrel(mat, z0, z1, v, u0=None, u1=None, n=18):
    """A length of vault, or the part of it between two lines."""
    u0 = v[0] if u0 is None else u0; u1 = v[1] if u1 is None else u1; m = (v[0] + v[1]) / 2; V, N, U, T = [], [], [], []
    for i, x in enumerate(np.linspace(u0, u1, n + 1)):
        y = vy(x, v); d = np.array([m - x, CE - RV - y]); d /= np.linalg.norm(d)
        for z in (z0, z1): V.append((x, y, z)); N.append((d[0], d[1], 0)); U.append((z, (x - v[0]) * 1.06))
        if i: j = i * 2; T += [[j - 2, j - 1, j + 1], [j - 2, j + 1, j]]
    St.geo.add(mat, V, N, U, T)
def lune(mat, z, u0, u1, v, top, s, n=10): xs = np.linspace(u0, u1, n + 1); [quad(mat, (a, vy(a, v), z), (b, vy(b, v), z), (b, top, z), (a, top, z), (0, 0, s)) for a, b in zip(xs, xs[1:])]
SW = (X0, -3.3, 9.05, 11.35); LW = (4.9, X1, 13.1, 17.35); ARCH = ((8.0, 11.7), (12.7, 16.1), (17.1, 20.5)); PIER = ((11.7, 12.7), (16.1, 17.1), (20.5, 21.2))
with obj('vaults', layer='Ground', col='none'):
    barrel(SO, Z0_, SW[2], VA); barrel(SO, SW[2], SW[3], VA, SW[1], VA[1]); barrel(SO, SW[3], ZE, VA); barrel(SO, Z0_, LW[2], VB); barrel(SO, LW[2], LW[3], VB, VB[0], LW[0]); barrel(SO, LW[3], ZE, VB); [arch_over(SO, 'z', ZE, 1, *v, SPR, CE, CE + .001, 18) for v in (VA, VB)]
with obj('wells', col='none'):
    lune(LS, SW[2], SW[0], SW[1], VA, 0, 1); lune(LS, SW[3], SW[0], SW[1], VA, 0, -1); quad(LS, (SW[1], vy(SW[1], VA), SW[2]), (SW[1], vy(SW[1], VA), SW[3]), (SW[1], 0, SW[3]), (SW[1], 0, SW[2]), (-1, 0, 0)); quad(LS, (X0, CE, SW[2]), (X0, CE, SW[3]), (X0, 0, SW[3]), (X0, 0, SW[2]), (1, 0, 0))
    lune(SB, LW[3], LW[0], LW[1], VB, CE, -1); quad(SB, (LW[0], vy(LW[0], VB), LW[2]), (LW[0], vy(LW[0], VB), LW[3]), (LW[0], CE, LW[3]), (LW[0], CE, LW[2]), (1, 0, 0))
with obj('arcade', col='none'):                                                  # the wall that was between them
    for a, b in ARCH: [arch_over(SB, 'x', x, s, a, b, F + 1.55, F + 2.18, SPR, 14) for x, s in ((.15, -1), (.85, 1))]; soffit(SO, 'x', .15, .85, a, b, F + 1.55, F + 2.18, 14)
with obj('piers', col='box'): [box(SB, .5, F, (a + b) / 2, .70, SPR - F, b - a, .01) for a, b in PIER]
with obj('pierdress', col='none'): [(box(LS, .5, F, (a + b) / 2, .80, .22, b - a + .10, .02), box(LS, .5, F + 1.45, (a + b) / 2, .80, .10, b - a + .10, .015)) for a, b in PIER]
ZB = [21.6 + 1.1 * i for i in range(11)] + [Z1_]
with obj('jackarches', layer='Ground', col='none'):                              # small vaults of brick between steel, where the old ones came down
    plate('charcoal', [(X0, ZE), (X1, ZE), (X1, 21.6), (X0, 21.6)], CE - .02, False); [soffit('brick_cellar_dark', 'x', X0, 5.2 if 27.0 < u < 31.4 else X1, u, w, CE - .19, CE - .04, 6) for u, w in zip(ZB, ZB[1:])]; plate('charcoal', [(5.2, 31.4), (X1, 31.4), (X1, 31.5), (5.2, 31.5)], CE - .02, False); quad(CR, (5.3, CE - .2, 27.1), (5.3, CE - .2, 31.4), (5.3, CE, 31.4), (5.3, CE, 27.1), (1, 0, 0)); quad('charcoal', (5.2, CE - .2, 27.1), (5.2, CE - .2, 31.4), (5.2, CE, 31.4), (5.2, CE, 27.1), (-1, 0, 0))
with obj('steel', col='none'):
    ibeam('iron', X0, 21.42, X1, 21.42, CE - .02, .42, .26); [ibeam('iron', X0, z, 5.2 if 27.0 < z < 31.4 else X1, z, CE - .12, .20, .11) for z in ZB[1:-1]]; [box('iron', x, F, 21.42, .20, 2.78, .20, .006) for x in (X0 + .11, X1 - .11)]; [box('iron', x, F, 21.42, .36, .03, .36, .004) for x in (X0 + .18, X1 - .18)]; box('iron', .5, SPR, 21.42, .30, .58, .30, .006); box('iron', .5, F, 21.36, .22, 2.2, .20, .004)
with obj('ring', col='none'):                                                    # the ring
    cx, cz = 3.725, 19.4; lathe('corten_dark', [(0, 0), (.09, 0), (.085, -.02), (.03, -.045), (0, -.05)][::-1], cx, CE - .002, cz, 14); tube('corten_dark', [(cx + .035 * math.cos(a), CE - .075 + .035 * math.sin(a), cz) for a in np.linspace(0, 2 * math.pi, 13)], .011, 8, 0); tube('corten_dark', [(cx, CE - .235 + .135 * math.cos(a), cz + .135 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 25)], .016, 10, 0)
print('vaults'); redraw()
# ---- the ways down
with obj('barfloor', room='foyer', layer='Ground', col='mesh'):
    for a, b, c, d in ((X0, -1.0, 3.4, SW[2]), (SW[1], -1.0, SW[2], SW[3]), (X0, -1.0, SW[3], 18.6)): plate('planks', [(a, c), (b, c), (b, d), (a, d)], 0)
with obj('wellrail', room='foyer', col='mesh'): railing('blk_metal', [(X0 + .04, SW[2] - .05), (SW[1] + .05, SW[2] - .05), (SW[1] + .05, 10.05)], 0, 1.02, 'bars', 1.3); railing('blk_metal', [(SW[1] + .05, 11.05), (SW[1] + .05, SW[3] + .05), (X0 + .04, SW[3] + .05)], 0, 1.02, 'bars', 1.3)
with at(-4.42, F, 10.2):
    with obj('spiral', room='foyer', layer='Ground', col='mesh'): spiral(1.05, 18, -F / 18, 0, 360, 'blk_metal', 'brass')
with obj('spiraltop', room='foyer', layer='Ground', col='mesh'): plate('grating', [(-4.37, 10.2), (SW[1], 10.2), (SW[1], 11.05), (-4.37, 11.05)], 0); plate('blk_metal', [(-4.37, 10.2), (SW[1], 10.2), (SW[1], 11.05), (-4.37, 11.05)], -.05, False); quad('blk_metal', (-4.37, -.05, 10.2), (SW[1], -.05, 10.2), (SW[1], 0, 10.2), (-4.37, 0, 10.2), (0, 0, -1)); quad('blk_metal', (-4.37, -.05, 10.2), (-4.37, -.05, 11.05), (-4.37, 0, 11.05), (-4.37, 0, 10.2), (-1, 0, 0))
with obj('spiralrail', room='foyer', col='mesh'): railing('blk_metal', [(-4.37, 10.32), (-4.37, 11.02), (SW[1] + .05, 11.02)], 0, 1.02, 'bars', .8)
St.room = 'stairhall'
with obj('landing', layer='Ground', col='mesh'): plate('planks', [(-.8, 3.4), (0, 3.4), (0, 4.9), (-.8, 4.9)], 0)
with at(18 * .27, F, 4.15, -90): stair(1.46, 18, -F / 18, .27, FL, side=LS, nose='brass', rails=(-1, 1), rail='blk_metal')
St.room = 'loadin'
with obj('loadfloor', layer='Ground', col='mesh'): plate('planks', [(4.9, 10.9), (X1, 10.9), (X1, 13.1), (4.9, 13.1)], 0)
with at(5.75, F, 13.1 + 17 * .25, 180): stair(1.64, 17, .2, .25, FL, side=SB, nose='tape_yellow', rails=(1,), rail='p_yellow')
with obj('barrelrails', col='none'): [beam('iron', (x, .03, 13.05), (x, F + .06, 17.42), .05, .05, .006) for x in (5.42, 5.98)]           # two rails on which barrels went down, and now cases do
sign('caisses', X1 - .006, 1.35, 13.6, (-1, 0, 0), .4); sign('tete', 5.75, -.55 + .02, 17.344, (0, 0, -1), .001); put('hosereel', X1 - .01, 1.3, 11.05, 90, room='loadin', col='none') if False else None
put(relit('bulkhead_x', 'stairs', 3200), 5.75, 2.895, 12.2, 0, 1.2, room='loadin', col='none', rx=-90); light('loadin', 'point', 5.75, 2.2, 13.4, 'stairs', 1700, 3200, 7.5, shadow=True)
with obj('caseramp', room='wings', col='none'): pass
print('stairs'); redraw()
# ================================================================ stage end
stage_set(XC, 27.2, 8.2, 5.6, .5, F, 2.12, CE - .12, mon=-1, pa=4.3, rear=32.7, stick=34, front='blk_ply', truss=8.6, legs=False, hoists=(-.4, .4), bright=.8)
with at(-2.7, F, 17.3): foh_set(2.7, 1.7, .15, None)
zone('foh', -4.4, -1.0, F - .1, CE, 15.8, 18.6, 'hall')
with obj('wingdeck', room='wings', layer='Ground', col='mesh'):
    for a, b in ((X0, -3.6), (4.6, X1)): plate('blk_ply', [(a, 27.2), (b, 27.2), (b, Z1_), (a, Z1_)], DK); quad('blk_ply', (a, F, 27.21), (b, F, 27.21), (b, DK, 27.21), (a, DK, 27.21), (0, 0, -1))
with at(-5.0, F, 25.3): ramp(1.14, .5, 1.9, 'blk_ply')
with at(5.95, DK, 27.2 + 15 * .25, 180):
    with obj('stagestair', room='corridor_b', layer='Ground', col='mesh'): stair(1.26, 15, -DK / 15, .25, 'planks', side='blk_ply', nose='tape_yellow', rails=(1,), rail='p_yellow')
with obj('blacks', room='wings', col='none'): curtain('velvet', (-4.38, 27.3), (-3.62, 27.3), DK + .02, -.42, .2, .055, 6, 8); curtain('velvet', (4.65, 27.08), (6.55, 27.08), F + .02, -.42, .2, .055, 8, 8); [tube('blk_metal', [(a, -.40, z), (b, -.40, z)], .020, 10) for a, b, z in ((X0, -3.6, 27.3), (4.6, X1, 27.08))]
St.room = 'hall'
for x, z in ((-5.0, 12.9), (-4.9, 20.2), (6.0, 11.7), (6.0, 20.4), (1.32, 12.2), (-.32, 20.0), (5.9, 23.4)): put('barrel_table', x, F, z, 0, room='hall')
BT = size('barrel_table')[1]
for i, (x, z) in enumerate(((-5.0, 12.9), (-4.9, 20.2), (6.0, 11.7), (6.0, 20.4), (1.32, 12.2), (-.32, 20.0), (5.9, 23.4))): candle(x - .1, F + BT, z + .08, lm=95, rng=3.6) if i != 5 else candle(x, F + BT, z); put(['mug', 'beer', 'pint'][i % 3], x + .14, F + BT + .002, z - .06, 40 * i, room='hall', col='none')
with obj('casks', col='box'):                                                    # barrels that are still full, or so the owner says
    [beam('timber_dark', (x, F + .06, 12.0 if False else 14.2), (x, F + .06, 15.6), .10, .12, .01) for x in (-5.35, -4.75)]
for i in range(2): put('wine_barrel_01', -5.05, F + .12, 14.55 + i * .72, 0, .92, room='hall')
with obj('niches', col='none'):                                                  # candle shelves on the piers, black above
    for a, b in PIER[:2]:
        for x, s in ((.15, -1), (.85, 1)): box(LS, x + s * .07, F + 1.62 - .06, (a + b) / 2, .16, .05, .34, .01)
for (a, b), xs in zip(PIER[:2], ((.05, .95), (.05, .95))): [candle(x, F + 1.61, (a + b) / 2 + jit(.06), lm=70 if x > .5 else 0, rng=3) for x in xs]
with obj('hallsigns', col='none', shadow=False):
    sign('anneau', 3.9, F + 1.5, ZE - .0, (0, 0, 1), .001); sign('tete', .146, F + 1.95 - .02, 12.2, (-1, 0, 0), .001); sign('anneau', X1 - .006, F + 1.55, 19.4, (-1, 0, 0), .44, -1); sign('spirale', X0 + .006, F + 1.6, 8.5, (1, 0, 0), .4); sign('tetegr', 5.75, F + 2.0 + .32, 8.006, (0, 0, 1), .9); [sign('poster%d' % i, *p, .48, r) for i, p, r in ((1, (X0 + .006, F + 1.5, 18.9, (1, 0, 0)), 1), (4, (X0 + .006, F + 1.5, 22.6, (1, 0, 0)), -1), (2, (X1 - .006, F + 1.5, 22.4, (-1, 0, 0)), 1), (5, (.144, F + 1.2, 16.6, (-1, 0, 0)), 0), (0, (.856, F + 1.2, 16.6, (1, 0, 0)), 1))]; [sign('t%d' % (i + 1), .856, F + .78, (a + b) / 2, (1, 0, 0), .22) for i, (a, b) in enumerate(PIER[:2])]; sign('ears', .144, F + 1.25, 12.2, (-1, 0, 0), .4)
put('exit', 5.75, F + 2.42, 8.06, 180, room='hall', col='none'); put('exit', -3.32, F + 2.55, 8.06, 180, room='hall', col='none'); put('extinguisher', X0 + .25, F, 19.4, -90, room='hall', col='none')
with at(0, F, 0): stains([(-5, 6, 9, 26)], 52, 77, .002, (.15, .8)); mess([(-4.6, 5.6, 18, 26)], 16)
lk = (XC, 0, 30); q = random.Random(21)
for x, z in ((-2.2, 9.2), (-.6, 10.6), (-1.4, 12.6), (-3.0, 13.4), (-1.0, 14.6), (-1.0, 19.2), (-3.2, 20.4), (1.9, 9.4), (3.2, 10.6), (3.9, 12.3), (2.0, 14.2), (3.5, 15.8), (1.7, 18.2), (4.3, 18.6), (2.6, 20.2), (5.3, 19.5)): spot('tiers', x, F, z, q.uniform(-12, 12), 'stand', '', lk)
for x, z, ry in ((-4.35, 12.9, 24), (-4.25, 20.2, 20), (5.35, 11.7, -30), (1.95, 12.6, 5)): spot('tiers', x, F, z, ry, 'lean', '', lk)
pit_spots(-3.0, 5.0, 22.3, 26.0, 20, F, lk); zone('pit', X0, X1, F - .2, CE, 21.4, 27.2, 'hall'); zone('tiers', X0, X1, F - .2, CE, Z0_, 13.0, 'hall'); zone('tiers', X0, 4.85, F - .2, CE, 13.0, 21.4, 'hall'); zone('tiers', 4.85, X1, F - .2, CE, 18.4, 21.4, 'hall')
crowd((-2.9, 4.0, 23.9, 26.8, F, True, 0), (-4.2, 5.2, 21.8, 23.9, F, False, .3), (1.3, 4.6, 17.4, 21.0, F, False, .5), (-4.4, -.4, 11.8, 15.4, F, False, .65), (1.4, 4.6, 9.2, 16.4, F, False, .75)); Plan.site.update(crowdDoor=[5.75, F, 8.7], echo='low')
for x, z in ((-2.72, 13.0), (-2.72, 18.8), (3.72, 10.4), (3.2, 15.4), (3.72, 18.3)): put(relit('batten_x', 'hall_work', 3900), x, CE - .03, z, 0, room='hall', col='none'); light('hall_work', 'point', x, CE - .75, z, 'hall_work', 3000, 3900, 8.5, shadow=z == 18.3)
for x, z in ((-2.6, 23.3), (3.4, 23.3)): put(relit('batten_x', 'hall_work', 3900), x, CE - .24, z, 90, room='hall', col='none'); light('hall_work', 'point', x, CE - .85, z, 'hall_work', 3600, 3900, 9, shadow=x < 0)
for x, z, k in ((-2.72, 10.4, 1), (-2.72, 15.6, 0), (-2.72, 20.3, 1), (3.4, 12.8, 1), (3.725, 16.9, 0), (3.725, 20.5, 1), (-3.4, 24.6, 0), (4.6, 24.6, 0)): put(relit('bulb_x', 'hall_house', 2100), x, (vy(x, VA if x < 0 else VB) if z < ZE else CE - .12) - .26, z, 0, 1, room='hall', col='none'); light('hall_house', 'point', x, CE - .55, z, 'hall_house', 330, 2100, 6, shadow=bool(k) and x > 0)
Plan.sees['foyer'] = ['hall', 'stairhall']; Plan.sees['hall'] = ['foyer', 'shop', 'passage', 'wings', 'loadin', 'corridor_b']; Plan.sees['stairhall'] = ['foyer', 'passage']; Plan.sees['passage'] = ['hall', 'stairhall']; Plan.sees['shop'] = ['hall']; Plan.sees['loadin'] = ['hall']; Plan.sees['corridor_b'] = ['wings', 'stage', 'hall']
for x, z, ry, p in ((4.95, 28.6, 262, 'stand'), (4.95, 30.2, 250, 'lean'), (5.3, 32.2, 235, 'stand'), (6.1, 32.6, 240, 'stand'), (-4.3, 30.6, 95, 'stand'), (-4.9, 32.4, 110, 'lean')): spot('wings', x, DK, z, ry, p, '', (XC, 0, 30))
zone('wings', X0, -3.6, F, CE, 27.2, Z1_, 'hall'); zone('wings', 4.6, 5.3, F, CE, 27.2, 31.4, 'hall'); zone('wings', 4.6, X1, F, CE, 31.4, Z1_, 'hall')
with at(0, DK, 0): cases([('case_cube', -5.2, 33.0, 0, 1)], 'wings')
light('wing', 'point', 5.6, -1.1, 32.2, 'running', 90, 6000, 4.5, room='wings', colour=(.12, .25, 1)); light('wing', 'point', -4.6, -1.1, 31.2, 'running', 90, 6000, 4.5, room='wings', colour=(.12, .25, 1)); light('wing_work', 'point', 5.6, -.9, 32.2, 'stage_work', 1100, 4000, 5.5, room='wings'); light('wing_work', 'point', -4.6, -.9, 30.6, 'stage_work', 1100, 4000, 5.5, room='wings')
for x, y, z, ry, p in ((5.35, 0, 11.4, 70, 'stand'), (6.1, 0, 12.8, 200, 'stand'), (5.75, F + .2 * 9, 15.0, 180, 'stand'), (5.2, F, 17.9, 60, 'stand'), (5.8, F, 18.2, 330, 'lean'), (8.7, 0, 10.6, 70, 'lean'), (8.9, 0, 13.4, 120, 'stand')): spot('stairs', x, y, z, ry, p)
zone('stairs', 4.9, 9.6, F, 2.9, 10.9, 18.4, 'corridor'); print('hall'); redraw()
# ================================================================ merch, toilets, the way in
St.room = 'shop'
with on('shop', 'S', -3.2): merch_set(3.6, lampy=2.0)
with on('shop', 'E', 5.6): put('number_rail', 0, 0, -.40, 0, .8, col='box'); [put(k, -.5 + j * .24, 1.23, -.44, 90 + jit(5), (.9, 1.0, 1.5), col='none') for j, k in enumerate(('shirt_grey', 'shirt_plain', 'tee3'))]
sign('cloak', -.706, F + 1.95, 5.6, (-1, 0, 0), .7); put(relit('bulb_x', 'foyer', 2400), -2.6, -.325, 6.6, 0, 1, room='shop', col='none'); light('shop', 'point', -2.6, -.75, 6.6, 'foyer', 700, 2400, 5)
St.room = 'wc_public'
with on('wc_public', 'S', 1.0): [stall((i - 1) * .98, .98, 1.45, 'oxblood', 1.95, 'wc_public', True, i == 1, 6, 1210 + i, i == 2) for i in range(3)]
with on('wc_public', 'S', 3.55): basins(0, 2, .75)
with on('wc_public', 'N', .5): urinals(0, 2, .72)
for x in (.8, 3.4): put(relit('panel_x', 'wc', 3400), x, -.325, 6.7, 90, 1, room='wc_public', col='none'); light('wc', 'point', x, -.75, 6.7, 'wc', 1000, 3400, 4.5)
St.room = 'passage'; candle(6.42, F, 5.35) if False else None; put(relit('bulb_x', 'foyer', 2200), 5.75, -.325, 6.4, 0, 1, room='passage', col='none'); light('passage', 'point', 5.75, -.8, 6.4, 'foyer', 520, 2200, 4.5); sign('way', X1 - .006, F + 1.6, 6.4, (-1, 0, 0), .5)
St.room = 'stairhall'; lamp('globe', 2.2, 3.195, 4.15, 'foyer', 1300, 2400, 6.5, drop=.8, shadow=True); light('stairlow', 'point', 5.6, -1.4, 4.15, 'foyer', 420, 2200, 4); sign('tetegr', 3.2, 1.0 - .6, 4.894, (0, 0, -1), 1.1); [sign('poster%d' % i, x, 1.5 - .25 * k, 4.894, (0, 0, -1), .5, r) for k, (i, x, r) in enumerate(((3, .6, 1), (0, 1.3, -1), (5, 2.0, 0)))]
# ================================================================ the bar, no wider than a corridor
view((-2.2, 1.65, 3.8), (-2.8, 1.0, 16), 14); St.room = 'foyer'
with obj('barbeams', col='none'): [box('timber_dark', -3.3, 2.98, z, 4.6, .20, .16, .012) for z in np.arange(4.3, 18.4, 1.35)]
with on('foyer', 'W', 15.3): bar_set(5.4, 'timber_dark', 'marble', back='shelves', backmat='timber_dark', pend=None, taps=2, workers=2, n=7, k=2300, seed=131, foot='brass', panel='frames', h=1.1, lum=700)
zone('hallbar', X0, -2.6, -.1, 3.2, 12.0, 18.6, 'small')
with obj('barrelwall', col='none'):                                              # barrel ends set in the wall at the back of the room
    for i, (x, y) in enumerate(((-4.7, .62), (-3.45, .62), (-2.2, .62), (-4.07, 1.70), (-2.83, 1.70))):
        cyl('timber_dark', x, y, 18.40, .52, .20, 36, .012, 'z'); cyl('iron', x, y, 18.47, .532, .06, 36, .002, 'z'); cyl('oak', x, y, 18.392, .465, .02, 36, .003, 'z'); [box('timber_dark', x + d, y - math.sqrt(.46 ** 2 - d * d), 18.3905, .005, 2 * math.sqrt(.46 ** 2 - d * d), .002, 0) for d in (-.33, -.2, -.07, .06, .19, .32)]; cyl('oldcork', x + .12, y - .22, 18.36, .028, .035, 14, .004, 'z')
with on('foyer', 'E', 15.2):                                                     # the ledge opposite the counter
    with obj('ledge', col='box'): box('oak', 0, 1.04, -.16, 5.2, .05, .32, .01); [box('blk_metal', x, .80, -.10, .03, .24, .20, .003) for x in (-2.3, -.8, .8, 2.3)]
    for i in range(6): put(['metal_stool_02', 'folding_wooden_stool'][i % 2], -2.1 + i * .84, 0, -.48, 20 * i, .95, col='none'); spot('resto', -2.1 + i * .84 + .3, 0, -.72, 0 if i % 2 else 20, 'lean' if i % 2 else 'stand', 'breakfast lunch dinner snack hang meeting coffee')
[candle(-1.17, 1.095, z, 'hallbar', 60 if k else 0, rng=2.6) for z, k in ((13.2, 1), (15.0, 0), (17.2, 1))]
with obj('eastwall', col='none', shadow=False): [sign('poster%d' % i, -1.006, 1.85, z, (-1, 0, 0), .5, r) for i, z, r in ((4, 13.0, 1), (1, 13.7, -1), (2, 14.6, 0), (0, 16.4, 2), (5, 17.2, -1))]; sign('menu', -1.006, 1.75, 11.2, (-1, 0, 0), .5); sign('hall', -1.006, 2.65, 4.15, (-1, 0, 0), .7); sign('bouchon', X0 + .006, 1.8, 6.2, (1, 0, 0), .44, -1); sign('spirale', X0 + .006, 1.6, 11.8, (1, 0, 0), .36); sign('evac', -1.006, 1.6, 5.3, (-1, 0, 0), .34); sign('box', -1.006, 2.25, 6.9, (-1, 0, 0), .7)
with on('foyer', 'E', 6.9): box_set('box', 1.35, z=-.92)
zone('box', -2.9, -1.0, -.1, 3.2, 5.9, 8.0, 'small')
with on('foyer', 'E', 9.9):
    with obj('coffeebar'): box('timber_dark', 0, 0, -.24, 1.9, .92, .44, .008); box('marble', 0, .92, -.25, 2.0, .04, .52, .008)
    things([('vintage_electric_kettle', -.7, -.22, 20), ('mugs', -.3, -.22, 0), ('mugs', .0, -.22, 90), ('wicker_basket_01', .5, -.22, 0)], .96); [spot('bar', x, 0, -.78, 0, 'stand' if i % 2 else 'lean', 'coffee beer water snack', (x, 1.2, 0)) for i, x in enumerate((-.75, -.25, .25, .75))]
zone('bar', -2.4, -1.0, -.1, 3.2, 8.8, 11.0, 'small')
for t, (x, z) in enumerate(((-4.95, 5.25), (-4.95, 7.45))):                       # two tables at the window
    put('barrel_table', x, 0, z, 0, (1, .82, 1), room='foyer'); h_ = BT * .82; candle(x, h_, z + .12, 'foyer', 80, rng=3); [put(['pint', 'mug'][t], x + .16, h_ + .002, z - .1, 0, room='foyer', col='none')]
    for k, a in enumerate((-.75, .55, 1.75)): cx, cz = x + .74 * math.cos(a), z + .74 * math.sin(a); put(['chair_cafe', 'chair_cafe2', 'painted_wooden_chair_01'][(k + t) % 3], cx, 0, cz, 90 - math.degrees(a) + jit(8), room='foyer', col='none'); spot('resto', cx, 0, cz, -90 - math.degrees(a), 'sit', 'breakfast lunch dinner snack hang meeting')
[spot('resto', x, 0, z, r, 'stand', 'breakfast lunch dinner snack hang meeting') for x, z, r in ((-3.3, 5.2, 250), (-3.3, 8.3, 200))]; zone('resto', X0, -2.95, -.1, 3.2, 3.4, 8.9, 'small'); zone('resto', -2.55, -1.0, -.1, 3.2, 11.4, 18.6, 'small')
for i, (x, z) in enumerate(((-3.2, 4.9), (-3.2, 7.6), (-2.2, 10.2))): lamp('globe', x, 3.195, z, 'foyer', 620, 2350, 5, drop=.55, shadow=i == 1, s=.8)
for i, z in enumerate((13.3, 15.3, 17.3)): lamp('globe', -3.3, 3.195, z, 'hallbar', 560, 2300, 4.8, drop=.6, shadow=i == 1, s=.8)
put('exit', -3.0, 2.62, 3.46, 180, room='foyer', col='none'); put('extinguisher', -1.25, 0, 8.45, 90, room='foyer', col='none'); guards(-3.0, 3.0, -1, 2.4); print('bar'); redraw()
# ================================================================ upstairs behind the bar
view((5.9, 1.65, 18), (5.6, 1, 27), 14); St.room = 'corridor'
with obj('innerglass', col='none'): box('glass_frost', 5.1, 1.15, 23.1, .012, .95, 1.3, 0); [box('timber_dark', 5.1, 1.15, z, .05, .95, .04, .004) for z in (22.47, 22.9, 23.3, 23.73)]; [box('timber_dark', 5.1, y, 23.1, .05, .04, 1.3, .004) for y in (1.15, 1.62, 2.06)]
for z in (19.6, 23.2, 26.2): lamp('bulb', 5.9, 2.795, z, 'corridor', 620, 2700, 5, drop=.25, shadow=z == 23.2)
light('corridor_b', 'point', 5.95, 1.6, 29.4, 'corridor', 700, 2700, 5.5, room='corridor_b'); put(relit('bulkhead_x', 'corridor', 2700), 5.95, 2.795, 29.4, 0, 1.1, room='corridor_b', col='none', rx=-90)
with obj('corsigns', col='none', shadow=False): sign('day', 5.206, 1.65, 19.45, (1, 0, 0), .22); sign('wifi', 5.206, 1.65, 20.05, (1, 0, 0), .001); sign('stage_l', 6.594, 1.75, 26.2, (-1, 0, 0), .34); sign('wifi', 6.594, 1.65, 20.7, (-1, 0, 0), .22); sign('evac', 6.594, 1.65, 18.6, (-1, 0, 0), .34); [sign('poster%d' % i, 6.594, 1.65, z, (-1, 0, 0), .46, r) for i, z, r in ((3, 23.2, 1), (1, 25.6, -1))]; sign('tetegr', 5.95, 2.42, 27.106, (0, 0, 1), .8)
for x, z, ry, p in ((5.45, 17.95, 30, 'stand'), (6.35, 19.0, 270, 'lean'), (6.35, 20.6, 270, 'lean'), (5.45, 22.2, 90, 'lean'), (6.35, 23.6, 270, 'lean'), (6.3, 24.9, 250, 'stand')): spot('corridor', x, 0, z, ry, p)
St.room = 'office'
with on('office', 'W', 18.75): office_set(1.4, 27)
[spot('office', x, 0, z, r, 'stand') for x, z, r in ((4.55, 19.35, 250), (4.0, 19.4, 230))]; lamp('shade', 3.9, 2.595, 18.75, 'office', 900, 2800, 4, drop=.4, shadow=True, s=.8)
St.room = 'kitchen'                                                              # one ring
with on('kitchen', 'W', 20.75):
    with obj('kitchenette', col='box'): box('timber_dark', 0, 0, -.27, 1.86, .86, .52, .006); box('marble', 0, .86, -.28, 1.9, .035, .58, .006); [box('oxblood', -.62 + i * .62, .08, -.535, .58, .72, .016, .004) for i in range(3)]; [cyl('brass', -.40 + i * .62, .5, -.548, .012, .02, 10, .002, 'z') for i in range(3)]; box('timber_dark', 0, 1.55, -.14, 1.7, .03, .24, .004); [box('blk_metal', x, 1.40, -.10, .02, .15, .18, .002) for x in (-.7, .7)]
    with obj('onering', col='none'): box('porcelain', -.55, .895, -.29, .30, .06, .32, .012); cyl('blk_metal', -.55, .955, -.27, .092, .012, 26, .003); [cyl('dark_grey', -.55 + s * .06, .925, -.452, .014, .02, 12, .002, 'z') for s in (-1, 1)]
    put('pan', -.55, .968, -.27, 30, .9, col='none'); put('sink', .55, .895, -.06, 0, (.8, .6, .8), col='none'); put('tap', .55, .92, -.06, 0, (.9, .9, .9), col='none'); things([('vintage_electric_kettle', -.02, -.2, 30), ('wooden_cutting_board', .05, -.44, 5)], .897); things([('mugs', -.5, -.14, 0), ('bowls', -.1, -.14, 0), ('jug_01', .3, -.14, 40)], 1.582); sign('feu', -.55, 1.30, -.004, (0, 0, -1), .26, 2); spot('kitchen', -.5, 0, -.98, 0, 'work', 'cook'); spot('kitchen', .55, 0, -.98, 0, 'work', '')
put('fridge_small', 4.62, 0, 21.36, 0, room='kitchen'); lamp('shade', 3.9, 2.595, 20.75, 'kitchen', 1100, 2800, 4.5, drop=.4, shadow=True, s=.8)
St.room = 'dressing'
with on('dressing', 'W', 23.9): sofa('sofa_03', 0, -.52, 0, 3, s=.86)
with on('dressing', 'S', 2.3): mirror_table(0, 2.7, 2)
with on('dressing', 'N', 2.2): sofa('sofa_02', 0, -.44, 0, 2, s=.86)
put('wooden_crate_02', 2.0, 0, 23.95, 8, (.9, .9, .9), room='dressing', col='none'); coffee_mess(2.0, 23.95, size('wooden_crate_02')[1] * .9, 141, 4, .16)
with on('dressing', 'N', 3.95): snack_table(0, .95, seed=71)
for x, z, ry, o in ((3.7, 24.5, 0, 'snack water beer coffee'), (4.15, 24.45, 0, 'water beer snack coffee'), (3.9, 23.2, 260, 'warmup stretch call_home'), (3.0, 23.7, 240, '')): spot('dressing', x, 0, z, ry, 'stand', o)
lamp('globe', 2.3, 2.795, 23.9, 'dressing', 1200, 2500, 6, drop=.5, shadow=True, s=.9); sign('bouchon', .206, 2.1, 23.9, (1, 0, 0), .5, 2)
with obj('corkframe', col='none'): [box('timber_dark', .215, 1.45 + .0, 22.6 + s * .36, .03, .80, .035, .004) for s in (-1, 1)]; [box('timber_dark', .215, y, 22.6, .03, .035, .75, .004) for y in (1.45, 2.22)]; box('oldcork', .206, 1.47, 22.6, .010, .76, .70, 0)
St.room = 'dressing2'
with on('dressing2', 'W', 27.2): sofa('sofa_02', 0, -.44, 0, 2, 'dressing2', .9)
with on('dressing2', 'S', 2.6): mirror_table(0, 1.7, 1, 'dressing2', kind='plain', lum=420, place='dressing2')
with on('dressing2', 'N', 4.2): hooks(0, 6, 1.7, .18, [('towel_hung', 1), ('shirt_grey', 3), ('towel_hung_b', 4)], 'timber_dark')
[spot('dressing2', x, 0, z, r, 'stand') for x, z, r in ((2.4, 27.9, 200), (3.9, 27.6, 240), (4.5, 26.4, 270), (3.4, 28.1, 180))]; lamp('bulb', 2.9, 2.795, 27.2, 'dressing2', 1000, 2550, 5.5, drop=.45, shadow=True); sign('dress2', .806, 1.75, 26.2, (1, 0, 0), .001); put('vintage_suitcase', 4.55, 0, 28.3, 10, .9, room='dressing2') if True else None
St.room = 'wc_back'
with on('wc_back', 'N', 1.3): put('wc', 0, 0, -.34, 0, col='box'); spot('wc_back', 0, 0, -.98, 0, 'stand', 'toilet')
with on('wc_back', 'W', 29.25): put('sink', 0, .86, 0, 0, (.6, 1, .6)); put('tap', 0, .86, -.05, 0, (.8, .8, .8), col='none', kind='tap', args=dict(sound='tap', seconds=6, what='tap')); spot('wc_back', 0, 0, -.62, 0, 'stand', 'wash_face')
put(relit('bulkhead_x', 'wc_back', 3000), 1.55, 2.49, 29.7, 0, .9, room='wc_back', col='none', rx=-90); light('wc_back', 'point', 1.55, 2.1, 29.7, 'wc_back', 650, 3000, 3.5)
St.room = 'shower'
with on('shower', 'N', 3.0): shower_set(0, .96, .95, 'curtain', 'cloth_white')
sign('cercueil', 2.506, 1.6, 29.2, (1, 0, 0), .24); put(relit('bulkhead_x', 'shower', 3000), 3.0, 2.29, 29.5, 0, .9, room='shower', col='none', rx=-90); light('shower', 'point', 3.0, 1.95, 29.5, 'shower', 650, 3000, 3.5)
finish_site()
V_ = [((2.4, F + 1.65, 18.4), (.5, F + 1.3, 30)), ((XC, DK + 1.65, 30.6), (.4, F + 1.4, 12)), ((-2.6, F + 1.65, 14.6), (1.6, F + 1.5, 26)), ((2.6, F + 1.65, 9.0), (3.9, F + 1.5, 21)), ((-1.0, F + 1.65, 14.2), (-4.9, F + 1.3, 9.4)), ((-2.6, 1.65, 3.9), (-3.0, 1.1, 15)), ((-1.9, 1.65, 12.0), (-4.9, .3, 10.0)), ((-2.0, 1.65, 11.8), (-4.2, 1.1, 18.4)), ((-1.9, 1.65, 9.0), (-4.6, .9, 4.6)), ((-.5, 1.65, 4.15), (6, -2.0, 4.15)), ((5.7, 1.65, 11.4), (5.9, -2.2, 18)), ((3.2, F + 1.65, 20.6), (6.4, F + 1.4, 14.5)), ((5.95, 1.65, 18.2), (5.8, 1.2, 27)), ((4.6, 1.65, 22.3), (1.2, .9, 25.2)), ((4.7, 1.65, 26.3), (1.4, .9, 28.2)), ((4.7, 1.65, 21.3), (2.7, 1.0, 20.3)), ((-6.5, 1.7, -5), (.2, 4.4, 3)), ((17, 1.7, 7), (7, 2.6, 18)), ((-1.2, F + 1.65, 7.4), (-4.2, F + 1.2, 4.0)), ((5.95, 1.65, 27.4), (5.6, -2.4, 33))]
shots('bordeaux', V_)
looks(*[(s, m, *V_[i]) for s, m, i in (('work', 690, 0), ('doors', 1160, 0), ('doors', 1160, 1), ('doors', 1160, 2), ('doors', 1160, 3), ('doors', 1160, 4), ('doors', 1200, 5), ('doors', 1160, 6), ('doors', 1160, 7), ('doors', 1160, 8), ('doors', 1160, 9), ('work', 690, 10), ('work', 690, 12), ('doors', 1160, 13), ('doors', 1160, 14), ('work', 690, 15), ('work', 690, 16), ('doors', 1200, 16), ('show', 1290, 1))])
