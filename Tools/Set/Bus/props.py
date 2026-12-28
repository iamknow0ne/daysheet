"""Small things people leave lying about. Each function adds one to a part at the frame M (origin where it stands, y up), in metres."""
import json
from kit import *
PR = json.load(open(HERE + 'prints.json')) if os.path.exists(HERE + 'prints.json') else {}
def pr(n): return PR.get(n, [0, 0, .01, .01, .1, .1])
def sheet(p, n, M, k=1, m='print', curl=0, lift=.0012, col=(1, 1, 1)):
    """a print lying in the xy plane of M, facing its +z"""
    r = pr(n)
    with p.at(M): p.print_((0, 0, 0), (r[4] * k / 2, 0, 0), (0, r[5] * k / 2, 0), r[:4], m, lift, col, curl, 6 if curl else 1)
def wrap(p, n, r, y0, y1, M, a0=0, seg=24, m='print_gloss'):
    """a label round a bottle or a can"""
    q = pr(n); an = np.linspace(0, 2 * math.pi, seg + 1); V = np.concatenate([np.stack([np.cos(an) * r, np.full(seg + 1, y), np.sin(an) * r], -1) for y in (y0, y1)]); N = np.stack([np.cos(an), 0 * an, np.sin(an)], -1); g = np.linalg.det((p.m @ M)[:3, :3]) > 0; u = q[0] + (q[2] - q[0]) * (an / 2 / math.pi if g else 1 - an / 2 / math.pi); uv = np.concatenate([np.stack([u, np.full(seg + 1, v)], -1) for v in (q[1], q[3])]); i = np.arange(seg)
    with p.at(M @ R('y', a0)): p.add(V, np.stack([i, i + 1, i + seg + 2, i + seg + 1], -1), m, np.tile(N, (2, 1)), uv)
def bottle(p, M, label='lb_water', h=.215, r=.032, c=(.62, .72, .76), full=.6, cap=(.1, .25, .6)):
    with p.at(M):
        p.lathe([(.001, .004), (r * .8, 0), (r, .010), (r, h * .30), (r * .955, h * .32), (r * .955, h * .56), (r, h * .58), (r, h * .68), (r * .72, h * .82), (.0125, h * .91), (.0125, h * .94)], 'bottle', 18, col=c); p.cyl((0, h * .935, 0), (0, h, 0), .0145, 'colour', seg=16, bev=.002, col=cap)
        full and p.lathe([(.001, .006), (r * .78, .004), (r * .94, .012), (r * .94, h * full), (.001, h * full)], 'water', 16)
    wrap(p, label, r * .965, h * .33, h * .55, M, rnd.random() * 360)
def can(p, M, label='lb_beer', h=.168, r=.033, crush=0):
    with p.at(M):
        pr_ = [(.001, .006), (r * .72, .004), (r * .80, 0), (r, .012), (r, h - .016), (r * .80, h - .004), (r * .82, h), (r * .76, h - .001), (r * .74, h - .006), (.001, h - .006)]; p.lathe(pr_, 'can', 18)
        if not crush: p.box((0, h - .004, .008), (.012, .002, .022), 'can', r=.001)
    wrap(p, label, r * 1.004, .013, h - .017, M, rnd.random() * 360, m='print_can')
def mug(p, M, c=(.55, .55, .52), h=.092, r=.040, drink=(.028, .014, .007)):
    with p.at(M):
        p.lathe([(.001, .0), (r * .85, 0), (r, .008), (r, h), (r - .004, h), (r - .005, .010), (.001, .008)], 'gloss', 24, col=c); p.tube([(r - .002, h * .78, 0), (r + .026, h * .74, 0), (r + .030, h * .45, 0), (r - .002, h * .24, 0)], .0052, 'gloss', 8, 5, col=c)
        if drink: p.lathe([(r - .005, h * .62), (.001, h * .62)], 'gloss', 20, col=drink)
def cup(p, M, h=.095, r=.040, c=(.60, .58, .54)):
    with p.at(M): p.lathe([(.001, .004), (r * .70, .004), (r * .72, 0), (r, h), (r * 1.04, h), (r * .98, h - .003), (r * .72, .008), (.001, .008)], 'matte', 20, col=c); p.lathe([(r * .9, h * .7), (.001, h * .7)], 'gloss', 16, col=(.03, .015, .008))
