"""Large things: streets across, mills and chimneys, churches, railways, bridges, quays, cranes, skylines."""
from grounds_kit import *; from grounds_houses import *; from grounds_things import *
def cross(x0, x1, z0=-46, z1=46, m='road', edge=None, gate=(-7.5, -2)):
    """a street across the end of ours. edge: the x where our pavements stop"""
    p = P('cross%d' % x0, 'ground', 'Ground', False); grid(p, x0, x1, z0, z1, -.105, m, 1.4, 1.4, wet((-100,), .8)); solid(x0, x1, -.5, -.1, z0, z1, 1); p.done(draw=False)
def closed(x0, x1, z0, z1, h=5):
    """air nobody walks through, at the edge of the world"""
    solid(x0, x1, 0, h, z0, z1)
def chimney(p, x, z, h, r=1.3, m='g_brick', col=(.6, .34, .28), rings=2, y=0):
    p.lathe([(r * 1.35, 0), (r * 1.35, h * .10), (r * 1.1, h * .11), (r * .95, h * .5), (r * .72, h * .94), (r * .86, h * .95), (r * .88, h * .985), (r * .74, h), (r * .5, h)], m, 18, T(x, y, z), hard=True, col=col); [p.lathe([(r * (.95 - .25 * q) + .03, h * q * .98 - .06), (r * (.95 - .25 * q) + .03, h * q * .98 + .06)], 'ironwork', 18, T(x, y, z)) for q in np.linspace(.3, .9, 5)]
def mill(tag, M, L, floors=4, bay=3.4, fh=4.2, col=(.72, .44, .35), seed=3, wm='g_brick', lit='g_pane_office', deep=18, pier=True, saw=False):
    """a red brick factory: piers, wide windows with flat arches, a cornice of teeth"""
    p = P('mill_' + tag, 'mill_' + tag); h = H(p, M, seed); n = int(L / bay); b = L / n; w = b - 1.0; top = floors * fh + 1; holes = [(b * i + .5, b * i + .5 + w, k * fh + 1.3, k * fh + 1.3 + 2.4) for i in range(n) for k in range(floors)]; h.wall(0, L, 0, top, wm, holes, col=col)
    for q in holes: h.win((q[0] + q[1]) / 2, q[2], w, 2.4, 'grid', (1, 1, 1), .22, wm, col, 'stone', pane=lit); h.arch((q[0] + q[1]) / 2, q[3], w, .32, wm, col, .22, wm, col)
    if pier: [h.trim(b * i - .28, b * i + .28, 0, top - .8, .16, wm, c3(col, .95)) for i in range(n + 1)]
    [h.trim(0, L, k * fh + .55, k * fh + .75, .10, wm, c3(col, .8)) for k in range(1, floors)]; h.trim(0, L, top - .5, top, .26, wm, c3(col, .85)); [h.trim(x, x + .24, top - .85, top - .5, .20, wm, c3(col, .9)) for x in np.arange(.1, L, .55)]; h.trim(0, L, 0, .9, .06, 'plinth', (.7, .7, .7)); h.roof(L, top, 'flat', deep, 0, gm=wm, gc=col, chim=0)
    if saw:
        with h.at(): [(p.quad((0, top - .2, -z), (L, top - .2, -z), (L, top + 2.2, -z - 1.2), (0, top + 2.2, -z - 1.2), 'g_pane_office'), p.quad((L, top - .2, -z - 5), (0, top - .2, -z - 5), (0, top + 2.2, -z - 1.2), (L, top + 2.2, -z - 1.2), 'g_slate', both=True)) for z in np.arange(1, deep - 5, 5)]
    c = M @ A((L / 2, 0, -.3, 1)); ry = math.degrees(math.atan2(M[0, 2], M[2, 2])); G.solids.append(dict(c=[round(float(c[0]), 3), 6, round(float(c[2]), 3)], s=[round(L, 3), 12, .9], ry=round(ry, 1), g=0)); p.done()
def church(p, x, z, h=44, w=7.5, m='g_brick', col=(.62, .40, .34), roof='g_slate', trim=(.8, .78, .72), ry=0, spire=.5, nave=26, clock=False, onion=False):
    """a tower with a spire and a nave behind it, seen from some way off"""
    with p.at(T(x, 0, z) @ R('y', ry)):
        t = h * (1 - spire); p.box((0, t / 2, 0), (w, t, w), m, col=col); [p.box((sx * w / 2, t * .46, sz * w / 2), (1.3, t * .92, 1.3), m, col=c3(col, .92)) for sx in (-1, 1) for sz in (-1, 1)]; [p.box((0, y, 0), (w + .5, .4, w + .5), 'g_trim', col=trim) for y in (t * .35, t * .68, t)]
        for a in range(4):
            with p.at(R('y', a * 90)): [p.box((q, t * .84, w / 2 + .02), (1.1, t * .20, .06), 'black_ex') for q in (-1.3, 1.3)]; p.box((0, t * .5, w / 2 + .02), (1.0, t * .16, .06), 'black_ex'); clock and p.lathe([(1.35, 0), (1.35, .06), (1.2, .07), (.001, .07)], 'g_trim', 24, T(0, t * .72 + 1.1, w / 2) @ R('x', 90)); clock and [p.box((0, t * .72 + 1.1 + .4 * c_, w / 2 + .10), (.08, L_, .02), 'black_ex', rot=R('z', g_)) for c_, L_, g_ in ((1, 1.0, 0), (.3, .7, 60))]
        s = w / 2 + .2
        if onion: p.lathe([(s * 1.2, t), (s * 1.0, t + h * spire * .12), (s * .62, t + h * spire * .2), (s * .66, t + h * spire * .3), (s * .80, t + h * spire * .42), (s * .5, t + h * spire * .58), (s * .18, t + h * spire * .7), (.05, h)], 'g_paint', 12, col=(.10, .20, .16))
        else: p.ring([[(sx * s, t, sz * s) for sx, sz in ((-1, -1), (1, -1), (1, 1), (-1, 1))], [(sx * .05, h, sz * .05) for sx, sz in ((-1, -1), (1, -1), (1, 1), (-1, 1))]], roof, hard=True)
        p.box((0, h + .8, 0), (.08, 1.8, .08), 'ironwork'); p.box((0, h + 1.1, 0), (.7, .08, .08), 'ironwork')
        if nave: nh = t * .52; p.box((0, nh / 2, -w / 2 - nave / 2), (w * 1.5, nh, nave), m, col=col); W = w * .75 + .5; [p.quad((sg * W, nh, -w / 2 - nave), (sg * W, nh, -w / 2), (0, nh + W * 1.15, -w / 2), (0, nh + W * 1.15, -w / 2 - nave), roof, both=True, long=2) for sg in (-1, 1)]; p.add([(-W, nh, -w / 2), (W, nh, -w / 2), (0, nh + W * 1.15, -w / 2)], [(0, 1, 2)], m, None, 'box', both=True, col=col); [p.box((sg * (w * .75 + .02), nh * .5, -w / 2 - 3 - i * 4.2), (.08, nh * .55, 1.5), 'black_ex') for sg in (-1, 1) for i in range(int(nave / 4.4))]
def garden_wall(name, a, b, h=2.2, m='g_brick', col=(.6, .38, .32), cap='g_conc', block='walls', d=.24, piers=3.2):
    """a wall between a and b (x, z), with coping and piers"""
    p = P('w_' + name, block); a, b = A(a, float), A(b, float); L = float(np.hypot(*(b - a))); e = (b - a) / L; F = np.eye(4); F[:3, 0] = (e[0], 0, e[1]); F[:3, 2] = (-e[1], 0, e[0]); F[:3, 3] = (a[0], 0, a[1])
    with p.at(F):
        for s in (-1, 1): p.quad((0, 0, s * d / 2), (L, 0, s * d / 2), (L, h, s * d / 2), (0, h, s * d / 2), m, off=(0, 0), long=0, col=col, both=True, nu=max(1, int(L / 3)))
        [p.quad((x, 0, -d / 2), (x, 0, d / 2), (x, h, d / 2), (x, h, -d / 2), m, both=True, col=col, off=(0, 0)) for x in (0, L)]; p.box((L / 2, h + .035, 0), (L + .04, .08, d + .10), cap); [p.box((x, h / 2, 0), (.36, h, d + .12), m, col=c3(col, .95), off=(0, 0)) for x in np.arange(piers, L - .4, piers)]
    wall_solid(a, b, h + .4, d + .05); p.done(draw=False)
def backs(tag, x0, x1, z, side, style='lille', seed=5, tops=(6, 8), block=None): M, L = face(x0, x1, z, side); far_row(tag, M, L, style, seed, block, tops)
def earth(x0, x1, z0, z1, m='g_soil', y=-.02, dx=3, dz=3, walk=True, name=None):
    p = P(name or 'earth%d_%d' % (x0, z0), 'earth', 'Ground', False); [grid(p, *q, y, m, dx, dz, lambda x, z: (*(.75 + .3 * nz(x, z, .3, .3, q) for q in (3, 5, 7)), 0 * x + 1)) for q in cut(x0, x1, z0, z1)]; walk and solid(x0, x1, -.5, y, z0, z1, 1); p.done(draw=False)
