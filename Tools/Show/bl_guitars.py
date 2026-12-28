exec(open('/Users/hostin/vibecoding/DaySheet/Tools/Show/bl_kit.py').read())
# Two guitars and a bass. Neck up, strings towards -Y, origin between the pickups. Low string on the viewer's left.

def spline(P, k=4):
    Q = []; n = len(P)
    for i in range(n):
        a, b, c, d = (V((*P[(i + j) % n][:2], 0)) for j in (-1, 0, 1, 2))
        if len(P[i]) > 2: Q.append((b.x, b.y)); continue                        # a corner stays a corner
        for q in range(k): t = q / k; v = .5 * ((2 * b) + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3); Q.append((v.x, v.y))
    return Q

SUPER = [(-.036, .150, 1), (-.058, .158), (-.080, .196), (-.104, .246), (-.130, .250), (-.146, .212), (-.141, .145), (-.123, .082), (-.121, .030), (-.141, -.030), (-.161, -.092), (-.155, -.150), (-.112, -.192), (-.040, -.204), (.040, -.199), (.112, -.180), (.157, -.132), (.167, -.070), (.151, -.008), (.126, .042), (.119, .084), (.129, .128), (.139, .172), (.124, .204), (.098, .200), (.076, .160), (.058, .118), (.038, .104, 1)]
SHARP = [(-.036, .150, 1), (-.060, .165), (-.092, .218), (-.118, .286, 1), (-.150, .205), (-.146, .130), (-.124, .066), (-.126, .010), (-.150, -.050), (-.172, -.118), (-.176, -.168, 1), (-.120, -.176), (-.050, -.178), (.020, -.192), (.100, -.214), (.168, -.226, 1), (.172, -.150), (.158, -.070), (.138, -.006), (.122, .050), (.121, .092), (.136, .150), (.156, .232, 1), (.112, .196), (.080, .150), (.060, .114), (.038, .104, 1)]
BASS = [(-.036, .190, 1), (-.056, .206), (-.074, .260), (-.092, .330), (-.118, .345), (-.136, .300), (-.138, .215), (-.120, .130), (-.114, .060), (-.134, -.020), (-.156, -.095), (-.150, -.165), (-.105, -.210), (-.030, -.222), (.050, -.214), (.120, -.186), (.160, -.130), (.166, -.060), (.146, .010), (.120, .070), (.110, .120), (.120, .170), (.124, .215), (.104, .236), (.082, .200), (.062, .160), (.038, .144, 1)]

