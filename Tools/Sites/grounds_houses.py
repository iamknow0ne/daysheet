"""House fronts with their own habits by country: north French brick terraces, Flemish and Dutch brick, German stucco of the 1890s, Kreuzberg, half-timbered old towns, plain blocks of the seventies, workshops.
A front is written looking at it: x along the wall, y up, z out to the street. face() gives its place."""
from grounds_kit import *
WHITE, CREAM = (.96, .95, .92), (.95, .88, .74)
def face(x0, x1, z, side):
    """side 1: stands on +z of the road and looks to -z (our side); -1: across the road. Returns the frame of its left foot and its length"""
    m = np.eye(4); r, n = ((-1, 0, 0), (0, 0, -1)) if side > 0 else ((1, 0, 0), (0, 0, 1)); m[:3, 0] = r; m[:3, 2] = n; m[:3, 3] = (x1 if side > 0 else x0, 0, z); return m, x1 - x0
def facex(z0, z1, x, side):
    """a wall along z at x that looks to +x (side 1) or -x (-1)"""
    m = np.eye(4); r, n = ((0, 0, -1), (1, 0, 0)) if side > 0 else ((0, 0, 1), (-1, 0, 0)); m[:3, 0] = r; m[:3, 2] = n; m[:3, 3] = (x, 0, z1 if side > 0 else z0); return m, z1 - z0
def c3(c, k=1): return tuple(min(1, v * k) for v in c[:3])

