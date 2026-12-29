"""The field at Saint-Nolff: no house at all. One wakes up behind the stage and sees its back first: steel towers, a black roof, ramps, flight cases under tarpaulins. A village of site cabins on wooden steps with band names on sheets of paper, a long white tent with trestle tables, a trailer with showers, lavatories in a row. Round the corner, on the far side, the stage opens on a slope of dry grass with a tower for the desk, a bar under canvas and room for eight thousand.
The stage looks to +Z, away from the buses (SPIN turns the whole of it round its own middle)."""
SPIN = 180; CXW, CZW = 3, 38; view((-6, 1.65, 18), (4, 5, 38), 40); DK = 1.6; HD = 6.0; SW2, WG, DP = 8.0, 12.0, 8.0; BM, PVC, GV = 'blk_metal', 'pvcblack', 'galva'
mats(dict(softscreen=_c((.010, .010, .012), (.5, .75)), pvcblack=_c((.016, .016, .018), (.25, .5)), scrim=_c((.012, .012, .014), (0, .1)), canvas=_t('hessian_230', .8, (1.35, 1.36, 1.36), (.05, .3)), canvasr=_c((.42, .05, .05), (.05, .3)), cabin=_t('box_profile_metal_sheet', 1.6, (1.2, 1.24, 1.26), (.05, .4)), cabing=_t('box_profile_metal_sheet', 1.6, (.30, .42, .40), (.05, .4)), earth=_t('concrete_floor_worn_001', 3.0, (.46, .37, .24), (0, .12)), strawd=_t('hessian_230', 1.4, (.92, .74, .38), (0, .15)), tarpb=_c((.03, .10, .28), (.2, .5)), blockc=_t('concrete_wall_008', 1.4, (.8, .8, .78), (0, .3)), wcblue=_c((.03, .16, .36), (.25, .5)), wcwhite=_c((.74, .76, .76), (.25, .5)), planky=_t('raw_plank_wall', 1.2, (1.1, .95, .72), (0, .3))))
def stage_(): return at(CXW, 0, CZW, SPIN)
def world(x, z): return (CXW - x, CZW - z) if SPIN else (CXW + x, CZW + z)
def zl(place, x0, x1, y0, y1, z0, z1, echo='court'): (a, c), (b, d) = world(x0, z0), world(x1, z1); zone(place, min(a, b), max(a, b), y0, y1, min(c, d), max(c, d), echo)
# ---- plan: the cabins
FL_, WL = .36, dict(W='p_white', E='p_white', S='p_white', N='p_white'); BOXES = []
def cabin(id, x0, x1, z0, z1, place='', floor='lino_grey', wall=None, h=2.45, echo='small', quiet=.2, mat='cabin', name=None, ev=.18):
    """A site cabin on blocks: thin walls, a flat lid."""
    r = room(id, x0 + .07, x1 - .07, z0 + .07, z1 - .07, FL_, FL_ + h, wall or 'p_white', floor, 'ceil_white', None, None, .6, place, echo, quiet, ev=ev, name=name); [outer(mat, *a, 'cabin') for a in (('z', z0, x0, x1, .18, FL_ + h + .16, -1), ('z', z1, x0, x1, .18, FL_ + h + .16, 1), ('x', x0, z0, z1, .18, FL_ + h + .16, -1), ('x', x1, z0, z1, .18, FL_ + h + .16, 1))]; BOXES.append((x0, x1, z0, z1, FL_ + h + .16)); return r
cabin('dressing', -28.6, -21.4, 26.4, 29.1, 'dressing', wall=dict(W='p_mint', E='p_white', S='p_white', N='p_white')); cabin('dressing2', -20.8, -14.8, 26.4, 29.1, 'dressing2', wall=dict(W='p_white', E='p_sky', S='p_white', N='p_white')); cabin('office', -14.2, -9.8, 26.4, 29.1, 'office', mat='cabing')
for i, (id, x0, x1, pl) in enumerate((('shower', 21.8, 24.1, 'shower'), ('shower2', 24.1, 26.4, 'shower'), ('wc_back', 26.4, 28.9, 'wc_back'))): cabin(id, x0, x1, 21.9, 24.5, pl, 'tile_floor', dict(W='tile_white', E='tile_white', S='p_white', N='tile_white'), 2.2, quiet=.7, mat='cabing')
TX0, TX1, TZ0, TZ1, EA, RI = -24.0, -10.4, 18.5, 24.2, 2.35, 4.0
room('resto', TX0, -13.2, TZ0, TZ1, .05, EA, dict(W='canvas', E=None, S='canvas', N='canvas'), 'planky', None, None, None, .6, 'resto', 'court', 0, ev=.4, top=True); room('kitchen', -13.0, TX1, TZ0, TZ1, .05, EA, dict(W=None, E='canvas', S='canvas', N='canvas'), 'planky', None, None, None, .6, 'kitchen', 'court', 0, ev=.35, top=True)
panel('canvas', 'x', -13.2, TZ0, TZ1, .05, EA, -1, 'resto'); panel('canvas', 'x', -13.0, TZ0, TZ1, .05, EA, 1, 'kitchen')
for a in (('z', TZ0 - .03, TX0, TX1, 0, EA, -1), ('z', TZ1 + .03, TX0, TX1, 0, EA, 1), ('x', TX0 - .03, TZ0, TZ1, 0, EA, -1), ('x', TX1 + .03, TZ0, TZ1, 0, EA, 1)): outer('canvas', *a, 'tent')
hole('z', TZ0 - .015, -18.6, 5.6, 0, EA - .02, 'hole', 'canvas', step='planky'); hole('z', TZ1 + .015, -20.0, 2.4, 0, EA - .02, 'hole', 'canvas', step='planky'); hole('x', -13.1, 23.3, 1.1, .05, 2.2, 'hole', 'canvas', step='planky'); hole('x', -13.1, 20.8, 2.6, 1.0, 1.95, 'hole', 'canvas', step='steel')
def sheet_(it, w_=.30): return lambda s, w, h: sign(it, s * w / 2, 1.55, -.024, (0, 0, -1), w_, jit(2))
for n_, x, it, lk_ in (('dressing', -22.6, 'cab1', 'dressing'), ('dressing2', -16.0, 'cab2', 'dressing2'), ('office', -12.0, 'office', None)): door(n_, 'z', 26.435, x, .9, 2.02, FL_, 'p_white' if n_ != 'office' else 'p_grey', into=1, hinge=1, lock=lk_, start=0 if lk_ else 1, room='court', trim='alu', extra=sheet_(it), en='Production' if n_ == 'office' else '', fr='Production' if n_ == 'office' else '')
for n_, x, it in (('shower', 22.95, 'shower'), ('shower2', 25.25, 'shower'), ('wc_back', 27.6, None)): door(n_, 'z', 21.935, x, .82, 2.0, FL_, 'p_white', into=1, hinge=1, lock=n_, room='court', trim='alu', extra=sheet_(it, .28) if it else lambda s, w, h: paper('p_both', s * w / 2, 1.6, -.024, (0, 0, -1), .16, 0))
for x, w in ((-26.6, 1.5), (-24.5, 1.1), (-18.9, 1.5), (-13.4 + .1, .9)): window('z', 26.435, x, w, FL_ + .95, FL_ + 1.95, 'alu', 2, 1, 'glass', .9, sill='alu', reveal='alu')
raise_walls(); trims(); windows(); print('cabins'); redraw()
# ================================================================ the ground under it, steps, lids
St.room = 'outside'
with obj('earth', room='outside', layer='Ground', col='mesh'): plate('earth', [(-9, 30), (15, 30), (15, 46), (-9, 46)], .004)
with obj('lids', room='outside', col='none'):
    for x0, x1, z0, z1, h in BOXES: box('cabin', (x0 + x1) / 2, h - .02, (z0 + z1) / 2, x1 - x0 + .12, .10, z1 - z0 + .12, .02); [box(GV, x, .18, z, .10, h - .18, .10, .004) for x in (x0, x1) for z in (z0, z1)]
