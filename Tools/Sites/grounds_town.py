"""What every street of the second leg needs, in one line each: ground, both ends, people's places, parked cars. The towns themselves stay in their own files."""
from grounds_city import *
dirt = lambda w=.3, much=1.7, less=.55, d0=.15: (lambda x, z: (np.clip(nz(x, z, w, w, 4) * much - less, 0, 1), np.clip(d0 + .5 * nz(x, z, .6, .6, 6), 0, 1), 0 * x, 0 * x + 1))
def street(ZF=-10.4, pave='g_slabs', m='road', gut='gutter', near=(0,), farw=None, far=True, x=62, strip=None):
    """the road and both pavements"""
    road(-x, x, m=m, gut=gut); pavement(-x, x, -1.86, 0, pave, walls=near)
    if far: pavement(-x, x, ZF, -7.64, pave, walls=farw or (ZF,))
    if strip: p = P('strip', 'ground', 'Ground', False); grid(p, -x, x, -1.84, -1.2, .004, strip, .8, .3, foot((-9,), .5)); far and grid(p, -x, x, -8.5, -7.68, .004, strip, .8, .3, foot((-20,), .5)); p.done(draw=False)
def ground(name, x0, x1, z0, z1, m='g_setts', y=.002, d=None, dx=.8, dz=.8, hold=True):
    p = P(name, 'ground', 'Ground', False); [grid(p, *q, y, m, dx, dz, d or dirt()) for q in cut(x0, x1, z0, z1)]; hold and solid(x0, x1, -.5, y, z0, z1, 1); p.done(draw=False)
def ends(style, ZF=-10.4, tops=(12, 16), x=62, w=11, seed=3, m='road', west=True, east=True, zn=60, zs=-60):
    """a street across each end with houses behind it, the corners of our own rows, air at the edge of the world"""
    for sd, on in ((-1, west), (1, east)):
        if not on: continue
        a, b = sorted((sd * x, sd * (x + w))); cross(a, b, m=m); far_row('end%d' % sd, *facex(zs, zn, sd * (x + w), -sd), style, seed + sd, 'far_e%d' % sd, tops); s = ST[style]['deep'] + .4
        [far_row('cor%d_%d' % (sd, k), *facex(p0, p1, sd * x, sd), style, seed * 5 + k + sd, 'far_e%d' % sd, tops) for k, (p0, p1) in enumerate(((s, zn), (zs, ZF - s))) if p1 - p0 > 3]
        closed(a, b, 21.8, 22); closed(a, b, -22, -21.8)
def places(street_=(), court=(), corner=(), bakery=()):
    for x, z, a, q in street_: spot('street', x, z, a, q)
    for t in court: spot('court', t[0], t[1], t[2], t[3] if len(t) > 3 else 'stand', t[4] if len(t) > 4 else '')
    for x, z, a, q in corner: spot('corner', x, z, a, q)
    for x, z, a, q in bakery: spot('bakery', x, z, a, q)
STREET = ((-8.6, -1.0, 170, 'stand'), (-4.2, -1.0, 150, 'stand'), (-3.4, -1.4, 20, 'stand'), (-12, -.42, 180, 'lean'), (-18.4, -.8, 180, 'stand'), (-24.6, -.8, 90, 'stand'), (-25.8, -.9, -70, 'stand'), (19.6, -.9, -90, 'stand'))
def cars(rows, z=-3.05, seed=2):
    r = random.Random(seed)
    for k, x, c, pl, a in rows: car_at(k, x, z, c, pl, a + r.uniform(-1.2, 1.2))
def plants(L, y=.33, k='02', s=.9):
    """boxes with something green in them"""
    [put('v:planter_box_01_0', x, 0, z, a) for x, z, a in L]; [put('v:shrub_%s_%d' % (k, i % 4), x + (q if a % 180 == 0 else 0), y, z + (q if a % 180 else 0), i * 50, s) for i, (x, z, a, q) in enumerate([(x, z, a, q) for x, z, a in L for q in (-.3, 0, .3)])]
def bins(L): [put(n, x, 0, z, a) for n, x, z, a in L]
def seats(tables, z, kind='v:bistro_green', r=None, dz=0):
    """little round tables with two chairs each"""
    for i, x in enumerate(tables): zz = z + (.12 if i % 2 else -.05); put('cafetable', x, 0, zz); put(kind, x - .62, 0, zz + .08, 90 + i * 7 % 15); put(kind, x + .62, 0, zz - .06, -90 + i * 11 % 17)
def bulbs(name, L, lights=(), lumen=230):
    p = P(name, 'bulbs', shadow=False); [fairy(p, *q) for q in L]; p.done(); [light(name + str(i), *q, lumen, (1, .64, .34), 8, night=True) for i, q in enumerate(lights)]
def notes(name, L, block='signs'):
    """prints on walls: (print, x, y, z, ry, size, lit?)"""
    p = P(name, block); [sign(p, q[0], T(*q[1:4]) @ R('y', q[4]), q[5] if len(q) > 5 else 1, len(q) > 6 and q[6]) for q in L]; p.done(draw=False)
def spanlamps(xs, ZF, z=-4.9, y=8.3, near=2, **k):
    [lamp('lampspan', x, z, 0, shadow=i < near, **k) for i, x in enumerate(xs)]; p = P('wires', 'wires', shadow=False); [wires(p, (x, y, -.02), (x, y, ZF + .02), y - 6.85, .008, 12) for x in xs]; p.done()
