"""Upper deck of the nightliner: front nook, sixteen bunks, back lounge. bl.py run Tools/Set/Bus/upper.py"""
import importlib, sys, os
sys.path.insert(0, os.path.expanduser('~/vibecoding/DaySheet/Tools/Set/Bus')); import kit, props, mats
for q in (mats, kit, props): importlib.reload(q)
from kit import *; from props import *
FU, CU, W0 = 2.22, 3.90, 1.205          # floor, ceiling, inside of the outer wall
XB, PITCH = -3.01, 1.95; XR = XB + 4 * PITCH + .02; XE = 6.90   # first bunk partition, one bunk, start of the back lounge, back wall
FACE = .335                             # front of the bunks, from the middle of the alley
STAIR = (-5.02, -3.55, -.855, -.295)    # opening in the floor
# which bunk is which: pair from the front, side (1 = right, the pavement), level (0 low). Number 14 is the player's: low, right, next to the hatch.
BUNKS = [(3, -1, 0), (3, 1, 1), (2, -1, 0), (2, 1, 0), (0, -1, 0), (0, 1, 0), (0, -1, 1), (0, 1, 1), (1, -1, 0), (1, -1, 1), (2, -1, 1), (2, 1, 1), (3, 1, 0), (1, 1, 1), (1, 1, 0), (3, -1, 1)]
LV = [dict(base=.15, top=.26, roof=.835, b0=.0, b1=.31, w0=.44, w1=.775, rail=.822), dict(base=.885, top=.995, roof=1.68, b0=.835, b1=1.045, w0=1.10, w1=1.385, rail=1.635)]
def P_(n, **k): return Part('U_' + n, 'upper', **k)
def side(x, s): return T(x, FU, 0) @ S(1, 1, s)     # bunk frame: x from the foot, y from the deck, z out from the alley

def floors():
    p = P_('floor'); a, b, c, d = STAIR
    for x0, x1, z0, z1 in ((-6.75, a, -W0, W0), (a, b, -W0, c), (a, b, d, W0), (b, XB, -W0, W0)): p.quad((x0, FU, z0), (x1, FU, z0), (x1, FU, z1), (x0, FU, z1), 'carpet', nu=max(1, int((x1 - x0) / .5)), nv=max(1, int((z1 - z0) / .5)), off=(0, 0), long=0)
    p.quad((XB, FU, -FACE), (XR, FU, -FACE), (XR, FU, FACE), (XB, FU, FACE), 'carpet', nu=16, off=(0, 0), long=0); p.quad((XR, FU, -W0), (XE, FU, -W0), (XE, FU, W0), (XR, FU, W0), 'carpet', nu=5, nv=5, off=(0, 0), long=0)
    for x0, z0, x1, z1 in ((a, d, b, d), (a, c, b, c), (a, c, a, d), (b, c, b, d)): p.box(((x0 + x1) / 2, FU - .038, (z0 + z1) / 2), (abs(x1 - x0) + .02, .084, abs(z1 - z0) + .02), 'alu', r=.006)
    p.done((((0, FU, 0)), 9, 25, 30))

def partitions():
    p = P_('partitions')
    for s in (-1, 1):
        for i in range(5):
            x = XB + i * PITCH
            with p.at(side(x, s)):
                if 0 < i < 4:
                    p.box((0, .84, (FACE + W0) / 2 + .01), (.030, 1.68, W0 - FACE), 'felt_wall', r=.003)
                    for y in (.62, 1.36): p.box((-.0165, y - .02, .90), (.006, .16, .34), 'lining', r=.003); p.box((.0165, y - .02, .90), (.006, .16, .34), 'lining', r=.003)   # padded where a head goes
                p.box((0, .84, FACE + .012), (.060, 1.68, .046), 'wood', r=.012, seg=2)
                if 0 < i < 4:   # a folding step, polished by socks
                    p.box((.0, .47, FACE - .038), (.115, .014, .055), 'alu', r=.005, seg=2); [p.box((.0, .47, FACE - .062 + q * .017), (.10, .017, .004), 'rubber', r=.001) for q in range(3)]; p.box((0, .485, FACE - .009), (.125, .055, .008), 'alu', r=.003)
                    p.tube([(0, 1.07, FACE - .008), (0, 1.08, FACE - .040), (0, 1.20, FACE - .044), (0, 1.32, FACE - .040), (0, 1.33, FACE - .008)], .009, 'alu', 10, 5)
    # walls with the doorways at both ends of the alley
    for x, nm in ((XB - .02, 'front'), (XR, 'back')):
        for s in (-1, 1): p.box((x, FU + .84, s * (.31 + W0) / 2), (.040, 1.68, W0 - .31), 'wood', r=.004, long=1)
        p.box((x, FU + 1.655, 0), (.040, .05, .62), 'wood', r=.004)
        for s in (-1, 1): p.box((x, FU + .82, s * .316), (.052, 1.64, .014), 'alu', r=.004)
        p.box((x, FU + 1.636, 0), (.052, .014, .632), 'alu', r=.004); p.box((x, FU + .004, 0), (.055, .008, .62), 'alu', r=.003)
    p.done((((1, FU + .7, 0)), 8, 30, 28))

