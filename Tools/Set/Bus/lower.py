"""Lower deck: cab, front stairs, lounge, galley, toilet, middle door. bl.py run Tools/Set/Bus/lower.py"""
import importlib, sys, os
sys.path.insert(0, os.path.expanduser('~/vibecoding/DaySheet/Tools/Set/Bus')); import kit, props, mats
for q in (mats, kit, props): importlib.reload(q)
from kit import *; from props import *
G_ = dict(GO=0); exec(compile(open(HERE + 'upper.py').read().split("if globals().get('GO'")[0], 'upper', 'exec'), G_); bench, pleated = G_['bench'], G_['pleated']
FL, CL, FU, W0 = .36, 2.14, 2.22, 1.205
FD, MD = (-6.45, -5.55), (.42, 1.30)       # the two doors, along x
SX, RISE, GO = -4.95, (FU - FL) / 8, .20   # stairs: first riser, height and depth of a step
XW = 1.92                                  # rear bulkhead
def P_(n, **k): return Part('L_' + n, 'lower', **k)

def floors():
    p = P_('floor')
    for x0, x1, z0, z1 in ((-6.60, SX, -W0, W0), (SX, -3.55, -.295, W0), (-3.55, XW, -W0, W0)): p.quad((x0, FL, z0), (x1, FL, z0), (x1, FL, z1), (x0, FL, z1), 'floor', nu=max(1, int((x1 - x0) / .4)), nv=5, off=(0, 0), long=0)
    for a, b in (FD, MD):
        p.box(((a + b) / 2, FL + .004, 1.16), (b - a, .010, .10), 'alu', r=.003); [p.box(((a + b) / 2, FL + .010, 1.125 + .022 * i), (b - a - .04, .004, .010), 'colour', r=.001, col=(.62, .46, .03)) for i in range(3)]; p.box(((a + b) / 2, FL + .005, .80), (b - a - .06, .012, .50), 'mat', r=.004)
    for s in (-1, 1): p.box((-.9, FL + .03, s * (W0 - .008)), (2.0, .06, .016), 'black', r=.005)
    p.done((((-2.5, FL, 0)), 8.5, 20, 35))

def stairs():
    p = P_('stairs'); z0, z1 = -.855, -.295; zc = (z0 + z1) / 2; w = z1 - z0
    for i in range(8):
        x, y = SX + i * GO, FL + i * RISE; p.quad((x, y, z0), (x, y, z1), (x, y + RISE, z1), (x, y + RISE, z0), 'wood_dark')
        if i < 7: p.box((x + GO / 2 + .006, y + RISE - .012, zc), (GO + .012, .024, w), 'tread', r=.004); p.box((x + .010, y + RISE - .006, zc), (.034, .016, w - .01), 'alu', r=.004); p.box((x + .010, y + RISE + .0025, zc), (.018, .002, w - .03), 'colour', r=.0006, col=(.50, .38, .03)); p.box((x + .004, y + RISE * .55, zc), (.006, .008, w - .08), 'led_alley', r=.002)
    # sides, following the steps
    line = lambda x, up: FL + (x - SX) / GO * RISE + RISE + up; a, b = SX + GO, SX + 7 * GO + .005; prof = [(a, FL), (b, FL), (b, FU - .08), (b - .06, FU - .08), (a + .16, line(a + .16, .02)), (a, line(a, -.10))]
    p.prism(prof, z1, z1 + .026, 'wood', 'xy'); p.prism([(SX - .02, FL), (b, FL), (b, CL), (SX - .02, CL)], z0 - .012, z0, 'lining_dark', 'xy'); p.box((SX - .03, (FL + CL) / 2, -1.03), (.02, CL - FL, .36), 'wood', r=.003, long=1)
    p.tube([(a + .02, FL + .02, z1 + .03), (a + .02, FL + 1.15, z1 + .03), (a + .10, FL + 1.32, z1 + .03), (a + .36, CL, z1 + .03)], .016, 'chrome', 12, 6); p.tube([(a + .10, FL + .96, z0 + .04), (a + .8, FL + 1.62, z0 + .04), (b - .1, FU + .30, z0 + .04), (b, FU + .60, z0 + .04)], .014, 'chrome', 12, 6)
    # the back of the stair box is the lounge's front wall, with the television
    p.box((b + .012, (FL + CL) / 2, (-W0 + z1 + .026) / 2), (.024, CL - FL, W0 + z1 + .026), 'wood', r=.004, long=1); p.box((b + .045, FL + 1.18, -.76), (.04, .46, .78), 'gloss', r=.008, seg=2, col=(.012, .012, .013)); p.box((b + .0655, FL + 1.185, -.76), (.001, .42, .745), 'screen', r=.0003); p.box((b + .0665, FL + .962, -.42), (.002, .004, .006), 'led_red', r=.0005)
    p.quad((SX - .04, CL, z0), (b, CL, z0), (b, CL, -W0), (SX - .04, CL, -W0), 'lining'); sheet(p, 'shoes', T(a + .30, FL + 1.02, z1 + .0275) @ R('z', -2), 1.0) if False else None
    p.done((((-4.3, 1.3, -.5)), 4.2, 200, 18))

