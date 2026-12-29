"""The library of the grounds: everything that stands about more than once. A maker is called with a part and the words after the dots of its name ('bin.g', 'tree.plane.2').
p.sol: boxes nobody walks through (x0, x1, y0, y1, z0, z1)."""
from grounds_kit import *
import grounds_kit as GK
rr = random.Random
G_ = lambda *c: dict(col=c)
# ------------------------------------------------------------------ trees, bare or budding
KIND = dict(plane=dict(h=11, fork=3.4, r=.21, n=5, spread=48, lift=.18, bark='g_bark', lv=4, twig=1.3), chest=dict(h=9.5, fork=2.5, r=.24, n=6, spread=58, lift=.10, bark='g_barkd', lv=4, twig=1.2), linden=dict(h=8, fork=2.6, r=.13, n=5, spread=36, lift=.25, bark='g_barkd', lv=3, twig=1.15), young=dict(h=5, fork=2.1, r=.05, n=5, spread=34, lift=.3, bark='g_barkd', lv=2, twig=.95), poplar=dict(h=17, fork=2.4, r=.24, n=0, spread=20, lift=.9, bark='g_barkd', lv=2, twig=1.9), birch=dict(h=9, fork=3.2, r=.11, n=5, spread=30, lift=.1, bark='g_bark', lv=3, twig=1.2), wood=dict(h=13, fork=5.5, r=.17, n=5, spread=38, lift=.25, bark='g_barkd', lv=2, twig=2.2))
@maker
def tree(p, kind='linden', seed='0', bud='0'):
    k = KIND[kind]; r = rr(int(seed) * 97 + len(kind)); cards = []; b0 = 2 if bud == '1' else 0; up = A((0, 1., 0))
    def limb(o, d, L, rad, lv):
        n = 5 if lv >= 3 else 4; P_ = [A(o, float)]; d = A(d, float); w = .10 if lv >= 3 else .17
        for i in range(n): d = d + A([r.gauss(0, w) for _ in range(3)]) + up * k['lift'] * .22; d /= np.linalg.norm(d); P_.append(P_[-1] + d * L / n)
        rads = np.linspace(rad, rad * (.62 if lv > 1 else .3), n + 1); p.tube(P_, rads, k['bark'], 9 if lv >= 4 else 6 if lv == 3 else 4 if lv == 2 else 3, caps=(False, False))
        if lv <= 1: cards.extend([(P_[-2], d), (P_[-1] - d * .3, d)] + ([(P_[1], d)] if r.random() < .6 else [])); return
        m = r.randint(3, 4) if lv > 2 else r.randint(3, 5)
        for j in range(m):
            t = r.uniform(.45, 1) if j else 1.0; q = t * n; i = min(int(q), n - 1); at = P_[i] * (1 - (q - i)) + P_[i + 1] * (q - i); s = np.cross(d, A([r.gauss(0, 1) for _ in range(3)])); s /= np.linalg.norm(s); a = math.radians(r.uniform(18, k['spread'] * .95)); e = d * math.cos(a) + s * math.sin(a); limb(at, e, L * r.uniform(.55, .80), rads[i] * r.uniform(.5, .72), lv - 1)
    H_ = k['h'] * r.uniform(.9, 1.1); lean = A((r.gauss(0, .03), 1, r.gauss(0, .03))); T0 = [(0, -.1, 0), tuple(lean * .5), tuple(lean * k['fork'] * .6 + A((r.gauss(0, .05), 0, r.gauss(0, .05)))), tuple(lean * k['fork'])]; R0 = k['r']
    if kind == 'poplar':
        tip = [tuple(lean * h + A((r.gauss(0, .06), 0, r.gauss(0, .06)))) for h in np.linspace(k['fork'], H_, 8)]; p.tube(T0[:3] + tip, np.concatenate([[R0 * 1.4, R0, R0 * .95], np.linspace(R0 * .9, .02, 8)]), k['bark'], 9, caps=(False, False))
        for h in np.arange(k['fork'], H_ - .6, .20): a = r.uniform(0, 6.28); L = (1 - ((h - 6) / 13) ** 2) * 3.6 * r.uniform(.7, 1.15); w_ = r.uniform(.42, .72); d = A((math.cos(a) * w_, 1, math.sin(a) * w_)); limb(lean * h, d / np.linalg.norm(d), max(.8, L), .05, 1)
    else:
        p.tube(curve(T0, 3), np.interp(np.linspace(0, 3, 10), range(4), [R0 * 1.55, R0 * 1.08, R0, R0 * .98]), k['bark'], 12, caps=(False, False)); a0 = r.uniform(0, 6)
        for j in range(k['n']): a = a0 + j * 6.283 / k['n'] + r.uniform(-.35, .35); s = math.radians(r.uniform(k['spread'] * .45, k['spread'])) * (.35 if j == 0 else 1); d = A((math.sin(s) * math.cos(a), math.cos(s), math.sin(s) * math.sin(a))); limb(A(T0[-1]) - up * r.uniform(0, .5), d, (H_ - k['fork']) * r.uniform(.40, .52), R0 * r.uniform(.45, .62), k['lv'] - 1 if k['lv'] > 2 else k['lv'])
    # the finest twigs: thin pointed slivers, a stem with side shoots; buds on trees that are ahead of the others
    V, BV = [], []; z = k['twig']; cam = lambda e: (lambda q: q / max(np.linalg.norm(q), 1e-6))(np.cross(e, A([r.gauss(0, 1), r.gauss(0, .3), r.gauss(0, 1)])))
    def sliver(o, e, L, w): s_ = cam(e) * w / 2; t = o + e * L; V.extend((o - s_, o + s_, t)); return t
    for o, d in cards:
        L = z * r.uniform(.55, .95); m = o + d * L * .5; bend = d + A([r.gauss(0, .16) for _ in range(3)]) + up * .1; bend /= np.linalg.norm(bend); sliver(o, d, L * .62, .030); tip = sliver(m, bend, L * .5, .019); bud == '1' and BV.append(tip)
        for j in range(r.randint(4, 6)):
            t = r.uniform(.12, .95); s_ = np.cross(d, A([r.gauss(0, 1) for _ in range(3)])); s_ /= max(np.linalg.norm(s_), 1e-6); e = d * r.uniform(.5, .9) + s_ * r.uniform(.5, .8) + up * .12; e /= np.linalg.norm(e); tip = sliver(o + d * L * t, e, L * r.uniform(.26, .55), .017); bud == '1' and BV.append(tip)
    V = A(V); F = np.arange(len(V)).reshape(-1, 3); N = np.tile((0, 1., 0), (len(V), 1)); tw = dict(col=(.62, .56, .50)); p.add(V, F, k['bark'], None, 'box', **tw); p.LN[-1] = N[F].reshape(-1, 3) * .7 + p.LN[-1] * .3; p.add(V, F[:, ::-1], k['bark'], None, 'box', **tw); p.LN[-1] = N[F].reshape(-1, 3) * .7 + p.LN[-1] * .3
    if BV: b = A(BV); n = len(b); w = np.stack([A([r.uniform(-1, 1) for _ in range(3)]) for _ in range(n)]) * .028; h = np.tile((0, .045, 0), (n, 1)); Q = np.concatenate([b - w, b + w, b + h, b - w, b + h, b + w]); p.add(Q, np.stack([np.arange(n) + n * i for i in range(3)], -1), 'g_hedge', None, 'box', col=(1, 1, .8)); p.add(Q, np.stack([np.arange(n) + n * i for i in range(3, 6)], -1), 'g_hedge', None, 'box', col=(1, 1, .8))
    p.sol = [(-R0 * 1.2, R0 * 1.2, 0, 3, -R0 * 1.2, R0 * 1.2)]