def sliding(name, x, face, slid):
    """a sliding door on the outer face of an end wall. slid 0 shut, 1 open"""
    p = P_(name); p.tag = dict(door='slide', dz=.58); z = -.58 * slid
    with p.at(T(x + face * .036, FU, z)):
        p.box((0, .82, 0), (.024, 1.60, .66), 'wood_dark', r=.006, long=1); p.lathe([(.095, -.015), (.115, -.015), (.115, .015), (.095, .015), (.095, -.015)], 'alu', 28, T(0, 1.22, 0) @ R('z', 90), hard=True); p.lathe([(.096, 0), (.001, 0)], 'acrylic', 24, T(0.0135, 1.22, 0) @ R('z', -90)); p.lathe([(.096, 0), (.001, 0)], 'acrylic', 24, T(-.0135, 1.22, 0) @ R('z', 90))
        for f in (-1, 1): p.box((f * .014, .82, .275), (.010, .16, .030), 'alu', r=.004); p.box((f * .0165, .82, .275), (.008, .13, .016), 'black', r=.003)
    return p

def ceiling():
    p = P_('ceiling'); hx = XB + 2 * PITCH; h = .285
    # alley: pale lining with a hole for the hatch
    for x0, x1 in ((XB, hx - h), (hx + h, XR)): p.quad((x0, CU, -.42), (x1, CU, -.42), (x1, CU, .42), (x0, CU, .42), 'lining', nu=8, off=(0, 0), long=0)
    for s in (-1, 1): p.quad((hx - h, CU, s * h), (hx + h, CU, s * h), (hx + h, CU, s * .42), (hx - h, CU, s * .42), 'lining', off=(0, 0), long=0)
    # the hatch: the only daylight in here
    for a, b, d in (((hx, CU + .02, h - .012), (2 * h, .07, .03), 0), ((hx, CU + .02, -h + .012), (2 * h, .07, .03), 0), ((hx - h + .012, CU + .02, 0), (.03, .07, 2 * h), 0), ((hx + h - .012, CU + .02, 0), (.03, .07, 2 * h), 0)): p.box(a, b, 'white', r=.010, seg=2)
    p.box((hx, CU + .052, 0), (2 * h - .03, .008, 2 * h - .03), 'acrylic', r=.002); p.tube([(hx - .09, CU + .035, -.20), (hx - .08, CU + .012, -.20), (hx + .08, CU + .012, -.20), (hx + .09, CU + .035, -.20)], .008, 'black', 8, 4); sheet(p, 'lift', T(hx, CU - .0004, h + .055) @ R('x', 90) @ R('z', 180), .95)
    # lamps, a detector, the speaker nobody can turn off, seams
    for i in range(4):
        x = XB + (i + .5) * PITCH; p.lathe([(.036, 0), (.036, -.004), (.026, -.006), (.024, .004)], 'chrome', 20, T(x, CU, 0)); p.lathe([(.025, 0.001), (.001, .001)], 'led', 16, T(x, CU - .003, 0) @ S(1, -1, 1))
    x = XB + 3.06 * PITCH; p.lathe([(.055, 0), (.052, -.022), (.030, -.030), (.001, -.031)], 'white', 24, T(x, CU, .10)); p.cyl((x + .03, CU - .026, .10), (x + .03, CU - .029, .10), .002, 'led_red', seg=6)
    for x in (XB + .97 * PITCH + .5,): p.lathe([(.062, 0), (.062, -.004), (.056, -.007), (.001, -.005)], 'black', 24, T(x, CU, -.08))
    for i in range(1, 4): p.box((XB + i * PITCH, CU - .001, 0), (.012, .003, .84), 'alu', r=.001) if i != 2 else None
    # back lounge ceiling and nook ceiling, curved down to the walls
    for x0, x1 in ((-6.72, XB - .04), (XR + .02, XE)):
        z = [-W0, -W0 + .015, -1.12, -.98, -.80, -.4, 0, .4, .80, .98, 1.12, W0 - .015, W0]; y = [CU - .20, CU - .14, CU - .055, CU - .018, CU - .002, CU, CU, CU, CU - .002, CU - .018, CU - .055, CU - .14, CU - .20]; n = 6
        V = A([(x0 + (x1 - x0) * i / n, b, a) for i in range(n + 1) for a, b in zip(z, y)]); k = len(z); F = [(i * k + j, i * k + j + 1, (i + 1) * k + j + 1, (i + 1) * k + j) for i in range(n) for j in range(k - 1)]; p.add(V, F, 'lining', smooth_normals(V, A(F), np.tile((0, -1, 0), (len(V), 1))), 'box', off=(0, 0), long=0)
    p.done((((1, FU + .9, 0)), 7, 20, 10))

