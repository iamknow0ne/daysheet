"""Venue: everything made by hand that is used more than once. Front is -z, the origin is on the floor (or on the wall, for things that hang)."""
module('parts'); BUILT = []
class mk:                                                                       # 'with mk(name):' keeps a list, so the library knows what to write
    def __init__(s, n): s.n = n
    def __enter__(s): s.c = part(s.n); BUILT.append(s.n); return s.c.__enter__()
    def __exit__(s, *a): return s.c.__exit__(*a)
def L(g, k=4000): return 'L.%s.%d' % (g, k)                                     # a lamp surface that belongs to a light group

# ------------------------------------------------------------ flight cases
def castor(x, z):
    with at(x, 0, z):
        cyl('rubber', -.018, .05, 0, .05, .036, 18, .008, 'x'); cyl('galva', -.021, .05, 0, .02, .042, 12, .002, 'x'); box('galva', 0, .10, 0, .08, .006, .07, .001); [box('galva', s * .028, .045, .008, .004, .06, .045, .001) for s in (-1, 1)]
def latch(x, y, z, ry):
    with at(x, y, z, ry): rbox('galva', 0, -.055, -.003, .10, .11, .010, .004, 2); box('blk_metal', 0, -.045, -.0065, .08, .09, .004, .001); rbox('chrome', 0, -.03, -.012, .034, .055, .008, .003, 2); cyl('chrome', 0, .012, -.018, .014, .006, 10, .001, 'z')
def grip(x, y, z, ry):
    with at(x, y, z, ry): rbox('galva', 0, -.07, -.003, .16, .14, .010, .004, 2); box('blk_metal', 0, -.055, -.0065, .135, .11, .004, .001); tube('rubber', [(-.055, .02, -.012), (-.055, -.012, -.022), (.055, -.012, -.022), (.055, .02, -.012)], .008, 8, .02)
def flight(name, w, h, d, split=.72, mat='case', wheels=True, open_front=False, tag=None):
    with mk(name):
        y0 = .13 if wheels else .012; H1 = h - y0
        if wheels: box('ply', 0, y0 - .02, 0, w - .02, .02, d - .02, .002); [castor(sx * (w / 2 - .09), sz * (d / 2 - .08)) for sx in (-1, 1) for sz in (-1, 1)]
        s = 'z' if open_front else ''; box(mat, 0, y0 + .003, 0, w - .008, H1 - .006, d - .008, .002, skip=s); e = .028
        for sx in (-1, 1):
            for sz in (-1, 1): box('alu', sx * (w / 2 - e / 2 + .001), y0 + .02, sz * (d / 2 - e / 2 + .001), e, H1 - .04, e, .004)
            for y in (y0, h - e): box('alu', sx * (w / 2 - e / 2 + .001), y, 0, e, e, d - .05, .004)
        for sz in (-1, 1):
            for y in (y0, h - e): box('alu', 0, y, sz * (d / 2 - e / 2 + .001), w - .05, e, e, .004)
        for sx in (-1, 1):
            for sz in (-1, 1):
                for y in (y0 + .016, h - .016): rbox('galva', sx * (w / 2 - .018), y - .026, sz * (d / 2 - .018), .052, .052, .052, .018, 2)
        ys = y0 + H1 * split
        if split < 1 and not open_front:
            for sz in (-1, 1): box('alu', 0, ys - .012, sz * (d / 2 - .002), w - .05, .024, .008, .002)
            for sx in (-1, 1): box('alu', sx * (w / 2 - .002), ys - .012, 0, .008, .024, d - .05, .002)
            for x in ([-w * .28, w * .28] if w > .7 else [0]): latch(x, ys, -d / 2, 0); latch(x, ys, d / 2, 180)
        for ry, q in ((90, -w / 2), (-90, w / 2)): grip(q, y0 + H1 * .42, 0, ry)
        if w > .9: grip(-w * .3, y0 + H1 * .3, -d / 2, 0) if not open_front else None
        if tag: card('stickers', tag, (w * .05, y0 + H1 * .45, -d / 2 + .003), (0, 0, -1), min(.2, w * .3), jit(6))
flight('case_long', 1.2, .72, .60, tag='tape1'); flight('case_cube', .60, .72, .60, tag='tape0'); flight('case_tall', .62, 1.30, .60, .6, 'case_blue'); flight('case_low', 1.2, .42, .62, .6, tag='tape3'); flight('case_small', .52, .34, .40, .65, 'case', False); flight('case_red', .8, .82, .60, .7, 'case_red'); flight('case_lid', 1.2, .22, .60, 1, 'case', False)
def rackface(w, y0, n, seed):
    q = random.Random(seed); y = y0; u = .04445
    while n > 0:
        k = min(n, q.choice([1, 1, 2, 2, 3])); h = k * u; m = q.choice(['blk_metal', 'dark_grey', 'plast_blk', 'steel']); z = -.0
        with at(0, y, 0):
            box(m, 0, .0015, .012, w, h - .003, .02, .002); t = q.randint(0, 5)
            if t == 0: [cyl('galva', -w * .38 + i * w * .11, h / 2, -.012, .009, .012, 10, .002, 'z') for i in range(8)]
            elif t == 1: [box('L.gear.%d' % c, -w * .3 + i * .012, h * .45, -.0012, .005, .005, .003, .0005) for i in range(14) for c in [1 if i < 10 else 2]]; box('plast_blk', w * .2, h * .2, -.002, w * .3, h * .6, .004, .001)
            elif t == 2: quad('glow', *[(x, yy, -.0005) for x, yy in ((-w * .12, h * .15), (w * .12, h * .15), (w * .12, h * .85), (-w * .12, h * .85))], (0, 0, -1), [(ATLAS['glow']['lcd'][a], ATLAS['glow']['lcd'][b]) for a, b in ((0, 1), (2, 1), (2, 3), (0, 3))]); cyl('plast_blk', w * .28, h / 2, -.014, .014, .014, 14, .003, 'z')
            elif t == 3: [cyl('chrome', -w * .4 + i * w * .8 / 11, h * .5, -.006, .0085, .006, 12, .001, 'z') for i in range(12)]
            elif t == 4: [box('plast_blk', -w * .4 + i * w * .1, h * .25, -.003, w * .07, h * .5, .004, .001) for i in range(9)]
            else: box('L.gear.1', w * .42, h * .4, -.0015, .006, .006, .004, .001)
            [cyl('chrome', s * w * .485, h / 2, -.004, .004, .004, 8, .001, 'z') for s in (-1, 1)]
        y += h; n -= k
flight('rack', .56, 1.02, .62, 1, 'case', True, True)
with mk('rack'):
    LIB_r = LIB['rack'] if 'rack' in LIB else None
    for m, ch in (LIB_r.by if LIB_r else {}).items(): St.geo.by.setdefault(m, []).extend(ch)
    box('blk_metal', 0, .16, .05, .48, .82, .40, .002); 
    with at(0, 0, -.26): rackface(.482, .165, 18, 3)

# ------------------------------------------------------------ truss, lamps
def truss(l):
    a = .29; h = a / 2 - .025
    for sy in (-1, 1):
        for sz in (-1, 1): tube('alu', [(-l / 2, sy * h, sz * h), (l / 2, sy * h, sz * h)], .025, 12)
    n = round(l / .5); s = l / n
    for i in range(n):
        x0 = -l / 2 + i * s + .02; x1 = x0 + s - .04; f = i % 2
        for sz in (-1, 1): tube('alu', [(x0, (-h if f else h), sz * h), (x1, (h if f else -h), sz * h)], .008, 7)
        for sy in (-1, 1): tube('alu', [(x0, sy * h, (-h if f else h)), (x1, sy * h, (h if f else -h))], .008, 7)
        [tube('alu', [(x, sy * h, -h), (x, sy * h, h)], .008, 6) for x in (x0,) for sy in (-1, 1)]; [tube('alu', [(x0, -h, sz * h), (x0, h, sz * h)], .008, 6) for sz in (-1, 1)]
    for sx in (-1, 1): [cyl('galva', sx * (l / 2 - .012) - .012, sy * h, sz * h, .031, .024, 12, .003, 'x') for sy in (-1, 1) for sz in (-1, 1)]
for l in (1, 2, 3):
    with mk('truss%d' % l): truss(l)
def batten(g, k=4300, l=1.2):
    with mk('batten_%s' % g): rbox('white_paint', 0, -.055, 0, l + .06, .05, .075, .012, 2); rbox(L(g, k), 0, -.078, 0, l, .034, .055, .015, 3); [rbox('plast_grey', s * (l / 2 + .025), -.082, 0, .022, .075, .08, .008, 2) for s in (-1, 1)]; [box('galva', s * l * .3, -.006, 0, .03, .012, .06, .002) for s in (-1, 1)]