def walls():
    p = P_('walls'); y0, y1 = FL + .80, FL + 1.60
    def wall(s, x0, x1, wins, doors=(), m='lining'):
        z = s * W0; e = [x0] + [q for w in sorted(list(wins) + [(a, b) for a, b in doors]) for q in w] + [x1]
        for i in range(0, len(e), 2):
            if e[i + 1] - e[i] > .01: p.quad((e[i], FL, z), (e[i + 1], FL, z), (e[i + 1], CL, z), (e[i], CL, z), m, nu=max(1, int((e[i + 1] - e[i]) / .5)), nv=2, off=(0, 0), long=0)
        for a, b in wins:
            for c, d, k in ((FL, y0, 'lining_dark'), (y1, CL, m)): p.quad((a, c, z), (b, c, z), (b, d, z), (a, d, z), k, nu=3, off=(0, 0), long=0)
            hole = rrect(a, y0, b, y1, .06, 7); o = rrect(a - .03, y0 - .03, b + .03, y1 + .03, .08, 7); p.prism(o, z - s * .012, z, 'black', 'xy', [hole]); h = A([(x, y, z - s * .012) for x, y in hole]); p.ring([h, h + (0, 0, s * .068)], 'black', caps=(False, False))
    wall(1, -6.62, XW, [(-5.36, -3.62), (-3.32, -1.62), (-1.36, -.10)], [FD, MD]); wall(-1, -6.62, XW, [(-6.52, -5.36), (-3.32, -1.62)])
    # door frames
    for a, b in (FD, MD):
        for x in (a - .012, b + .012): p.box((x, (FL + CL) / 2, 1.19), (.05, CL - FL, .09), 'black', r=.012, seg=2)
        p.box(((a + b) / 2, CL - .03, 1.17), (b - a + .07, .09, .12), 'black', r=.015, seg=2); p.tube([(b + .03, FL + .55, 1.16), (b + .03, FL + .60, 1.10), (b + .03, FL + 1.25, 1.10), (b + .03, FL + 1.30, 1.16)], .014, 'colour', 12, 5, col=(.62, .46, .03))
        sheet(p, 'exit', T((a + b) / 2, CL - .035, 1.1095) @ R('y', 180), .55, 'exit_sign')
    # wheel arch on the right, boxed in, with a shelf on top
    p.box((-4.35, FL + .38, 1.01), (1.24, .76, .40), 'lining_dark', r=.05, seg=3); p.box((-4.35, FL + .775, 1.0), (1.30, .028, .42), 'wood', r=.010, seg=2); p.box((-3.62, FL + .89, 1.0), (.035, 1.78, .42), 'wood', r=.006, long=1); p.box((-5.10, FL + .52, 1.0), (.03, 1.04, .42), 'wood', r=.006, long=1)
    # rear bulkhead, driver's cupboard door
    p.box((XW + .02, (FL + CL) / 2, 0), (.04, CL - FL, 2 * W0), 'wood', r=.003, long=1); p.box((XW - .008, FL + .84, -.02), (.016, 1.60, .56), 'wood_dark', r=.005, long=1); p.box((XW - .022, FL + .84, .20), (.014, .13, .022), 'alu', r=.004); sheet(p, 'driver_note', T(XW - .0168, FL + 1.32, -.03) @ R('y', -90) @ R('z', 2), .9)
    p.done((((-1.5, 1.2, 0)), 8.5, 30, 28))
    p = P_('blinds')
    for s in (-1, 1): pleated(p, -3.31, -1.63, FL + (1.10 if s > 0 else .95), y1 - .03, s * (W0 + .02), s, .05 * s)
    pleated(p, -5.35, -3.63, FL + 1.28, y1 - .03, W0 + .02, 1, -.03); pleated(p, -1.35, -.11, FL + .86, y1 - .03, W0 + .02, 1, .01); p.done()