def shells():
    """the outer wall as seen from inside, every bunk with its own window and blind"""
    p = P_('walls'); g = 1.262
    for s in (-1, 1):
        for i in range(4):
            for l in LV:
                with p.at(side(XB + i * PITCH, s)):
                    top = l['roof'] if l is LV[0] else 1.54; x0, x1, a, b, y0, y1 = .015, 1.935, .22, 1.66, l['w0'], l['w1']; z = W0
                    for q in ((x0, a, l['base'], top), (b, x1, l['base'], top), (a, b, l['base'], y0), (a, b, y1, top)): p.quad((q[0], q[2], z), (q[1], q[2], z), (q[1], q[3], z), (q[0], q[3], z), 'felt_wall', nu=3, nv=2, off=(0, 0), long=0)
                    # frame, reveal, the blind and its cassette
                    o = rrect(a - .022, y0 - .022, b + .022, y1 + .022, .035, 6); hole = rrect(a, y0, b, y1, .020, 6); p.prism(o, z - .010, z + .002, 'black', 'xy', [hole], back=True); R0 = A([(x, y, z - .010) for x, y in hole]); R1 = R0 + (0, 0, g - z + .010); p.ring([R0, R1], 'black', caps=(False, False))
                    p.box(((a + b) / 2, y1 - .018, z + .018), (b - a - .006, .034, .034), 'grey', r=.010, seg=2)
                    hero = (i, s) == (1, 1) and l is LV[0]; bot = y0 + (.17 if hero else .016) + (.0 if l is LV[0] else .006);      # the player's own blind was never pulled all the way down
                    n = 12; U, V_ = np.meshgrid(np.linspace(0, 1, 3), np.linspace(0, 1, n * 2 + 1), indexing='ij'); P0 = np.stack([a + .009 + (b - a - .018) * U, y1 - .03 + (bot - y1 + .03) * V_, z + .020 + .0055 * np.where(np.arange(n * 2 + 1) % 2, 1, -1)[None] * np.ones_like(U)], -1).reshape(-1, 3); k = n * 2 + 1; F = [(u * k + v, u * k + v + 1, (u + 1) * k + v + 1, (u + 1) * k + v) for u in range(2) for v in range(k - 1)]; p.add(P0, F, 'blind', None, 'box', both=True)
                    p.box(((a + b) / 2, bot, z + .020), (b - a - .014, .012, .018), 'alu', r=.004, seg=2); p.box(((a + b) / 2, bot - .004, z + .008), (.06, .010, .012), 'black', r=.003)
                    # the ledge where everything ends up
                    t = l['top'] + .055; p.box((.975, t - .009, 1.165), (1.92, .018, .080), 'wood', r=.006, seg=2); p.box((.975, t + .008, 1.129), (1.92, .030, .008), 'alu', r=.003)
                    if l is LV[1]: V = A([(x, y, w) for x in (.015, .5, 1.0, 1.5, 1.935) for w, y in ((FACE - .02, 1.68), (.80, 1.678), (.98, 1.662), (1.10, 1.628), (1.17, 1.585), (W0, 1.54))]); F = A([(i * 6 + j, i * 6 + j + 1, (i + 1) * 6 + j + 1, (i + 1) * 6 + j) for i in range(4) for j in range(5)]); p.add(V, F, 'lining', smooth_normals(V, F, np.tile((0, -1, 0), (30, 1))), 'box', off=(0, 0), long=0)
                    else: p.quad((.015, l['roof'], FACE), (1.935, l['roof'], FACE), (1.935, l['roof'], W0), (.015, l['roof'], W0), 'felt_ceiling', nu=6, nv=3, off=(i * 1.3, 0), long=0)
    p.done((((0, FU + .8, .9)), 5, 180, 15))