@maker
def pine(p, seed='0'):
    r = rr(int(seed) + 5); H_ = r.uniform(9, 14); p.cyl((0, -.1, 0), (0, H_ * .9, 0), .16, 'g_barkd', .03, 7)
    for i in range(9): y = H_ * (.18 + .09 * i); w = (1 - i / 9.5) * 2.4 + .3; n = 9; an = [r.uniform(-.1, .1) + q * 6.283 / n for q in range(n)]; C = [[(math.cos(a) * w * (1 if j % 2 else .72), y - .35 - .15 * (j % 2), math.sin(a) * w * (1 if j % 2 else .72)) for j, a in enumerate(an)], [(math.cos(a) * .08, y + H_ * .13, math.sin(a) * .08) for a in an]]; p.ring(C, 'g_needle', col=(r.uniform(.8, 1),) * 3, both=True)
    p.sol = [(-.2, .2, 0, 3, -.2, .2)]
@maker
def hedge(p, L='3', h='1.2', seed='0'):
    r = rr(int(seed)); L, h = float(L), float(h); nx, m = int(L / .25), 7; C = []
    for i in range(nx + 1): x = -L / 2 + L * i / nx; C.append([(x + r.uniform(-.04, .04), max(0, y * h + r.uniform(-.05, .05)), z * .34 + r.uniform(-.05, .05)) for y, z in ((0, -1), (.4, -1.05), (.85, -1), (1, -.6), (1, .6), (.85, 1), (.4, 1.05), (0, 1))])
    p.ring(C, 'g_hedge', close=False, col=(.95, 1, .9)); [p.add(C[k], [(0, 1, 6, 7), (1, 2, 5, 6), (2, 3, 4, 5)], 'g_hedge', None, 'box', both=True) for k in (0, -1)]; p.sol = [(-L / 2, L / 2, 0, h, -.36, .36)]
@maker
def treegrate(p): p.box((0, .004, 0), (1.3, .012, 1.3), 'iron'); [p.box((x, .012, 0), (.03, .008, 1.2), 'g_plate') for x in np.arange(-.55, .56, .11) if abs(x) > .17]; [p.cyl((a * .42, 0, b * .42), (a * .30, 1.3, b * .30), .018, 'g_galva', seg=6) for a in (-1, 1) for b in (-1, 1)]
# ------------------------------------------------------------------ lamps. the arm points to +z; LAMPS keeps where the light sits
def lampkind(at):
    def w(f): GK.LAMPS[f.__name__] = at; return maker(f)
    return w
@lampkind((0, 6.72, 1.62))
def lampmast(p): p.cyl((0, 0, 0), (0, 1.1, 0), .085, 'g_galva', seg=12); p.cyl((0, 1.1, 0), (0, 6.3, 0), .062, 'g_galva', .045, 10); p.tube([(0, 6.3, 0), (0, 6.65, .12), (0, 6.82, .6), (0, 6.86, 1.2)], .034, 'g_galva', 7, 4); p.box((0, 6.84, 1.60), (.26, .13, .72), 'lampbody', r=.05, seg=2); p.box((0, 6.765, 1.62), (.19, .05, .48), 'sodium', r=.018); p.box((0, .8, .075), (.10, .34, .03), 'g_galva'); p.sol = [(-.09, .09, 0, 3, -.09, .09)]
@lampkind((0, 6.6, 1.5))
def lamppole_fr(p):      # the concrete pole that also carries the wires
    H_ = 7.6
    for s in (-1, 1): p.box((s * .085, H_ / 2, 0), (.06, H_, .20), 'g_conc')
    [p.box((0, y, 0), (.12, .30, .17), 'g_conc') for y in np.arange(.5, H_, .95)]; p.tube([(0, 6.3, .1), (0, 6.62, .5), (0, 6.74, 1.1)], .025, 'g_galva', 6, 4); p.box((0, 6.70, 1.42), (.24, .11, .62), 'lampbody', r=.04, seg=2); p.box((0, 6.635, 1.46), (.17, .05, .42), 'sodium', r=.016); [(p.cyl((x, 7.3, .0), (x, 7.42, .0), .035, 'g_print' if False else 'joinery', seg=8)) for x in (-.3, .3)]; p.box((0, 7.28, 0), (.8, .05, .06), 'g_galva'); p.box((0, 1.5, .12), (.14, .20, .02), 'g_paint', col=(.7, .55, .05)); p.sol = [(-.13, .13, 0, 3, -.12, .12)]
