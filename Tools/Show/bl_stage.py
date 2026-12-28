exec(open('/Users/hostin/vibecoding/DaySheet/Tools/Show/bl_kit.py').read())
# Everything else on and around the stage: stands, microphones, wedges, racks, cases, cables, loudspeakers, desks.
made = []
def done(name, c, o, d=2.4, az=-32, el=18): out(name, c); made.append(o); o.location = (V(((len(made) % 7) * 2.2, 3 + (len(made) // 7) * 2.4, 0)) if LIVE else V((0, 0, 0))); frame(o, d, az, el)
def begin(name): return fresh(name), Part(name)

def castor(g, x, y, h=.10, blue=True):
    g.box((.10, .08, .006), (x, y, h - .003), 'steel'); [g.box((.05, .004, h * .55), (x, y + s * .022, h * .62), 'steel', .001) for s in (-1, 1)]; g.cyl(h * .36, .030, (x, y, h * .36), 'blue' if blue else 'rubber', 18, 'Y', .004); g.cyl(.008, .05, (x, y, h * .36), 'chrome', 8, 'Y')

def flight(g, w, d, h, lid=.12, wheels=True, print_=(0, 0, .5, .5), handles=True, lidup=True, m='lam'):
    """A road case: laminated board, aluminium edges, ball corners, butterfly catches, recessed handles, blue castors. Origin on the floor, centre."""
    z0 = .10 if wheels else .0; e = .028; t = .0025; cz = z0 + h / 2
    g.box((w - .004, d - .004, h - .004), (0, 0, cz), m)
    for sx in (-1, 1):                                                         # edging along all twelve edges
        for sy in (-1, 1): g.box((e, t, h), (sx * (w / 2 - e / 2), sy * (d / 2), cz), 'alu', .0008, 1); g.box((t, e, h), (sx * (w / 2), sy * (d / 2 - e / 2), cz), 'alu', .0008, 1)
        for sz in (0, 1): z = z0 + sz * h; s = 1 if sz else -1; g.box((e, d, t), (sx * (w / 2 - e / 2), 0, z), 'alu', .0008, 1); g.box((t, d, e), (sx * (w / 2), 0, z - s * e / 2), 'alu', .0008, 1)
    for sy in (-1, 1):
        for sz in (0, 1): z = z0 + sz * h; s = 1 if sz else -1; g.box((w, e, t), (0, sy * (d / 2 - e / 2), z), 'alu', .0008, 1); g.box((w, t, e), (0, sy * (d / 2), z - s * e / 2), 'alu', .0008, 1)
    if lid:                                                                    # the lid seam with its tongue and groove
        z = z0 + h - lid if lidup else z0 + h * .5
        for sx in (-1, 1): g.box((.004, d + .004, .030), (sx * (w / 2 + .0006), 0, z), 'alu', .001, 1); g.box((.0045, d + .005, .002), (sx * (w / 2 + .001), 0, z), 'black')
        for sy in (-1, 1): g.box((w + .004, .004, .030), (0, sy * (d / 2 + .0006), z), 'alu', .001, 1); g.box((w + .005, .0045, .002), (0, sy * (d / 2 + .001), z), 'black')
        n = 1 if w < .5 else 2
        for i in range(n):
            for sy in (-1, 1): butterfly(g, ((i - (n - 1) / 2) * w * .56, sy * (d / 2 + .002), z), sy)
        for sx in (-1, 1): butterfly(g, (sx * (w / 2 + .002), 0, z), sx, True)
    for sx in (-1, 1):
        for sy in (-1, 1):
            for sz in (0, 1): ball(g, (sx * w / 2, sy * d / 2, z0 + sz * h), (sx, sy, 1 if sz else -1))
            if wheels: castor(g, sx * (w / 2 - .09), sy * (d / 2 - .08))
    if handles:
        for sx in (-1, 1): recess(g, (sx * (w / 2 + .002), 0, z0 + h * .45), sx)
        if w > .7:
            for sy in (-1, 1): recess(g, (w * .3, sy * (d / 2 + .002), z0 + h * .42), sy, False); recess(g, (-w * .3, sy * (d / 2 + .002), z0 + h * .42), sy, False)

def ball(g, p, s):
    k = .034; g.push(p); [g.box((k if a != 0 else .003, k if a != 1 else .003, k if a != 2 else .003), tuple((0 if a == b else -s[b] * k / 2) + (s[b] * .0015 if a == b else 0) for b in range(3)), 'chrome', .001, 1) for a in range(3)]; g.lathe([(0, -.012), (.008, -.0095), (.0118, -.004), (.0125, 0), (.0118, .004), (.008, .0095), (0, .012)], tuple(-x * .004 for x in s), 'chrome', 10); g.pop()

def butterfly(g, p, s, side=False):
    with g.push(p, (0, 0, (PI / 2 if side else 0) + (0 if s < 0 else PI))): g.box((.105, .004, .10), (0, -.001, -.01), 'chrome', .003); g.box((.088, .003, .080), (0, -.0025, -.012), 'steel', .003); g.cyl(.022, .005, (0, -.005, -.016), 'chrome', 18, 'Y', .001); g.box((.055, .003, .010), (0, -.0085, -.016), 'chrome', .001, 2, (0, .5, 0)); g.box((.03, .006, .028), (0, -.004, .026), 'chrome', .002)

def recess(g, p, s, side=True):
    with g.push(p, (0, 0, (PI / 2 if side else 0) + (0 if s < 0 else PI))): g.box((.165, .003, .125), (0, -.0005, 0), 'chrome', .003); g.box((.140, .0032, .10), (0, -.0008, 0), 'black', .002); g.tube([(-.052, -.004, .022), (-.050, -.009, -.016), (0, -.012, -.022), (.050, -.009, -.016), (.052, -.004, .022)], .0055, 'rubber', 8)

# ---------------------------------------------------------------- cases
for name, w, d, h, kw in (('Case_Trunk', 1.20, .60, .62, {}), ('Case_Half', .60, .60, .62, {}), ('Case_Cable', .80, .60, .50, {}), ('Case_Drums', 1.20, .80, .86, dict(lid=.14)), ('Case_Merch', .80, .60, .74, dict(lid=.10)), ('Case_Guitar', 1.18, .46, .20, dict(wheels=False, lid=.09, handles=False)), ('Case_Small', .52, .40, .26, dict(wheels=False, lid=.08)), ('Case_Lights', 1.0, .55, .70, dict(lid=.42))):
    c, g = begin(name); flight(g, w, d, h, **kw); z0 = 0 if kw.get('wheels') is False else .10; big = w > .7 and h > .3
    U = {'Case_Trunk': 0, 'Case_Half': 1, 'Case_Cable': 2, 'Case_Drums': 3, 'Case_Merch': 4, 'Case_Guitar': 5, 'Case_Small': 6, 'Case_Lights': 7}[name]; u, v = (U % 4) / 4, .75 - (U // 4) / 4
    if h > .22: s = min(w * .52, h * .8); lz = z0 + (h - kw.get('lid', .12)) * .5; [g.label(s, s * .5, (0 if big else 0, sy * (d / 2 + .0022), lz), 'stencil', '-Y' if sy < 0 else 'Y', (u, v + .125, u + .25, v + .25)) for sy in (-1, 1)]; g.label(d * .5, d * .25, (w * .5 + .0022, 0, z0 + h * .75 - .06), 'stencil', 'X', (u, v, u + .25, v + .125)); g.label(w * .34, w * .17, (-w * .22, -d * .12, z0 + h + .0022), 'stencil', 'Z', (u, v + .125, u + .25, v + .25), .12)
    else: g.label(w * .3, w * .15, (0, 0, z0 + h + .0022), 'stencil', 'Z', (u, v + .125, u + .25, v + .25)); g.box((.13, .02, .02), (0, -d / 2 - .012, h * .4), 'rubber', .006)
    r = random.Random(U)
    for i in range(5 if big else 2): q = r.randrange(16); a = r.uniform(.06, .12); side = r.choice(('-Y', 'X', 'Z')); lab = dict(zip(('-Y', 'X', 'Z'), ((r.uniform(-.38, .38) * w, -d / 2 - .0026, z0 + r.uniform(.12, .5) * h), (w / 2 + .0026, r.uniform(-.3, .3) * d, z0 + r.uniform(.12, .45) * h), (r.uniform(-.4, .4) * w, r.uniform(-.35, .35) * d, z0 + h + .0026))))[side]; g.label(a, a, lab, 'sticker', side, ((q % 4) / 4, (q // 4) / 4, (q % 4 + 1) / 4, (q // 4 + 1) / 4), r.uniform(-.4, .4))
    g.box((.16, .0012, .05), (w * .25, -d / 2 - .0025, z0 + h * .84), 'tape'); g.mark('HandL', (-w / 2 - .02, 0, z0 + h * .45)); g.mark('HandR', (w / 2 + .02, 0, z0 + h * .45)); done(name, c, g.build(c), 2.6)

# guitar vault, standing, open front with four guitars' worth of foam
c, g = begin('Case_Vault'); W, D_, H = .84, .52, 1.26
flight(g, W, D_, H, lid=0, handles=True); g.box((W - .10, .02, H - .10), (0, -D_ / 2 - .002, .10 + H / 2), 'black'); g.box((W - .12, .01, H * .22), (0, -D_ / 2 - .012, .10 + H * .16), 'felt', .004); [g.box((.012, .012, H - .12), (x, -D_ / 2 - .014, .10 + H / 2), 'felt') for x in (-.27, -.09, .09, .27)]; g.box((W - .12, .014, .05), (0, -D_ / 2 - .014, .10 + H * .80), 'felt', .004); g.label(.42, .21, (0, D_ / 2 + .0022, .85), 'stencil', 'Y', (0, .375, .25, .5)); done('Case_Vault', c, g.build(c), 2.6)

# ---------------------------------------------------------------- racks
def unit(g, z, u=1, face=0, w=.482, y=-.275, m='rackface'):
    h = .0445 * u; g.box((w, .006, h - .001), (0, y, z + h / 2), 'blackmetal', .0008); g.label(w - .002, h - .002, (0, y - .0034, z + h / 2), m, '-Y', (0, face / 16, 1, (face + u) / 16)); [g.cyl(.004, .003, (sx * (w / 2 - .010), y - .004, z + h * q), 'chrome', 8, 'Y') for sx in (-1, 1) for q in ((.5,) if u == 1 else (.2, .8))]
c, g = begin('Rack'); w, d, U_ = .56, .62, 12; h = U_ * .0445 + .07
for s in (-1, 1): g.box((.012, d, h), (s * (w / 2 - .006), 0, .10 + h / 2), 'lam'); g.box((w, d, .012), (0, 0, .10 + (h - .006 if s > 0 else .006)), 'lam'); g.box((.03, .004, h), (s * (w / 2 - .015), -d / 2, .10 + h / 2), 'alu', .001); g.box((.030, .004, h), (s * (w / 2 - .015), d / 2, .10 + h / 2), 'alu', .001); g.box((w, .004, .03), (0, -d / 2, .10 + (h - .015 if s > 0 else .015)), 'alu', .001); recess(g, (s * (w / 2 + .001), 0, .10 + h * .5), s)
for sx in (-1, 1):
    for sy in (-1, 1): castor(g, sx * (w / 2 - .07), sy * (d / 2 - .08)); [ball(g, (sx * w / 2, sy * d / 2, .10 + z), (sx, sy, 1 if z else -1)) for z in (0, h)]
z = .135
for u, f in ((3, 0), (1, 3), (3, 4), (1, 7), (1, 8), (1, 9), (1, 10), (1, 11)): unit(g, z, u, f); z += .0445 * u
for i in range(6): x = -.16 + i * .055; g.tube([(x, -.285, .47 + (i % 2) * .044), (x + .01, -.33, .44), (x + .03 * (i % 3 - 1), -.335, .34), (x * .6 + .04, -.30, .27)], .0032, 'rubber', 6)
g.box((.33, .24, .012), (-.03, .02, .10 + h + .012), 'laptop', .004); g.push((-.03, .145, .10 + h + .018), (math.radians(-14), 0, 0)); g.box((.33, .006, .215), (0, 0, .108), 'laptop', .003); g.label(.312, .195, (0, -.0034, .110), 'screen_daw', '-Y'); g.pop(); g.label(.30, .15, (-.03, .03, .10 + h + .0185), 'keys', 'Z'); g.tube([(.13, .02, .10 + h + .014), (.20, .06, .10 + h + .01), (.26, .20, .10 + h - .02), (.28, .30, .35)], .0025, 'rubber', 6)
for s in (-1, 1): g.rod((s * .2, .28, .10 + h), (s * .2, .28, .10 + h + .20), .005, 'black', 8); g.box((.028, .004, .13), (s * .2, .28, .10 + h + .24), 'black', .002)
g.mark('Laptop', (-.03, .0, .10 + h + .03)); done('Rack', c, g.build(c), 2.3, -24)

# ---------------------------------------------------------------- stands and microphones
def leg3(g, r=.30, z=.09, m='blackmetal', rot=0.): [(g.rod((0, 0, z), (math.cos(a) * r, math.sin(a) * r, .014), .009, m, 10), g.cyl(.013, .05, (math.cos(a) * r, math.sin(a) * r, .016), 'rubber', 10, 'X' if False else 'Z', .006)) for a in (rot, rot + 2.094, rot + 4.189)]; g.cyl(.028, .07, (0, 0, z), m, 16, bevel=.006)
def vocal(g, p, aim):
    a = V(p); d = V(aim).normalized(); g.push(tuple(a), tuple(d.to_track_quat('Z', 'Y').to_euler())); g.lathe([(.010, -.165), (.0125, -.16), (.0135, -.10), (.0185, -.02), (.0205, -.004), (.021, 0)], m='black', seg=20); g.lathe([(.0225, 0), (.0235, .004), (.0235, .010), (.0222, .014)], m='chrome', seg=24, caps=False); g.lathe([(.021, .012), (.0255, .026), (.0262, .040), (.022, .056), (.012, .067), (0, .070)], m='grille', seg=24, uvs=(8, 30)); g.pop()
c, g = begin('MicStand'); g.lathe([(.125, 0), (.128, .004), (.126, .012), (.05, .020), (.022, .026), (.016, .05)], m='blackmetal', seg=36); g.rod((0, 0, .03), (0, 0, .90), .0105, 'chrome', 14); g.rod((0, 0, .9), (0, 0, 1.52), .0075, 'chrome', 12); g.cyl(.017, .07, (0, 0, .90), 'blackmetal', 14, bevel=.004); g.cyl(.014, .05, (0, 0, 1.53), 'black', 14, bevel=.004); g.tube([(0, 0, 1.55), (0, -.02, 1.575), (0, -.05, 1.585)], .009, 'black', 8); vocal(g, (0, -.07, 1.60), (0, -.86, .5) if False else (0, .75, .55) if False else (0, .80, .45)); g.tube([(0, -.215, 1.52), (.01, -.23, 1.42), (.015, -.05, 1.2), (.016, .0, .9), (-.014, .006, .6), (.018, 0, .3), (.06, .05, .03), (.2, .25, .008), (.5, .35, .006)], .0032, 'rubber', 7); [g.box((.02, .024, .012), (0, 0, z), 'tape') for z in (1.2, .62)]; g.mark('Mouth', (0, .10, 1.65)); done('MicStand', c, g.build(c), 2.3, 30)
c, g = begin('MicBoom'); leg3(g, .32, .10, rot=.4); g.rod((0, 0, .1), (0, 0, .85), .010, 'blackmetal', 12); g.rod((0, 0, .85), (0, 0, 1.05), .0075, 'blackmetal', 12); g.cyl(.016, .06, (0, 0, .85), 'black', 14, bevel=.004); g.cyl(.02, .034, (0, 0, 1.06), 'black', 14, 'X', .004); g.rod((0, .22, .98), (0, -.42, 1.20), .0065, 'blackmetal', 10); vocal(g, (0, -.44, 1.21), (0, -.8, -.6)); g.tube([(0, -.31, 1.24), (.012, -.2, 1.13), (-.012, 0, 1.07), (.016, .01, .6), (.02, .03, .1), (.3, .3, .006)], .0032, 'rubber', 7); done('MicBoom', c, g.build(c), 2.3)
c, g = begin('GuitarStand'); [g.rod((0, .02, .50), (s * .20, -.16, .012), .009, 'blackmetal', 10) for s in (-1, 1)]; g.rod((0, .02, .50), (0, .26, .012), .009, 'blackmetal', 10); [g.cyl(.013, .03, p, 'rubber', 10) for p in ((-.20, -.16, .014), (.20, -.16, .014), (0, .26, .014))]; g.rod((0, .02, .46), (0, .055, .80), .008, 'blackmetal', 10); g.tube([(-.055, -.05, .835), (-.05, .03, .82), (0, .055, .80), (.05, .03, .82), (.055, -.05, .835)], .009, 'rubber', 8); [(g.rod((0, .0, .33), (s * .12, -.03, .30), .008, 'blackmetal', 8), g.tube([(s * .12, -.03, .30), (s * .12, -.10, .295), (s * .12, -.12, .325)], .010, 'rubber', 8)) for s in (-1, 1)]; g.mark('Rest', (0, -.055, .315 + .205), (math.radians(8), 0, 0)); done('GuitarStand', c, g.build(c), 2.3)

# ---------------------------------------------------------------- loudspeakers
def grille(g, w, h, p, face='-Y', tilt=0): g.label(w, h, p, 'grillecloth', face, (0, 0, w * 4, h * 4))
c, g = begin('Wedge'); prof = [(-.29, 0), (.20, 0), (.29, .10), (.29, .16), (-.12, .37), (-.29, .30)]; vs = [[g.bm.verts.new((x, y, z)) for y, z in prof] for x in (-.33, .33)]; fs = [g.bm.faces.new(vs[0]), g.bm.faces.new(vs[1][::-1])] + [g.bm.faces.new((vs[0][i], vs[1][i], vs[1][(i + 1) % 6], vs[0][(i + 1) % 6])) for i in range(6)]; bmesh.ops.recalc_face_normals(g.bm, faces=fs); g.take(fs, 'paint', False); es = list({e for f in fs for e in f.edges}); bmesh.ops.bevel(g.bm, geom=es, offset=.006, segments=2, affect='EDGES'); a, b = V((0, .29, .16)), V((0, -.12, .37)); u = (b - a).normalized(); n = V((0, -u.z, u.y)) * (1 if u.y < 0 else 1); n = V((0, .46, .89)); q = lambda x, t: tuple(a + u * t * (b - a).length + V((x, 0, 0)) + n * .004); g.ngon([q(.30, .06), q(-.30, .06), q(-.30, .94), q(.30, .94)], 'grillecloth', ((0, 0), (2.4, 0), (2.4, 1.6), (0, 1.6))); [g.box((.006, .13, .04), (s * .332, 0, .16), 'black', .002) for s in (-1, 1)]; done('Wedge', c, g.build(c), 2.4, 150)
c, g = begin('Sub'); g.box((.62, .72, .56), (0, 0, .28 + .02), 'paint', .008); grille(g, .58, .52, (0, -.3625, .30)); [g.box((.63, .04, .008), (0, -.355, z), 'blackmetal', .002) for z in (.045, .555)]; [recess(g, (s * .311, 0, .33), s) for s in (-1, 1)]; [g.cyl(.022, .02, (x, y, .01), 'rubber', 10) for x in (-.26, .26) for y in (-.3, .3)]; done('Sub', c, g.build(c), 2.4)
c, g = begin('Top'); vs = [[g.bm.verts.new((x, y, z)) for x, y in ((-.23, -.21), (.23, -.21), (.15, .21), (-.15, .21))] for z in (0, .72)]; fs = [g.bm.faces.new(vs[0][::-1]), g.bm.faces.new(vs[1])] + [g.bm.faces.new((vs[0][i], vs[0][(i + 1) % 4], vs[1][(i + 1) % 4], vs[1][i])) for i in range(4)]; bmesh.ops.recalc_face_normals(g.bm, faces=fs); g.take(fs, 'paint', False); bmesh.ops.bevel(g.bm, geom=list({e for f in fs for e in f.edges}), offset=.008, segments=2, affect='EDGES'); grille(g, .43, .69, (0, -.2125, .36)); g.box((.08, .003, .02), (.14, -.214, .05), 'alu', .001); done('Top', c, g.build(c), 2.4)
# the pocket pack and the ears
c, g = begin('EarPack'); g.box((.062, .021, .088), (0, 0, .044), 'black', .004, 3); g.box((.054, .002, .030), (0, -.0112, .062), 'screen', .001); g.cyl(.0065, .010, (-.018, 0, .092), 'blackmetal', 14); g.cyl(.0035, .008, (.012, 0, .092), 'chrome', 10); g.tube([(.024, 0, .088), (.026, 0, .13), (.03, .004, .17)], .0016, 'rubber', 6); g.box((.03, .006, .060), (0, .0135, .046), 'steel', .001); P = [(.012, 0, .098), (.02, .01, .13), (.05, .02, .17), (.09, .0, .18), (.12, -.03, .15), (.10, -.06, .11), (.05, -.05, .08)]; g.tube(P, .0014, 'clear', 6); [(g.tube([(.05, -.05, .08), (.03 + s * .03, -.08, .05), (.02 + s * .05, -.11, .02)], .0010, 'clear', 5), g.lathe([(0, 0), (.006, .001), (.008, .006), (.0065, .011), (.0032, .014), (.0032, .019), (0, .019)], (.02 + s * .05, -.115, .008), 'clear', 12)) for s in (-1, 1)]; g.label(.034, .012, (0, -.0115, .030), 'tape', '-Y'); done('EarPack', c, g.build(c), 2.6)
# front of house desk, small and digital, on a case; monitor desk is the same without the screens
c, g = begin('Desk'); flight(g, 1.0, .62, .66, lid=0); z = .76; prof = [(-.31, 0), (.31, 0), (.31, .17), (.24, .18), (-.06, .085), (-.31, .05)]; g.push((0, 0, z)); vs = [[g.bm.verts.new((x, y, h_)) for y, h_ in prof] for x in (-.46, .46)]; fs = [g.bm.faces.new(vs[0]), g.bm.faces.new(vs[1][::-1])] + [g.bm.faces.new((vs[0][i], vs[1][i], vs[1][(i + 1) % 6], vs[0][(i + 1) % 6])) for i in range(6)]; bmesh.ops.recalc_face_normals(g.bm, faces=fs); g.take(fs, 'satin', False); bmesh.ops.bevel(g.bm, geom=list({e for f in fs for e in f.edges}), offset=.005, segments=2, affect='EDGES')
sl = math.atan2(.035, .25)
for i in range(18):
    x = -.41 + i * .040 + (.02 if i > 15 else 0); y0, y1 = -.285, -.10; f = lambda y: .05 + (y + .31) * .14; g.box((.0035, .12, .001), (x, -.20, f(-.20) + .0008), 'black', 0, 1, (sl, 0, 0)); t = [.7, .65, .6, .6, .5, .55, .72, .7, .4, .62, .66, .3, .5, .68, .2, .6, .75, .75][i]; y = -.255 + .11 * t; g.box((.014, .024, .010), (x, y, f(y) + .006), 'white' if i > 15 else 'satin', .002, 2, (sl, 0, 0)); g.box((.015, .010, .003), (x, -.125, f(-.125) + .002), ('glow' if i % 5 == 1 else 'steel'), .001, 1, (sl, 0, 0)); g.box((.015, .010, .003), (x, -.105, f(-.105) + .002), 'steel', .001, 1, (sl, 0, 0))
    if i < 16: g.cyl(.0065, .012, (x, -.065, f(-.065) + .008), 'satin', 12)
n = V((0, -.302, .953)); A_ = V((0, -.05, .0905)); B_ = V((0, .235, .180)); q = lambda x, t: tuple(A_.lerp(B_, t) + V((x, 0, 0)) + n * .002); g.ngon([q(-.44, .06), q(.10, .06), q(.10, .94), q(-.44, .94)], 'screen_desk'); g.ngon([q(.12, .06), q(.44, .06), q(.44, .94), q(.12, .94)], 'panel'); g.pop()
g.tube([(.30, .25, .95), (.31, .28, 1.12), (.30, .18, 1.24), (.29, .08, 1.22)], .006, 'black', 8); g.cyl(.012, .05, (.288, .06, 1.21), 'black', 12, 'Y'); g.box((.05, .02, .002), (-.36, -.27, .823), 'tape'); g.box((.14, .20, .003), (.38, -.16, .855), 'paper', 0, 1, (.12, 0, .2)); g.mark('Work', (0, -.55, 0)); done('Desk', c, g.build(c), 2.2, -26, 34)

# ---------------------------------------------------------------- cable
def coil(g, p, r, n=7, t=.0045, m='rubber', seed=1):
    R = random.Random(seed); P = []
    for i in range(n * 14): a = i * 2 * PI / 14; k = R.uniform(-.012, .012); P.append((p[0] + math.cos(a) * (r + k), p[1] + math.sin(a) * (r + k) * .92, p[2] + t + (i // 14) * t * .8 + R.uniform(0, .004)))
    g.tube(P, t, m, 6, smooth=1); g.box((.03, .012, t * n * 1.5), (p[0] + r, p[1], p[2] + t * n * .5), 'tape', .003)
c, g = begin('CableCoil'); coil(g, (0, 0, 0), .15, 8); done('CableCoil', c, g.build(c), 2.6, -30, 40)
c, g = begin('CableRun'); R = random.Random(4)
for k in range(9): P = [(-1.5 + i * .3, (k - 4) * .008 + R.uniform(-.012, .012), .006 + (k % 3) * .007) for i in range(11)]; g.tube(P, .0038 + (k % 3) * .0012, 'rubber' if k != 4 else 'red', 6, smooth=2)
[g.box((.05, .13, .002), (x, 0, .028), 'gaff', .0004, 1, (0, 0, R.uniform(-.1, .1))) for x in (-1.2, -.4, .45, 1.25)]; done('CableRun', c, g.build(c), 1.6, -20, 35)
c, g = begin('Loom'); K = [(-.30, 0, .01), (-.12, .10, .012), (.12, .02, .012), (.20, -.16, .02), (.02, -.24, .03), (-.16, -.10, .035), (-.02, .06, .04), (.18, .08, .03), (.34, .22, .012)]; [g.tube([(x + R.uniform(-.012, .012) + (k % 3) * .008, y + R.uniform(-.012, .012) + (k // 3) * .008, z + (k % 3) * .006) for x, y, z in K], .0045, 'rubber', 6) for k in range(8)]; [g.box((.03, .07, .03), (x, y, .025), 'gaff', .008) for x, y in ((-.12, .10), (.02, -.24), (.18, .08))]; done('Loom', c, g.build(c), 2.2, -30, 35)
c, g = begin('StageBox'); g.box((.44, .24, .17), (0, 0, .095), 'blackmetal', .006); [g.cyl(.013, .004, (-.18 + (i % 8) * .0515, -.121, .055 + (i // 8) * .042), 'alu', 14, 'Y') for i in range(24)]; [g.cyl(.0105, .0045, (-.18 + (i % 8) * .0515, -.1212, .055 + (i // 8) * .042), 'black', 12, 'Y') for i in range(24)]; [g.tube([(-.18 + (i % 8) * .0515, -.125, .055 + (i // 8) * .042), (-.18 + (i % 8) * .0515, -.19, .045 + (i // 8) * .03), (-.15 + (i % 8) * .04, -.25, .008), (-.05 + (i % 8) * .02, -.5, .006)], .0032, 'rubber', 6) for i in (0, 1, 2, 3, 4, 6, 9, 10, 11, 13, 16, 17)]; g.tube([(.23, .05, .06), (.35, .1, .012), (.6, .2, .01), (1.0, .1, .01)], .009, 'rubber', 8); done('StageBox', c, g.build(c), 2.2, -25, 25)
c, g = begin('PowerDrop'); [g.box((.38, .055, .045), (0, y, .024), 'black', .006) for y in (0,)]; [g.cyl(.019, .004, (-.14 + i * .07, 0, .0475), 'satin', 16) for i in range(5)]; g.tube([(.19, 0, .02), (.3, .02, .01), (.5, -.1, .008), (.9, -.05, .008)], .0055, 'rubber', 7); [g.tube([(-.14 + i * .07, 0, .075), (-.13 + i * .07, .05, .09), (-.12 + i * .08, .14, .012), (-.1 + i * .12, .5, .008)], .0042, 'rubber', 6) or g.box((.034, .034, .034), (-.14 + i * .07, 0, .062), 'rubber', .008) for i in (0, 1, 3)]; done('PowerDrop', c, g.build(c), 2.2, -25, 35)

if not LIVE:
    x = 0; objs = []
    for o in made: w = max((o.matrix_world @ V(b)).x for b in o.bound_box) - min((o.matrix_world @ V(b)).x for b in o.bound_box); o.location.x = x + w / 2; x += w + .25; objs.append(o)
    bpy.context.view_layer.update(); S1 = [o for o in objs if o.name.startswith('Case') or o.name == 'Rack']; S2 = [o for o in objs if o not in S1]
    for i, o in enumerate(S1): o.location = ((i % 5) * 1.35, (i // 5) * 1.5, 0)
    for i, o in enumerate(S2): o.location = ((i % 6) * 1.1, (i // 6) * 1.3, 0)
    bpy.context.view_layer.update(); shot(ROOT + '/Captures/show_cases.jpg', 1500, 950, S1, -24, 26, 1.25); shot(ROOT + '/Captures/show_stage.jpg', 1600, 1000, S2, -24, 28, 1.2); shot(ROOT + '/Captures/show_rack.jpg', 1100, 1100, [bpy.data.objects['Rack']], -28, 18, 1.5); shot(ROOT + '/Captures/show_desk.jpg', 1300, 1000, [bpy.data.objects['Desk']], -20, 40, 1.4)