def frames():
    """boards, plinth, curtain rails, mattresses, sockets, vents"""
    p = P_('frames')
    for n, (i, s, k) in enumerate(BUNKS):
        l = LV[k]; hero = n == 14
        with p.at(side(XB + i * PITCH, s)):
            p.box((.975, (l['b0'] + l['b1']) / 2 + (.045 if k == 0 else 0), FACE + .014), (1.89, l['b1'] - l['b0'] - (.09 if k == 0 else 0), .028), 'wood', r=.010, seg=2, long=0)
            if k == 0: p.box((.975, .045, FACE + .045), (1.92, .09, .02), 'black', r=.002); p.box((.975, .082, FACE + .030), (1.86, .008, .010), 'led_alley', r=.002); p.quad((.0, .15, FACE), (1.95, .15, FACE), (1.95, .15, W0), (0, .15, W0), 'black')
            # what the board above is made of, seen from the pillow
            if k == 0:
                for x in (.42, 1.02, 1.62): p.box((x, l['roof'] - .004, .77), (.045, .008, .86), 'wood', r=.003); [p.lathe([(.0052, 0), (.0040, -.0022), (.001, -.0024)], 'steel', 10, T(x, l['roof'] - .008, z)) for z in (.40, .68, .95, 1.16)]
            p.box((.975, l['rail'] + .003, .326), (1.90, .012, .018), 'alu', r=.003)
            if k == 1: p.box((.975, 1.655, .318), (1.90, .048, .012), 'wood', r=.004, long=0)
            p.box((.975, l['top'] - .056, .745), (1.905, .108, .755), 'sheet', r=.030, seg=3, sub=(6, 1, 3), puff=(0, .004, 0), col=(.86, .87, .90) if n % 3 else (.55, .60, .70))
            y = l['top']; w = R('y', -90)
            with p.at(T(1.9345, y, 0) @ w):   # head wall, x runs along the depth from here
                socket(p, T(1.045, .30, 0), 2); usb(p, T(.945, .30, 0)); sheet(p, 'v230', T(1.02, .362, .0008), .75)
            q = l['roof'] - .002 - (.0 if k == 0 else .012); p.lathe([(.034, 0), (.034, -.006), (.026, -.010), (.022, -.004), (.001, -.002)], 'black', 22, T(1.50, q, .74)); p.lathe([(.017, -.004), (.014, -.016), (.001, -.018)], 'grey', 16, T(1.50, q, .74) @ R('x', 14)); [p.box((1.50, q - .013, .74 + d), (.030, .006, .0016), 'black', r=.0005) for d in (-.008, 0, .008)]
            sheet(p, 'no%d' % (n + 1), T(.10, l['b1'] - .05, FACE - .0002) @ R('y', 180), 1.0, 'print')
    p.done((((1, FU + .8, .4)), 4.2, 160, 20))

def lamps():
    p = P_('bunk_lamps')
    for n, (i, s, k) in enumerate(BUNKS):
        with p.at(side(XB + i * PITCH, s) @ T(1.9345, LV[k]['top'], 0) @ R('y', -90)): lamp(p, T(.865, .40 if k == 0 else .44, 0), 'led_read')
    p.done()