@lampkind((0, 3.62, 0))
def lampold(p):          # a lantern of the old town, or a copy from 1986
    p.lathe([(.17, 0), (.17, .12), (.12, .2), (.10, .75), (.12, .8), (.055, .9), (.045, 3.1), (.08, 3.16), (.05, 3.22)], 'ironwork', 10); n = 6; an = np.arange(n) * 6.283 / n; lo, hi = .13, .23
    [p.cyl((math.cos(a) * lo, 3.26, math.sin(a) * lo), (math.cos(a) * hi, 3.78, math.sin(a) * hi), .012, 'ironwork', seg=4) for a in an]; p.lathe([(lo + .02, 3.22), (lo + .02, 3.27), (.02, 3.27)], 'ironwork', n, hard=True); p.lathe([(hi + .05, 3.78), (hi + .05, 3.82), (.10, 4.02), (.04, 4.06), (.03, 4.16), (.001, 4.18)], 'ironwork', n, hard=True); p.lathe([(.05, 3.30), (.075, 3.40), (.075, 3.58), (.04, 3.68), (.001, 3.70)], 'sodium', 10); p.sol = [(-.14, .14, 0, 3, -.14, .14)]
@lampkind((0, 5.35, 0))
def lampball(p): p.cyl((0, 0, 0), (0, 5.1, 0), .055, 'g_paint', .042, 9, **G_(.05, .06, .055)); p.lathe([(.05, 5.08), (.34, 5.16), (.36, 5.22), (.05, 5.24)], 'lampbody', 16); p.lathe([(.05, 5.22), (.27, 5.24), (.30, 5.38), (.24, 5.52), (.10, 5.58), (.001, 5.59)], 'sodium', 16); p.lathe([(.36, 5.60), (.38, 5.62), (.001, 5.72)], 'lampbody', 16); p.sol = [(-.08, .08, 0, 3, -.08, .08)]
@lampkind((0, 9.0, 2.3))
def lamphigh(p): p.cyl((0, 0, 0), (0, 8.6, 0), .10, 'g_galva', .055, 10); p.tube([(0, 8.6, 0), (0, 9.05, .3), (0, 9.16, 1.3), (0, 9.14, 1.9)], .04, 'g_galva', 7, 4); p.box((0, 9.12, 2.25), (.32, .12, .80), 'lampbody', r=.04, seg=2); p.box((0, 9.05, 2.3), (.24, .04, .55), 'sodium', r=.015); p.sol = [(-.12, .12, 0, 3, -.12, .12)]
@lampkind((0, 6.35, 0))
def lampspan(p): p.box((0, 6.52, 0), (.30, .14, .66), 'lampbody', r=.05, seg=2); p.box((0, 6.43, 0), (.22, .05, .48), 'sodium', r=.018); p.cyl((0, 6.58, 0), (0, 6.82, 0), .012, 'g_galva', seg=5)      # hangs on a wire over the road
@lampkind((0, 4.6, .55))
def lampwall(p): p.tube([(0, 4.35, .02), (0, 4.70, .18), (0, 4.80, .42)], .022, 'ironwork', 6, 4); p.box((0, 4.5, .01), (.10, .5, .03), 'ironwork'); p.lathe([(.03, .16), (.06, .12), (.17, 0), (.16, 0), (.03, .1)], 'g_paint', 14, T(0, 4.64, .55), **G_(.03, .05, .04)); p.lathe([(.07, .03), (.05, -.03), (.001, -.04)], 'sodium', 10, T(0, 4.64, .55))
# ------------------------------------------------------------------ on the pavement
BINC = dict(g=(.03, .10, .05), y=(.55, .40, .03), b=(.03, .10, .30), k=(.03, .032, .035), r=(.35, .03, .025), n=(.16, .08, .04), w=(.6, .6, .58))
@maker
def bin(p, c='g'):
    b = (.05, .055, .058); p.ring([[(sx * w, y, sz * d) for sx, sz in ((-1, -1), (1, -1), (1, 1), (-1, 1))] for y, w, d in ((.08, .22, .25), (.95, .28, .34))], 'g_paint', col=b, hard=True); p.box((0, .98, -.0), (.60, .07, .74), 'g_paint', r=.02, col=BINC[c]); [p.cyl((s * .24, .10, .27), (s * .29, .10, .27), .10, 'g_rubber', seg=12) for s in (-1, 1)]; p.cyl((-.24, 1.0, .40), (.24, 1.0, .40), .016, 'g_paint', seg=6, col=b); p.sol = [(-.3, .3, 0, 1.02, -.36, .38)]
@maker
def skip(p, c='g'):      # the big one on four wheels
    p.ring([[(sx * w, y, sz * d) for sx, sz in ((-1, -1), (1, -1), (1, 1), (-1, 1))] for y, w, d in ((.20, .60, .44), (1.05, .68, .53), (1.08, .70, .55))], 'g_paint', col=(.06, .065, .07) if c == 'k' else (.20, .21, .20), hard=True); p.tube([(0, 1.08, -.56), (0, 1.24, -.3), (0, 1.29, 0), (0, 1.24, .3), (0, 1.08, .56)], .01, 'g_rubber', 3); C = [[(x, 1.08 + .2 * math.cos(q), .56 * math.sin(q)) for q in np.linspace(-1.5, 1.5, 9)] for x in (-.69, .69)]; p.ring(C, 'g_paint', close=False, col=BINC[c], both=True); [p.cyl((sx * .5, .09, sz * .36), (sx * .5 + .05, .09, sz * .36), .09, 'g_rubber', seg=10) for sx in (-1, 1) for sz in (-1, 1)]; [p.box((sx * .70, .95, 0), (.03, .05, .8), 'g_galva') for sx in (-1, 1)]; p.sol = [(-.7, .7, 0, 1.2, -.56, .56)]
