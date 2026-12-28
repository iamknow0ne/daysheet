"""Venue: levels, and the pieces of building that every room uses."""
RING, T3, T2, T1, PIT, STAGE, CEIL = -3.0, -3.35, -3.70, -4.05, -4.4, -3.6, .5
A0, A1 = -198., 18.                                                             # where the steps begin and end, going round behind the crowd
def face_in(a): return 90 - a                                                   # turned so that the front looks at the middle of the hall
def face_out(a): return -90 - a
def along(p0, p1): return math.degrees(math.atan2(-(p1[1] - p0[1]), p1[0] - p0[0]))      # turned so that +x runs from p0 to p1
def ibeam(mat, x0, z0, x1, z1, top, h=.30, w=.16, t=.014):
    L = math.hypot(x1 - x0, z1 - z0)
    with at((x0 + x1) / 2, top - h, (z0 + z1) / 2, along((x0, z0), (x1, z1))): box(mat, 0, 0, 0, L, t, w, .002); box(mat, 0, h - t, 0, L, t, w, .002); box(mat, 0, t, 0, L, h - 2 * t, t * .8, 0)
def leaf(name, x, y, z, ry, w, h, mat, style='flush', open=95, back=None, room=None, en='', fr='', auto=True, start=0, lock='', extra=None):
    """A door that works. The hinge is at (x, y, z); the leaf runs along local +x; open: degrees it turns (sign: which way)."""
    s = 1 if w > 0 else -1; w = abs(w)
    with obj('door_' + name, room=room, col='mesh', layer='Use', kind='door', args=dict(open=open, en=en, fr=fr, auto=auto, start=start, lock=lock), pivot=(x, y, z, ry)):
        cx = s * w / 2; b = back or mat
        if style == 'cubicle': box(mat, cx, .14, 0, w - .008, h - .14, .03, .003); [(cyl('chrome', s * (w - .07), 1.02, zz, .016, .02, 14, .003, 'z'), box('chrome', s * (w - .07), 1.05, zz + (.0 if zz > 0 else .02), .012, .05, .012, .002)) for zz in (-.035, .015)]
        else:
            box(mat, cx, .006, 0, w - .008, h - .012, .044, .003, front=None)
            for sz in (-1, 1):
                if style in ('fire', 'port'): box('steel', cx, .02, sz * .0225, w - .06, .26, .003, .001)
                if style == 'port': lathe('steel', [(.135, 0), (.165, 0), (.165, .008), (.135, .008)], cx, 1.52, .022 if sz > 0 else -.030, 28, 'z'); lathe('glass_dirty', [(0, 0), (.135, 0)] if sz < 0 else [(.135, 0), (0, 0)], cx, 1.52, sz * .024, 24, 'z')
                lx = s * (w - .065)
                if style in ('flush', 'fire'): box('steel', lx, .96, sz * .0245, .045, .21, .006, .003); tube('chrome', [(lx, 1.07, sz * .025), (lx, 1.07, sz * .068), (lx - s * .115, 1.07, sz * .068)], .009, 10, .012); cyl('chrome', lx, .995, sz * .030 - .004, .009, .008, 12, .001, 'z')
                if style == 'port': tube('steel', [(lx, .92, sz * .022), (lx, .92, sz * .06), (lx, 1.24, sz * .06), (lx, 1.24, sz * .022)], .011, 10, .02)
            if style == 'bar': box('steel', cx, .02, -.0225, w - .06, .26, .003, .001); box('steel', cx, .98, -.045, w - .16, .06, .05, .006); box('red_paint', cx, .995, -.082, w - .22, .035, .030, .008); box('steel', cx, .02, .0225, w - .06, .26, .003, .001)
            for yy in (.18, h / 2, h - .2): cyl('steel', 0, yy, -.026, .008, .10, 10, .001)
        if extra: extra(s, w, h)
def frame(mat, p0, p1, y0, h, t=.20, w=.07):
    """Door frame around an opening from p0 to p1 (x, z)."""
    L = math.hypot(p1[0] - p0[0], p1[1] - p0[1])
    with at(p0[0], y0, p0[1], along(p0, p1)): box(mat, -w / 2 + .012, 0, 0, w, h + .06, t + .03, .004); box(mat, L + w / 2 - .012, 0, 0, w, h + .06, t + .03, .004); box(mat, L / 2, h - .012, 0, L, w, t + .03, .004)
def skirting(mat, p0, p1, y, h=.10, side=1):
    p0, p1 = np.array(p0, float), np.array(p1, float); L = np.linalg.norm(p1 - p0); d = (p1 - p0) / L; n = np.array([-d[1], d[0]]) * side
    with at(*((p0 + p1) / 2 + n * .008)[[0]], y, ((p0 + p1) / 2 + n * .008)[1], along(p0, p1)): box(mat, 0, 0, 0, L, h, .016, .003)