def curtain(name, i, s, k, open_, seed):
    """heavy pleated cloth on runners. the same threads in both positions, so the game can slide from one to the other"""
    l = LV[k]; g = np.random.default_rng(seed); nx, ny = 150, 12; pl = 15; y1 = l['rail'] - .004; y0 = l['b1'] - .055; u = np.linspace(0, 1, nx + 1); v = np.linspace(0, 1, ny + 1); U, V_ = np.meshgrid(u, v, indexing='ij'); w1 = 1.86 - .012 * g.random(); f1 = lambda x, q: noise(np.stack([x, 0 * x + q], -1), seed)
    gap = (.075 if seed == 14 else .03 + .05 * g.random()); foot = .018 + gap - (.030 if seed == 14 else .02) * V_ ** 1.5 * (1 if g.random() < .7 else -1); wide = 1.936 - foot if not open_ else .285 + .05 * V_ * f1(U * 2, 5)
    warp = u + .012 * np.sin(u * 9 + seed) + (f1(u * 7, 1) - .5) * .02; warp = (warp - warp[0]) / (warp[-1] - warp[0]); X = (.018 if open_ else foot) + warp[:, None] * wide; ph = u * pl * 2 * math.pi + (f1(u * 5, 2) - .5) * 3.4 + (f1(u * 13, 4) - .5) * 1.5
    if not open_: amp = (.0045 + .0135 * f1(u * 9, 7) ** 1.3)[:, None] * (.50 + .60 * V_ ** .7); Z = .311 + amp * np.sin(ph[:, None] + .9 * V_ * np.sin(u * 21 + seed)[:, None] + .5 * V_ ** 2 * np.sin(u * 53 + seed)[:, None]) - .006 * V_; X = X + .010 * np.cos(ph)[:, None] * (.4 + V_)
    else: amp = (.017 + .008 * f1(u * 11, 7))[:, None] * (.75 + .3 * V_); Z = .300 + amp * np.sin(ph[:, None] + .4 * V_ * np.sin(u * 17)[:, None]) - .008 * V_; X = X + .004 * np.cos(ph)[:, None]
    Y = y1 + (y0 - y1) * V_ + (0 if open_ else .004) * np.sin(ph)[:, None] * (V_ == 1) - .010 * (f1(u * 3, 9)[:, None]) * V_; P = np.stack([X, Y, Z], -1).reshape(-1, 3); q = (np.arange(nx)[:, None] * (ny + 1) + np.arange(ny)[None]).ravel(); F = np.stack([q, q + 1, q + ny + 2, q + ny + 1], -1); real = np.stack([U * 1.86 * 1.45, V_ * (y0 - y1)], -1).reshape(-1, 2)
    p = Part('C_%s_%02d' % (name, seed), 'curtains'); p.tag = dict(bunk=seed, state=name)
    with p.at(side(XB + i * PITCH, s)): p.add(P, F, 'curtain', smooth_normals(P, F, np.tile((0, 0, -1), (len(P), 1))), real, both=True)
    o = p.done(draw=False); o.hide_viewport = o.hide_render = open_

def bed(n, state):
    """duvet and pillow, slept in or thrown back"""
    i, s, k = BUNKS[n]; l = LV[k]; g = random.Random(n * 7 + 1); p = Part('B_%s_%02d' % (state, n), 'beds'); p.tag = dict(bunk=n, state=state); c = [(.36, .42, .52), (.88, .87, .84), (.30, .31, .34), (.50, .44, .40), (.24, .30, .36)][0 if n == 14 else g.randrange(5)]; pc = [(.92, .91, .88), (.55, .60, .70), (.80, .80, .82)][0 if n == 14 else g.randrange(3)]
    with p.at(side(XB + i * PITCH, s) @ T(.975, l['top'] - .001, .365)):
        d = cloth({'in': 'duvet_in', 'out': 'duvet_out'}[state] if n != 15 else 'duvet_flat'); hide(p, d, 'duvet', c, S(.985, 1, .985)); d = cloth('pillow_a' if state == 'in' or n % 3 else 'pillow_b'); hide(p, d, 'sheet', pc, S(1, 1, 1))
        if n == 14 and state == 'in':      # the player's own chest under the duvet, for the eyes of the one who lies there
            pts = A([(.50, .085, .38, .02, .10), (.47, .095, .38, .075, .17), (.36, .10, .38, .095, .185), (.20, .10, .38, .098, .168), (0, .095, .38, .088, .16), (-.2, .09, .38, .078, .145), (-.6, .06, .38, .05, .12)]); q = np.linspace(0, 6, 30); pts = np.stack([np.interp(q, np.arange(7), pts[:, c]) for c in range(5)], 1); an = np.linspace(0, 2 * math.pi, 28, endpoint=False); pts[:, 1] -= .022; pts[:, 3] *= .74; p.ring([[(x, y + h * math.sin(a) + .004 * math.sin(x * 70 + a * 5), z + w * math.cos(a)) for a in an] for x, y, z, h, w in pts], 'jersey', col=(.13, .13, .145))
    o = p.done(draw=n == 14 and state == 'in'); o.hide_viewport = o.hide_render = state == 'out'
