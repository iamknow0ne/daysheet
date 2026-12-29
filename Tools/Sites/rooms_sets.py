"""Rooms: whole corners of rooms, put down with one line. Most are made at a wall: origin on the floor at the wall, front to -z, x along the wall (see on() in rooms_kit.py)."""
def lamp(kind, x, y, z, circ, lumen=1500, k=4000, rng=6, ry=0, light_=True, drop=.3, shadow=False, spot_=0, s=1, aim=(0, -1, 0), room=None, colour=None):
    """A lamp one can see and the light it gives. kind: a part whose name ends in _x."""
    p = kind + '_x'; k0 = next((int(m.split('.')[2]) for m in LIB[p].by if m.startswith('L.')), 4000); put(relit(p, circ, k), x, y, z, ry, s, col='none', room=room, shadow=False)
    if light_: light('%s_%s' % (kind, circ), 'spot' if spot_ else 'point', x, y - drop, z, circ, lumen, k, rng, aim, angle=spot_ or 60, inner=55, shadow=shadow, room=room, colour=colour)
def walllamp(kind, x, y, circ, lumen=500, k=2600, rng=5, out=.32, z=0, **kw):
    put(relit(kind + '_x', circ, k), x, y, z, 0, col='none', shadow=False, **kw); light('%s_%s' % (kind, circ), 'point', x, y + (.1 if kind == 'sconce' else 0), z - out, circ, lumen, k, rng, room=kw.get('room'))
def festoon(p, q, circ, n=None, sag=.45, k=2500, lumen=0, every=.8, rng=5):
    """A string of bulbs."""
    p, q = np.array(p, float), np.array(q, float); L_ = np.linalg.norm(q - p); n = n or max(3, int(L_ / every)); f = lambda t: p + (q - p) * t - np.array([0, sag * 4 * t * (1 - t), 0]); tube('rubber', [f(t) for t in np.linspace(0, 1, 18)], .005, 6, 0)
    for i in range(n): c = f((i + .5) / n); cyl('blk_metal', c[0], c[1] - .06, c[2], .016, .06, 8, .002); lathe(L(circ, k), [(0, -.075), (.016, -.072), (.028, -.045), (.024, -.02), (.014, 0)], c[0], c[1] - .055, c[2], 10)
    if lumen: [light('festoon', 'point', *(f(t) - np.array([0, .2, 0])), circ, lumen, k, rng) for t in ((.25, .75) if L_ > 6 else (.5,))]