def outline(name, M, L, D, h, wm, wc, hs=(), hood=None): pass
def condo(name, M, L, floors, seed, wc=(.78, .66, .50), wm='g_stucco3', awn=((.50, .20, .08), (.10, .24, .16), (.70, .48, .14)), gf=3.6, fh=3.05, D=11., shop=None, block=None, rail=True):
    """a block of flats of the sixties: every flat a long balcony, every balcony a blind of its own"""
    p = P('c_' + name, block or 'condo'); h = H(p, M, seed); r = h.r; bay = 4.6; n = max(1, int(L / bay)); b = L / n; top = gf + floors * fh; holes = []
    for k in range(floors):
        y = gf + k * fh
        for i in range(n): x = b * i; holes += [(x + .5, x + 2.3, y + .12, y + 2.42), (x + 3.0, x + 4.1, y + .95, y + 2.42)]
    h.wall(0, L, gf, top, wm, holes, col=wc)
    for a, c, y, y1 in holes: h.win((a + c) / 2, y, c - a, y1 - y, 'tilt', (.86, .85, .80), .14, wm, wc, None if y1 - y > 2 else 'g_trim', pane='g_pane_busy' if seed % 2 else 'g_pane', shut=r.choice((0, 0, .15, .4, .7, 1)), shc=r.choice(((.42, .30, .18), (.62, .60, .54), (.20, .28, .22))))
    with h.at():
        for k in range(floors):
            y = gf + k * fh
            for i in range(n):
                x0, x1 = b * i + .22, b * (i + 1) - .34; xm = (x0 + x1) / 2; w = x1 - x0; p.box((xm, y - .10, .70), (w, .20, 1.44), 'g_trim', col=(.80, .78, .72)); q = seed % 3
                if q == 0 or not rail: p.box((xm, y + .5, 1.40), (w, 1.0, .06), wm, col=c3(wc, 1.05))
                else: [p.box((xm, y + v, 1.40), (w, .035, .035), 'ironwork') for v in (.35, .7, 1.05)]; [p.box((x, y + .55, 1.40), (.02, 1.0, .02), 'ironwork') for x in np.arange(x0 + .1, x1, .22)]
                [p.box((x, y + .5, .72), (.04, 1.0, 1.36), 'g_paint', col=c3(wc, .9)) for x in (x0 + .02, x1 - .02)]
                t = r.random()
                if t < .55: c = r.choice(awn); dr = r.uniform(.5, 1.15); p.quad((x0, y + 2.72, .06), (x1, y + 2.72, .06), (x1, y + 2.72 - dr, 1.45), (x0, y + 2.72 - dr, 1.45), 'g_cloth', both=True, col=c3(c, r.uniform(.8, 1.1))); p.quad((x0, y + 2.72 - dr, 1.45), (x1, y + 2.72 - dr, 1.45), (x1, y + 2.5 - dr, 1.46), (x0, y + 2.5 - dr, 1.46), 'g_cloth', both=True, col=c3(c, .8))
                if t > .4: [p.box((x0 + .5 + .42 * j, y + .16, 1.2), (.26, .30, .24), 'claypot') for j in range(r.randint(1, 4))]; [p.box((x0 + .5 + .42 * j, y + .50, 1.2), (.34, .5, .30), 'g_paint', col=(.03, .07, .03), rot=R('y', 30 * j)) for j in range(2)]
                if t > .72: [p.quad((x0 + 1.9 + .55 * j, y + 1.25, 1.2), (x0 + 2.35 + .55 * j, y + 1.25, 1.2), (x0 + 2.35 + .55 * j, y + .5, 1.2), (x0 + 1.9 + .55 * j, y + .5, 1.2), 'g_cloth', both=True, col=r.choice(((.6, .6, .58), (.4, .08, .06), (.08, .16, .34)))) for j in range(r.randint(1, 3))]
                if t < .12: p.box((x1 - .5, y + 2.2, .18), (.8, .55, .28), 'g_paint', col=(.62, .62, .6))
        p.box((L / 2, top + .1, .5), (L + .2, .24, 1.9), 'g_trim', col=(.72, .70, .64))
    gh = []; xs = [b * i for i in range(n)]
    for i, x in enumerate(xs):
        s_ = (shop or {}).get(i)
        if s_: gh.append((x + .3, x + b - .3, 0, 2.6)); shopfront(h, x + .3, x + b - .3, 2.6, s_.get('col', (.10, .03, .02)), s_.get('sign'), lit=True, shut=s_.get('shut', False), awn=s_.get('awn'), pane=s_.get('pane', 'g_pane_cafe'), door=x + b - .9)
        elif i % 3 == 1: gh.append((x + b / 2 - .8, x + b / 2 + .8, 0, 2.4)); h.door(x + b / 2, 1.6, 2.4, 'glass', (.12, .12, .12))
        else: gh.append((x + .8, x + b - .8, .1, 2.3)); h.__class__.slats(h, 0, 0, 0, 0, 0) if False else None
    h.wall(0, L, 0, gf, wm, gh, col=c3(wc, .82))
    with h.at(): [h.slats(a, c, y, y1, -.10, r.choice(((.30, .30, .28), (.10, .16, .12), (.34, .22, .12))), .10) for a, c, y, y1 in gh if y > 0]; [p.quad((a, .1, -.1), (a, .1, 0), (a, y1, 0), (a, y1, -.1), wm, both=True, col=c3(wc, .7)) for a, c, y, y1 in gh]; p.quad((0, .003, -.4), (0, .003, .01), (L, .003, .01), (L, .003, -.4), 'g_conc', both=True, col=(.5, .5, .5))
    h.roof(L, top + .2, 'flat', D, 0, gm=wm, gc=c3(wc, .8), chim=0); c = M @ A((L / 2, 0, -.3, 1)); ry = math.degrees(math.atan2(M[0, 2], M[2, 2])); G.solids.append(dict(c=[round(float(c[0]), 3), 6, round(float(c[2]), 3)], s=[round(L, 3), 12, .6], ry=round(ry, 1), g=0)); p.done(draw=r.random() < .5); return top
def pipesong(name, M, L, h_=12):
    """drainpipes that end in funnels: when it rains the wall plays a tune"""
    p = P(name, 'yard'); r = rr(9); z0 = .09
    with p.at(M):
        for i in range(9):
            x = .7 + i * (L - 1.4) / 8; y = h_ - .3 - (i * 37 % 5) * .5; p.lathe([(.05, -.34), (.07, -.22), (.30, .02), (.32, .03), (.29, .01), (.05, -.2)], 'zincw', 14, T(x, y, z0 + .30), both=True); xs = x; pts = [(x, y - .3, z0 + .30), (x, y - .6, z0 + .02)]
            for k in range(3): yy = y - 1.4 - k * 2.4 - (i % 3) * .4; dx = (.75 if (i + k) % 2 else -.75); nx_ = min(max(xs + dx, .3), L - .3); yy > 1.4 and pts.extend([(xs, yy, z0 + .02), (nx_, yy - .55, z0 + .02)]); xs = nx_ if yy > 1.4 else xs
            pts.append((xs, .9 + (i % 4) * .25, z0 + .02)); p.tube(pts, .055, 'zincw', 8); xb, yb = xs, .9 + (i % 4) * .25; p.lathe([(.05, .02), (.09, -.10), (.24, -.26), (.27, -.27), (.22, -.24), (.04, 0)], 'zincw' if i % 2 else 'g_paint', 14, T(xb, yb, z0 + .08) @ R('x', -38), both=True, col=(.50, .36, .06)); [p.box((x + 0, y - .5 - q, z0 - .02), (.16, .03, .06), 'g_galva') for q in (.2,)]
    p.done()

def tramway(ZF, zs=(-9.1, -12.0), m='g_setts', pave='g_slabs', x=62, edge=-13.4, wire=True, gauge=1.435, far=140, masts=None, houses=True):
    """two tracks beside the road, the pavement behind them, wires from wall to wall. Our own trams run on them: trams()"""
    p = P('tracks', 'ground', 'Ground', False); d = wet((-7.6, edge - .2), .8); grid(p, -x, x, edge, -7.64, -.06, m, 1, .6, d); [grid(p, a, b, edge, -7.64, -.06, m, 4, 2, d) for a, b in ((-far, -x), (x, far))]; [rails(p, (-far, z), (far, z), gauge, -.052) for z in zs]; grid(p, -x, x, ZF, edge, 0, pave, 1, .6, foot((ZF,))); p.done(); solid(-x, x, -.5, -.06, edge, -7.5, 1); solid(-x, x, -.5, 0, ZF, edge + .02, 1); kerbs(-x, x, edge - .01, -1)
    if wire: p = P('wires', 'wires', shadow=False); [wires(p, (-far, 5.7, z), (far, 5.7, z), .1, .009, 14) for z in zs]; [(wires(p, (q, 7.2, -.05), (q, 7.1, ZF + .05), .55, .008), [wires(p, (q, 6.68, z), (q, 5.72, z), 0, .007, 2) for z in zs]) for q in (masts or range(-55, 62, 16))]; p.done()
def trams(kinds, zs=(-9.1, -12.0), y=-.05, far=140, n=4, stop=(.5, .5), every=(110, 140), first=(12, 65), speed=9, wait=14):
    for i, (c, z) in enumerate(zip(kinds, zs)): s = -1 if i % 2 else 1; tram('tram%d' % (i + 1), -s * far, z, None, c, every[i], first[i], speed, y, stop[i], wait, n, 'x', x1=s * far); G.movers[-1]['way'] = [dict(v=[-s * float(far), y, z]), dict(v=[s * float(far), y, z])]