for g, k in (('hall_work', 4600), ('foyer', 3900), ('wc', 4600), ('corridor', 4300), ('office', 4100), ('dressing2', 4300), ('passage', 4000), ('kitchen', 4500), ('stairs_back', 4300), ('shower', 4200), ('wc_back', 4300), ('stage_work', 4600)): batten(g, k)
def pend(g, k=2600):
    with mk('pendant_%s' % g): lathe('blk_metal', [(.02, .22), (.045, .19), (.05, .14), (.17, .03), (.185, 0), (.178, 0), (.165, .025), (.045, .13), (0, .14)], n=24); lathe(L(g, k), [(0, -.005), (.02, .003), (.034, .03), (.028, .06), (.015, .085), (.014, .1)], n=14); tube('rubber', [(0, .21, 0), (0, .9, 0)], .003, 6); cyl('blk_metal', 0, .9, 0, .05, .02, 16)
pend('resto'); pend('hallbar', 2400); pend('dressing', 2700); pend('bar', 2500)
def bulkhead(g, k):
    with mk('bulkhead_%s' % g), at(0, 0, 0, 180): lathe('blk_metal', [(.105, 0), (.11, .02), (.10, .045), (.085, .05)], n=24, axis='z'); lathe(L(g, k), [(.085, .045), (.075, .075), (.045, .095), (0, .10)], n=20, axis='z'); [tube('blk_metal', [(-.09, s * .035, .045), (-.05, s * .035, .10), (.05, s * .035, .10), (.09, s * .035, .045)], .004, 6, .03) for s in (-1, 0, 1)]
bulkhead('hall_house', 2300); bulkhead('court', 2500); bulkhead('stairs', 2700); bulkhead('running', 6000)
with mk('flood'):
    rbox('dark_grey', 0, -.12, 0, .30, .24, .05, .01, 2); quad(L('stage_work', 4800), (-.125, -.10, -.0255), (.125, -.10, -.0255), (.125, .10, -.0255), (-.125, .10, -.0255), (0, 0, -1)); [box('dark_grey', -.12 + i * .03, -.10, .03, .004, .20, .03, .001) for i in range(9)]; tube('galva', [(-.16, 0, 0), (-.16, .17, 0), (.16, .17, 0), (.16, 0, 0)], .008, 6, .03); cyl('galva', 0, .17, 0, .02, .04, 10)
with mk('exit'):
    rbox('plast_white', 0, -.10, .02, .42, .19, .06, .01, 2); q = ATLAS['glow']['exit']; quad('glow', (-.195, -.092, -.0115), (.195, -.092, -.0115), (.195, .075, -.0115), (-.195, .075, -.0115), (0, 0, -1), [(q[0], q[1]), (q[2], q[1]), (q[2], q[3]), (q[0], q[3])])
with mk('steplight'): rbox('blk_metal', 0, -.03, 0, .12, .06, .02, .004, 2); box(L('aisle', 3000), 0, -.018, -.009, .09, .01, .006, .001)

# ------------------------------------------------------------ bottles, glasses, bar
def bottle(name, mat, r, h, neck, lab=None, cap='plast_blk', n=14):
    with mk(name):
        lathe(mat, [(0, 0), (r * .9, 0), (r, .008), (r, h * .56), (r * .93, h * .63), (neck * 1.05, h * .78), (neck, h * .95), (neck, h)], n=n, sharp=35); cyl(cap, 0, h - .012, 0, neck * 1.15, .016, 12, .002)
        if lab: b, it = lab; u = ATLAS[b][it]; A = 200; k = 10; an = np.radians(np.linspace(-90 - A / 2, -90 + A / 2, k + 1)); y0, y1 = h * .16, h * .48; V = [(math.cos(a) * r * 1.012, y, math.sin(a) * r * 1.012) for y in (y0, y1) for a in an]; N = [(math.cos(a), 0, math.sin(a)) for _ in (0, 1) for a in an]; St.geo.add(b, V, N, [(u[0] + (u[2] - u[0]) * i / k, v) for v in (u[1], u[3]) for i in range(k + 1)], [[i, i + 1, i + k + 2] for i in range(k)] + [[i, i + k + 2, i + k + 1] for i in range(k)])
bottle('beer', 'btl_brown', .031, .235, .0128, ('papers', 'label0'), 'brass'); bottle('beer2', 'btl_green', .031, .235, .0128, ('papers', 'label1'), 'brass'); bottle('wine', 'btl_green', .038, .31, .0145, ('papers', 'label2'), 'velvet_red'); bottle('spirit', 'btl_clear', .040, .29, .015, ('papers', 'label2')); bottle('spirit2', 'amber', .040, .28, .015, ('papers', 'label0')); bottle('spirit3', 'btl_green', .036, .31, .014, ('papers', 'label1')); bottle('pet', 'btl_clear', .032, .205, .013, ('papers', 'label3'), 'blue_paint')
def can(name, lab, crushed=False):
    with mk(name):
        h, r = .115, .033; lathe('alu', [(0, .006), (.022, .006), (.026, 0), (r * .92, .006), (r, .014), (r, h - .012), (.027, h), (.0255, h - .002), (.024, h - .006), (0, h - .006)], n=16, sharp=30); u = ATLAS['papers'][lab]; k = 16; an = np.radians(np.linspace(0, 360, k + 1)); V = [(math.cos(a) * r * 1.008, y, math.sin(a) * r * 1.008) for y in (.015, h - .013) for a in an]; N = [(math.cos(a), 0, math.sin(a)) for _ in (0, 1) for a in an]; St.geo.add('papers', V, N, [(u[0] + (u[2] - u[0]) * (i / k), v) for v in (u[1], u[3]) for i in range(k + 1)], [[i, i + 1, i + k + 2] for i in range(k)] + [[i, i + k + 2, i + k + 1] for i in range(k)]); box('alu', 0, h - .006, .006, .012, .002, .018, .0005)
    if crushed:
        g = LIB[name]; f = lambda V: np.stack([V[:, 0] * (1 - .35 * np.exp(-((V[:, 1] - .06) / .025) ** 2)) + .012 * np.sin(V[:, 1] * 70), V[:, 1] * .82, V[:, 2] * (1 + .25 * np.exp(-((V[:, 1] - .06) / .03) ** 2))], 1); g.by = {m: [(f(v), n, u, t) for v, n, u, t in c] for m, c in g.by.items()}
can('can_beer', 'label0'); can('can_kola', 'label5'); can('can_volt', 'label4'); can('can_dead', 'label0', True)
with mk('cup'): lathe('cup', [(0, .003), (.027, .003), (.028, 0), (.030, .003), (.038, .118), (.0395, .12), (.0375, .12), (.0285, .006), (0, .006)], n=16)
with mk('cups'): [lathe('cup', [(.030, 0), (.038, .115), (.0395, .118), (.037, .118)], y=i * .011, n=12) for i in range(22)]
with mk('pint'): lathe('btl_clear', [(0, .004), (.030, 0), (.031, .01), (.036, .10), (.041, .13), (.041, .15), (.0385, .15), (.034, .10), (.029, .016), (0, .014)], n=16)
with mk('mug'): lathe('porcelain', [(0, 0), (.036, 0), (.040, .01), (.041, .09), (.0385, .092), (.036, .012), (0, .010)], n=20); tube('porcelain', [(.040, .075, 0), (.066, .07, 0), (.066, .03, 0), (.040, .022, 0)], .005, 8, .02)
with mk('mugs'): [(lathe('porcelain', [(0, 0), (.036, 0), (.040, .01), (.041, .09), (.0385, .092), (.036, .012), (0, .010)], x, 0, z, n=14)) for x in (-.09, 0, .09) for z in (-.05, .05)]
def crate(name, m):
    with mk(name):
        w, h, d = .40, .28, .30
        for s in (-1, 1): box(m, s * (w / 2 - .006), 0, 0, .012, .10, d, .002); box(m, s * (w / 2 - .006), .22, 0, .012, .06, d, .002); box(m, 0, 0, s * (d / 2 - .006), w, .10, .012, .002); box(m, 0, .22, s * (d / 2 - .006), w, .06, .012, .002); [box(m, s * (w / 2 - .006), .09, z, .012, .14, .02, .002) for z in (-.13, .13)]; [box(m, x, .09, s * (d / 2 - .006), .02, .14, .012, .002) for x in (-.18, -.06, .06, .18)]
        box(m, 0, .01, 0, w - .01, .008, d - .01, .001); [lathe('btl_brown', [(.030, .02), (.031, .14), (.0128, .19), (.0128, .235), (0, .235)], -.165 + i * .066, 0, -.115 + j * .077, 8) for i in range(6) for j in range(4)]
crate('crate_red', 'red_paint'); crate('crate_yellow', 'yellow_paint')
def rowof(items, w, z, y, step, seed):
    q = random.Random(seed); x = -w / 2 + step / 2
    while x < w / 2 - step / 3: g = LIB[q.choice(items)]; a = q.uniform(-40, 40); St_put(g, x, y, z + q.uniform(-.008, .008), a); x += step
def St_put(g, x, y, z, ry=0, s=1):
    with at(x, y, z, ry, s): [St.geo.add(m, *c) for m, ch in g.by.items() for c in ch]