def bag(p, M, label='lb_crisps', w=.19, h=.27, t=.055, col=(1, 1, 1), open_=False):
    """a bag of crisps lying on its back"""
    q = pr(label); n = 14; U, W = np.meshgrid(np.linspace(0, 1, n + 1), np.linspace(0, 1, n + 1), indexing='ij'); f = (np.clip(1 - (2 * U - 1) ** 4, 0, 1) * np.clip(1 - (2 * W - 1) ** 6, 0, 1)) ** .6; wr = (noise(np.stack([U * 7, W * 9], -1), rnd.randint(0, 99)) - .5) * .014; sz = 1 - .10 * f
    for sg in (1, -1):
        V = np.stack([(U - .5) * w * sz, t / 2 + sg * (t / 2 * f + wr * f) + .003 * sg, (W - .5) * h * (1 - .04 * f)], -1).reshape(-1, 3); X = U if np.linalg.det((p.m @ M)[:3, :3]) < 0 else 1 - U; u = q[0] + (q[2] - q[0]) * (.02 + .46 * X if sg > 0 else .98 - .46 * X); uv = np.stack([u, q[3] + (q[1] - q[3]) * W], -1).reshape(-1, 2); i = (np.arange(n)[:, None] * (n + 1) + np.arange(n)[None]).ravel(); F = np.stack([i, i + 1, i + n + 2, i + n + 1], -1)
        with p.at(M): p.add(V, F, 'print_gloss', smooth_normals(V, F, np.tile((0, sg, 0), (len(V), 1))), uv, col=col)
def phone(p, M, on=False, c=(.02, .02, .025)):
    """lying face up, long side along z"""
    with p.at(M): p.box((0, .0042, 0), (.074, .0084, .152), 'gloss', r=.004, seg=2, col=c); p.box((0, .0085, 0), (.068, .0006, .146), 'screen', r=.0002)
def cable(p, pts, r=.0018, c=(.55, .55, .53), k=8): p.tube(pts, r, 'colour', 6, k, col=c)
def charger(p, M, c=(.62, .62, .60)):
    with p.at(M): p.box((0, 0, .016), (.036, .036, .034), 'gloss', r=.006, col=c)
def socket(p, M, n=2):
    """plate in the xy plane of M, facing +z"""
    with p.at(M):
        w = .072 * n + .01; p.box((0, 0, .004), (w, .082, .008), 'white', r=.004, seg=2)
        for i in range(n): x = (i - (n - 1) / 2) * .072; p.lathe([(.024, .0085), (.022, .009), (.020, .0), (.001, .0)], 'white', 20, T(x, 0, 0) @ R('x', 90)); [p.cyl((x + s * .0095, 0, .0005), (x + s * .0095, 0, .0012), .0026, 'black', seg=8) for s in (-1, 1)]
def usb(p, M):
    with p.at(M): p.box((0, 0, .004), (.045, .045, .008), 'black', r=.004); [p.box((x, 0, .0084), (.006, .014, .001), 'white', r=.0004) for x in (-.009, .009)]; p.cyl((0, .016, .008), (0, .016, .0088), .0012, 'led_blue', seg=6)
def lamp(p, M, lit='led_warm'):
    """a reading light on a wall: base at M facing +z, head turned down and out"""
    with p.at(M): p.cyl((0, 0, 0), (0, 0, .010), .022, 'black', seg=20, bev=.003); p.tube([(0, 0, .008), (0, .012, .030), (0, .010, .058), (.004, -.006, .080)], .0042, 'black', 8, 6); q = frame_y((.004, -.004, .078), (.10, -.8, .58)); p.lathe([(.010, -.004), (.0165, .006), (.0165, .040), (.0145, .040), (.0125, .034)], 'black', 18, q)
    with p.at(M): p.lathe([(.013, .0345), (.001, .0345)], lit, 16, frame_y((.004, -.004, .078), (.10, -.8, .58)))
def laminate(p, M, n='lam_aaa', L=.44, cord=(.02, .02, .022)):
    """hangs from M down -y"""
    r = pr(n); w = r[4]; h = r[5]; a = rnd.uniform(-10, 10)
    with p.at(M): p.tube([(0, .004, 0), (-.022, -L * .3, .004), (-.018, -L * .75, .004), (0, -L, .003)], .0035, 'colour', 5, 5, col=cord); p.tube([(0, .004, .003), (.024, -L * .35, .006), (.016, -L * .8, .006), (0, -L, .004)], .0035, 'colour', 5, 5, col=cord); p.box((0, -L - .008, .004), (.012, .022, .004), 'chrome', r=.0015)
    sheet(p, n, M @ T(0, -L - .018 - h / 2, .004) @ R('y', a), 1, 'print_gloss', 0, .001); sheet(p, n, M @ T(0, -L - .018 - h / 2, .004) @ R('y', a + 180), 1, 'print_gloss', 0, .001)
