"""What people have left lying about, on both decks. bl.py run Tools/Set/Bus/dress.py after upper.py and lower.py"""
import importlib, sys, os
sys.path.insert(0, os.path.expanduser('~/vibecoding/DaySheet/Tools/Set/Bus')); import kit, props, mats
for q in (mats, kit, props): importlib.reload(q)
from kit import *; from props import *
G_ = dict(); exec(compile(open(HERE + 'upper.py').read().split("if globals().get('GO'")[0], 'upper', 'exec'), G_); BUNKS, LV, side, XB, PITCH, XR, XE, FACE = [G_[k] for k in 'BUNKS LV side XB PITCH XR XE FACE'.split()]
FU, CU, FL, CL, W0 = 2.22, 3.90, .36, 2.14, 1.205
GREY, BLK, NAVY, OX, OLIVE, WHITE = (.16, .16, .17), (.022, .022, .025), (.03, .045, .085), (.10, .018, .022), (.07, .075, .045), (.62, .61, .58)
CLOTHES = [BLK, GREY, NAVY, OX, OLIVE, (.05, .05, .055), (.22, .20, .17)]; TOWELS = [(.55, .55, .53), (.05, .12, .22), (.045, .045, .05), (.32, .10, .08), (.20, .30, .28)]
def up(x, y, z): return frame((x, y, z), (0, 0, -1), (1, 0, 0))      # a print on the board above, read lying down
def drop(p, name, m, M, col, k=(1, 1, 1)):
    if name in ('hoodie_pile', 'jeans_pile'): name = 'blanket_pile'; k = tuple(q * .72 for q in k)      # thrown clothes crumple; a cut-out lying flat looks like paper
    p.mesh(cloth(name), m, M @ S(*k), col=col)

def hero():
    """bunk 14, thirty centimetres from the player's nose"""
    n = 14; i, s, k = BUNKS[n]; l = LV[k]; p = Part('D_bunk_14', 'dress'); p.tag = dict(bunk=n); y = l['roof'] - .0004; t = l['top'] + .055; tp = l['top']
    with p.at(side(XB + i * PITCH, s)):
        for nm, x, z, a in (('scrawl_c', 1.36, .60, 4), ('scrawl_a', 1.18, .92, -3), ('st_sixrooms', 1.50, .98, -8), ('st_saltmarrow', 1.27, .48, 11), ('st_wetcement', 1.13, .56, -14), ('st_where', 1.44, .47, -4), ('st_kiosque', .88, .90, 20), ('st_null', .80, .55, 3), ('scrawl_b', .90, .70, 2), ('st_foh', .62, .98, -9), ('st_oma', .52, .62, 5), ('scrawl_e', 1.76, .62, 86), ('st_general', 1.80, .98, 12)): sheet(p, nm, up(x, y, z) @ R('z', a))
        # ledge: water, earplugs, charger lead, glasses, lozenges, a book
        bottle(p, T(1.08, t, 1.166), full=.42); pill(p, T(1.24, t, 1.168) @ R('y', 8), 'lb_earplug', (.07, .024, .05)); pill(p, T(.90, t, 1.168) @ R('y', -5), 'lb_throat', (.095, .020, .062)); book(p, T(.62, t, 1.172) @ R('y', 90) @ T(0, 0, 0), .070, .165, .022, (.35, .10, .05)); glasses(p, T(1.42, t, 1.155) @ R('y', 170))
        cyl = [(1.905, tp + .30, 1.045 - .036), (1.86, tp + .285, .99), (1.80, tp + .17, 1.02), (1.66, t + .006, 1.15), (1.50, t + .004, 1.17), (1.34, t + .004, 1.15), (1.30, tp + .05, 1.09), (1.33, tp + .012, 1.02), (1.42, tp + .010, .96)]; charger(p, frame((1.9345, tp + .30, 1.045 - .036), (0, 0, 1), (0, 1, 0)) @ R('y', 180)) if False else None
        with p.at(T(1.9345, tp, 0) @ R('y', -90)): charger(p, T(1.009, .30, .004))
        cable(p, cyl); p.box((1.435, tp + .012, .955), (.022, .006, .010), 'white', r=.002, rot=R('y', 30))
        # laminate and headphones on a hook in the head corner, hoodie as a second pillow, a sock, the eye mask
        with p.at(T(1.9345, tp + .47, .60) @ R('y', -90)): hook(p, np.eye(4), 'black'); laminate(p, T(0, -.004, .036), 'lam_aaa', .20); p.tube([(-.004 + .072 * math.sin(q), -.075 + .082 * math.cos(q), .030) for q in np.linspace(-2.35, 2.35, 18)], .0065, 'black', 8, 2); [p.box((sg * .056, -.145, .034), (.026, .066, .050), 'piping', r=.012, seg=3) for sg in (-1, 1)]
        drop(p, 'hoodie_pile', 'jersey', T(.34, tp + .10, .90) @ R('y', 200), (.055, .055, .062), (.62, .75, .42)); drop(p, 'rag', 'jersey', T(.20, tp + .02, .50) @ R('y', 40), (.60, .58, .55), (.8, 1, .5))
        drop(p, 'towel_b', 'towel', T(-.02 + .10, l['rail'] - .03, .46) @ R('y', 90) @ S(.62, .40, .8), TOWELS[1]) if False else None
    p.done((((-.1, FU + .4, .8)), 2.2, 20, 30))

