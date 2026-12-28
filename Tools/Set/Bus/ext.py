"""The bus from outside, and its trailer. bl.py run Tools/Set/Bus/ext.py"""
import importlib, sys, os
sys.path.insert(0, os.path.expanduser('~/vibecoding/DaySheet/Tools/Set/Bus')); import kit, props, mats
for q in (mats, kit, props): importlib.reload(q)
from kit import *; from props import *
FU, FL, W = 2.22, .36, 1.275; FD, MD = (-6.45, -5.55), (.42, 1.30); AX = (-4.35, 2.55, 3.90); XB, PITCH = -3.01, 1.95
def P_(n, **k): return Part('X_' + n, 'outside', **k)
# how far back the nose leans at a height, and its curve from side to side
def nose(y): return float(np.interp(y, [.25, .60, 1.0, 2.1, 2.5, 3.3, 3.75, 3.90, 3.985], [-6.97, -7.02, -7.02, -6.99, -6.97, -6.91, -6.85, -6.78, -6.62]))
def plan(z, n=1.0):
    a = abs(z); return .055 * min(1, a / 1.0) ** 2 + (0 if a < 1.0 else .20 * (1 - math.sqrt(max(0, 1 - ((a - 1.0) / .275) ** 2))))
ZS = np.concatenate([np.linspace(-1.275, -1.0, 9)[:-1], np.linspace(-1.0, 1.0, 13), np.linspace(1.0, 1.275, 9)[1:]])
def face(p, y0, y1, m, z0=-9, z1=9, ny=3, out=0., curve_=None):
    """a piece of the nose between two heights"""
    zs = [z for z in ZS if z0 < z < z1]; zs = ([z0] if z0 > -9 else []) + zs + ([z1] if z1 < 9 else []); ys = np.linspace(y0, y1, ny + 1); V = []; N = []
    for y in ys:
        for z in zs: V.append((nose(y) + plan(z) - out, y, z)); d = 1e-3; N.append((-1, (nose(y + d) - nose(y - d)) / (2 * d), (plan(min(z + d, 1.274)) - plan(max(z - d, -1.274))) / (2 * d)))
    k = len(zs); F = [(i * k + j, i * k + j + 1, (i + 1) * k + j + 1, (i + 1) * k + j) for i in range(ny) for j in range(k - 1)]; N = A(N); N /= np.linalg.norm(N, axis=1, keepdims=True); p.add(V, F, m, N, 'box', off=(0, 0), long=2)