def mosaic(x0, x1, z0, z1, y=.006, step=.62):
    """little black and white stones: a chain of diamonds between two lines"""
    p = P('mosaic%d_%d' % (x0, z0 * 10), 'ground', 'Ground', False); k = dict(col=(.10, .10, .11)); m = (z0 + z1) / 2; h = (z1 - z0) / 2 - .32
    [p.box(((x0 + x1) / 2, y - .004, z), (x1 - x0, .008, .10), 'g_trim', **k) for z in (z0 + .22, z1 - .22)]
    for i, x in enumerate(np.arange(x0 + step / 2, x1, step)): w, d = (.24, h) if i % 2 == 0 else (.09, .10); p.quad((x, y, m - d), (x - w, y, m), (x, y, m + d), (x + w, y, m), 'g_trim', both=True, **k)
    p.done(draw=False)
@maker
def palm(p, seed='0'):
    """a fan of leaves on a rough stem"""
    r = rr(int(seed) + 3); H_ = r.uniform(6.5, 9); p.tube([(0, -.1, 0), (.08, H_ * .35, .05), (.16, H_ * .7, .02), (.12, H_, 0)], [.24, .19, .17, .20], 'g_barkd', 9); [p.lathe([(.20, -.04), (.25, .03), (.19, .06)], 'g_barkd', 9, T(.08 + .06 * i / 14, .5 + i * (H_ - .8) / 14, .03)) for i in range(15)]
    for i in range(30):
        a = i * 2.4; up = 1.15 - 1.9 * (i / 30); L = r.uniform(2.1, 2.8); pts = []; d = A((math.cos(a), 0, math.sin(a)))
        for k in range(7): t = k / 6; pts.append(A((.12, H_ + .05, 0)) + d * L * t * math.cos(up * .8) + A((0, L * (math.sin(up) * t - .85 * t * t), 0)))
        sd = A((-d[2], 0, d[0])); c = (.10 + .05 * r.random(), .20 + .06 * r.random(), .05); w = lambda t: .34 * math.sin(math.pi * min(1, .12 + t * .95)) ** .7
        [p.quad(pts[k], pts[k + 1], pts[k + 1] + sd * s * w((k + 1) / 6) - A((0, .16, 0)), pts[k] + sd * s * w(k / 6) - A((0, .16 * (k > 0), 0)), 'g_needle', both=True, col=c if (k % 2) else c3(c, .8)) for k in range(6) for s in (-1, 1)]
    p.sol = [(-.22, .22, 0, 3, -.22, .22)]
@maker
def umbrella(p, seed='0'):
    """an umbrella pine: a bare stem, a flat cloud"""
    r = rr(int(seed) + 11); H_ = r.uniform(9, 12); p.tube([(0, -.1, 0), (.15, H_ * .4, .1), (-.1, H_ * .74, 0)], [.24, .18, .13], 'g_barkd', 8)
    for i in range(9): a = i * .698; e = (math.cos(a) * r.uniform(1.6, 3.2), H_ * r.uniform(.90, .98), math.sin(a) * r.uniform(1.6, 3.2)); p.tube([(-.1, H_ * .72, 0), (e[0] * .5, H_ * .82, e[2] * .5), e], [.09, .06, .03], 'g_barkd', 5)
    for i in range(38): a = i * 2.4; q = 3.3 * math.sqrt((i + .5) / 38); x, z = math.cos(a) * q, math.sin(a) * q; y = H_ * .98 + .9 * (1 - (q / 3.4) ** 2); w = r.uniform(.6, .95); C = [[(x + math.cos(b) * w * (1 if j % 2 else .7), y - .22 - .12 * (j % 2), z + math.sin(b) * w * (1 if j % 2 else .7)) for j, b in enumerate(np.linspace(0, 6.283, 12, endpoint=False))], [(x + math.cos(b) * w * .45, y + .42, z + math.sin(b) * w * .45) for b in np.linspace(0, 6.283, 12, endpoint=False)], [(x + math.cos(b) * .05, y + .62, z + math.sin(b) * .05) for b in np.linspace(0, 6.283, 12, endpoint=False)]]; p.ring(C, 'g_needle', col=(r.uniform(.7, 1.1),) * 3, both=True)
    p.sol = [(-.25, .25, 0, 3, -.25, .25)]
def onward(style, sd, ZF=-10.4, tops=(12, 16), x=62, w=11, L=110, up=0., seed=3, m='road', shut=True, step=13, zb=2, zf=None, pave='g_slabs', close=False, zn=60):
    """the end of the street where it goes on past the crossing, uphill if it likes. sd: which end"""
    a, b = sorted((sd * x, sd * (x + w))); cross(a, b, m=m); X = sd * (x + w); zf = ZF - 1.6 if zf is None else zf; e = sorted((X, X + sd * L)); y = lambda U, Z: np.abs(U - X) * up - .1 * (1 if up == 0 else np.clip(1 - np.abs(U - X) / 6, 0, 1)); s = ST[style]['deep'] + .4
    p = P('on%d' % sd, 'ground', 'Ground', False); grid(p, e[0], e[1], -7.5, -2, y, m, 3, 1.4, wet((-7.5, -2))); [grid(p, e[0], e[1], z0, z1, lambda U, Z: y(U, Z) + .12, pave, 3, 1.2, foot((zb, zf))) for z0, z1 in ((-2, zb), (zf, -7.5))]; p.done(draw=False)
    [far_row('ons%d_%d' % (sd, k), *facex(z0, z1, X, -sd), style, seed + 7 * k + sd, 'far_o%d' % sd, tops) for k, (z0, z1) in enumerate(((zb, zn), (-60, zf)))]; [far_row('onc%d_%d' % (sd, k), *facex(z0, z1, sd * x, sd), style, seed * 5 + k + sd, 'far_o%d' % sd, tops) for k, (z0, z1) in enumerate(((s, zn), (-60, ZF - s))) if z1 - z0 > 3]
    p = P('onh%d' % sd, 'far_o%d' % sd, 'Prop', False); q = rr(seed + sd); S = ST[style]; k0 = 9.6
    for z, side in ((zb, 1), (zf, -1)):
        t = k0
        while t < L - 6: g = q.uniform(*S['w']); g = min(g, L - t); x0, x1 = sorted((X + sd * t, X + sd * (t + g))); M, l_ = face(x0, x1, z, side); far_house(p, M @ T(0, up * t - .2, 0), l_, q.uniform(*tops) + up * g, S['wall'], c3(q.choice(S['cols']), .95), int(t * 3 + z), rise=S['rise'], rm=q.choice(S['rm']), deep=S['deep']); t += g
    p.done(draw=False); [closed(a, b, *q_) for q_ in ((21.8, 22), (-22, -21.8))]; closed(min(X, X + sd * .2), max(X, X + sd * .2), -22, 22)
    if close: far_row('onz%d' % sd, *facex(-24, 14, X + sd * L, -sd), style, seed + 33, 'far_o%d' % sd, tops)