# ---------------------------------------------------------------- the stage
def truss_run(x0, x1, y, z):
    L_ = x1 - x0; n3 = int(L_ // 3); rest = L_ - 3 * n3; bits = [3] * n3 + ([2] if rest >= 1.5 else [1] if rest >= .6 else []); w = sum(bits); x = (x0 + x1) / 2 - w / 2
    for b in bits: put('truss%d' % b, x + b / 2, y, z, col='none'); x += b
    for s in (-1, 1): c = (x0 + x1) / 2 + s * w / 2; box('alu', c, y - .15, z, .012, .30, .30, .002)
    return w
def stage_set(xc, edge, w, d, h, y0=0, head=3.2, ceil=5, drape='velvet', front='blk_ply', stick=20, rear=None, legs=True, truss=None, mon=1, mon_x=None, pa=5.6, pa_y=None, riser=False, top='stage_top', hoists=(-.36, 0, .36), work=True, seed=9, fr=None, crowd=8, trim='alu', legw=1.4, back=True, bright=1.0):
    """Deck, front, drapes, two trusses with Rig nodes, work light, monitor desk, places for the band. Its middle is xc, its edge at z = edge, its top at y0 + h."""
    St.room = 'stage'; Y = y0 + h; X0, X1, Z0, Z1 = xc - w / 2, xc + w / 2, edge, edge + d; q = random.Random(seed); rear = rear or Z1 - .28; tw = truss or w + .6; ty = Y + head + .15
    Plan.site.update(front=[round(xc, 3), round(Y, 3), round(edge, 3)], width=w, depth=d, head=head); Plan.stage = Rm(xc=xc, z0=Z0, z1=Z1, x0=X0, x1=X1, y=Y, y0=y0)
    with obj('deck', layer='Ground'):
        if top == 'stage_top': St.geo.add(top, [(X0, Y, Z0 + .012), (X1, Y, Z0 + .012), (X1, Y, Z1), (X0, Y, Z1)], [(0, 1, 0)] * 4, [(0, 0), (1, 0), (1, 1), (0, 1)], [[0, 1, 2], [0, 2, 3]])
        else: plate(top, [(X0, Z0 + .012), (X1, Z0 + .012), (X1, Z1), (X0, Z1)], Y)
        if front: quad(front, (X0, y0, Z0 + .03), (X1, y0, Z0 + .03), (X1, Y - .05, Z0 + .03), (X0, Y - .05, Z0 + .03), (0, 0, -1))
        box(trim, xc, Y - .055, Z0 + .012, w, .054, .024, .004); [quad(front or 'blk_ply', (x, y0, Z0 + .03), (x, y0, Z1), (x, Y - .001, Z1), (x, Y - .001, Z0 + .03), (s, 0, 0)) for x, s in ((X0, -1), (X1, 1))]
        box('tape_w', xc, Y + .0006, Z0 + .10, w - .3, .0012, .045, 0)
    with obj('front', col='none'):
        if front == 'blk_ply':
            [box('blk_paint', x, y0, Z0 + .018, .05, h - .056, .03, .003) for x in np.arange(X0 + .025, X1 + .01, 1.2)]
            for x in (xc - 2.4, xc + 2.4): box('blk_metal', x, y0 + .16, Z0 + .014, .62, min(.30, h - .3), .03, .004); [box('blk_paint', x, y0 + .185 + i * .028, Z0 - .006, .56, .012, .012, .002) for i in range(9)] if h > .55 else None
        for i in range(stick): card('stickers', q.choice(STICK), (q.uniform(X0 + .2, X1 - .2), q.uniform(y0 + .12, Y - .16), Z0 + (.002 if front == 'blk_ply' else .03)), (0, 0, -1), q.uniform(.08, .16), q.gauss(0, 12), lift=.001 + .0005 * (i % 6))
    if drape:
        with obj('drapes', col='none'):
            top_ = min(Y + head + .75, ceil - .06); back and curtain(drape, (X0 - .25, rear), (X1 + .25, rear), Y + .01, top_, .19, .055, 2, 8)
            if back: tube('blk_metal', [(X0 - .4, top_ + .03, rear), (X1 + .4, top_ + .03, rear)], .024, 12)
            if legs:
                for s, x in ((-1, X0), (1, X1)):
                    for a, b in ((Z0 + .7, Z0 + .7 + legw), (rear - .35 - legw, rear - .35)): curtain(drape, (x + s * .12, a), (x + s * .04, b), Y + .01, top_, .19, .05, 3 + int(a * 7) % 9, 8)
                    tube('blk_metal', [(x + s * .1, top_ + .03, Z0 + .4), (x + s * .1, top_ + .03, rear)], .024, 12)
    if drape and back: empty('Backdrop', xc, Y + 1.95, rear - .04, 180)
    with obj('steel', col='none'):
        for nm, z in (('front', Z0 + .5), ('back', Z0 + 4.6)):
            z = min(z, rear - .45); wd = truss_run(xc - tw / 2, xc + tw / 2, ty, z); empty('Rig', xc, Y + head, z, 180, 'Truss_' + nm)
            for f in hoists:
                x = xc + f * wd
                if ceil - ty > .62: St_put('hoist', x, ty + .32, z); tube('galva', [(x, ty + .60, z), (x, ceil, z)], .010, 7)
                else: tube('galva', [(x, ty + .1, z), (x, ceil, z)], .010, 7)
                [tube('blk_paint', [(x + s * .13, ty - .13, z + t * .13), (x, min(ty + .34, ceil - .02), z)], .010, 7) for s in (-1, 1) for t in (-1, 1)]
            for i in range(6): cable([(xc - wd * .42 + i * .9 + q.uniform(0, .5), ty + .17, z - .05 + i * .015), (xc + wd * .1 + i * .2, ty + .15, z - .04 + i * .012), (xc + wd / 2 - .1, ty + .17, z - .04 + i * .012), (xc + wd / 2 + .12 + .02 * i, ty - .4 - .05 * i, z), (xc + wd / 2 + .14 + .02 * i, Y + .02 if z > Z0 + 2 and wd / 2 + .3 > w / 2 else ty - .5 - .08 * i, z)], q.choice([.006, .008]))
    if work:
        for x in (xc - 2.3, xc + 2.3): put('batten_stage_work', x, min(ty + .5, ceil - .02), Z0 + 2.5, 0, col='none')
        for s in (-1, 1): put('flood', xc + s * w * .38, ty - .2, Z0 + .2, 180 - s * 20, rx=30, col='none'); light('stage_flood', 'spot', xc + s * w * .38, ty - .22, Z0 + .3, 'stage_work', 5000 * bright, 4800, 9, (-s * .35, -.72, .6), angle=105, inner=50)
        light('stage_work', 'spot', xc, min(ty + .35, ceil - .1), Z0 + 2.6, 'stage_work', 9000 * bright, 4600, 12, (0, -1, .1), angle=150, inner=90, shadow=True)
    look_ = (xc, y0 + 1.7, Z0 - 7)
    for x, z, ry, o in ((0, 1.0, 180, 'vocals'), (2.55, 1.45, 186, 'lead'), (-2.6, 1.45, 174, 'rhythm'), (-3.2, 3.2, 168, 'bass'), (0, 4.0, 180, 'drums')): spot('stage', xc + x, Y, Z0 + z, ry, 'play', 'play soundcheck ' + o, look_)
    for x, z, ry in ((-1.3, 3.1, 140), (1.5, 2.9, 220), (3.4, 3.9, 260), (-3.4, 2.1, 90), (2.1, .75, 300), (-1.6, .75, 60)): spot('stage', xc + x, Y, Z0 + z, ry, 'work', 'build check_rig')
    zone('stage', X0, X1, Y - .2, ty + .5, Z0, rear, 'hall'); py = y0 if pa_y is None else pa_y; empty('PA_L', xc + pa, py, Z0 - .6, 180); empty('PA_R', xc - pa, py, Z0 - .6, 180); riser and empty('DrumRiser', xc, Y, Z0 + 3.95, 180)
    if mon: mon_set(xc + mon * (w / 2 + .75) if mon_x is None else mon_x, Y, Z0 + 2.6, mon)
    things([('stagebox', X1 - .7, rear - .35, 0), ('stagebox', X0 + .7, rear - .35, 0), ('socketbox', X0 + .5, Z0 + .9, 60), ('socketbox', X1 - .5, Z0 + .8, -70), ('socketbox', xc + 1.2, rear - .3, 10), ('coil', X1 - .35, rear - .6, 0), ('coil_big', X0 + .4, rear - .9, 0), ('gaffer', X1 - .3, Z0 + 1.7, 0)], Y, room='stage')
def mon_set(x, y, z, s=1):
    """The monitor desk at the side of the stage; s: the side it stands on; the engineer looks at the band."""
    with obj('mons', room='wings'): box('case', x, y, z, .62, .82, 1.15, .006); [box('alu', x + sx * .30, y, z + sz * .565, .03, .82, .03, .004) for sx in (-1, 1) for sz in (-1, 1)]; [box('alu', x + sx * .30, y + yy, z, .03, .03, 1.1, .004) for sx in (-1, 1) for yy in (0, .79)]; card('stickers', 's44', (x + s * .312, y + .45, z - .15), (s, 0, 0), .22, 6); card('stickers', 's19', (x + s * .312, y + .3, z + .25), (s, 0, 0), .17, -9)
    put('desk_mon', x, y + .82, z, -90 * s, col='none', room='wings'); put('gaffer', x - .1, y + .82, z - .52, 0, col='none', room='wings')
    spot('mons', x + s * .66, y, z, -90 * s, 'work', 'monitors', (x - s * 4, y + 1.2, z)); spot('mons', x + s * .66, y, z - .75, -80 * s, 'stand', '', (x - s * 4, y + 1.2, z)); a, b = sorted((x - s * .5, x + s * 1.2)); zone('mons', a, b, y - .1, y + 2.1, z - 1.1, z + .9, 'hall')
def foh_set(w=3.2, d=2.1, riser=.2, skirt='velvet', rail=True, look_=None):
    """The mixing place, looking to +z."""
    St.room = 'hall'; F_ = riser; st = Plan.stage; tgt = None
    if riser:
        with obj('foh', layer='Ground'): box('blk_ply', 0, F_ - .06, 0, w, .06, d, .004); [quad('blk_ply', *p, n) for p, n in ((((-w / 2, 0, d / 2), (w / 2, 0, d / 2), (w / 2, F_ - .05, d / 2), (-w / 2, F_ - .05, d / 2)), (0, 0, 1)), (((-w / 2, 0, -d / 2), (w / 2, 0, -d / 2), (w / 2, F_ - .05, -d / 2), (-w / 2, F_ - .05, -d / 2)), (0, 0, -1)), (((-w / 2, 0, -d / 2), (-w / 2, 0, d / 2), (-w / 2, F_ - .05, d / 2), (-w / 2, F_ - .05, -d / 2)), (-1, 0, 0)), (((w / 2, 0, -d / 2), (w / 2, 0, d / 2), (w / 2, F_ - .05, d / 2), (w / 2, F_ - .05, -d / 2)), (1, 0, 0)))]; box('carpet', 0, F_, 0, w - .3, .008, d - .2, .003); box('tape_w', 0, F_ + .0005, -d / 2 + .03, w - .1, .0012, .04, 0)
    if rail:
        with obj('fohrail'):
            x = w / 2 - .05; tube('blk_metal', [(-x, F_, -d / 2 + .3), (-x, F_ + 1.02, -d / 2 + .3), (-x, F_ + 1.02, d / 2 - .06), (x, F_ + 1.02, d / 2 - .06), (x, F_ + 1.02, -d / 2 + .3), (x, F_, -d / 2 + .3)], .021, 12, .08); [tube('blk_metal', [(q, F_, d / 2 - .06), (q, F_ + 1.02, d / 2 - .06)], .019, 10) for q in np.linspace(-x, x, 4)]
            if skirt: curtain(skirt, (-x + .02, d / 2 - .02), (x - .02, d / 2 - .02), .02, F_ + 1.0, .24, .018, 4, 4)
    z = d / 2 - .55
    with obj('fohdesk'): box('ply', 0, F_ + .74, z, w - .35, .03, .82, .004); [box('case', x, F_, z + .05, .52, .74, .62, .006) for x in (-w * .33, w * .33)]; [box('alu', x + s * .25, F_, z - .26, .025, .74, .02, .003) for x in (-w * .33, w * .33) for s in (-1, 1)]; [card('stickers', STICK[(i * 13) % len(STICK)], (-w * .33 + (i % 2) * w * .66 + jit(.13), F_ + .25 + i * .06, z - .262), (0, 0, -1), .14, jit(12)) for i in range(7)]
    things([('desk_foh', -.28, z, 0, .77), ('desk_lx', w * .28, z - .03, -6, .77), ('laptop_spl', -w * .40, z - .1, 14, .77), ('gaffer', -w * .4, z + .22, 0, .77), ('mug', w * .12 + .22, z + .28, 60, .77), ('pet', w * .16, z - .26, 0, .77), ('radio', w * .42, z - .2, 200, .77), ('clipboard', .62, z - .18, 12, .775), ('rack', w * .37, -d * .28, 90, .008), ('stool_bar', -.35, z - 1.0, 0, .008), ('bar_chair_round_01', w * .24, z - .95, 20, .008), ('coil', w * .36, z - .3, 0, .02), ('coil_big', -w * .36, -d * .2, 0, .02)], F_)
    light('foh_lamp', 'spot', -.3, F_ + 1.33, z, 'foh', 40, 2700, 2.2, (0, -1, 0), angle=110, inner=60); light('foh_glow', 'point', 0, F_ + 1.35, z - .25, 'foh', 26, 6500, 2.6)
    spot('foh', -.3, F_, z - .73, 0, 'work', 'mix', (0, F_ + 1.4, 9)); spot('foh', w * .28, F_, z - .73, 0, 'work', 'lights mix', (0, F_ + 1.4, 9)); spot('foh', -w * .38, F_, z - .8, 10, 'stand', '', (0, F_ + 1.4, 9)); spot('foh', w * .42, F_, z - .15 - .65, -20, 'lean', '', (0, F_ + 1.4, 9)) if w > 3.4 else None
    p = P3(0, 0, 0); zone('foh', p[0] - w / 2, p[0] + w / 2, p[1] - .1, p[1] + 2.6, p[2] - d / 2, p[2] + d / 2, 'hall')

# ---------------------------------------------------------------- bars and selling
def bar_set(w, front='wood_dark', top='wood_counter', place='hallbar', circ='hallbar', back='shelves', backmat='wood_dark', pend='pendant', pendy=1.95, drop=.93, gap=1.05, deep=.6, h=1.05, foot='brass', taps=2, seed=1, k=2500, stools=0, n=6, workers=2, panel=None, lum=1100, fridge=True, only='', rows=2, board=True):
    """A counter in front of a wall: x from -w/2 to w/2. back: shelves, crates or plain."""
    zc = -(.56 + gap + deep / 2); q = random.Random(seed); y = h
    with obj('bar_' + place):
        box(front, 0, 0, zc, w, h - .05, deep, .004); box(top, 0, h - .05, zc - .03, w + .16, .055, deep + .16, .012); box('dark_grey', 0, 0, zc - deep / 2 - .004, w - .02, .09, .012, .002)
        if panel == 'tiles': pass
        elif panel == 'boards': [box(front, x, .1, zc - deep / 2 - .008, .118, h - .17, .016, .003) for x in np.arange(-w / 2 + .06, w / 2, .125)]
        elif panel == 'frames': n_ = max(2, round(w / .9)); [(box(front, -w / 2 + w * (i + .5) / n_, .14, zc - deep / 2 - .010, w / n_ - .12, h - .27, .02, .008), box(top, -w / 2 + w * (i + .5) / n_, .22, zc - deep / 2 - .022, w / n_ - .28, h - .43, .012, .006)) for i in range(n_)]
        elif panel == 'steel': [box('steel', -w / 2 + .5 + i, .1, zc - deep / 2 - .003, .985, h - .16, .006, .002) for i in range(int(w))]; [lathe('steel', [(0, 0), (.008, 0), (.006, .004), (0, .005)], x, yy, zc - deep / 2 - .008, 6, 'z') for x in np.arange(-w / 2 + .05, w / 2, .25) for yy in (.16, h - .12)] if w < 6 else None
        if foot: tube(foot, [(-w / 2 + .05, .2, zc - deep / 2 - .14), (w / 2 - .05, .2, zc - deep / 2 - .14)], .02, 12); [tube(foot, [(x, .2, zc - deep / 2 - .14), (x, .12, zc - deep / 2)], .009, 8) for x in np.linspace(-w / 2 + .3, w / 2 - .3, max(2, int(w / 1.2)))]
        box('steel', 0, .82, zc + deep / 2 + .02, w - .1, .03, .3, .003)
    nf = int((w - (.7 if fridge else 0)) / 1.42) if fridge else 0
    for i in range(nf): put('fridge_bar', -w / 2 + .72 + i * 1.42, 0, -.31, 0)
    if fridge: put('fridge_tall', w / 2 - .33, 0, -.35, 0)
    with obj('barback', col='none' if fridge else 'mesh'):
        bw = nf * 1.42 if fridge else w - .1; bx = -w / 2 + .01 + bw / 2 if fridge else 0
        if bw > .5:
            if not fridge: box(backmat, bx, 0, -.27, bw, .87, .5, .004)
            box('steel', bx, .87, -.29, bw, .03, .56, .004)
            if back == 'shelves':
                for j in range(rows): yy = 1.32 + j * .37; box(backmat, bx, yy, -.14, bw - .1, .032, .26, .003); [tube('blk_metal', [(x, yy - .12, -.03), (x, yy, -.03), (x, yy, -.24)], .008, 6) for x in np.linspace(bx - bw / 2 + .2, bx + bw / 2 - .2, max(2, int(bw / 1.1)))]
                for j in range(rows):
                    with at(bx, 0, -.14): rowof(['spirit', 'spirit2', 'spirit3', 'wine', 'wine'], bw - .3, .04, 1.355 + j * .37, .095 + .03 * j, seed + j)
                with at(bx, 0, -.16): rowof(['spirit2', 'spirit', 'spirit3'], bw - .7, -.06, 1.355, .13, seed + 9)
            elif back == 'crates':
                for i in range(int(bw / .46)): x = bx - bw / 2 + .3 + i * .46; [St_put(q.choice(['crate_red', 'crate_yellow']), x + jit(.02), .905 + .285 * j, -.25, jit(4)) for j in range(q.choice([1, 2, 2, 3]))]
    zz = zc - .02; put('till', w * .22, y + .005, zz + .1, 180, col='none'); put('cardreader', w * .22 - .3, y + .005, zz - .1, 12, col='none')
    for i in range(taps): put('taps', -w * .3 + i * w * (.32 if taps < 4 else .6 / (taps - 1)), y + .005, zz + .05, 180, col='none')
    things([('cups', -w * .42, zz + .1, 0), ('cups', -w * .42 + .11, zz + .13, 0), ('cups', w * .4, zz + .1, 0), ('cup', w * .05, zz - .2, 0), ('beer', -w * .12, zz - .18, 0), ('food_lime_01', w * .33, zz + .1, 0, .01), ('lemon', w * .33 + .08, zz + .06, 40, .01), ('can_beer', -w * .2, zz - .22, 30)], y + .005)
    m = max(1, round(w / 1.7))
    for i in range(m):
        x = -w / 2 + w * (i + .5) / m
        if pend: put(relit(pend + '_x', circ, k), x, pendy if pend == 'pendant' else pendy + .85, zc - .05, 0, col='none', shadow=False)
        if i % 2 == 0 or m < 4: light('bar_%s' % circ, 'spot', x, pendy + .02, zc - .05, circ, lum, k, 4.5, (0, -1, 0), angle=135, inner=60)
    light('barback_' + circ, 'point', 0, min(pendy + .5, 2.5), -.75, circ, lum * .8, k + 150, 5); light('barfront_' + circ, 'point', 0, pendy + .25, zc - 1.6, circ, lum * .6, k, 5); fridge and light('barfridge', 'point', -w * .2, .6, -1.0, 'fridge', 140, 5200, 2.8)
    cust = zc - deep / 2 - .50
    for i in range(n): x = -w / 2 + .3 + (w - .6) * (i + .5) / n; spot(place, x, 0, cust, jit(8), 'stool' if i < stools else ('lean' if i % 2 else 'stand'), only if i >= stools else '', (x, 1.45, -.4)); i < stools and put('stool_bar', x, 0, cust, 0)
    for i in range(workers): x = -w / 2 + w * (i + .7) / (workers + .4); spot(place, x, 0, -.56 - gap * .5, 180, 'work', 'pour', (x, 1.45, cust))
    if board: put_board = ('drinks', w / 2 - .1)
    return cust
def zone_here(place, x0, x1, z0, z1, y0=-.15, y1=2.7, echo='hall', quiet=0):
    a, b = P3(x0, y0, z0), P3(x1, y1, z1); zone(place, *[f(a[i], b[i]) for i in (0, 1, 2) for f in (min, max)], echo, quiet)
def merch_set(w=3.6, circ='merch', tables=2, y=.0, lampy=2.3, lamps=True, grid='gridwall', seed=0):
    """Shirts on a grid wall, tables with piles, the price board, one person who has heard every joke."""
    n = max(2, int(w / .95))
    for i in range(n):
        x = -w / 2 + w * (i + .5) / n; put(grid, x, 0, -.16, 0, col='none')
        for j, (dx, dy) in enumerate(((-.24, 1.92), (.25, 1.90), (-.24, 1.18), (.24, 1.16))): put('tee%d' % ((i * 3 + j + seed) % 6), x + dx, dy, -.20, 0, .74, col='none'); put('hanger', x + dx, dy - .005, -.20, 0, .74, col='none')
    tw = 1.85
    for i in range(tables):
        x = (i - (tables - 1) / 2) * tw; put('foldtable', x, 0, -1.55, 0); put('cloth_black', x, 0, -1.55, 0, col='none')
        things([('stack_tee', x - .7, -1.55, 3), ('stack_tee2', x - .38, -1.53, -4), ('stack_tee', x - .06, -1.55, 2), ('stack_tee2', x + .3, -1.56, 5), ('cardreader', x + .7, -1.7, 12)] if i % 2 == 0 else [('metal_toolbox', x - .5, -1.45, 180), ('laptop_mail', x + .05, -1.42, 168), ('can_kola', x + .4, -1.35, 0), ('stack_tee2', x + .66, -1.55, 4), ('gaffer', x + .4, -1.7, 0)], .762)
    with obj('merchstuff', col='none'):
        x = tables * tw / 2 - .05; box('wood_dark', x - .1, .76, -1.62, .34, .45, .02, .003); sign_ = 'merchp'; card('sign_' + SIGN, sign_, (x - .1, .985, -1.632), (0, 0, -1), .30, 0)
        box('blk_metal', 0, lampy + .02, -2.1, w * .9, .03, .03, .003)
    things([('cardboard_box_01_0', .35, -1.5, 0), ('cardboard_box_01_0', -.35, -1.48, 6), ('case_small', -w * .34, -1.5, 0)], 0)
    if lamps:
        for x in (-w * .32, 0, w * .32): put('par', x, lampy + .06, -2.1, 180, .7, rx=-38, col='none')
        for x in (-w * .3, w * .3): light('merch', 'spot', x, lampy - .15, -2.05, circ, 1700, 3200, 5, (0, -.72, .7), angle=95, inner=50)
    for x in (-w * .25, w * .22): spot('merch', x, 0, -.85, 180, 'work', 'sell count_merch', (x, 1.4, -3))
    for x in (-w * .42, -w * .14, w * .14, w * .42): spot('merch', x, 0, -2.45, 0, 'stand', '', (x, 1.3, -.2))
    zone_here('merch', -w / 2 - .2, w / 2 + .2, -3.0, 0)
def box_set(circ='box', w=1.6, desk='foldtable', z=-1.1):
    put(desk, 0, 0, z, 0, (w / 1.8, 1, .85)); put('cloth_black', 0, 0, z, 0, (w / 1.8, 1, .85), col='none') if desk == 'foldtable' else None
    things([('metal_toolbox', -w * .3, z + .1, 180), ('laptop_mail', w * .05, z + .08, 172), ('clipboard', w * .32, z - .02, 14), ('cardreader', w * .2, z - .22, 0), ('mug', -w * .05, z + .25, 0), ('gaffer_w', w * .42, z + .2, 0)], .765)
    for x in (-w * .22, w * .24): put('plastic_monobloc_chair_01' if x < 0 else 'SchoolChair_01', x, 0, z + .72, 0 if False else 180 - 180 + jit(8), .92, col='none'); spot('box', x, 0, z + .70, 180, 'sit', 'tickets' if x < 0 else '', (x, 1.4, z - 1.5))

# ---------------------------------------------------------------- wet rooms
def stall(x, w=.92, d=1.5, mat='p_grey', h=2.0, place='wc_public', door_=True, shut=False, scr=6, seed=1, end=True, side_=True):
    """A lavatory between two thin walls. Origin at the wall behind it."""
    with obj('stall', col='mesh'):
        if side_: box(mat, x - w / 2, .14, -d / 2, .024, h - .14, d, .003)
        if end: box(mat, x + w / 2, .14, -d / 2, .024, h - .14, d, .003)
        for a, b in ((x - w / 2, x - .33), (x + .33, x + w / 2)): box(mat, (a + b) / 2, .14, -d, b - a, h - .14, .026, .003)
        [cyl('steel', x + s * w / 2, 0, -d, .014, .14, 10) for s in (-1, 1)]; tube('steel', [(x - w / 2, h + .02, -d), (x + w / 2, h + .02, -d)], .013, 8)
    if scr:
        with obj('stall_scrawl', col='none', shadow=False): stick_wall((x - w / 2 + .0125, -d + .05), (x - w / 2 + .0125, -.05), .9, 1.9, scr * 2, -1, seed=seed, scr=scr, clump=2); stick_wall((x + w / 2 - .0125, -d + .05), (x + w / 2 - .0125, -.05), .9, 1.9, scr * 2, 1, seed=seed + 1, scr=scr, clump=2)
    put('wc', x, 0, -.32, 0, col='box'); put('paperroll', x + w / 2 - .014, .80, -.62, 90, (.8, .8, .8), col='none')
    if door_: leaf('stall%d' % seed, x - .325, 0, -d, 0, .65, h, mat, 'cubicle', 0 if shut else -80, room=St.room, lock='x' if shut else '')
    spot(place, x, 0, -1.02, 0, 'stand', 'toilet')
def urinals(x, n, step=.72, y=.42, mat='p_grey', place='wc_public', div=True):
    for i in range(n):
        u = x + (i - (n - 1) / 2) * step; put('urinal', u, y, -.0, 0, col='box'); spot(place, u, 0, -.62, 0, 'stand', 'toilet')
        if div and i < n - 1:
            with obj('divider'): box(mat, u + step / 2, .75, -.2, .02, .7, .4, .004)
def basins(x, n, step=.7, y=.86, mirror=True, place='wc_public', trough=None, back='tile_white'):
    if trough:
        with obj('trough'): w = n * step; box(trough, x, .66, -.24, w, .22, .46, .02); box('dark_grey', x, .881, -.25, w - .1, .002, .34, 0)
    for i in range(n):
        u = x + (i - (n - 1) / 2) * step
        if not trough: put('sink', u, y, 0, 0, col='box')
        put('tap', u, y + (.06 if trough else 0), -.08, 0, col='none', kind='tap', args=dict(sound='tap', seconds=6, what='tap')); spot(place, u, 0, -.72, 0, 'stand', 'wash_face')
    if mirror:
        with obj('mirror', col='none'): box('mirror', x, 1.2, -.008, n * step - .1, .75, .012, .001); [box('steel', x + s * (n * step / 2 - .05), 1.2, -.010, .012, .75, .018, .002) for s in (-1, 1)]
    put('soap', x + (n / 2 - .5) * step + .28, 1.18, 0, 0, col='none'); 
def shower_set(x=0, w=1.0, d=.95, kind='curtain', mat='cloth_white', tiles=None, seconds=600):
    """A shower in a corner of a tiled room; origin at the wall with the tap."""
    put('shower', x, 0, 0, 0, col='none', kind='tap', args=dict(seconds=seconds, sound='shower', what='shower'))
    with obj('shower_tray', col='mesh'): box('porcelain', x, 0, -d / 2, w, .035, d, .01); 
    with obj('shower_fix', col='none'):
        cyl('chrome', x, .036, -d * .5, .05, .003, 20, .001)
        if kind == 'curtain': tube('chrome', [(x - w / 2, 1.98, 0), (x - w / 2, 1.98, -d), (x + w / 2, 1.98, -d), (x + w / 2, 1.98, 0)], .012, 10, .06); curtain(mat, (x - w / 2 + .05, -d), (x - w * .02, -d), .10, 1.96, .12, .035, 6, 6)
        elif kind == 'glass': [quad('glass_frost', (x - w / 2, .04, z), (x + w * .1, .04, z), (x + w * .1, 1.95, z), (x - w / 2, 1.95, z), (0, 0, s)) for z, s in ((-d - .004, -1), (-d + .004, 1))]; box('chrome', x - w * .2, 1.95, -d, w * .62, .02, .02, .003); box('chrome', x + w * .1, .04, -d, .02, 1.92, .02, .003)
        elif kind == 'wall': box('tile_white', x - w / 2, 0, -d / 2, .08, 1.95, d, .004)
    spot('shower', x, .036, -d * .48, 180, 'stand', 'shower')
def hooks(x, n, y=1.7, step=.18, items=(), mat='wood_dark'):
    """A board with hooks and what hangs there. items: (part, hook)."""
    with obj('hooks', col='none'): box(mat, x, y - .05, -.012, n * step + .1, .10, .024, .004); [tube('blk_metal', [(x + (i - (n - 1) / 2) * step, y, -.02), (x + (i - (n - 1) / 2) * step, y - .03, -.08), (x + (i - (n - 1) / 2) * step, y + .02, -.09)], .007, 7, .02) for i in range(n)]
    for p, i in items: u = x + (i - (n - 1) / 2) * step; put(p, u, y - .02 + (.02 if 'towel' in p else .02), -.09, jit(6), (.8, 1, 1.5) if 'towel' not in p else 1, col='none')

# ---------------------------------------------------------------- rooms for people who wait
FOOD = [('vintage_electric_kettle', 60), ('mugs', 90), ('chips', 10), ('hummus', 60), ('bowl_couscous', 0), ('wooden_cutting_board', 8), ('bananas', 20), ('baguettes', 0), ('CheeseBox_01', 10), ('wine', 0), ('plastic_thermos', 40), ('wooden_bowl_01', 0)]
def snack_table(x, w=1.8, cloth='cloth_white', seed=1, table='foldtable', z=-.42):
    """What the rider asked for, more or less."""
    q = random.Random(seed); put(table, x, 0, z, 0, (w / 1.8, 1, .92)); table == 'foldtable' and cloth and put(cloth, x, 0, z, 0, (w / 1.8, 1, .92), col='none'); L_ = q.sample(FOOD, min(len(FOOD), int(w / .24))); h = .765
    for i, (n, r) in enumerate(L_): put(n, x - w / 2 + .2 + (w - .35) * i / max(1, len(L_) - 1), h, z + q.uniform(-.05, .14), r + q.uniform(-8, 8), col='none')
    for i in range(5): put(q.choice(['can_volt', 'can_beer', 'pet', 'can_kola', 'pet']), x + q.uniform(-w / 2 + .1, w / 2 - .1), h, z - .26 + q.uniform(-.03, .05), q.uniform(0, 360), col='none')
    things([('food_apple_01', x + w * .1, z - .2, 0), ('food_apple_01', x + w * .1 + .09, z - .22, 60), ('waterpack', x - w * .3, z + .05, 5, -.765)], h); 
def mirror_table(x, w=2.6, n=2, circ='mirror', mat='wood_counter', y=.74, lum=1300, seat=('folding_wooden_stool', 'metal_stool_02'), spots=True, place='dressing', kind='mirror_bulbs', k=2700):
    with obj('mirrortable'): box(mat, x, y, -.26, w, .05, .5, .006); [box('wood_dark', u, 0, -.26, .05, y, .44, .004) for u in (x - w / 2 + .05, x + w / 2 - .05)]
    for i in range(n):
        u = x - w / 2 + w * (i + .5) / n
        if kind == 'mirror_bulbs': put('mirror_bulbs', u, y + .24, -.03, 0, col='none')
        else:
            with obj('mirror', col='none'): box('mirror', u, y + .25, -.012, .7, .9, .012, .001); box(relit_mat(circ, k), u, y + 1.2, -.05, .72, .035, .05, .005)
        put(seat[i % len(seat)], u, 0, -.88, jit(20), col='none'); spots and spot(place, u, 0, -.88, 0, 'sit', '', (u, 1.4, -.1))
    light('mirror', 'point', x, y + .75, -.55, circ, lum, k, 4.5); q = random.Random(int(x * 10) + n)
    for i, p in enumerate(('gaffer', 'medical_tape', 'can_kola', 'mug', 'laptop_daw', 'pet', 'can_volt')): put(p, x - w * .45 + w * .9 * (i + .5) / 7, y + .05, -.26 + q.uniform(-.1, .1), q.uniform(-20, 20), col='none')
def relit_mat(circ, k): return 'L.%s.%d' % (circ, k)
def sofa(n, x, z, ry, seats=2, place='dressing', s=1, col='box'):
    """A sofa somewhere in the room (its front looks to local -z when ry = 0), with places to sit."""
    put(n, x, 0, z, ry, s, col=col); w = size(n)[0] * (s if np.isscalar(s) else s[0]) - .5
    with at(x, 0, z, ry):
        for i in range(seats): spot(place, -w / 2 + w * (i + .5) / seats if seats > 1 else 0, 0, -.12, 180, 'sit')
def coffee_mess(x, z, h, seed=1, n=7, r=.32):
    q = random.Random(seed)
    for i in range(n): a = q.uniform(0, 6.28); d = q.uniform(.05, r); put(q.choice(['pint', 'can_beer', 'can_dead', 'cigarette_pack', 'plate_used', 'mug', 'can_volt', 'office_notepads_8', 'lemon']), x + d * math.cos(a), h, z + d * math.sin(a), q.uniform(0, 360), col='none')
def rail_set(x, z=-.32, seed=1, n=6, ry=0):
    q = random.Random(seed); put('rail', x, 0, z, ry, col='none')
    with at(x, 0, z, ry):
        for i in range(n): u = -.6 + i * 1.2 / max(1, n - 1); p = q.choice(['shirt_plain', 'shirt_grey', 'tee3', 'towel_hung', 'towel_hung_b', 'shirt_plain']); t = 'towel' in p; put(p, u, 1.64 if t else 1.52, 0, 90 + jit(8), col='none'); t or put('hanger', u, 1.525, 0, 90, col='none')
def office_set(w=2.0, seed=1, desk='metal_office_desk', board=True, chair='chair_cafe2'):
    """A desk at the wall with a person behind it who knows everything. The desk's user looks at the wall."""
    dy = size(desk)[1]; put(desk, 0, 0, -.50, 0, col='box'); things([('laptop_mail', 0, -.52, 0), ('desk_lamp_arm_01', -.7, -.28, -30), ('mug', .42, -.55, 0), ('clipboard', -.45, -.62, -16), ('office_notepads_5', -.62, -.62, 10), ('radio', .72, -.32, 20), ('gaffer', .62, -.62, 0), ('stationery_supplies_8', .5, -.28, 0)], dy)
    put(chair, 0, 0, -1.25, 180, col='none'); spot('office', 0, 0, -1.22, 0, 'sit', 'settle laptop', (0, .95, -.5))
    if board:
        with obj('pinboard', col='none'):
            box('cork', 0, 1.25, -.012, 1.5, .8, .02, .003); [box('oak', 0, y, -.014, 1.56, .03, .03, .003) for y in (1.23, 2.03)]; [box('oak', x, 1.23, -.014, .03, .83, .03, .003) for x in (-.76, .76)]; q = random.Random(seed)
            for i, it in enumerate(('day', 'day2', 'wifi', 'evac', 'poster%d' % (seed % 6))): sign(it, -.6 + i * .3, 1.66 + q.uniform(-.1, .1), -.024, (0, 0, -1), .2 if it != 'evac' else .27, q.gauss(0, 2.5), .001 + .0006 * i)
            paper('rider', .12, 1.42, -.024, (0, 0, -1), .16, 4); 
def kitchen_line(w=3.4, hood_=True, fridge=True, seed=1, kind='steel'):
    """A kitchen along a wall: range under a hood, tables, a big fridge; two cooks."""
    x = -w / 2
    if fridge: put('fridge_steel', x + .66, 0, -.43, 0, col='box'); x += 1.36
    put('range', x + .47, 0, -.42, 0, col='box'); hood_ and put('hood', x + .75, 1.55 if False else 1.95, -.47, 0, (.85, .75, 1), col='none'); xr = x + .47; x += .98
    while w / 2 - x > .75: t = min(1.4, w / 2 - x); put('kit_table', x + t / 2, 0, -.37, 0, (t / 1.4, 1, 1), col='box'); x += t + .02
    things([('stockpot', xr - .15, -.35, 0, .92), ('pan', xr + .22, -.5, 30, .92), ('plates', w / 2 - .25, -.3, 0, .91), ('bowls', w / 2 - .5, -.28, 0, .91), ('wooden_cutting_board', w / 2 - .95, -.42, 5, .91), ('yellow_onion', w / 2 - .85, -.4, 0, .95), ('yellow_onion', w / 2 - 1.02, -.38, 40, .95), ('brass_pot_01', w / 2 - .7, -.18, 0, .91)])
    with obj('kitshelf', col='none'): box('steel', w / 2 - .75, 1.55, -.16, 1.4, .025, .3, .003); [box('steel', w / 2 - .75 + s * .6, 1.40, -.14, .02, .15, .26, .002) for s in (-1, 1)]
    things([('mugs', w / 2 - 1.2, -.16, 0), ('bowls', w / 2 - .9, -.16, 0), ('jug_01', w / 2 - .55, -.16, 40), ('pot_enamel_01', w / 2 - .25, -.16, 0)], 1.575); spot('kitchen', xr, 0, -1.12, 0, 'work', 'cook'); spot('kitchen', w / 2 - .7, 0, -1.05, 0, 'work', 'cook' if False else '')
def buffet(w=3.6, seed=1, hot=('chafe_dal', 'chafe_veg'), place='resto', cloth='cloth_white', coffee=True, menu=True):
    """Food on folding tables against a wall."""
    n = max(1, round(w / 1.85)); tw = w / n; h = .765
    for i in range(n): x = -w / 2 + tw * (i + .5); put('foldtable', x, 0, -.45, 0, (tw / 1.85, 1, 1)); cloth and put(cloth, x, 0, -.45, 0, (tw / 1.85, 1, 1), col='none')
    L_ = ([('urn', 0), ('mugs', 0), ('mugs', 90)] if coffee else []) + [('plates', 0), ('bowls', 0), ('cutlery', 0), ('salad', 0)] + [(c, 0) for c in hot] + [('bowl_couscous', 0), ('baguettes', 0), ('tart', 0)]; ws = [max(.2, size(k)[0]) for k, _ in L_]; g = max(.02, (w - .3 - sum(ws)) / len(ws)); x = -w / 2 + .12; sc = min(1, (w - .25) / (sum(ws) + .02 * len(ws)))
    for (k, r), a in zip(L_, ws): put(k, x + (a * sc) / 2, h, -.42 + jit(.05), r + jit(4), sc if sc < 1 else 1, col='none'); x += (a + g) * sc
    if menu:
        with obj('menuboard', col='none'): sign('menu', 0, 1.75, -.02, (0, 0, -1), .62); box('wood_dark', 0, 1.32, -.010, .68, .88, .018, .004)
    m = max(2, int(w / .9)); [spot(place, -w / 2 + w * (i + .5) / m, 0, -1.25, jit(6), 'stand', 'breakfast lunch dinner coffee snack hang meeting') for i in range(m)]
def dining(x, z, ry=0, n=4, table='foldtable', chair='chair_cafe', place='resto', tw=None, stuff=True, seed=0, ends=False, chairs=None, s=1, cdist=.33, ccol='box'):
    """A table with chairs on both long sides and places at them."""
    sz = size(table); w = tw or sz[0]; q = random.Random(seed + int(x * 7 + z * 13)); d = sz[2]
    with at(x, 0, z, ry):
        put(table, 0, 0, 0, 0, (w / sz[0], 1, 1)); k = max(1, n // 2)
        for sd in (-1, 1):
            for i in range(k):
                if sd > 0 and k + i >= n: continue
                u = (i - (k - 1) / 2) * (w / k) * .94; c = q.choice(chairs) if chairs else chair; put(c, u, 0, sd * (d / 2 + cdist), (180 if sd < 0 else 0) + q.uniform(-12, 12), col=ccol); spot(place, u, 0, sd * (d / 2 + cdist - .02), 0 if sd < 0 else 180, 'sit')
        if stuff:
            for i in range(max(2, n)): put(q.choice(['mug', 'pint', 'pet', 'plate_used', 'can_kola', 'mug', 'bowls' if False else 'plate']), q.uniform(-w / 2 + .15, w / 2 - .15), sz[1], q.uniform(-d * .32, d * .32), q.uniform(0, 360), col='none')
def tee_chair(c): return 0
def cases(items, room=None):
    """(kind, x, z, turn, layers) flight cases with friends on top."""
    for n, x, z, ry, k in items: [put(n, x + jit(.01), i * (size(n)[1] - .01), z + jit(.01), ry + jit(1.5), room=room) for i in range(k)]
def mess(rects, n, seed=12, y=0, what=('can_dead', 'cup', 'cup', 'can_beer', 'pet')):
    q = random.Random(seed)
    for i in range(n): r = q.choice(rects); p = q.choice(what); lie = q.random() < .5 and p != 'cup'; put(p, q.uniform(r[0], r[1]), y + (.035 if lie else 0), q.uniform(r[2], r[3]), q.uniform(0, 360), rx=90 if lie else 0, col='none', shadow=False, room='mess')
def stains(rects, n, seed=3, y=0, size_=(.12, .5)):
    q = random.Random(seed)
    with obj('gum', col='none', shadow=False):
        for i in range(n): r = q.choice(rects); card('scrawl', 'm%d' % q.randint(0, 9), (q.uniform(r[0], r[1]), y, q.uniform(r[2], r[3])), (0, 1, 0), q.uniform(*size_), q.uniform(0, 360), lift=.0015 + .0003 * (i % 5))
def posters(r, side, us, y=1.62, w=.5, items=None, seed=1, glued=True):
    """Bills on a wall, this house's own."""
    q = random.Random(seed)
    with on(r, side, 0):
        s = 1 if side in ('N',) else -1 if side == 'S' else 1
    r_ = R_(r) if isinstance(r, str) else r
    for i, u in enumerate(us):
        with on(r_, side, u):
            with obj('poster', col='none', shadow=False): sign((items or ['poster%d' % k for k in range(6)])[i % (len(items) if items else 6)], 0, y + q.uniform(-.04, .04), 0, (0, 0, -1), w, q.gauss(0, 1.2), .002 + .0008 * (i % 4))
def pit_spots(x0, x1, z0, z1, n=20, y=0, look=None, seed=2, place='pit'):
    q = random.Random(seed); c = max(1, round(math.sqrt(n * (x1 - x0) / (z1 - z0)))); rr = math.ceil(n / c); k = 0
    for j in range(rr):
        for i in range(c):
            if k < n: spot(place, x0 + (x1 - x0) * (i + .5) / c + q.uniform(-.2, .2), y, z1 - (z1 - z0) * (j + .5) / rr + q.uniform(-.2, .2), q.uniform(-14, 14), 'stand', '', look); k += 1
def crowd(*areas): Plan.site['crowd'] = [dict(min=[a[0], a[4] if len(a) > 4 else Plan.spec.get('floor', 0), a[2]], max=[a[1], (a[4] if len(a) > 4 else Plan.spec.get('floor', 0)) + 2, a[3]], pit=bool(a[5]) if len(a) > 5 else False, want=a[6] if len(a) > 6 else 0) for a in areas]
def guards(x, z, s=-1, w=2.2):
    """Four places for security at the public door; s: outwards along z."""
    for dx, dz, p, o in ((-w / 2, s * .55, 'stand', 'guard'), (w / 2, s * .55, 'stand', 'guard'), (-w / 2 - .1, -s * .8, 'stand', ''), (w / 2 + .1, -s * .8, 'lean', '')): spot('door', x + dx, Plan.spec.get('door_y', 0), z + dz, 180 if s < 0 else 0, p, o)
    a, b = sorted((z + s * 1.5, z - s * 1.4)); zone('door', x - w / 2 - .6, x + w / 2 + .6, -.2, 2.6, a, b, 'corridor')
def corner_stair(xt, xl, xe, za, z0, z1, y1, y0=0, n1=4, n2=13, mat='timber', side=None, nose='tape_yellow', rail='blk_metal'):
    """Up in a corner: n1 steps away from the road between xl and xe, a landing, then n2 steps towards -x that end at xt."""
    r = (y1 - y0) / (n1 + n2); yl = y0 + n1 * r; side = side or mat
    with at((xl + xe) / 2, y0, za): stair(xe - xl - .02, n1, r, (z0 - za) / n1, mat, side=side, nose=nose, rails=(-1,), rail=rail)
    with obj('landing', layer='Ground', col='mesh'): plate(mat, [(xl - .005, z0 - .005), (xe, z0 - .005), (xe, z1), (xl - .005, z1)], yl); quad(side, (xl, y0, z0), (xl, y0, z1), (xl, yl, z1), (xl, yl, z0), (-1, 0, 0))
    with at(xl, yl, (z0 + z1) / 2, -90): stair(z1 - z0 - .04, n2, r, (xl - xt) / n2, mat, side=side, nose=nose, rails=(1,), rail=rail, under=n1 * r)
def spiral(r, n, rise, a0, turn, mat='blk_metal', rail='brass', pole='blk_metal'):
    """Round a pole from local (0, 0, 0): n steps, the first begins at the angle a0 (0 is +x, 90 is +z), all of them turn by turn degrees."""
    da = math.radians(turn) / n; a0 = math.radians(a0); P = lambda q, R, y: (R * math.cos(q), y, R * math.sin(q)); cyl(pole, 0, 0, 0, .055, n * rise + 1.0, 18, .01); top = []
    for i in range(n):
        a, b = a0 + da * i, a0 + da * (i + 1.14); y = (i + 1) * rise; c = (a + b) / 2; g = math.copysign(1, da)
        for u, v in ((a, c), (c, b)): quad(mat, P(u, .04, y), P(u, r, y), P(v, r, y), P(v, .04, y), (0, 1, 0)); quad(mat, P(u, .04, y - .045), P(u, r, y - .045), P(v, r, y - .045), P(v, .04, y - .045), (0, -1, 0)); quad(mat, P(u, r, y - .045), P(v, r, y - .045), P(v, r, y), P(u, r, y), (math.cos((u + v) / 2), 0, math.sin((u + v) / 2)))
        for q, s in ((a, 1), (b, -1)): quad(mat, P(q, .04, y - .045), P(q, r, y - .045), P(q, r, y), P(q, .04, y), (s * g * math.sin(q), 0, -s * g * math.cos(q)))
        i < n - 3 and (tube(mat, [P(c, r - .03, y), P(c, r - .03, y + .95)], .010, 7), top.append(P(c, r - .03, y + .95)))      # the last steps are open: there one gets off
    tube(rail, top, .021, 10, .05)