with obj('blocks', room='outside', col='box'):
    for x0, x1, z0, z1, h in BOXES: [box('blockc', x, 0, z, .42, .20, .42, .02) for x in np.linspace(x0 + .3, x1 - .3, max(2, int((x1 - x0) / 2.4) + 1)) for z in (z0 + .3, z1 - .3)]
def porch(x, z, w=1.8, d=1.3, rail=True):
    """A wooden landing with two steps towards -z."""
    with obj('porch', room='court', layer='Ground', col='mesh'): plate('planky', [(x - w / 2, z - d), (x + w / 2, z - d), (x + w / 2, z), (x - w / 2, z)], FL_); [quad('planky', (a, 0, z - d), (a, 0, z), (a, FL_, z), (a, FL_, z - d), (s, 0, 0)) for a, s in ((x - w / 2, -1), (x + w / 2, 1))]
    with at(x, 0, z - d - .56):
        with obj('porchstep', room='court', layer='Ground', col='mesh'): stair(w, 2, FL_ / 2, .28, 'planky', nose=None)
    if rail:
        with obj('porchrail', room='court', col='mesh'): railing('planky', [(x + w / 2 - .04, z - .05), (x + w / 2 - .04, z - d + .04)], FL_, .95, 'rails', 1.2, .035)
for x in (-22.6, -16.0, -12.0): porch(x, 26.4)
with obj('longporch', room='court', layer='Ground', col='mesh'): plate('grating', [(21.8, 20.6), (28.9, 20.6), (28.9, 21.9), (21.8, 21.9)], FL_); quad(GV, (21.8, 0, 20.6), (28.9, 0, 20.6), (28.9, FL_, 20.6), (21.8, FL_, 20.6), (0, 0, -1)); [quad(GV, (a, 0, 20.6), (a, 0, 21.9), (a, FL_, 21.9), (a, FL_, 20.6), (s, 0, 0)) for a, s in ((21.8, -1), (28.9, 1))]
with at(24.1, 0, 20.04):
    with obj('longstep', room='court', layer='Ground', col='mesh'): stair(3.2, 2, FL_ / 2, .28, 'grating', side=GV, nose='tape_yellow')
with obj('longrail', room='court', col='mesh'): railing(GV, [(25.8, 20.64), (28.86, 20.64), (28.86, 21.86)], FL_, 1.0, 'rails', 1.3); railing(GV, [(21.84, 21.86), (21.84, 20.64), (22.4, 20.64)], FL_, 1.0, 'rails', 1.3)
# the long tent
with obj('tentroof', room='outside', layer='Ground', col='none'):
    m = (TZ0 + TZ1) / 2
    for z0, s in ((TZ0 - .18, -1), (TZ1 + .18, 1)): n = (0, abs(z0 - m), s * (RI - EA)); quad('canvas', (TX0 - .1, EA, z0), (TX1 + .1, EA, z0), (TX1 + .1, RI, m), (TX0 - .1, RI, m), n); quad('canvas', (TX0 - .1, EA - .30, z0), (TX1 + .1, EA - .30, z0), (TX1 + .1, EA, z0), (TX0 - .1, EA, z0), (0, 0, s))
    [St.geo.add('canvas', [(x, EA - .02, TZ0 - .1), (x, EA - .02, TZ1 + .1), (x, RI - .02, m)], [(s, 0, 0)] * 3, [(TZ0, 0), (TZ1, 0), (m, 1.6)], [[0, 1, 2]]) for x, s in ((TX0 - .04, -1), (TX1 + .04, 1))]
for r_, a, b in (('resto', TX0, -13.1), ('kitchen', -13.1, TX1)):
    with obj('tentinside', room=r_, layer='Ground', col='none'): [quad('canvas', (a, EA - .03, z0), (b, EA - .03, z0), (b, RI - .04, m), (a, RI - .04, m), (0, -abs(z0 - m), -s * (RI - EA))) for z0, s in ((TZ0, -1), (TZ1, 1))]; [St.geo.add('canvas', [(x, EA - .03, TZ0), (x, EA - .03, TZ1), (x, RI - .05, m)], [(n, 0, 0)] * 3, [(TZ0, 0), (TZ1, 0), (m, 1.6)], [[0, 1, 2]]) for x, n in ((a, 1), (b, -1))]
    with obj('tentframe', room=r_, col='none'):
        for x in np.linspace(a + .06, b - .06, 5 if r_ == 'resto' else 2): [tube('alu', [(x, .05, z0 + s * .06), (x, EA - .05, z0 + s * .06), (x, RI - .12, m)], .035, 9, .03) for z0, s in ((TZ0, 1), (TZ1, -1))]; tube('alu', [(x, EA - .05, TZ0 + .1), (x, EA - .05, TZ1 - .1)], .022, 8)