@maker
def bollard(p, k='a'):
    if k == 'a': p.cyl((0, 0, 0), (0, .92, 0), .04, 'potelet', seg=10); p.lathe([(.04, .92), (.05, .94), (.05, .98), (.02, 1.03), (.001, 1.03)], 'potelet', 10)
    elif k == 'nl': p.lathe([(.09, 0), (.09, .7), (.10, .72), (.10, .78), (.06, .86), (.001, .88)], 'g_paint', 10, **G_(.35, .06, .04)); p.lathe([(.092, .52), (.092, .62)], 'g_paint', 10, **G_(.7, .7, .68))
    elif k == 'c': p.lathe([(.17, 0), (.16, .42), (.11, .52), (.001, .54)], 'g_conc', 12)
    p.sol = [(-.08, .08, 0, .95, -.08, .08)]
@maker
def post(p, s='t_nopark', s2='', h='2.5'):
    h = float(h); p.cyl((0, 0, 0), (0, h, 0), .030, 'g_galva', seg=8); y = h
    for n in (s, s2):
        if n: q = props.pr(n); y -= q[5] / 2 + .02; sign(p, n, T(0, y, .038), 1); p.box((0, y, .030), (q[4] * .7, q[5] * .7, .006), 'g_galva'); y -= q[5] / 2
    p.sol = [(-.05, .05, 0, h, -.05, .05)]
@maker
def nameplate(p, n='r_lille', k='1'): q = props.pr(n); p.box((0, 0, .008), (q[4] * float(k), q[5] * float(k), .012), 'g_galva'); sign(p, n, T(0, 0, .015), float(k), lift=.002)
@maker
def board(p, n='q_floh', k='1', lit='0'): q = props.pr(n); sign(p, n, T(0, 0, 0), float(k), lit == '1', .004)
@maker
def bench(p, k='wood'): [(p.box((x, .21, 0), (.06, .42, .40), 'g_conc' if k == 'conc' else 'ironwork'), p.box((x, .62, -.20), (.05, .45, .05), 'ironwork', rot=R('x', -12))) for x in (-.75, .75)]; [p.box((0, .44, z), (1.9, .035, .10), 'g_wood') for z in (-.13, -.01, .11)]; [p.box((0, y, -.19 - (y - .6) * .2), (1.9, .10, .03), 'g_wood') for y in (.62, .78)]; p.sol = [(-.95, .95, 0, .45, -.2, .2)]
@maker
def hoop(p): p.tube([(-.38, 0, 0), (-.38, .70, 0), (-.30, .80, 0), (.30, .80, 0), (.38, .70, 0), (.38, 0, 0)], .024, 'g_galva', 7); p.sol = [(-.4, .4, 0, .8, -.05, .05)]
def bikewheel(p, c, r=.34, col=(.02, .02, .02)):
    with p.at(T(*c) @ R('x', 90)):
        an = np.linspace(0, 6.283, 22, endpoint=False); p.ring(np.stack([np.stack([np.cos(an) * q, np.full(22, y), np.sin(an) * q], -1) for q, y in ((r - .035, 0), (r - .012, .017), (r, 0), (r - .012, -.017), (r - .035, 0))]), 'g_rubber', caps=(False, False)); p.cyl((0, -.04, 0), (0, .04, 0), .018, 'g_galva', seg=6)
        for i in range(14): a = i * 6.283 / 14; b = a + (.5 if i % 2 else -.5); p.tube([(.016 * math.cos(b), .02 * (1 if i % 4 < 2 else -1), .016 * math.sin(b)), ((r - .03) * math.cos(a), 0, (r - .03) * math.sin(a))], .0016, 'g_galva', 3, caps=(False, False))