def others():
    """everybody else's bunk, each in their own way"""
    for n, (i, s, k) in enumerate(BUNKS):
        if n == 14: continue
        g = random.Random(n * 13 + 5); l = LV[k]; p = Part('D_bunk_%02d' % n, 'dress'); p.tag = dict(bunk=n); t = l['top'] + .055; tp = l['top']; y = l['roof'] - .0004
        with p.at(side(XB + i * PITCH, s)):
            if k == 0: [sheet(p, nm, up(g.uniform(.6, 1.7), y, g.uniform(.5, 1.0)) @ R('z', g.uniform(-20, 20))) for nm in g.sample(['st_tidewreck', 'st_kiln', 'st_dogs', 'st_plastik', 'st_sixrooms', 'st_null', 'st_van', 'st_enemy', 'st_general', 'scrawl_d', 'scrawl_b'], 4)]
            x = 1.45
            for what in g.sample(['w', 'w', 'v', 'ph', 'bk', 'pl', 'gl', 'cn', 'ts'], 4):
                if what == 'w': bottle(p, T(x, t, 1.166), full=g.uniform(.1, .8))
                if what == 'v': can(p, T(x, t, 1.166), 'lb_volta')
                if what == 'cn': can(p, T(x, t, 1.166), 'lb_cola')
                if what == 'ph': phone(p, T(x, t, 1.166) @ R('y', 90)); cable(p, [(x - .075, t + .004, 1.166), (x - .13, t + .004, 1.15), (x + .1, t + .004, 1.145), (1.80, tp + .16, 1.10), (1.92, tp + .30, 1.05)])
                if what == 'bk': book(p, T(x, t, 1.17) @ R('y', 90), .07, .165, .025, g.choice(CLOTHES))
                if what == 'pl': pill(p, T(x, t, 1.168), g.choice(('lb_throat', 'lb_earplug')))
                if what == 'gl': glasses(p, T(x, t, 1.155) @ R('y', 170))
                if what == 'ts': p.box((x, t + .025, 1.165), (.12, .05, .07), 'colour', r=.003, col=(.3, .42, .46))
                x -= g.uniform(.20, .30)
            c = g.choice(CLOTHES); g.random() < .75 and drop(p, g.choice(('hoodie_pile', 'jeans_pile')), 'jersey', T(g.uniform(.25, .4), tp + .09, .85) @ R('y', g.uniform(0, 360)), c, (.55, .7, .42))
            if g.random() < .5: laminate(p, T(1.90, tp + .46, .52) @ R('y', -90), g.choice(('lam_crew', 'lam_aaa', 'lam_sup')), .20)
        p.done(draw=n % 5 == 0)