def fridge(name, w, h, d, doors, shelves, items, body='blk_metal', low=.08, g='fridge'):
    with mk(name):
        t = .035; box(body, 0, 0, .01, w, low, d - .06, .003); [box(body, s * (w / 2 - t / 2), low, 0, t, h - low, d, .004) for s in (-1, 1)]; box(body, 0, h - t, 0, w, t, d, .004); box(body, 0, low, 0, w - .02, t, d, .003); box('plast_white', 0, low + t, d / 2 - .02, w - 2 * t, h - low - 2 * t, .02, .001); [box('plast_white', s * (w / 2 - t - .003), low + t, .02, .004, h - low - 2 * t, d - .08, .001) for s in (-1, 1)]; box(L(g, 5200), 0, h - t - .018, -d / 2 + .10, w - .12, .012, .03, .002); ih = (h - low - 2 * t) / shelves
        for i in range(shelves):
            y = low + t + i * ih; [box('galva', 0, y + .002, -d / 2 + .10 + k * .05, w - 2 * t - .01, .004, .006, .001) for k in range(int((d - .16) / .05))]
            for k in range(2): rowof(items[i % len(items)], w - 2 * t - .04, -d / 2 + .15 + k * .09, y + .008, .072, i * 7 + k)
        dw = (w - .004) / doors
        for i in range(doors):
            x = -w / 2 + dw * (i + .5); f = .035
            for s in (-1, 1): box('blk_metal', x + s * (dw / 2 - f / 2 - .002), low, -d / 2 - .018, f, h - low - .004, .03, .003)
            for y in (low, h - f - .004): box('blk_metal', x, y, -d / 2 - .018, dw - .004, f, .03, .003)
            quad('glass', (x - dw / 2 + f, low + f, -d / 2 - .02), (x + dw / 2 - f, low + f, -d / 2 - .02), (x + dw / 2 - f, h - f, -d / 2 - .02), (x - dw / 2 + f, h - f, -d / 2 - .02), (0, 0, -1)); s = 1 if i % 2 == 0 else -1; tube('alu', [(x + s * (dw / 2 - .02), h * .45, -d / 2 - .035), (x + s * (dw / 2 - .02), h * .45, -d / 2 - .06), (x + s * (dw / 2 - .02), h * .72, -d / 2 - .06), (x + s * (dw / 2 - .02), h * .72, -d / 2 - .035)], .007, 8, .01)
DR = [['beer'], ['beer2'], ['can_kola', 'can_volt'], ['pet']]
fridge('fridge_bar', 1.35, .86, .52, 3, 2, [['pet', 'can_kola'], ['beer', 'beer2']]); fridge('fridge_tall', .60, 1.86, .60, 1, 5, [['pet'], ['can_volt'], ['can_kola'], ['beer2'], ['beer']]); fridge('fridge_small', .50, .84, .50, 1, 3, [['beer'], ['can_kola', 'can_volt'], ['pet']])
with mk('fridge_white'): rbox('white_paint', 0, .03, .02, .56, 1.42, .56, .02, 3); rbox('white_paint', 0, .06, -.29, .56, .92, .05, .015, 3); rbox('white_paint', 0, 1.0, -.29, .56, .45, .05, .015, 3); [box('plast_grey', -.22, y, -.325, .02, .16, .02, .004) for y in (.80, 1.03)]; [card('stickers', s, (x, y, -.316), (0, 0, -1), .13, a) for s, x, y, a in (('s3', -.05, .7, 5), ('s40', .1, .52, -9), ('s61', .02, 1.25, 3), ('s93', .12, .33, 12), ('s17', -.1, .4, -4), ('s77', .1, .8, 2))]
with mk('taps'):
    box('steel', 0, 0, 0, .62, .012, .30, .003); [box('blk_metal', 0, .012, -.12 + i * .02, .58, .003, .006, .001) for i in range(9)]; tube('chrome', [(-.22, .01, .08), (-.22, .36, .08), (.22, .36, .08), (.22, .01, .08)], .038, 18, .09, k=7)
    for i in range(4):
        x = -.165 + i * .11; cyl('chrome', x, .36, .02, .014, .05, 12, .002, 'z'); tube('chrome', [(x, .36, .03), (x, .355, -.03), (x, .29, -.04)], .009, 10, .03); lathe(['red_paint', 'yellow_paint', 'green_paint', 'blk_gloss'][i], [(0, .37), (.012, .37), (.018, .46), (.016, .52), (0, .53)], x, 0, .015, 12); card('papers', 'label%d' % (0, 1, 4, 2)[i], (x, .30, .041), (0, 0, -1), .07)
with mk('till'): rbox('plast_blk', 0, 0, 0, .28, .02, .22, .006, 2); tube('plast_blk', [(0, .02, .03), (0, .12, .05)], .018, 10); q = ATLAS['glow']['mail']; \
    [None for _ in (0,)]
with mk('till'):
    rbox('plast_blk', 0, 0, .02, .24, .015, .18, .006, 2); tube('alu', [(0, .015, .03), (0, .16, .05)], .014, 10)
    with at(0, .12, .02, rx=-22): rbox('plast_blk', 0, 0, 0, .27, .19, .014, .005, 2); q = ATLAS['glow']['mail']; quad('glow', (-.122, .012, -.0075), (.122, .012, -.0075), (.122, .178, -.0075), (-.122, .178, -.0075), (0, 0, -1), [(q[0], q[1]), (q[2], q[1]), (q[2], q[3]), (q[0], q[3])])
with mk('cardreader'): rbox('plast_blk', 0, 0, 0, .075, .022, .15, .008, 2); box('plast_grey', 0, .0215, -.03, .055, .002, .07, .0005); box('steel', 0, .0215, .04, .055, .002, .04, .0005)
with mk('espresso'):
    rbox('steel', 0, .06, .03, .72, .34, .46, .02, 3); box('blk_metal', 0, 0, .03, .68, .06, .42, .004); box('steel', 0, .055, -.20, .70, .03, .18, .003); [box('blk_metal', 0, .086, -.28 + i * .02, .66, .003, .007, .001) for i in range(9)]; rbox('red_paint', 0, .33, -.09, .74, .10, .30, .02, 3)
    for x in (-.2, .1): cyl('chrome', x, .27, -.17, .038, .06, 20, .004); cyl('chrome', x, .245, -.17, .034, .025, 20, .003); tube('blk_gloss', [(x, .258, -.20), (x, .245, -.34)], .013, 10)
    for x in (-.33, .30): tube('chrome', [(x, .33, -.2), (x, .32, -.27), (x + .01, .14, -.25)], .005, 8, .03)
    [cyl('chrome', -.30 + i * .15, .38, -.25, .011, .012, 12, .002, 'z') for i in range(5)]; box('galva', 0, .43, .05, .70, .02, .36, .003); [St_put(LIB['mugs'], x, .45, z) for x in (-.2, .1) for z in (.0,)]
with mk('grinder'): rbox('blk_paint', 0, 0, 0, .17, .30, .24, .02, 3); lathe('glass_dirty', [(.05, .30), (.085, .42), (.09, .50)], n=20); lathe('brown_paint', [(0, .33), (.055, .33), (.078, .41), (0, .425)], n=16); cyl('plast_blk', 0, .5, 0, .092, .02, 20); box('steel', 0, .1, -.14, .05, .03, .08, .004)