BIKEC = [(.012, .012, .014), (.02, .05, .10), (.14, .02, .02), (.03, .08, .05), (.42, .42, .40), (.30, .22, .02), (.02, .10, .11), (.10, .05, .12)]
@maker
def bike(p, k='0'):
    k = int(k); c = dict(col=BIKEC[k % 8]); omaf = k % 3 != 1; q = lambda pts, r_=.014, m='g_paint': p.tube(pts, r_, m, 6, **(c if m == 'g_paint' else {})); f, b = A((.56, .34, 0)), A((-.52, .34, 0)); bb = A((-.06, .29, 0)); st, ht, hb = A((-.24, .84, 0)), A((.36, .90, 0)), A((.42, .66, 0))
    bikewheel(p, f); bikewheel(p, b); q([ht, hb], .02)
    if omaf: q([hb, (.18, .42, 0), bb], .017); q([ht + A((.01, -.10, 0)), (.14, .60, 0), bb + A((-.03, .14, 0))], .014)
    else: q([hb, bb], .017); q([ht, st + A((.03, -.06, 0))], .014)
    q([bb, st], .015); [(q([bb + A((0, 0, s * .03)), b + A((0, 0, s * .06))], .009), q([st + A((.02, -.06, s * .02)), b + A((0, 0, s * .06))], .008), q([hb + A((0, 0, s * .03)), (.50, .52, s * .05), f + A((0, 0, s * .05))], .010)) for s in (-1, 1)]
    q([st, (-.265, .96, 0)], .012, 'g_galva'); p.ring([[(x, 1.0 + .03 * math.sin(a) * v, w * math.cos(a)) for a in np.linspace(0, 6.283, 8, endpoint=False)] for x, w, v in ((-.42, .06, .5), (-.36, .10, 1), (-.26, .07, .9), (-.14, .025, .6), (-.11, .01, .3))], 'g_rubber' if k % 2 else 'seat_brown' if False else 'g_rubber'); q([ht, (.34, 1.04, 0)], .012, 'g_galva'); q([(.10 if omaf else .26, 1.06, -.29), (.30, 1.07, -.20), (.36, 1.05, 0), (.30, 1.07, .20), (.10 if omaf else .26, 1.06, .29)], .011, 'g_galva')
    for w, lo, hi in ((f, 20, 175), (b, 0, 160)): an = np.radians(np.linspace(lo, hi, 9)); p.ring([[(w[0] + math.cos(t) * .365, w[1] + math.sin(t) * .365, z) for z in (-.028, 0, .028)] for t in an], 'g_paint', close=False, both=True, **c)
    p.lathe([(.075, -.006), (.09, -.006), (.09, .006), (.075, .006)], 'g_galva', 14, T(*bb) @ T(0, 0, .05) @ R('x', 90)); [p.tube([bb + A((0, 0, s * .05)), bb + A((s * .12, s * -.12, s * .08))], .008, 'g_galva', 4) for s in (-1, 1)]; [p.box(bb + A((s * .12, s * -.12, s * .13)), (.09, .02, .09), 'g_rubber') for s in (-1, 1)]; omaf and p.box((-.29, .33, .055), (.46, .13, .02), 'g_paint', **c)
    [p.tube([(-.80, .70, s * .06), (-.40, .72, s * .06)], .006, 'g_galva', 4) for s in (-1, 1)]; [p.box((x, .71, 0), (.012, .012, .12), 'g_galva') for x in (-.75, -.62, -.48)]; [p.tube([(-.68, .70, s * .06), b + A((0, 0, s * .07))], .005, 'g_galva', 4) for s in (-1, 1)]; p.box((.45, .80, .05), (.05, .06, .05), 'g_galva'); p.box((-.84, .66, 0), (.03, .05, .06), 'lens_red'); p.tube([(-.02, .31, -.10), (-.12, .0, -.24)], .007, 'g_galva', 4)
    if k in (0, 5): p.box((.62, .92, 0), (.36, .02, .46), 'g_wood'); [p.box((.62 + a * .18, 1.0, 0), (.015, .18, .46), 'g_paint', col=(.12, .02, .02) if k else (.02, .06, .12)) for a in (-1, 1)]; [p.box((.62, 1.0, a * .23), (.36, .18, .015), 'g_paint', col=(.12, .02, .02) if k else (.02, .06, .12)) for a in (-1, 1)]
    if k in (2, 6): [p.box((-.62, .52, s * .13), (.34, .32, .11), 'g_cloth', r=.03, col=(.10, .10, .12) if k == 2 else (.35, .10, .08)) for s in (-1, 1)]
def bikes(x0, x1, z, n, ry=90, seed=1, rack=True, y=0, lean=(4, 13)):
    """a row of bicycles along x, front wheels to one side, no two alike, one or two fallen over"""
    r = rr(seed)
    for i in range(n):
        x = x0 + (x1 - x0) * (i + .5) / n + r.uniform(-.07, .07); fell = r.random() < .04; put('bike.%d' % r.randrange(8), x, y + (.08 if fell else 0), z + r.uniform(-.12, .12), ry + (180 if r.random() < .3 else 0) + r.uniform(-9, 9), rx=0, s=r.uniform(.97, 1.03), M=None, solid=False, shadow=True, rz=0) if not fell else put('bike.%d' % r.randrange(8), x, y + .06, z, ry + r.uniform(-20, 20), rx=82, solid=False)
        if not fell: G.nodes[-1]['r'] = _tilt(G.nodes[-1]['r'], r.choice((-1, 1)) * r.uniform(*lean))
    if rack: [put('hoop', x, y, z, 90) for x in np.arange(x0 + .5, x1, 1.05)]
    a, b = sorted((x0, x1)); solid(a, b, y, y + 1, z - .75, z + .75)
def _tilt(q, deg):
    """leans a bicycle about its own length"""
    from mathutils import Quaternion
    a = Quaternion((q[3], q[0], q[1], q[2])) @ Quaternion((1, 0, 0), math.radians(deg)); return [round(v, 6) for v in (a.x, a.y, a.z, a.w)]
# ------------------------------------------------------------------ cars: rue Boyer's shapes on lighter wheels, painted by swapping the material
CARS = {}
def lowwheel(p, M, *a, **k):
    with p.at(M @ R('x', 90)):
        p.lathe([(.29, -.11), (.42, -.147), (.49, -.12), (.50, -.10), (.50, .10), (.49, .12), (.42, .147), (.29, .12)], 'tyre', 22); p.lathe([(.295, .12), (.275, .125), (.265, .07), (.10, .075), (.09, .12), (.001, .125)], 'rim', 22)
        for i in range(5): a_ = i * 6.283 / 5; p.box((.18 * math.cos(a_), .095, .18 * math.sin(a_)), (.20, .035, .07), 'rim', rot=R('y', -math.degrees(a_)))
@maker
def car(p, kind='hatch'):
    src = open(HERE + 'street.py').read(); src = src[src.index('def car('):src.index('def furniture')]; src = src.replace("sheet(p, 'fp%d' % plate", "(lambda *a: 0)(p, 0"); ns = dict(globals()); sol = []; old = p.done; p.done = lambda **k: None; ns.update(P_=lambda n: p, wheel=lowwheel, solid=lambda *a: sol.append(a)); exec(src, ns); ns['car']('x', 0, 0, (1, 1, 1), kind); p.done = old
    for V in p.V: V[:, 1] += .12
    L, w, h = (4.0, .87, 1.4) if kind == 'hatch' else (4.9, .97, 2.0) if kind == 'van' else (4.45, .90, 1.4); p.sol = [(-L / 2, L / 2, 0, h, -w, w)]