def tvtower(x, z, h=216):
    """three tubes with boxes between them, and something crawling up"""
    p = P('tv', 'far', 'Prop', False); [p.cyl((x + dx, 0, z + dz), (x + dx, h_ * h / 216, z + dz), 3.6, 'g_far', seg=12, col=(.52, .54, .56)) for dx, dz, h_ in ((0, 7, 134), (6, -4, 134), (-6, -4, 168))]; p.cyl((x - 6, 168 * h / 216, z - 4), (x - 6, h, z - 4), 1.3, 'g_far', .5, 8, col=(.7, .2, .16)); [p.box((x, y, z), (26, 9, 24), 'g_far', col=(.44, .47, .50)) for y in (62, 84, 106)]
    for i, (dy, dz) in enumerate(((30, 9), (46, -1), (72, 10), (96, -2), (118, 8), (128, -5))): p.lathe([(.01, 0), (1.3, .6), (1.6, 1.8), (1.2, 3.2), (.6, 3.6), (1.1, 4.2), (1.1, 5.2), (.01, 5.9)], 'g_far', 8, T(x + 4.6 + (i % 2) * 3.6, dy, z + dz * .8), col=(.07, .07, .07))
    p.done(draw=False)
@maker
def stand(p, s_='s_wurst', m_='m_wurst', c='r'):
    """a food stand of sheet metal with a big lit hatch to -z, 4 m wide"""
    q = dict(col=dict(r=(.46, .05, .04), g=(.05, .20, .12), y=(.60, .42, .05), b=(.05, .14, .32), w=(.62, .60, .56), n=(.20, .10, .05))[c]); p.box((0, .55, .9), (4.0, 1.1, 2.3), 'g_paint', **q); p.box((0, .56, -.262), (3.9, .10, .012), 'g_paint', col=(.7, .7, .66)); [p.box((sx * 1.93, 1.75, .9), (.14, 1.4, 2.3), 'g_paint', **q) for sx in (-1, 1)]; p.box((0, 1.75, 2.0), (4.0, 1.4, .1), 'g_paint', **q); p.box((0, 2.55, .85), (4.3, .22, 2.8), 'g_paint', col=(.55, .55, .52))
    p.quad((1.86, 1.12, .12), (-1.86, 1.12, .12), (-1.86, 2.42, .12), (1.86, 2.42, .12), 'g_pane_cafe', uv=(-1.86, .3, 1.86, 1.6), col=(.3, .4, 0, 1)); p.box((0, 1.10, -.42), (4.1, .05, .42), 'g_galva'); p.box((0, 2.40, -.95), (4.0, .04, 1.5), 'g_paint', rot=R('x', 12), **q); [p.tube([(sx * 1.85, 1.9, -.22), (sx * 1.85, 2.3, -1.5)], .016, 'g_galva', 5) for sx in (-1, 1)]; p.box((0, 2.44, -.35), (3.6, .05, .09), 'g_lampwarm')
    p.box((0, 3.36, -.36), (3.7, .68, .12), 'g_paint', col=c3(q['col'], .35)); [p.box((sx * 1.5, 2.86, -.34), (.07, .6, .07), 'g_galva') for sx in (-1, 1)]; k = props.pr(s_); sign(p, s_, T(0, 3.36, -.425) @ R('y', 180), min(3.5 / k[4], .60 / k[5]), True); sign(p, m_, T(-1.5, 1.78, .108) @ R('y', 180), .82, True)
    [p.lathe([(.035, 0), (.035, .14), (.012, .19), (.012, .23)], 'g_paint', 8, T(.6 + .13 * i, 1.125, -.42), col=((.45, .04, .03), (.55, .38, .04), (.10, .05, .02))[i % 3]) for i in range(4)]; p.box((1.55, 1.24, -.42), (.24, .22, .2), 'g_galva'); p.cyl((1.1, 2.6, 1.2), (1.1, 3.5, 1.2), .10, 'g_galva', seg=10); p.sol = [(-2.05, 2.05, 0, 3, -.62, 2.05)]
def ivy(name, M, x0, x1, h, n=900, seed=1, block='yard', y0=0):
    """leaves on a wall, thick at the foot, ragged at the top: each leaf three points and a fold, hanging a little off the wall, in shoots"""
    r = rr(seed); p = P(name, block); V, F, C, N = [], [], [], []; n = int(n * 2.6)
    xs = np.linspace(x0, x1, 160); tp = h * (.45 + .75 * noise(np.stack([xs * .7, 0 * xs + seed * 2.1], -1), seed)); lf = [(0, -.5), (.30, -.42), (.52, -.05), (.24, .06), (0, .62), (-.24, .06), (-.52, -.05), (-.30, -.42)]
    with p.at(M):
        for i in range(n):
            x = r.uniform(x0, x1); top = min(h, float(np.interp(x, xs, tp))); y = y0 + top * r.random() ** .75; s = r.uniform(.055, .115); a = r.uniform(-.9, .9); z = .02 + .13 * r.random() ** 1.6 * (1 - .5 * y / h); c = r.uniform(.45, 1.15) * (.75 + z * 2.5); tl = r.uniform(.1, .5); b = len(V); ca, sa = math.cos(a), math.sin(a)
            for k, (u, v) in enumerate(lf): V.append((x + (u * ca - v * sa) * s, y - (u * sa + v * ca) * s, z + abs(u) * s * .35 - v * s * tl)); C.append((.045 * c * (1.25 if k == 0 else 1), .085 * c, .022 * c, 1)); N.append((u * .5, .45, .8))
            F += [(b, b + 1, b + 2, b + 3), (b, b + 3, b + 4, b + 5), (b, b + 5, b + 6, b + 7)]
        p.add(V, F, 'g_paint', np.array(N) / np.linalg.norm(np.array(N), axis=1, keepdims=True), 'up', both=True, col=np.array(C), off=(0, 0))
        for i in range(int((x1 - x0) * 3)): x = r.uniform(x0, x1); top = min(h, float(np.interp(x, xs, tp))); p.tube(curve([(x, y0, .02), (x + r.uniform(-.2, .2), y0 + top * .4, .03), (x + r.uniform(-.4, .4), y0 + top * .9, .015)], 3), .012, 'g_barkd', 4)
    p.done(draw=False)
def paintwall(name, a, b, h, m='g_brick', col=(.56, .38, .32), prints=(), side=1, cap='g_conc'):
    """a long wall along x from a to b=(x, z) with murals on the side that looks to -z (1) or +z (-1). prints: (name, x, size)"""
    garden_wall(name, a, b, h, m, col, cap); z = a[1] - side * .20; notes(name + 'p', [(q[0], q[1], q[3] if len(q) > 3 else h / 2, z - side * .003 * i, 180 if side > 0 else 0, q[2]) for i, q in enumerate(prints)], 'paint')
@maker
def figure(p, k='0'):
    """a stone woman on a bracket, holding up more than she should. She stands against a wall and looks along +z"""
    m = 'g_stucco3'; c = dict(col=(.62, .56, .46)); s = 1 if k == '0' else -1; p.lathe([(.02, -.55), (.10, -.46), (.24, -.22), (.27, -.06), (.31, 0), (.01, 0)], m, 12, T(0, 0, .16), **c); fold = lambda y, w, d, n=22: [(math.cos(a) * w * (1 + .10 * math.sin(a * 9 + y * 2)), y, .17 + math.sin(a) * d * (1 + .10 * math.sin(a * 9 + y * 2))) for a in np.linspace(0, 6.283, n, endpoint=False)]
    p.ring([fold(0, .20, .15), fold(.35, .17, .13), fold(.72, .165, .12), fold(.92, .19, .13), fold(1.08, .13, .10), fold(1.18, .14, .105), fold(1.38, .205, .13), fold(1.50, .17, .10), fold(1.56, .055, .055), fold(1.66, .05, .05)], m, **c); p.lathe([(.01, 1.62), (.075, 1.66), (.098, 1.76), (.09, 1.84), (.01, 1.90)], m, 12, T(.02 * s, 0, .19), **c); p.lathe([(.10, 1.78), (.125, 1.83), (.10, 1.90), (.01, 1.93)], m, 10, T(.02 * s, 0, .15), **c); p.lathe([(.01, 0), (.05, .02), (.05, .06), (.01, .08)], m, 8, T(.02 * s, 1.86, .06), **c)
    p.tube([(s * .18, 1.42, .17), (s * .36, 1.58, .20), (s * .30, 1.90, .18), (s * .10, 2.0, .17)], [.055, .045, .04, .03], m, 7, **c); p.tube([(-s * .18, 1.42, .17), (-s * .27, 1.16, .24), (-s * .10, 1.02, .31)], [.055, .045, .03], m, 7, **c); p.box((0, 2.06, .16), (.56, .12, .36), m, **c); [p.tube([(x, .04, .32 - abs(x) * .3), (x * .8, .6, .29 - abs(x) * .2), (x * .4, 1.0, .29)], .014, m, 5, **c) for x in (-.13, -.05, .04, .12)]