def book(p, M, w=.108, h=.178, t=.022, c=(.10, .16, .22), open_=False):
    with p.at(M): p.box((0, t / 2, 0), (w - .004, t - .004, h - .006), 'paper', r=.001); [p.box((0, y, 0), (w, .0018, h), 'colour', r=.0008, col=c) for y in (.001, t - .001)]; p.box((-w / 2, t / 2, 0), (.0025, t, h), 'colour', r=.001, col=c)
def headphones(p, M, c=(.02, .02, .022)):
    """lying flat"""
    with p.at(M): p.tube([(.082 * math.cos(q), .026, .095 * math.sin(q)) for q in np.linspace(-.25, math.pi + .25, 16)], .0085, 'colour', 8, 2, col=c); [p.box((s * .082, .030, -.035), (.032, .058, .082), 'colour', r=.015, seg=3, col=c) for s in (-1, 1)]; [p.box((s * .062, .030, -.035), (.020, .062, .086), 'piping', r=.009, seg=3) for s in (-1, 1)]
def glasses(p, M):
    with p.at(M):
        for s in (-1, 1): p.tube([(s * (.034 + .022 * math.cos(q)), .020 + .018 * math.sin(q), 0) for q in np.linspace(0, 2 * math.pi, 14)], .0013, 'black', 5); p.tube([(s * .058, .024, 0), (s * .064, .024, -.05), (s * .062, .012, -.13)], .0013, 'black', 5, 3)
        p.tube([(-.012, .024, 0), (0, .028, .001), (.012, .024, 0)], .0013, 'black', 5)
def tissue(p, M, c=(.30, .42, .46)):
    with p.at(M): p.box((0, .035, 0), (.22, .07, .115), 'colour', r=.003, col=c); q = cloth('rag'); p.mesh(q, 'matte', T(0, .070, 0) @ S(.35, 1.1, .35), col=(.62, .62, .60))
def pill(p, M, n='lb_throat', d=(.10, .022, .07)):
    r = pr(n)
    with p.at(M): p.box((0, d[1] / 2, 0), d, 'colour', r=.003, col=(.45, .44, .40)); p.print_((0, d[1], 0), (d[0] / 2.06, 0, 0), (0, 0, -d[2] / 2.06), (r[0], r[1], r[0] + (r[2] - r[0]) * .5, r[3]), 'print_gloss', .0006)
def box_carton(p, M, n, w, h, d, front=.5):
    """a carton with its print on the two broad sides (+z and -z)"""
    r = pr(n); m = r[0] + (r[2] - r[0]) * .5
    with p.at(M): p.box((0, h / 2, 0), (w, h, d), 'colour', r=.0015, col=(.5, .5, .46)); p.print_((0, h / 2, d / 2), (w / 2.01, 0, 0), (0, h / 2.01, 0), (r[0], r[1], m, r[3]), 'print_gloss', .0006); p.print_((0, h / 2, -d / 2), (-w / 2.01, 0, 0), (0, h / 2.01, 0), (m, r[1], r[2], r[3]), 'print_gloss', .0006)
def pizza(p, M, open_=False):
    with p.at(M): p.box((0, .018, 0), (.33, .036, .33), 'card', r=.002); r = pr('pizza'); p.print_((0, .036, 0), (.163, 0, 0), (0, 0, -.163), r[:4], 'print', .0007)