@maker
def plate(p, n='pl_fr0'): p.box((0, 0, 0), (.53, .12, .012), 'black_ex'); sign(p, n, T(0, 0, .007), 1, lift=.001)
def car_at(kind, x, z, colour, pl, ry=0, y=-.12):
    put('car.' + kind, x, y, z, ry, swap={'carpaint': 'g_car_' + colour}); L = dict(hatch=4.0, van=4.9, sedan=4.45)[kind]; M = T(x, y, z) @ R('y', ry); put('plate.' + pl, -L / 2 - .034, .54, 0, -90, M=M, shadow=False); put('plate.' + pl, L / 2 + .034, .64, 0, 90, M=M, shadow=False)
@maker
def boxvan(p, c='white'):      # a hired van with a box on its back
    col = {'white': (.58, .58, .57), 'red': (.25, .03, .025), 'yellow': (.55, .38, .04)}[c]; p.box((1.0, 1.75, 0), (3.7, 2.2, 2.1), 'g_paint', r=.03, col=col); p.box((1.0, .60, 0), (3.8, .16, 1.9), 'black_ex'); q = [(-2.65, .35), (-2.75, .7), (-2.68, 1.05), (-2.05, 1.18), (-1.45, 2.0), (-.90, 2.06), (-.88, .35)]; p.prism(q, -.98, .98, 'g_paint', col=col); p.quad((-2.035, 1.22, -.86), (-2.035, 1.22, .86), (-1.50, 1.95, .80), (-1.50, 1.95, -.80), 'glass_dark', both=True); [p.quad((-1.90, 1.2, s * .985), (-1.0, 1.2, s * .985), (-1.0, 1.9, s * .985), (-1.42, 1.9, s * .985), 'glass_dark', both=True) for s in (-1, 1)]; [p.box((-2.72, .78, s * .72), (.10, .18, .32), 'lens', r=.03) for s in (-1, 1)]; [p.box((2.86, .7, s * .85), (.05, .3, .12), 'lens_red') for s in (-1, 1)]; [lowwheel(p, T(x, .34, s * .84) @ (np.eye(4) if s > 0 else R('y', 180)) @ S(.68, .68, .70)) for x in (-1.85, 1.75) for s in (-1, 1)]; p.box((-2.76, .48, 0), (.10, .22, 1.9), 'black_ex', r=.03); p.sol = [(-2.8, 2.9, 0, 2.8, -1.05, 1.05)]
# ------------------------------------------------------------------ yard
@maker
def pallet(p): [p.box((0, .13, z), (1.2, .022, .11), 'g_wood') for z in (-.34, -.17, 0, .17, .34)]; [p.box((x, .07, 0), (.10, .10, .8), 'g_wood') for x in (-.53, 0, .53)]
@maker
def crates(p, n='4', c='y'):
    r = rr(int(n)); q = dict(y=(.50, .32, .03), r=(.28, .03, .02), b=(.12, .07, .04), g=(.03, .10, .05))[c]
    for i in range(int(n)): a = r.uniform(-4, 4); M = T(r.uniform(-.01, .01), .30 * i, 0) @ R('y', a); [p.box(*b, 'g_paint', rot=None, col=q) for b in []]; \
        [p.add(*_boxat(M, c_, d_), 'g_paint', None, 'box', col=q) for c_, d_ in (((0, .02, 0), (.40, .03, .30)), ((0, .20, .145), (.40, .10, .012)), ((0, .06, .145), (.40, .08, .012)), ((0, .20, -.145), (.40, .10, .012)), ((0, .06, -.145), (.40, .08, .012)), ((.194, .15, 0), (.012, .28, .30)), ((-.194, .15, 0), (.012, .28, .30)))]
    p.sol = [(-.21, .21, 0, .3 * int(n), -.16, .16)]
