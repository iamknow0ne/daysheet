exec(open('/Users/hostin/vibecoding/DaySheet/Tools/Show/bl_kit.py').read())
# Lamps, haze, a bit of truss, and the merch table. Lamp heads turn: Pan around the upright, Tilt around the side axis, light leaves along +Z of the head at rest.
made = []
def begin(n): return fresh(n), Part(n)
def done(n, c, o, d=2.4, az=-30, el=18): out(n, c); made.append(o); o.location = V(((len(made) % 7) * 1.4, -4 - (len(made) // 7) * 1.8, 0)) if LIVE else V((0, 0, 0)); frame(o, d, az, el)
def lens(name, r, at, m='lens', seg=28, dish=.012): p = Part(name); p.at = V(at); p.disc(r, (0, 0, 0), m, seg, dish=dish, rings=4); return p

c, g = begin('MovingHead'); g.box((.26, .20, .075), (0, 0, .045), 'black', .012, 3); g.box((.16, .003, .035), (0, -.1005, .047), 'screen', .002); [g.box((.02, .18, .03), (s * .135, 0, .05), 'black', .006) for s in (-1, 1)]; [g.cyl(.012, .01, (x, y, .005), 'rubber', 10) for x in (-.1, .1) for y in (-.075, .075)]; g.tube([(.06, .10, .04), (.08, .16, .02), (.2, .25, .008), (.42, .22, .006)], .0045, 'rubber', 6)
pan = Part('Pan'); pan.at = V((0, 0, .085)); pan.cyl(.075, .022, (0, 0, .011), 'black', 28, bevel=.004); pan.box((.25, .10, .03), (0, 0, .036), 'black', .010, 3); [pan.box((.030, .11, .20), (s * .118, 0, .125), 'black', .013, 3) for s in (-1, 1)]
tilt = Part('Tilt'); tilt.at = V((0, 0, .165)); tilt.lathe([(.060, -.115), (.074, -.10), (.080, -.03), (.080, .05), (.074, .085), (.070, .100)], m='black', seg=30); [tilt.lathe([(.0805, z), (.083, z + .002), (.083, z + .006), (.0805, z + .008)], m='blackmetal', seg=30, caps=False) for z in (-.07, -.045, -.02)]; [tilt.cyl(.022, .04, (s * .088, 0, 0), 'black', 16, 'X') for s in (-1, 1)]; tilt.kids.append(lens('Lens', .060, (0, 0, .101))); pan.kids.append(tilt); g.kids.append(pan); done('MovingHead', c, g.build(c), 2.8)
c, g = begin('LedBar'); g.box((1.0, .07, .09), (0, .01, .10), 'black', .008); [g.box((.02, .10, .10), (s * .46, .01, .05), 'blackmetal', .004) for s in (-1, 1)]; q = Part('Lens'); q.at = V((0, -.026, .10)); [q.disc(.040, (-.4375 + i * .125, -.0, 0), 'lens', 20, 'Y', .008, 3) for i in range(8)]; g.kids.append(q); done('LedBar', c, g.build(c), 2.2)
c, g = begin('Blinder'); g.box((.42, .12, .22), (0, .03, .25), 'black', .01); g.tube([(-.23, .03, .25), (-.23, .03, .02), (0, .03, .008), (.23, .03, .02), (.23, .03, .25)], .010, 'blackmetal', 8, smooth=2); [g.lathe([(.092, -.02), (.096, .012), (.090, .014)], (s * .10, -.034, .25), 'blackmetal', 24, 'Y', caps=False) for s in (-1, 1)]; q = Part('Lens'); q.at = V((0, -.034, .25)); [q.disc(.088, (s * .10, 0, 0), 'lens', 26, 'Y', -.03, 4) for s in (-1, 1)]; g.kids.append(q); done('Blinder', c, g.build(c), 2.4)
c, g = begin('Strobe'); g.box((.46, .10, .20), (0, .02, .22), 'black', .008); g.tube([(-.25, .02, .22), (-.25, .02, .02), (.25, .02, .02), (.25, .02, .22)], .009, 'blackmetal', 8, smooth=1); q = Part('Lens'); q.at = V((0, -.0315, .22)); q.label(.42, .15, (0, 0, 0), 'lens', '-Y'); g.kids.append(q); done('Strobe', c, g.build(c), 2.4)
c, g = begin('ParLed'); g.push((0, .02, .17), (math.radians(68), 0, 0)); g.lathe([(.05, -.08), (.088, -.06), (.095, .05), (.095, .062), (.090, .062)], m='black', seg=28); g.pop(); g.tube([(-.11, .02, .17), (-.112, .02, .02), (0, .06, .012), (.112, .02, .02), (.11, .02, .17)], .008, 'blackmetal', 8, smooth=2); q = Part('Lens'); q.at = V((0, .02 - .058 * math.sin(math.radians(68)), .17 + .058 * math.cos(math.radians(68)))); q.push((0, 0, 0), (math.radians(68), 0, 0)); q.disc(.088, (0, 0, 0), 'lens', 26, 'Z', .004, 3); q.pop(); g.kids.append(q); done('ParLed', c, g.build(c), 2.6)
c, g = begin('Hazer'); g.box((.30, .42, .26), (0, 0, .16), 'blackmetal', .012); g.cyl(.055, .02, (0, -.215, .19), 'black', 20, 'Y'); [g.box((.18, .004, .006), (0, .2115, .12 + i * .022), 'black') for i in range(6)]; g.tube([(-.10, 0, .29), (-.09, 0, .33), (.09, 0, .33), (.10, 0, .29)], .008, 'rubber', 8); g.lathe([(0, 0), (.06, .002), (.062, .01), (.062, .17), (.03, .20), (.018, .21), (.018, .23), (0, .23)], (.24, .05, 0), 'clear', 16); g.tube([(.24, .05, .22), (.2, .05, .32), (.12, .05, .26)], .004, 'clear', 6); g.box((.10, .003, .05), (-.05, -.2115, .27), 'screen', .002); g.mark('Mouth', (0, -.24, .19)); done('Hazer', c, g.build(c), 2.4)
c, g = begin('Fan'); g.lathe([(.17, 0), (.18, .02), (.18, .10), (.17, .12)], (0, -.06, .21), 'blackmetal', 28, 'Y', caps=False); [g.lathe([(k, 0), (k + .003, .002), (k, .004)], (0, -.062, .21), 'blackmetal', 24, 'Y', caps=False) for k in (.05, .09, .13, .165)]; g.cyl(.03, .05, (0, 0, .21), 'black', 16, 'Y'); [g.box((.05, .006, .13), (math.sin(a) * .09, 0, .21 + math.cos(a) * .09), 'black', .002, 1, (0, a, .5)) for a in (0, 1.257, 2.513, 3.77, 5.027)]; g.tube([(-.19, 0, .21), (-.15, 0, .02), (.15, 0, .02), (.19, 0, .21)], .009, 'blackmetal', 8, smooth=1); done('Fan', c, g.build(c), 2.4)
c, g = begin('Truss'); w = .145
for x in (-w, w):
    for z in (-w, w): g.rod((-1.0, x, z), (1.0, x, z), .025, 'alu', 12)
for k in range(8):
    a, b = -1 + k * .25, -.75 + k * .25; f = 1 if k % 2 else -1
    for s in (-w, w): g.rod((a, s, -w * f), (b, s, w * f), .008, 'alu', 7); g.rod((a, -w * f, s), (b, w * f, s), .008, 'alu', 7)
for x in (-1, 1): [g.rod((x, -w, z), (x, w, z), .012, 'alu', 8) or g.rod((x, z, -w), (x, z, w), .012, 'alu', 8) for z in (-w, w)]
done('Truss', c, g.build(c), 2.0)

# merch: shirts folded and hung, records, tins, a float box, the reader that never finds the network
def folded(g, p, n, m='cloth', w=.27, d=.31): [g.box((w + R.uniform(-.006, .006), d + R.uniform(-.006, .006), .019), (p[0] + R.uniform(-.004, .004), p[1] + R.uniform(-.004, .004), p[2] + .0095 + i * .0185), m, .007, 3, (0, 0, R.uniform(-.03, .03))) for i in range(n)]; g.label(.15, .15, (p[0], p[1] - .02, p[2] + n * .0185 + .0022), 'print', 'Z')
def hung(g, p, m='cloth', hood=False, s=1.):
    ol = [(-.10, .02), (-.23, -.03), (-.34, -.20), (-.26, -.25), (-.235, -.17), (-.235, -.70), (0, -.715), (.235, -.70), (.235, -.17), (.26, -.25), (.34, -.20), (.23, -.03), (.10, .02), (.05, -.03), (0, -.045), (-.05, -.03)] if not hood else [(-.11, .03), (-.24, -.02), (-.37, -.36), (-.36, -.62), (-.30, -.63), (-.25, -.28), (-.25, -.72), (0, -.73), (.25, -.72), (.25, -.28), (.30, -.63), (.36, -.62), (.37, -.36), (.24, -.02), (.11, .03), (.06, .10), (0, .12), (-.06, .10)]
    g.push(p); g.plate([(x * s, z * s) for x, z in ol], .024, m, .009, 2); g.label(.30 * s, .30 * s, (0, -.0135, -.26 * s), 'print', '-Y'); g.tube([(-.16 * s, 0, -.01), (0, 0, .045), (.16 * s, 0, -.01)], .005, 'black', 6, smooth=1); g.tube([(0, 0, .045), (0, 0, .075), (.02, 0, .095), (0, 0, .11), (-.015, 0, .10)], .0022, 'steel', 6); g.pop()
R = random.Random(3); c, g = begin('MerchTable'); Z = .74
g.box((1.83, .76, .03), (0, 0, Z - .015), 'ply', .004); n = 60
for face in range(3):
    prev = None; fs = []; L = 1.86 if face == 0 else .78
    for i in range(n + 1): u = -L / 2 + L * i / n; w_ = .014 * math.sin(i * 1.3) + .008 * math.sin(i * .37 + face); p = (u, -.395 - w_) if face == 0 else ((-.93 - w_) if face == 1 else (.93 + w_), u); r_ = [g.bm.verts.new((*p, Z + .003)), g.bm.verts.new((p[0], p[1], .015))]; prev and fs.append(g.bm.faces.new((prev[0], prev[1], r_[1], r_[0]))); prev = r_
    g.take(fs, 'cloth', True)
g.box((1.86, .79, .004), (0, 0, Z + .003), 'cloth', .001); [g.box((.03, .5, Z - .03), (x, 0, (Z - .03) / 2), 'blackmetal', .004) for x in (-.8, .8)]
for i, x in enumerate((-.75, -.44, -.13)): folded(g, (x, .14, Z + .005), 4 + i, 'cloth'); folded(g, (x, -.20, Z + .005), 3 + (i * 2) % 3, 'cloth')
[g.box((.315, .004, .315), (.18 + i * .012, .02 + i * .007, Z + .16), 'card' if i % 3 else 'paper', .001, 1, (-.28, 0, 0)) for i in range(14)]; g.box((.36, .26, .13), (.25, .08, Z + .07), 'card', .003); g.box((.24, .18, .075), (.62, .16, Z + .043), 'steel', .006); g.box((.10, .025, .012), (.62, .16, Z + .086), 'black', .004); g.box((.075, .15, .02), (.55, -.12, Z + .02), 'black', .008, 3, (.10, 0, .2)); g.label(.055, .06, (.553, -.095, Z + .0365), 'screen', 'Z', tilt=.2); g.box((.21, .004, .29), (.80, -.05, Z + .15), 'ply', .001, 1, (-.2, 0, -.2)); g.push((.80, -.054, Z + .15), (-.2, 0, -.2)); g.label(.20, .28, (0, -.001, 0), 'paper', '-Y'); g.pop()
[g.cyl(.022, .006, (.34 + (i % 6) * .035, -.24 + (i // 6) * .035, Z + .009 + (i * 7 % 3) * .002), ('red', 'white', 'black')[i % 3], 14) for i in range(18)]; [g.rod((-.02 + i * .012, -.33, Z + .012), (.10 + i * .012, -.29 + i * .004, Z + .012), .0045, 'black', 8) for i in range(3)]
for s in (-1, 1): g.rod((s * .92, .62, 0), (s * .92, .62, 2.15), .017, 'blackmetal', 10); g.rod((s * .92, .40, .015), (s * .92, .86, .015), .014, 'blackmetal', 8)
[g.rod((-.92, .62, z), (.92, .62, z), .012, 'blackmetal', 8) for z in (2.15, 1.22)]
for i, (x, m, h_) in enumerate(((-.62, 'cloth', 0), (0, 'white', 0), (.62, 'cloth', 1))): hung(g, (x, .60, 2.03), m, h_, .92)
for i in range(3): folded(g, (-.6 + i * .6, .62, .02), 0) if False else g.box((.5, .38, .32), (-.6 + i * .6, .22, .17), 'card', .004); 
g.tube([(-.9, .6, 2.12), (-.5, .57, 2.10), (0, .57, 2.13), (.5, .57, 2.10), (.9, .6, 2.12)], .004, 'black', 6); [g.cyl(.011, .03, (-.8 + i * .2, .565, 2.085), 'glow', 8) for i in range(9)]
g.mark('Seller', (0, .95, 0)); g.mark('Buyer', (0, -.95, 0)); g.mark('Sign', (-.02, -.27, Z + .01)); done('MerchTable', c, g.build(c), 1.9, -25, 16)
c, g = begin('Shirt'); folded(g, (0, 0, 0), 1); done('Shirt', c, g.build(c), 3)
c, g = begin('Poster'); g.plate([(-.21, -.297), (.21, -.297), (.21, .297), (-.21, .297)], .001, 'paper'); done('Poster', c, g.build(c), 3)
# small hands-on things for the jobs
c, g = begin('Tuner'); g.box((.05, .028, .034), (0, 0, .03), 'black', .006, 3); g.label(.042, .026, (0, -.0145, .031), 'screen', '-Y'); g.box((.03, .02, .02), (0, .01, .005), 'rubber', .005); done('Tuner', c, g.build(c), 3)
c, g = begin('Mug'); g.lathe([(.028, 0), (.036, .003), (.041, .05), (.043, .092), (.041, .093), (.038, .05), (.032, .008), (0, .008)], m='white', seg=24); g.lathe([(0, .078), (.040, .078)], m='wood', seg=24, caps=False); done('Mug', c, g.build(c), 3)
c, g = begin('PaperCup'); g.lathe([(.024, 0), (.025, 0), (.035, .088), (.0365, .089), (.034, .087), (.024, .003), (0, .003)], m='paper', seg=22); g.lathe([(0, .078), (.0335, .078)], m='wood', seg=22, caps=False); done('PaperCup', c, g.build(c), 3)
if not LIVE:
    x = 0
    for o in made: w = max(b[0] for b in o.bound_box) - min(b[0] for b in o.bound_box) if o.type == 'MESH' else 1; o.location.x = x + w / 2; x += w + .2
    bpy.context.view_layer.update(); A = lambda *n: [q for k in n for q in bpy.data.collections[k].objects]; bpy.data.collections['Truss'].objects[0].location = (.8, .8, .9); bpy.context.view_layer.update(); shot(ROOT + '/Captures/show_lamps.jpg', 1500, 750, A('MovingHead', 'LedBar', 'Blinder', 'Strobe', 'ParLed', 'Hazer', 'Fan'), -20, 18, .95); shot(ROOT + '/Captures/show_merch.jpg', 1200, 1000, A('MerchTable'), -22, 14, 1.3)