def fairy(p, a, b, sag=.5, n=None, m='g_bulb'):
    """bulbs on a wire"""
    a, b = A(a, float), A(b, float); L = np.linalg.norm(b - a); n = n or int(L / .7); wires(p, a, b, sag, .006, 14)
    for t in (np.arange(n) + .5) / n: c = a + (b - a) * t + A((0, -4 * sag * t * (1 - t) - .07, 0)); p.lathe([(.012, .06), (.016, .035), (.034, .0), (.028, -.028), (.001, -.042)], m, 7, T(*c))
def ends_far(seed=1): pass
# ------------------------------------------------------------------ water
def water(name, x0, x1, z0, z1, y, m='g_water', dx=3., dz=3., edge=1.2):
    p = P(name, 'water', 'Prop', False); grid(p, x0, x1, z0, z1, y, m, min(dx, (x1 - x0) / 6), dz, lambda x, z: (np.clip(1 - np.minimum(np.abs(x - x0), np.abs(x - x1)) / edge, 0, 1), 0 * x, 0 * x, 0 * x + 1)); p.done()
def quay(name, x, z0, z1, side, y=-1.75, m='g_conc', col=(.8, .78, .72), cope='stone', rail=False, bolders=True, block='quay'):
    """the wall of a canal along z at x. side: where the water is (+1: at larger x)"""
    p = P('quay_' + name, block); s = side; L = z1 - z0; q = [(x, y - .8, z0), (x, y - .8, z1), (x, -.02, z1), (x, -.02, z0)]; p.quad(*(q if s > 0 else q[::-1]), m, off=(0, 0), both=True, nu=max(2, int(L / 6)), col=col)
    for i, z in enumerate(np.arange(z0, z1 - .2, 1.6)): p.box((x - s * .24, -.05, min(z + .8, z1 - .1)), (.62, .22, min(1.59, z1 - z) - .012), cope, r=.03, seg=2, col=(.85 + .2 * rnd.random(),) * 3)
    p.quad(*[(x + s * .012, a, b) for a, b in ((y - .1, z0), (y - .1, z1), (y + .35, z1), (y + .35, z0))][::s], 'g_paint', col=(.025, .035, .02), both=True)
    for z in np.arange(z0 + 6, z1 - 4, 14): p.box((x + s * .05, (y - .3) / 2, z), (.07, -y + .5, .03), 'g_rust') if False else [p.box((x + s * .08, yy, z), (.03, .03, .42), 'g_rust') for yy in np.arange(y + .1, -.05, .28)] + [p.box((x + s * .06, y / 2, z + d), (.05, -y, .05), 'g_rust') for d in (-.21, .21)]
    p.done(draw=False); solid(x - s * .02, x + s * .1, -.1, 1.0, z0, z1)
    if bolders: [put('bolder', x - s * .75, 0, z) for z in np.arange(z0 + 3, z1 - 1, 11)]
@maker
def bolder(p): p.lathe([(.24, 0), (.24, .04), (.15, .07), (.13, .34), (.24, .42), (.25, .50), (.18, .56), (.001, .58)], 'g_paint', 16, col=(.03, .03, .032)); p.sol = [(-.25, .25, 0, .58, -.25, .25)]
@maker
def lifebuoy(p): p.cyl((0, 0, 0), (0, 1.9, 0), .035, 'g_paint', seg=8, col=(.5, .5, .48)); p.box((0, 1.45, .06), (.8, .84, .05), 'g_paint', col=(.45, .06, .02)); an = np.linspace(0, 6.283, 20, endpoint=False); p.ring([[(math.cos(a) * (.27 + .055 * math.cos(b)), 1.45 + math.sin(a) * (.27 + .055 * math.cos(b)), .12 + .055 * math.sin(b)) for b in np.linspace(0, 6.283, 7, endpoint=False)] for a in np.linspace(0, 6.283, 21)], 'g_paint', col=(.62, .10, .02), caps=(False, False)); p.sol = [(-.1, .1, 0, 1.9, -.05, .1)]
@maker
def barge(p, c='k'):
    """a canal barge, 38 m, along z, the water line at y 0, hold covers, wheelhouse aft, a bicycle and a line of washing"""
    q = dict(k=(.02, .022, .026), r=(.16, .025, .02), g=(.02, .06, .045))[c]; W, L = 2.5, 38.5; st_ = [(-L / 2, .3, 1.1), (-L / 2 + 1.2, 1.5, .8), (-L / 2 + 4, W, .62), (0, W, .55), (L / 2 - 4, W, .7), (L / 2 - 1.2, 1.35, 1.15), (L / 2, .15, 1.45)]; C = []
    for z, w, h in st_: C.append([(-w, h, z), (-w, -.5, z), (w, -.5, z), (w, h, z)])
    p.ring(C, 'g_paint', close=False, hard=True, col=q, both=True); D = A([[(-w, h - .02, z), (w, h - .02, z)] for z, w, h in st_]); [p.quad(D[i][0], D[i][1], D[i + 1][1], D[i + 1][0], 'g_plate', both=True, col=(.8, .8, .8)) for i in range(len(D) - 1)]; [p.box((s * (W + .02), .52, 0), (.10, .14, L - 9), 'g_paint', col=(.6, .58, .5)) for s in (-1, 1)]
    p.box((0, .85, -2), (4.0, .8, 24), 'g_paint', col=c3(q, 1.6)); [p.box((0, 1.31, -13 + i * 2.0), (4.1, .16, 1.94), 'g_galva', col=(.85, .88, .9)) for i in range(12)]; p.box((0, 1.6, 13.0), (3.7, 1.9, 5.0), 'g_paint', col=(.62, .60, .52)); p.box((0, 2.62, 13.0), (4.1, .12, 5.5), 'g_paint', col=(.45, .06, .04)); p.box((0, 3.3, 11.6), (2.5, 1.4, 2.0), 'g_wood', col=(.8, .5, .35)); p.box((0, 4.05, 11.6), (2.9, .10, 2.4), 'g_paint', col=(.62, .6, .52)); [p.quad((-1.1, 3.05, 11.6 + s * 1.01), (1.1, 3.05, 11.6 + s * 1.01), (1.1, 3.85, 11.6 + s * 1.01), (-1.1, 3.85, 11.6 + s * 1.01), 'g_pane_dim', uv=(-1.1, 0, 1.1, .8), both=True) for s in (-1, 1)]
    for s in (-1, 1): [p.quad(*[(s * 1.86, y, z) for y, z in ((1.5, z0), (1.5, z0 + .9), (2.2, z0 + .9), (2.2, z0))], 'g_pane_busy', uv=(-.45, 0, .45, .7), both=True, col=(.3 + .2 * i, .4, 0, 1)) for i, z0 in enumerate((11.2, 12.6, 14.0))]
    p.cyl((0, 1.1, -17), (0, 4.6, -17), .05, 'g_paint', seg=6, col=(.6, .58, .5)); p.tube([(-1.6, 1.4, 16.2), (-1.6, 3.0, 16.2)], .02, 'g_galva', 5); p.tube([(1.6, 1.4, 16.2), (1.6, 3.0, 16.2)], .02, 'g_galva', 5); p.tube([(-1.6, 2.95, 16.2), (0, 2.8, 16.2), (1.6, 2.95, 16.2)], .006, 'joinery', 4); [p.quad((x, 2.85, 16.2), (x + .42, 2.85, 16.2), (x + .40, 2.2, 16.24), (x + .02, 2.22, 16.24), 'g_cloth', both=True, col=k) for x, k in ((-1.3, (.7, .7, .68)), (-.75, (.15, .22, .4)), (-.2, (.5, .1, .1)), (.4, (.7, .7, .68)), (.95, (.12, .12, .12)))]; [p.lathe([(.30, -.08), (.32, .0), (.30, .08), (.16, .08), (.16, -.08), (.30, -.08)], 'g_rubber', 12, T(s * (W + .1), .15, z) @ R('z', 90)) for s in (-1, 1) for z in (-12, -4, 4, 11)]