def ceiling():
    p = P_('ceiling'); x0, x1 = -6.62, XW; a, b = -5.02, -3.55
    for c in ((x0, a, -W0, W0), (a, b, -.295, W0), (b, x1, -W0, W0)): p.quad((c[0], CL, c[2]), (c[1], CL, c[2]), (c[1], CL, c[3]), (c[0], CL, c[3]), 'lining', nu=max(2, int((c[1] - c[0]) / .5)), nv=4, off=(0, 0), long=0)
    for z in (-.40, .40): p.box(((-3.5 + .1) / 2, CL - .004, z), (3.6, .012, .030), 'alu', r=.003); p.box((-1.7, CL - .0105, z), (3.54, .004, .016), 'led_warm', r=.001)
    for x, z in ((-6.0, 0), (-4.6, .35), (.95, .35), (.5, 0), (1.6, .3), (-.9, 0)): p.lathe([(.036, 0), (.036, -.004), (.026, -.006), (.024, .004)], 'chrome', 20, T(x, CL, z)); p.lathe([(.025, .001), (.001, .001)], 'led', 16, T(x, CL - .003, z) @ S(1, -1, 1))
    for x in (-2.5, -.2): p.box((x, CL - .006, 0), (.46, .014, .26), 'white', r=.006, seg=2); [p.box((x, CL - .015, z), (.40, .006, .006), 'black', r=.001) for z in np.linspace(-.09, .09, 8)]      # air
    for s in (-1, 1): p.box((-2.47, CL - .06, s * 1.10), (1.80, .11, .19), 'lining', r=.05, seg=3)       # ducts over the tables
    p.done((((-1.5, 1.8, 0)), 7, 30, -12))

def cab():
    p = P_('cab'); d = [(-6.92, .36), (-6.92, 1.06), (-6.70, 1.12), (-6.50, 1.09), (-6.40, 1.00), (-6.42, .90), (-6.56, .82), (-6.60, .36)]; p.prism(d, -1.20, 1.20, 'black', 'xy'); p.box((-6.70, 1.125, .2), (.34, .02, 1.9), 'lining_dark', r=.008)
    # hood over the dials, wheel, stalks
    p.box((-6.50, 1.13, -.62), (.22, .16, .52), 'black', r=.05, seg=3); r = pr('dash'); p.print_((-6.388, 1.13, -.62), (0, 0, -.20), (.012, .066, 0), r[:4], 'screen_on', .0008); q = T(-6.27, 1.09, -.62) @ R('z', -58); p.lathe([(.225 + .0165 * math.cos(a), .0165 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 13)], 'leather_', 40, q) if False else None
    ring_ = [(.225 + .0165 * math.cos(a), .0165 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 13)]; p.lathe(ring_, 'piping', 44, q)
    with p.at(q): p.box((0, -.012, 0), (.15, .045, .15), 'black', r=.03, seg=3); [p.box((.14 * math.cos(a), -.008, .14 * math.sin(a)), (.18, .014, .035), 'black', r=.006, rot=R('y', -math.degrees(a))) for a in (0, 2.5, -2.5)]; p.cyl((0, -.02, 0), (0, -.30, 0), .035, 'black'); [p.tube([(0, -.05, 0), (.02, -.05, s * .12), (.03, -.05, s * .20)], .008, 'black', 8, 4) for s in (-1, 1)]
    for i in range(14): p.box((-6.435 - .0 * i, .985, -.28 + .062 * i), (.012, .036, .050), 'grey' if i % 5 else 'black', r=.004, rot=R('z', 28))
    p.print_((-6.405, 1.035, .10), (0, 0, -.055), (-.01, .035, 0), pr('tacho')[:4], 'screen_on', .012); p.box((-6.42, 1.035, .10), (.03, .08, .125), 'black', r=.008, seg=2, rot=R('z', 16))
    # seat on air
    with p.at(T(-5.90, FL, -.62) @ R('y', -90)):
        p.box((0, .14, 0), (.42, .28, .42), 'black', r=.05, seg=3); p.box((0, .36, .02), (.50, .14, .50), 'seat', r=.05, seg=3, sub=(4, 1, 4), puff=(0, .016, 0)); p.box((0, .75, -.235), (.48, .66, .13), 'seat', r=.055, seg=3, sub=(4, 5, 1), puff=(0, 0, .02), rot=R('x', -9)); p.box((0, 1.17, -.30), (.28, .20, .10), 'seat', r=.04, seg=3); [p.box((s * .27, .58, -.02), (.055, .05, .34), 'piping', r=.02, seg=3) for s in (-1, 1)]; p.tube([(-.22, 1.02, -.17), (0, .70, -.10), (.20, .46, .02)], (.022), 'black', 4, 5)
    # behind the driver: a low wall, a rail and a curtain
    p.box((-5.47, FL + .52, -.755), (.03, 1.04, .90), 'wood', r=.006, long=1); p.tube([(-5.47, FL + 1.06, -.31), (-5.47, CL, -.31)], .014, 'chrome', 12)
    n = 60; U, V_ = np.meshgrid(np.linspace(0, 1, n + 1), np.linspace(0, 1, 9), indexing='ij'); P0 = np.stack([-5.465 + .018 * np.sin(U * 58) * (.6 + .6 * V_), CL - .01 - .74 * V_, -1.19 + .56 * U + .004 * np.cos(U * 58)], -1).reshape(-1, 3); i = (np.arange(n)[:, None] * 9 + np.arange(8)[None]).ravel(); F = np.stack([i, i + 1, i + 10, i + 9], -1); p.add(P0, F, 'curtain', smooth_normals(P0, F, np.tile((1, 0, 0), (len(P0), 1))), np.stack([U * 1.0, V_ * .74], -1).reshape(-1, 2), both=True)
    # jump seat by the door, folded up; pedals; mirror; sun blinds
    p.box((-5.40, FL + .50, .98), (.07, .44, .40), 'seat', r=.03, seg=3) if False else None
    for z in (-.50, -.68): p.box((-6.50, FL + .13, z), (.03, .15, .07), 'rubber', r=.008, rot=R('z', 32))
    p.box((-6.72, 2.03, 0), (.10, .16, 2.36), 'black', r=.03, seg=3); p.box((-6.62, 1.90, -.10), (.03, .10, .30), 'black', r=.012, seg=2); p.quad((-6.60, 1.62, -1.14), (-6.60, 1.62, -.10), (-6.62, 1.96, -.10), (-6.62, 1.96, -1.14), 'blind_dark', both=True); p.box((-6.60, 1.615, -.62), (.014, .02, 1.04), 'alu', r=.005)
    for s in (-1, 1): p.box((-6.83, 1.56, s * 1.17), (.14, 1.00, .10), 'black', r=.03, seg=3)
    p.done((((-6.0, 1.1, -.2)), 3.0, 230, 22))