def hide(p, d, m, col, M):
    """leaves out what lies on the mattress and is never seen"""
    c = d['V'][d['F']].mean(1); nn = d['N'][d['F']].mean(1); keep_ = ~((c[:, 1] < .035) & (nn[:, 1] < -.35)); p.mesh(dict(V=d['V'], F=d['F'][keep_], N=d['N'], uv=d['uv']), m, M, col=col)

def ends():
    """linings of the nook and the back lounge walls, with their long windows"""
    p = P_('end_walls'); y0, y1 = FU + .52, FU + 1.36
    for x0, x1, wins in ((-6.72, XB - .04, [(-6.35, -5.02), (-4.90, -3.30)]), (XR + .02, XE, [(XR + .22, XE - .28)])):
        for s in (-1, 1):
            z = s * W0; e = [x0] + [q for w in wins for q in w] + [x1]
            for a, b, c, d in [(x0, x1, FU, y0), (x0, x1, y1, CU - .17)] + [(e[i], e[i + 1], y0, y1) for i in range(0, len(e), 2)]: p.quad((a, c, z), (b, c, z), (b, d, z), (a, d, z), 'lining_dark' if d == y0 else 'lining', nu=max(1, int((b - a) / .5)), off=(0, 0), long=0)
            for a, b in wins:
                hole = rrect(a, y0, b, y1, .06, 7); o = rrect(a - .03, y0 - .03, b + .03, y1 + .03, .08, 7); p.prism(o, z - s * .012, z, 'black', 'xy', [hole]); h = A([(x, y, z - s * .012) for x, y in hole]); p.ring([h, h + (0, 0, s * .068)], 'black', caps=(False, False))
    p.quad((XE, FU, -W0), (XE, FU, W0), (XE, CU, W0), (XE, CU, -W0), 'lining', nu=4, nv=3, off=(0, 0)); p.done((((5.8, FU + .8, 0)), 5, 60, 25))

def pleated(p, a, b, y0, y1, z, s, tilt=0, m='blind'):
    """pleated blind across a long window, pulled down to y0"""
    n = int((y1 - y0) / .022); k = 2 * n + 1; ys = np.linspace(y1, y0, k); V = A([(x, y + tilt * (x - a) / (b - a) * (y1 - y) / (y1 - y0 + 1e-6), z + s * .009 * (1 if j % 2 else -1)) for x in np.linspace(a, b, 5) for j, y in enumerate(ys)]); F = [(u * k + v, u * k + v + 1, (u + 1) * k + v + 1, (u + 1) * k + v) for u in range(4) for v in range(k - 1)]; p.add(V, F, m, None, 'box', both=True); p.box(((a + b) / 2, y0 + tilt * .5, z), (b - a, .014, .022), 'alu', r=.004, seg=2, rot=R('z', math.degrees(math.atan2(tilt, b - a)))); p.box(((a + b) / 2, y1 + .012, z), (b - a + .01, .03, .035), 'black', r=.008)

def bench(p, L, D=.52, h=.42, back=.46, m='seat', n=2, arm=False):
    """bench along x, seat towards +z, wall behind at z = 0"""
    p.box((L / 2, (h - .11) / 2, D / 2 - .02), (L, h - .11, D - .04), 'wood_dark', r=.004); w = L / n
    for i in range(n):
        p.box((w * (i + .5), h - .055, D / 2 + .035), (w - .004, .12, D - .05), m, r=.035, seg=3, sub=(5, 1, 4), puff=(0, .014, .004)); p.box((w * (i + .5), h + back / 2 + .015, .065), (w - .004, back, .105), m, r=.035, seg=3, sub=(5, 4, 1), puff=(0, .004, .016), rot=R('x', -7)); p.tube([(w * i + .012, h + .006, D - .012), (w * (i + 1) - .012, h + .006, D - .012)], .0042, 'piping', 6)
        for q in (1, 2): p.tube([(w * i + .02, h + back * q / 3 + .02, .128 - .02 * q), (w * (i + 1) - .02, h + back * q / 3 + .02, .128 - .02 * q)], .0028, 'piping', 5)