@maker
def swan(p):
    """a mute swan, afloat at y 0, looking along +z, neck curved, wings a little raised: he is not pleased"""
    w = dict(col=(.86, .85, .82)); body = [(-.62, .02, .20), (-.50, .11, .21), (-.30, .185, .17), (-.05, .22, .15), (.18, .19, .14), (.33, .10, .15), (.40, .03, .18)]; C = [[(math.cos(a) * r_ * 1.0, y + math.sin(a) * r_ * .85, z) for a in np.linspace(0, 6.283, 14, endpoint=False)] for z, r_, y in body]; p.ring(C, 'g_snow', **w)
    for s in (-1, 1): W = [[(s * (.10 + .16 * math.sin(t * 2.6)) * (1 - .25 * k), .20 + .17 * math.sin(t * 2.2) + .05 * k, .20 - .74 * t - .06 * k) for k in (0, 1)] for t in np.linspace(0, 1, 9)]; p.ring(W, 'g_snow', close=False, both=True, **w); [p.ring([[(s * (.21 - .02 * j) * math.sin(math.pi * min(1, t + .12)) , .17 + .05 * j + .13 * math.sin(t * 3), .16 - .80 * t + q * .05) for q in (0, 1)] for t in np.linspace(0, 1, 7)], 'g_snow', close=False, both=True, col=(.80, .79, .76)) for j in range(3)]
    N = curve([(0, .20, .34), (0, .33, .46), (0, .50, .44), (0, .66, .36), (0, .76, .37), (0, .80, .44)], 5); p.tube(N, np.linspace(.062, .036, len(N)), 'g_snow', 10, **w); p.ring([[(math.cos(a) * r_, y + math.sin(a) * r_, z) for a in np.linspace(0, 6.283, 10, endpoint=False)] for z, r_, y in ((.40, .025, .80), (.44, .047, .81), (.49, .045, .80), (.54, .028, .785))], 'g_snow', **w); p.ring([[(math.cos(a) * r_ * 1.2, y + math.sin(a) * r_ * .7, z) for a in np.linspace(0, 6.283, 8, endpoint=False)] for z, r_, y in ((.53, .027, .785), (.59, .021, .765), (.645, .014, .75), (.655, .004, .748))], 'g_paint', col=(.62, .22, .03)); p.lathe([(.001, .02), (.014, .012), (.014, -.004)], 'g_rubber', 8, T(0, .81, .54)); [p.lathe([(.001, .006), (.007, 0)], 'g_rubber', 6, T(s * .040, .815, .505)) for s in (-1, 1)]
# ------------------------------------------------------------------ docks
CONTC = [(.55, .08, .05), (.05, .14, .30), (.08, .28, .16), (.62, .36, .04), (.42, .42, .40), (.18, .06, .05), (.05, .25, .30), (.30, .30, .32)]
@maker
def container(p, c='0', L='12_2'):
    L = float(L); q = dict(col=CONTC[int(c)]); h, w = 2.6, 2.44; [p.box((sx * (L / 2 - .08), h / 2, sz * (w / 2 - .08)), (.16, h, .16), 'g_paint', **q) for sx in (-1, 1) for sz in (-1, 1)]; [p.box((0, y, sz * (w / 2 - .07)), (L - .3, .14, .12), 'g_paint', **q) for y in (.07, h - .07) for sz in (-1, 1)]; [p.box((sx * (L / 2 - .07), y, 0), (.12, .14, w - .3), 'g_paint', **q) for y in (.07, h - .07) for sx in (-1, 1)]
    for sz in (-1, 1): p.quad(*[(x * sz, y, sz * (w / 2 - .045)) for x, y in ((-L / 2 + .1, .1), (L / 2 - .1, .1), (L / 2 - .1, h - .1), (-L / 2 + .1, h - .1))], 'g_box', long=0, off=(0, 0), **q)
    p.quad((-L / 2 + .05, h - .03, -w / 2 + .05), (L / 2 - .05, h - .03, -w / 2 + .05), (L / 2 - .05, h - .03, w / 2 - .05), (-L / 2 + .05, h - .03, w / 2 - .05), 'g_box', both=True, **q); p.quad((-L / 2 + .04, .1, -w / 2 + .1), (-L / 2 + .04, .1, w / 2 - .1), (-L / 2 + .04, h - .1, w / 2 - .1), (-L / 2 + .04, h - .1, -w / 2 + .1), 'g_box', both=True, **q)
    p.quad((L / 2 - .04, .1, -w / 2 + .1), (L / 2 - .04, .1, w / 2 - .1), (L / 2 - .04, h - .1, w / 2 - .1), (L / 2 - .04, h - .1, -w / 2 + .1), 'g_paint', both=True, **q); [p.cyl((L / 2, .1, z), (L / 2, h - .1, z), .022, 'g_galva', seg=5) for z in (-.85, -.3, .3, .85)]; [p.box((L / 2 + .02, 1.1, z), (.05, .06, .3), 'g_galva') for z in (-.7, .5)]; p.box((L / 2, h / 2, 0), (.03, h - .2, .03), 'black_ex'); p.sol = [(-L / 2, L / 2, 0, h, -w / 2, w / 2)]
def stack(x, z, ry, plan, L='12_2', seed=1):
    """containers in piles: plan is a list of heights, side by side"""
    r = rr(seed)
    for i, n in enumerate(plan):
        for k in range(n): m = T(x, 0, z) @ R('y', ry) @ T(r.uniform(-.12, .12), 2.61 * k, i * 2.62); put('container.%d.%s' % (r.randrange(8), L), 0, 0, 0, 180 if r.random() < .5 else 0, M=m, solid=k == 0)
def girder(p, a, b, w, m='g_paint', col=(1, 1, 1), n=None, r=.05, tri=True, h=None):
    """a lattice beam from a to b: four chords and diagonals"""
    a, b = A(a, float), A(b, float); L = np.linalg.norm(b - a); h = h or w; F = frame(a, b - a); n = n or max(2, int(L / max(w, h) / 1.1)); c = [(sy * h / 2, sz * w / 2) for sy in (-1, 1) for sz in (-1, 1)]
    with p.at(F):
        [p.box((L / 2, y, z), (L, r * 1.6, r * 1.6), m, col=col) for y, z in c]
        for i in range(n):
            x0, x1 = L * i / n, L * (i + 1) / n
            for z in (-w / 2, w / 2): p.box(((x0 + x1) / 2, 0, z), (math.hypot(x1 - x0, h), r, r), m, col=col, rot=R('z', (1 if i % 2 else -1) * math.degrees(math.atan2(h, x1 - x0))))
            for y in (-h / 2, h / 2): p.box(((x0 + x1) / 2, y, 0), (math.hypot(x1 - x0, w), r, r), m, col=col, rot=R('y', (1 if i % 2 else -1) * math.degrees(math.atan2(w, x1 - x0))))
@maker
def crane(p, c='y'):
    """a harbour crane on four legs, jib up, along x"""
    q = dict(col=dict(y=(.52, .33, .03), g=(.10, .20, .17), r=(.35, .05, .03), b=(.06, .14, .28))[c]); H_ = 11.
    for sx in (-1, 1):
        for sz in (-1, 1): p.box((sx * 3.6, H_ / 2, sz * 3.6), (.55, H_, .55), 'g_paint', rot=R('z', sx * 6) @ R('x', -sz * 6), **q); p.box((sx * 4.2, .4, sz * 4.2), (1.5, .7, .5), 'g_paint', col=(.05, .05, .05))
        p.box((sx * 3.9, 2.6, 0), (.35, .5, 7.8), 'g_paint', **q); p.box((0, 2.6, sx * 3.9), (7.8, .5, .35), 'g_paint', **q); girder(p, (sx * 3.9, 2.8, -3.6), (sx * 3.2, 10, 3.2), .1, col=q['col'], n=1)
    p.box((0, H_, 0), (6.8, .7, 6.8), 'g_paint', **q); p.cyl((0, H_ + .3, 0), (0, H_ + 1.4, 0), 1.5, 'g_paint', seg=14, col=(.06, .06, .065)); p.box((-1.4, H_ + 3.2, 0), (6.2, 3.4, 3.4), 'g_paint', **q); p.box((2.5, H_ + 3.0, 1.2), (1.8, 2.2, 1.6), 'g_paint', col=(.5, .5, .48)); p.quad((3.42, H_ + 2.8, .45), (3.42, H_ + 2.8, 1.95), (3.42, H_ + 3.9, 1.95), (3.42, H_ + 3.9, .45), 'glass_dark', both=True); tip = (21, H_ + 24, 0); girder(p, (1.8, H_ + 3.4, 0), tip, 1.1, col=q['col'], n=22, r=.07); girder(p, (-1, H_ + 4.8, 0), (-2.4, H_ + 11, 0), 1.0, col=q['col'], n=6); [p.tube([(-2.4, H_ + 11, z), (12, H_ + 17.4, z)], .03, 'black_ex', 4) for z in (-.4, .4)]; p.tube([tip, (21, 9, 0)], .03, 'black_ex', 4); p.box((21, 8.6, 0), (.5, .9, .4), 'g_paint', col=(.5, .33, .03)); p.sol = [(-4.8, 4.8, 0, 3, -4.6, 4.6)]
def silo(p, x, z, n, r_=3.2, h=24, col=(.72, .70, .66), ax=0, m='g_conc'):
    [p.lathe([(r_, 0), (r_, h), (r_ - .3, h + .2), (.001, h + .3)], m, 16, T(x + (i * r_ * 1.98 if ax == 0 else 0), 0, z + (i * r_ * 1.98 if ax else 0)), hard=True, col=col) for i in range(n)]; L = n * r_ * 2; c = (x + (L / 2 - r_ if ax == 0 else 0), h + 2, z + (L / 2 - r_ if ax else 0)); p.box(c, (L if ax == 0 else 4, 3.6, 4 if ax == 0 else L), m, col=c3(col, .85))