def front():
    p = P_('front'); face(p, .28, .40, 'paint_black', ny=1); face(p, .40, 1.02, 'paint', ny=4); face(p, 1.02, 1.08, 'glass_dark', ny=1)
    for a, b in ((-1.274, -1.13), (1.13, 1.274)): face(p, 1.08, 2.08, 'glass_dark', a, b); face(p, 2.56, 3.72, 'glass_dark', a, b)
    face(p, 1.08, 2.08, 'glass', -1.13, 1.13, 4); face(p, 2.08, 2.14, 'glass_dark', ny=1); face(p, 2.14, 2.50, 'paint', ny=2); face(p, 2.50, 2.56, 'glass_dark', ny=1); face(p, 2.56, 3.72, 'glass', -1.13, 1.13, 5); face(p, 3.72, 3.80, 'glass_dark', ny=1); face(p, 3.80, 3.985, 'paint', ny=5); face(p, 2.20, 2.44, 'glass_dark', -.62, .62, 1, .006)
    # lamps
    for s in (-1, 1):
        z0, z1 = sorted((s * .70, s * 1.19)); face(p, .60, .88, 'gloss_black', z0, z1, 2, .004); face(p, .60, .625, 'lens', z0, z1, 1, .008); face(p, .855, .88, 'lens_orange', z0, z1, 1, .008)
        for z, r, k in ((.80, .070, 1), (.965, .070, 1), (1.10, .048, 0)):
            x = nose(.74) + plan(z) - .002; M = frame_y((x, .74, s * z), (-1, 0, s * .1 * (z > .9))); p.lathe([(r, -.02), (r, .012), (r * .90, .014), (r * .86, .004)], 'chrome', 26, M); p.lathe([(r * .86, .004), (r * .6, .010), (.001, .014)], 'lens', 26, M); k and p.lathe([(r * .30, .0145), (.001, .015)], 'lamp_glow', 14, M)
        x = nose(.45) + plan(1.0); M = frame_y((x, .47, s * .98), (-1, 0, 0)); p.lathe([(.055, -.01), (.055, .010), (.047, .012), (.045, .004), (.001, .012)], 'lens', 22, M)
        # mirrors like ears
        a = [(nose(2.30) + .06, 2.34, s * 1.10), (-7.16, 2.44, s * 1.20), (-7.34, 2.42, s * 1.34), (-7.36, 2.25, s * 1.42), (-7.35, 2.12, s * 1.43)]; p.tube(a, .030, 'paint_black', 12, 6); p.box((-7.34, 1.90, s * 1.44), (.13, .48, .25), 'paint_black', r=.045, seg=4); p.box((-7.27, 1.95, s * 1.44), (.008, .30, .20), 'mirror', r=.003); p.box((-7.27, 1.735, s * 1.44), (.008, .09, .20), 'mirror', r=.003)
        # wipers
        x = nose(1.1); p.tube([(x + .01, 1.05, s * .12), (x - .045, 1.09, s * .14), (x - .05, 1.55, s * .55), (x - .045, 1.80, s * .72)], .010, 'paint_black', 8, 5); p.tube([(x - .030, 1.24, s * .60), (x - .030, 1.95, s * .80)], .008, 'rubber', 6)
        for z in (.35, .85): M = frame_y((nose(3.86) + plan(z) - .005, 3.86, s * z), (-1, .5, 0)); p.lathe([(.022, 0), (.020, .012), (.001, .018)], 'lens_orange', 12, M)
    sheet(p, 'plate_bus', T(nose(.47) - .012, .47, 0) @ R('y', -90), 1, 'print_ex'); p.box((nose(.47) - .004, .47, 0), (.012, .125, .53), 'paint_black', r=.004); sheet(p, 'ex_firm', T(nose(2.32) - .009, 2.32, 0) @ R('y', -90), 1.15, 'print_ex')
    for y, h in ((.36, .02), (1.0, .012)): face(p, y, y + h, 'trim', ny=1, out=.005)
    p.done((((-6, 1.8, 0)), 9, 235, 8))