def lounge():
    p = P_('lounge')
    for s in (-1, 1):
        for x, d in ((-3.44, 1), (-1.52, -1)):    # facing benches
            with p.at(T(x, FL, s * .345) @ S(d, 1, s) @ R('y', 90) @ S(-1, 1, 1)): bench(p, .855, .50, .42, .46, 'seat_grey', 2)
            p.box((x + d * .30, FL + .24, s * .338), (.42, .46, .018), 'wood', r=.006, seg=2, long=0)
        # table on a leg, rim worn by elbows
        p.box((-2.48, FL + .715, s * .80), (.62, .032, .80), 'wood_table', r=.014, seg=2); p.box((-2.48, FL + .715, s * .80), (.635, .022, .815), 'alu', r=.011, seg=2); p.lathe([(.11, 0), (.11, .012), (.034, .035), (.030, .66), (.10, .70)], 'steel_black', 22, T(-2.48, FL, s * .92)); [p.lathe([(.043, 0), (.043, .006), (.036, .006), (.036, -.012), (.001, -.012)], 'chrome', 20, T(-2.48 + dx, FL + .7305, s * 1.14)) for dx in (-.24, .24)]
        with p.at(T(-2.48, FL + .60, s * (W0 - .002)) @ (R('y', 180) if s > 0 else np.eye(4))): socket(p, T(-.10, 0, 0), 2); usb(p, T(.06, 0, 0)); 
    p.done((((-2.5, 1.0, 0)), 4.6, 40, 32))