def alley():
    p = Part('D_alley', 'dress')
    for x, z, c, sl, a in ((.55, .22, BLK, True, 95), (-2.55, -.21, (.40, .40, .38), True, 80), (2.9, .20, (.06, .08, .14), True, 100), (3.9, -.20, BLK, False, 92), (-1.4, -.2, (.35, .05, .05), False, 88)): shoes(p, T(x, FU, z) @ R('y', a), slide=sl, c=c)
    drop(p, 'rag', 'jersey', T(1.9, FU + .004, -.20), (.60, .58, .55), (.8, .8, .5)); holdall(p, T(4.42, FU, .19), BLK, .44, .10)
    # lanyards and leads hanging out of bunks
    laminate(p, T(XB + 2 * PITCH + .02, FU + 1.33, .285) @ R('y', 180), 'lam_crew', .30); laminate(p, T(XB + PITCH + .02, FU + 1.33, -.285), 'lam_sup', .24)
    cable(p, [(2.62, FU + .80, -.34), (2.60, FU + .55, -.30), (2.66, FU + .30, -.29), (2.55, FU + .05, -.27), (2.40, FU + .006, -.20)])
    # day sheet by the door, the driver's shh
    X = XB + .001; sheet(p, 'daysheet', T(X, FU + 1.28, .56 - 1.25) @ R('y', 90) @ R('z', -1.2), .9) if False else None
    for sg, nm in ((1, 'exit'),): sheet(p, nm, T(XB + .0005, CU - .055, 0) @ R('y', 90), .42, 'exit_sign'); sheet(p, nm, T(XR - .0205, CU - .055, 0) @ R('y', -90), .42, 'exit_sign')
    sheet(p, 'junk', T(XB + 3 * PITCH + .55, FU + .93, -.3205), .95); sheet(p, 'st_nosolo', T(XB + PITCH, FU + 1.50, .3235) @ R('y', 180), .8); sheet(p, 'st_kiln', T(XB + 3 * PITCH, FU + 1.45, -.3235), .8)
    p.done((((1, FU + .8, 0)), 5, 120, 20))

def nook():
    p = Part('D_nook', 'dress'); y = FU
    drop(p, 'towel_a', 'towel', T(-4.62, y + .932, -.27), TOWELS[0]); drop(p, 'towel_b', 'towel', T(-4.13, y + .932, -.27), TOWELS[2]); drop(p, 'blanket_pile', 'fleece', T(-5.62, y + .44, -.72) @ R('y', 60), (.14, .15, .20), (.62, .8, .62))
    can(p, T(-6.60, y + .45, .35)); can(p, T(-6.62, y + .45, .46)); cup(p, T(-6.58, y + .45, -.42)); book(p, T(-6.60, y + .45, -.75) @ R('y', 70)); glasses(p, T(-6.60, y + .45, .05) @ R('y', 80)); bottle(p, T(-6.62, y + .45, .80), full=.3)
    # on the shelf over the stairs and the cupboard
    backpack(p, T(-4.85, y + .425, -1.02) @ S(.85, .85, .85), BLK); suitcase(p, T(-4.45, y + .425, -1.04), (.03, .04, .05), (.36, .54, .22)); holdall(p, T(-3.93, y + .425, -1.02), OLIVE, .46, .13)
    holdall(p, T(-4.55, y + .632, 1.0), BLK, .52, .13); headphones(p, T(-4.05, y + .632, .95) @ R('y', 30)); tissue(p, T(-3.72, y + .632, 1.05) @ R('y', 12)); roll(p, T(-3.98, y + .632, 1.12)); mug(p, T(-3.42, y + .632, .92) @ R('y', 60)); cable(p, [(-3.6, y + .634, .9), (-3.5, y + .636, .86), (-3.45, y + .56, .775), (-3.5, y + .3, .77), (-3.4, y + .01, .72)])
    # wall by the bunk door: coats, paper
    X = XB - .0405; w = lambda yy, z: T(X, y + yy, z) @ R('y', -90)
    for z, nm, m, c in ((-.98, 'hoodie_hung', 'jersey', GREY), (-.62, 'jacket_hung', 'nylon', (.03, .035, .03))): hook(p, w(1.50, z)); drop(p, nm, m, w(1.49, z) @ T(0, 0, .035), c)
    sheet(p, 'daysheet', w(1.30, .60) @ R('z', 1.4)); sheet(p, 'wifi', w(1.52, .88) @ R('z', -2)); sheet(p, 'st_tidewreck', w(.98, .74) @ R('z', 8)); sheet(p, 'st_plastik', w(1.06, .95) @ R('z', -7)); sheet(p, 'st_enemy', w(.90, .55) @ R('z', 3)); extinguisher(p, T(-3.16, y, 1.08) @ R('y', -90))
    sheet(p, 'quiet', T(XB - .0705, y + 1.28, -.60) @ R('y', -90) @ R('z', -2), .8)
    for nm, x, a in (('st_dogs', -4.70, 4), ('st_name', -4.24, -6), ('st_kiosque', -3.92, 9), ('st_general', -3.50, -3)): sheet(p, nm, T(x, y + .36, .7905) @ R('y', 180) @ R('z', a))
    p.done((((-4.8, y + .8, 0)), 4.5, 320, 28))