@maker
def windmast(p): p.lathe([(1.9, 0), (1.1, 62)], 'g_far', 14, col=(.62, .64, .66)); p.box((0, 63, .6), (2.6, 2.8, 7), 'g_far', col=(.62, .64, .66))
@maker
def windblades(p):      # turns about z at its own middle
    p.lathe([(.001, 1.6), (.9, 1.1), (1.2, 0), (1.2, -1)], 'g_far', 12, R('x', 90), col=(.6, .62, .64)); [p.quad(*[tuple((R('z', a * 120) @ A((x, y, 0, 1)))[:3]) for x, y in ((-.9, 1), (.9, 1), (.25, 34), (-.15, 34))], 'g_far', both=True, col=(.62, .64, .66)) for a in range(3)]
def warehouse(p, M, L, h, D, col, m='g_brick', seed=1, bay=5.5, rise=2.4, roof='g_sheet', door=True, rc=(.4, .42, .44), light_=True):
    """a shed with its gable or its long side to us, by the length given"""
    f = H(p, M, seed); n = max(1, int(L / bay)); b = L / n; holes = [(b * i + b * .22, b * i + b * .78, h * .52, h * .82) for i in range(n)] if light_ else []; dr = [(b * i + b * .2, b * i + b * .8, 0, h * .44) for i in range(n) if door and i % 2 == seed % 2]; f.wall(0, L, 0, h, m, holes + dr, col=col)
    for q in holes: f.win((q[0] + q[1]) / 2, q[2], q[1] - q[0], q[3] - q[2], 'grid', (1, 1, 1), .16, m, col, 'g_conc', pane='g_pane_office')
    with f.at():
        p.quad((0, .003, -.4), (0, .003, .01), (L, .003, .01), (L, .003, -.4), 'g_conc', both=True, col=(.5, .5, .5))
        for q in dr: f.slats(q[0], q[1], .02, q[3], -.12, f.r.choice(((.10, .18, .26), (.30, .30, .29), (.24, .06, .04))), .14); [p.quad((x, 0, -.13), (x, 0, 0), (x, q[3], 0), (x, q[3], -.13), m, both=True, col=col) for x in q[:2]]; p.quad((q[0], q[3], -.13), (q[1], q[3], -.13), (q[1], q[3], 0), (q[0], q[3], 0), m, both=True, col=col)
    f.trim(0, L, h - .25, h, .12, 'g_conc'); m in ('g_brick', 'g_brickd', 'g_brickw') and [f.trim(b * i - .2, b * i + .2, 0, h - .25, .10, m, c3(col, .9)) for i in range(n + 1)]; f.roof(L, h, 'gable', D, rise, roof, rc, gm=m, gc=col, chim=0)
# ------------------------------------------------------------------ trams
def rails(p, a, b, gauge=1.0, y=.005, m='g_galva', slot=True, n=1):
    """two rails let into the ground, from a to b (x, z)"""
    a, b = A(a, float), A(b, float); e = (b - a) / np.hypot(*(b - a)); s = A((-e[1], e[0])); L = float(np.hypot(*(b - a))); ry = -math.degrees(math.atan2(e[1], e[0])); c = (a + b) / 2
    for k in (-1, 1): q = c + s * k * gauge / 2; p.box((q[0], y, q[1]), (L, .016, .065), m, rot=R('y', ry)); slot and p.box((q[0] - s[0] * k * .055, y - .004, q[1] - s[1] * k * .055), (L, .014, .045), 'black_ex', rot=R('y', ry))
@maker
def tramcar(p, c='w', part='mid', L='7'):
    """a piece of a tram, 2.3 wide, looking along +z. part: head, mid or tail"""
    L = float(L); q = dict(w=(.62, .62, .58), y=(.58, .40, .03), b=(.05, .16, .34), k=(.03, .032, .035), r=(.66, .60, .44), o=(.62, .24, .03), s=(.42, .44, .46), n=(.62, .62, .58))[c]; W = 1.15; low = (.05, .055, .06); two = dict(r=(.42, .03, .03), n=(.05, .16, .34)).get(c); z0, z1 = -L / 2, L / 2; end = part in ('head', 'tail')
    sec = lambda z, k=1, dy=0: [(-W * k, .28, z), (-W * k, 1.05 + dy, z), (-W * k * .97, 2.75, z), (-W * .72 * k, 3.18, z), (W * .72 * k, 3.18, z), (W * k * .97, 2.75, z), (W * k, 1.05 + dy, z), (W * k, .28, z)]
    p.ring([sec(z0), sec(z1 - (1.3 if end else 0))], 'g_paint', close=False, hard=True, both=True, col=q)
    if end: p.ring([sec(z1 - 1.3), sec(z1 - .5, .92), sec(z1, .74)], 'g_paint', close=False, both=True, col=q); p.quad((-.80, 1.15, z1 + .01), (.80, 1.15, z1 + .01), (.86, 2.65, z1 - .22), (-.86, 2.65, z1 - .22), 'glass_dark', both=True); p.quad((-.86, .3, z1 + .005), (.86, .3, z1 + .005), (.84, 1.15, z1 + .005), (-.84, 1.15, z1 + .005), 'g_paint', both=True, col=two or q); [p.box((s * .55, .72, z1 + .02), (.26, .14, .05), 'lens' if part == 'head' else 'lens_red') for s in (-1, 1)]; p.box((0, 2.86, z1 - .16), (1.2, .22, .06), 'g_bulb')
    p.box((0, 3.26, -.3), (1.5, .2, L * .5), 'g_galva'); zb = z1 - (1.6 if end else .15); n = max(2, int((zb - z0) / 1.45)); zs = np.linspace(z0 + .15, zb, n + 1); lean = lambda s, y, d=0: s * (W * (1 - .03 * max(0, (y - 1.05) / 1.7)) + d)
    wall = lambda s, a, b, y0, y1, m, d, **k: p.quad(*[(lean(s, y, d), y, z) for y, z in ((y0, a), (y0, b), (y1, b), (y1, a))], m, both=True, **k)
    for s in (-1, 1):
        # one dark ribbon from end to end, the panes and the two leaves of each door set in it
        wall(s, zs[0] - .06, zs[-1] + .06, 1.06, 2.62, 'black_ex', .006)
        for i in range(n):
            a, b = zs[i] + .035, zs[i + 1] - .035
            if i == n // 2: wall(s, a - .05, b + .05, .30, 2.62, 'black_ex', .010); [wall(s, u, v, .36, 2.56, 'g_pane_cafe', .016, uv=(-.35, -.6, .35, 1.5), col=(.2, .4, 0, 1)) for u, v in ((a, (a + b) / 2 - .02), ((a + b) / 2 + .02, b))]; p.box((lean(s, 2.68, .02), 2.68, (a + b) / 2), (.05, .07, .5), 'g_bulb')
            else: wall(s, a, b, 1.12, 2.55, 'g_pane_cafe', .012, uv=(-.6, 0, .6, 1.4), col=(.2, .4, 0, 1))
        two and wall(s, z0, zb, .30, 1.06, 'g_paint', .003, col=two)
        p.box((s * W, .22, 0), (.05, .24, L - .3), 'g_paint', col=low); p.box((s * (W + .004), .74, (z0 + zb) / 2), (.012, .05, zb - z0), 'g_paint', col=(.7, .7, .66))
    p.ring([[(-W * .93, .34, z), (-W * .93, 2.9, z), (W * .93, 2.9, z), (W * .93, .34, z)] for z in (z0 - .37, z0 + .02)], 'g_rubber', close=False, hard=True, both=True) if part != 'tail' else None
    [p.box((0, .24, z), (1.7, .3, 1.7), 'black_ex') for z in ((0,) if part == 'mid' else (-.5,))]
def tram(name, x, z0, z1, c='w', every=140, first=25, speed=8, y=-.1, stopAt=-1, stop=0, n=4, along='z', x1=None):
    """a whole tram as one moving group. along z at x, or along x (then z0 is its z and x..x1 the way)"""
    way = [(x, y, z0), (x, y, z1)] if along == 'z' else [(x, y, z0), (x1, y, z0)]; mover(name, 'pass', way=way, every=every, first=first, speed=speed, stopAt=stopAt, stop=stop)
    for i in range(n): put('tramcar.%s.%s' % (c, 'head' if i == 0 else 'tail' if i == n - 1 else 'mid'), 0, 0, -7.35 * i, 180 if i == n - 1 else 0, group=name)