class H:
    def __init__(s, p, M, seed=0): s.p = p; s.M = M; s.r = random.Random(seed); s.seed = seed
    def at(s, m=None): return s.p.at(s.M if m is None else s.M @ m)
    def wall(s, x0, x1, y0, y1, m, holes=(), z=0, col=(1, 1, 1)):
        xs = sorted({x0, x1, *[min(max(v, x0), x1) for h in holes for v in h[:2]]}); ys = sorted({y0, y1, *[min(max(v, y0), y1) for h in holes for v in h[2:4]]})
        with s.at():
            for a, b in zip(xs, xs[1:]):
                run = None
                for c, d in list(zip(ys, ys[1:])) + [(None, None)]:
                    if c is not None and not any(h[0] <= a + 1e-6 and b <= h[1] + 1e-6 and h[2] <= c + 1e-6 and d <= h[3] + 1e-6 for h in holes): run = (run[0], d) if run else (c, d)
                    elif run: s.p.quad((a, run[0], z), (b, run[0], z), (b, run[1], z), (a, run[1], z), m, off=(0, 0), long=0, col=col); run = None
    def trim(s, x0, x1, y0, y1, d, m='g_trim', col=WHITE, z=0): 
        with s.at(): s.p.box(((x0 + x1) / 2, (y0 + y1) / 2, z + d / 2 - .02), (x1 - x0, y1 - y0, d + .04), m, col=col, long=0)
    def arch(s, xc, y1, w, rise, m, col, deep, rm='g_trim', rc=WHITE, z=0, n=8):
        """turns the square head of an opening (its top at y1) into an arch"""
        R_ = (w * w / 4 + rise * rise) / (2 * rise); an = np.linspace(-1, 1, n + 1) * math.asin(min(1, w / 2 / R_)) if rise <= w / 2 else np.linspace(-1, 1, n + 1) * math.pi / 2; X = np.sin(an) * R_; Y = y1 - R_ + np.cos(an) * R_
        with s.at():
            for i in range(n): a, b = xc + X[i], xc + X[i + 1]; s.p.quad((a, Y[i], z), (b, Y[i + 1], z), (b, y1, z), (a, y1, z), m, off=(0, 0), long=0, col=col); s.p.quad((a, Y[i], z - deep), (b, Y[i + 1], z - deep), (b, Y[i + 1], z), (a, Y[i], z), rm, col=rc)
        return X, Y
    def pane(s, a, b, y0, y1, z, m='g_pane', yc=None, q=None):
        q = q or (s.r.random(), s.r.random(), 0, 1); c = (a + b) / 2; s.p.add([(a, y0, z), (b, y0, z), (b, y1, z), (a, y1, z)], [(0, 1, 2, 3)], m, [(0, 0, 1)] * 4, [(a - c, y0 - (yc if yc is not None else y0)), (b - c, y0 - (yc if yc is not None else y0)), (b - c, y1 - (yc if yc is not None else y0)), (a - c, y1 - (yc if yc is not None else y0))], col=[q] * 4)
    def slats(s, a, b, y0, y1, z, col=(.75, .75, .73), pitch=.048, m='g_paint'):
        """a roller shutter: one leaning strip a slat, a dark line between them"""
        n = max(1, int((y1 - y0) / pitch)); q = (y1 - y0) / n; V, F = [], []
        for i in range(n): t = y0 + q * i; V += [(a, t, z + .009), (b, t, z + .009), (b, t + q * .86, z), (a, t + q * .86, z)]; F.append((i * 4, i * 4 + 1, i * 4 + 2, i * 4 + 3))
        s.p.add(V, F, m, None, 'box', off=(0, 0), col=col); s.p.quad((a, y0, z - .004), (b, y0, z - .004), (b, y1, z - .004), (a, y1, z - .004), m, col=c3(col, .38)); s.p.box(((a + b) / 2, y0 + .02, z + .004), (b - a, .05, .022), m, col=c3(col, .85))
    def win(s, xc, y, w, h, kind='fr', fc=WHITE, deep=.16, rm='g_trim', rc=WHITE, sill='g_trim', sc=WHITE, pane='g_pane', shut=None, shc=(.75, .75, .73), z=0, fm='joinery', plants=False):
        """an opening filled: reveal, frame, bars by kind, glass, sill, roller shutter"""
        p = s.p; a, b = xc - w / 2, xc + w / 2; t = y + h; zf = z - deep + .035; f = .06
        with s.at():
            for q in (((a, y, z), (a, y, z - deep), (a, t, z - deep), (a, t, z)), ((b, y, z - deep), (b, y, z), (b, t, z), (b, t, z - deep)), ((a, t, z - deep), (b, t, z - deep), (b, t, z), (a, t, z))): p.quad(*q, rm, col=rc)
            if kind == 'grid':
                nx, ny = max(2, round(w / .42)), max(2, round(h / .5)); s.pane(a, b, y, t, z - deep, pane)
                for i in range(nx + 1): p.box((a + w * i / nx, y + h / 2, zf), (.05 if i in (0, nx) else .026, h, .04), 'steel_black', col=fc)
                for j in range(ny + 1): p.box((xc, y + h * j / ny, zf), (w, .05 if j in (0, ny) else .026, .04), 'steel_black', col=fc)
            else:
                s.pane(a, b, y, t, z - deep + .012, pane); [p.box((x, y + h / 2, zf), (f, h, .06), fm, col=fc) for x in (a + f / 2, b - f / 2)]; [p.box((xc, v, zf), (w, f, .06), fm, col=fc) for v in (y + f / 2, t - f / 2)]
                bar = lambda x0, x1, y0, y1, d=.05: p.box(((x0 + x1) / 2, (y0 + y1) / 2, zf + .004), (x1 - x0, y1 - y0, d), fm, col=fc)
                if kind == 'fr':
                    tr = t - .5 if h > 2.05 else t; w > .8 and bar(xc - .05, xc + .05, y, tr, .075); tr < t and bar(a, b, tr - .045, tr + .045, .075)
                elif kind == 'cross': tr = y + h * .67; bar(a, b, tr - .05, tr + .05, .08); bar(xc - .045, xc + .045, y, t, .075)
                elif kind == 'sash': tr = y + h * .70; bar(a, b, tr - .045, tr + .045, .08); [bar(a + w * i / 3 - .014, a + w * i / 3 + .014, tr, t) for i in (1, 2)]
                elif kind == 'small': bar(xc - .035, xc + .035, y, t, .07); [bar(a, b, y + h * k - .013, y + h * k + .013) for k in (.36, .68)]
                elif kind == 'tilt' and w > 1.2: k = a + w * (.36 if s.r.random() < .5 else .5); bar(k - .04, k + .04, y, t, .07)
                elif kind == 'big': tr = t - .42; bar(a, b, tr - .03, tr + .03, .07)
            if sill: p.box((xc, y - .035, z + .03), (w + .12, .07, .16 + .02), sill, col=sc)
            if shut is not None:
                p.box((xc, t - .08, z - .05), (w - .01, .16, .09), 'joinery', col=shc)
                if shut > .02: s.slats(a, b, t - .1 - (h - .1) * shut, t - .1, z - .06, shc)
            if plants: [p.box((a + w * (.15 + .7 * s.r.random()), y + .12, z - deep + .10), (.12, .14 + .16 * s.r.random(), .09), 'g_paint', col=s.r.choice(((.03, .08, .03), (.05, .09, .03), (.35, .16, .08)))) for _ in range(s.r.randint(1, 3))]
    def around(s, kind, xc, y, w, h, col=WHITE, z=0, bc=(1, 1, 1), bm='g_brick'):
        """what frames an opening"""
        a, b, t = xc - w / 2, xc + w / 2, y + h; T_ = lambda x0, x1, y0, y1, d, c=None: s.trim(x0, x1, y0, y1, d, col=c or col, z=z)
        if kind == 'lintel': T_(a - .16, b + .16, t, t + .24, .012)
        elif kind == 'key': T_(a - .14, b + .14, t, t + .22, .012); T_(xc - .10, xc + .10, t - .03, t + .30, .035)
        elif kind == 'harpe':
            T_(a - .18, b + .18, t, t + .26, .014); T_(xc - .09, xc + .09, t - .02, t + .30, .03); n = max(2, int(h / .55))
            for i in range(n): [T_(*sorted((x, x + d * (.22 if i % 2 else .12))), y + h * (i + .12) / n, y + h * (i + .62) / n, .012) for x, d in ((a, -1), (b, 1))]
        elif kind in ('frame', 'ped', 'hood'):
            T_(a - .15, a, y - .02, t, .045); T_(b, b + .15, y - .02, t, .045); T_(a - .15, b + .15, t, t + .16, .05)
            if kind != 'frame': T_(a - .24, b + .24, t + .28, t + .38, .20); T_(a - .12, b + .12, t + .16, t + .28, .04); [T_(x - .05, x + .05, t + .02, t + .28, .14) for x in (a - .14, b + .14)]
            if kind == 'ped':
                with s.at(): y0 = t + .38; s.p.prism([(a - .24, y0), (b + .24, y0), (xc, y0 + .42)], z, z + .10, 'g_trim', col=col, back=False); [s.p.box(((x0 + xc) / 2, y0 + .24, z + .10), (math.hypot(w / 2 + .24, .42) + .06, .09, .22), 'g_trim', col=col, rot=R('z', sg * math.degrees(math.atan2(.42, w / 2 + .24)))) for x0, sg in ((a - .24, 1), (b + .24, -1))]
        elif kind == 'soldier':
            with s.at(): s.p.quad((a - .1, t, z + .004), (b + .1, t, z + .004), (b + .1, t + .22, z + .004), (a - .1, t + .22, z + .004), bm, long=1, off=(0, 0), col=c3(bc, .62))
    def door(s, xc, w=1.0, h=2.35, kind='panel', col=(.04, .10, .08), deep=.20, step=.14, rc=WHITE, rm='g_trim', light_=.42, z=0):
        p = s.p; a, b = xc - w / 2, xc + w / 2; zf = z - deep + .04; dh = h - light_
        with s.at():
            for q in (((a, 0, z), (a, 0, z - deep), (a, h, z - deep), (a, h, z)), ((b, 0, z - deep), (b, 0, z), (b, h, z), (b, h, z - deep)), ((a, h, z - deep), (b, h, z - deep), (b, h, z), (a, h, z))): p.quad(*q, rm, col=rc)
            p.box((xc, step / 2, z - deep / 2 + .05), (w + .02, step, deep + .14), 'stone'); fr = c3(col, 1.0); [p.box((x, h / 2, zf - .02), (.07, h, .07), 'g_paint', col=fr) for x in (a + .035, b - .035)]; p.box((xc, h - .035, zf - .02), (w, .07, .07), 'g_paint', col=fr)
            if light_ > .1: p.box((xc, step + dh - .03, zf - .01), (w, .07, .08), 'g_paint', col=fr); s.pane(a, b, step + dh, h, zf - .04)
            y0, y1 = step, step + dh - .06; H_ = y1 - y0; p.box((xc, (y0 + y1) / 2, zf - .02), (w - .12, H_, .05), 'g_paint', col=col); W2 = w - .32
            if kind == 'panel': [p.box((xc + sx * W2 / 4, y0 + H_ * c, zf + .012), (W2 / 2 - .05, H_ * hh, .02), 'g_paint', col=c3(col, 1.25)) for sx in (-1, 1) for c, hh in ((.20, .26), (.46, .16), (.77, .36))]
            elif kind == 'glass': s.pane(xc - W2 / 2, xc + W2 / 2, y0 + H_ * .36, y1 - .12, zf + .008); p.box((xc, y0 + H_ * .18, zf + .012), (W2, H_ * .22, .02), 'g_paint', col=c3(col, 1.2))
            elif kind == 'oval': p.box((xc, y0 + H_ * .2, zf + .012), (W2, H_ * .28, .02), 'g_paint', col=c3(col, 1.2)); s.pane(xc - .16, xc + .16, y0 + H_ * .48, y0 + H_ * .86, zf + .010); [p.box((xc + d, y0 + H_ * .67, zf + .016), (.02, H_ * .38, .02), 'ironwork') for d in (-.10, 0, .10)]
            elif kind == 'planks': [p.box((a + .08 + (w - .16) * (i + .5) / 6, (y0 + y1) / 2, zf + .008), (.012, H_, .012), 'g_paint', col=c3(col, .4)) for i in range(7)]
            p.box((b - .16, step + 1.02, zf + .04), (.035, .14, .05), 'brass'); p.box((xc, step + .92, zf + .022), (.26, .05, .02), 'brass')
        s.trim(b + .16, b + .26, 1.32, 1.48, .02, 'g_galva', z=z)
    def pipe(s, x, h, z=0, m='zincw'):
        with s.at(): s.p.cyl((x, .9, z + .07), (x, h, z + .07), .045, m, seg=8); s.p.cyl((x, 0, z + .07), (x, 1.0, z + .07), .055, 'iron', seg=8); [s.p.box((x, y, z + .05), (.14, .03, .10), m) for y in np.arange(1.6, h, 2.2)]
    def cable(s, x0, x1, y, z=.03):
        n = max(3, int((x1 - x0) / 1.2)); pts = [(x0 + (x1 - x0) * i / n, y - .05 * (i % 2) + s.r.uniform(-.015, .015), z) for i in range(n + 1)]
        with s.at(): s.p.tube(pts, .011, 'black_ex', 4)
    def dirt_things(s, L, gh, col):
        """the small stuff at the foot of a front: meter box, cellar grating, letter box, a bell"""
        r = s.r; free = [x for x in np.arange(.35, L - .3, .3) if all(x < h[0] - .3 or x > h[1] + .3 for h in gh)]
        if free and r.random() < .7: x = r.choice(free); s.trim(x - .18, x + .18, .55, 1.08, .06, 'g_paint', (.55, .55, .52))
        for h in gh:
            if h[2] > .6 and r.random() < .75:
                x = (h[0] + h[1]) / 2; s.trim(x - .24, x + .24, .16, .36, .008, 'black_ex')
                with s.at(): [s.p.box((x + d, .26, .012), (.018, .2, .02), 'ironwork') for d in (-.16, -.08, 0, .08, .16)]
    # ------------------------------ roofs
    def roof(s, L, top, kind='gable', deep=9., rise=3.0, m='g_slate', col=(1, 1, 1), over=.28, gm='g_brick', gc=(1, 1, 1), dorm=(), dc=WHITE, chim=2, x0=0, pots='claypot', z=0):
        p = s.p; r = s.r; D = deep
        with s.at(T(x0, 0, z)):
            for x, sg in ((0, -1), (L, 1)): p.quad((x, 0, 0), (x, 0, -D), (x, top, -D), (x, top, 0), gm, both=True, off=(0, 0), long=2, col=gc)
            gt = getattr(s, 'gate', None)
            if not gt: p.quad((0, 0, -D), (L, 0, -D), (L, top, -D), (0, top, -D), gm, both=True, off=(0, 0), long=0, col=gc)
            else:      # a way through to the yard: walls, ceiling, and a hole in the back
                ga, gb, gh_, pm, pc = gt
                for x_, x2, y_ in ((0, ga, 0), (gb, L, 0), (ga, gb, gh_)): x2 - x_ > .05 and p.quad((x_, y_, -D), (x2, y_, -D), (x2, top, -D), (x_, top, -D), gm, both=True, off=(0, 0), long=0, col=gc)
                for x in (ga, gb): p.quad((x, 0, -D), (x, 0, 0), (x, gh_, 0), (x, gh_, -D), pm, both=True, off=(0, 0), long=0, nu=6, col=pc)
                p.quad((ga, gh_, -D), (gb, gh_, -D), (gb, gh_, 0), (ga, gh_, 0), pm, both=True, off=(0, 0), col=c3(pc, .9)); [p.box(((ga + gb) / 2, gh_ - .06, z_), (gb - ga, .22, .30), 'g_trim', col=c3(pc, .8)) for z_ in np.linspace(-.16, -D + .16, 4)]; [p.box((x, .35, z_), (.34, .7, .34), 'stone') for x in (ga, gb) for z_ in (.05,)]
            if kind == 'gable':
                zr, y1 = -D / 2, top + rise; k = rise / (D / 2)
                for q in (((0, top - k * over, over), (L, top - k * over, over), (L, y1, zr), (0, y1, zr)), ((L, top - k * .1, -D - .1), (0, top - k * .1, -D - .1), (0, y1, zr), (L, y1, zr))): p.quad(*q, m, long=0, off=(0, 0), col=col, both=True)
                for x in (0, L): p.add([(x, top, 0), (x, top, -D), (x, y1, zr)], [(0, 1, 2)], gm, None, 'up', off=(0, 0), both=True, col=gc)
                p.box((L / 2, y1 + .03, zr), (L, .10, .24), m, col=c3(col, .8)); [p.box((x, (top + y1) / 2 - k * over / 2, (zr + over) / 2), (.05, .16, math.hypot(D / 2 + over, rise + k * over)), 'joinery', rot=R('x', math.degrees(math.atan2(rise, D / 2))), col=dc) for x in (.0, L)]
                p.tube([(0, top - k * over + .02, over + .05), (L, top - k * over + .02, over + .05)], .065, 'zincw', 6)
                for x, w in dorm:
                    zz = -.55; yb = top + k * -zz; h = 1.25
                    p.box((x, yb + h / 2 - .1, zz - .75), (w, h + .2, 1.5), 'zincw'); p.box((x, yb + h + .06, zz - .68), (w + .24, .08, 1.8), 'zincw'); H.win(D_(s, T(x0, 0, z)), x, yb + .12, w - .22, h - .26, 'fr', dc, .02, sill=None, z=zz + .012)
            elif kind == 'mansard':
                p.quad((0, top, -.08), (L, top, -.08), (L, top + rise * .8, -1.15), (0, top + rise * .8, -1.15), m, off=(0, 0), long=0, col=col); p.quad((0, top + rise * .8, -1.15), (L, top + rise * .8, -1.15), (L, top + rise, -D / 2), (0, top + rise, -D / 2), 'zincw'); p.quad((L, top, -D), (0, top, -D), (0, top + rise, -D / 2), (L, top + rise, -D / 2), 'zincw', both=True)
                for x in (0, L): p.add([(x, top, -.08), (x, top, -D), (x, top + rise, -D / 2), (x, top + rise * .8, -1.15)], [(0, 1, 2, 3)], gm, None, 'up', off=(0, 0), both=True, col=gc)
                for x, w in dorm: p.box((x, top + 1.05, -.72), (w, 1.75, 1.1), 'zincw'); p.box((x, top + 1.98, -.66), (w + .24, .10, 1.4), 'zincw'); H.win(D_(s, T(x0, 0, z)), x, top + .42, w - .2, 1.35, 'fr', dc, .02, sill=None, z=-.155)
            elif kind in ('step', 'front', 'bell'):      # the gable looks at the street
                k = rise / (L / 2); zr = -D; n = 5 if kind == 'step' else 1
                for q in (((0, top, -.15), (0, top, zr), (L / 2, top + rise, zr), (L / 2, top + rise, -.15)), ((L, top, zr), (L, top, -.15), (L / 2, top + rise, -.15), (L / 2, top + rise, zr))): p.quad(*q, m, long=2, off=(0, 0), col=col, both=True)
                p.add([(0, top, zr), (L, top, zr), (L / 2, top + rise, zr)], [(0, 1, 2)], gm, None, 'up', both=True, off=(0, 0), col=gc); p.box((L / 2, top + rise + .03, (zr - .1) / 2), (.24, .10, D - .1), m, col=c3(col, .8))
                if kind == 'step':
                    dh = (rise + .55) / n
                    for i in range(n): x = L / 2 * i / n; y0 = top + dh * i; [p.quad(*q, gm, off=(0, 0), long=0, col=gc) for q in (((x, y0, 0), (L - x, y0, 0), (L - x, y0 + dh, 0), (x, y0 + dh, 0)), ((L - x, y0, -.35), (x, y0, -.35), (x, y0 + dh, -.35), (L - x, y0 + dh, -.35)))]; [p.quad((a, y0, -.35), (a, y0, 0), (a, y0 + dh, 0), (a, y0 + dh, -.35), gm, both=True, off=(0, 0), col=gc) for a in (x, L - x)]; [p.box((a, y0 + dh + .04, -.17), (L / 2 / n + .10, .09, .46), 'g_trim', col=dc) for a in (x + L / 4 / n, L - x - L / 4 / n)]
                else:
                    p.prism([(0, top), (L, top), (L / 2, top + rise)], -.02, 0, gm, back=False, col=gc, off=(0, 0)); [p.box((x + (L / 4 if x == 0 else -L / 4), top + rise / 2 + .04, .04), (math.hypot(L / 2, rise) + .35, .16, .40), 'joinery' if kind == 'front' else 'g_trim', col=dc, rot=R('z', sg * math.degrees(math.atan2(rise, L / 2)))) for x, sg in ((0, 1), (L, -1))]
                H.win(D_(s, T(x0, 0, z)), L / 2, top + .45, min(1.0, L * .2), 1.25, 'fr', dc, .02, sill='g_trim', z=.025)
            elif kind == 'flat':
                p.quad((0, top - .25, 0), (L, top - .25, 0), (L, top - .25, -D), (0, top - .25, -D), 'g_tar', both=True); [p.box((r.uniform(.8, max(.9, L - .8)), top + .1, -D * r.uniform(.3, .8)), (.6, .7, .6), 'g_galva') for _ in range(2)]
            for i in range(chim):
                x = (.35 if i == 0 else L - .35) if chim < 3 else L * i / (chim - 1) * .9 + .05 * L; zc = -D * (.5 if kind != 'flat' else .4) + r.uniform(-.6, .2); yb = top + (0 if kind == 'flat' else rise * (1 - abs(x - L / 2) / (L / 2)) if kind in ('step', 'front', 'bell') else rise); ch = r.uniform(.7, 1.3); p.box((x, yb + ch / 2 - .5, zc), (.50, ch + 1, .95), gm if gm != 'gable_w' else 'brickw', col=gc); p.box((x, yb + ch + .03, zc), (.60, .09, 1.05), 'g_conc')
                [p.cyl((x, yb + ch + .05, zc - .26 + .26 * j), (x, yb + ch + .38, zc - .26 + .26 * j), .09, pots, seg=7) for j in range(3)]
            if r.random() < .3: x = r.uniform(.8, L - .8); yb = top + (rise if kind != 'flat' else 0); p.cyl((x, yb - .3, -D / 2), (x, yb + 1.5, -D / 2), .018, 'g_galva', seg=5); [p.box((x, yb + 1.0 + .16 * j, -D / 2), (.9 - .12 * j, .015, .015), 'g_galva') for j in range(3)]