def scars(name, M, L, y0, y1, n, seed=1, m='g_brick', col=(.46, .30, .24), block=None, rim=(.42, .38, .32)):
    """where the plaster has let go: ragged patches of the brick under it"""
    r = rr(seed); p = P(name, block or 'scars')
    with p.at(M):
        for i in range(n):
            x, y, w, h = r.uniform(.6, L - .6), r.uniform(y0, y1), r.uniform(.3, 1.5), r.uniform(.3, 1.3); an = np.linspace(0, 6.283, 15, endpoint=False); q = [r.uniform(.6, 1.0) for _ in an]
            for k, z, mm, cc in ((1.10, .010 + i * .0004, 'g_stucco2', rim), (1.0, .016 + i * .0004, m, col)): V = [(x, y, z)] + [(x + math.cos(a) * w * .5 * u * k, y + math.sin(a) * h * .5 * u * k, z) for a, u in zip(an, q)]; p.add(V, [(0, j + 1, (j + 1) % 15 + 1) for j in range(15)], mm, None, 'box', both=True, col=cc, off=(0, 0))
    p.done(draw=False)
@maker
def boat(p, c='b', up='1'):
    """a sailing boat ashore for the winter, on stands, under its cover; along z, 7.5 m"""
    q = dict(col=dict(b=(.05, .12, .28), w=(.62, .62, .60), r=(.36, .05, .04), g=(.05, .18, .12))[c]); cv = dict(col=dict(b=(.36, .40, .44), w=(.08, .18, .34), r=(.42, .42, .38), g=(.44, .40, .30))[c]); S_ = [(-3.7, .55, 1.0, .85), (-2.4, 1.15, .55, .9), (0, 1.30, .45, .92), (2.2, .95, .55, 1.0), (3.4, .35, .9, 1.12), (3.8, .03, 1.2, 1.2)]; y0 = .55
    p.ring([[(-w, y0 + t, z), (-w * .82, y0 + b * .75, z), (0, y0 + b * .35, z), (w * .82, y0 + b * .75, z), (w, y0 + t, z)] for z, w, b, t in S_], 'g_paint', close=False, both=True, **q); p.ring([[(-w * 1.03, y0 + t - .14, z), (-w * 1.05, y0 + t + .04, z), (0, y0 + t + .75 * (1 if abs(z) < 3 else .4), z), (w * 1.05, y0 + t + .04, z), (w * 1.03, y0 + t - .14, z)] for z, w, b, t in S_], 'g_cloth', close=False, both=True, **cv)
    p.box((0, .52, .2), (.10, .9, 1.7), 'g_paint', col=(.10, .10, .11)); [p.tube([(s * .95, 0, z), (s * .62, .95, z)], .035, 'g_galva', 6) for s in (-1, 1) for z in (-1.8, 1.6)]; [p.box((0, .06, z), (2.3, .12, .16), 'g_wood') for z in (-1.8, 1.6)]; up == '1' and p.cyl((0, 1.5, .5), (0, 10.6, .5), .055, 'g_galva', .04, 7); [p.tube([(s * .9, y0 + .8, z), (0, y0 + 1.5, z), (-s * .9, y0 + .8, z)], .010, 'g_cloth', 4, col=(.6, .5, .2)) for s in (1,) for z in (-2, -.6, 1.2)]; p.sol = [(-1.3, 1.3, 0, 2.3, -3.7, 3.8)]
def traffic(plates, z=-11.6, x=150, colours=('grey', 'blue', 'white', 'red', 'black', 'silver'), every=26, seed=1, lane=2.7, both=False):
    """cars that come by on the far lanes"""
    r = rr(seed)
    for i, c in enumerate(colours):
        k = ('hatch', 'van', 'sedan')[i % 3]; n = 'car_%d' % i; zz = z + (0 if i % 2 else -lane); s = -1 if both and i % 2 else 1; mover(n, 'pass', way=[(s * x, -.12, zz), (-s * x, -.12, zz)], speed=r.uniform(12.5, 16), every=every * r.uniform(.8, 1.7), first=3 + i * 5, nightEvery=240); put('car.' + k, 0, 0, 0, 90, swap={'carpaint': 'g_car_' + c}, group=n)
        L = dict(hatch=4.0, van=4.9, sedan=4.45)[k]; pl = plates[i % len(plates)]; put('plate.' + pl, 0, .54, L / 2 + .034, 0, group=n, shadow=False); put('plate.' + pl, 0, .64, -L / 2 - .034, 180, group=n, shadow=False)
def lanes(p, zs, x0=-62, x1=62, y=-.10): [p.box((x, y, z), (2.4, .008, .12), 'g_paintline') for z in zs for x in np.arange(x0 + 1.5, x1, 6)]
def washing(p, a, b, seed=1, n=8, sag=.4):
    """a line from window to window, and what hangs on it"""
    r = rr(seed); a, b = A(a, float), A(b, float); wires(p, a, b, sag, .008); L = np.linalg.norm(b - a); at = lambda t: a + (b - a) * t + A((0, -4 * sag * t * (1 - t), 0)); t = .08
    for i in range(n):
        w = r.choice((.45, .5, .6, 1.3, 1.5)); h = r.uniform(.8, 1.7) if w > 1 else r.uniform(.6, 1.05); c = r.choice(((.78, .78, .75), (.74, .72, .62), (.46, .08, .06), (.10, .22, .46), (.60, .46, .10), (.10, .10, .11), (.52, .66, .68))); t2 = t + w / L
        if t2 > .93: break
        q0, q1 = at(t), at(t2); sw = A((.0, 0, .05 * r.random())); p.quad(tuple(q0), tuple(q1), tuple(q1 - A((0, h, 0)) + sw), tuple(q0 - A((0, h, 0)) + sw), 'g_cloth', both=True, nu=3, nv=3, col=c); t = t2 + .22 / L