# ------------------------------------------------------------------ far things
def ridge(name, pts, y0, col, m='g_far', dy=0, teeth=0, seed=1, thick=0, snow=None):
    """a line of hills or mountains along points (x, z, height), one strip from y0 up. teeth: how ragged. snow: (height share, colour) of a white top"""
    r = rr(seed); P_ = [A(q, float) for q in pts]; Q = []
    for a, b in zip(P_, P_[1:]):
        n = max(2, int(np.hypot(*(b - a)[:2]) / 6)); Q += [a + (b - a) * i / n for i in range(n)]
    Q.append(P_[-1]); Q = A(Q); n = len(Q); h = Q[:, 2].copy()
    for o in range(1, 6): h += teeth * (noise(np.stack([np.arange(n) * .11 * 2 ** o, np.full(n, seed * 3.7)], -1), seed + o) - .5) * 2 / 1.7 ** o * (Q[:, 2] / max(Q[:, 2].max(), 1))
    p = P(name, 'far', 'Prop', False); rows = 7; V, C = [], []
    for j in range(rows + 1):
        t = j / rows; y = y0 + (h - y0) * t; wob = (noise(np.stack([np.arange(n) * .5, np.full(n, j * 1.3)], -1), seed + 9) - .5) * teeth * .5 * (0 < j < rows); V.append(np.stack([Q[:, 0], y + wob + dy, Q[:, 1]], -1)); g = noise(np.stack([np.arange(n) * .35, np.full(n, j * .8)], -1), seed + 4)[:, None]; c = A(col)[None] * (.72 + .5 * g)
        if snow is not None: k = np.clip((t - snow[0] + (g - .5) * .45) / .16, 0, 1); c = c * (1 - k) + A(snow[1])[None] * (.80 + .3 * g) * k
        C.append(np.concatenate([np.clip(c, 0, 1), np.ones((n, 1))], 1))
    V, C = np.concatenate(V), np.concatenate(C); i = (np.arange(rows)[:, None] * n + np.arange(n - 1)[None]).ravel(); F = np.stack([i, i + 1, i + n + 1, i + n], -1); p.add(V, F, m, np.tile((0, .55, 0), (len(V), 1)) + A((0, 0, .8)) * np.sign(-Q[:, 1].mean()), 'box', col=C, both=True); p.done(draw=False)
def woods(name, x0, x1, z0, z1, n, seed=1, kind='wood', s=(.8, 1.2), bud=False):
    """a belt of trees, each one a thing"""
    r = rr(seed); [put('tree.%s.%d%s' % (kind, r.randrange(3), '.1' if bud and r.random() < .5 else ''), r.uniform(x0, x1), 0, r.uniform(z0, z1), r.uniform(0, 360), r.uniform(*s), solid=False, shadow=False) for _ in range(n)]
def archbridge(name, x, z0, z1, h=9, rise=22, w=12, col=(.36, .40, .42)):
    """a steel arch over a river, the road hanging under it, along z"""
    p = P(name, 'far', 'Prop', False); L = abs(z1 - z0); a, b = min(z0, z1), max(z0, z1); q0, q1 = a + L * .22, b - L * .22; p.box((x, h, (a + b) / 2), (w, 1.4, L + 60), 'g_far', col=col); [p.box((x + s * w / 2, h + 1.2, (a + b) / 2), (.15, 1.0, L + 60), 'g_far', col=c3(col, .8)) for s in (-1, 1)]; Z = np.linspace(q0, q1, 25); Y = h + rise * (1 - ((Z - (q0 + q1) / 2) / ((q1 - q0) / 2)) ** 2)
    for s in (-1, 1):
        X = x + s * (w / 2 - .3); p.tube([(X, y, z) for z, y in zip(Z, Y)], .75, 'g_far', 6, col=col); p.tube([(X, max(h, y - 3.2 + 2.2 * abs(z - (q0 + q1) / 2) / ((q1 - q0) / 2)), z) for z, y in zip(Z, Y)], .4, 'g_far', 5, col=col); [p.box((X, (h + y) / 2, z), (.16, y - h, .16), 'g_far', col=col) for z, y in zip(Z, Y)]
    [p.box((x, y, z), (w, .5, .5), 'g_far', col=col) for z, y in zip(Z, Y) if y > h + 7]; [p.box((x, h / 2 - 3, z), (w + 3, h + 6, 4), 'g_conc', col=(.8, .78, .74)) for z in (q0, q1, a - 6, b + 6)]; p.done(draw=False)
def stonebridge(name, x0, x1, z, n=9, h=7.5, w=9, col=(.62, .52, .40), statues=True, y=-3):
    """an old bridge on round arches, along x"""
    p = P(name, 'far', 'Prop', False); L = (x1 - x0) / n
    for i in range(n):
        a = x0 + L * i; an = np.linspace(0, math.pi, 11); hole = [(a + L / 2 - math.cos(t) * L * .38, y + math.sin(t) * (h - y) * .72) for t in an]; [p.quad((hole[k][0], hole[k][1], z + s * w / 2), (hole[k + 1][0], hole[k + 1][1], z + s * w / 2), (hole[k + 1][0], h, z + s * w / 2), (hole[k][0], h, z + s * w / 2), 'g_stucco3', col=col, both=True) for k in range(10) for s in (-1, 1)]; [p.quad((hole[k][0], hole[k][1], z - w / 2), (hole[k + 1][0], hole[k + 1][1], z - w / 2), (hole[k + 1][0], hole[k + 1][1], z + w / 2), (hole[k][0], hole[k][1], z + w / 2), 'g_stucco3', col=c3(col, .6), both=True) for k in range(10)]; p.box((a, (y + h) / 2, z), (L * .24, h - y, w + 3), 'g_stucco3', col=col)
        if statues: [(p.box((a, h + 1.7, z + s * (w / 2 - .3)), (1.3, 1.6, 1.0), 'g_far', col=c3(col, .5)), p.lathe([(.55, 2.4), (.45, 3.4), (.6, 4.0), (.25, 4.5), (.28, 4.9), (.01, 5.1)], 'g_far', 7, T(a, h, z + s * (w / 2 - .3)), col=(.10, .10, .10))) for s in (-1, 1)]
    p.box(((x0 + x1) / 2, h + .5, z), (x1 - x0, 1.0, w + .4), 'g_stucco3', col=col); p.done(draw=False)
# ------------------------------------------------------------------ the Ruhr
def gasometer(p, x, z, r_=34, h=112, col=(.20, .22, .22)):
    p.lathe([(r_, 0), (r_, h), (r_ - .5, h + 1), (6, h + 7), (.01, h + 8)], 'g_far', 40, T(x, 0, z), hard=True, col=col); [p.lathe([(r_ + .9, y - .5), (r_ + .9, y + .5)], 'g_far', 40, T(x, 0, z), col=c3(col, .7)) for y in np.arange(10, h, 11)]; [p.box((x + math.cos(a) * (r_ + .5), h / 2, z + math.sin(a) * (r_ + .5)), (.9, h, .9), 'g_far', col=c3(col, .75), rot=R('y', -math.degrees(a))) for a in np.linspace(0, 6.283, 24, endpoint=False)]
def pipes(name, a, b, y=6.2, radii=(.45, .3, .22), leg=9, col=((.42, .43, .42), (.30, .12, .07), (.34, .36, .33)), arch=()):
    """a bundle of pipes on steel legs from a to b (x, z). arch: (at, width) in metres along it where the pipes jump over a gate"""
    p = P(name, 'pipes'); a, b = A(a, float), A(b, float); e = b - a; L = float(np.hypot(*e)); e /= L; F = np.eye(4); F[:3, 0] = (e[0], 0, e[1]); F[:3, 2] = (-e[1], 0, e[0]); F[:3, 3] = (a[0], 0, a[1]); leg_ = dict(col=(.16, .20, .18))
    with p.at(F):
        z = -.9
        for k, r_ in enumerate(radii):
            z += r_ + .1; q = [(0, y + r_, z)]
            for at, w in arch: q += [(at - w / 2, y + r_, z), (at - w / 2, y + 2.6 + r_, z), (at + w / 2, y + 2.6 + r_, z), (at + w / 2, y + r_, z)]
            q.append((L, y + r_, z)); [p.tube([q[i], q[i + 1]], r_, 'g_paint' if k != 1 else 'g_rust', 10, col=col[k % 3]) for i in range(len(q) - 1)]; [p.lathe([(r_ + .06, -.05), (r_ + .06, .05), (.01, .05)], 'g_galva', 10, T(x, y + r_, z) @ R('z', 90)) for x in np.arange(leg / 2, L, leg)]; z += r_
        for x in np.arange(1, L, leg):
            if any(abs(x - at) < w / 2 - .2 for at, w in arch): continue
            for s in (-1, 1): p.box((x, y / 2, s * .95), (.22, y, .20), 'g_paint', **leg_)
            p.box((x, y - .1, 0), (.24, .24, 2.5), 'g_paint', **leg_); [p.box((x, y * .5, 0), (.08, math.hypot(1.9, y * .8), .08), 'g_paint', rot=R('x', s * math.degrees(math.atan2(1.9, y * .8))), **leg_) for s in (-1, 1)]; c = F @ A((x, 0, 0, 1)); solid(c[0] - .25, c[0] + .25, 0, 3, c[2] - 1.1, c[2] + 1.1) if abs(e[0]) > .7 else solid(c[0] - 1.1, c[0] + 1.1, 0, 3, c[2] - .25, c[2] + .25)
    p.done()
