exec(open('/Users/hostin/vibecoding/DaySheet/Tools/Show/bl_kit.py').read())
# A metal kit on its riser. The drummer sits at +Y and looks towards -Y (the audience), so their right hand is at -X.
IN = .0254
def shell(g, d, h, loc, rot=(0, 0, 0), m='shell', lugs=8, top='head', bottom='head', hoop='blackmetal'):
    """One drum, axis up, batter side at +Z. d and h in inches."""
    r, H = d * IN / 2, h * IN
    with g.push(loc, rot):
        g.lathe([(r - .006, -H / 2), (r, -H / 2 + .001), (r, H / 2 - .001), (r - .006, H / 2)], m=m, seg=48, caps=False, uvs=(r * 6.28, 1)); g.lathe([(r - .0065, H / 2), (r - .0065, -H / 2)], m='ply', seg=48, caps=False)
        for z, s, hm in ((H / 2, 1, top), (-H / 2, -1, bottom)):
            if hm: g.disc(r - .002, (0, 0, z + s * .004), hm, 48, dish=0, rings=5); g.lathe([(r - .004, z + s * .003), (r + .001, z + s * .006), (r + .004, z + s * .003)], m='white', seg=48, caps=False)
            g.lathe([(r + .001, z + s * .013), (r + .0055, z + s * .0135), (r + .0065, z + s * .004), (r + .012, z + s * .002), (r + .012, z - s * .001), (r + .004, z - s * .001)], m=hoop, seg=48, caps=False)
        for i in range(lugs):
            a = 2 * PI * (i + .5) / lugs; x, y = math.cos(a), math.sin(a); L = min(.055, H * .32)
            for s in (1, -1):
                with g.push((x * (r + .009), y * (r + .009), s * (H / 2 - L * .62)), (0, 0, a)): g.box((.016, .019, L * .62), m=hoop, bevel=.004, seg=2)
                g.rod((x * (r + .0095), y * (r + .0095), s * (H / 2 - L * .5)), (x * (r + .0095), y * (r + .0095), s * (H / 2 + .012)), .0028, 'chrome', 6); g.cyl(.0055, .006, (x * (r + .0095), y * (r + .0095), s * (H / 2 + .013)), 'chrome', 8)

def tripod(g, x, y, h, spread=.27, rot=0., r=.0125, m='chrome'):
    """A double-braced stand up to height h, with its rubber feet, clamps and wing screws."""
    for k in range(3):
        a = rot + k * 2 * PI / 3; c, s = math.cos(a), math.sin(a); f = (x + c * spread, y + s * spread, .012); t = (x + c * .012, y + s * .012, min(.34, h * .5)); n = (-s * .006, c * .006, 0)
        for q in (1, -1): g.rod((f[0] + n[0] * q, f[1] + n[1] * q, f[2]), (t[0] + n[0] * q, t[1] + n[1] * q, t[2]), .0042, m, 6); g.rod((x + c * spread * .5 + n[0] * q, y + s * spread * .5 + n[1] * q, t[2] * .52), (x + c * .012, y + s * .012, .06), .0036, m, 6)
        g.cyl(.014, .024, (f[0], f[1], .012), 'rubber', 10, r2=.010)
    a = min(.42, h * .55); b = a + (h - a) * .55; g.rod((x, y, .05), (x, y, a), r, m, 14); g.rod((x, y, a), (x, y, b), r * .78, m, 12); g.rod((x, y, b), (x, y, h), r * .58, m, 10)
    for z, q in ((a, r), (b, r * .78), (min(.34, h * .5), r)): g.cyl(q * 1.5, .032, (x, y, z), 'blackmetal', 14, bevel=.003); g.rod((x + q, y, z), (x + q + .03, y, z), .003, 'chrome', 6); g.box((.006, .022, .012), (x + q + .032, y, z), 'chrome', .002)