def galley():
    p = P_('galley'); a, b = -1.44, .24; ctop = FL + .90; L = b - a; xc = (a + b) / 2
    # left: sink, coffee, kettle, cups
    p.box((xc, FL + .45, -.905), (L, .82, .60), 'wood_dark', r=.004); p.box((xc, FL + .045, -.63), (L, .09, .02), 'black', r=.002)
    hole = rrect(-1.32, -1.06, -.92, -.76, .05, 6); p.prism([(a - .01, -W0), (b, -W0), (b, -.585), (a - .01, -.585)], ctop - .034, ctop, 'worktop', 'xz', [hole]); h = A([(x, ctop + .001, z) for x, z in hole]); lo = A([(-1.12 + (x + 1.12) * .92, ctop - .15, -.91 + (z + .91) * .90) for x, z in hole]); p.ring([h, lo], 'steel', caps=(False, True)); o = A([(-1.12 + (x + 1.12) * 1.07, ctop + .003, -.91 + (z + .91) * 1.09) for x, z in hole]); p.ring([o, h + (0, .002, 0)], 'steel', caps=(False, False)); p.lathe([(.022, .002), (.018, 0), (.001, .001)], 'black', 16, T(-1.12, ctop - .149, -.91))
    p.tube([(-1.12, ctop, -1.13), (-1.12, ctop + .20, -1.13), (-1.12, ctop + .255, -1.09), (-1.12, ctop + .25, -1.01), (-1.12, ctop + .215, -.985)], .010, 'chrome', 12, 6); p.cyl((-1.12, ctop, -1.13), (-1.12, ctop + .05, -1.13), .022, 'chrome', bev=.003); p.tube([(-1.12, ctop + .04, -1.12), (-1.06, ctop + .06, -1.11), (-1.03, ctop + .075, -1.105)], .006, 'chrome', 8, 4)
    for i, (x, w, k) in enumerate(((-1.12, .56, 1), (-.52, .60, 3), (.02, .42, 2))):   # doors and drawers
        hh = .80 / k
        for q in range(k): y = FL + .10 + hh * (q + .5); p.box((x, y, -.596), (w - .008, hh - .010, .020), 'laminate' if i != 1 else 'steel', r=.005, seg=2, long=0); p.box((x, y + hh / 2 - .045, -.580), (.16, .014, .018), 'alu', r=.005, seg=2)
    p.box((xc, ctop + .20, -1.195), (L, .40, .012), 'steel', r=.002); p.box((xc, FL + 1.55, -1.035), (L, .46, .33), 'wood_dark', r=.004); [p.box((a + L * (i + .5) / 3, FL + 1.55, -.862), (L / 3 - .008, .44, .018), 'laminate', r=.005, seg=2, long=0) for i in range(3)]; [p.box((a + L * (i + .5) / 3 + .16, FL + 1.37, -.848), (.10, .012, .016), 'alu', r=.004) for i in range(3)]; p.box((xc, FL + 1.312, -.92), (L - .1, .012, .03), 'led_warm', r=.002)
    # bean-to-cup machine
    with p.at(T(-.52, ctop, -.96)):
        p.box((0, .19, 0), (.26, .38, .36), 'gloss', r=.018, seg=3, col=(.018, .018, .020)); p.box((0, .015, .20), (.22, .030, .12), 'steel', r=.006); [p.box((0, .032, .16 + i * .018), (.20, .003, .006), 'black', r=.001) for i in range(5)]; p.box((0, .245, .205), (.09, .075, .07), 'black', r=.012, seg=2); [p.cyl((s * .018, .21, .215), (s * .018, .18, .215), .006, 'chrome', seg=10) for s in (-1, 1)]; p.box((0, .33, .182), (.18, .055, .004), 'screen', r=.001); [p.box((x, .33, .1845), (.016, .016, .0015), 'led_blue' if i else 'led_red', r=.0005) for i, x in enumerate((-.06, -.02, .02, .06))]; p.box((0, .385, -.03), (.20, .02, .22), 'glass_clear_' if False else 'black', r=.006); cup(p, T(.0, .032, .215))
    # kettle on its base
    with p.at(T(-.16, ctop, -.93) @ R('y', 40)): p.cyl((0, 0, 0), (0, .02, 0), .085, 'black', bev=.004); p.lathe([(.001, .022), (.078, .022), (.080, .03), (.066, .17), (.058, .20), (.02, .212), (.001, .213)], 'steel', 26); p.cyl((0, .212, 0), (0, .228, 0), .012, 'black', bev=.003); p.tube([(.060, .19, 0), (.115, .185, 0), (.125, .12, 0), (.082, .055, 0)], .011, 'black', 8, 6); p.tube([(-.058, .165, 0), (-.085, .195, 0)], (.018), 'steel', 10)
    sheet(p, 'cup', T(-1.12, ctop + .25, -1.1885) @ R('z', 1.5), .95); sheet(p, 'coffee', T(-.52, ctop + .30, -.7795), .7) if False else sheet(p, 'coffee', T(-.52, FL + 1.545, -.8525) @ R('z', -3), 1); sheet(p, 'tapw', T(-.86, ctop + .06, -1.1885), .9)
    p.done((((-.6, 1.3, -.9)), 3.0, 175, 20))
    # right: drawer fridges, microwave, bins
    p = P_('fridge'); b2 = .28; L = b2 - a; xc = (a + b2) / 2; zf = .655
    p.box((xc, FL + .45, .93), (L, .82, .55), 'wood_dark', r=.004); p.box((xc, FL + .045, zf + .02), (L, .09, .02), 'black', r=.002); p.box((xc, ctop - .017, .925), (L + .01, .034, .56), 'worktop', r=.006, seg=2)
    for x, w, k, m in ((-1.10, .66, 2, 'steel'), (-.42, .66, 2, 'steel'), (.10, .34, 1, 'laminate')):
        hh = .80 / k
        for q in range(k): y = FL + .10 + hh * (q + .5); p.box((x, y, zf), (w - .008, hh - .010, .028), m, r=.006, seg=2, long=0); p.box((x, y + hh / 2 - .05, zf - .020), (w * .72, .018, .020), 'alu', r=.006, seg=2); m == 'steel' and p.box((x + w * .38, y + hh / 2 - .025, zf - .0145), (.004, .004, .002), 'led_green', r=.0005)
    sheet(p, 'food', T(-1.10, FL + .74, zf - .0145) @ R('y', 180) @ R('z', -2), .85); sheet(p, 'st_dogs', T(-.55, FL + .30, zf - .0145) @ R('y', 180) @ R('z', 6)); sheet(p, 'st_wetcement', T(-.28, FL + .24, zf - .0145) @ R('y', 180)); sheet(p, 'st_general', T(-.40, FL + .70, zf - .0145) @ R('y', 180) @ R('z', -4)); sheet(p, 'st_where', T(-1.18, FL + .30, zf - .0145) @ R('y', 180) @ R('z', 3)); sheet(p, 'st_van', T(-.95, FL + .20, zf - .0145) @ R('y', 180) @ R('z', -7))
    with p.at(T(-1.14, ctop, .98)):    # microwave
        p.box((0, .14, 0), (.48, .28, .36), 'steel', r=.008, seg=2); p.box((-.05, .14, -.182), (.34, .24, .008), 'gloss_black', r=.004); p.box((.18, .14, -.182), (.10, .24, .008), 'black', r=.004); p.tube([(.115, .04, -.186), (.115, .05, -.212), (.115, .23, -.212), (.115, .24, -.186)], .007, 'chrome', 8, 4); r = pr('clock'); p.print_((.18, .225, -.187), (-.035, 0, 0), (0, .014, 0), r[:4], 'screen_on', .0004); [p.box((.18 + dx, .16 - dy, -.187), (.018, .014, .003), 'grey', r=.001) for dx in (-.026, 0, .026) for dy in (0, .024, .048, .072)]
    with p.at(T(-.02, ctop, .98) @ R('y', 176)):    # toaster
        p.box((0, .10, 0), (.28, .18, .17), 'steel', r=.03, seg=4); p.box((0, .012, 0), (.27, .024, .16), 'black', r=.006); [p.box((0, .189, s * .035), (.22, .004, .028), 'black', r=.001) for s in (-1, 1)]; p.box((.146, .12, 0), (.018, .012, .04), 'black', r=.004)
    with p.at(T(.36, FL, 1.0)): p.lathe([(.10, 0), (.125, .02), (.135, .42), (.140, .44), (.130, .44), (.118, .03), (.001, .03)], 'steel', 26); p.lathe([(.139, .43), (.146, .42), (.150, .30), (.152, .25)], 'nylon', 22, col=(.02, .02, .022), both=True)
    p.done((((-.6, 1.3, .9)), 3.0, 0, 20))