def viaduct(name, x, z0, z1, y=9.5, w=22, span=24, col=(.60, .59, .56), rail=True):
    """a motorway on concrete legs across the end of the view, along z"""
    p = P(name, 'viaduct'); L = z1 - z0; c = (z0 + z1) / 2; p.box((x, y - .3, c), (w, .6, L), 'g_conc', col=col); [p.box((x + s * w * .27, y - 1.5, c), (2.2, 2.0, L), 'g_conc', col=c3(col, .9)) for s in (-1, 1)]; [p.box((x + s * (w / 2 - .15), y + .5, c), (.3, 1.1, L), 'g_conc', col=col) for s in (-1, 1)]
    for z in np.arange(z0 + span / 2, z1, span): [p.box((x + s * w * .27, (y - 2.4) / 2, z), (1.6, y - 2.4, 2.2), 'g_conc', col=c3(col, .85)) for s in (-1, 1)]; p.box((x, y - 2.7, z), (w * .86, 1.0, 2.0), 'g_conc', col=c3(col, .88)); [solid(x + s * w * .27 - .8, x + s * w * .27 + .8, 0, 5, z - 1.1, z + 1.1) for s in (-1, 1)]
    for s in (-1, 1):
        if rail: [p.box((x + s * (w / 2 - .1), y + 1.9, z), (.10, 1.8, .10), 'g_galva') for z in np.arange(z0, z1, 4)]; p.quad((x + s * (w / 2 - .1), y + 1.05, z0), (x + s * (w / 2 - .1), y + 1.05, z1), (x + s * (w / 2 - .1), y + 2.8, z1), (x + s * (w / 2 - .1), y + 2.8, z0), 'g_sheet', both=True, col=(.35, .42, .40), nu=int(L / 8), long=2)
    p.done(draw=False)
def headframe(p, x, z, h=52, col=(.16, .10, .08)):
    """a winding tower: four legs, two slanting ones, two wheels"""
    [p.box((x + sx * 3, h / 2, z + sz * 3), (.9, h, .9), 'g_far', col=col) for sx in (-1, 1) for sz in (-1, 1)]; [p.box((x, y, z + s * 3), (6, .6, .6), 'g_far', col=col) for y in np.arange(6, h, 7) for s in (-1, 1)]; [p.box((x + s * 3, y, z), (.6, .6, 6), 'g_far', col=col) for y in np.arange(6, h, 7) for s in (-1, 1)]; [p.box((x + 13, h * .47, z + s * 3), (1.1, h * 1.1, 1.1), 'g_far', col=col, rot=R('z', 24)) for s in (-1, 1)]; [p.lathe([(4.2, -.25), (4.6, -.25), (4.6, .25), (4.2, .25), (4.2, -.25)], 'g_far', 24, T(x + 1, y, z) @ R('x', 90), hard=True, col=col) for y in (h + 1, h - 9)]; p.box((x + .5, h - 4, z), (9, .7, 7.6), 'g_far', col=col)