def flank(s):
    """one side: painted sheet with holes, bonded glass over it"""
    p = P_('side_' + ('r' if s > 0 else 'l')); z = s * W; y1 = 3.62; edge = [(nose(y) + .257, y) for y in np.linspace(y1, .28, 14)]
    bottom = [(edge[-1][0], .28)]
    def notch(a, b, h): bottom.extend([(a, .28), (a, h), (b, h), (b, .28)])
    def arch(x): bottom.extend([(x + .58 * math.cos(q), .50 + .58 * math.sin(q)) for q in np.linspace(math.pi + .385, -.385, 23)])
    if s > 0: notch(FD[0] - .028, FD[1] + .028, FL + 1.86)
    arch(AX[0])
    if s > 0: notch(MD[0] - .028, MD[1] + .028, FL + 1.86)
    arch(AX[1]); arch(AX[2]); bottom.append((6.82, .28)); out = bottom + [(6.82, y1)] + edge[:-1]
    up = rrect(-6.62, FU + .30, 6.70, FU + 1.41, .10, 6); lx = -.02 if s > 0 else -1.52; seg = [(-5.48, lx)] if s > 0 else [(-6.60, lx)]; low = [rrect(a, 1.10, b, 2.02, .09, 6) for a, b in seg]; p.prism(out, z - s * .012, z, 'paint', 'xy', [up] + low)
    # glass bonded on: see-through where there is a window inside, black everywhere else
    wins = [(XB + i * PITCH + .22, XB + i * PITCH + 1.66, FU + a, FU + b) for i in range(4) for a, b in ((.44, .775), (1.10, 1.385))] + [(-6.35, -5.02, FU + .52, FU + 1.36), (-4.90, -3.30, FU + .52, FU + 1.36), (5.03, 6.62, FU + .52, FU + 1.36)]; lw = [(-5.36, -3.62), (-3.32, -1.62), (-1.36, -.10)] if s > 0 else [(-6.52, -5.36), (-3.32, -1.62)]
    g = z + s * .002; o = rrect(-6.63, FU + .29, 6.71, FU + 1.42, .11, 6); hs = [rrect(a, c, b, d, .05, 5) for a, b, c, d in wins]; p.prism(o, z - s * .006, g, 'glass_dark', 'xy', hs); [p.quad((a, c, g - s * .001), (b, c, g - s * .001), (b, d, g - s * .001), (a, d, g - s * .001), 'glass') if s > 0 else p.quad((b, c, g - s * .001), (a, c, g - s * .001), (a, d, g - s * .001), (b, d, g - s * .001), 'glass') for a, b, c, d in wins]
    for (a, b), q in zip(seg, low): p.prism(rrect(a - .01, 1.09, b + .01, 2.03, .10, 6), z - s * .006, g, 'glass_dark', 'xy', [rrect(c, FL + .80, d, FL + 1.60, .06, 5) for c, d in lw])
    for c, d in lw: e = (c, d) if s > 0 else (d, c); p.quad((e[0], FL + .80, g - s * .001), (e[1], FL + .80, g - s * .001), (e[1], FL + 1.60, g - s * .001), (e[0], FL + 1.60, g - s * .001), 'glass')
    for x in (-4.95, -3.05, -1.08, .87, 2.82, 4.80): p.box((x, FU + .855, g), (.010, 1.10, .003), 'paint_black', r=.001)
    # mouldings, flaps, markers, vents
    for y, h, a, b in ((2.13, .030, -6.70, 6.80), (1.045, .022, AX[0] + .62, .36) if s > 0 else (1.045, .022, AX[0] + .62, AX[1] - .62), (1.045, .022, AX[2] + .62, 6.80)): p.box(((a + b) / 2, y, z + s * .004), (b - a, h, .012), 'trim', r=.004)
    for x in ([-3.35, -2.1, -.85, .30] if s > 0 else [-3.35, -2.1, -.85, .40, 1.65]) + [4.75, 5.75]: p.box((x, .665, z), (.006, .74, .0025), 'trim', r=.0008)
    for x in ([-2.72, -1.47] if s > 0 else [-2.72, -1.47, -.22, 1.02]): p.box((x, .95, z + s * .002), (.15, .035, .010), 'trim', r=.004)
    for x in (-5.05 if s > 0 else -6.2, -2.7, -.3, 1.6, 4.9, 6.4): p.box((x, .40, z + s * .004), (.09, .035, .012), 'lens_orange', r=.004, seg=2)
    for i in range(12): p.box((5.25, .52 + i * .038, z + s * .001), (.78, .020, .010), 'paint_black', r=.003, rot=R('x', 28 * s))
    for x in AX: an = np.linspace(math.pi + .385, -.385, 23); p.ring([[(x + r * math.cos(q), .50 + r * math.sin(q), z + s * d) for q in an] for r, d in ((.575, -.01), (.578, .012), (.600, .014), (.604, .0))], 'trim', close=False, both=True); p.ring([[(x + .585 * math.cos(q), .50 + .585 * math.sin(q), z - s * d) for q in an] for d in (0, .50)], 'paint_black', close=False, both=True); w = [(x + .585 * math.cos(q), .50 + .585 * math.sin(q)) for q in an]; p.prism(w, z - s * .50, z - s * .49, 'paint_black', 'xy')
    sheet(p, 'ex_firm', T(.95 if s < 0 else 2.9, 1.62, z + s * .0015) @ (R('y', 180) if s < 0 else np.eye(4)), 1.7, 'print_ex'); sheet(p, 'ex_no', T(6.2, 1.62, z + s * .0015) @ (R('y', 180) if s < 0 else np.eye(4)), 1, 'print_ex')
    p.done((((0, 1.8, s * 1.3)), 13, 20 if s < 0 else 200, 10))