def nook():
    p = P_('nook')
    # two benches looking out over the driver's head
    for s in (-1, 1):
        with p.at(T(-5.32 + (-.02 if s > 0 else 0), FU, 0) @ S(-1, 1, s) @ T(0, 0, .30) @ R('y', -90) @ S(1, 1, -1)): bench(p, .84, .50, .40, .44, 'seat_brown')
    # ledge and frame under the big windscreen
    p.box((-6.66, FU + .21, 0), (.16, .42, 2.38), 'lining_dark', r=.02, seg=2); p.box((-6.63, FU + .435, 0), (.24, .03, 2.40), 'wood', r=.010, seg=2)
    for s in (-1, 1): p.box((-6.70, FU + 1.0, s * 1.16), (.10, 1.12, .10), 'black', r=.03, seg=3)
    p.box((-6.70, CU - .10, 0), (.12, .18, 2.40), 'black', r=.03, seg=3); p.box((-6.71, FU + 1.0, 0), (.05, 1.12, .045), 'black', r=.015)
    # night blind, left half way
    for s, y in ((-1, FU + .98), (1, FU + 1.16)): p.quad((-6.655, y, s * .03), (-6.655, y, s * 1.10), (-6.655, CU - .19, s * 1.10), (-6.655, CU - .19, s * .03), 'blind_dark', nv=3, both=True); p.box((-6.655, y, s * .565), (.016, .022, 1.07), 'alu', r=.005)
    # side windows: pleated blinds nobody bothers to straighten
    for s in (-1, 1): pleated(p, -6.34, -5.03, FU + (.86 if s < 0 else 1.0), FU + 1.33, s * (W0 + .02), s, .04 * s); pleated(p, -4.89, -3.31, FU + .64, FU + 1.33, s * (W0 + .02), s, -.03)
    # rail round the stairs
    a, b, c, d = STAIR
    b -= .22      # the rail stops two steps short, so nobody gets stuck between it and the bunk door
    for z in (d + .025,): p.tube([(b - .02, FU, z), (b - .02, FU + .86, z), (b - .10, FU + .92, z), (a + .10, FU + .92, z), (a - .02, FU + .86, z), (a - .02, FU, z)], .016, 'chrome', 12, 5); p.box(((a + b) / 2, FU + .45, z), (b - a - .22, .66, .010), 'lining_dark', r=.004); [p.box((x, FU + .45, z), (.03, .74, .016), 'alu', r=.004) for x in (a + .11, b - .11)]
    p.tube([(a - .03, FU + .02, c), (a - .03, FU + .88, c + .02), (a - .03, FU + .92, c + .12), (a - .03, FU + .92, d - .1), (a - .03, FU + .86, d + .02)], .016, 'chrome', 12, 5)
    b += .22
    # shelf over the outer side of the stairs, full of everybody's things
    p.box(((a + b) / 2, FU + .20, -1.03), (b - a, .40, .35), 'wood_dark', r=.006); p.box(((a + b) / 2, FU + .41, -1.03), (b - a + .02, .025, .37), 'wood', r=.008, seg=2)
    # long cupboard opposite, by the bunk door
    p.box((-4.1, FU + .30, 1.0), (1.55, .60, .40), 'wood_dark', r=.006); p.box((-4.1, FU + .615, .995), (1.58, .030, .43), 'wood', r=.008, seg=2); [p.box((x, FU + .31, .797), (.36, .54, .012), 'wood', r=.004, long=1) for x in (-4.66, -4.28, -3.90, -3.52)]; [p.box((x, FU + .50, .786), (.08, .012, .014), 'alu', r=.003) for x in (-4.66, -4.28, -3.90, -3.52)]
    for x in (-5.9, -4.6, -3.6): p.lathe([(.036, 0), (.036, -.004), (.026, -.006), (.024, .004)], 'chrome', 20, T(x, CU, .0 if x != -4.6 else .4)); p.lathe([(.025, .001), (.001, .001)], 'led', 16, T(x, CU - .003, .0 if x != -4.6 else .4) @ S(1, -1, 1))
    p.done((((-5, FU + .7, 0)), 5.5, 40, 32))