@maker
def scooter(p, c='r'):
    """a motor scooter, along z, leaning on its stand"""
    q = dict(col=dict(r=(.42, .04, .03), w=(.66, .65, .60), g=(.20, .36, .32), k=(.03, .03, .032), y=(.60, .44, .06))[c]); [p.lathe([(.12, -.04), (.215, -.05), (.225, 0), (.215, .05), (.12, .04)], 'g_rubber', 16, T(0, .225, z) @ R('z', 90)) for z in (-.62, .62)]; [p.lathe([(.01, -.045), (.12, -.04), (.12, .04), (.01, .045)], 'g_galva', 12, T(0, .225, z) @ R('z', 90)) for z in (-.62, .62)]
    ell = lambda y, z, w, h: [(math.cos(a) * w, y + math.sin(a) * h, z) for a in np.linspace(0, 6.283, 12, endpoint=False)]; p.ring([ell(.52, -.98, .04, .05), ell(.50, -.86, .17, .16), ell(.50, -.55, .22, .24), ell(.50, -.25, .17, .20), ell(.42, -.06, .10, .10)], 'g_paint', **q); p.box((0, .27, .12), (.30, .05, .56), 'g_paint', r=.02, seg=2, **q)
    p.ring([[(-.22, .30, .36), (0, .30, .46), (.22, .30, .36)], [(-.21, .62, .42), (0, .62, .54), (.21, .62, .42)], [(-.14, .92, .42), (0, .94, .50), (.14, .92, .42)]], 'g_paint', close=False, both=True, **q); p.ring([ell(.42, .42, .05, .03), ell(.44, .56, .09, .10), ell(.44, .72, .08, .09), ell(.38, .86, .03, .04)], 'g_paint', **q); p.box((0, .79, -.52), (.27, .10, .66), 'g_rubber', r=.04, seg=2); p.tube([(-.32, 1.02, .34), (-.10, 1.0, .42), (.10, 1.0, .42), (.32, 1.02, .34)], .016, 'g_galva', 6); [p.cyl((s * .23, 1.02, .38), (s * .34, 1.02, .33), .02, 'g_rubber', seg=7) for s in (-1, 1)]; p.lathe([(.01, -.02), (.075, 0), (.08, .03), (.01, .05)], 'g_galva', 12, T(0, .99, .47) @ R('x', 90)); [p.tube([(s * .3, 1.03, .36), (s * .34, 1.2, .38)], .006, 'g_galva', 4) for s in (-1, 1)]; [p.lathe([(.005, 0), (.05, .005), (.05, .015), (.005, .02)], 'g_galva', 10, T(s * .35, 1.24, .37) @ R('x', 80)) for s in (-1, 1)]; p.cyl((0, .42, .62), (0, .9, .44), .03, 'g_galva', seg=8); p.sol = [(-.3, .3, 0, 1.1, -.95, .85)]
def scooters(x0, x1, z, n, ry=0, seed=1):
    r = rr(seed); [put('scooter.%s' % 'rwgky'[r.randrange(5)], x0 + (x1 - x0) * (i + .5) / n, 0, z, ry + r.uniform(-7, 7), solid=False, rz=r.uniform(4, 7)) for i in range(n)]; (solid(x0, x1, 0, 1, z - .9, z + .9) if ry % 180 == 0 else solid(z - .9, z + .9, 0, 1, x0, x1)) if ry % 180 == 0 else None
@maker
def mask(p, k='0'):
    """a carved face over a door: old man, young woman, or something from the sea"""
    k = int(k); c = dict(col=(.80, .72, .56)); m = 'g_stucco3'; p.lathe([(.01, -.30), (.13, -.24), (.20, -.08), (.21, .08), (.16, .22), (.01, .27)], m, 14, T(0, 0, .04), **c); p.box((0, .0, .245), (.05, .15, .06), m, r=.02, seg=2, **c); [p.lathe([(.01, -.02), (.045, 0), (.01, .02)], m, 8, T(s * .085, .055, .205) @ R('x', 90), **c) for s in (-1, 1)]; [p.box((s * .085, .105, .21), (.11, .03, .05), m, rot=R('z', -s * 10), **c) for s in (-1, 1)]; p.box((0, -.13, .215), (.11, .025, .04), m, **c)
    n = 15; r_ = (.12, .10, .12)[k]
    for i in range(n): a = math.pi * (1.02 + .96 * i / (n - 1)) if k == 0 else math.pi * (-.12 + 1.24 * i / (n - 1)) if k == 1 else 6.283 * i / n; w = .06 * math.sin(i * 2.3); p.tube([(math.cos(a) * .17, math.sin(a) * .22, .10), (math.cos(a + .25) * (.17 + r_ * .6), math.sin(a + .25) * (.22 + r_ * .6), .10 + w * .3), (math.cos(a + .1 + w) * (.17 + r_ * 1.25), math.sin(a + .1 + w) * (.22 + r_ * 1.25), .05)], [.036, .030, .010], m, 6, **c)
def palms(L): [put('palm.%d' % (i % 3), x, 0, z, i * 70, s) for i, (x, z, s) in enumerate(L)]
@maker
def gull(p):
    """a herring gull, standing, 0.55 long, along z"""
    w = dict(col=(.86, .86, .84)); p.ring([[(math.cos(a) * r_, y + math.sin(a) * r_, z) for a in np.linspace(0, 6.283, 10, endpoint=False)] for z, r_, y in ((-.20, .02, .24), (-.10, .065, .22), (.03, .085, .20), (.12, .06, .24), (.15, .042, .30), (.18, .046, .345), (.21, .03, .345))], 'g_snow', **w); [p.ring([[(s * (.03 + .06 * math.sin(3.0 * t)), .27 - .03 * t + q, .10 - .42 * t) for q in (0, -.07 * (1 - t))] for t in np.linspace(0, 1, 6)], 'g_far', close=False, both=True, col=(.36, .39, .42)) for s in (-1, 1)]; p.box((0, .335, .245), (.018, .022, .06), 'g_paint', col=(.62, .42, .03)); [p.cyl((s * .03, 0, .02), (s * .03, .15, .02), .006, 'g_paint', seg=5, col=(.55, .30, .28)) for s in (-1, 1)]; [p.box((s * .03, .004, .045), (.05, .006, .06), 'g_paint', col=(.55, .30, .28)) for s in (-1, 1)]
@maker
def ferry(p, c='b'):
    """a white ship of 150 m, along x, water line at y 0"""
    q = dict(b=(.03, .10, .26), r=(.42, .05, .04), y=(.62, .42, .03))[c]; w = (.80, .80, .78); L = 150; S_ = [(-75, 2, 7), (-70, 9, 6.5), (-50, 12.5, 6), (50, 12.5, 6), (64, 9, 7), (75, .5, 10)]; p.ring([[(x, -2, -b * .8), (x, 1.2, -b), (x, h + 6, -b), (x, h + 6, b), (x, 1.2, b), (x, -2, b * .8)] for x, b, h in S_], 'g_far', hard=True, col=w); p.ring([[(x, -2, -b * .81), (x, 2.4, -b - .06), (x, 2.4, b + .06), (x, -2, b * .81)] for x, b, h in S_], 'g_far', close=False, hard=True, both=True, col=q)
    for y, a, b, d in ((14, -66, 48, 11), (17, -62, 44, 11), (20, -56, 40, 10.6), (23, -48, 34, 10)): p.box(((a + b) / 2, y, 0), (b - a, 2.9, d * 2), 'g_far', col=w); [p.box(((a + b) / 2, y + .3, s * (d + .03)), (b - a - 4, 1.0, .06), 'g_pane_office') for s in (-1, 1)]; [p.box(((a + b) / 2, y - 1.4, s * (d + .1)), (b - a + 2, .2, .2), 'g_far', col=q) for s in (-1, 1)]
    p.box((44, 24.5, 0), (9, 3, 24), 'g_far', col=w); p.box((48.6, 25, 0), (.1, 1.4, 22), 'g_pane_office'); p.box((-22, 29, 0), (9, 9, 7), 'g_far', col=q); p.box((-22, 33.7, 0), (9.4, .8, 7.4), 'g_far', col=(.05, .05, .05)); p.cyl((30, 24, 0), (30, 36, 0), .4, 'g_far', seg=6, col=w); [p.box((x, 19, s * 11.4), (8, 2.2, 2.2), 'g_far', col=(.62, .22, .03)) for x in range(-50, 30, 14) for s in (-1, 1)]