def roof():
    p = P_('roof'); hx, h = XB + 2 * PITCH, .30; xs = np.linspace(nose(3.985) + .02, 6.80, 12); prof = [(W, 3.62), (W, 3.70), (1.262, 3.78), (1.225, 3.86), (1.16, 3.925), (1.05, 3.968), (.90, 3.985)]
    for s in (-1, 1):
        V = []; f0 = [nose(y) + .257 - .257 * max(0, (y - 3.62) / .365) ** 2 for _, y in prof]
        for i in range(12):
            for (zz, y), a in zip(prof, f0): V.append((a + (6.80 - a) * i / 11, y, s * zz))
        k = len(prof); F = A([(i * k + j, i * k + j + 1, (i + 1) * k + j + 1, (i + 1) * k + j) for i in range(11) for j in range(k - 1)]); p.add(V, F, 'paint', smooth_normals(A(V), F, A([(0, .4, s)] * len(V))), 'box', off=(0, 0), long=0)
    x0 = nose(3.985); p.prism([(x0, -.90), (6.80, -.90), (6.80, .90), (x0, .90)], 3.960, 3.985, 'paint', 'xz', [[(hx - h, -h), (hx + h, -h), (hx + h, h), (hx - h, h)]])
    p.box((hx, 4.01, 0), (.66, .06, .66), 'white', r=.02, seg=3) if False else [p.box((hx + a, 4.0, b), (c, .05, d), 'white', r=.012, seg=2) for a, b, c, d in ((0, h + .02, .68, .05), (0, -h - .02, .68, .05), (h + .02, 0, .05, .68), (-h - .02, 0, .05, .68))]; p.box((hx, 4.035, 0), (.64, .03, .64), 'acrylic', r=.012, seg=3)
    for x, L in ((-3.6, 1.9), (4.0, 1.9)): p.box((x, 4.05, 0), (L, .16, 1.5), 'paint_black', r=.07, seg=4); [p.lathe([(.20, 0), (.20, .012), (.18, .012), (.02, .004), (.001, .004)], 'trim', 26, T(x + dx, 4.128, 0)) for dx in (-.5, 0, .5)]
    p.cyl((-5.9, 3.98, .5), (-5.95, 4.35, .5), .006, 'trim', seg=8); p.box((-5.4, 4.01, -.4), (.24, .06, .14), 'paint_black', r=.025, seg=3); p.quad((-6.9, .335, W - .02), (6.8, .335, W - .02), (6.8, .335, -W + .02), (-6.9, .335, -W + .02), 'paint_black', nu=6); p.done((((0, 3.5, 0)), 14, 30, 35))

def rear():
    p = P_('rear'); xr = 6.97; zs = np.concatenate([np.linspace(-1.275, -1.10, 7)[:-1], np.linspace(-1.10, 1.10, 5), np.linspace(1.10, 1.275, 7)[1:]]); f = lambda y: float(np.interp(y, [.28, 3.6, 3.85, 3.95, 3.985], [0, -.03, -.05, -.10, -.17])); pl = lambda z: 0 if abs(z) < 1.10 else -.15 * (1 - math.sqrt(max(0, 1 - ((abs(z) - 1.10) / .175) ** 2)))
    def rf(y0, y1, m, a=-9, b=9, ny=2, out=0.):
        q = ([a] if a > -9 else []) + [z for z in zs if a < z < b] + ([b] if b < 9 else []); ys = np.linspace(y0, y1, ny + 1); V = A([(xr + f(y) + pl(z) + out, y, z) for y in ys for z in q]); k = len(q); F = A([(i * k + j, i * k + j + 1, (i + 1) * k + j + 1, (i + 1) * k + j) for i in range(ny) for j in range(k - 1)]); p.add(V, F, m, smooth_normals(V, F, A([(1, 0, 0)] * len(V))), 'box', off=(0, 0), long=2)
    rf(.28, .62, 'paint_black'); rf(.62, 3.6, 'paint', ny=6); rf(3.6, 3.985, 'paint', ny=6); rf(2.62, 3.62, 'glass_dark', -1.0, 1.0, 1, .004); rf(.70, 1.62, 'paint_black', -.80, .80, 1, .003)
    for i in range(20): p.box((xr + .006, .74 + i * .044, 0), (.016, .022, 1.52), 'paint_black', r=.004, rot=R('z', 25))
    for s in (-1, 1):
        for y, m, r in ((1.42, 'lens_red', .058), (1.27, 'lens_orange', .058), (1.12, 'lens_red', .058), (.97, 'lens', .058)): M = frame_y((xr - .004, y, s * 1.00), (1, 0, 0)); p.lathe([(r * 1.15, 0), (r * 1.15, .012), (r, .014)], 'paint_black', 24, M); p.lathe([(r, .010), (r * .7, .018), (.001, .021)], m, 24, M)
        p.box((xr + .004, 3.72, s * 1.0), (.012, .035, .10), 'lens_red', r=.004); p.box((xr + .006, .56, s * .9), (.012, .05, .16), 'lens_red', r=.004)
    sheet(p, 'plate_bus', T(xr + .012, 1.78, 0) @ R('y', 90), 1, 'print_ex'); sheet(p, 'ex_100', T(xr + .003, 2.30, -.95) @ R('y', 90), 1, 'print_ex'); sheet(p, 'ex_firm', T(xr + .003, 2.32, .05) @ R('y', 90), 1.5, 'print_ex')
    p.box((xr + .02, .42, 0), (.12, .16, 2.2), 'paint_black', r=.04, seg=3); p.box((xr + .10, .46, 0), (.22, .08, .10), 'steel_black', r=.012); p.cyl((xr + .17, .50, 0), (xr + .17, .57, 0), .012, 'chrome'); p.lathe([(.001, .56), (.018, .565), (.025, .585), (.018, .607), (.001, .612)], 'chrome', 16, T(xr + .17, 0, 0)); p.done((((6.5, 1.8, 0)), 9, 60, 10))