@maker
def kiosk(p):
    """a Trinkhalle: a yellow brick hut with a hatch, a roof that sticks out, a shelf to lean on, magazines, an ice cream flag. The hatch looks to -z"""
    p.box((0, 1.35, .9), (4.4, 2.7, 2.4), 'g_brickw', col=(.86, .72, .40)); p.box((0, 2.80, .5), (5.4, .22, 3.8), 'g_paint', col=(.45, .06, .04)); p.box((0, 3.18, -.95), (4.2, .60, .12), 'g_paint', col=(.12, .02, .02)); sign(p, 's_trink', T(0, 3.18, -1.015) @ R('y', 180), 1.15, True)
    p.box((-.5, 1.62, -.31), (2.0, 1.15, .02), 'black_ex'); p.quad((.5, 1.05, -.325), (-1.5, 1.05, -.325), (-1.5, 2.2, -.325), (.5, 2.2, -.325), 'g_pane_cafe', uv=(-1, .3, 1, 1.45), col=(.3, .4, 0, 1)); p.box((-.5, 1.0, -.55), (2.3, .05, .5), 'g_galva'); p.box((1.55, 1.3, -.34), (.85, 1.9, .08), 'g_paint', col=(.05, .06, .07)); [sign(p, n, T(1.36 + .38 * (i % 2), .75 + .55 * (i // 2), -.385) @ R('y', 180), .55) for i, n in enumerate(('q_floh', 'q_nacht', 'q_demo', 'q_tin', 'q_zimmer', 'q_moth'))]; sign(p, 'm_trink', T(-2.0, 1.65, -.306) @ R('y', 180), .85)
    [p.lathe([(.035, 1.03), (.035, 1.18), (.013, 1.24), (.013, 1.29)], 'g_paint', 8, T(-1.35 + .16 * i, 0, -.62), col=(.12, .06, .02)) for i in range(4)]; p.tube([(2.45, 2.6, -.6), (2.9, 3.0, -.75)], .015, 'g_galva', 5); p.quad((2.55, 2.68, -.63), (2.9, 3.0, -.75), (3.2, 2.5, -.8), (2.85, 2.2, -.7), 'g_cloth', both=True, col=(.10, .30, .65)); p.box((0, 2.66, -1.0), (4.0, .05, .08), 'g_lampwarm'); p.sol = [(-2.25, 2.25, 0, 3, -.32, 2.15)]
@maker
def hightable(p): p.lathe([(.34, 1.08), (.35, 1.10), (.34, 1.12), (.001, 1.12)], 'g_paint', 18, col=(.5, .5, .48)); p.cyl((0, .03, 0), (0, 1.08, 0), .03, 'g_galva', seg=8); p.lathe([(.26, 0), (.24, .03), (.04, .05)], 'g_galva', 16); p.sol = [(-.25, .25, 0, 1.1, -.25, .25)]
# ------------------------------------------------------------------ Berlin: the elevated line
def elevated(name, x, z0, z1, y=6.0, w=7.4, span=14, col=(.085, .15, .105)):
    """a railway on green steel legs, along z: fish-bellied girders, riveted posts with capitals, two tracks, a rail to hold on to"""
    p = P(name, 'elevated'); q = dict(col=col); L = z1 - z0; c = (z0 + z1) / 2
    for s in (-1, 1):
        X = x + s * (w / 2 - 1.2)
        for z in np.arange(z0, z1 - .1, span):
            Z = np.linspace(z, z + span, 9); dep = [.75 + .55 * math.sin(math.pi * (q_ - z) / span) for q_ in Z]; [p.quad((X, y - dep[i], Z[i]), (X, y - dep[i + 1], Z[i + 1]), (X, y, Z[i + 1]), (X, y, Z[i]), 'g_paint', both=True, long=2, **q) for i in range(8)]; [p.box((X, y - (dep[i] + dep[i + 1]) / 2, (Z[i] + Z[i + 1]) / 2), (.34, .07, math.hypot(span / 8, dep[i + 1] - dep[i]) + .02), 'g_paint', rot=R('x', math.degrees(math.atan2(dep[i + 1] - dep[i], span / 8))), **q) for i in range(8)]; [p.box((X + t * .05, y - dep[i] / 2, Z[i]), (.03, dep[i], .10), 'g_paint', **q) for i in range(9) for t in (-1, 1)]
            p.lathe([(.34, 0), (.34, .5), (.22, .7), (.19, 1.2), (.17, y - 2.0), (.20, y - 1.9), (.34, y - 1.45), (.40, y - 1.1)], 'g_paint', 12, T(X, 0, z), **q); p.box((X, .15, z), (.95, .30, .95), 'stone'); [p.box((X, y - 1.15, z + t * .55), (.14, .16, 1.2), 'g_paint', rot=R('x', t * 38), **q) for t in (-1, 1)]; solid(X - .4, X + .4, 0, 3, z - .4, z + .4)
        p.box((X, y + .05, c), (.42, .10, L), 'g_paint', **q); [p.box((x + s * w / 2, y + .55 + .45 * k, c), (.05, .05, L), 'g_paint', **q) for k in (0, 1)]; [p.box((x + s * w / 2, y + .5, z), (.06, 1.1, .06), 'g_paint', **q) for z in np.arange(z0, z1, 1.75)]
    [p.box((x, y - .55, z), (w - 1.6, .5, .22), 'g_paint', **q) for z in np.arange(z0, z1 + .1, span / 4)]; p.box((x, y + .06, c), (w, .14, L), 'g_plate', col=(.8, .8, .8)); [p.box((x + s, y + .22, c), (.07, .16, L), 'g_galva') for s in (-2.45, -1.0, 1.0, 2.45)]; [p.box((x + s, y + .15, z), (2.3, .08, .24), 'g_wood', col=(.5, .45, .4)) for s in (-1.72, 1.72) for z in np.arange(z0, z1, 1.4)]; p.done(draw=False)
@maker
def ubahn(p, part='mid'):
    """a carriage of the yellow underground, 12.5 m, along z"""
    L = 12.5; y_ = dict(col=(.62, .42, .02)); W = 1.15; end = part != 'mid'; z0, z1 = -L / 2, L / 2; sec = lambda z, k=1, t=0: [(-W * k, .25, z), (-W, .7, z), (-W, 2.45, z), (-W * .86, 2.9 - t, z), (-W * .45, 3.12 - t, z), (W * .45, 3.12 - t, z), (W * .86, 2.9 - t, z), (W, 2.45, z), (W, .7, z), (W * k, .25, z)]; p.ring([sec(z0), sec(z1)], 'g_paint', close=False, hard=True, **y_); p.box((0, .14, 0), (2.0, .3, L - .3), 'black_ex')
    for s in (-1, 1):
        for i, (a, b, d) in enumerate(((-5.6, -4.4, 1), (-4.1, -1.7, 0), (-1.3, -.1, 1), (.1, 1.3, 1), (1.7, 4.1, 0), (4.4, 5.6, 1))): p.quad(*[(s * (W + .008), y, z) for y, z in ((1.35, a), (1.35, b), (2.4, b), (2.4, a))], 'g_pane_cafe', uv=(-.6, 0, .6, 1.05), both=True, col=(.1 * i, .4, 0, 1)); d and [p.box((s * (W + .004), 1.35, z), (.012, 2.1, .03), 'black_ex') for z in (a - .04, (a + b) / 2, b + .04)]
        p.box((s * (W + .004), .78, 0), (.01, .10, L - .1), 'g_paint', col=(.03, .03, .03))
    if end: p.quad((-W, .3, z1 + .005), (W, .3, z1 + .005), (W, 1.3, z1 + .005), (-W, 1.3, z1 + .005), 'g_paint', both=True, **y_); [p.quad((x0, 1.35, z1 + .01), (x1, 1.35, z1 + .01), (x1, 2.45, z1 + .01), (x0, 2.45, z1 + .01), 'glass_dark', both=True) for x0, x1 in ((-1.02, -.36), (-.30, .30), (.36, 1.02))]; p.quad((-W, 1.3, z1), (W, 1.3, z1), (W * .86, 2.9, z1), (-W * .86, 2.9, z1), 'g_paint', both=True, **y_); [p.box((s * .78, .82, z1 + .02), (.22, .16, .05), 'g_lampwarm' if part == 'head' else 'g_red') for s in (-1, 1)]; p.box((0, 2.62, z1 + .02), (.9, .22, .03), 'g_bulb')
def ubahn_train(name, x, z0, z1, y, n=5, every=170, first=15, speed=8.5):
    mover(name, 'pass', way=[(x, y, z0), (x, y, z1)], every=every, first=first, speed=speed, polite=0); [put('ubahn.%s' % ('head' if i == 0 else 'tail' if i == n - 1 else 'mid'), 0, 0, -12.75 * i, 180 if i == n - 1 else 0, group=name) for i in range(n)]
# ------------------------------------------------------------------ railway land
@maker
def catenary(p, w='24'):
    """a portal over several tracks, along z from 0 to -w: two masts, a lattice beam, insulators"""
    w = float(w); g = dict(col=(.34, .38, .37))
    for z in (0, -w): [p.box((sx * .22, 3.9, z + sz * .22), (.09, 7.8, .09), 'g_paint', **g) for sx in (-1, 1) for sz in (-1, 1)]; [p.box((0, y, z + sz * .22), (.44, .06, .05), 'g_paint', rot=R('z', 38 * (1 if i % 2 else -1)), **g) for i, y in enumerate(np.arange(.4, 7.6, .5)) for sz in (-1, 1)]; p.box((0, .15, z), (.9, .3, .9), 'g_conc')
    girder(p, (0, 7.6, 0), (0, 7.6, -w), .5, col=g['col'], n=int(w / .9), r=.045); p.sol = [(-.4, .4, 0, 3, -.4, .4), (-.4, .4, 0, 3, -w - .4, -w + .4)]
def railway(name, x0, x1, zs, y=.0, step=.65, near=70):
    """tracks along x at every z of zs, on ballast, with sleepers where one can see them"""
    p = P(name, 'rail', 'Prop', False); grid(p, x0, x1, min(zs) - 2.4, max(zs) + 2.4, y, 'g_ballast', 5, 1.2, lambda x, z: (0 * x, .3 + 0 * x, 0 * x, 0 * x + 1))
    for z in zs: [p.box((0 + (x0 + x1) / 2, y + .26, z + s * .7175), (x1 - x0, .15, .07), 'g_rust') for s in (-1, 1)]; [p.box(((x0 + x1) / 2, y + .34, z + s * .7175), (x1 - x0, .012, .06), 'g_galva') for s in (-1, 1)]; [p.box((x, y + .12, z), (.26, .16, 2.5), 'g_conc' if int(z) % 2 else 'g_wood', col=(.6, .58, .54)) for x in np.arange(max(x0, -near), min(x1, near), step)]
    p.done(draw=False)
@maker
def sbahn(p, part='mid', c='r'):
    """a carriage of a commuter train, 17 m, along z"""
    L = 17.; q = dict(col=dict(r=(.42, .03, .03), w=(.62, .62, .60), g=(.05, .20, .12))[c]); W = 1.45; end = part != 'mid'; z0, z1 = -L / 2, L / 2; sec = lambda z, k=1., dy=0: [(-W * k, .45, z), (-W * k, 2.0, z), (-W * k * .97, 3.1 - dy, z), (-W * .6 * k, 3.75 - dy, z), (W * .6 * k, 3.75 - dy, z), (W * k * .97, 3.1 - dy, z), (W * k, 2.0, z), (W * k, .45, z)]; p.ring([sec(z0), sec(z1 - (1.6 if end else 0))] + ([sec(z1 - .5, .97, .25), sec(z1, .86, 1.0)] if end else []), 'g_paint', close=False, hard=True, **q); p.box((0, .42, 0), (2.4, .5, L - 1), 'black_ex')
    n = 7
    for s in (-1, 1):
        for i in range(n): a = z0 + .5 + (L - 2.6) * i / n; b = a + (L - 2.6) / n - .3; d = i in (1, 5); p.quad(*[(s * (W + .008), y, z) for y, z in ((1.0 if d else 1.75, a), (1.0 if d else 1.75, b), (2.75, b), (2.75, a))], 'g_pane_cafe', uv=(-.6, 0, .6, 1.05), both=True, col=(.1 * i, .4, 0, 1))
        p.box((s * (W + .004), .78, 0), (.012, .30, L - 2), 'g_paint', col=(.55, .55, .54))
    if end: p.quad((-1.12, 1.75, z1 + .03), (1.12, 1.75, z1 + .03), (1.05, 2.72, z1 - .33), (-1.05, 2.72, z1 - .33), 'glass_dark', both=True); [p.box((s * .85, 1.2, z1 + .01), (.30, .16, .06), 'g_lampwarm' if part == 'head' else 'g_red') for s in (-1, 1)]; p.quad((-W * .86, .5, z1), (W * .86, .5, z1), (W * .86, 1.76, z1), (-W * .86, 1.76, z1), 'g_paint', both=True, **q)
@maker
def goods(p, k='tank'):
    """a goods wagon, 14 m, along z"""
    p.box((0, 1.05, 0), (2.6, .28, 13.6), 'g_rust'); [p.lathe([(.46, -.07), (.46, .07), (.40, .10), (.001, .10)], 'g_plate', 14, T(s * .75, .46, z) @ R('z', 90)) for s in (-1, 1) for z in (-5.2, -3.4, 3.4, 5.2)]
    if k == 'tank': p.lathe([(.01, -6.4), (.9, -6.2), (1.35, -5.8), (1.42, -5.4), (1.42, 5.4), (1.35, 5.8), (.9, 6.2), (.01, 6.4)], 'g_paint', 18, T(0, 2.65, 0) @ R('x', 90), col=(.30, .31, .31)); p.box((0, 4.1, 0), (.8, .3, .8), 'g_paint', col=(.3, .3, .3))
    elif k == 'box': p.box((0, 2.5, 0), (2.6, 2.7, 13.2), 'g_sheet', col=(.42, .20, .12))
    else: [p.box((0, 2.5, z), (2.44, 2.6, 6.0), 'g_box', col=CONTC[i + (3 if k == 'c2' else 0)]) for i, z in enumerate((-3.3, 3.3))]
def train(name, x0, x1, z, cars, y=.34, every=200, first=20, speed=16, L=17.3, polite=0):
    """a train along x. cars: names of its carriages"""
    mover(name, 'pass', way=[(x0, y, z), (x1, y, z)], every=every, first=first, speed=speed, polite=polite); [put(c, 0, 0, -L * i, 180 if c.endswith('tail.' + c[-1]) or '.tail' in c else 0, group=name) for i, c in enumerate(cars)]
# ------------------------------------------------------------------ squares
@maker
def goosegirl(p):
    """a bronze girl with geese in a basin, under an iron arbour. All ours, not the real one"""
    b = dict(col=(.10, .12, .085)); n = 8; an = np.arange(n) * 6.283 / n + .39
    p.lathe([(1.9, 0), (1.9, .12), (1.65, .14), (1.62, .70), (1.74, .76), (1.74, .86), (1.48, .86), (1.46, .30), (.01, .30)], 'stone', n, R('y', 22), hard=True); p.lathe([(1.46, .74), (.01, .74)], 'g_water', 20); p.lathe([(.42, .3), (.42, .9), (.30, .95), (.24, 1.35), (.34, 1.42), (.34, 1.52), (.01, 1.52)], 'stone', 12)
    p.lathe([(.23, 1.52), (.25, 1.62), (.21, 1.85), (.155, 2.10), (.125, 2.22), (.135, 2.35), (.15, 2.46), (.12, 2.58), (.05, 2.63), (.045, 2.68), (.075, 2.74), (.09, 2.82), (.075, 2.90), (.03, 2.945), (.001, 2.95)], 'g_paint', 14, S(1, 1, .82), **b); p.lathe([(.10, 2.79), (.105, 2.86), (.08, 2.93), (.001, 2.97)], 'g_paint', 12, T(0, 0, -.02), **b)
    for s in (-1, 1): p.tube([(s * .14, 2.54, 0), (s * .22, 2.36, .05), (s * .25, 2.16, .13)], [.042, .036, .028], 'g_paint', 7, **b); p.lathe([(.01, -.16), (.09, -.12), (.115, 0), (.08, .12), (.01, .18)], 'g_paint', 9, T(s * .30, 2.02, .10) @ R('x', 70), **b); p.tube(curve([(s * .30, 2.06, .24), (s * .31, 2.16, .33), (s * .32, 2.28, .31), (s * .32, 2.31, .37)], 4), .022, 'g_paint', 6, **b)
    p.lathe([(.01, -.2), (.10, -.14), (.13, 0), (.09, .14), (.01, .2)], 'g_paint', 9, T(.30, 1.66, -.18) @ R('x', 80), **b)
    [p.tube([(math.cos(a) * 1.0, .30, math.sin(a) * 1.0), (math.cos(a) * 1.0, 2.9, math.sin(a) * 1.0), (math.cos(a) * .72, 3.5, math.sin(a) * .72), (math.cos(a) * .12, 3.95, math.sin(a) * .12), (0, 4.3, 0)], .024, 'ironwork', 6, 4) for a in an[::2]]; [p.lathe([(1.0, y), (1.03, y + .02), (1.0, y + .04)], 'ironwork', 20) for y in (1.9, 2.9)]; rn = rr(5); [p.box((math.cos(a) * r_ + rn.uniform(-.05, .05), y, math.sin(a) * r_), (.10, .07, .02), 'g_hedge', rot=R('y', rn.uniform(0, 180)) @ R('x', rn.uniform(0, 90))) for a in np.linspace(0, 6.283, 40) for r_, y in ((1.02, rn.uniform(2.6, 3.0)), (.8, rn.uniform(3.2, 3.5)))]
    [p.tube(curve([(math.cos(a) * .3, 1.2, math.sin(a) * .3), (math.cos(a) * .6, 1.3, math.sin(a) * .6), (math.cos(a) * .95, .76, math.sin(a) * .95)], 4), .010, 'glass_clear', 5) for a in an[1::2]]; p.sol = [(-1.7, 1.7, 0, 3, -1.7, 1.7)]
@maker
def goal(p): [p.cyl((s * 3.66, 0, 0), (s * 3.66, 2.44, 0), .06, 'joinery', seg=8) for s in (-1, 1)]; p.cyl((-3.72, 2.44, 0), (3.72, 2.44, 0), .06, 'joinery', seg=8); [p.tube([(s * 3.66, 2.44, 0), (s * 3.66, 2.1, .9), (s * 3.66, 0, 1.6)], .025, 'g_galva', 5) for s in (-1, 1)]; [p.tube([(x, 2.44, 0), (x, 2.1, .9), (x, 0, 1.6)], .006, 'joinery', 3) for x in np.arange(-3.4, 3.5, .34)]; [p.tube([(-3.66, y, z), (3.66, y, z)], .006, 'joinery', 3) for y, z in ((2.1, .9), (1.4, 1.13), (.7, 1.37), (.1, 1.57))]
@maker
def scrap(p, k='0'):
    """a figure welded from what fell off lorries"""
    q = dict(col=(.95, .9, .85)); k = int(k); r = rr(k + 3)
    if k == 0:      # a rooster as high as a van
        [p.tube([(s * .35, 0, .1), (s * .32, .9, -.1), (s * .25, 1.7, .05)], .06, 'g_rust', 7) for s in (-1, 1)]; [p.tube([(s * .35, .04, .1), (s * .35 + dx, .03, .1 + dz)], .035, 'g_rust', 5) for s in (-1, 1) for dx, dz in ((0, .5), (.25, .35), (-.25, .35), (0, -.3))]; p.lathe([(.01, -1.0), (.45, -.8), (.75, -.2), (.70, .4), (.40, .9), (.01, 1.1)], 'g_rust', 10, T(0, 2.3, 0) @ R('x', 65), hard=True, **q); p.tube([(0, 2.7, .7), (0, 3.4, 1.0), (0, 3.9, 1.0)], [.34, .24, .20], 'g_rust', 8); p.lathe([(.01, 0), (.26, .1), (.24, .4), (.01, .5)], 'g_rust', 8, T(0, 3.85, 1.05)); p.lathe([(.10, 0), (.01, .42)], 'g_paint', 6, T(0, 4.05, 1.25) @ R('x', 90), col=(.55, .35, .03)); [p.lathe([(.01, -.02), (.16, 0), (.01, .02)], 'g_paint', 10, T(0, 4.42 - .05 * abs(i), 1.0 - i * .16) @ R('z', 90), col=(.45, .03, .02)) for i in (-1, 0, 1, 2)]; [p.tube(curve([(0, 2.5, -.8), (r.uniform(-.5, .5), 3.3, -1.5 - .1 * i), (r.uniform(-.9, .9), 3.0 - .15 * i, -2.2 - .06 * i)], 5), [.05 - .003 * j for j in range(11)], 'g_rust', 5) for i in range(8)]
    else:           # a robot that waits tables
        p.box((0, 1.5, 0), (.9, 1.2, .6), 'g_rust', **q); p.box((0, 2.4, 0), (.6, .5, .5), 'g_galva'); [p.cyl((s * .15, 2.45, .25), (s * .15, 2.45, .33), .09, 'g_bulb', seg=12) for s in (-1, 1)]; [p.tube([(s * .25, .9, 0), (s * .3, .45, .05), (s * .28, 0, 0)], .09, 'g_rust', 8) for s in (-1, 1)]; [p.box((s * .28, .05, .1), (.28, .1, .5), 'g_plate') for s in (-1, 1)]; p.tube([(.45, 1.9, 0), (.8, 1.6, .2), (.85, 1.9, .7)], .06, 'g_galva', 7); p.tube([(-.45, 1.9, 0), (-.8, 1.4, 0), (-.7, .9, .2)], .06, 'g_galva', 7); p.lathe([(.36, 0), (.38, .02), (.01, .02)], 'g_galva', 20, T(.85, 1.95, .75)); [p.lathe([(.035, 0), (.035, .16), (.013, .22), (.013, .28)], 'g_paint', 8, T(.85 + dx, 1.97, .75 + dz), col=(.12, .06, .02)) for dx, dz in ((.1, 0), (-.1, .1), (0, -.14))]
    p.sol = [(-.5, .5, 0, 2, -.5, .5)]
@maker
def hut(p, c='r', n=''):
    """a wooden hut 3.2 x 2.4 with a hatch to -z and a tin roof"""
    q = dict(col=dict(r=(.95, .42, .30), b=(.5, .62, .75), n=(.85, .68, .48), g=(.5, .66, .45))[c]); p.box((0, 1.2, 0), (3.2, 2.4, 2.4), 'g_plank', **q); p.quad((1.2, 1.05, -1.21), (-1.2, 1.05, -1.21), (-1.2, 2.05, -1.21), (1.2, 2.05, -1.21), 'g_pane_cafe', uv=(-1.2, .3, 1.2, 1.3), col=(.3, .4, 0, 1)); p.box((0, 1.0, -1.38), (2.7, .05, .40), 'g_wood', **q); p.box((0, 2.62, -1.75), (2.7, .05, 1.0), 'g_wood', rot=R('x', 14), **q); [p.quad(*[(x, y, z) for x, y, z in ((-1.8, 2.35, s * 1.5), (1.8, 2.35, s * 1.5), (1.8, 3.05, 0), (-1.8, 3.05, 0))], 'g_sheet', both=True, col=(.34, .36, .36)) for s in (-1, 1)]; [p.add([(x, 2.4, -1.2), (x, 2.4, 1.2), (x, 3.0, 0)], [(0, 1, 2)], 'g_wood', None, 'box', both=True, **q) for x in (-1.6, 1.6)]; p.box((0, 2.24, -1.24), (2.4, .05, .05), 'g_lampwarm'); p.sol = [(-1.6, 1.6, 0, 2.6, -1.22, 1.2)]