with obj('guys', room='outside', col='none'): [(tube('rope', [(x, EA, z0), (x, .02, z0 + s * 1.3)], .006, 5) if False else tube(GV, [(x, EA, z0), (x, .02, z0 + s * 1.3)], .005, 5), tube('iron', [(x, .16, z0 + s * 1.26), (x, 0, z0 + s * 1.34)], .012, 6)) for x in np.linspace(TX0, TX1, 5) for z0, s in ((TZ0 - .18, -1), (TZ1 + .18, 1)) if s < 0 and not -21.6 < x < -15.6]
print('village'); redraw()
# ================================================================ the stage house, in its own frame: the edge towards -z
n0 = len(St.extra['zones'])
with stage_():
    stage_set(0, -DP, SW2 * 2, 11, DK, 0, HD, 10.2, mon=-1, pa=10.3, rear=2.5, stick=0, front=None, truss=17, legs=True, legw=2.2, hoists=(-.42, -.14, .14, .42), bright=2.4)
for z in St.extra['zones'][n0:]: (a, c), (b, d) = world(z['lo'][0], z['lo'][2]), world(z['hi'][0], z['hi'][2]); z['lo'][0], z['hi'][0] = sorted((a, b)); z['lo'][2], z['hi'][2] = sorted((c, d))
fx, fz = world(0, -DP); Plan.site.update(front=[fx, DK, fz], turn=SPIN, echo='low')
def lattice(x, z, h, s=.52, y0=0, mat='alu'):
    """A tower of truss: four tubes and a zigzag on every side."""
    [tube(mat, [(x + a * s / 2, y0, z + b * s / 2), (x + a * s / 2, h, z + b * s / 2)], .026, 8) for a in (-1, 1) for b in (-1, 1)]; k = int((h - y0) / .62)
    for i in range(k):
        y, g = y0 + (h - y0) * i / k, (h - y0) / k; e = -1 if i % 2 else 1
        for a, b, c, d in ((-1, -1, 1, -1), (1, -1, 1, 1), (1, 1, -1, 1), (-1, 1, -1, -1)): beam(mat, (x + (a if e > 0 else c) * s / 2, y, z + (b if e > 0 else d) * s / 2), (x + (c if e > 0 else a) * s / 2, y + g, z + (d if e > 0 else b) * s / 2), .022, .022, 0)
def girder(p, q_, s=.52, mat='alu'):
    p, q_ = np.array(p, float), np.array(q_, float); L_ = np.linalg.norm(q_ - p); d = (q_ - p) / L_; n = np.array([-d[2], 0, d[0]]); k = max(2, int(L_ / .62))
    for a in (-1, 1):
        for b in (-1, 1): o = n * a * s / 2 + np.array([0, b * s / 2, 0]); tube(mat, [tuple(p + o), tuple(q_ + o)], .026, 8)
    for i in range(k):
        u, v = p + d * L_ * i / k, p + d * L_ * (i + 1) / k; e = 1 if i % 2 else -1
        for a in (-1, 1): o = n * a * s / 2; beam(mat, tuple(u + o + np.array([0, -e * s / 2, 0])), tuple(v + o + np.array([0, e * s / 2, 0])), .022, .022, 0)
        for b in (-1, 1): h_ = np.array([0, b * s / 2, 0]); beam(mat, tuple(u + h_ - n * e * s / 2), tuple(v + h_ + n * e * s / 2), .022, .022, 0)