def shoe(p, M, c=(.03, .03, .034), sole=(.55, .54, .50), slide=False, side=1):
    """toe towards +z, left foot when side = 1"""
    n = 22; L = .285; C = []; t = np.linspace(0, 1, 15)
    def half(q): return .036 + .014 * math.sin(math.pi * min(1, q * 1.15)) ** 1.2 * (1 if q > .4 else .6) - .010 * math.exp(-((q - .45) / .16) ** 2) - (.030 * max(0, (q - .86) / .14) ** 2)
    def mid(q): return side * .010 * math.sin(math.pi * q) * (1 if q > .4 else -.2)
    with p.at(M):
        S0 = [[(mid(q) + half(q) * (1.03) * math.cos(a), y, (q - .5) * L) for a in (0,)] for q in t for y in (0,)]
        ou = [(mid(q) + half(q), (q - .5) * L) for q in t] + [(mid(q) - half(q), (q - .5) * L) for q in t[::-1]]
        for y0, y1, g in ((0, .010, .985), (.010, .024, 1.0)): p.prism([(x * g, z * (1 + (g - 1) * .3)) for x, z in ou], y0, y1, 'colour', 'xz', col=sole)
        if slide: p.ring([[(mid(q) + (half(q) + .003) * math.cos(a), .022 + .052 * math.sin(a) ** .8, (q - .5) * L) for a in np.linspace(0.02, math.pi - .02, 12)] for q in np.linspace(.52, .86, 6)], 'colour', close=False, col=c, both=True); return
        for i, q in enumerate(t):
            top = np.interp(q, [0, .1, .32, .45, .62, .85, 1], [.088, .096, .088, .092, .070, .050, .030]); h = half(q) * .965; C.append([(mid(q) + h * math.copysign(abs(math.cos(a)) ** .75, math.cos(a)), .022 + (top - .022) * max(0, math.sin(a)) ** .62, (q - .5) * L * .985) for a in np.linspace(0, math.pi, n)])
        C = A(C); k = 6; p.ring(C[k - 1:], 'suede', close=False, col=c)
        # the opening: walls round the heel, dark inside, tongue and laces
        W = C[:k].copy(); hole = W[:, 7:15].copy(); p.ring(W[:, :8], 'suede', close=False, col=c, both=True); p.ring(W[:, 14:], 'suede', close=False, col=c, both=True); p.ring(A([W[0, :], W[0, :] * (1, .2, 1) + (0, .02, 0)]), 'suede', close=False, col=c, both=True); q = hole.copy(); q[..., 1] = .040; p.ring(q, 'black', close=False)
        for z, y in ((.012, .090), (.030, .083), (.048, .074), (.066, .066)): p.tube([(mid(.6) - .020, y - .004, z), (mid(.6), y + .004, z + .003), (mid(.6) + .020, y - .004, z)], .0028, 'colour', 6, 3, col=(.6, .6, .58))
        p.box((mid(.45), .098, -.006), (.050, .052, .010), 'suede', r=.004, rot=R('x', -24), col=c)
def shoes(p, M, gap=.105, a=(4, -7), slide=False, **k): shoe(p, M @ T(-gap / 2, 0, 0) @ R('y', a[0]), side=1, slide=slide, **k); shoe(p, M @ T(gap / 2, 0, rnd.uniform(-.05, .05)) @ R('y', a[1]), side=-1, slide=slide, **k)
def backpack(p, M, c=(.05, .055, .06)):
    """sits on the floor leaning back, front towards +z"""
    with p.at(M @ R('x', -10)):
        p.box((0, .22, 0), (.30, .44, .15), 'nylon', r=.055, seg=4, sub=(4, 5, 3), puff=.014, col=c); p.box((0, .15, .085), (.23, .21, .05), 'nylon', r=.022, seg=3, sub=(3, 3, 1), puff=.010, col=tuple(x * .85 for x in c)); p.tube([(-.05, .43, -.02), (-.03, .475, -.02), (.03, .475, -.02), (.05, .43, -.02)], .009, 'nylon', 8, 4, col=c)
        p.tube([(-.12, .34, .078), (-.13, .40, .06), (0, .435, .055), (.13, .40, .06), (.12, .34, .078)], .0032, 'black', 5, 5); p.tube([(-.10, .245, .108), (.10, .245, .108)], .003, 'black', 5); [p.tube([(s * .08, .42, -.07), (s * .12, .30, -.125), (s * .12, .14, -.115), (s * .13, .03, -.05)], (.018), 'nylon', 6, 4, col=c) for s in (-1, 1)]
def holdall(p, M, c=(.03, .03, .035), L=.56, r=.15):
    """soft bag lying along x"""
    with p.at(M): C = [[(x, r * .93 + r * k * (abs(math.sin(a)) ** .8 * math.copysign(1, math.sin(a))) * .92, r * k * math.copysign(abs(math.cos(a)) ** .8, math.cos(a))) for a in np.linspace(0, 2 * math.pi, 22, endpoint=False)] for x, k in ((-L / 2, .80), (-L / 2 + .02, .95), (-L / 4, 1.0), (0, .96), (L / 4, 1.02), (L / 2 - .02, .95), (L / 2, .80))]; p.ring(C, 'nylon', col=c); p.tube([(-L * .42, r * 1.86, 0), (L * .42, r * 1.86, 0)], .004, 'black', 6); [p.tube([(-.10, r * 1.3, s * r * .95), (-.09, r * 1.95, s * r * .5), (0, r * 2.25, s * r * .25), (.09, r * 1.95, s * r * .5), (.10, r * 1.3, s * r * .95)], .010, 'nylon', 6, 4, col=(.06, .06, .065)) for s in (-1, 1)]