@maker
def postbox(p): k = dict(col=(.42, .03, .025)); p.lathe([(.23, 0), (.23, .22)], 'black_ex', 18); p.lathe([(.215, .22), (.215, 1.36), (.25, 1.40), (.25, 1.46), (.14, 1.56), (.01, 1.60)], 'g_paint', 20, **k); p.box((0, 1.22, .215), (.24, .035, .03), 'black_ex'); p.box((0, .95, .213), (.16, .20, .012), 'g_paint', col=(.72, .70, .64)); p.box((0, .70, .212), (.26, .5, .012), 'g_paint', col=(.36, .025, .02)); p.sol = [(-.24, .24, 0, 1.6, -.24, .24)]
def yellowlines(x0=-62, x1=62, zs=(-2.42, -2.58, -7.08, -6.92)): p = P('yellow', 'ground', 'Ground', False); [p.box(((x0 + x1) / 2, -.108, z), (x1 - x0, .006, .07), 'g_paint', col=(.62, .46, .05)) for z in zs]; p.done(draw=False)
def arches(name, x0, x1, z, side, h=8.6, bay=8.4, D=11, fill=(), col=(.52, .32, .26), seed=1, deck=True, parapet=1.1):
    """a railway on brick arches, seen from the front. fill: {bay: dict(kind 'shop'|'shutter'|'open'|'brick', sign, art)}. Returns (x of the middle, kind) of every bay"""
    M, L = face(x0, x1, z, side); p = P('ar_' + name, 'arches_' + name); H_ = H(p, M, seed); r = H_.r; n = max(1, int(round(L / bay))); b = L / n; fill = dict(fill); R_ = b / 2 - .75; sp = h - 2.0 - R_; an = np.linspace(0, math.pi, 15); at = []
    with H_.at():
        for i in range(n):
            c = b * (i + .5); f = dict(fill.get(i, {})); k = f.get('kind', r.choice(('shutter', 'shutter', 'brick', 'shop'))); at.append((x1 - c if side > 0 else x0 + c, k))
            for s in (-1, 1): p.quad(*[(c + s * q, y, 0) for q, y in ((R_, 0), (b / 2, 0), (b / 2, sp), (R_, sp))], 'g_brick', both=True, off=(0, 0), long=0, col=col); p.quad((c + s * R_, 0, 0), (c + s * R_, 0, -D), (c + s * R_, sp, -D), (c + s * R_, sp, 0), 'g_brick', both=True, off=(0, 0), nu=3, col=c3(col, .8)); p.box((c + s * b / 2, h * .46, .14), (.9, h * .92, .32), 'g_brick', col=c3(col, .95), off=(0, 0)); p.box((c + s * b / 2, sp, .10), (1.5, .22, .42), 'stone', col=(.7, .66, .58))
            for a, q in zip(an, an[1:]):
                A_, B_ = (c + math.cos(a) * R_, sp + math.sin(a) * R_), (c + math.cos(q) * R_, sp + math.sin(q) * R_); E_ = lambda v: v if abs(v - c) < R_ * .999 else c + math.copysign(b / 2, v - c); p.quad((A_[0], A_[1], 0), (E_(A_[0]), h, 0), (E_(B_[0]), h, 0), (B_[0], B_[1], 0), 'g_brick', both=True, off=(0, 0), long=0, col=col); p.quad((A_[0], A_[1], 0), (B_[0], B_[1], 0), (B_[0], B_[1], -D), (A_[0], A_[1], -D), 'g_brick', both=True, off=(0, 0), col=c3(col, .75))
                for j in range(3): e0, e1 = R_ + .24 * j, R_ + .24 * (j + 1) - .02; p.quad(*[(c + math.cos(w) * e, sp + math.sin(w) * e, .03 + .004 * j) for w, e in ((a, e0), (a, e1), (q, e1), (q, e0))], 'g_brick', both=True, off=(j * .3, 0), col=c3(col, .72 + .16 * (j % 2)))
            for s in (-1, 1): p.quad(*[(c + s * q, y, 0) for q, y in ((R_, sp), (b / 2, sp), (b / 2, h), (R_, h))], 'g_brick', both=True, off=(0, 0), long=0, col=col)
            if k == 'open':
                if f.get('back'): p.quad((c - R_, 0, -D), (c + R_, 0, -D), (c + R_, h, -D), (c - R_, h, -D), 'g_brick', both=True, off=(0, 0), col=c3(col, .6))
                continue
            p.quad((c - R_, .003, -.72), (c + R_, .003, -.72), (c + R_, .003, .02), (c - R_, .003, .02), 'g_conc', both=True, col=(.42, .41, .39))
            zb = -.7; m2, c2 = ('g_brick', c3(col, .9)) if k == 'brick' else ('g_plank', f.get('col', r.choice(((.20, .28, .24), (.34, .12, .10), (.16, .20, .30), (.34, .34, .32))))); hd = 2.9 if k != 'brick' else sp; ys = max(hd, sp)
            for a, q in zip(an, an[1:]):
                xa, ya, xb, yb = c + math.cos(a) * R_, sp + math.sin(a) * R_, c + math.cos(q) * R_, sp + math.sin(q) * R_
                if max(ya, yb) > ys + .01: p.quad((xa, ys, zb), (xa, max(ya, ys), zb), (xb, max(yb, ys), zb), (xb, ys, zb), m2, both=True, off=(0, 0), col=c2)
            if sp > hd: p.quad((c - R_, hd, zb), (c + R_, hd, zb), (c + R_, sp, zb), (c - R_, sp, zb), m2, both=True, off=(0, 0), col=c2)
            if k == 'brick': p.quad((c - R_, 0, zb), (c + R_, 0, zb), (c + R_, sp, zb), (c - R_, sp, zb), 'g_brick', both=True, off=(0, 0), col=c2); f.get('art') and sign(p, f['art'], T(c, min(2.7, h * .36), zb + .012), f.get('k', .7)); continue
            if k == 'shutter': p.quad((c - R_, 0, zb), (c + R_, 0, zb), (c + R_, hd, zb), (c - R_, hd, zb), 'g_brick', both=True, off=(0, 0), col=c3(col, .85)); w = R_ - .5; H_.slats(c - w, c + w - 1.3, .02, hd - .1, zb + .05, r.choice(((.10, .20, .34), (.36, .36, .34), (.34, .06, .05), (.08, .22, .16))), .11); p.box((c + w - .45, 1.05, zb + .05), (.86, 2.1, .06), 'g_paint', col=(.10, .11, .12)); r.random() < .6 and sign(p, r.choice(('g_t0', 'g_t4', 'g_t8', 'g_t9', 'g_p1', 'g_p4')), T(c - .6, 1.2, zb + .085), .8)
            else: shopfront(H(p, T(0, 0, zb + .1), seed + i), c - R_ + .1, c + R_ - .1, 2.5, c2, None, lit=True, door=c + R_ - 1.2, pane=f.get('pane', 'g_pane_cafe'))
            if f.get('sign'): q = props.pr(f['sign']); bw = min(2 * R_ - .4, 5.6); p.box((c, hd + .55, zb + .20), (bw, .95, .12), 'g_paint', col=(.03, .04, .05)); sign(p, f['sign'], T(c, hd + .55, zb + .265), min((bw - .3) / q[4], .85 / q[5]), True)
            p.box((c, hd + 1.35, zb + .35), (.3, .12, .5), 'lampbody')
        p.box((L / 2, h + .12, .06), (L, .30, .5), 'stone', col=(.66, .62, .55)); p.box((L / 2, h + .25 + parapet / 2, -.18), (L, parapet, .36), 'g_brick', col=col, off=(0, 0)); p.box((L / 2, h + .3 + parapet, -.18), (L, .12, .52), 'stone', col=(.66, .62, .55)); deck and p.box((L / 2, h + .05, -D / 2), (L, .3, D), 'g_conc', col=(.6, .58, .55))
    p.done()
    for X, k in at:
        if k != 'open': solid(X - b / 2, X + b / 2, 0, 6, z + side * .35, z + side * 1.2)
        else: [solid(X + s * (b / 2 - .37) - .4, X + s * (b / 2 - .37) + .4, 0, 6, z, z + side * D) for s in (-1, 1)]
    return at