TWX, TWZ, GH = 11.6, (-7.55, 0, 7.55), 10.5
with stage_():
    with obj('towers', room='outside', col='none'): [lattice(s * TWX, z, 11.2) for s in (-1, 1) for z in TWZ]; [box('blockc', s * (TWX + .0), 0, z, 1.1, .42, 1.1, .03) for s in (-1, 1) for z in TWZ]; [box('p_yellow', s * TWX, .42, z, .62, .10, .62, .01) for s in (-1, 1) for z in TWZ]
    with obj('towerbase', room='outside', col='box'): [box('blockc', s * TWX, 0, z, 1.08, .40, 1.08, 0) for s in (-1, 1) for z in TWZ]
    with obj('grid', room='outside', col='none'): [girder((-TWX - .8, GH, z), (TWX + .8, GH, z)) for z in TWZ]; [girder((s * TWX, GH, TWZ[0]), (s * TWX, GH, TWZ[2])) for s in (-1, 1)]; [girder((x, GH, TWZ[0]), (x, GH, TWZ[2]), .40) for x in (-4, 4)]
    with obj('roofskin', room='outside', layer='Ground', col='none'):               # black skin on bows: high in front, low at the back
        nx = 16; Y = lambda x, t: (13.9 - 2.4 * t) - 1.5 * (x / 12.6) ** 2; xs = np.linspace(-12.6, 12.6, nx + 1); zs = [(-9.6, 0), (-4.8, .33), (0, .6), (4.8, .85), (8.3, 1)]
        for xa, xb in zip(xs, xs[1:]):
            for (za, ta), (zb, tb) in zip(zs, zs[1:]): p = [(xa, Y(xa, ta), za), (xb, Y(xb, ta), za), (xb, Y(xb, tb), zb), (xa, Y(xa, tb), zb)]; sl = 3.0 * (xa + xb) / 2 / 12.6 ** 2; quad(PVC, *p, (sl, 1, .13)); quad(PVC, *[(a, b - .03, c) for a, b, c in p], (-sl, -1, -.13))
            quad(PVC, (xa, Y(xa, 0) - .9, -9.62), (xb, Y(xb, 0) - .9, -9.62), (xb, Y(xb, 0), -9.6), (xa, Y(xa, 0), -9.6), (0, 0, -1)); quad(PVC, (xa, Y(xa, 0) - .9, -9.60), (xb, Y(xb, 0) - .9, -9.60), (xb, Y(xb, 0), -9.58), (xa, Y(xa, 0), -9.58), (0, 0, 1)); [quad('scrim', (xa, 7.2, 8.32 + s * .01), (xb, 7.2, 8.32 + s * .01), (xb, Y(xb, 1), 8.3 + s * .01), (xa, Y(xa, 1), 8.3 + s * .01), (0, 0, s)) for s in (-1, 1)]
        for s in (-1, 1): [quad(PVC, (s * 12.6, Y(12.6, ta) - 1.0, za), (s * 12.6, Y(12.6, tb) - 1.0, zb), (s * 12.6, Y(12.6, tb), zb), (s * 12.6, Y(12.6, ta), za), (s * g, 0, 0)) for (za, ta), (zb, tb) in zip(zs, zs[1:]) for g in (-1, 1)]
    with obj('bows', room='outside', col='none'): [tube('alu', [(x, Y(x, t) - .10, z) for x in xs], .040, 8, .05) for z, t in zs]; [tube('alu', [(x, 10.76, z), (x, Y(x, t) - .1, z)], .030, 7) for z, t in ((-7.55, .14), (0, .6), (7.55, .97)) for x in (-11.6, -4, 4, 11.6)]
    with obj('walls', room='outside', col='box'):                                 # mesh on three sides, a gate in the back
        for s in (-1, 1): box('scrim', s * 12.02, DK, -1.6, .02, 8.9, 11.2, 0); box('scrim', s * 12.02, DK, 7.0, .02, 8.9, 2.2, 0)
        for a, b, y0 in ((-12, -8.2, DK), (-4.6, 1.0, DK), (3.6, 12, DK)): box('scrim', (a + b) / 2, y0, 8.02, b - a, 5.7, .02, 0)
        box('scrim', 0, 6.4, 8.02, 24, .9, .02, 0)
    with obj('deckskirt', room='outside', col='none'): [quad('scrim', a, b, (b[0], DK - .06, b[2]), (a[0], DK - .06, a[2]), n) for a, b, n in (((-12, 0, -8), (12, 0, -8), (0, 0, -1)), ((-12, 0, 8), (12, 0, 8), (0, 0, 1)), ((-12, 0, -8), (-12, 0, 8), (-1, 0, 0)), ((12, 0, -8), (12, 0, 8), (1, 0, 0)))]
    with obj('wingdeck', room='wings', layer='Ground', col='mesh'):
        for a, b, c, d in ((-12, -SW2, -8, 8), (SW2, 12, -8, 8), (-SW2, SW2, 3.0, 8)): plate('blk_ply', [(a, c), (b, c), (b, d), (a, d)], DK)
        [quad('blk_ply', a, b, (b[0], DK, b[2]), (a[0], DK, a[2]), n) for a, b, n in (((-12, DK - .14, -8.005), (-SW2, DK - .14, -8.005), (0, 0, -1)), ((SW2, DK - .14, -8.005), (12, DK - .14, -8.005), (0, 0, -1)), ((-12, DK - .14, 8.005), (12, DK - .14, 8.005), (0, 0, 1)), ((-12.005, DK - .14, -8), (-12.005, DK - .14, 8), (-1, 0, 0)), ((12.005, DK - .14, -8), (12.005, DK - .14, 8), (1, 0, 0)))]
    with obj('deckedge', room='wings', col='box'): [box('alu', x, DK, -7.96, w, 1.0, .04, 0) if False else None for x, w in ((-10, 4),)]
    with obj('wingrail', room='wings', col='mesh'): [railing(GV, [(s * 8.3, -7.9), (s * 11.95, -7.9)], DK, 1.05, 'rails', 1.8) for s in (-1, 1)]; [railing(GV, [(s * 11.95, -7.9), (s * 11.95, 7.95)], DK, 1.05, 'rails', 2.0) for s in (-1, 1)]; railing(GV, [(-11.95, 7.95), (-7.9, 7.95)], DK, 1.05, 'rails', 1.8); railing(GV, [(-4.5, 7.95), (1.0, 7.95)], DK, 1.05, 'rails', 1.8); railing(GV, [(3.6, 7.95), (11.95, 7.95)], DK, 1.05, 'rails', 1.8)
    with obj('blacks', room='wings', col='none'): [curtain('velvet', (s * 8.4, -7.4), (s * 10.6, -7.4), DK + .02, 8.2, .22, .06, 6, 8) for s in (-1, 1)]; [tube(BM, [(s * 8.2, 8.24, -7.4), (s * 11.2, 8.24, -7.4)], .024, 10) for s in (-1, 1)]
    with at(-6.4, 0, 8 + 6.4, 180):                                                # the ramp towards the buses
        with obj('ramp', room='outside', layer='Ground', col='mesh'): ramp(3.4, DK, 6.4, 'blk_ply', rails=(-1, 1), rail='p_yellow')
    with at(2.3, 0, 8 + 8 * .30, 180):
        with obj('backstair', room='outside', layer='Ground', col='mesh'): stair(2.3, 8, DK / 8, .30, 'grating', nose='tape_yellow', rails=(-1, 1), rail='p_yellow', closed=False)
    for s in (-1, 1):                                                              # scaffolds for the loudspeakers and the pictures
        with obj('pascaff', room='outside', col='none'): [lattice(s * x, z, 9.6) for x, z in ((9.2, -9.5), (11.6, -9.5))] if False else [lattice(s * x, z, 9.8, .42) for x, z in ((13.2, -9.4), (19.6, -9.4))]; girder((s * 12.8, 9.4, -9.4), (s * 20.0, 9.4, -9.4), .42); [box('blockc', s * x, 0, -9.4 + d, 1.0, .5, .6, .03) for x in (13.2, 19.6) for d in (-.55, .55)]; [tube(GV, [(s * x, 6.6, -9.4), (s * x, .05, -6.4)], .028, 8) for x in (13.2, 19.6)]
        with obj('videowall', room='outside', col='none'): box(BM, s * 16.4, 3.6, -9.52, 5.9, 3.5, .16, .01); [box('softscreen', s * 16.4 - 2.675 + 1.07 * i, 3.70 + 1.1 * j, -9.606, 1.06, 1.09, .012, .002) for i in range(6) for j in range(3)]; [tube(GV, [(s * 16.4 + x, 7.1, -9.45), (s * 16.4 + x, 9.2, -9.45)], .009, 6) for x in (-2.2, 2.2)]
        with obj('scaffbase', room='outside', col='box'): [box('blockc', s * x, 0, -9.4, 1.0, .5, 1.7, .03) for x in (13.2, 19.6)]
    for i in range(27): put('barrier', -13 + i, 0, -10.6, 0, room='outside')
    with obj('bannerrow', room='outside', col='none'): [quad(m, (x0, .15, -7.99 - .02), (x0 + 2.6, .15, -8.01), (x0 + 2.6, DK - .2, -8.01), (x0, DK - .2, -8.01), (0, 0, -1)) for x0, m in ((-7.0, 'canvasr'), (4.4, 'canvasr'))] if False else None
    for x, z, ry, p in ((-9.4, -4.8, 98, 'stand'), (9.2, -5.4, 262, 'stand'), (9.6, -3.2, 255, 'lean'), (9.4, .6, 240, 'stand'), (-9.6, .8, 120, 'stand'), (-10.4, 3.6, 110, 'lean'), (8.8, 3.8, 220, 'stand')): spot('wings', x, DK, z, ry, p, '', (0, DK, -4))
    with at(0, DK, 0): cases([('case_cube', 11.2, -1.0, 0, 2), ('case_cube', 11.2, -.1, 0, 2), ('case_long', 11.1, 2.0, 90, 2), ('case_cube', -11.2, 5.4, 0, 2), ('case_long', -11.1, 7.0, 90, 1), ('case_low', -3.2, 6.6, 0, 3), ('case_low', -1.8, 6.6, 0, 2), ('case_cube', 6.2, 6.8, 0, 2), ('case_cube', 7.1, 6.8, 0, 1), ('case_long', 9.6, 6.9, 0, 2)], 'wings')
    for s in (-1, 1): light('wing', 'point', s * 10, DK + 2.6, -1, 'running', 160, 6000, 6, room='wings', colour=(.12, .25, 1)); light('wing_work', 'point', s * 10, DK + 5.0, 1.0, 'stage_work', 3600, 4600, 10, room='wings'); put(relit('batten_x', 'stage_work', 4600), s * 10, 7.6, 1.0, 90, 1.2, room='wings', col='none'); hang(BM, s * 10, 1.0, 7.6, 10.2)
    light('back_work', 'point', 0, 6.4, 5.4, 'stage_work', 4200, 4600, 11, room='wings', shadow=True); put(relit('batten_x', 'stage_work', 4600), 0, 7.0, 5.4, 0, 1.2, room='wings', col='none'); hang(BM, 0, 5.4, 7.0, 10.2)
    for s in (-1, 1): put('flood', s * 11.2, 9.6, -8.0, 180 - s * 16, rx=28, room='outside', col='none', s=1.6) if False else put(relit('sports_x', 'hall_work', 5200), s * 9.5, 9.9, -9.0, 0, 1.3, room='outside', col='none'); light('field_work', 'spot', s * 9.5, 9.7, -9.2, 'hall_work', 60000, 5200, 46, (s * .1, -.45, -1), angle=100, inner=60, shadow=s > 0, room='outside')