class D_:
    """lets a dormer use the same window, in the roof's own frame"""
    def __init__(s, h, m): s.p, s.r, s.pane = h.p, h.r, lambda *a, **k: H.pane(s, *a, **k)
    def at(s, m=None): return s.p.at(np.eye(4))

# ---------------------------------------------------------------- whole houses
ST = dict(
    lille=dict(wall='g_brick', cols=((.72, .42, .34), (.80, .46, .36), (.62, .36, .30), (.78, .52, .42), (.66, .33, .26)), painted=.22, pc=((.92, .90, .84), (.86, .80, .66), (.70, .72, .74)), w=(4.7, 6.1), floors=(1, 2), gf=3.15, fh=2.95, win=(1.02, 1.75), kind='fr', around=('harpe', 'key', 'lintel', 'soldier'), shut=.62, roof='gable', rm=('g_slate', 'g_tiles'), rise=2.6, dorm=.45, doors=((.05, .13, .10), (.16, .03, .03), (.55, .55, .53), (.05, .07, .14), (.17, .10, .06)), dk=('panel', 'oval', 'glass'), band=True, deep=8.5),
    gent=dict(wall='g_brick', cols=((.60, .40, .34), (.52, .36, .32), (.70, .50, .40), (.86, .72, .54)), painted=.30, pc=((.94, .93, .90), (.88, .84, .72), (.55, .60, .60)), w=(4.8, 6.6), floors=(2, 3), gf=3.3, fh=3.0, win=(1.05, 1.95), kind='big', around=('lintel', 'soldier', 'frame'), shut=.25, roof='gable', rm=('g_tiles', 'g_slate'), rise=3.0, dorm=.35, doors=((.03, .05, .04), (.45, .45, .43), (.12, .02, .02), (.03, .05, .10)), dk=('panel', 'glass'), band=True, deep=9.),
    dutch=dict(wall='g_brickd', cols=((1.0, .62, .48), (.92, .52, .40), (.80, .50, .42), (1., .74, .56)), painted=.10, pc=((.94, .93, .90),), w=(5.2, 6.4), floors=(1, 2), gf=3.2, fh=2.9, win=(1.9, 1.75), kind='sash', around=('soldier', 'lintel'), shut=0, roof='gable', rm=('g_tiles',), rise=3.2, dorm=.55, doors=((.02, .06, .05), (.10, .015, .015), (.02, .035, .10), (.50, .50, .47)), dk=('glass', 'oval', 'panel'), band=False, deep=9., plants=True),
    grund=dict(wall='g_stucco', cols=((.92, .82, .60), (.80, .72, .58), (.74, .76, .70), (.90, .72, .56), (.72, .70, .68), (.86, .84, .76)), painted=0, pc=(), w=(13., 17.), floors=(3, 4), gf=4.0, fh=3.5, win=(1.12, 2.15), kind='cross', around=('ped', 'hood', 'frame'), shut=0, roof='mansard', rm=('g_slate', 'g_tiles'), rise=3.0, dorm=.8, doors=((.10, .055, .03), (.03, .05, .04), (.06, .03, .02)), dk=('panel',), band=True, deep=11.),
    kreuz=dict(wall='g_stucco', cols=((.62, .56, .46), (.70, .66, .58), (.56, .54, .50), (.76, .62, .44), (.66, .50, .44), (.50, .52, .50)), painted=0, pc=(), w=(13., 18.), floors=(4, 4), gf=4.1, fh=3.45, win=(1.12, 2.05), kind='cross', around=('hood', 'frame', 'ped', None), shut=0, roof='mansard', rm=('g_tiles',), rise=2.2, dorm=.3, doors=((.06, .04, .03), (.03, .05, .04), (.02, .02, .02)), dk=('panel',), band=True, deep=11., tags=True, balc=.4),
    block=dict(wall='g_stucco2', cols=((.86, .84, .78), (.78, .74, .64), (.70, .74, .76), (.88, .78, .62)), painted=0, pc=(), w=(11., 16.), floors=(2, 4), gf=2.95, fh=2.75, win=(1.5, 1.35), kind='tilt', around=(None,), shut=.35, roof='gable', rm=('g_tiles', 'g_slate'), rise=2.6, dorm=0, doors=((.40, .40, .39), (.10, .11, .12)), dk=('glass',), band=False, deep=10.),
    ruhr=dict(wall='g_brickd', cols=((.70, .44, .36), (.58, .38, .33), (.80, .66, .52)), painted=.35, pc=((.60, .58, .52), (.72, .66, .54), (.52, .52, .50)), w=(7., 9.5), floors=(1, 2), gf=3.0, fh=2.85, win=(1.15, 1.45), kind='tilt', around=('soldier', None), shut=.6, roof='gable', rm=('g_tiles',), rise=3.4, dorm=.3, doors=((.40, .40, .39), (.10, .07, .05)), dk=('glass', 'panel'), band=False, deep=9.5),
    swiss=dict(wall='g_stucco3', cols=((.98, .95, .88), (.94, .86, .70), (.86, .90, .90), (.95, .80, .70)), painted=0, pc=(), w=(9., 13.), floors=(2, 2), gf=3.0, fh=2.85, win=(1.05, 1.45), kind='small', around=('frame', 'lintel'), shut=0, roof='gable', rm=('g_tiles',), rise=3.8, dorm=.5, doors=((.12, .07, .04), (.03, .06, .05)), dk=('panel', 'planks'), band=False, deep=11., shutters=((.05, .14, .09), (.12, .03, .03), (.08, .12, .16))),
    czech=dict(wall='g_stucco', cols=((.94, .80, .56), (.90, .86, .72), (.80, .84, .72), (.94, .70, .58), (.76, .78, .80)), painted=0, pc=(), w=(12., 16.), floors=(3, 4), gf=3.9, fh=3.4, win=(1.1, 2.05), kind='cross', around=('hood', 'ped', 'frame'), shut=0, roof='gable', rm=('g_tiles',), rise=3.6, dorm=.5, doors=((.10, .055, .03), (.03, .05, .04)), dk=('panel',), band=True, deep=11.))