@maker
def narrowboat(p, c='r'):
    """a canal boat of 15 m, along z, painted by somebody with patience. water line at y 0"""
    q = dict(col=dict(r=(.34, .04, .03), g=(.04, .16, .10), b=(.05, .10, .26))[c]); S_ = [(-7.5, .15, .75), (-7.0, .8, .62), (-5.6, 1.04, .55), (5.4, 1.04, .55), (6.8, .7, .72), (7.5, .06, 1.0)]; p.ring([[(-w, t, z), (-w * .96, -.4, z), (w * .96, -.4, z), (w, t, z)] for z, w, t in S_], 'g_paint', close=False, both=True, hard=True, col=(.03, .032, .035)); p.ring([[(-w * 1.02, t - .10, z), (-w * 1.02, t + .02, z), (w * 1.02, t + .02, z), (w * 1.02, t - .10, z)] for z, w, t in S_], 'g_paint', close=False, both=True, hard=True, **q)
    p.box((0, 1.12, -.3), (1.86, 1.2, 10.4), 'g_paint', **q); p.box((0, 1.76, -.3), (1.96, .08, 10.6), 'g_paint', col=(.36, .36, .33)); [(p.lathe([(.01, 0), (.20, 0), (.22, .02), (.20, .035), (.01, .03)], 'g_galva', 16, T(s * .935, 1.25, z) @ R('z', -s * 90)), p.lathe([(.01, .036), (.16, .036)], 'glass_dark', 14, T(s * .935, 1.25, z) @ R('z', -s * 90))) for s in (-1, 1) for z in (-4.2, -2.4, -.6, 1.2, 3.0)]; [p.box((s * .938, 1.12, 4.2), (.012, .7, 1.0), 'g_paint', col=(.55, .42, .10)) for s in (-1, 1)]
    [p.box((x, 1.92, z), (.30, .24, .34), 'claypot') for x, z in ((-.5, 2.0), (.5, 2.9), (-.4, -1.0))]; [p.box((x, 2.12, z), (.36, .24, .4), 'g_paint', col=(.04, .10, .03)) for x, z in ((-.5, 2.0), (.5, 2.9), (-.4, -1.0))]; p.cyl((.45, 1.8, -3.4), (.45, 2.35, -3.4), .08, 'g_paint', seg=9, col=(.05, .05, .05)); p.box((0, 1.84, 1), (.1, .08, 5), 'g_wood')
@maker
def lockgate(p): p.box((0, -.2, 0), (4.4, 3.2, .3), 'g_wood', col=(.32, .30, .26)); p.box((2.6, 1.5, 0), (9.4, .34, .36), 'g_wood', col=(.10, .10, .10)); p.box((7.1, 1.5, 0), (.5, .36, .38), 'g_paint', col=(.7, .7, .66)); [p.box((x, .9, .22), (.12, 1.3, .1), 'g_paint', col=(.06, .06, .06)) for x in (-1.2, .4)]
def village(name, x0, x1, z, side, seed, style='allgaeu', tops=(5.5, 8.5), gap=(4, 11), back=9, y=0, w=(8, 12)):
    """houses that stand each for itself, some a little further back"""
    r = rr(seed); s = ST[style]; p = P('vil_' + name, 'far_' + name, 'Prop', False); x = x0
    while x < x1 - 7: W = min(r.uniform(*w), x1 - x); M, L = face(x, x + W, z + side * r.uniform(0, back), side); far_house(p, M @ T(0, y, 0), L, r.uniform(*tops), s['wall'], c3(r.choice(s['cols']), r.uniform(.88, 1.04)), seed * 11 + int(x), rm=r.choice(s['rm']), rise=s['rise'] * r.uniform(.8, 1.05), deep=s['deep']); x += W + r.uniform(*gap)
    p.done(draw=False)
def alps(name, x0, x1, z, depth, h, y0=-2, seed=3, snow=.42, n=150, m=16, sun=(-.55, .55, .62), rock=(.20, .235, .29), haze=(.50, .55, .61), fade=.42):
    """real mountains: a field of ridges, lit once and for all, snow where it is high and not too steep. z is the side towards us, depth goes away from it"""
    U, V = np.meshgrid(np.linspace(0, 1, n), np.linspace(0, 1, m), indexing='ij'); X = x0 + (x1 - x0) * U; Z = z + depth * V; H_ = 0 * U; a = 1.; f = 2.2 * (x1 - x0) / 1800; asp = abs(depth) / (x1 - x0)
    for o in range(5): q = noise(np.stack([(U * f + V * .13 * o) * 3.1 + 7 * o, V * f * asp * 3.4 + seed * 3.3 + o], -1), seed + o); H_ += a * (1 - np.abs(2 * q - 1) * 1.55); a *= .52; f *= 2.05
    H_ = (H_ - H_.min()) / (H_.max() - H_.min()); env = np.clip(V * 2.6, 0, 1) ** .8 * np.clip(np.minimum(U, 1 - U) * 7, 0, 1) ** .7 * (.62 + .38 * noise(np.stack([U * 5, 0 * U + seed], -1), seed + 11)); Y = y0 + h * H_ ** 1.25 * env
    gx = np.gradient(Y, axis=0) / ((x1 - x0) / n); gz = np.gradient(Y, axis=1) / (depth / m); N = np.stack([-gx, 0 * gx + 1, -gz], -1); N /= np.linalg.norm(N, axis=-1, keepdims=True); L = A(sun, float); L[2] *= -np.sign(depth); L /= np.linalg.norm(L); lit = np.clip((N * L).sum(-1), 0, 1); t = (Y - y0) / h; sn = np.clip((t - snow + (noise(np.stack([U * 40, V * 12], -1), seed + 5) - .5) * .22) / .10, 0, 1) * np.clip((N[..., 1] - .30) / .25, .25, 1); C = A(rock)[None, None] * (.55 + .75 * lit)[..., None]; C = C * (1 - sn[..., None]) + A((.80, .83, .88))[None, None] * (.50 + .55 * lit)[..., None] * sn[..., None]; fd = (fade + .35 * (1 - np.clip(t * 2.2, 0, 1)))[..., None]; C = C * (1 - fd) + A(haze)[None, None] * fd
    i = (np.arange(n - 1)[:, None] * m + np.arange(m - 1)[None]).ravel(); F = np.stack([i, i + 1, i + m + 1, i + m], -1); p = P(name, 'far', 'Prop', False); P3 = np.stack([X, Y, Z], -1).reshape(-1, 3); p.add(P3, F, 'g_far', N.reshape(-1, 3), 'box', col=np.concatenate([np.clip(C, 0, 1).reshape(-1, 3), np.ones((n * m, 1))], 1), both=True); p.done(draw=False)