zl('wings', -12, -SW2, .2, 9, -8, 8); zl('wings', SW2, 12, .2, 9, -8, 8); zl('wings', -SW2, SW2, .2, 9, 3.0, 8)
print('stage'); redraw()
# ================================================================ out front: desk tower, bar, shirts, lavatories
view((3, 1.65, 60), (3, 5, 42), 40)
fc = world(0, -21.2)
with stage_():
    with at(0, 0, -21.2):
        with obj('fohbase', room='outside', layer='Ground', col='box'): box('blk_ply', 0, 0, 0, 5.4, .30, 4.2, .01)
        with obj('fohtent', room='outside', col='none'):
            [tube('alu', [(x, .3, z), (x, 3.0, z)], .045, 10) for x in (-2.6, 2.6) for z in (-2.0, 2.0)]; top = (0, 4.4, 0); c = [(-2.8, 3.0, -2.2), (2.8, 3.0, -2.2), (2.8, 3.0, 2.2), (-2.8, 3.0, 2.2)]
            for a, b in zip(c, c[1:] + c[:1]): n = ((a[0] + b[0]) / 2, 2.0, (a[2] + b[2]) / 2); St.geo.add(PVC, [a, b, top], [n] * 3, [(0, 0), (1, 0), (.5, 1)], [[0, 1, 2]]); St.geo.add(PVC, [(a[0], a[1] - .02, a[2]), (b[0], b[1] - .02, b[2]), (0, 4.37, 0)], [tuple(-q_ for q_ in n)] * 3, [(0, 0), (1, 0), (.5, 1)], [[0, 2, 1]]); quad(PVC, (a[0], 2.7, a[2]), (b[0], 2.7, b[2]), b, a, (n[0], 0, n[2])); quad(PVC, (a[0], 2.7, a[2]), (b[0], 2.7, b[2]), b, a, (-n[0], 0, -n[2]))
            quad('scrim', (-2.6, .3, -2.02), (2.6, .3, -2.02), (2.6, 2.7, -2.02), (-2.6, 2.7, -2.02), (0, 0, -1)); quad('scrim', (-2.6, .3, -2.0), (2.6, .3, -2.0), (2.6, 2.7, -2.0), (-2.6, 2.7, -2.0), (0, 0, 1))
        with at(0, .30, .55): foh_set(4.2, 2.3, 0, None)
        with obj('fohstep', room='outside', layer='Ground', col='box'): box('planky', 1.9, 0, -2.4, .9, .16, .5, .01)
        light('foh_tent', 'point', 0, 2.6, .4, 'foh', 300, 2700, 5, room='outside')
        for x, z, ry in ((-3.6, 1.0, 90), (-3.6, 0, 90), (3.6, 1.0, 90), (3.6, 0, 90), (3.6, -1.0, 90), (-3.6, -1.0, 90), (-3.0, 2.9, 0), (-2.0, 2.9, 0), (-1.0, 2.9, 0), (0, 2.9, 0), (1.0, 2.9, 0), (2.0, 2.9, 0), (3.0, 2.9, 0)): put('barrier', x, 0, z, ry, room='outside')
St.extra['zones'] = [z for z in St.extra['zones'] if z['place'] != 'foh']; zone('foh', fc[0] - 2.7, fc[0] + 2.7, .1, 3.4, fc[1] - 2.2, fc[1] + 2.2, 'court')
def marquee(x0, x1, z0, z1, mat, h=2.5, rise=1.4, open_=()):
    """A canvas roof on poles, open where people come."""
    xm, zm = (x0 + x1) / 2, (z0 + z1) / 2; c = [(x0, h, z0), (x1, h, z0), (x1, h, z1), (x0, h, z1)]
    with obj('marquee', room='outside', layer='Ground', col='none'):
        r0, r1 = ((x0 + .3 * (x1 - x0), h + rise, zm), (x1 - .3 * (x1 - x0), h + rise, zm)) if x1 - x0 > z1 - z0 else ((xm, h + rise, z0 + .3 * (z1 - z0)), (xm, h + rise, z1 - .3 * (z1 - z0)))
        F_ = ([(c[0], c[1], r1, r0), (c[1], c[2], r1, r1), (c[2], c[3], r0, r1), (c[3], c[0], r0, r0)] if x1 - x0 > z1 - z0 else [(c[0], c[1], r0, r0), (c[1], c[2], r1, r0), (c[2], c[3], r1, r1), (c[3], c[0], r0, r1)])
        for a, b, d, e in F_:
            mx, mz = (a[0] + b[0]) / 2 - xm, (a[2] + b[2]) / 2 - zm; n = (mx * .5, 2.2, mz * .5)
            for g, dy in ((1, 0), (-1, -.02)): V = [(p[0], p[1] + dy, p[2]) for p in (a, b, d, e)]; St.geo.add(mat, V, [tuple(g * q_ for q_ in n)] * 4, [(0, 0), (3, 0), (2, 2), (1, 2)], [[0, 1, 2], [0, 2, 3]]); quad(mat, (a[0], h - .28, a[2]), (b[0], h - .28, b[2]), b, a, (g * mx, 0, g * mz))
    with obj('marqueepoles', room='outside', col='box'): [box('alu', x, 0, z, .07, h, .07, .004) for x in (x0 + .06, x1 - .06) for z in (z0 + .06, z1 - .06)]