def room_box(x0, x1, z0, z1, y0, y1, walls, floor, ceil, holes={}, t=.16, base=None, reveal=None):
    """A plain room seen from inside. walls: one material, or a dict by side 'W' (x0) 'E' (x1) 'S' (z0) 'N' (z1); None leaves a side out. holes: side -> [(u0, u1, v0, v1)], u from the lower x or z."""
    w = walls if isinstance(walls, dict) else dict.fromkeys('WESN', walls)
    if floor: plate(floor, [(x0, z0), (x1, z0), (x1, z1), (x0, z1)], y0)
    if ceil: plate(ceil, [(x0, z0), (x1, z0), (x1, z1), (x0, z1)], y1, False)
    for k, p0, p1, sd in (('W', (x0 - t / 2, z0), (x0 - t / 2, z1), 'B'), ('E', (x1 + t / 2, z0), (x1 + t / 2, z1), 'A'), ('S', (x0, z0 - t / 2), (x1, z0 - t / 2), 'A'), ('N', (x0, z1 + t / 2), (x1, z1 + t / 2), 'B')):
        if not w.get(k): continue
        hs = holes.get(k, []); wall(w[k] if sd == 'A' else None, w[k] if sd == 'B' else None, p0, p1, y0, y1, t, hs, reveal or w[k])
        if base:
            u = 0; L = (z1 - z0) if k in 'WE' else (x1 - x0); cuts = sorted([(h[0], h[1]) for h in hs if h[2] <= y0 + .01]) + [(L, L)]
            for a, b in cuts:
                if a - u > .05:
                    q0, q1 = [((x0, z0 + v) if k == 'W' else (x1, z0 + v) if k == 'E' else (x0 + v, z0) if k == 'S' else (x0 + v, z1)) for v in (u, a)]; skirting(base, q0, q1, y0, .10, {'W': -1, 'E': 1, 'S': 1, 'N': -1}[k])
                u = b
STICK = [k for k in ATLAS['stickers'] if k.startswith('s')]; SCR = [k for k in ATLAS['scrawl'] if k.startswith('g')]
def stick_wall(p0, p1, y0, y1, n, side=1, size=(.07, .16), seed=1, scr=0, holes=(), clump=3):
    """Stickers the way they really land: in clumps, at hand height, over each other. p0-p1: a line on the face of the wall; side 1: the face looks to the left of it."""
    q = random.Random(seed); p0, p1 = np.array(p0, float), np.array(p1, float); L = np.linalg.norm(p1 - p0); d = (p1 - p0) / L; nn = np.array([-d[1], d[0]]) * side; c = [(q.uniform(0, L), q.uniform(y0 + .3, y1 - .3)) for _ in range(clump)]; i = 0
    for k in range(n * 3):
        if i >= n: break
        a, b = q.choice(c); u = q.gauss(a, L / 7 if L > 2 else .3); v = q.gauss(b, .28) if q.random() < .8 else q.uniform(y0, y1)
        if not (.1 < u < L - .1 and y0 + .06 < v < y1 - .06) or any(h[0] - .1 < u < h[1] + .1 and h[2] - .1 < v < h[3] + .1 for h in holes): continue
        i += 1; s = i <= scr; it = q.choice(SCR if s else STICK); asp = ATLAS['scrawl' if s else 'stickers'][it][4]; w = q.uniform(*size) * (2.6 if s else 1) * min(1.4, max(.75, asp ** .5)); c3 = (p0[0] + d[0] * u, v, p0[1] + d[1] * u); card('scrawl' if s else 'stickers', it, c3, (nn[0], 0, nn[1]), w, q.gauss(0, 9), lift=.001 + .0004 * (i % 8))
def paper(item, x, y, z, n, w=.21, roll=None, curl=.0, book='papers', lift=.002): card(book, item, (x, y, z), n, w, jit(2.5) if roll is None else roll, lift=lift, curl=curl)
def taped(item, x, y, z, n, w=.21, book='papers'):
    """A sheet held by four bits of tape."""
    a = ATLAS[book][item][4]; h = w / a; paper(item, x, y, z, n, w, 0, .004, book); nn = np.array(n, float); r = np.array([-nn[2], 0, nn[0]])
    for sx in (-1, 1):
        for sy in (-1, 1): c = np.array([x, y, z]) + nn * .0045 + r * sx * w * .46 + np.array([0, sy * h * .47, 0]); u = np.array([0, .012, 0]); quad('tape_w', c - r * .02 - u, c + r * .02 - u, c + r * .02 + u, c - r * .02 + u, nn)
def cable(pts, r=.006, mat='rubber', n=7): tube(mat, pts, r, n, .12, True, 4)
def conduit(mat, pts, r=.012, step=1.1):
    tube(mat, pts, r, 8, .05); a = np.array(pts, float)
    for i in range(len(a) - 1):
        L = np.linalg.norm(a[i + 1] - a[i])
        for k in range(int(L / step)): c = a[i] + (a[i + 1] - a[i]) * ((k + .5) * step / L); box('galva', c[0], c[1] - r - .004, c[2], .035, r * 2 + .008, .035, .002)
def clutter(items, x, y, z, room=None, col='none'):
    for (n, dx, dy, dz, ry) in items: put(n, x + dx, y + dy, z + dz, ry, room=room, col=col)