def cymbal(name, d, loc, rot, kind='crash', m='brass'):
    """Origin at the hole, so it can swing."""
    r = d * IN / 2; p = Part(name); p.at = V(loc); B = r * .2; h = r * (.13 if kind != 'splash' else .16)
    if kind == 'china': q = [(.006, h), (B * .6, h * .97), (B, h * .62), (B * 1.05, h * .55), (r * .78, .0), (r * .80, .001), (r * .92, h * .34), (r, h * .5)]
    elif kind == 'hat': q = [(.006, h), (B * .6, h * .95), (B, h * .5), (r * .6, h * .26), (r, 0)]
    else: q = [(.006, h), (B * .55, h * .96), (B * .95, h * .62), (B * 1.12, h * .5), (r * .5, h * .33), (r * .8, h * .12), (r, 0)]
    with p.push((0, 0, 0), rot):
        for off, flip in ((0, 0), (-.0014, 1)):
            fs = p.lathe([(a, b - h + off) for a, b in q], m=m, seg=64, caps=False)
            for f in fs:
                for l in f.loops: c = l.vert.co; I = p.stack[-1].inverted() @ c; l[p.uv].uv = (.5 + I.x / r / 2, .5 + I.y / r / 2)
                if flip: f.normal_flip()
        p.lathe([(r, -h), (r + .0004, -h - .0007), (r, -h - .0014)], m=m, seg=64, caps=False); p.cyl(.016, .008, (0, 0, .006), 'felt', 14); p.cyl(.016, .008, (0, 0, -.010 - h * .1), 'felt', 14); p.cyl(.0035, .03, (0, 0, .012), 'chrome', 8); p.box((.028, .006, .010), (0, 0, .020), 'chrome', .002)
    return p

def boom(g, x, y, h, tip, rot=0., spread=.27):
    tripod(g, x, y, h, spread, rot); a, t = V((x, y, h)), V(tip); d = (t - a).normalized(); g.rod(a - d * .16, t, .0058, 'chrome', 10); g.cyl(.013, .03, tuple(a), 'blackmetal', 12, 'X', .003); g.cyl(.013, .022, tuple(t - d * .01), 'blackmetal', 12, bevel=.003); g.cyl(.011, .05, tuple(a - d * .16), 'blackmetal', 12)

def clipmic(g, loc, aim):
    a, b = V(loc), V(aim); d = (b - a).normalized(); g.rod(a, a + d * .05, .011, 'black', 12); g.rod(a + d * .05, a + d * .058, .0118, 'grille', 12, .009); g.rod(a, a - d * .03, .008, 'black', 10); g.tube([a - d * .03, a - d * .09 + V((0, 0, -.02)), a - d * .10 + V((.02, .02, -.18))], .0028, 'rubber', 6)