marquee(-27.5, -21.5, 50.4, 59.6, 'canvasr'); St.room = 'outside'
with at(-27.3, 0, 55, -90): bar_set(8.0, 'planky', 'planky', back='crates', backmat='planky', pend=None, taps=4, workers=4, n=10, k=2600, seed=231, foot=None, panel='boards', h=1.1, lum=900, fridge=True)
with obj('barback', room='outside', col='box'): box('canvas', -27.46, 0, 55, .03, 2.3, 9.0, 0)
zone('hallbar', -27.5, -22.6, -.2, 3, 50.4, 59.6, 'court'); sign('buvette', -21.47, 2.36, 55, (1, 0, 0), 2.6); festoon((-21.4, 2.6, 50.4), (-21.4, 2.6, 59.6), 'court', None, .2, 2400, 300, .7, 6)
marquee(29.0, 33.6, 50.8, 57.2, 'canvas')
with at(33.4, 0, 54, 90): merch_set(5.0, lampy=2.25)
zone('merch', 29.0, 33.6, -.2, 3, 50.8, 57.2, 'court'); sign('tshirts', 28.96, 2.36, 54, (-1, 0, 0), 1.8)
def loo(x, z, ry, k, place='wc_public'):
    """One plastic lavatory."""
    with at(x, 0, z, ry):
        with obj('loo', room='outside', col='mesh'): [box('wcblue', s * .55, .10, 0, .05, 2.05, 1.1, .01) for s in (-1, 1)]; box('wcblue', 0, .10, .53, 1.1, 2.05, .05, .01); box('wcblue', 0, 0, 0, 1.16, .12, 1.16, .02); [box('wcblue', s * .46, .12, -.53, .17, 2.0, .05, .008) for s in (-1, 1)]
        with obj('lootop', room='outside', col='none'): lathe('wcwhite', [(0, .22), (.35, .20), (.62, .10), (.80, 0)][::-1], 0, 2.14, 0, 4, 'y', a0=45, a1=405) if False else box('wcwhite', 0, 2.14, 0, 1.18, .10, 1.18, .04); tube('wcwhite', [(.38, 2.2, .4), (.38, 2.62, .4)], .05, 9); box('wcwhite', 0, .12, .30, 1.0, .42, .40, .02); cyl('blk_metal', 0, .541, .30, .13, .006, 20, 0)
        leaf('loo%d' % k, -.375, .12, -.53, 0, .75, 1.96, 'wcwhite', 'cubicle', -70 if k % 3 else 0, room='outside', lock='')
        sign('loo', 0, 1.5, -.56, (0, 0, -1), .2) if k % 3 == 0 else None; spot(place, 0, .0, -1.15, 0, 'stand', 'toilet')