def toilet():
    p = P_('wc'); x0, x1, z1 = .28, 1.36, -.30
    for a, b, m in (((x0, -W0), (x0, z1), 0), ((x1, -W0), (x1, z1), 1)): p.box((a[0], (FL + CL) / 2, (a[1] + b[1]) / 2), (.03, CL - FL, W0 + z1), 'laminate', r=.003, long=1)
    p.box((x0 + .055, (FL + CL) / 2, z1), (.14, CL - FL, .03), 'wood', r=.004, long=1); p.box((x1 - .135, (FL + CL) / 2, z1), (.30, CL - FL, .03), 'wood', r=.004, long=1); p.box(((x0 + x1) / 2, CL - .07, z1), (x1 - x0, .14, .03), 'wood', r=.004, long=0); D = (x0 + .125, x1 - .285)
    for x in D: p.box((x, FL + .82, z1), (.014, 1.64, .044), 'alu', r=.004)
    p.box(((D[0] + D[1]) / 2, FL + .006, z1), (D[1] - D[0], .012, .05), 'alu', r=.004); p.quad((x0 + .015, FL + .003, -W0), (x1 - .015, FL + .003, -W0), (x1 - .015, FL + .003, z1), (x0 + .015, FL + .003, z1), 'laminate_grey', nu=2, nv=2); p.quad((x0, FL, -W0 + .002), (x1, FL, -W0 + .002), (x1, CL, -W0 + .002), (x0, CL, -W0 + .002), 'laminate', nu=2)
    # bowl, seat, lid up
    with p.at(T(.92, FL, -W0)):
        p.box((0, .20, .16), (.40, .40, .32), 'laminate', r=.03, seg=3); el = lambda rx, rz, y, zc: [(rx * math.cos(q), y, zc + rz * math.sin(q) * (1.12 if math.sin(q) > 0 else .92)) for q in np.linspace(0, 2 * math.pi, 30, endpoint=False)]
        p.ring([el(.11, .13, .003, .34), el(.12, .15, .12, .34), el(.165, .20, .30, .36), el(.182, .225, .385, .37), el(.182, .225, .400, .37)], 'ceramic', caps=(False, False)); p.ring([el(.182, .225, .400, .37), el(.135, .170, .402, .37), el(.120, .150, .33, .37), el(.05, .06, .24, .36), el(.045, .05, .20, .36)], 'ceramic', caps=(False, True)); p.ring([el(.188, .232, .404, .37), el(.190, .235, .414, .37), el(.182, .226, .424, .37), el(.135, .168, .424, .37), el(.130, .162, .406, .37)], 'gloss', caps=(False, False), col=(.70, .70, .68)); p.ring([[(x, .43 + (z - .37 + .21) * 1.0, .155 - .010 * (z)) for x, _, z in el(.182, .222, 0, .37)], [(x, .43 + (z - .37 + .21) * 1.0, .138 - .010 * z) for x, _, z in el(.182, .222, 0, .37)]], 'gloss', col=(.70, .70, .68), hard=True)
        p.cyl((0, .55, .30), (0, .55, .324), .024, 'chrome', bev=.003) if False else p.cyl((.13, .402, .10), (.13, .412, .10), .020, 'chrome', bev=.003)
    # corner sink, tap, mirror, soap, paper, gauge
    with p.at(T(x0 + .015, FL + .84, -W0)):
        p.box((.17, -.02, .15), (.34, .05, .30), 'laminate_grey', r=.012, seg=2); p.lathe([(.125, .007), (.118, .010), (.105, .006), (.07, -.07), (.02, -.09), (.001, -.09)], 'ceramic', 28, T(.18, 0, .155)); p.tube([(.18, 0, .02), (.18, .11, .02), (.18, .135, .05), (.18, .12, .09)], .009, 'chrome', 10, 6); p.box((.17, -.42, .13), (.32, .78, .24), 'laminate', r=.006); p.box((.17, .52, .012), (.32, .56, .014), 'alu', r=.006); p.box((.17, .52, .0205), (.29, .53, .002), 'mirror', r=.0005)
        with p.at(T(.065, .004, .10)): p.lathe([(.028, 0), (.030, .004), (.030, .10), (.012, .125), (.010, .14), (.001, .14)], 'colour', 18, col=(.55, .62, .50)); p.tube([(0, .14, 0), (0, .158, 0), (0, .160, .035)], .0045, 'white', 8); wrap(p, 'lb_soap', .0304, .015, .09, np.eye(4))
        p.box((.17, .84, .03), (.34, .010, .06), 'led_warm', r=.003)
    with p.at(T(x1 - .016, FL + .66, -.62) @ R('y', -90)): p.cyl((-.075, 0, .05), (.075, 0, .05), .006, 'chrome'); p.cyl((-.055, 0, .05), (.055, 0, .05), .050, 'matte', seg=28, col=(.72, .72, .70)); p.box((0, .06, .03), (.15, .006, .10), 'chrome', r=.002); p.add([(-.054, 0, .1), (.054, 0, .1), (.054, -.10, .102), (-.054, -.10, .102)], [(0, 1, 2, 3)], 'matte', [(0, 0, 1)] * 4, col=(.72, .72, .70), both=True)
    sheet(p, 'liquids', T(.92, FL + 1.27, -W0 + .003) @ R('z', -1.5), 1.05); sheet(p, 'sit', T(x1 - .0155, FL + 1.22, -.72) @ R('y', -90) @ R('z', 2), 1); sheet(p, 'tank', T(x1 - .0155, FL + 1.52, -.62) @ R('y', -90), 1); p.lathe([(.05, 0), (.05, -.006), (.02, -.010), (.001, -.004)], 'white', 20, T(.8, CL, -.7)); p.lathe([(.05, .001), (.001, .001)], 'led', 16, T(1.0, CL - .003, -.75) @ S(1, -1, 1))
    p.box((1.24, FL + .13, -1.08), (.18, .26, .18), 'white', r=.02, seg=3)     # little bin
    p.done((((.85, 1.2, -.8)), 2.6, 190, 22))
    d = P_('wc_door'); d.tag = dict(door='slide', dx=-.62)
    with d.at(T((D[0] + D[1]) / 2 - .60, FL, z1 + .034)): d.box((0, .82, 0), (.68, 1.60, .022), 'wood_dark', r=.006, long=1); d.box((.28, .84, .016), (.030, .15, .010), 'alu', r=.004); d.box((.28, .84, .021), (.014, .12, .006), 'black', r=.002); sheet(d, 'st_nosolo', T(-.10, 1.18, .0114) @ R('z', 5)); sheet(d, 'st_saltmarrow', T(.05, 1.02, .0114) @ R('z', -3)); sheet(d, 'st_oma', T(-.16, .92, .0114) @ R('z', 2)); sheet(d, 'nosmoke', T(.16, 1.30, .0114), .9)
    d.done()