def guitar(name, n, sb, st, line, body, edge, neck, hw='blackmetal', bass=False, inline=False, pos=(0, 0, 0)):
    c = fresh(name); g = Part(name); D = .044; zb = -.045 if not bass else -.06; T = -D / 2                      # zb: height of the bridge on the body
    g.plate(spline(line), D, edge, .009, 3, top=body); wn, wb = (.0068 * (n - 1) + .008, .0092 * (n - 1) + .010) if not bass else (.0095 * (n - 1) + .008, .0150 * (n - 1) + .012); sm = max(sb, st)
    f0 = T - .0075; joint = min(p[1] for p in line if len(p) > 2 and abs(p[0]) < .05) - .02
    # the string's length differs from low to high, so every fret has two ends
    def at(u, k): s = sb + (st - sb) * u; mid = (sb + st) / 2; return zb + (s * 2 ** (-k / 12)) + (sb - s) * .42 * 0 + (mid - s) * .38   # height of fret k at side u (0 low, 1 high)
    def half(z): q = (z - zb) / sm; return (wb + (wn - wb) * q) / 2
    top = at(0, 0) + .004; topT = at(1, 0) + .004
    # neck: half round, slimmer at the nut, running into the body
    R = []; Z = [joint - .0 + (max(top, topT) - joint) * i / 14 for i in range(15)]
    for z in Z: w = half(z); q = (z - joint) / (max(top, topT) - joint); d = .0235 - .004 * q + .012 * max(0, 1 - q * 9); R.append([g.bm.verts.new((math.cos(a) * w * .985, T - .001 + math.sin(a) * d * (1 if math.sin(a) > 0 else 0), z)) for a in [PI * i / 10 for i in range(11)]])
    fs = [g.bm.faces.new((a[i], a[i + 1], b[i + 1], b[i])) for a, b in zip(R, R[1:]) for i in range(10)]; fs.append(g.bm.faces.new(R[0])); g.take(fs, neck, True); bmesh.ops.recalc_face_normals(g.bm, faces=fs)
    # fingerboard
    e = [(-half(at(0, 24.6)), at(0, 24.6)), (half(at(1, 24.6)), at(1, 24.6)), (half(topT), topT), (-half(top), top)]; vs = [g.bm.verts.new((x, y, z)) for y in (f0, T) for x, z in e]; F = [g.bm.faces.new([vs[i] for i in q]) for q in ((0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0))]; bmesh.ops.recalc_face_normals(g.bm, faces=F); g.take(F, 'ebony', False)
    for k in range(1, 25): a, b = at(0, k), at(1, k); g.rod((-half(a) + .0008, f0 - .0002, a), (half(b) - .0008, f0 - .0002, b), .0012, 'steel', 6)
    for k in (3, 5, 7, 9, 12, 15, 17, 19, 21, 24):                              # small off-centre dots, two at the octaves
        for u in ((.12,) if k % 12 else (.12, .24)): z = (at(u, k) + at(u, k - 1)) / 2; x = -half(z) + 2 * half(z) * u; g.cyl(.0024, .0004, (x, f0 - .0002, z), 'white', 12, 'Y')
    g.rod((-half(top), f0 - .001, top), (half(topT), f0 - .001, topT), .0022, 'white', 8)
    # head, tipped back a little
    H = .165 if not bass else .20; zt = (top + topT) / 2; w0 = half(zt)
    ol = [(-w0, 0, 1), (-w0 - .014, .030), (-w0 - .017, H * .55), (-w0 - .008, H, 1), (0, H * .90), (w0 + .012, H * .97, 1), (w0 + .016, H * .5), (w0 + .012, .030), (w0, 0, 1)] if not inline else [(-w0, 0, 1), (-w0 - .010, .028), (-w0 - .008, .09), (-w0 + .006, H * 1.25, 1), (w0 + .004, H * 1.36, 1), (w0 + .020, H * .8), (w0 + .026, .05), (w0, 0, 1)]
    g.push((0, T + .006, zt - .002), (math.radians(-9), 0, 0)); g.plate(spline(ol), .0145, edge, .0018, 2, top='satin')
    xs = lambda i: -half(zb) * .0 + (-(n - 1) / 2 + i) * (wn - .008) / (n - 1); peg = []
    for i in range(n):
        if not inline: L = i < (n + 1) // 2; j = i if L else n - 1 - i; m = (n + 1) // 2; x = (-1 if L else 1) * (w0 - .004 + .006 * 0); z = .036 + (H - .062) * j / max(m - 1, 1); sx = -1 if L else 1
        else: x = -w0 + .006 + .0035 * i; z = .034 + (H * 1.12 - .02) * i / n; sx = -1; j = i
        x *= .86 if not inline else 1; g.cyl(.0032 if not bass else .005, .019, (x, -.013, z), hw, 12, 'Y'); g.cyl(.0055 if not bass else .009, .002, (x, -.0082, z), hw, 14, 'Y'); g.box((.013, .010, .016) if not bass else (.02, .012, .022), (x + sx * .006, .012, z), hw, .003); g.rod((x + sx * .008, .012, z), (x + sx * .026, .012, z), .0022, hw, 8); g.box((.012, .005, .015) if not bass else (.018, .006, .022), (x + sx * .033, .012, z), hw, .0024); peg.append((x, z))
    g.box((.022, .0012, .028), (0, -.0078, .018), 'satin', .0004); g.pop()
    # bridge: one small steel block per string, on a slant
    gap = (wb - .010) / (n - 1) if not bass else (wb - .012) / (n - 1); S = []
    for i in range(n):
        u = i / (n - 1); s = sb + (st - sb) * u; mid = (sb + st) / 2; z = zb + (mid - s) * .38; x = (-(n - 1) / 2 + i) * gap; bw = gap * .86
        g.box((bw, .008, .040 if not bass else .06), (x, T - .004, z - .010), hw, .0014); g.box((bw * .62, .006, .012), (x, T - .0095, z), 'steel', .001); g.cyl(.0022, .012, (x + bw * .28, T - .009, z - .017), 'steel', 8, 'Z')
        px, pz = peg[i]; a = math.radians(-9); hp = V((px, -.0195 * math.cos(a) - pz * math.sin(a) * -1 * 0 + T + .006 - .013 + pz * math.sin(-a) * 0 + pz * .158, zt + pz * .987)); r = [.00085, .00075, .0006, .0005, .00042, .00035, .0003, .00026][max(0, i + 8 - n)] if not bass else [.0017, .0014, .0011, .0009, .0007][i]
        nz = at(u, 0); nx = -half(nz) + .004 + (2 * half(nz) - .008) * u; g.rod((x, T - .0128, z - .022), (nx, f0 - .0042, nz + .002), r, 'steel' if i > n - 4 else 'bronze' if False else 'steel', 6); g.rod((nx, f0 - .0042, nz + .002), hp, r, 'steel', 6); S.append((x, z))
    # pickups follow the slant
    slant = math.atan2((sb - st) * .38, wb)
    for z, w in ((zb + .038, 1.02), (zb + .128 if not bass else zb + .115, .96)): g.box((wb * w + .006, .012, .036), (0, T - .003, z), 'black', .004, 3, (0, -slant * .8, 0)); [g.cyl(.0016, .0135, ((-(n - 1) / 2 + i) * gap * w, T - .0035, z), 'steel', 8, 'Y') for i in range(n)] if not bass else None
    kx, kz = .112, -.112
    for i, (x, z) in enumerate(((kx, kz + .03), (kx - .030, kz - .022)) if not bass else ((.118, -.05), (.112, -.095), (.090, -.135))): g.lathe([(.0088, 0), (.0092, .002), (.0085, .016), (.0072, .0172)], (x, T, z), hw, 20, 'Y') if False else g.cyl(.0088, .016, (x, T - .008, z), hw, 20, 'Y', .0012); g.box((.0012, .0014, .008), (x, T - .0163, z + .003), 'white')
    if not bass: g.cyl(.006, .003, (kx + .012, T - .0015, kz + .075), hw, 16, 'Y'); g.rod((kx + .012, T - .002, kz + .075), (kx + .012, T - .017, kz + .082), .0022, hw, 8); g.cyl(.0032, .004, (kx + .012, T - .018, kz + .0825), 'black', 10, 'Y')
    hx = min(line, key=lambda p: -p[1] + (0 if p[0] < 0 else 9)); g.cyl(.0075, .013, (hx[0] + .012, .004, hx[1] - .004), hw, 14, 'Z', .002); g.cyl(.0075, .012, (0, 0, min(p[1] for p in line) - .005), hw, 14, 'Z', .002); g.cyl(.008, .004, (.128, 0, -.168 if not bass else -.17), hw, 14, 'Z')
    g.box((.075, .0015, .052), (.055, D / 2 + .0004, -.10), 'satin', .0006); g.box((.052, .0015, .040), (0, D / 2 + .0004, joint + .034), hw, .0006)
    # strap, hanging in a loop behind
    a, b = V((hx[0] + .012, .006, hx[1] + .004)), V((0, .004, min(p[1] for p in line) - .010)); strap = Part(name + '_Strap'); P = [a, a + V((-.03, .03, .02)), V((-.17, .09, .10)), V((-.21, .10, -.10)), V((-.15, .08, -.30)), V((-.05, .04, -.30)), b]; Q = []
    for i in range(len(P) - 1):
        p0, p1, p2, p3 = P[max(i - 1, 0)], P[i], P[i + 1], P[min(i + 2, len(P) - 1)]
        for q in range(5): t = q / 5; Q.append(.5 * ((2 * p1) + (p2 - p0) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t + (3 * p1 - p0 - 3 * p2 + p3) * t ** 3))
    Q.append(P[-1]); prev = None; fs = []; L = 0; N = len(Q)
    for i, p in enumerate(Q): w = .026 * min(1, .35 + min(i, N - 1 - i) * .25); d = V((0, 1, .25)).normalized() * w; r = [strap.bm.verts.new(p + d), strap.bm.verts.new(p - d)]; fs += [strap.bm.faces.new((prev[0], prev[1], r[1], r[0]))] if prev else []; prev = r
    bmesh.ops.solidify(strap.bm, geom=fs, thickness=.0028); strap.take(list(strap.bm.faces), 'cloth', True); g.kids.append(strap)
    z5 = at(.3, 5.5); g.mark('HandL', (0, T + .012, z5), (0, 0, 0)); g.mark('HandR', (.004, T - .016, zb + .055), (0, 0, 0)); g.mark('Strap1', a); g.mark('Strap2', b); g.mark('Nut', (0, f0 - .004, at(.5, 0))); g.mark('Bridge', (0, T - .012, zb)); g.mark('StringBreak', (S[n - 6][0] if n > 5 else 0, T - .013, zb + .08)); g.mark('Jack', (.128, 0, -.172))
    o = g.build(c); o.location = pos; return c, o

A = guitar('Guitar8', 8, .711, .673, SUPER, 'burl', 'wood', 'maple', pos=(0, 0, 0)); frame(A[1], 2.6)
B = guitar('Guitar7', 7, .686, .660, SHARP, 'satin', 'satin', 'maple', inline=True, pos=(.7, 0, 0)); C = guitar('Bass5', 5, .889, .851, BASS, 'shell', 'shell', 'maple', hw='chrome', bass=True, pos=(1.4, 0, 0)); frame(B[1], 3)
for c, o in (A, B, C): was = o.location.copy(); o.location = (0, 0, 0); bpy.context.view_layer.update(); out(o.name, c); o.location = was
bpy.context.view_layer.update(); shot(ROOT + '/Captures/show_guitars.jpg', 1500, 1150, [A[1], B[1], C[1]], az=-14, el=6, dist=1.15); shot(ROOT + '/Captures/show_guitar_close.jpg', 1400, 1000, [A[1]], az=-28, el=12, dist=.62)