for i in range(6): loo(36.4 + i * 1.3, 50.0, 0, i)
zone('wc_public', 35.4, 44.0, -.2, 2.8, 47.6, 50.8, 'court')
for i in range(3): loo(24.2 + i * 1.3, 18.8, 0, 20 + i, 'wc_back')
zone('wc_back', 23.3, 27.9, -.2, 2.8, 16.6, 19.5, 'court')
lk = (CXW, DK, fz - 3); q = random.Random(91)
for x, z in ((-7, 55.4), (-4, 57.0), (10, 55.0), (13, 57.6), (-10.5, 58.2), (15.4, 54.6), (-1.0, 63.0 - 2.0), (8.2, 60.8), (-6, 60.4), (18.8, 58.8), (12, 60.6), (-13.6, 55.6), (22, 55.4), (-15.6, 59.4), (20.6, 61.0)): spot('tiers', x, 0, z, 180 + q.uniform(-16, 16), 'stand', '', lk)
for i in range(24): spot('pit', CXW + q.uniform(-10, 10), 0, q.uniform(50.0, 54.0), 180 + q.uniform(-12, 12), 'stand', '', lk)
zone('pit', -16, 22, -.2, 5, 49.2, 54.4, 'hall'); zone('tiers', -20.8, 28.4, -.2, 5, 54.4, 62, 'hall')
Plan.site['crowd'] = [dict(min=[-11, 0, 49.6], max=[17, 2, 54.4], pit=True, want=0), dict(min=[-19, 0, 54.4], max=[-1.2, 2, 61.6], pit=False, want=.35), dict(min=[7.4, 0, 54.4], max=[27, 2, 61.6], pit=False, want=.35), dict(min=[-34, 0, 63], max=[40, 2, 96], pit=False, want=.8)]; Plan.site.update(crowdDoor=[24, 0, 60.8])
print('front'); redraw()
# ================================================================ the crew's side
view((-6, 1.65, 18), (-16, 1.2, 27), 20); St.room = 'court'
put('case_long', 12.4, 0, 27.4, 90, room='court'); cases([('case_cube', 13.6, 27.0, 5, 2), ('case_cube', 13.6, 28.0, -3, 1), ('case_low', 11.0, 28.4, 0, 3), ('case_long', -3.2, 28.6, 0, 2), ('case_cube', -5.2, 28.5, 0, 2), ('case_low', -6.4, 28.6, 0, 2)], 'court')
with obj('tarp', room='court', col='none'): [quad('tarpb', *p, n) for p, n in ((((-4.2, 1.02, 28.0), (-2.2, 1.0, 28.0), (-2.2, 1.04, 29.2), (-4.2, 1.02, 29.2)), (0, 1, 0)), (((-4.24, .42, 27.96), (-2.16, .36, 27.96), (-2.2, 1.0, 28.0), (-4.2, 1.02, 28.0)), (0, 0, -1)))]
marquee(9.2, 12.4, 19.6, 22.8, 'canvas', 2.4, 1.0)
with at(10.8, 0, 22.5): box_set('box', 1.7, z=-1.2)
zone('box', 9.2, 12.4, -.2, 3, 19.2, 22.8, 'court'); sign('accred', 10.8, 2.26, 19.58, (0, 0, -1), 1.6)
for x, z, ry, p in ((-26.0, 25.3, 10, 'stand'), (-18.6, 25.4, 200, 'stand'), (-14.2, 25.6, 20, 'lean'), (-24.6, 25.0, 100, 'stand'), (-10.4, 25.2, 250, 'stand'), (-8.6, 23.0, 120, 'stand'), (-8.2, 20.4, 90, 'stand')): spot('corridor', x, 0, z, ry, p)
zone('corridor', -29.4, -9.4, -.2, 3, 24.5, 26.35, 'court'); zone('corridor', -10.0, -6.4, -.2, 3, 17.6, 24.5, 'court')
for x, y, z, ry, p in ((9.6, DK * .5, 26.8, 0, 'stand'), (7.0, 0, 22.8, 10, 'stand'), (12.2, 0, 24.6, 320, 'stand'), (.6, 0, 26.2, 20, 'lean'), (3.4, 0, 27.2, 330, 'stand'), (16.2, 0, 28.8, 280, 'stand')): spot('stairs', x, y, z, ry, p)
zone('stairs', -1.6, 17.0, -.2, 5, 22.9, 30, 'court'); guards(3, 17.4, -1, 3.0)
with obj('gateposts', room='court', col='box'): [box('blockc', 3 + s * 2.3, 0, 17.4, .5, .5, .5, .03) for s in (-1, 1)]
with obj('gate', room='court', col='none'): [tube(GV, [(3 + s * 2.3, .5, 17.4), (3 + s * 2.3, 3.2, 17.4)], .04, 10) for s in (-1, 1)]; quad('canvasr', (.7, 2.6, 17.39), (5.3, 2.6, 17.39), (5.3, 3.2, 17.39), (.7, 3.2, 17.39), (0, 0, -1)); quad('canvasr', (.7, 2.6, 17.41), (5.3, 2.6, 17.41), (5.3, 3.2, 17.41), (.7, 3.2, 17.41), (0, 0, 1))
sign('artistes', 3, 2.9, 17.38, (0, 0, -1), 2.6)
for x, z, it, w_ in ((-9.55, 25.0, 'fleches', .7), (20.9, 20.2, 'douches', .6)):
    with obj('signpost', room='court', col='box'): box('planky', x, 0, z, .09, 1.95, .09, .006)
    sign(it, x, 1.62, z - .052, (0, 0, -1), w_)
[put(k, x, FL_ * 0, z, ry, room='court', col='none') for k, x, z, ry in (('plastic_monobloc_chair_01', -24.0, 25.5, 170), ('plastic_monobloc_chair_01', -20.0, 25.6, 195), ('gallinera_chair', -18.0, 25.7, 180), ('gallinera_chair', -13.6, 25.6, 160))]; [put('ashbin', x, 0, z, 0, room='court') for x, z in ((-20.9, 25.9), (-14.5, 25.9))]
with obj('strawbales', room='court', col='box'): [box('strawd', x, y, z, 1.0, .46, .48, .05) for x, y, z in ((-7.8, 0, 18.4), (-6.7, 0, 18.5), (-7.2, .46, 18.45), (14.0, 0, 18.4))]
for x, z in ((-24.6, 26.3), (-17.6, 26.3), (-10.6, 26.3), (26.0, 21.8)):
    with at(x, 2.35, z): walllamp('bulkhead', 0, 0, 'court', 1100, 2900, 7, out=.4)
festoon((-9.8, 2.9, 26.3), (.8, 3.1, 17.5), 'court', None, .5, 2400, 400, .8, 7); festoon((5.2, 3.1, 17.5), (9.2, 2.4, 19.7), 'court', None, .3, 2400, 0, .8, 7); print('yard'); redraw()
# ---- catering: trestles, benches, a coffee urn, a radio
St.room = 'resto'
with at(0, .05, 0):
    for x, z, s_ in ((-22.1, 20.6, 1), (-22.1, 22.5, 2), (-18.4, 20.6, 3), (-18.4, 22.5, 4)): dining(x, z, 0, 6, tw=2.5, table='foldtable', chairs=['plastic_monobloc_chair_01', 'folding_wooden_stool', 'SchoolChair_01'], seed=100 + s_, ccol='none')