def wheel(p, M, r=.50, w=.295, deep=.03, hub=.29):
    """axis along z of M, outside towards +z"""
    with p.at(M @ R('x', 90)):
        h = w / 2; p.lathe([(hub, -h * .8), (hub + .02, -h * .95), (r * .80, -h), (r * .95, -h * .88), (r, -h * .72), (r, h * .72), (r * .95, h * .88), (r * .80, h), (hub + .02, h * .95), (hub, h * .8)], 'tyre', 44)
        for q in (-.42, 0, .42): p.lathe([(r + .0006, h * q - .006), (r + .0008, h * q + .006)], 'black', 44)
        p.lathe([(hub, h * .82), (hub - .012, h * .90), (hub - .022, h * .86), (hub - .030, h * .4 - deep), (.20, h * .2 - deep), (.155, h * .55 - deep), (.13, h * .60 - deep), (.10, h * .60 - deep), (.095, h * .95 - deep), (.060, h * 1.02 - deep), (.001, h * 1.03 - deep)], 'rim', 44)
        for i in range(10): a = i * math.pi / 5; p.lathe([(.030, 0), (.026, .003), (.001, .002)], 'black', 14, T(.225 * math.cos(a), h * .30 - deep, .225 * math.sin(a))); b = a + math.pi / 10; p.cyl((.118 * math.cos(b), h * .58 - deep, .118 * math.sin(b)), (.118 * math.cos(b), h * .80 - deep, .118 * math.sin(b)), .013, 'chrome', seg=6)
def steps():
    p = P_('steps')     # fold out over the kerb
    for a, b in (FD, MD): p.box(((a + b) / 2, .205, 1.33), (b - a - .06, .025, .20), 'alu', r=.006); [p.box(((a + b) / 2, .219, 1.26 + i * .035), (b - a - .12, .004, .014), 'rubber', r=.001) for i in range(5)]; p.box(((a + b) / 2, .20, 1.427), (b - a - .06, .036, .012), 'colour', r=.003, col=(.62, .46, .03)); [p.box((x, .24, 1.22), (.03, .06, .10), 'steel_black', r=.004) for x in (a + .15, b - .15)]
    p.done()
def wheels():
    p = P_('wheels')
    for x in AX:
        for s in (-1, 1): wheel(p, T(x, .50, s * (W - .19)) @ (np.eye(4) if s > 0 else R('y', 180)), deep=.03 if x != AX[1] else .10)
    p.done((((0, .5, 0)), 12, 25, 5))