def rear():
    p = Part('D_rear', 'dress'); y = FU + .392
    for x, z, lb in ((5.78, -.12, 'lb_beer'), (5.86, .02, 'lb_beer'), (6.10, -.16, 'lb_cola'), (6.13, .10, 'lb_beer')): can(p, T(x, y, z), lb)
    pad(p, T(5.92, y, .13) @ R('y', 25)); bag(p, T(5.78, y, .12) @ R('y', -35) @ S(.8, .8, .8)); remote(p, T(6.02, y, -.05) @ R('y', 70)); cup(p, T(6.02, y, -.18))
    with p.at(T(6.06, FU + .425, -.86) @ R('y', 80)): pad(p, np.eye(4), (.40, .40, .39))
    pizza(p, T(5.62, FU, .42) @ R('y', 12)); pizza(p, T(5.63, FU + .037, .41) @ R('y', -5)); drop(p, 'blanket_pile', 'fleece', T(6.52, FU + .45, -.55) @ R('y', 120), (.26, .10, .07), (.6, .8, .5)); drop(p, 'hoodie_pile', 'jersey', T(5.75, FU + .45, .95) @ R('y', 60), OX, (.75, .9, .6)); [p.box((6.70, FU + .60, z), (.12, .34, .38), 'jersey', r=.055, seg=4, sub=(1, 4, 4), puff=(.03, .0, .0), rot=R('z', 16) @ R('x', a), col=c) for z, c, a in ((.45, (.18, .20, .16), 8), (.88, (.30, .27, .22), -12))]
    laptop(p, T(6.45, FU + .425, .15) @ R('y', -80), 105); headphones(p, T(6.75, FU + .918, -.5) @ R('y', 40)); [bottle(p, T(6.76, FU + .918, z), full=f) for z, f in ((.2, .1), (.3, .5), (-.95, .3))]; p.box((6.77, FU + .975, .82), (.10, .11, .09), 'black', r=.012, seg=2)
    # console leads, controllers, game boxes
    [cable(p, [(XR + .27, FU + .84, .62 + .03 * i), (XR + .36, FU + .70 - .1 * i, .60), (XR + .42, FU + .30, .52 + .1 * i), (XR + .55, FU + .008, .30 + .12 * i), (5.6, FU + .008, .1 + .1 * i), (5.72, FU + .30, .02 + .12 * i), (5.84, y + .012, .12)], .0024, (.02, .02, .022)) for i in (0, 1)]; [p.box((XR + .10 + .004 * i, FU + .826 + .013 * i, .30), (.13, .012, .17), 'colour', r=.001, col=c) for i, c in enumerate((NAVY, OX, (.05, .15, .08), GREY))] if False else None
    can(p, T(XR + .20, FU + .93, -.50), 'lb_volta'); mug(p, T(XR + .17, FU + .93, -.66)); tissue(p, T(XR + .15, FU + .93, -.98)); cup(p, T(XR + .22, FU + .93, -.80))
    for nm, z, yy, a in (('st_wetcement', -.62, .55, 8), ('st_foh', -.84, .62, -5), ('st_kiln', .50, .52, 4), ('st_van', .92, .60, -4), ('st_null', -.90, .30, 2)): sheet(p, nm, T(XR + .3025, FU + yy, z) @ R('y', 90) @ R('z', a))
    p.done((((5.8, FU + .6, 0)), 3.8, 60, 38))