def kit():
    c = fresh('DrumKit'); g = Part('DrumKit'); Z = .40; R = Part('Riser')
    # riser: aluminium frame, black deck, legs with braces, a skirt that has seen a few years, and a rug
    g.box((2.08, 2.08, .045), (0, .18, Z - .0225), 'ply', 0); g.box((2.0, 2.0, .002), (0, .18, Z + .0006), 'black')
    for sx in (-1, 1): g.box((.04, 2.1, .06), (sx * 1.045, .18, Z - .03), 'alu', .004); g.box((2.1, .04, .06), (0, .18 + sx * 1.045, Z - .03), 'alu', .004)
    for sx in (-1, 1):
        for sy in (-1, 1): g.rod((sx * .98, .18 + sy * .98, 0), (sx * .98, .18 + sy * .98, Z - .06), .024, 'alu', 12); g.cyl(.032, .02, (sx * .98, .18 + sy * .98, .01), 'rubber', 12)
    n = 44
    for side in range(3):                                                        # skirt in soft folds, open at the back
        prev = None; fs = []
        for i in range(n + 1): u = -1.03 + 2.06 * i / n; w = .012 * math.sin(i * 1.9) + .006 * math.sin(i * .7 + side); p = (u, .18 - 1.066 - w) if side == 0 else (-1.066 - w, .18 + u) if side == 1 else (1.066 + w, .18 + u); r = [g.bm.verts.new((*p, Z - .055)), g.bm.verts.new((p[0], p[1], .005 + .008 * abs(math.sin(i * 1.3))))]; prev and fs.append(g.bm.faces.new((prev[0], prev[1], r[1], r[0]))); prev = r
        g.take(fs, 'cloth', True)
    g.push((0, 0, Z)); g.box((1.7, 1.55, .006), (0, .22, .004), 'rug', .001)
    # kick
    with g.push((0, -.12, .295), (PI / 2, 0, 0)): shell(g, 22, 18, (0, 0, 0), lugs=10, top='kickhead', bottom='head')
    for s in (-1, 1): g.rod((s * .27, -.20, .20), (s * .37, -.27, .012), .007, 'chrome', 8); g.cyl(.012, .02, (s * .37, -.27, .012), 'rubber', 10); g.box((.03, .05, .03), (s * .275, -.19, .21), 'blackmetal', .005)
    # snare on its stand, toms on a rack from the kick, one floor tom each side of comfort
    shell(g, 14, 6.5, (.20, .37, .62), (.10, .05, 0), 'blackmetal', 10, 'snarehead', 'head', 'chrome'); tripod(g, .20, .38, .50, .23, .4); [g.rod((.20, .38, .50), (.20 + math.cos(a) * .185, .38 + math.sin(a) * .185, .555), .005, 'chrome', 6) for a in (0, 2.1, 4.2)]
    g.box((.03, .02, .05), (.38, .37, .62), 'chrome', .004)
    shell(g, 10, 8, (.16, .02, .86), (.36, 0, 0), lugs=6, top='head'); shell(g, 12, 9, (-.17, .02, .845), (.36, 0, 0), lugs=6, top='head')
    for x in (.16, -.17): g.rod((x * .35, -.08, .56), (x * .35, -.10, .74), .010, 'chrome', 10); g.rod((x * .35, -.10, .74), (x * .75, -.075, .80), .008, 'chrome', 8); g.cyl(.017, .035, (x * .35, -.10, .74), 'blackmetal', 12, bevel=.004)
    shell(g, 16, 15, (-.52, .32, .42), (.04, -.03, 0), lugs=8, top='head')
    for k in range(3): a = 2 * PI * k / 3 + .5; x, y = -.52 + math.cos(a) * .222, .32 + math.sin(a) * .222; g.rod((x, y, .55), (x, y, .012), .006, 'chrome', 8); g.box((.026, .026, .05), (x, y, .46), 'blackmetal', .005); g.cyl(.013, .024, (x, y, .012), 'rubber', 10)
    # hats
    hx, hy = .53, .30; tripod(g, hx, hy, .84, .24, 2.6); g.rod((hx, hy, .84), (hx, hy, 1.0), .0035, 'chrome', 8); g.box((.075, .27, .008), (hx - .02, hy + .10, .055), 'blackmetal', .003, 2, (.28, 0, .1)); g.box((.075, .30, .008), (hx - .02, hy + .10, .010), 'blackmetal', .003, 2, (0, 0, .1))
    bh = cymbal('HatBottom', 14, (hx, hy, .862), (PI, 0, 0), 'hat', 'bronze'); th = cymbal('HatTop', 14, (hx, hy, .905), (0, 0, 0), 'hat', 'bronze')
    C = [bh, th]
    for nm, d, tip, rot, st, k, m in (('Crash1', 18, (.60, -.20, 1.24), (.24, .16, 0), (.80, -.38, .95), 'crash', 'brass'), ('Crash2', 19, (-.40, -.32, 1.27), (.26, -.12, 0), (-.62, -.52, .95), 'crash', 'brass'), ('Ride', 21, (-.80, .02, 1.00), (.20, -.22, 0), (-.98, -.22, .80), 'ride', 'bronze'), ('China', 18, (-1.0, .42, 1.22), (.16, -.42, 0), (-.98, .66, .88), 'china', 'brass'), ('Splash', 10, (.0, -.22, 1.20), (.3, 0, 0), (.22, -.52, 1.0), 'splash', 'brass')):
        boom(g, *st, tuple(V(tip) - V((0, 0, .03))), spread=.24, rot=hash(nm[-1]) % 3 if False else len(nm)); C.append(cymbal(nm, d, tip, rot, k, m))
    # double pedal
    for x in (0, .30): g.box((.092, .31, .008), (x, .30, .008), 'blackmetal', .003); g.box((.080, .26, .008), (x, .315, .055), 'alu', .003, 2, (.30, 0, 0)); [g.rod((x + s * .055, .19, .01), (x + s * .055, .19, .20), .009, 'blackmetal', 8) for s in (-1, 1)]; g.rod((x - .06, .19, .20), (x + .06, .19, .20), .007, 'chrome', 10)
    g.rod((.06, .19, .20), (.24, .19, .20), .0065, 'chrome', 8)
    bt = Part('Beater'); bt.at = V((0, .19, .60)); [(bt.rod((x, 0, 0), (x, .05, .14), .0035, 'chrome', 8), bt.cyl(.024, .04, (x, .055, .15), 'felt', 14, 'Y', .006)) for x in (-.022, .022)]
    # throne
    tripod(g, 0, .80, .44, .25, .5, .016); g.lathe([(.10, .44), (.165, .455), (.175, .50), (.165, .525), (.10, .532), (0, .53)], (0, .80, 0), 'leather', 32)
    # microphones and their cable
    clipmic(g, (.33, .20, .74), (.23, .32, .665)); clipmic(g, (.17, -.16, 1.0), (.16, -.02, .955)); clipmic(g, (-.18, -.17, 1.0), (-.17, -.02, .955)); clipmic(g, (-.52, .10, .70), (-.52, .22, .62)); clipmic(g, (.70, .16, 1.06), (.60, .25, .96))
    g.box((.10, .10, .028), (0, -.20, .13), 'blackmetal', .008)
    for s in (-1, 1): x = s * .95; tripod(g, x, .95, 1.1, .30, .2, .012, 'blackmetal'); a, t = V((x, .95, 1.1)), V((s * .46, .22, 1.86)); g.rod(a, V((x, .95, 1.45)), .008, 'blackmetal', 10); g.rod(V((x, .95, 1.45)) - (t - V((x, .95, 1.45))).normalized() * .3, t, .006, 'blackmetal', 8); g.rod(t, t - V((0, 0, .11)), .011, 'black', 12); g.rod(t - V((0, 0, .11)), t - V((0, 0, .125)), .0112, 'grille', 12, .008)
    for i, (a, b) in enumerate((((.36, .16, .60), (1.0, .9, .01)), ((.17, -.2, .85), (.9, -.6, .01)), ((-.2, -.2, .82), (-.8, -.7, .01)), ((-.55, .06, .55), (-.95, .5, .01)))): a, b = V(a), V(b); g.tube([a, a + V((0, 0, -.25)), a.lerp(b, .4) * 1 + V((.03, -.04, -.16)), V((b.x * .8, b.y * .9, .012)), b], .003, 'rubber', 6)
    # things drummers keep: water, a towel on the floor tom leg, spare sticks in a bag, a small fan
    g.lathe([(.0, 0), (.031, .002), (.033, .01), (.033, .15), (.026, .175), (.012, .19), (.012, .205), (.014, .206), (.014, .222), (0, .222)], (.72, .62, .008), 'clear', 18); g.box((.05, .10, .36), (-.72, .42, .36), 'leather', .012, 3, (.1, 0, 0)); [g.rod((-.72 + (i % 3 - 1) * .014, .40 + i * .012, .40), (-.72 + (i % 3 - 1) * .016, .37 + i * .015, .62), .0072, 'maple', 8, .0055) for i in range(5)]
    g.lathe([(.12, 0), (.13, .02), (.13, .05), (.12, .07)], (.92, 1.02, .16), 'blackmetal', 24, 'Y', caps=False); g.disc(.12, (.92, 1.05, .16), 'grille', 24, 'Y'); g.box((.2, .10, .02), (.92, 1.05, .012), 'blackmetal', .005)
    g.mark('Seat', (0, .80, .53)); g.mark('HandR', (.52, .42, 1.02)); g.mark('HandL', (.20, .50, .74)); g.mark('FootR', (0, .34, .07)); g.mark('FootL', (.30, .34, .07))
    for n, p in dict(kick=(0, .13, .30), snare=(.20, .37, .705), t1=(.16, .05, .965), t2=(-.17, .05, .955), t4=(-.52, .32, .615), t3=(-.50, .30, .615), hat=(.53, .42, .905), crash1=(.60, -.02, 1.20), crash2=(-.40, -.14, 1.22), ride=(-.74, .20, .97), china=(-.86, .48, 1.16), splash=(0, -.13, 1.17)).items(): g.mark('Hit_' + n, p)
    g.pop()
    for p in C: p.at += V((0, 0, Z))
    g.kids += C + [bt]; o = g.build(c); return c, o

K_ = kit(); frame(K_[1], 2.4, -30, 16); out('DrumKit', K_[0]); L = list(K_[0].objects)
shot(ROOT + '/Captures/show_drums.jpg', 1500, 1050, L, az=-28, el=14, dist=1.5); shot(ROOT + '/Captures/show_drums_back.jpg', 1500, 1050, L, az=150, el=24, dist=1.35)