ST.update(
    neustadt=dict(ST['grund'], cols=((.86, .70, .50), (.74, .60, .50), (.62, .66, .60), (.88, .80, .62), (.70, .50, .42), (.58, .56, .54)), floors=(3, 4), tags=True, dorm=.5, balc=.1),
    smichov=dict(ST['czech'], cols=((.95, .88, .68), (.72, .84, .68), (.96, .78, .62), (.88, .90, .84), (.95, .92, .80)), floors=(4, 4), balc=.15, rise=3.4),
    wien=dict(ST['grund'], wall='g_stucco', cols=((.86, .80, .64), (.78, .76, .70), (.90, .84, .72)), floors=(3, 4), dorm=.2),
    pest=dict(ST['kreuz'], cols=((.52, .46, .38), (.60, .52, .40), (.46, .44, .40), (.64, .50, .36), (.40, .37, .33)), floors=(3, 4), gf=4.6, fh=3.9, win=(1.2, 2.5), kind='cross', around=('ped', 'hood', 'frame'), w=(14., 19.), roof='gable', rise=2.4, balc=.7, dorm=0, scar=9, figures=True),
    allgaeu=dict(ST['swiss'], cols=((.97, .95, .90), (.95, .88, .72), (.90, .92, .88)), floors=(1, 2), rise=4.2, w=(9., 12.)),
    mars=dict(wall='g_stucco3', cols=((.96, .90, .78), (.94, .78, .58), (.90, .66, .50), (.96, .86, .64), (.88, .82, .74)), painted=0, pc=(), w=(6.5, 10.), floors=(2, 4), gf=3.2, fh=2.95, win=(.95, 1.75), kind='small', around=('frame', None), shut=0, roof='gable', rm=('g_tiles',), rise=1.7, dorm=0, doors=((.10, .055, .03), (.03, .10, .14), (.05, .09, .06)), dk=('panel', 'planks'), band=False, deep=9.5, shutters=((.16, .34, .42), (.28, .40, .32), (.42, .40, .34), (.10, .20, .34))),
    toul=dict(wall='g_brickp', cols=((1.0, .98, .96), (.96, .86, .82), (.92, .96, .96), (1.0, .92, .84)), painted=.12, pc=((.94, .84, .74), (.92, .72, .62)), w=(5.5, 9.), floors=(2, 3), gf=3.4, fh=3.0, win=(1.0, 1.95), kind='fr', around=('lintel', 'key', 'frame'), shut=0, roof='gable', rm=('g_tiles',), rise=1.6, dorm=0, doors=((.14, .30, .40), (.10, .06, .04), (.20, .26, .30)), dk=('panel', 'planks'), band=True, deep=10., shutters=((.40, .56, .66), (.34, .50, .62), (.52, .62, .64))),
    bord=dict(wall='g_stucco3', cols=((.94, .84, .64), (.90, .80, .60), (.96, .88, .70), (.84, .74, .56), (.70, .64, .54)), painted=0, pc=(), w=(7., 11.), floors=(2, 3), gf=4.0, fh=3.5, win=(1.15, 2.35), kind='fr', around=('ped', 'key', 'hood'), shut=0, roof='mansard', rm=('g_slate',), rise=2.4, dorm=.6, doors=((.05, .10, .08), (.03, .05, .10), (.12, .03, .03), (.04, .04, .04)), dk=('panel', 'oval'), band=True, deep=10., balc=.6, masks=True),
    brit=dict(wall='g_brickd', cols=((.78, .46, .38), (.70, .40, .33), (.84, .56, .42), (.66, .44, .38)), painted=.16, pc=((.90, .88, .82), (.72, .78, .82), (.86, .78, .66)), w=(4.4, 5.6), floors=(1, 2), gf=3.0, fh=2.8, win=(1.1, 1.7), kind='sash', around=('lintel', 'soldier', 'frame'), shut=0, roof='gable', rm=('g_slate',), rise=2.8, dorm=.12, doors=((.30, .03, .03), (.03, .10, .07), (.03, .06, .16), (.45, .30, .03), (.02, .02, .022)), dk=('panel', 'oval'), band=False, deep=9.),
    lux=dict(wall='g_stucco3', cols=((.94, .78, .66), (.78, .86, .80), (.94, .90, .72), (.80, .84, .92), (.90, .72, .70), (.92, .90, .86)), painted=0, pc=(), w=(5.4, 7.4), floors=(1, 2), gf=3.2, fh=2.95, win=(1.15, 1.75), kind='tilt', around=('frame', 'key'), shut=.45, roof='gable', rm=('g_slate',), rise=2.8, dorm=.5, doors=((.12, .06, .03), (.40, .40, .39), (.05, .08, .06)), dk=('panel', 'glass', 'oval'), band=True, deep=9.),
    fan=dict(ST['block'], cols=((.94, .84, .56), (.92, .88, .76), (.86, .82, .70), (.96, .90, .66)), floors=(3, 3), gf=3.6, fh=3.1, win=(1.15, 1.75), kind='cross', around=('frame',), shut=0, band=True, w=(14., 18.), roof='mansard', rise=2.8, dorm=.5, shutters=((.30, .34, .30), (.38, .30, .22))),
    schwab=dict(ST['block'], cols=((.88, .80, .64), (.80, .74, .66), (.90, .86, .76), (.74, .72, .68)), floors=(2, 4), balc=.5),
    )