def trailer():
    p = P_('trailer'); x0, x1, y0, y1, h = 7.98, 11.96, .52, 2.62, 1.04
    # an A-frame, a jockey wheel, a plywood box with aluminium edges
    for s in (-1, 1): p.tube([(7.16, .54, 0), (7.40, .52, s * .05), (8.0, .50, s * .52), (9.4, .49, s * .62)], .045, 'zinc_ex', 4); p.box(((x0 + x1) / 2, y0 + .03, s * h), (x1 - x0, .10, .05), 'zinc_ex', r=.006); p.box(((x0 + x1) / 2, y1, s * h), (x1 - x0, .06, .06), 'zinc_ex', r=.012); [p.box((x, (y0 + y1) / 2, s * h), (.06, y1 - y0, .06), 'zinc_ex', r=.012) for x in (x0, x1)]
    p.box((7.20, .56, 0), (.22, .10, .10), 'steel_black', r=.02, seg=2); p.cyl((7.62, .10, .16), (7.62, .95, .16), .024, 'zinc_ex'); p.cyl((7.62, .10, .13), (7.62, .10, .19), .10, 'tyre', bev=.012); p.tube([(7.62, .95, .16), (7.62, 1.0, .16), (7.62, 1.0, .28), (7.62, 1.04, .28)], .010, 'zinc_ex', 8)
    for s in (-1, 1): p.quad((x0, y0, s * h), (x1, y0, s * h), (x1, y1, s * h), (x0, y1, s * h), 'paint_tr', nu=8, nv=4, both=True); p.box(((x0 + x1) / 2, 1.0, s * (h + .012)), (x1 - x0 - .1, .05, .012), 'print_ref' if False else 'trim', r=.003); [p.box((x, .68, s * (h + .012)), (.08, .035, .012), 'lens_orange', r=.004) for x in (8.4, 9.4, 11.5)]
    p.quad((x0, y0, -h), (x0, y0, h), (x0, y1, h), (x0, y1, -h), 'paint_tr', both=True); p.quad((x0, y1 + .02, -h), (x1, y1 + .02, -h), (x1, y1 + .02, h), (x0, y1 + .02, h), 'paint_tr', both=True); p.box(((x0 + x1) / 2, y0, 0), (x1 - x0, .04, 2 * h), 'ply_floor', r=.004); [p.box((x1, y, 0), (.05, .06, 2 * h), 'zinc_ex', r=.01) for y in (y0 + .0, y1)]
    for x in (9.75, 10.50):
        for s in (-1, 1): wheel(p, T(x, .33, s * .90) @ (np.eye(4) if s > 0 else R('y', 180)) @ S(.66, .66, .80)); an = np.linspace(.2, math.pi - .2, 13)
    p.cyl((9.75, .33, -.8), (9.75, .33, .8), .04, 'steel_black'); p.cyl((10.5, .33, -.8), (10.5, .33, .8), .04, 'steel_black')
    for s in (-1, 1):
        for y, m in ((.80, 'lens_red'), (.93, 'lens_orange')): p.box((x1 + .03, y, s * .985), (.03, .11, .08), m, r=.008, seg=2)
    # cases that stay on board
    for x, z, w, hh, d in ((8.35, -.55, .62, .95, .80), (8.35, .30, .62, 1.25, .75), (9.0, -.62, .55, .70, .75)):
        p.box((x, y0 + .12 + hh / 2, z), (w, hh, d), 'case', r=.006)
        for a in (-1, 1):
            for b in (-1, 1): p.box((x + a * w / 2, y0 + .12 + hh / 2, z + b * d / 2), (.03, hh, .03), 'alu', r=.005); p.box((x, y0 + .12 + hh / 2 + a * hh / 2, z + b * d / 2), (w, .03, .03), 'alu', r=.005); p.box((x + a * w / 2, y0 + .12 + hh / 2 + b * hh / 2, z), (.03, .03, d), 'alu', r=.005); p.cyl((x + a * w * .36, y0 + .02, z + b * d * .34 - .015), (x + a * w * .36, y0 + .02 + .0001, z + b * d * .34 + .015), .001, 'black'); p.cyl((x + a * w * .36 - .015, y0 + .068, z + b * d * .34), (x + a * w * .36 + .015, y0 + .068, z + b * d * .34), .048, 'rubber', seg=16)
    p.done((((10, 1.4, 0)), 8, 200, 12))
    d = P_('trailer_ramp'); d.tag = dict(door='ramp')     # hinge along the floor at the back
    with d.at(T(x1 + .03, y0 + .01, 0)):
        d.box((0, 1.04, 0), (.045, 2.06, 2 * h - .06), 'paint_tr', r=.006); d.box((-.026, 1.04, 0), (.006, 2.0, 2 * h - .14), 'ply_floor', r=.001); [d.box((-.032, .15 + i * .26, 0), (.012, .035, 2 * h - .3), 'alu', r=.003) for i in range(8)]; [d.tube([(.045, .1, z), (.045, 1.98, z)], .013, 'zinc_ex', 10) for z in (-.8, .8)]; [d.box((.050, .95, z), (.03, .05, .22), 'zinc_ex', r=.008) for z in (-.72, .72)]; sheet(d, 'plate_tr', T(.0245, .32, -.5) @ R('y', 90), 1, 'print_ex'); sheet(d, 'ex_no', T(.0245, 1.65, .72) @ R('y', 90), 1, 'print_ex')
    d.done()

if globals().get('GO', 1): coll('outside', True); shade(); wheels(); steps(); rear(); flank(-1); flank(1); front(); roof(); trailer(); look((1, 1.6, 0), 19, 215, 12); print('outside', sum(len(o.data.polygons) for o in coll('outside').objects), 'faces')