def suitcase(p, M, c=(.10, .03, .03), d=(.38, .56, .23)):
    with p.at(M): p.box((0, d[1] / 2 + .03, 0), d, 'gloss', r=.045, seg=4, col=c); [p.box((x, d[1] / 2 + .03, d[2] / 2 - .002), (.012, d[1] * .8, .012), 'gloss', r=.005, col=tuple(q * .8 for q in c)) for x in np.linspace(-.13, .13, 5)]; [p.cyl((x, .03, z), (x + .02, .03, z), .026, 'black', seg=14) for x in (-.14, .12) for z in (-.08, .08)]; p.tube([(-.06, d[1] + .028, 0), (-.05, d[1] + .055, 0), (.05, d[1] + .055, 0), (.06, d[1] + .028, 0)], .008, 'black', 8, 3)
def laptop(p, M, open_=100, c=(.05, .05, .055)):
    with p.at(M):
        p.box((0, .008, 0), (.33, .016, .23), 'alu', r=.006, seg=2); p.box((0, .0163, -.025), (.27, .001, .10), 'black', r=.0004); p.box((0, .0163, .07), (.10, .0008, .065), 'grey', r=.0003)
        with p.at(T(0, .016, -.112) @ R('x', 90 - open_)): p.box((0, .112, 0), (.33, .224, .006), 'alu', r=.003); p.box((0, .114, .0034), (.316, .206, .0006), 'screen', r=.0002); sheet(p, 'st_wetcement', T(.07, .13, -.0034) @ R('y', 180)); sheet(p, 'st_null', T(-.04, .05, -.0034) @ R('y', 180) @ R('z', 8)); sheet(p, 'st_sixrooms', T(-.09, .15, -.0034) @ R('y', 180) @ R('z', -6))
def pad(p, M, c=(.03, .03, .034)):
    """game controller, lying"""
    with p.at(M): p.box((0, .022, 0), (.11, .032, .060), 'colour', r=.014, seg=3, col=c); [p.ring([[(s * (.052 + .020 * q) + r * math.cos(a), .020 - .004 * q + r * .8 * math.sin(a), .012 + .062 * q) for a in np.linspace(0, 2 * math.pi, 12, endpoint=False)] for q, r in ((-.5, .010), (0, .021), (.4, .021), (.8, .017), (1, .008))], 'colour', col=c) for s in (-1, 1)]; [p.cyl((x, .036, z), (x, .046, z), .0085, 'rubber', seg=14, bev=.002) for x, z in ((-.022, .020), (.022, .020))]; [p.cyl((.043 + .010 * math.cos(q), .036, -.004 + .010 * math.sin(q)), (.043 + .010 * math.cos(q), .040, -.004 + .010 * math.sin(q)), .004, 'colour', seg=10, col=k) for q, k in zip((0, 1.57, 3.14, 4.71), ((.5, .05, .05), (.05, .2, .5), (.05, .4, .1), (.5, .4, .05)))]
def remote(p, M):
    with p.at(M): p.box((0, .009, 0), (.045, .018, .17), 'colour', r=.006, seg=2, col=(.02, .02, .022)); [p.box((x, .0185, z), (.007, .002, .005), 'rubber', r=.0008) for x in (-.012, 0, .012) for z in np.linspace(-.06, .04, 8)]
def roll(p, M, r=.055, c=(.02, .02, .022), h=.05):
    """roll of tape, standing on its side"""
    with p.at(M): p.lathe([(r * .72, 0), (r, 0), (r, h), (r * .72, h), (r * .72, 0)], 'colour', 26, hard=True, col=c)
def hook(p, M, c='chrome'):
    """on a wall in the xy plane of M, facing +z"""
    with p.at(M): p.box((0, 0, .003), (.022, .05, .006), c, r=.003); p.tube([(0, -.008, .004), (0, -.018, .025), (0, -.006, .042), (0, .010, .044)], .0045, c, 8, 5); p.tube([(0, .014, .004), (0, .022, .022), (0, .030, .030)], .0045, c, 8, 3)
def extinguisher(p, M):
    with p.at(M): p.lathe([(.001, .0), (.045, 0), (.055, .012), (.055, .30), (.040, .345), (.018, .36), (.018, .375)], 'gloss', 24, col=(.42, .012, .012)); p.box((0, .395, 0), (.03, .035, .03), 'black', r=.005); p.box((.03, .415, 0), (.10, .010, .022), 'black', r=.004, rot=R('z', 14)); p.box((.03, .395, 0), (.09, .008, .020), 'black', r=.003); p.tube([(-.012, .39, 0), (-.07, .36, 0), (-.075, .22, 0), (-.066, .10, 0)], .008, 'rubber', 8, 6); r = pr('hammer'); p.print_((0, .19, .0562), (.030, 0, 0), (0, .045, 0), (r[0], r[1], r[2], r[3]), 'print', .0004) if False else None