ST.update(
    lorr=dict(ST['bord'], masks=False, wall='g_stucco2', cols=((.80, .78, .70), (.72, .71, .66), (.86, .82, .70), (.66, .66, .64)), w=(6.5, 9.5), roof='mansard', rm=('g_slate',), around=('key', 'hood', 'ped'), balc=.35))
SHOPC = ((.03, .06, .05), (.10, .02, .02), (.04, .05, .08), (.12, .08, .05), (.02, .02, .022), (.45, .43, .38))
def shopfront(h, a, b, H_, col, name=None, lit=True, shut=False, awn=None, pane='g_pane_cafe', board=.62, door=None, k=1):
    """glass from knee to lintel, a board with the name, awning, roller shutter. door: x of a glass door"""
    p = h.p; r = h.r; n = max(2, round((b - a) / 1.35)); w = (b - a) / n; q = (r.random(), .4, 0, 1); mid = (a + b) / 2
    with h.at():
        p.box((mid, H_ + board / 2, .05), (b - a + .16, board, .14), 'g_paint', col=col); p.box((mid, H_ + board + .03, .07), (b - a + .24, .06, .22), 'g_paint', col=c3(col, .7)); [p.box((x, H_ / 2, -.03), (.16, H_, .16), 'g_paint', col=col) for x in (a - .0, b + .0)]
        if name: pr = props.pr(name); kk = min((b - a - .3) / pr[4], (board - .08) / pr[5]) * k; sign(p, name, T(mid, H_ + board / 2 + .01, .122), kk)
        for i in range(n):
            xa, xb = a + w * i, a + w * (i + 1); isd = door is not None and xa <= door < xb; y0 = .08 if isd else .52
            if shut: h.slats(xa, xb, 0, H_, -.06, (.42, .42, .41), .09); continue
            h.pane(xa, xb, y0, H_, -.08, pane, .52, q); p.box((xa, H_ / 2, -.05), (.07, H_, .10), 'g_paint', col=c3(col, 1.3)); p.box(((xa + xb) / 2, y0 / 2, -.05), (w, y0, .09), 'g_paint', col=col); p.box(((xa + xb) / 2, 2.12, -.06), (w, .05, .06), 'g_paint', col=c3(col, 1.3))
            if isd: p.box((xb - .14, 1.05, -.02), (.03, .5, .04), 'chrome')
        p.box((mid, H_ - .04, -.05), (b - a, .10, .12), 'g_paint', col=col)
        if awn:
            m1, m2 = awn; N_ = max(6, int((b - a) / .28)); 
            for i in range(N_): u, v = a - .05 + (b - a + .1) * i / N_, a - .05 + (b - a + .1) * (i + 1) / N_; c = m1 if i % 2 else m2; p.quad((u, H_ + .02, .12), (v, H_ + .02, .12), (v, H_ - .42, 1.25), (u, H_ - .42, 1.25), 'g_cloth', both=True, col=c); p.quad((u, H_ - .42, 1.25), (v, H_ - .42, 1.25), (v, H_ - .62, 1.26), (u, H_ - .62, 1.26), 'g_cloth', both=True, col=c)
            [p.tube([(x, H_ - .9, .05), (x, H_ - .44, 1.22)], .012, 'g_galva', 5) for x in (a + .2, b - .2)]