def leaf(name, a, b, out=0):
    """a coach door: glass in a dark frame. origin where it sits when shut"""
    d = Part('L_' + name, 'lower'); d.tag = dict(door='plug'); w = b - a + .05; h = CL - FL + .12; H = rrect(-w / 2 + .085, .10, w / 2 - .085, h - .09, .07, 7)
    with d.at(T((a + b) / 2, FL - .07, 1.236)): d.prism(rrect(-w / 2, 0, w / 2, h, .05, 6), 0, .036, 'paint', 'xy', [H]); d.prism(rrect(-w / 2 + .012, .012, w / 2 - .012, h - .012, .05, 6), -.022, 0, 'black', 'xy', [H]); q = [A([(x, y, z) for x, y in H]) for z in (-.022, .036)]; d.ring(q, 'rubber', caps=(False, False)); d.prism(H, .012, .018, 'glass', 'xy'); d.tube([(-w / 2 + .05, .62, -.03), (-w / 2 + .05, .66, -.07), (-w / 2 + .05, 1.16, -.07), (-w / 2 + .05, 1.20, -.03)], .013, 'colour', 12, 5, col=(.62, .46, .03)); d.box((0, .115, .040), (w * .7, .03, .006), 'alu', r=.002)
    return d.done()
def doors():
    leaf('door_front', *FD); leaf('door_mid', *MD)
    p = P_('hooks')     # coats and shoes by the middle door
    p.box((1.62, FL + 1.40, W0 - .010), (.54, .10, .02), 'wood', r=.006, seg=2, long=0); [hook(p, T(x, FL + 1.40, W0 - .020) @ R('y', 180)) for x in (1.42, 1.55, 1.69, 1.82)]; p.box((1.62, FL + .22, 1.03), (.56, .018, .32), 'alu', r=.004); p.box((1.62, FL + .42, 1.03), (.56, .018, .32), 'alu', r=.004); [p.box((x, FL + .22, 1.03), (.018, .44, .32), 'steel_black', r=.004) for x in (1.35, 1.89)]
    p.box((1.64, FL + .89, -.92), (.54, 1.78, .55), 'wood_dark', r=.004); [p.box((1.64, y, -.636), (.52, h, .018), 'laminate', r=.005, seg=2, long=1) for y, h in ((FL + .50, .84), (FL + 1.36, .80))]; [p.box((1.42, y, -.622), (.014, .10, .016), 'alu', r=.004) for y in (FL + .80, FL + 1.08)]
    p.box((MD[0] - .075, FL + 1.15, 1.17), (.10, .16, .05), 'black', r=.01, seg=2) if False else None; p.done((((1.4, 1.2, .5)), 3.0, 330, 20))

if globals().get('GO', 1):
    coll('lower', True); shade(); floors(); stairs(); walls(); cab(); lounge(); galley(); toilet(); doors(); ceiling(); print('lower deck', sum(len(o.data.polygons) for o in coll('lower').objects), 'faces')