def downstairs():
    p = Part('D_lounge', 'dress'); y = FL + .732
    # left table: work. right table: last night
    laptop(p, T(-2.50, y, -.62) @ R('y', 90), 108); mug(p, T(-2.32, y, -.98) @ R('y', 30)); can(p, T(-2.62, y, -1.05), 'lb_volta'); roll(p, T(-2.72, y, -.93)); sheet(p, 'setlist', T(-2.30, y + .0006, -.68) @ R('x', -90) @ R('z', 98)); headphones(p, T(-2.60, y, -.88) @ R('y', 200)); phone(p, T(-2.24, y, -.55) @ R('y', 40)); cable(p, [(-2.6, y + .01, -.74), (-2.55, y + .004, -.95), (-2.45, y + .004, -1.12), (-2.40, y - .06, -1.17)], .003, (.02, .02, .022))
    pizza(p, T(-2.52, y, .84) @ R('y', 8)); pizza(p, T(-2.51, y + .037, .86) @ R('y', -4))
    for x, z, lb in ((-2.26, .55, 'lb_beer'), (-2.70, .56, 'lb_beer'), (-2.24, .70, 'lb_beer'), (-2.72, 1.12, 'lb_cola')): can(p, T(x, y, z), lb)
    bag(p, T(-2.50, y, .53) @ R('y', 80) @ S(.85, .85, .85), 'lb_crisps2'); bottle(p, T(-2.25, y, 1.12), full=.25); cup(p, T(-2.33, y, 1.02)); glasses(p, T(-2.62, y + .075, .80) @ R('y', 30))
    drop(p, 'hoodie_pile', 'jersey', T(-3.18, FL + .47, .82) @ R('y', 30), (.20, .19, .17), (.7, .9, .62)); backpack(p, T(-1.80, FL + .425, .96) @ R('y', -90) @ S(.82, .82, .82), NAVY); drop(p, 'blanket_pile', 'fleece', T(-1.80, FL + .47, -.86) @ R('y', 10), (.10, .16, .14), (.55, .7, .62)); drop(p, 'jacket_hung', 'nylon', T(-3.24, FL + .90, -.98) @ R('y', 90) @ T(0, .02, 0), (.045, .02, .02), (.8, .62, .8))
    holdall(p, T(-3.16, FL, -.62) @ R('y', 90), BLK, .40, .11) if False else None; shoes(p, T(-2.0, FL, .52) @ R('y', 200), c=(.03, .03, .035)); shoes(p, T(-2.95, FL, -.56) @ R('y', 20), c=(.28, .27, .25))
    sheet(p, 'wifi', T(-3.4675, FL + 1.52, -.60) @ R('y', 90) @ R('z', 2)) if False else sheet(p, 'wifi', T(-3.5985, FL + 1.42, .95) @ R('y', 90) @ R('z', 2)); sheet(p, 'setlist', T(-3.5195, FL + .60, -.60) @ R('y', 90) @ R('z', -3)); sheet(p, 'st_tidewreck', T(-3.5195, FL + .55, -.95) @ R('y', 90) @ R('z', 9)); sheet(p, 'st_kiosque', T(-3.5985, FL + 1.10, 1.02) @ R('y', 90))
    # shelf over the wheel
    t = FL + .79; binder(p, T(-4.75, t, 1.05)); roll(p, T(-4.50, t, 1.02)); roll(p, T(-4.46, t + .05, 1.0), .05, (.62, .61, .55), .025); tissue(p, T(-4.25, t, 1.02) @ R('y', 5)); drop(p, 'rag', 'towel', T(-4.0, t + .003, 1.0), TOWELS[3], (1.4, 1.2, 1.2)); can(p, T(-3.82, t, 1.08), 'lb_volta'); cable(p, [(-4.1, t + .004, .90), (-4.0, t + .01, .86), (-3.9, t + .004, .92), (-4.0, t + .006, .98), (-4.08, t + .01, .90), (-3.95, t + .004, .85), (-3.8, t + .004, .95)], .003, (.02, .02, .022)); sheet(p, 'buscall', T(-4.95, FL + 1.22, 1.186) @ R('y', 180) @ R('z', 1), .9) if False else sheet(p, 'buscall', T(-5.0835, FL + 1.24, .98) @ R('y', 90) @ R('z', 1), .0001) if False else None
    # galley
    c = FL + .90; box_carton(p, T(-.62, c, 1.06) @ R('y', 188), 'lb_cereal', .19, .28, .07); box_carton(p, T(-.40, c, 1.10) @ R('y', 175), 'lb_milk', .072, .20, .072); box_carton(p, T(-.80, c, 1.10) @ R('y', 182), 'lb_coffee', .10, .24, .07); [mug(p, T(-1.12 + dx, c - .14, -.92 + dz) @ R('y', a) @ R('x', b), cc) for dx, dz, a, b, cc in ((-.09, .03, 20, 0, (.55, .55, .52)), (.06, -.04, 140, 70, (.10, .16, .22)), (.05, .07, 250, 0, (.32, .06, .05)))]; [mug(p, T(x, c, z) @ R('y', a), cc, drink=None) for x, z, a, cc in ((-.86, -1.10, 60, (.55, .55, .52)), (-.77, -1.10, 100, (.04, .05, .06)), (-.82, -1.0, 10, (.35, .30, .20)))]; drop(p, 'rag', 'towel', T(-.80, c, -.72), TOWELS[4], (1.3, 1, 1)); noodle(p, T(-.30, c, .80)); bottle(p, T(.16, c, 1.08), full=.7); bag(p, T(-.42, c, .82) @ R('y', 160) @ S(.8, .8, .8), 'lb_crisps'); pizza(p, T(-1.12, c + .285, 1.0) @ R('y', 4)); cup(p, T(.02, c, -.72)); cup(p, T(.10, c, -.76))
    sheet(p, 'st_oma', T(-1.18, FL + 1.52, -.8525) @ R('z', 3)); sheet(p, 'st_enemy', T(.02, FL + 1.60, -.8525) @ R('z', -2)); sheet(p, 'st_general', T(.02, FL + 1.46, -.8525) @ R('z', 4))
    # middle door: the shoe pile, coats, the notes
    for x, z, a, cc in ((1.45, 1.02, 185, BLK), (1.68, 1.05, 176, (.30, .29, .27)), (1.82, 1.0, 190, (.16, .05, .04))): shoes(p, T(x, FL + .23, z) @ R('y', a) @ S(.9, .9, .9), c=cc)
    for x, z, a, cc, sl in ((1.44, 1.0, 172, NAVY, False), (1.70, .98, 200, BLK, False)): shoes(p, T(x, FL + .43, z) @ R('y', a) @ S(.9, .9, .9), c=cc, slide=sl)
    for x, z, a, cc, sl in ((1.50, .72, 150, (.36, .35, .33), False), (1.76, .66, 215, BLK, False), (1.46, .98, 180, OLIVE, False), (1.74, 1.0, 170, (.05, .05, .06), True)): shoes(p, T(x, FL + .002, z) @ R('y', a), c=cc, slide=sl)
    for x, nm, m, cc in ((1.42, 'jacket_hung', 'nylon', (.028, .032, .028)), (1.56, 'hoodie_hung', 'jersey', (.05, .05, .055)), (1.70, 'jacket_hung', 'denim', (1, 1, 1)), (1.82, 'hoodie_hung', 'jersey', (.14, .03, .035))): drop(p, nm, m, T(x, FL + 1.40, W0 - .055 - .02 * (x > 1.5)) @ R('y', 180), cc, (.80, .86, 1))
    sheet(p, 'door', T(1.365, FL + 1.30, -.2835) @ np.eye(4), .001) if False else sheet(p, 'door', T(1.225, FL + 1.32, -.2835) @ R('z', 1), .95); sheet(p, 'shoes', T(XW_ - .0005, FL + 1.18, .66) @ R('y', -90) @ R('z', 2), 1)
    drop(p, 'towel_a', 'towel', T(-.60, FL + .845, .625) @ S(.8, .6, .35), TOWELS[2]) if False else None
    # driver's corner
    with p.at(T(-6.62, 1.137, -.05)): p.lathe([(.036, 0), (.038, .004), (.038, .19), (.032, .21), (.034, .215), (.034, .26), (.001, .262)], 'steel', 22)
    glasses(p, T(-6.72, 1.137, -.35) @ R('y', 60)); phone(p, T(-6.38, 1.27, -.33) @ R('z', 60) @ R('y', 10)); p.tube([(-6.46, 1.17, -.33), (-6.42, 1.22, -.33), (-6.395, 1.26, -.33)], .007, 'black', 8, 4); drop(p, 'rag', 'nylon', T(-6.72, 1.137, .62), (.55, .62, .03), (1.3, 1, 1.4)); [book(p, T(-6.70, 1.137 + .024 * i, .30) @ R('y', 82 + 6 * i), .15, .21, .02, cc) for i, cc in enumerate((GREY, OX))]; sheet(p, 'daysheet', T(-6.52, 1.104, .42) @ frame((0, 0, 0), (0, 0, -1), (-.98, .10, 0)), .8); extinguisher(p, T(-5.32, FL, 1.10) @ R('y', 180))
    p.done((((-2, 1, 0)), 6, 40, 34))
def binder(p, M):
    with p.at(M): [p.box((i * .062, .155, 0), (.055, .31, .27), 'colour', r=.003, rot=R('z', a), col=c) for i, (c, a) in enumerate(((BLK, 0), (OX, 0), (NAVY, -6)))]
def noodle(p, M):
    with p.at(M): p.lathe([(.001, 0), (.040, 0), (.055, .10), (.058, .102), (.056, .104), (.050, .09), (.001, .085)], 'matte', 24, col=(.6, .6, .56)); p.tube([(.03, .09, .01), (.09, .13, .03)], .004, 'white', 6)
    q = np.linspace(0, 1, 2); wrap(p, 'lb_noodle', .0485, .02, .08, M)
XW_ = 1.92
coll('dress', True); shade(); hero(); others(); alley(); nook(); rear(); downstairs(); print('dressed', sum(len(o.data.polygons) for o in coll('dress').objects), 'faces')