def house(name, M, L, style, seed, ground='flat', floors=None, sign_=None, block=None, col=None, roof=None, awn=None, back=False, deep=None, shut=False, doorx=None, **over):
    """one house of a street"""
    s = dict(ST[style], **over); r = random.Random(seed * 31 + 7); p = P('h_' + name, block or 'row_' + name[:2]); h = H(p, M, seed); wm = s['wall']; wc = col or r.choice(s['cols']); paint = not col and r.random() < s['painted']
    if paint: wm, wc = ('g_brickw' if s['wall'] in ('g_brick', 'g_brickd', 'g_brickp') else wm), r.choice(s['pc'])
    j = .92 + .16 * r.random(); wc = c3(wc, j); fl = floors if floors is not None else r.randint(*s['floors']); gf, fh = s['gf'] + r.uniform(-.12, .12), s['fh'] + r.uniform(-.08, .08); ww, wh = s['win']; n = max(1 if L < 4 else 2, int(round(L / (ww + (1.05 if ww < 1.6 else 1.0))))); n = min(n, max(1, int(L / (ww + .45)))); xs = [L * (i + .5) / n for i in range(n)]; top = gf + fl * fh; tc = WHITE if not paint else c3(wc, 1.04); dc = r.choice(s['doors']); ar = r.choice(s['around']); D = deep or s['deep']; fc = WHITE if r.random() < .8 else r.choice(((.30, .18, .10), (.12, .13, .14)))
    rev = dict(rm='g_trim' if ar in ('harpe', 'frame', 'ped', 'hood') else wm, rc=tc if ar in ('harpe', 'frame', 'ped', 'hood') else wc); seg = s['wall'] in ('g_brick', 'g_brickd', 'g_brickp') and r.random() < .35 and ar in ('soldier', 'lintel')
    holes = []; gh = []; di = r.choice((0, n - 1)) if doorx is None else doorx
    for k in range(fl):
        hh = wh * (1 if k == 0 or not s['band'] else .92); y = gf + k * fh + (fh - hh) * .52
        for i, x in enumerate(xs): holes.append((x - ww / 2, x + ww / 2, y, y + hh, k, i))
    dw, dh = (1.0, 2.45) if L < 10 else (1.5, 2.9)
    gate = over.get('gate'); inv = np.linalg.inv(M); gx = sorted(float((inv @ A((q, 0, M[2, 3], 1)))[0]) for q in gate[:2]) if gate else None
    if ground == 'shop': a, b = (xs[0] + .85, L - .3) if di == 0 else (.3, xs[-1] - .85); a, b = (.3, L - .3) if n < 3 and L < 7 else (a, b); H_ = min(2.75, gf - .8); gh = [(a, b, 0, H_)] + ([(xs[di] - dw / 2, xs[di] + dw / 2, 0, min(dh, gf - .4))] if not (n < 3 and L < 7) else [])
    elif ground == 'garage': g = min(2.6, L - 2.0); gx = L - .5 - g / 2 if di == 0 else .5 + g / 2; gh = [(gx - g / 2, gx + g / 2, 0, 2.3), ((.45, 1.45, 0, dh) if di == 0 else (L - 1.45, L - .45, 0, dh))]
    elif ground == 'blind': gh = []
    else:
        gw = ww * (1.08 if L < 8 else 1); gy = .85 if L < 10 else 1.15; gh = [(x - gw / 2, x + gw / 2, gy, gy + min(wh * 1.02, gf - gy - .45)) if i != di else (x - dw / 2, x + dw / 2, 0, dh) for i, x in enumerate(xs)]
    if gate: h.gate = (gx[0], gx[1], gate[2], gate[3] if len(gate) > 3 else 'g_stucco2', gate[4] if len(gate) > 4 else (.8, .78, .72)); gh = [g for g in gh if g[1] < gx[0] - .25 or g[0] > gx[1] + .25] + [(gx[0], gx[1], 0, gate[2])]
    h.wall(0, L, gf, top, wm, holes, col=wc); gm, gc = (wm, wc) if s['wall'] != 'g_stucco' else ('g_stucco2', c3(wc, .80)); h.wall(0, L, 0, gf, gm, gh, col=gc)
    for a, b, y, y1, k, i in holes:
        sh = None if not s['shut'] else (0 if r.random() > s['shut'] else r.choice((0, .25, .45, 1, 1)) if r.random() < .8 else 0); h.win((a + b) / 2, y, b - a, y1 - y, s['kind'], fc, shut=sh, sc=tc, plants=s.get('plants') and r.random() < .5, **rev)
        if seg: h.arch((a + b) / 2, y1, b - a, .16, wm, wc, .16, **rev)
        a_ = ar if not (ar in ('ped', 'hood') and k > 1) else 'frame'; a_ and h.around('ped' if a_ == 'ped' and (i % 2 == 0 or n < 4) else 'hood' if a_ == 'ped' else a_, (a + b) / 2, y, b - a, y1 - y, tc, bc=wc, bm=wm)
        if s.get('shutters'):
            sc_ = s['shutters'][seed % len(s['shutters'])]; w2 = (b - a) / 2
            with h.at(): [(p.box((x, (y + y1) / 2, .03), (w2, y1 - y, .035), 'g_paint', col=sc_), [p.box((x, y + .12 + v * .16, .052), (w2 - .10, .05, .012), 'g_paint', col=c3(sc_, .6)) for v in range(int((y1 - y - .2) / .16))]) for x in (a - w2 / 2 - .02, b + w2 / 2 + .02)]
    for i, (a, b, y, y1) in enumerate(gh):
        if ground == 'shop' and i == 0: shopfront(h, a, b, y1, c3(r.choice(SHOPC), 1), sign_, awn=awn, shut=shut, door=(a + b) / 2 + .1 if (n < 3 and L < 7) else b - .5 if di == 0 else a + .5, pane='g_pane_cafe' if not over.get('dim') else 'g_pane_shop'); continue
        if ground == 'garage' and i == 0:
            with h.at(): h.slats(a, b, .01, y1, -.14, r.choice(((.5, .5, .48), (.16, .09, .05), (.06, .11, .08), (.30, .29, .26))), .12); [p.quad((x, 0, -.14), (x, 0, 0), (x, y1, 0), (x, y1, -.14), wm, both=True, col=wc) for x in (a, b)]; p.quad((a, y1, -.14), (b, y1, -.14), (b, y1, 0), (a, y1, 0), wm, both=True, col=wc)
            continue
        if gate and (a, b) == (gx[0], gx[1]): h.trim(a - .28, a, 0, y1 + .28, .06, col=tc); h.trim(b, b + .28, 0, y1 + .28, .06, col=tc); h.trim(a, b, y1, y1 + .28, .06, col=tc); continue
        if y < .5: h.door((a + b) / 2, b - a, y1, r.choice(s['dk']), dc, light_=.45 if y1 > 2.3 else 0, rm=rev['rm'], rc=rev['rc']); ar and ar != 'soldier' and h.around('hood' if ar == 'ped' else ar, (a + b) / 2, .0, b - a, y1, tc, bc=wc, bm=wm)
        else: sh = None if not s['shut'] else r.choice((0, 0, .2, .5, 1)) if r.random() < s['shut'] else 0; h.win((a + b) / 2, y, b - a, y1 - y, s['kind'], fc, shut=sh, sc=tc, plants=s.get('plants') and r.random() < .7, **rev); ar and h.around('key' if ar in ('ped', 'hood') else ar, (a + b) / 2, y, b - a, y1 - y, tc, bc=wc, bm=wm)
    prev = 0; base = .42 if L < 10 else .7
    for a, b in sorted((g[0], g[1]) for g in gh if g[2] < .5) + [(L, L)]:
        if a - prev > .06: h.trim(prev, a, 0, base, .035, 'plinth' if r.random() < .6 or paint else 'g_trim', c3(tc, .55))
        prev = b
    if s['band']:
        h.trim(0, L, gf - .12, gf + .06, .05 if L < 10 else .12, col=tc)
        if L > 10: [h.trim(0, L, gf * q - .02, gf * q + .02, -.01, col=c3(gc, .7)) for q in (.38, .55, .72, .88)]; h.trim(0, L, gf + fh - .1, gf + fh + .04, .07, col=tc)
    h.trim(0, L, top - .24, top + .02, .10 if L < 10 else .30, col=tc); L > 10 and h.trim(0, L, top - .5, top - .24, .10, col=tc)
    if L > 10 and s['band']: 
        with h.at(): [p.box((x, top - .36, .16), (.12, .22, .22), 'g_trim', col=tc) for x in np.arange(.3, L, .62)]
    if s.get('balc') and r.random() < s['balc'] + .2:
        for k in range(1 if r.random() < .5 else 0, fl):
            for i in ([n // 2] if n % 2 else [1, n - 2]): balcony(h, xs[i], gf + k * fh + .02, 1.9, .95)
    rk = roof or s['roof']; dorm = [(x, 1.15) for x in xs if r.random() < s['dorm']] if rk != 'flat' else []; h.roof(L, top, rk, D, s['rise'] * r.uniform(.9, 1.1), r.choice(s['rm']) if rk == 'gable' else 'g_tiles' if r.random() < .6 else 'g_slate', c3((1, 1, 1), r.uniform(.8, 1)), gm=wm if wm in ('g_brick', 'g_brickd', 'g_brickw', 'g_brickp') else 'gable_w', gc=c3(wc, .85) if wm != 'g_stucco' else (.8, .8, .78), dorm=dorm[:3], chim=2 if L < 10 else 3)
    with h.at(): p.quad((0, .003, -.4), (0, .003, .01), (L, .003, .01), (L, .003, -.4), 'g_conc', both=True, col=(.5, .5, .5))      # no hole to look into behind a recessed door
    h.pipe(.12, top - .2, 0 if L < 10 else .0); r.random() < .6 and h.cable(0, L, gf - .3 + r.uniform(-.1, .1), .06); h.dirt_things(L, gh, wc)
    if s.get('tags'): tags(h, L, gh, r, seed)
    if s.get('scar'):      # plaster that has let go, only where there is wall
        r3 = random.Random(seed * 7 + 5); all_ = [q[:4] for q in holes] + [q[:4] for q in gh]; done_ = 0
        for i in range(60):
            if done_ >= s['scar']: break
            w, hh = r3.uniform(.35, 1.1), r3.uniform(.3, 1.2); x, y = r3.uniform(w, L - w), r3.uniform(.9, top - 1.4)
            if any(x + w * .55 > q[0] - .22 and x - w * .55 < q[1] + .22 and y + hh * .55 > q[2] - .22 and y - hh * .55 < q[3] + (.75 if q[2] > .1 else 1.1) for q in all_) or abs(y - gf) < hh * .6 + .15: continue
            done_ += 1; an = np.linspace(0, 6.283, 15, endpoint=False); q = [r3.uniform(.55, 1.0) for _ in an]
            with h.at():
                for k, z, mm, cc in ((1.12, .010, 'g_stucco2', (.42, .38, .32)), (1.0, .016, 'g_brick', (.46, .30, .24))): V = [(x, y, z)] + [(x + math.cos(a) * w * .5 * u * k, y + math.sin(a) * hh * .5 * u * k, z) for a, u in zip(an, q)]; p.add(V, [(0, j + 1, (j + 1) % 15 + 1) for j in range(15)], mm, None, 'box', both=True, col=cc, off=(0, 0))
    if s.get('masks'): [put('mask.%d' % ((seed + i) % 3), 0, 0, 0, s=.82, M=M @ T((q[0] + q[1]) / 2, q[3] + .27, .05), solid=False, shadow=False) for i, q in enumerate(gh) if not (ground in ('shop', 'garage') and i == 0) and q[3] + .7 < gf]
    if s.get('figures') and n > 2 and seed % 2 == 0:
        for i in range(n - 1): (i + seed // 2) % 2 == 0 and put('figure.%d' % (i % 2), 0, 0, 0, M=M @ T((xs[i] + xs[i + 1]) / 2, gf + .62, .03), solid=False)
    if back and gate: backside(M, L, D, top, wm, wc, seed, p)
    elif back: backside(M, L, D, top, wm, wc, seed, p)
    ry = math.degrees(math.atan2(M[0, 2], M[2, 2]))
    for a, b, y0, dz in ([(0, L, 0, .6)] if not gate else [(0, gx[0], 0, D), (gx[1], L, 0, D), (gx[0], gx[1], gate[2], D)]):
        if b - a > .05: c = M @ A(((a + b) / 2, 0, -dz / 2, 1)); G.solids.append(dict(c=[round(float(c[0]), 3), 6 + y0 / 2, round(float(c[2]), 3)], s=[round(b - a, 3), 12 - y0, dz], ry=round(ry, 1), g=0))
    p.done(draw=r.random() < .6); return top
def balcony(h, x, y, w, d, m='ironwork'):
    p = h.p
    with h.at():
        p.box((x, y - .09, d / 2), (w, .16, d), 'g_conc'); n = int(w / .13); p.box((x, y + 1.0, d - .03), (w, .05, .05), m); [p.box((x + sx * (w / 2 - .02), y + 1.0, d / 2), (.05, .05, d), m) for sx in (-1, 1)]; [p.box((x - w / 2 + w * (i + .5) / n, y + .5, d - .03), (.014, 1.0, .014), m) for i in range(n)]; [p.box((x + sx * (w / 2 - .02), y + .5, d * (i + .5) / 5), (.014, 1.0, .014), m) for sx in (-1, 1) for i in range(5)]
        if h.r.random() < .5: p.box((x - .5, y + .85, d + .08), (.7, .16, .18), 'g_paint', col=(.30, .14, .08)); [p.box((x - .75 + .1 * i, y + .97, d + .08), (.07, .12, .1), 'g_paint', col=(.03, .07, .02)) for i in range(6)]
TAGS = ['g_t%d' % i for i in range(12)]
def tags(h, L, gh, r, seed, y1=2.0, n=None, throws=True):
    p = h.p; free = lambda x, w: all(x + w / 2 < g[0] - .02 or x - w / 2 > g[1] + .02 for g in gh)
    for i in range(n or int(L * .55)):
        t = r.choice(TAGS + ['t_a', 't_b', 't_c', 't_d']); q = props.pr(t); k = r.uniform(.6, 1.25); x = r.uniform(.5, L - .5)
        if free(x, q[4] * k): 
            with h.at(): sign(p, t, T(x, r.uniform(.5, y1), .003 + i * .0006) @ R('z', r.uniform(-8, 8)), k)
    if throws:
        for t in r.sample(['g_p0', 'g_p1', 'g_p2', 'g_p3'], 2):
            q = props.pr(t); c = [x for x in np.arange(q[4] / 2 + .1, L - q[4] / 2, .4) if free(x, q[4] * .9)]
            if c:
                with h.at(): sign(p, t, T(r.choice(c), .95, .012) @ R('z', r.uniform(-3, 3)), r.uniform(.8, 1.05))
    for i in range(int(L * .5)):
        t = r.choice(('q_floh', 'q_nacht', 'q_moth', 'q_tin', 'q_demo', 'q_katze', 'q_zimmer', 'p_dogs', 'p_plastik', 'p_salt', 'p_tide')); x = r.uniform(.4, L - .4)
        if free(x, .62):
            with h.at(): sign(p, t, T(x, r.uniform(1.25, 1.7), .02 + i * .0007) @ R('z', r.uniform(-3, 3)), r.uniform(.8, 1.1))
def backside(M, L, D, top, wm, wc, seed, p):
    """the wall nobody was meant to see: few windows, a pipe, a small extension"""
    m = M @ T(L, 0, -D) @ R('y', 180); h = H(p, m, seed + 5); r = h.r; hs = [(x - .45, x + .45, y, y + 1.2) for x in np.arange(1.2, L - .8, 2.3) for y in np.arange(3.8, top - 1.6, 2.9)]
    for a, b, y, y1 in hs: h.trim(a - .05, b + .05, y1, y1 + .16, .01, col=(.7, .7, .68), z=.02); h.win((a + b) / 2, y, b - a, y1 - y, 'tilt', deep=.02, z=.03, rm=wm, rc=wc)
    h.pipe(L * .5, top - .1, .02)
def row(tag, z, side, x0, x1, style, seed, grounds=None, block=None, **k):
    """a stretch of street: houses until it is full"""
    r = random.Random(seed); x = x0; i = 0; w0, w1 = ST[style]['w']; made = []
    while x < x1 - .5:
        w = r.uniform(w0, w1); w = x1 - x if x1 - x - w < w0 * .8 else w; w = min(w, x1 - x); M, L = face(x, x + w, z, side); g = (grounds or {}).get(i, {}); g = dict(ground=g) if isinstance(g, str) else g; house('%s_%d' % (tag, i), M, L, style, seed * 13 + i, block=block or '%s%d' % (tag, i // 4), **dict(k, **g)); made.append((x, x + w)); x += w; i += 1
    return made
def far_house(p, M, L, top, wm, wc, seed, fw=1.05, fh=2.95, gf=3.2, wh=1.7, rise=2.6, rm='g_tiles', deep=9., gap=2.3, sill=True, tc=WHITE, pane='g_pane'):
    """for the end of a view: the windows lie on the wall"""
    h = H(p, M, seed); r = h.r; h.wall(0, L, 0, top, wm, col=wc); n = max(1, int(L / gap)); nf = max(0, int((top - gf + .3) / fh))
    with h.at():
        for i in range(n):
            x = L * (i + .5) / n
            for y in [1.0] + [gf + k * fh + .7 for k in range(nf)]: a, b = x - fw / 2, x + fw / 2; p.quad((a - .12, y - .1, .02), (b + .12, y - .1, .02), (b + .12, y + wh + .16, .02), (a - .12, y + wh + .16, .02), 'g_trim', col=tc); h.pane(a, b, y, y + wh, .035, pane); p.box((x, y + wh / 2, .04), (.07, wh, .03), 'joinery')
        p.box((L / 2, top - .08, .10), (L, .22, .24), 'g_trim', col=tc)
    h.roof(L, top, 'gable' if rise else 'flat', deep, rise, rm, gm=wm, gc=wc, chim=2)
def far_row(tag, M, L, style, seed, block=None, tops=(6, 9.5), wide=None):
    s = ST[style]; r = random.Random(seed); x = 0; p = P('far_' + tag, block or 'far_' + tag); w0, w1 = wide or s['w']
    while x < L - .5: w = r.uniform(w0, w1); w = L - x if L - x - w < w0 * .7 else w; far_house(p, M @ T(x, 0, 0), w, r.uniform(*tops), s['wall'], c3(r.choice(s['cols']), r.uniform(.85, 1)), seed * 7 + int(x), rm=r.choice(s['rm']), rise=s['rise'] * r.uniform(.8, 1.1), deep=s['deep']); x += w
    c = M @ A((L / 2, 0, -.3, 1)); ry = math.degrees(math.atan2(M[0, 2], M[2, 2])); G.solids.append(dict(c=[round(float(c[0]), 3), 6, round(float(c[2]), 3)], s=[round(L, 3), 12, .6], ry=round(ry, 1), g=0)); p.done(draw=False)
# ------------------------------------------------------------------ half-timbered houses: each floor hangs a little further over the lane
TIMC = ((.95, .91, .80), (.94, .84, .62), (.90, .74, .56), (.92, .92, .90), (.80, .56, .42), (.78, .82, .70)); TIMB = ((.10, .055, .035), (.055, .045, .04), (.16, .035, .025), (.13, .09, .06))
def timber(name, M, L, seed, floors=2, ground='flat', sign_=None, block=None, roof='gable', gf=2.7, fh=2.45, jet=.22, deep=10., awn=None, dim=0, fill=None, wood=None, shop=None):
    r = random.Random(seed * 17 + 3); p = P('t_' + name, block or 'row_' + name[:2]); h = H(p, M, seed); fc = c3(fill or r.choice(TIMC), .9 + .15 * r.random()); wc = wood or r.choice(TIMB); n = max(3, int(round(L / 1.15))); b = L / n; g = lambda *a: p.box(*a, 'g_beam', col=c3(wc, .85 + .3 * r.random()))
    def beamed(z, y, hh, wins, w0=.62):
        """one floor: posts at every bay, a sill and a head rail, braces near the ends"""
        with h.at():
            for i in range(n + 1): x = min(max(b * i, .09), L - .09); g((x, y + hh / 2, z + .015), (.17, hh, .10))
            for yy in (y + .09, y + hh - .09): g((L / 2, yy, z + .02), (L, .18, .11))
            for i in range(n):
                x = b * (i + .5)
                if i in wins: [g((x, y + yy, z + .012), (b - .17, .12, .09)) for yy in (w0 - .06, w0 + 1.26)]; continue
                if i in (0, n - 1) or r.random() < .25: s = 1 if (i < n / 2) else -1; ln = math.hypot(b - .1, hh - .3); p.box((x, y + hh / 2, z + .010), (.14, ln, .08), 'g_beam', col=wc, rot=R('z', s * -math.degrees(math.atan2(b - .1, hh - .3))))
                else: g((x, y + hh * .45, z + .012), (b - .17, .12, .09))
    z = 0.; top = gf + floors * fh; di = r.choice((0, n - 1)); gh = []
    if ground == 'shop': H_ = 2.2; a0, b0 = (b * 1.0 + .1, L - .15) if di == 0 else (.15, L - b - .1); gh = [(a0, b0, 0, H_), (b * di + .12, b * (di + 1) - .12, 0, 2.15)]
    else: gh = [(b * di + .12, b * (di + 1) - .12, 0, 2.15)] + [(b * i + .14, b * (i + 1) - .14, .85, 2.05) for i in range(n) if i != di and i % 2 == di % 2]
    h.wall(0, L, 0, gf, 'g_stucco2', gh, col=c3(fc, .92)); h.trim(0, L, 0, .35, .05, 'plinth', (.8, .78, .74)) if not any(q[2] < .1 and q[0] > .3 for q in gh) else None
    for i, q in enumerate(gh):
        if ground == 'shop' and i == 0: shopfront(h, q[0], q[1], q[3], c3(shop or r.choice(SHOPC), 1), sign_, awn=awn, door=None, pane='g_pane_cafe' if not dim else 'g_pane_shop', board=.42); continue
        if q[2] < .1: h.door((q[0] + q[1]) / 2, q[1] - q[0], q[3], r.choice(('planks', 'panel')), r.choice(((.10, .055, .03), (.03, .08, .06), (.14, .03, .025))), light_=0, rm='g_beam', rc=wc)
        else: h.win((q[0] + q[1]) / 2, q[2], q[1] - q[0], q[3] - q[2], 'small', WHITE, .08, 'g_beam', wc, sill='g_beam', sc=wc)
    for k in range(floors):
        y = gf + k * fh; z1 = z + jet * (1 if k < 2 else .5); wins = [i for i in range(n) if i % 2 == (k + di) % 2 or r.random() < .3]; wh = [(b * i + .10, b * (i + 1) - .10, y + .62, y + 1.82) for i in wins]
        with h.at(): p.quad((0, y, z), (L, y, z), (L, y, z1), (0, y, z1), 'g_beam', col=wc, both=True); [p.box((b * i if 0 < i < n else min(max(b * i, .09), L - .09), y - .07, (z + z1) / 2 + .05), (.15, .16, z1 - z + .16), 'g_beam', col=wc) for i in range(n + 1)]; [p.quad((x, y, z1 - .6), (x, y, z1), (x, y + fh, z1), (x, y + fh, z1 - .6), 'g_stucco2', both=True, col=fc) for x in (0, L)]
        z = z1; h.wall(0, L, y, y + fh, 'g_stucco2', wh, z, fc); beamed(z, y, fh, wins)
        for q in wh: h.win((q[0] + q[1]) / 2, q[2], q[1] - q[0], q[3] - q[2], 'small', WHITE, .07, 'g_beam', wc, sill=None, z=z, plants=r.random() < .25)
    h.roof(L, top, roof, deep, L * .55 if roof != 'gable' else 4.2, 'g_tiles', c3((1, .92, .86), r.uniform(.8, 1)), gm='g_stucco2', gc=fc, dorm=[(L * q, 1.1) for q in ((.3, .7) if L > 7 else (.5,))] if roof == 'gable' else (), dc=WHITE, chim=1, z=z)
    if roof == 'front':
        with h.at(): [g((x, top + (L * .55 * (1 - abs(x - L / 2) / (L / 2))) / 2, z + .02), (.15, max(.1, L * .55 * (1 - abs(x - L / 2) / (L / 2)) - .1), .09)) for x in np.arange(b, L - .1, b)]; g((L / 2, top + .08, z + .03), (L, .18, .12))
    with h.at(): p.quad((0, .003, -.4), (0, .003, .01), (L, .003, .01), (L, .003, -.4), 'g_conc', both=True, col=(.5, .5, .5))
    c = M @ A((L / 2, 0, -.3, 1)); ry = math.degrees(math.atan2(M[0, 2], M[2, 2])); G.solids.append(dict(c=[round(float(c[0]), 3), 6, round(float(c[2]), 3)], s=[round(L, 3), 12, .6], ry=round(ry, 1), g=0)); p.done(draw=r.random() < .5); return top
def trow(tag, z, side, x0, x1, seed, over=None, w=(5.2, 8.5), floors=(2, 3)):
    """a lane of half-timbered houses, now and then a plain one between them"""
    r = random.Random(seed); x = x0; i = 0
    while x < x1 - .5:
        q = r.uniform(*w); q = x1 - x if x1 - x - q < w[0] * .8 else q; M, L = face(x, x + q, z, side); o = (over or {}).get(i, {})
        if o.get('plain') or (i % 5 == 3 and not o): house('%s_%d' % (tag, i), M, L, 'swiss', seed + i, floors=r.randint(1, 2), block='%s%d' % (tag, i // 3), shutters=None)
        else: timber('%s_%d' % (tag, i), M, L, seed * 11 + i, o.pop('floors', r.randint(*floors)), roof=o.pop('roof', r.choice(('gable', 'gable', 'front'))), block='%s%d' % (tag, i // 3), **o)
        x += q; i += 1