def lounge():
    p = P_('lounge'); a, b = XR + .55, XE - .02
    # a U of sofa, blinds that have not been opened since Hamburg
    with p.at(T(b, FU, 0) @ R('y', -90) @ T(-W0, 0, 0)): bench(p, 2 * W0, .56, .41, .46, 'seat', 4)
    for s in (-1, 1):
        with p.at(T(a if s < 0 else a, FU, s * W0) @ S(1, 1, -s)): bench(p, b - a - .56, .54, .41, .46, 'seat', 2)
        p.box((a - .02, FU + .30, s * (W0 - .27)), (.045, .60, .54), 'wood', r=.012, seg=2, long=1)
        pleated(p, XR + .23, XE - .29, FU + .535, FU + 1.33, s * (W0 + .02), s, .012 * s, 'blind_dark')
        p.box((5.86, FU + 1.60, s * 1.03), (1.90, .012, .02), 'led_warm', r=.003)
    p.box((XE - .16, FU + .90, 0), (.30, .03, 2.40), 'wood', r=.008, seg=2)     # shelf behind the backrest
    # low table, bolted down
    p.lathe([(.12, 0), (.12, .012), (.03, .03), (.028, .34), (.09, .36)], 'steel_black', 24, T(5.93, FU, 0)); p.box((5.93, FU + .375, 0), (.56, .032, .46), 'wood_table', r=.012, seg=2); p.box((5.93, FU + .375, 0), (.575, .022, .475), 'alu', r=.010, seg=2)
    # television on the wall by the door, console on its shelf
    p.box((XR + .05, FU + 1.18, .76), (.045, .50, .84), 'gloss', r=.008, seg=2, col=(.012, .012, .013)); r = pr('tv_still'); p.print_((XR + .0735, FU + 1.185, .76), (0, 0, .405), (0, .228, 0), r[:4], 'screen_on', .0004) if False else p.print_((XR + .0735, FU + 1.185, .76), (0, 0, -.405), (0, .228, 0), r[:4], 'screen_on', .0004)
    p.box((XR + .15, FU + .80, .76), (.26, .025, .80), 'wood', r=.006); p.box((XR + .15, FU + .40, .76), (.28, .78, .84), 'wood_dark', r=.006); [p.box((XR + .296, FU + .40, .76 + z), (.012, .70, .38), 'wood', r=.004, long=1) for z in (-.20, .20)]; p.box((XR + .15, FU + .845, .60), (.22, .055, .28), 'gloss', r=.010, seg=2, col=(.02, .02, .022)); p.box((XR + .262, FU + .845, .66), (.002, .004, .03), 'led_blue', r=.0005); p.box((XR + .14, FU + .84, .98), (.16, .045, .16), 'black', r=.006)
    p.box((XR + .15, FU + .45, -.76), (.28, .90, .84), 'wood_dark', r=.006); p.box((XR + .15, FU + .915, -.76), (.30, .03, .86), 'wood', r=.008, seg=2); [p.box((XR + .296, FU + .45, -.76 + z), (.012, .82, .38), 'wood', r=.004, long=1) for z in (-.20, .20)]
    for x in (5.4, 6.3): p.lathe([(.036, 0), (.036, -.004), (.026, -.006), (.024, .004)], 'chrome', 20, T(x, CU, 0)); p.lathe([(.025, .001), (.001, .001)], 'led', 16, T(x, CU - .003, 0) @ S(1, -1, 1))
    for z in (-1.0, 1.0): p.box((XE - .03, FU + 1.35, z), (.05, .20, .14), 'black', r=.01, seg=2)      # speakers
    p.done((((5.8, FU + .8, 0)), 4.6, 60, 30))

if globals().get('GO', 1):
    coll('upper', True); coll('curtains', True); coll('beds', True); shade(); floors(); partitions(); shells(); frames(); lamps()
    for st in ('in', 'out'): [bed(n, st) for n in range(16)]
    for n, (i, s, k) in enumerate(BUNKS): curtain('shut', i, s, k, False, n); curtain('open', i, s, k, True, n)
    look((1, FU + .8, 0), 5, 30, 20); ceiling(); ends(); nook(); lounge(); sliding('door_front', XB - .02, -1, .90).done(); sliding('door_back', XR, 1, .93).done()
    print('upper deck', sum(len(o.data.polygons) for c in ('upper', 'curtains', 'beds') for o in coll(c).objects), 'faces')