def _boxat(M, c, d): h = A(d, float) / 2; q = A([(-1, -1, -1), (1, -1, -1), (1, 1, -1), (-1, 1, -1), (-1, -1, 1), (1, -1, 1), (1, 1, 1), (-1, 1, 1)]) * h + A(c); q = q @ M[:3, :3].T + M[:3, 3]; F = A([(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (3, 7, 6, 2), (0, 4, 7, 3), (1, 2, 6, 5)]); return q[F].reshape(-1, 3), np.arange(24).reshape(6, 4)
@maker
def ashpost(p): p.cyl((0, 0, 0), (0, .95, 0), .05, 'g_galva', seg=10); p.cyl((0, .6, 0), (0, .95, 0), .085, 'g_galva', seg=12); p.lathe([(.085, .95), (.09, .97), (.02, 1.0), (.001, 1.0)], 'g_galva', 12); p.lathe([(.16, 0), (.16, .02), (.05, .03)], 'g_galva', 12); p.sol = [(-.1, .1, 0, 1, -.1, .1)]
@maker
def ashbucket(p): p.lathe([(.12, 0), (.15, .28), (.155, .28), (.15, .27), (.13, .20), (.001, .20)], 'g_paint', 14, both=False, **G_(.25, .25, .24)); rn = rr(3); [p.cyl(*(lambda x, z, a: ((x, .205 + .01 * i % .04, z), (x + .05 * math.cos(a), .225, z + .05 * math.sin(a))))(rn.uniform(-.08, .06), rn.uniform(-.08, .08), rn.uniform(0, 6)), .0045, 'joinery', seg=5) for i in range(26)]
@maker
def cable(p, L='6'):         # a cable ramp across the way in
    L = float(L); n = int(L / .9); [(p.prism([(-.25, 0), (-.12, .05), (.12, .05), (.25, 0)], .9 * i - L / 2, .9 * i + .88 - L / 2, 'g_rubber', 'xy'), p.box((0, .052, .9 * i + .44 - L / 2), (.13, .008, .86), 'g_paint', col=(.6, .42, .03))) for i in range(n)]
@maker
def dish(p): p.lathe([(.001, .0), (.15, .02), (.30, .08), (.38, .14)], 'g_paint', 14, R('x', 60), both=True, **G_(.5, .5, .48)); p.tube([(0, 0, 0), (0, -.1, -.2), (0, -.1, -.34)], .018, 'g_galva', 5)
@maker
def aircon(p): p.box((0, .35, 0), (.85, .6, .32), 'g_paint', r=.015, **G_(.55, .55, .52)); p.lathe([(.23, 0), (.23, .012), (.02, .012)], 'black_ex', 18, T(-.12, .35, .16) @ R('x', 90)); [p.box((x, .02, 0), (.04, .04, .4), 'g_galva') for x in (-.3, .3)]
@maker
def fence(p, L='2.5', h='2'):         # stiff double-wire panels, the German way
    L, h = float(L), float(h); [p.box((-L / 2 + L * (i + .5) / 50, h / 2 + .05, 0), (.006, h, .006), 'g_paint', **G_(.05, .06, .055)) for i in range(50)]; [p.box((0, y, z), (L, .008, .008), 'g_paint', **G_(.05, .06, .055)) for y in np.arange(.1, h + .05, .2) for z in (-.007, .007)]; p.box((-L / 2, h / 2 + .05, -.03), (.06, h + .1, .04), 'g_paint', **G_(.05, .06, .055)); p.sol = [(-L / 2, L / 2, 0, h, -.05, .05)]
def fence_line(a, b, h=2, L=2.5, skip=()):
    a, b = A(a, float), A(b, float); e = b - a; D = np.hypot(*e); n = max(1, round(D / L)); w = D / n; ry = -math.degrees(math.atan2(e[1], e[0]))
    for i in range(n):
        if i in skip: continue
        c = a + e * (i + .5) / n; put('fence.%s.%s' % tuple(('%g' % q).replace('.', '_') for q in (L, h)), c[0], 0, c[1], ry, (w / L, 1, 1), shadow=False)
@maker
def gateleaf(p, w='2.2', h='2.1', c='g'):       # hinge at x = 0, leaf along +x
    w, h = float(w), float(h); q = dict(col=dict(g=(.03, .08, .05), k=(.02, .02, .022), r=(.14, .025, .02), b=(.03, .06, .12))[c]); [p.box((x, h / 2 + .08, 0), (.06, h, .05), 'g_paint', **q) for x in (.03, w - .03)]; [p.box((w / 2, y, 0), (w, .06, .05), 'g_paint', **q) for y in (.12, h * .45, h + .06)]; p.box((w / 2, h * .25 + .06, 0), (w - .06, h * .42, .006), 'g_paint', **q); [p.box((.10 + (w - .2) * i / int(w / .13), h * .73, 0), (.018, h * .58, .018), 'g_paint', **q) for i in range(int(w / .13) + 1)]; p.box((w - .1, h * .47, .04), (.12, .16, .05), 'black_ex'); p.sol = [(0, w, 0, h, -.04, .04)]
@maker
def picnic(p, L='2.0'): L = float(L); [p.box((0, .76, z), (L, .04, .13), 'g_wood') for z in (-.28, -.14, 0, .14, .28)]; [p.box((0, .45, s * .72 + d), (L, .04, .12), 'g_wood') for s in (-1, 1) for d in (-.065, .065)]; [(p.box((x, .44, 0), (.045, .09, 1.62), 'g_wood'), [p.box((x, .39, s * .42), (.045, .86, .09), 'g_wood', rot=R('x', s * 24)) for s in (-1, 1)]) for x in (-L * .36, L * .36)]; p.sol = [(-L / 2, L / 2, 0, .5, -.75, .75)]
@maker
def beerset(p, up='0'):       # a folding table and two benches, orange-brown, green legs
    q = dict(col=(.95, .75, .5)); leg = dict(col=(.02, .07, .04)); p.box((0, .76, 0), (2.2, .03, .50), 'g_wood', **q); [p.box((0, .47, s * .60), (2.2, .03, .25), 'g_wood', **q) for s in (-1, 1)]; [(p.box((x, .38, 0), (.03, .74, .42), 'g_paint', **leg) if False else [p.box((x, .38, z), (.03, .74, .03), 'g_paint', **leg) for z in (-.2, .2)], p.box((x, .3, 0), (.025, .025, .4), 'g_paint', **leg), [p.box((x, .23, s * .60 + z), (.025, .46, .025), 'g_paint', **leg) for s in (-1, 1) for z in (-.1, .1)]) for x in (-.85, .85)]; p.sol = [(-1.1, 1.1, 0, .5, -.72, .72)]
@maker
def wire(p): p.box((0, 0, 0), (1, .02, .02), 'black_ex')
def wires(p, a, b, sag=.4, r=.012, n=10, m='black_ex'): a, b = A(a, float), A(b, float); p.tube([a + (b - a) * t + A((0, -4 * sag * t * (1 - t), 0)) for t in np.linspace(0, 1, n)], r, m, 4)
@maker
def manhole(p): p.lathe([(.36, 0), (.36, .006), (.33, .008), (.001, .008)], 'iron', 26); [p.box((dx, .010, dz), (.05, .004, .05), 'g_plate') for dx in np.arange(-.24, .25, .12) for dz in np.arange(-.24, .25, .12) if dx * dx + dz * dz < .08]
@maker
def drain(p): p.box((0, .002, 0), (.52, .02, .34), 'iron'); [p.box((x, .014, 0), (.03, .008, .28), 'black_ex') for x in np.arange(-.2, .21, .066)]
@maker
def cabinet(p, c='g'): q = dict(col=dict(g=(.10, .13, .11), w=(.38, .38, .36), k=(.06, .062, .065))[c]); p.box((0, .62, 0), (1.05, 1.18, .36), 'g_paint', r=.012, **q); p.box((0, 1.24, 0), (1.12, .06, .43), 'g_paint', **q); p.box((0, .62, .184), (.012, 1.1, .01), 'black_ex'); p.box((.1, .7, .19), (.03, .14, .02), 'g_galva'); sign(p, 'g_t3', T(-.05, .7, .186), .8); p.sol = [(-.55, .55, 0, 1.25, -.2, .2)]
@maker
def stool(p): p.lathe([(.16, .46), (.17, .47), (.17, .49), (.001, .495)], 'g_wood', 14); [p.cyl((.13 * math.cos(a), .46, .13 * math.sin(a)), (.20 * math.cos(a), 0, .20 * math.sin(a)), .011, 'ironwork', seg=5) for a in (0.4, 2.5, 4.6)]
@maker
def cafetable(p): p.lathe([(.31, .72), (.32, .735), (.31, .75), (.001, .75)], 'g_galva', 20); p.cyl((0, .03, 0), (0, .72, 0), .025, 'ironwork', seg=8); p.lathe([(.22, 0), (.20, .03), (.03, .05)], 'ironwork', 16); p.sol = [(-.25, .25, 0, .75, -.25, .25)]
@maker
def parasol(p, c='r'): q = dict(r=(.30, .03, .025), g=(.03, .10, .06), w=(.6, .58, .5), y=(.6, .42, .05), b=(.04, .08, .2))[c]; p.cyl((0, 0, 0), (0, 2.6, 0), .025, 'g_wood', seg=8); p.lathe([(.02, 2.75), (.055, 2.6), (.10, 1.9), (.13, 1.35), (.05, 1.28)], 'g_cloth', 9, both=False, col=q); p.box((0, .05, 0), (.5, .10, .5), 'g_conc'); p.sol = [(-.25, .25, 0, 1.2, -.25, .25)]
@maker
def barrel(p, c='b'): q = dict(b=(.03, .06, .16), k=(.02, .02, .022), r=(.22, .03, .02), n=(.14, .07, .035))[c]; p.lathe([(.28, 0), (.29, .02), (.285, .28), (.297, .30), (.285, .32), (.285, .57), (.297, .59), (.285, .61), (.29, .86), (.28, .88), (.27, .86), (.001, .86)], 'g_paint', 20, col=q); p.sol = [(-.28, .28, 0, .88, -.28, .28)]
# ------------------------------------------------------------------ stops, shelters, small street things of the other countries
@maker
def shelter(p, t='m_bus', c='k'):
    """a bus shelter 4 m wide, open to -z"""
    q = dict(col=dict(k=(.04, .045, .05), g=(.03, .09, .06), b=(.03, .07, .16))[c]); [p.box((x, 1.25, z), (.07, 2.5, .07), 'g_paint', **q) for x in (-1.95, 0, 1.95) for z in ((.6,) if x == 0 else (.6, -.6))]; p.box((0, 2.52, 0), (4.3, .10, 1.7), 'g_paint', **q); p.quad((-1.92, .25, .6), (1.92, .25, .6), (1.92, 2.35, .6), (-1.92, 2.35, .6), 'glass_clear', both=True); [p.quad((x, .25, -.55), (x, .25, .55), (x, 2.35, .55), (x, 2.35, -.55), 'glass_clear', both=True) for x in (-1.95,)]; p.box((1.95, 1.3, 0), (.14, 2.0, 1.2), 'g_paint', **q); [sign(p, n, T(1.95 + s * .075, 1.3, 0) @ R('y', s * 90), 1.7, True) for s, n in ((-1, 'q_moth'), (1, 'q_tin'))]; p.box((-.4, .46, .38), (2.4, .05, .34), 'g_wood'); [p.box((x, .23, .4), (.05, .46, .25), 'g_paint', **q) for x in (-1.4, .6)]; sign(p, t, T(-1.1, 1.55, .585) @ R('y', 180), .9); p.sol = [(-2, 2, 0, 2.5, .55, .65), (1.88, 2.02, 0, 2.5, -.6, .6), (-2, -1.9, 0, 2.5, -.6, .6), (-1.6, .8, 0, .46, .2, .55)]
@maker
def stopsign(p, s='t_H', t='m_tram'): p.cyl((0, 0, 0), (0, 2.9, 0), .035, 'g_paint', seg=8, col=(.05, .06, .06)); [sign(p, s, T(0, 2.6, k * .04) @ R('y', 0 if k > 0 else 180), 1) for k in (-1, 1)]; p.box((0, 1.5, 0), (.52, .70, .05), 'g_paint', col=(.05, .06, .06)); [sign(p, t, T(0, 1.5, k * .027) @ R('y', 0 if k > 0 else 180), .95) for k in (-1, 1)]; p.sol = [(-.08, .08, 0, 2.5, -.08, .08)]
@maker
def boule(p, c='g'):      # a big round recycling bin
    p.lathe([(.55, .1), (.75, .35), (.82, .8), (.74, 1.25), (.45, 1.6), (.12, 1.72), (.001, 1.73)], 'g_paint', 18, col=BINC[c]); p.box((0, .06, 0), (.8, .12, .8), 'g_paint', col=(.05, .05, .05)); [p.cyl((math.sin(a) * .6, 1.38, math.cos(a) * .6), (math.sin(a) * .74, 1.38, math.cos(a) * .74), .10, 'black_ex', seg=12) for a in (0, 2.1, 4.2)]; p.sol = [(-.8, .8, 0, 1.7, -.8, .8)]
@maker
def sorted_(p, t='b_glas', c='g'): p.box((0, .75, 0), (1.05, 1.4, .95), 'g_paint', r=.03, col=(.16, .17, .175)); p.box((0, 1.5, 0), (1.09, .12, .99), 'g_paint', r=.03, col=BINC[c]); p.cyl((0, 1.12, -.46), (0, 1.12, -.49), .11, 'black_ex', seg=16); q = props.pr(t); sign(p, t, T(0, .72, -.478) @ R('y', 180), .85 / q[4]); p.sol = [(-.53, .53, 0, 1.6, -.48, .48)]
@maker
def phonebox(p): p.box((0, 1.15, 0), (.9, 2.3, .9), 'g_paint', col=(.45, .06, .22)); p.box((0, 1.3, -.452), (.7, 1.7, .01), 'glass_dark')
@maker
def swingseat(p): p.box((0, .5, 0), (.5, .03, .2), 'g_rubber')