# ------------------------------------------------------------ sound and light
def fader(x, z, y, v): box('blk_metal', x, y, z, .004, .0015, .11, .0003); rbox('plast_grey', x, y + .003, z - .045 + .09 * v, .014, .011, .024, .003, 2)
with mk('desk_foh'):
    q = random.Random(5); W = 1.34
    with at(0, .02, 0, rx=6):
        rbox('dark_grey', 0, 0, .02, W, .11, .80, .015, 3); [rbox('blk_paint', s * (W / 2 + .012), -.015, .02, .03, .15, .82, .012, 3) for s in (-1, 1)]; box('blk_paint', 0, .11, -.13, W - .06, .002, .44, .0005)
        for b in range(4):
            for i in range(8):
                x = -W / 2 + .08 + b * .305 + i * .034; fader(x, -.24, .112, q.choice([.7, .72, .68, .5, .3, .05, .75])); [rbox('plast_blk' if q.random() < .7 else 'L.gear.%d' % q.choice([1, 2, 3]), x, .112, z, .017, .005, .012, .002, 1) for z in (-.16, -.14, -.12)]; box('L.gear.%d' % q.choice([3, 3, 1, 2, 4]), x, .1125, -.095, .024, .001, .016, .0003); cyl('plast_grey', x, .112, -.06, .007, .012, 12, .002)
        [cyl('plast_grey', .52 + (i % 3) * .045, .112, -.02 + (i // 3) * .045, .010, .016, 14, .002) for i in range(9)]; g = ATLAS['glow']['desk']
        with at(0, .10, .30, rx=-38):
            rbox('dark_grey', 0, 0, .03, W - .04, .36, .05, .012, 3)
            for x, it in ((-.42, 'desk'), (0, 'desk'), (.42, 'desk2')): g = ATLAS['glow'][it]; quad('glow', *[(x + a * .19, .03 + b * .29, .0035) for a, b in ((-1, 0), (1, 0), (1, 1), (-1, 1))], (0, 0, -1), [(g[a], g[b]) for a, b in ((0, 1), (2, 1), (2, 3), (0, 3))]); [box('blk_gloss', x, y, .004, .40, .012, .004, .001) for y in (.02, .32)]
    for x in (-.45, .45): tube('blk_paint', [(x, .12, .33), (x, .55, .36), (x + .1, .60, .12)], .004, 7, .1); rbox('blk_paint', x + .1, .585, .09, .03, .02, .07, .006, 2); box(L('foh', 2700), x + .1, .583, .09, .018, .003, .05, .0005)
def laptop(name, screen, st='s30'):
    with mk(name):
        rbox('alu', 0, 0, 0, .33, .016, .23, .006, 2); box('plast_blk', 0, .0155, .03, .28, .002, .10, .0005); box('dark_grey', 0, .0155, -.07, .11, .002, .07, .0005)
        with at(0, .012, .112, rx=-18): rbox('alu', 0, 0, .004, .33, .215, .009, .004, 2); q = ATLAS['glow'][screen]; quad('glow', (-.155, .012, -.001), (.155, .012, -.001), (.155, .205, -.001), (-.155, .205, -.001), (0, 0, -1), [(q[0], q[1]), (q[2], q[1]), (q[2], q[3]), (q[0], q[3])]); card('stickers', st, (.05, .12, .0085), (0, 0, 1), .10, 8); card('stickers', 's81', (-.08, .07, .0085), (0, 0, 1), .09, -14)
laptop('laptop_spl', 'spl'); laptop('laptop_daw', 'daw', 's12'); laptop('laptop_mail', 'mail', 's55')
with mk('desk_lx'):
    rbox('blk_paint', 0, 0, 0, .62, .08, .46, .012, 3); q = random.Random(8)
    for i in range(10): fader(-.25 + i * .036, -.12, .08, q.random()); [rbox('L.gear.%d' % q.choice([4, 3, 2]) if q.random() < .4 else 'plast_grey', -.25 + i * .036, .08, z, .022, .006, .016, .002, 1) for z in (.0, .025, .05)]
    [cyl('plast_grey', .17 + (i % 2) * .07, .08, -.10 + (i // 2) * .07, .018, .02, 18, .003) for i in range(4)]
    with at(0, .07, .20, rx=-30): rbox('blk_paint', 0, 0, .02, .60, .26, .03, .01, 2); q = ATLAS['glow']['lx']; quad('glow', (-.21, .02, .004), (.21, .02, .004), (.21, .24, .004), (-.21, .24, .004), (0, 0, -1), [(q[0], q[1]), (q[2], q[1]), (q[2], q[3]), (q[0], q[3])])
with mk('desk_mon'):
    q = random.Random(15); rbox('dark_grey', 0, 0, 0, .86, .10, .62, .014, 3)
    for i in range(20): fader(-.38 + i * .036, -.17, .10, q.random()); [rbox('L.gear.%d' % q.choice([1, 2, 3]) if q.random() < .3 else 'plast_blk', -.38 + i * .036, .10, z, .018, .005, .012, .002, 1) for z in (-.09, -.07)]
    with at(0, .09, .22, rx=-35): rbox('dark_grey', 0, 0, .03, .84, .28, .04, .01, 2); q = ATLAS['glow']['desk2']; [quad('glow', (x - .185, .02, .009), (x + .185, .02, .009), (x + .185, .25, .009), (x - .185, .25, .009), (0, 0, -1), [(q[0], q[1]), (q[2], q[1]), (q[2], q[3]), (q[0], q[3])]) for x in (-.2, .2)]
with mk('stagebox'):
    box('blk_metal', 0, 0, 0, .50, .16, .24, .004)
    with at(0, .02, -.121, rx=0): [cyl('chrome' if (i + j) % 5 else 'blk_metal', -.22 + i * .040, .025 + j * .045, -.004, .0125, .006, 14, .002, 'z') for i in range(12) for j in range(3)]
    card('stickers', 'tape2', (.12, .165, 0), (0, 1, 0), .14, 4); tube('rubber', [(.25, .06, .05), (.36, .05, .06), (.46, .012, .16), (.7, .012, .2)], .012, 8, .1)
with mk('socketbox'):
    rbox('orange', 0, 0, 0, .24, .13, .16, .012, 2)
    for x in (-.065, .065): cyl('blue_paint', x, .07, -.088, .032, .012, 18, .003, 'z'); cyl('plast_blk', x, .07, -.090, .021, .006, 16, .001, 'z')
    tube('rubber', [(.12, .05, .03), (.2, .04, .05), (.3, .008, .12), (.6, .008, .1)], .007, 7, .08)
with mk('wallsockets'):
    rbox('plast_white', 0, -.04, .005, .24, .08, .018, .005, 2)
    for x in (-.08, 0, .08): cyl('plast_grey', x, 0, -.0055, .020, .002, 18, .0005, 'z'); cyl('plast_blk', x - .008, 0, -.007, .0025, .002, 6, 0, 'z'); cyl('plast_blk', x + .008, 0, -.007, .0025, .002, 6, 0, 'z'); cyl('chrome', x, .010, -.014, .002, .010, 6, 0, 'z')
def coil(name, r, n, t, mat='rubber'):
    with mk(name): q = random.Random(n); pts = [((r + q.uniform(-.012, .012)) * math.cos(a), t + (i % 40) / 40 * t * 1.2 + q.uniform(0, t), (r + q.uniform(-.012, .012)) * math.sin(a)) for i, a in enumerate(np.linspace(0, 2 * math.pi * n, n * 14))]; tube(mat, pts, t, 6, 0); [rbox(m, r * math.cos(a), t, r * math.sin(a), .03, t * 2.4, t * n * 1.4 + .02, .004, 1, ry=-math.degrees(a)) for a, m in ((.6, 'tape_w'), (3.6, 'tape_y'))]
coil('coil', .16, 7, .0045); coil('coil_big', .24, 6, .009); coil('coil_blue', .14, 6, .004, 'blue_paint')
with mk('gaffer'): lathe('tape_b', [(.038, 0), (.075, 0), (.075, .05), (.038, .05), (.038, 0)], n=24); lathe('card', [(.0375, .05), (.0375, 0), (.036, 0), (.036, .05), (.0375, .05)], n=20)
with mk('gaffer_w'): lathe('tape_w', [(.038, 0), (.062, 0), (.062, .05), (.038, .05), (.038, 0)], n=24)
with mk('radio'):
    rbox('plast_blk', 0, .03, 0, .058, .125, .034, .008, 2); cyl('plast_blk', -.018, .15, 0, .007, .10, 10, .002); cyl('plast_blk', .012, .152, 0, .009, .014, 12, .002); box('plast_grey', 0, .075, -.0165, .036, .03, .003, .001); [box('plast_grey', 0, .045 + i * .007, -.0168, .034, .003, .002, .0004) for i in range(4)]; box('orange', 0, .137, -.0165, .046, .008, .002, .0005)
with mk('chargers'):
    rbox('plast_blk', 0, 0, 0, .50, .045, .11, .008, 2)
    for i in range(6):
        x = -.205 + i * .082
        if i != 4: St_put(LIB['radio'], x, .012, 0)
        box('L.gear.%d' % (1 if i % 3 else 2), x, .022, -.0555, .008, .006, .003, .001)
with mk('printer'):
    rbox('plast_white', 0, 0, 0, .42, .20, .38, .02, 3); rbox('dark_grey', 0, .20, .02, .40, .04, .32, .012, 2); box('plast_blk', 0, .09, -.185, .30, .03, .03, .003); quad('paper', (-.11, .105, -.28), (.11, .105, -.28), (.11, .11, -.15), (-.11, .11, -.15), (0, 1, 0)); q = ATLAS['glow']['lcd']; quad('glow', (.08, .165, -.1905), (.17, .165, -.1905), (.17, .192, -.1905), (.08, .192, -.1905), (0, 0, -1), [(q[0], q[1]), (q[2], q[1]), (q[2], q[3]), (q[0], q[3])])
    with at(0, .235, .13, rx=-25): box('paper', 0, 0, 0, .21, .20, .012, .001)
with mk('speaker'): rbox('blk_paint', 0, -.18, 0, .22, .36, .20, .012, 2); box('blk_metal', 0, -.165, -.101, .20, .33, .004, .001); cyl('galva', 0, 0, .10, .02, .08, 10, .002, 'z')

# ------------------------------------------------------------ toilets, water
def wc(name, stk=True):
    with mk(name):
        lathe('porcelain', [(.11, 0), (.115, .02), (.10, .10), (.12, .22), (.175, .34), (.19, .385), (.185, .40), (.155, .395), (.13, .33), (.06, .24), (0, .235)], 0, 0, -.02, 28, sharp=50); g = LIB_none = None; rbox('porcelain', 0, .0, .22, .19, .40, .22, .04, 3)
        lathe('seat_blk', [(.13, .402), (.192, .402), (.196, .412), (.185, .422), (.135, .42), (.13, .402)], 0, 0, -.02, 28, sharp=50); rbox('porcelain', 0, .40, .28, .38, .36, .17, .03, 3); rbox('porcelain', 0, .755, .28, .40, .035, .185, .012, 3); cyl('chrome', 0, .79, .28, .022, .012, 18, .003)
        with at(0, .42, .17, rx=-12): lathe('seat_blk', [(0, 0), (.185, 0), (.19, .008), (.18, .018), (0, .02)], 0, .19, .0, 28, 'z')
wc('wc')
with mk('urinal'):
    rbox('porcelain', 0, .0, -.12, .32, .30, .30, .09, 5); rbox('porcelain', 0, .12, -.045, .34, .55, .12, .05, 4); lathe('porcelain', [(.0, .0), (.09, .02), (.125, .09), (.13, .10)], 0, .222, -.15, 24, sharp=60); cyl('steel', 0, .23, -.15, .028, .006, 16, .001); tube('chrome', [(0, .66, -.05), (0, .82, -.05)], .010, 10); cyl('chrome', 0, .82, -.05, .020, .05, 16, .004); cyl('chrome', 0, .845, -.09, .014, .03, 14, .003, 'z')
with mk('sink'):
    w, d, h = .52, .42, .16; rbox('porcelain', -w / 2 + .03, -h, -d / 2, .06, h, d, .02, 3); rbox('porcelain', w / 2 - .03, -h, -d / 2, .06, h, d, .02, 3); rbox('porcelain', 0, -h, -d + .025, w - .03, h, .05, .02, 3); rbox('porcelain', 0, -h, -.045, w - .03, h, .09, .02, 3); rbox('porcelain', 0, -h, -d / 2, w - .03, .03, d - .03, .012, 3); cyl('chrome', 0, -h + .029, -d / 2, .022, .004, 18, .001); tube('galva', [(0, -h, -d / 2), (0, -h - .12, -d / 2), (0, -h - .16, -d / 2 + .06), (0, -h - .10, -d / 2 + .12), (0, -h - .10, 0)], .018, 10, .05); [tube('chrome', [(x, -h - .32, -.01), (x, -h - .32, -.05), (x, -.10, -.05)], .006, 7, .02) for x in (-.06, .06)]
with mk('tap'): cyl('chrome', 0, 0, 0, .024, .012, 18, .003); cyl('chrome', 0, .01, 0, .016, .075, 18, .003); tube('chrome', [(0, .07, 0), (0, .085, -.06), (0, .07, -.12)], .010, 12, .05); cyl('chrome', 0, .068, -.12, .011, .012, 12, .002); cyl('chrome', 0, .085, 0, .019, .022, 18, .006)
with mk('dryer'):
    rbox('white_paint', 0, -.15, -.09, .27, .28, .18, .05, 5); rbox('steel', 0, .02, -.183, .08, .08, .012, .035, 4); tube('chrome', [(0, -.13, -.12), (0, -.17, -.14)], .028, 14); card('stickers', 's88', (.06, -.08, -.181), (0, 0, -1), .09, 12); card('stickers', 's20', (-.06, -.085, -.181), (0, 0, -1), .08, -7)
with mk('paperroll'): lathe('steel', [(0, 0), (.145, 0), (.15, .01), (.15, .11), (.145, .12), (0, .12)], 0, 0, -.12, 24, 'z') ; quad('paper', (-.05, -.25, -.062), (.05, -.25, -.062), (.05, -.12, -.062), (-.05, -.12, -.062), (0, 0, -1)); quad('paper', (-.05, -.25, -.0615), (.05, -.25, -.0615), (.05, -.12, -.0615), (-.05, -.12, -.0615), (0, 0, 1))
with mk('soap'): rbox('plast_white', 0, -.11, -.05, .10, .22, .10, .02, 3); rbox('plast_grey', 0, -.125, -.07, .05, .03, .06, .008, 2)
with mk('bin'): lathe('steel', [(0, 0), (.14, 0), (.15, .02), (.155, .48), (.158, .50), (.12, .52), (.11, .515)], n=24); lathe('trash', [(.15, .505), (.165, .50), (.162, .40)], n=18) if 'trash' in MATS else lathe('plast_blk', [(.158, .43), (.166, .50), (.157, .508)], n=18, sharp=60)
with mk('shower'):
    tube('chrome', [(0, 1.05, -.03), (0, 1.05, -.06), (0, 2.08, -.06), (0, 2.12, -.32)], .010, 12, .06); lathe('chrome', [(.012, .05), (.05, .02), (.075, .008), (.075, 0), (0, 0)], 0, 2.05, -.33, 20); rbox('chrome', 0, 1.02, -.05, .22, .05, .055, .02, 3); [cyl('chrome', x, 1.045, -.05, .024, .035, 16, .006, 'x') for x in (-.145, .11)]; box('steel', .28, 1.2, -.07, .24, .006, .10, .001); [tube('steel', [(.16, y, -.12), (.40, y, -.12)], .003, 6) for y in (1.205, 1.24)]; bt = ('plast_white', 'green_paint', 'orange'); [rbox(bt[i], .20 + i * .075, 1.206, -.07, .05, .16 + .02 * i, .035, .012, 2) for i in range(3)]
with mk('radiator'):
    n = 14
    for i in range(n): x = -.42 + i * .0646; rbox('cream_paint', x, .08, 0, .052, .62, .035, .017, 3); rbox('cream_paint', x, .08, .07, .052, .62, .035, .017, 3); [rbox('cream_paint', x, y, .035, .060, .07, .12, .03, 3) for y in (.09, .62)]
    [box('cream_paint', x, 0, .035, .04, .09, .11, .008) for x in (-.42, .42)]; tube('cream_paint', [(.47, .125, .035), (.52, .125, .035), (.52, 0, .035)], .011, 10, .03); cyl('blk_paint', .49, .125, .035, .017, .05, 14, .004)
with mk('hosereel'):
    lathe('red_paint', [(.0, .02), (.30, .02), (.305, .03), (.305, .04), (.12, .05), (.12, .16), (.305, .17), (.305, .18), (.30, .19), (0, .19)], 0, 0, -.20, 32, 'z', 30); q = np.linspace(0, 2 * math.pi * 7, 160); tube('rubber', [((.20 + .025 * ((i // 23) % 3)) * math.cos(a), (.20 + .025 * ((i // 23) % 3)) * math.sin(a), -.15 + .10 * (a / 44)) for i, a in enumerate(q)], .0125, 7, 0); cyl('brass', .22, -.28, -.2, .012, .14, 10, .003); cyl('red_paint', 0, 0, -.03, .05, .04, 14, .004, 'z')

# ------------------------------------------------------------ furniture, clothes, catering
with mk('foldtable'):
    rbox('plast_white', 0, .715, 0, 1.80, .035, .74, .012, 2); [tube('dark_grey', [(x, .715, -.30), (x * 1.02, .01, -.33), (x * 1.02, .01, .33), (x, .715, .30)], .014, 9, .05) for x in (-.72, .72)]; [tube('dark_grey', [(x, .30, -.31), (x * .55, .70, 0)], .009, 7) for x in (-.72, .72)]
def tablecloth(name, w, d, h, m):
    with mk(name):
        box(m, 0, h - .004, 0, w, .006, d, .003); k = int(2 * (w + d) / .03); P = []
        for i in range(k): 
            t = i / k * 2 * (w + d); s = [(t - w / 2, -d / 2), (w / 2, t - w - d / 2), (w / 2 - (t - w - d), d / 2), (-w / 2, d / 2 - (t - 2 * w - d))][0 if t < w else 1 if t < w + d else 2 if t < 2 * w + d else 3]; P.append(s)
        P.append(P[0]); P = np.array(P); c = P / np.maximum(np.linalg.norm(P, axis=1, keepdims=True), .01); V, N, U = [], [], []; rows = 5
        for j in range(rows + 1): y = h - (h - .02) * j / rows; o = (.012 + .03 * j / rows * (.5 + .5 * np.sin(np.arange(k + 1) * .55 + 1.3 * np.sin(np.arange(k + 1) * .13)))); V.append(np.stack([P[:, 0] + c[:, 0] * o, np.full(k + 1, y), P[:, 1] + c[:, 1] * o], 1)); U.append(np.stack([np.arange(k + 1) * .03, np.full(k + 1, y)], 1))
        G = np.array(V); du = np.gradient(G, axis=1); dv = np.gradient(G, axis=0); N = np.cross(dv, du); N /= np.maximum(np.linalg.norm(N, axis=2, keepdims=True), 1e-9); N *= np.sign((N[..., [0, 2]] * c[None]).sum(2, keepdims=True) + 1e-9); q = k + 1; St.geo.add(m, G.reshape(-1, 3), N.reshape(-1, 3), np.array(U).reshape(-1, 2), [[i * q + j, i * q + j + 1, (i + 1) * q + j + 1] for i in range(rows) for j in range(k)] + [[i * q + j, (i + 1) * q + j + 1, (i + 1) * q + j] for i in range(rows) for j in range(k)])
tablecloth('cloth_black', 1.84, .78, .755, 'cloth_blk'); tablecloth('cloth_white', 1.84, .78, .755, 'cloth_white')
TEE = [(-.10, .0), (-.055, -.035), (.055, -.035), (.10, .0), (.215, -.055), (.32, -.23), (.225, -.275), (.195, -.215), (.205, -.70), (-.205, -.70), (-.195, -.215), (-.225, -.275), (-.32, -.23), (-.215, -.055)]
def tee(name, m, pr=None, bend=.02):
    with mk(name):
        for z, s in ((-.012, -1), (.012, 1)):
            tri = tessellate_polygon([[Vector((a, b, 0)) for a, b in TEE]]); V = np.array([(a, b, z * (1 if abs(a) < .2 else .4)) for a, b in TEE]); St.geo.add(m, V, np.tile((0, 0, s), (len(V), 1)), V[:, :2], [list(t) for t in tri])
        n = len(TEE); [quad(m, (*TEE[i], -.012 * (1 if abs(TEE[i][0]) < .2 else .4)), (*TEE[(i + 1) % n], -.012 * (1 if abs(TEE[(i + 1) % n][0]) < .2 else .4)), (*TEE[(i + 1) % n], .012 * (1 if abs(TEE[(i + 1) % n][0]) < .2 else .4)), (*TEE[i], .012 * (1 if abs(TEE[i][0]) < .2 else .4)), (TEE[i][1] - TEE[(i + 1) % n][1], TEE[(i + 1) % n][0] - TEE[i][0], .001)) for i in range(n)]
        if pr: card('papers', pr, (0, -.27, -.0125), (0, 0, -1), .27)
for i, m in enumerate(('cloth_blk', 'cloth_blk', 'cloth_grey', 'cloth_blk', 'cloth_white', 'cloth_blk')): tee('tee%d' % i, m, 'print%d' % i)
tee('shirt_plain', 'cloth_blk'); tee('shirt_grey', 'cloth_grey')
with mk('hanger'): tube('blk_paint', [(-.20, -.06, 0), (0, .02, 0), (.20, -.06, 0), (-.20, -.06, 0)], .004, 6, .02); tube('chrome', [(0, .02, 0), (0, .06, 0), (.025, .085, 0), (0, .11, 0), (-.022, .09, 0)], .002, 6, .02)
with mk('stack_tee'): [rbox('cloth_blk', jit(.004), i * .022, jit(.004), .26, .024, .34, .010, 2) for i in range(7)]
with mk('stack_tee2'): [rbox(['cloth_blk', 'cloth_grey', 'cloth_white'][i // 3], jit(.004), i * .022, jit(.004), .26, .024, .34, .010, 2) for i in range(9)]
with mk('towels'): [rbox('towel_w', jit(.006), i * .045, jit(.006), .30, .047, .40, .02, 3) for i in range(6)]
with mk('towels_b'): [rbox('towel_b', jit(.006), i * .042, jit(.006), .30, .044, .40, .02, 3) for i in range(4)]
def draped(name, m):
    with mk(name): curtain(m, (-.24, -.028), (.24, -.028), -.62, 0, .22, .012, 3, 5); curtain(m, (-.24, .028), (.24, .028), -.48, 0, .24, .012, 5, 5); lathe(m, [(.028, -.24), (.028, .24)], n=10, axis='x', a0=0, a1=180)
draped('towel_hung', 'towel_w'); draped('towel_hung_b', 'towel_b')
with mk('rail'): tube('blk_metal', [(-.75, .06, 0), (-.75, 1.62, 0), (.75, 1.62, 0), (.75, .06, 0)], .014, 10, .08); [(tube('blk_metal', [(x, .06, -.24), (x, .06, .24)], .014, 10), [cyl('rubber', x - .012, .03, z, .03, .024, 12, .004, 'x') for z in (-.24, .24)]) for x in (-.75, .75)]
with mk('gridwall'):
    w, h = 1.0, 2.0; tube('blk_metal', [(-w / 2, .0, 0), (-w / 2, h, 0), (w / 2, h, 0), (w / 2, 0, 0)], .008, 8, .02); [tube('blk_metal', [(-w / 2 + (i + 1) * w / 13, .06, 0), (-w / 2 + (i + 1) * w / 13, h, 0)], .0025, 4, caps=False) for i in range(12)]; [tube('blk_metal', [(-w / 2, .06 + i * .0776, -.004), (w / 2, .06 + i * .0776, -.004)], .0025, 4, caps=False) for i in range(26)]
with mk('mirror_bulbs'):
    box('wood_dark', 0, 0, 0, 1.30, .85, .04, .006); box('mirror', 0, .10, -.021, 1.06, .65, .004, .001)
    for i in range(7): [(cyl('brass', -.54 + i * .18, y, -.036, .020, .016, 14, .003, 'z'), rbox(L('mirror', 2700), -.54 + i * .18, y - .026, -.066, .052, .052, .052, .0259, 4)) for y in (.05, .80) if not (i == 4 and y > .5)]
    [(cyl('brass', x, .05 + i * .1875, -.036, .020, .016, 14, .003, 'z'), rbox(L('mirror', 2700), x, .024 + i * .1875, -.066, .052, .052, .052, .0259, 4)) for x in (-.59, .59) for i in range(5)]; rbox('btl_clear', -.54 + 4 * .18, .774, -.066, .052, .052, .052, .0259, 4)
with mk('urn'):
    lathe('steel', [(0, .02), (.13, .02), (.135, .03), (.135, .42), (.128, .435)], n=28); lathe('steel', [(.137, .43), (.137, .445), (.10, .475), (.02, .485), (0, .485)], n=28); lathe('plast_blk', [(0, .485), (.018, .485), (.022, .51), (0, .52)], n=14); lathe('plast_blk', [(.14, 0), (.142, .035), (.12, .04)], n=28); tube('chrome', [(0, .09, -.13), (0, .09, -.19), (0, .065, -.195)], .010, 10, .02); box('plast_blk', 0, .10, -.185, .014, .05, .014, .003); [rbox('plast_blk', s * .155, .30, 0, .035, .025, .09, .010, 2) for s in (-1, 1)]; box('L.gear.2', .05, .03, -.139, .008, .008, .004, .001)
def chafing(name, food, seed):
    with mk(name):
        [tube('steel', [(sx * .27, 0, sz * .15), (sx * .27, .20, sz * .15)], .006, 7) for sx in (-1, 1) for sz in (-1, 1)]; [tube('steel', [(-.27, .12, s * .15), (.27, .12, s * .15)], .004, 6) for s in (-1, 1)]
        for s in (-1, 1): box('steel', s * .262, .18, 0, .006, .08, .32, .001); box('steel', 0, .18, s * .157, .53, .08, .006, .001); box('steel', 0, .255, s * .165, .56, .006, .03, .001); box('steel', s * .27, .255, 0, .03, .006, .35, .001)
        q = random.Random(seed); m = 13; n = 9; X, Z = np.meshgrid(np.linspace(-.258, .258, m), np.linspace(-.153, .153, n)); Y = .232 + np.array([q.uniform(-.008, .012) for _ in range(m * n)]).reshape(n, m); G = np.stack([X, Y, Z], 2); du = np.gradient(G, axis=1); dv = np.gradient(G, axis=0); N = np.cross(dv, du); N /= np.linalg.norm(N, axis=2, keepdims=True); St.geo.add(food[0], G.reshape(-1, 3), N.reshape(-1, 3), np.stack([X, Z], 2).reshape(-1, 2), [[i * m + j, i * m + j + 1, (i + 1) * m + j + 1] for i in range(n - 1) for j in range(m - 1)] + [[i * m + j, (i + 1) * m + j + 1, (i + 1) * m + j] for i in range(n - 1) for j in range(m - 1)])
        for _ in range(food[2]): s = q.uniform(*food[3]); rbox(food[1] if q.random() < .7 else food[4], q.uniform(-.22, .22), .225 + q.uniform(0, .015), q.uniform(-.12, .12), s, s * .6, s * q.uniform(.6, 1), s * .28, 2, ry=q.uniform(0, 180))
        [cyl('steel', x, .02, 0, .035, .05, 14, .003) for x in (-.13, .13)]; tube('steel', [(.12, .25, -.02), (.2, .34, -.14), (.27, .42, -.22)], .004, 6, .03)
chafing('chafe_dal', ('food_dal', 'food_dal', 40, (.012, .022), 'food_green'), 1); chafing('chafe_chicken', ('food_meat', 'food_meat', 34, (.05, .085), 'food_pie'), 2); chafing('chafe_veg', ('food_pie', 'food_green', 70, (.022, .045), 'food_red'), 3); chafing('chafe_rice', ('food_rice', 'food_rice', 160, (.007, .012), 'food_rice'), 4)
with mk('plates'): [lathe('porcelain', [(0, .002), (.07, 0), (.125, .014), (.13, .018), (.128, .021), (.07, .006), (0, .006)], y=i * .0065, n=26) for i in range(18)]
with mk('plate'): lathe('porcelain', [(0, .002), (.07, 0), (.125, .014), (.13, .018), (.128, .021), (.07, .006), (0, .006)], n=26)
with mk('plate_used'): lathe('porcelain', [(0, .002), (.07, 0), (.125, .014), (.13, .018), (.128, .021), (.07, .006), (0, .006)], n=26); q = random.Random(2); [rbox(q.choice(['food_dal', 'food_rice', 'food_green']), q.uniform(-.05, .05), .005, q.uniform(-.05, .05), .03, .008, .02, .003, 1, ry=q.uniform(0, 90)) for _ in range(9)]; tube('steel', [(-.09, .02, -.03), (.06, .012, .05)], .003, 6); box('steel', .075, .010, .058, .035, .002, .022, .0005, ry=30)
with mk('bowls'): [lathe('porcelain', [(0, 0), (.04, 0), (.07, .035), (.08, .055), (.077, .056), (.038, .006), (0, .005)], y=i * .012, n=22) for i in range(9)]
with mk('cutlery'):
    for k, x in enumerate((-.11, 0, .11)): lathe('steel', [(0, 0), (.045, 0), (.05, .11), (.047, .11), (.043, .004), (0, .004)], x, 0, 0, 18); q = random.Random(k); [box('steel', x + q.uniform(-.025, .025), .03, q.uniform(-.025, .025), .012, q.uniform(.15, .175), .003, .001, ry=q.uniform(0, 180)) for _ in range(11)]
def salad(name, a, b, c):
    with mk(name): lathe('steel', [(0, 0), (.08, 0), (.14, .05), (.17, .10), (.166, .10), (.13, .05), (0, .008)], n=26); q = random.Random(len(name)); [rbox(q.choice([a, a, b, c]), .13 * math.sqrt(q.random()) * math.cos(t), .055 + q.uniform(0, .035), .13 * math.sqrt(q.random()) * math.sin(t), .055, .010, .035, .004, 1, ry=q.uniform(0, 180)) for t in [q.uniform(0, 6.28) for _ in range(75)]]
salad('salad', 'food_green', 'leaf', 'food_red'); salad('bowl_couscous', 'food_rice', 'food_dal', 'food_green')
with mk('tart'): lathe('food_pie', [(0, .02), (.14, .02), (.15, .038), (.155, .04), (.145, 0), (0, 0)][::-1], n=30); [[rbox('food_bread', r * math.cos(t), .02, r * math.sin(t), .05, .009, .022, .004, 1, ry=-math.degrees(t) + 90) for t in np.linspace(0, 6.28, int(r * 130), endpoint=False)] for r in (.12, .08, .04)]
with mk('baguettes'):
    lathe('wood_dark', [(0, 0), (.13, 0), (.16, .20), (.155, .20), (.125, .005), (0, .005)], n=18)
    for i in range(7):
        t = i * .9
        with at(.06 * math.cos(t), .02, .06 * math.sin(t), t * 40, 1, 8): lathe('food_bread', [(0, 0), (.02, .01), (.032, .06), (.034, .3), (.030, .50), (.012, .56), (0, .565)], n=10)
with mk('chips'):
    for i, m in enumerate(('red_paint', 'blue_paint', 'yellow_paint')): rbox(m, -.16 + i * .16, 0, jit(.03), .15, .24, .05, .02, 2, .03, ry=jit(18))
with mk('hummus'): [(cyl('plast_white', x, 0, z, .055, .05, 20, .004), cyl(m, x, .05, z, .050, .003, 20, .001)) for x, z, m in ((-.07, 0, 'food_rice'), (.06, .03, 'food_dal'))]
with mk('waterpack'): [St_put(LIB['pet'], -.17 + i * .067, 0, -.10 + j * .067, i * 37 + j * 91) for i in range(6) for j in range(4)]
with mk('bistro_table'):
    lathe('iron', [(0, .70), (.29, .70), (.30, .705), (.30, .725), (.29, .73), (0, .73)], n=36); tube('iron', [(0, .70, 0), (0, .10, 0)], .022, 12); [tube('iron', [(0, .16, 0), (.12 * math.cos(a), .10, .12 * math.sin(a)), (.26 * math.cos(a), .012, .26 * math.sin(a))], .013, 8, .08) for a in (.5, 2.6, 4.7)]
def bistro(name, m):
    with mk(name):
        for s in (-1, 1): tube('iron', [(s * .19, .0, -.21), (s * .19, .44, .10), (s * .19, .82, .23)], .009, 8, .02); tube('iron', [(s * .17, .0, .24), (s * .17, .44, -.17)], .009, 8)
        [box(m, 0, .445, -.16 + i * .052, .40, .012, .040, .003) for i in range(7)]
        for y, z in ((.62, .165), (.70, .195), (.78, .222)): 
            with at(0, y, z, rx=-20): box(m, 0, 0, 0, .40, .055, .012, .003)
        [tube('iron', [(-.19, y, z), (.19, y, z)], .007, 7) for y, z in ((.44, -.17), (.44, .10), (.10, -.165), (.10, .19))]
bistro('bistro_green', 'green_paint'); bistro('bistro_red', 'red_paint'); bistro('bistro_wood', 'oak')
def cafe(name, m, seat):
    with mk(name):
        [tube(m, [(s * .16, 0, -.18), (s * .165, .45, -.16)], .014, 10) for s in (-1, 1)]; [tube(m, [(s * .17, 0, .22), (s * .165, .45, .17), (s * .17, .86, .24)], .014, 10, .12) for s in (-1, 1)]; tube(m, [(-.17, .84, .238), (-.10, .87, .255), (.10, .87, .255), (.17, .84, .238)], .014, 10, .08); rbox(seat, 0, .44, 0, .39, .035, .39, .016, 3); [tube(m, [(-.16, y, .20), (.16, y, .20)], .010, 8) for y in (.22,)]; [tube(m, [(s * .163, .25, -.17), (s * .167, .25, .20)], .010, 8) for s in (-1, 1)]; rbox(m, 0, .60, .208, .32, .10, .016, .007, 2)
cafe('chair_cafe', 'wood_dark', 'wood_dark'); cafe('chair_cafe2', 'oak', 'leather_brown'); cafe('chair_cafe3', 'green_paint', 'oak')
def rtable(name, w, d, top, leg='blk_metal'):
    with mk(name): box(top, 0, .725, 0, w, .035, d, .005); [(tube(leg, [(x, .725, 0), (x, .02, 0)], .028, 14), box(leg, x, 0, 0, .42 if w < 1 else .07, .02, .07 if w < 1 else d * .8, .006), box(leg, x, 0, 0, .07, .02, .42 if w < 1 else d * .8, .006)) for x in ([0] if w < 1 else [-w * .36, w * .36])]
rtable('table2', .70, .70, 'wood_counter'); rtable('table4', 1.30, .75, 'wood_counter'); rtable('table_long', 2.2, .85, 'planks')
with mk('parasol'):
    tube('white_paint', [(0, .1, 0), (0, 2.5, 0)], .022, 12); cyl('conc', 0, 0, 0, .26, .09, 28, .012); n = 8
    for i in range(n): a, b = [2 * math.pi * k / n for k in (i, i + 1)]; P = [(0, 2.52, 0), (1.25 * math.cos(a), 2.12, 1.25 * math.sin(a)), (1.25 * math.cos(b), 2.12, 1.25 * math.sin(b))]; nn = np.cross(np.array(P[2]) - P[0], np.array(P[1]) - P[0]); nn = nn if nn[1] > 0 else -nn; St.geo.add('cloth_red' if 'cloth_red' in MATS else 'cream_paint', P, [nn] * 3, [(0, 0), (0, 1.3), (1, 1.3)], [[0, 1, 2]]); St.geo.add('cream_paint', P, [-nn] * 3, [(0, 0), (0, 1.3), (1, 1.3)], [[0, 1, 2]]); quad('cream_paint', P[1], P[2], (P[2][0], 1.97, P[2][2]), (P[1][0], 1.97, P[1][2]), (math.cos((a + b) / 2), 0, math.sin((a + b) / 2))); tube('oak', [(0, 2.44, 0), (P[1][0] * .98, 2.10, P[1][2] * .98)], .008, 5)
with mk('parasol_shut'): tube('white_paint', [(0, .1, 0), (0, 2.75, 0)], .022, 12); cyl('conc', 0, 0, 0, .26, .09, 28, .012); lathe('cloth_grey', [(.03, 1.05), (.10, 1.08), (.13, 1.25), (.09, 1.7), (.07, 2.4), (.03, 2.72), (0, 2.74)], n=16); tube('blk_paint', [(.115 * math.cos(a), 1.5, .115 * math.sin(a)) for a in np.linspace(0, 6.28, 17)], .006, 5, 0)
with mk('heater'): cyl('dark_grey', 0, 0, 0, .23, .75, 24, .02); tube('steel', [(0, .75, 0), (0, 1.95, 0)], .025, 12); lathe('steel', [(.06, 1.93), (.085, 1.95), (.085, 2.15), (.06, 2.16)], n=20); lathe('steel', [(0, 2.27), (.20, 2.25), (.40, 2.20), (.40, 2.195), (.20, 2.235), (0, 2.25)], n=28)
with mk('ashbin'): cyl('steel', 0, 0, 0, .13, .68, 24, .008); lathe('steel', [(.13, .68), (.135, .70), (.12, .70), (.115, .66), (0, .66)], n=24); lathe('soil', [(0, .675), (.114, .67)][::-1], n=20); [tube('wax', [(x, .672, z), (x + dx, .69, z + dz)], .004, 5) for x, z, dx, dz in ((.03, .02, .02, .01), (-.04, .05, .01, .02), (.0, -.06, -.02, 0), (.07, -.03, 0, .02), (-.07, -.02, .01, -.01), (.05, .07, .01, .01))]
with mk('stool_bar'): lathe('leather_blk', [(0, .74), (.16, .74), (.175, .755), (.175, .78), (.16, .80), (0, .805)], n=26); tube('blk_metal', [(0, .74, 0), (0, .02, 0)], .025, 12); lathe('blk_metal', [(0, 0), (.20, 0), (.20, .012), (.05, .03), (0, .03)], n=28); tube('chrome', [(.15 * math.cos(a), .30, .15 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 25)], .009, 8, 0); [tube('chrome', [(.02 * math.cos(a), .30, .02 * math.sin(a)), (.15 * math.cos(a), .30, .15 * math.sin(a))], .007, 6) for a in (0, 2.09, 4.19)]
# kitchen
with mk('kit_table'): box('steel', 0, .86, 0, 1.4, .04, .7, .004); box('steel', 0, .90, .34, 1.4, .10, .015, .003); box('steel', 0, .18, 0, 1.36, .025, .66, .003); [tube('steel', [(sx * .66, 0, sz * .31), (sx * .66, .86, sz * .31)], .019, 10) for sx in (-1, 1) for sz in (-1, 1)]
with mk('range'):
    box('steel', 0, .12, 0, .90, .76, .75, .006); box('blk_metal', 0, .17, -.378, .78, .45, .01, .004); tube('steel', [(-.33, .60, -.38), (-.33, .60, -.42), (.33, .60, -.42), (.33, .60, -.38)], .010, 8, .02); [cyl('plast_blk', -.36 + i * .144, .78, -.395, .022, .022, 16, .004, 'z') for i in range(6)]; box('blk_metal', 0, .88, 0, .86, .02, .70, .004); [box('iron', 0, .905, -.33 + k * .11, .80, .02, .012, .002) for k in range(7)]; [cyl('iron', x, .90, z, .05, .02, 18, .004) for x in (-.21, .21) for z in (-.17, .17)]; box('steel', 0, .88, .37, .90, .30, .02, .003); [tube('steel', [(sx * .40, 0, sz * .33), (sx * .40, .12, sz * .33)], .02, 10) for sx in (-1, 1) for sz in (-1, 1)]
with mk('hood'):
    V = [(-1.1, 0, -.45), (1.1, 0, -.45), (1.1, 0, .45), (-1.1, 0, .45), (-.8, .5, 0), (.8, .5, 0), (.8, .5, .45), (-.8, .5, .45)]; [quad('steel', *[V[i] for i in f], n) for f, n in (((0, 1, 5, 4), (0, .6, -1)), ((1, 2, 6, 5), (1, .6, 0)), ((3, 0, 4, 7), (-1, .6, 0)))]; box('steel', 0, -.06, -.45, 2.2, .06, .015, .002); [box('steel', s * 1.1, -.06, 0, .015, .06, .9, .002) for s in (-1, 1)]; [quad('galva', (x, .02, -.42), (x + .48, .02, -.42), (x + .48, .22, .40), (x, .22, .40), (0, -1, .1)) for x in (-1.0, -.5, 0, .5)]; box('steel', 0, .5, .22, .5, .9, .44, .004)
with mk('fridge_steel'): box('steel', 0, .1, 0, 1.3, 1.9, .75, .008); [(box('steel', s * .325, .14, -.385, .63, 1.80, .03, .006), tube('steel', [(s * .06, .85, -.40), (s * .06, .85, -.44), (s * .06, 1.25, -.44), (s * .06, 1.25, -.40)], .010, 8, .01)) for s in (-1, 1)]; [cyl('dark_grey', sx * .6, 0, sz * .32, .025, .1, 10) for sx in (-1, 1) for sz in (-1, 1)]
with mk('pan'): lathe('iron', [(0, 0), (.11, 0), (.14, .045), (.137, .045), (.108, .004), (0, .004)], n=24); tube('iron', [(.13, .035, 0), (.20, .055, 0), (.36, .06, 0)], .009, 8, .05)
with mk('stockpot'): lathe('steel', [(0, 0), (.17, 0), (.175, .008), (.175, .26), (.18, .265), (.17, .262), (.168, .01), (0, .008)], n=28); lathe('food_soup', [(0, .19), (.168, .19)][::-1], n=24); [tube('steel', [(s * .172, .21, -.04), (s * .21, .21, -.04), (s * .21, .21, .04), (s * .172, .21, .04)], .006, 7, .02) for s in (-1, 1)]
# small stuff for the walls
with mk('switch'): rbox('plast_white', 0, -.04, 0, .08, .08, .012, .004, 2); rbox('plast_white', 0, -.026, -.007, .042, .052, .008, .003, 2)
with mk('vent'): box('white_paint', 0, -.15, 0, .30, .30, .02, .004); [box('dark_grey', 0, -.12 + i * .03, -.011, .24, .010, .004, .001) for i in range(8)]
with mk('breaker'): box('grey_paint', 0, 0, 0, .55, .80, .20, .008); box('grey_paint', 0, .02, -.105, .51, .76, .012, .004); cyl('chrome', .2, .4, -.118, .016, .012, 14, .002, 'z'); card('papers', 'p_volt', (0, .6, -.111), (0, 0, -1), .12)
with mk('washer'): rbox('white_paint', 0, .01, 0, .60, .85, .58, .015, 3); lathe('chrome', [(.13, 0), (.19, 0), (.195, .02), (.17, .035), (.13, .02)], 0, .42, -.325, 32, 'z'); lathe('glass_dirty', [(.13, 0), (.08, .05), (0, .06)][::-1], 0, .42, -.30, 24, 'z'); lathe('dark_grey', [(0, 0), (.135, 0)], 0, .42, -.292, 24, 'z'); box('plast_white', -.16, .75, -.292, .18, .07, .012, .004); cyl('plast_white', .05, .785, -.31, .024, .022, 18, .004, 'z'); q = ATLAS['glow']['lcd']
with mk('chairs_stacked'): [St_put(LIB['chair_cafe'], 0, i * .065, i * .03) for i in range(4)]
with mk('cablerun'): q = random.Random(4); [tube('rubber', [(-1.0, .006, q.uniform(-.05, .05)), *[(x, .006, q.uniform(-.07, .07)) for x in (-.6, -.2, .2, .6)], (1.0, .006, q.uniform(-.05, .05))], r, 6, .3) for r in (.005, .0045, .006, .004)]; [box('tape_b', x, .010, 0, .10, .004, .24, .001) for x in (-.7, .1, .8)]
with mk('ramp'): V = [(-.45, 0, -.25), (-.45, .055, -.12), (-.45, .055, .12), (-.45, 0, .25)]; W = [(.45, b, c) for _, b, c in V]; [quad(m, V[i], W[i], W[i + 1], V[i + 1], n) for i, m, n in ((0, 'rubber', (0, 1, -.4)), (1, 'yellow_paint', (0, 1, 0)), (2, 'rubber', (0, 1, .4)))]; [quad('rubber', *(Q[i] for i in (0, 1, 2, 3)), (s, 0, 0)) for Q, s in ((V, -1), (W, 1))]
with mk('stepladder'):
    for s in (-1, 1): 
        with at(s * .22, 0, -.02, rx=14): box('alu', 0, 0, -.30, .025, 1.75, .06, .003)
        with at(s * .20, 0, .02, rx=-14): box('alu', 0, 0, .34, .025, 1.70, .04, .003)
    [box('alu', 0, .27 * (i + 1), -.31 + .27 * (i + 1) * .25, .42, .02, .08, .002) for i in range(5)]; box('red_paint', 0, 1.68, .10, .46, .03, .26, .005)
with mk('water_tap'): tube('water', [(0, .062, -.12), (0, -.13, -.125)], .0045, 8)
with mk('water_shower'):
    q = random.Random(1)
    for i in range(46): a = q.uniform(0, 6.28); r0 = q.uniform(0, .07); tube('water', [(r0 * math.cos(a), 2.05, -.33 + r0 * math.sin(a)), (r0 * 2.6 * math.cos(a), q.uniform(.1, .9), -.36 + r0 * 2.6 * math.sin(a))], .0012, 4, caps=False)
PARTS_OF['parts'] = list(dict.fromkeys(BUILT)); finish(True)
n = 0
for k in PARTS_OF['parts']:
    lo, hi = LIB[k].bounds(); f = .85 / max(hi - lo); o = bpy.data.objects.new('show_' + k, pmesh(k)); show(o, T((n % 16) * 1.1, 0, (n // 16) * 1.25 - 90, 0, f) @ T(-(lo[0] + hi[0]) / 2, -lo[1], -(lo[2] + hi[2]) / 2)); n += 1
    if n % 16 == 0: redraw()
rows = -(-n // 16); snap('parts0', (8.2, 9.5, -90 + rows * .31 - 9.5), (8.2, 0, -90 + rows * .31 - .8), 32, 1800, 1000); snap('parts1', (8.2, 9.5, -90 + rows * .94 - 9.5), (8.2, 0, -90 + rows * .94 - .8), 32, 1800, 1000)
print(n, 'parts')