with on('resto', 'E', 20.6) if False else on('resto', 'N', -15.7): buffet(3.4, 5, hot=('chafe_veg', 'chafe_dal'), cloth='cloth_white')
[spot('bar', x, .05, z, ry, 'stand', 'coffee beer water snack', (x + dx, 1.2, z + dz)) for x, z, ry, dx, dz in ((-14.2, 20.0, 90, 1, 0), (-14.2, 20.8, 90, 1, 0), (-14.2, 21.6, 90, 1, 0), (-14.6, 19.2, 60, 1, .4))]; zone('bar', -15.2, -13.2, -.1, 3, 18.5, 22.3, 'court')
sign('menu', -13.21, 1.6 + .62, 23.3 - 1.0, (-1, 0, 0), .001); sign('cantine', -18.6, 2.02 + .16, TZ0 - .05, (0, 0, -1), 1.8); [lamp('bulb', x, 3.72, 21.35, 'resto', 1500, 2700, 7, drop=.5, shadow=x == -19.4) for x in (-22.6, -19.4, -16.2)]
St.room = 'kitchen'
with on('kitchen', 'E', 21.2): kitchen_line(5.0, False, True, 91, 'steel')
things([('urn', -12.72, 20.0, 90), ('mugs', -12.72, 20.5, 0), ('mugs', -12.72, 21.0, 90), ('plates', -12.72, 21.5, 0)], .93)
with obj('passtable', col='box'): box('steel', -12.72, .05, 20.8, .50, .87, 2.7, .008)
lamp('bulb', -11.7, 3.4, 21.3, 'kitchen', 1700, 3200, 6, drop=.5, shadow=True)
print('catering'); redraw()
# ---- cabins
St.room = 'dressing'
with on('dressing', 'N', -25.2): sofa('sofa_03', 0, -.52, 0, 3, s=.95)
with on('dressing', 'N', -22.7): mirror_table(0, 2.2, 2)
with on('dressing', 'W', 27.75): snack_table(0, 1.6, seed=113)
with on('dressing', 'S', -20 - .5 - 4.0 - .05) if False else on('dressing', 'S', -25.5): put('fridge_small', 0, 0, -.31, 0)
for x, z, ry, o in ((-27.2, 27.3, 270, 'snack water beer coffee'), (-27.2, 28.1, 270, 'water beer snack coffee'), (-24.5, 27.0, 20, 'warmup stretch call_home'), (-26.4, 27.0, 120, '')): spot('dressing', x, FL_, z, ry, 'stand', o)
for x in (-26.6, -23.4): lamp('tubeline', x, FL_ + 2.42, 27.75, 'dressing', 1400, 3300, 5.5, drop=.25, shadow=x > -25)
put('ventilateur' if False else 'boombox', -21.75, FL_ + .0, 26.9, 0, room='dressing', col='none')
St.room = 'dressing2'
with on('dressing2', 'N', -19.4): sofa('sofa_02', 0, -.44, 0, 2, 'dressing2')
with on('dressing2', 'N', -17.0): mirror_table(0, 1.8, 1, 'dressing2', kind='plain', lum=560, place='dressing2')
with on('dressing2', 'E', 28.0): hooks(0, 5, 1.7, .18, [('towel_hung', 1), ('shirt_grey', 3)], 'timber')
with on('dressing2', 'S', -20.3): put('fridge_small', 0, 0, -.31, 0)
[spot('dressing2', x, FL_, z, r, 'stand', o) for x, z, r, o in ((-20.0, 27.4, 200, 'water beer'), (-18.2, 27.0, 40, ''), (-17.2, 27.3, 30, ''), (-15.4, 27.4, 270, ''))]; lamp('tubeline', -17.8, FL_ + 2.42, 27.75, 'dressing2', 1500, 3300, 5.5, drop=.25, shadow=True)
St.room = 'office'
with on('office', 'N', -11.6): office_set(2.0, 97)
[spot('office', x, FL_, z, r, 'stand') for x, z, r in ((-13.2, 27.6, 60), (-10.4, 27.4, 300))]; lamp('tubeline', -12.0, FL_ + 2.42, 27.75, 'office', 1300, 3800, 5, drop=.25, shadow=True)
for r_, x in (('shower', 22.95), ('shower2', 25.25)):
    St.room = r_
    with on(r_, 'N', x + .35): shower_set(0, 1.0, .95, 'curtain', 'cloth_white')
    with on(r_, 'W', 22.9): hooks(0, 3, 1.65, .2, [('towel_hung', 1)], 'timber')
    put(relit('bulkhead_x', 'shower', 3400), x, FL_ + 2.19, 23.0, 0, 1, room=r_, col='none', rx=-90); light(r_, 'point', x, FL_ + 1.85, 23.0, 'shower', 800, 3400, 4, room=r_)
St.room = 'wc_back'
with on('wc_back', 'N', 27.2): put('wc', 0, 0, -.34, 0, col='box'); spot('wc_back', 0, 0, -.98, 0, 'stand', 'toilet')
with on('wc_back', 'E', 23.2): put('sink', 0, .86, 0, 0, (.8, 1, .8)); put('tap', 0, .86, -.06, 0, (.9, .9, .9), col='none', kind='tap', args=dict(sound='tap', seconds=6, what='tap')); spot('wc_back', 0, 0, -.62, 0, 'stand', 'wash_face')
put(relit('bulkhead_x', 'wc_back', 3400), 27.6, FL_ + 2.19, 23.0, 0, 1, room='wc_back', col='none', rx=-90); light('wc_back', 'point', 27.6, FL_ + 1.85, 23.0, 'wc_back', 800, 3400, 4)
Plan.sees['resto'] = ['kitchen']; Plan.sees['kitchen'] = ['resto']
Plan.spec['building'] = Plan.spec['building'] + [dict(r=[x0, x1, z0, z1], h=h) for x0, x1, z0, z1, h in BOXES] + [dict(r=[TX0, TX1, TZ0, TZ1], h=RI)]      # dry inside the cabins and the tent too (the spec file stays as it is)
finish_site()
def sv(p): a, b = world(p[0], p[2]); return (a, p[1], b)
V_ = [((-7, 1.65, 13.0), (4, 5.0, 32)), ((8.6, 1.65, 19.5), (5, 3.4, 34)), ((3, 1.65, 57), (3, 5.0, 40)), ((3, DK + 1.65, 38.6), (3, 2.0, 60)), ((-9, DK + 1.65, 42) if False else (-7.6, DK + 1.65, 35.4), (8, 3.6, 43)), ((-4.4, 1.65, 19.0), (-20, 1.6, 27)), ((-26.0, 1.65, 25.2), (-8, 1.5, 25.6)), ((-23.6, 1.65, 19.0), (-14, 1.2, 23.4)), ((-21.9, FL_ + 1.65, 27.0), (-28, .9, 28.4)), ((-15.4, FL_ + 1.65, 27.0), (-20, .9, 28.4)), ((19.6, 1.65, 15.6), (26, 1.4, 23)), ((-14, 1.65, 60.6), (-26, 1.6, 54)), ((20, 1.65, 60), (36, 1.4, 51)), ((-30, 1.9, 60), (6, 7.0, 44)), ((-3, 1.65, 51), (3, 1.4, 59)), ((-1.0, DK + 1.65, 31.6), (10, 1.2, 24)), ((22.9, FL_ + 1.65, 22.3), (23.3, .8, 24.2)), ((-11.0, .05 + 1.65, 23.6), (-11.4, 1.0, 19.4))]
shots('field', V_)
looks(*[(s, m, *V_[i]) for s, m, i in (('work', 690, 0), ('doors', 1200, 0), ('work', 690, 1), ('work', 690, 2), ('doors', 1160, 2), ('work', 690, 3), ('show', 1290, 3), ('work', 690, 4), ('work', 690, 5), ('doors', 1200, 5), ('work', 690, 6), ('work', 690, 7), ('doors', 1200, 7), ('work', 690, 8), ('work', 690, 9), ('work', 690, 10), ('work', 690, 11), ('doors', 1200, 11), ('work', 690, 13), ('doors', 1200, 13))])
