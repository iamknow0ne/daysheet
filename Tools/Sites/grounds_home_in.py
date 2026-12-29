"""Home, from the inside (Rooms' kit). One staircase, one flat on the first floor, the café under it, the small supermarket next door.
What one remembers: that the bag stands in the way, that the cups have an order, and that nothing hums. Next door everything hums."""
F1, FH, Y2 = 3.57, 2.6, 7.14; WX = (-5.4, -2.75, -.1, 2.55, 5.2, 7.85); RISE, RUN, NS = .21, .272, 17; ZT = 4.9 + NS * RUN; AT = ATLAS['sign']; SG = 'sign_home'
_w = lambda c, s=(.05, .4): dict(_c(c, s), size=3)
mats(dict(w_live=_w((.98, .93, .85)), w_pale=_w((1, .975, .93)), w_kit=_w((.99, .94, .82)), w_hall=_w((.98, .92, .82)), w_bed=_w((.82, .90, .94)), w_ceil=_w((1, 1, 1)), w_stair=_w((.94, .84, .68)), w_dado=_w((.40, .22, .15), (.2, .62)), w_cafe=_w((.94, .78, .57)), w_shop=_w((1, 1, 1)), w_bath=_w((.90, .97, .95)), w_stone=_t('cream_plaster', 3, (.98, .95, .87), (0, .35)), w_door=_c((.17, .36, .40), (.35, .7)), w_floor=dict(_c((.94, .94, .92), (.30, .55)), size=3), w_coat1=_t('hessian_230', .35, (.78, .56, .34), (0, .12), double=True), w_coat2=_t('cotton_jersey', .35, (.17, .22, .34), (0, .15), double=True), w_coat3=_t('cotton_jersey', .35, (.42, .46, .38), (0, .15), double=True), w_front=_t('painted_plaster_wall', 3, (1.18, 1.08, .90), (0, .35)), w_red=_c((.34, .07, .06), (.35, .7)), w_green=_c((.10, .34, .23), (.35, .7)),
    w_parquet=_t('herringbone_parquet', 1.5, (1.12, .93, .70), (.05, .62)), w_net=dict(tint=[.95, .94, .90], smooth=[.1, .1], alpha='glass', opacity=.50, double=True), w_sofa=_t('hessian_230', .4, (.62, .78, .58), (0, .12)), w_worn=_t('hessian_230', .4, (.84, .98, .76), (0, .12)), w_rug=_t('hessian_230', .5, (.62, .22, .16), (0, .1)), w_rug2=_t('hessian_230', .5, (1.0, .86, .62), (0, .1)), w_blanket=_t('towel', .4, (.95, .62, .26), (0, .15), double=True), w_linen=_t('cotton_jersey', .4, (1.5, 1.66, 1.62), (0, .22), double=True), w_quilt=_t('cotton_jersey', .5, (.52, .72, .86), (0, .2), double=True), w_drape=_t('cotton_jersey', .4, (.92, .62, .36), (0, .2), double=True), w_shade=dict(tint=[.9, .82, .66], smooth=[.1, .1]),
    w_wood=_t('oak_veneer_01', 1.2, (1.0, .82, .60), (.05, .5)), w_runner=_t('dirty_carpet', 1.4, (.95, .24, .18), (0, .15)), w_runner2=_t('dirty_carpet', 1.4, (1.25, .52, .40), (0, .15)), w_enamel=_p((.90, .89, .84), .8), w_carrot=_p((.86, .34, .06), .35), w_leek=_p((.42, .56, .22), .35), w_potato=_p((.56, .40, .22), .2), w_onion=_p((.66, .36, .14), .5), w_lemon=_p((.92, .78, .10), .5), w_apple=_p((.62, .10, .07), .7), w_orange=_p((.92, .42, .05), .45), w_cabbage=_p((.34, .52, .26), .4), w_tomato=_p((.72, .08, .05), .8), w_pumpkin=_p((.80, .30, .05), .5), w_belt=_c((.09, .09, .095), (.2, .4)), w_shelf=_p((.86, .87, .86), .45), w_latch=_p((.50, .48, .44), .42, .7)))
view((5.2, 1.65, -4), (2, 4, 8), 24)
# ================================================================ the plan
room('entry', 4.1, 6.9, .3, 4.9, 0, 3.27, dict(W='w_stair', E='w_stair', S='w_stair', N=None), 'tile_cement', 'ceil_white', 'p_brown', ('w_dado', 1.25), .5, 'home_hall', 'corridor', ev=.2)
room('stairs', 4.1, 6.9, 4.9, 12.7, 0, Y2 + 2.6, 'w_stair', 'tile_cement', 'ceil_white', 'p_brown', ('w_dado', 1.25), .5, 'home_hall', 'corridor', ev=.2)
room('landing', 4.1, 6.9, 3.6, 4.9, F1, F1 + FH, dict(W='w_stair', E='w_stair', S='w_stair', N=None), 'planks', 'ceil_white', 'p_brown', ('w_dado', 1.1), .5, 'home_hall', 'corridor', ev=.2)
hole('z', 4.9, 5.5, 2.8, 0, 3.27, 'hole', bare=True); hole('z', 4.9, 5.5, 2.8, F1, F1 + FH, 'hole', bare=True)
flat = lambda id, x0, x1, z0, z1, wall, floor, ev, base='white_paint', tone=.75, quiet=.8, dado=None: room(id, x0, x1, z0, z1, F1, F1 + FH, wall, floor, 'w_ceil', base, dado, tone, id, 'small', quiet, ev=ev)
flat('home_hall', .9, 3.9, 3.9, 5.1, 'w_hall', 'w_parquet', .5, quiet=.7); flat('home_kitchen', .9, 3.9, .3, 3.7, 'w_kit', 'tile_cement', .8); flat('home_sofa', -3.8, .78, .3, 5.1, 'w_live', 'w_parquet', .8, quiet=.9)
flat('home_bed', -7.7, -3.94, .3, 3.9, 'w_bed', 'w_parquet', .6, quiet=1); flat('home_bath', 1.6, 3.9, 5.3, 7.5, 'w_bath', 'tile_cement', .5, None, .72, .9, ('tile_metro', 1.52))
room('home_cafe', -7.7, 3.7, .3, 8.4, 0, 3.27, 'w_cafe', 'tile_cement', 'w_ceil', 'wood_dark', ('wood_dark', 1.05), .6, 'home_cafe', 'small', ev=.9)
room('home_shop', 10.3, 23.7, .3, 10.4, 0, 3.2, 'w_shop', 'w_floor', 'w_ceil', 'p_grey', None, .75, 'home_shop', 'small', ev=1.25)
# ------ doors
door('street', 'z', .15, 5.2, 1.4, 2.6, 0, 'w_door', double=True, into=1, maker=gleaf, en='Number 37', fr='Le 37', trim='w_door', room='outside')
door('flat', 'x', 4.0, 4.36, .90, 2.08, F1, 'w_dado', into=-1, hinge=0, en='Home', fr='Chez toi', trim='white_paint', room='landing')
door('kitchen', 'z', 3.8, 1.5, .88, 2.06, F1, 'white_paint', into=-1, hinge=0, en='Kitchen', fr='Cuisine', start=1, trim='white_paint', room='home_hall')
hole('x', .84, 4.5, 1.0, F1, F1 + 2.18, 'hole', 'white_paint')
door('bed', 'x', -3.87, 3.3, .88, 2.06, F1, 'white_paint', into=1, hinge=1, en='Bedroom', fr='Chambre', start=1, trim='white_paint', room='home_sofa', turn=170)
door('bath', 'z', 5.2, 2.28, .90, 2.06, F1, 'white_paint', into=1, hinge=1, en='Bathroom', fr='Salle de bains', trim='white_paint', room='home_hall')
window('x', 4.0, 6.5, .75, F1 + 1.55, F1 + 2.2, 'white_paint', 2, 1, glass='glass_frost', lit=0)
door('cafe', 'z', .15, -1.4, 1.05, 2.45, 0, 'w_red', into=1, hinge=1, maker=gleaf, en='Le Retour', fr='Le Retour', trim='w_red', room='outside')
door('shop', 'z', .15, 13.0, 1.7, 2.4, 0, 'w_green', double=True, into=1, maker=gleaf, en='Mirabelle', fr='Mirabelle', trim='w_green', room='outside')
# ------ windows: ours are real, the others are other people's
for x, w in ((-6.2, 2.4), (-3.4, 2.4), (1.35, 3.0)): window('z', .15, x, w, .75, 2.72, 'w_red', 2 if w < 3 else 3, 1, glass='glass', lit=1, sill='zinc', bar=.07)
for x, w in ((11.2, .9), (16.2, 3.7), (20.9, 4.2)): window('z', .15, x, w, .55, 2.75, 'w_green', max(1, round(w / 1.4)), 1, glass='glass', lit=1, sill=None, bar=.06)
for x in WX[:4]: window('z', .15, x, 1.12, F1 + .16, F1 + 2.32, 'white_paint', 2, 3, glass='glass', lit=2.4, sill='lintel', bar=.05)
window('z', 12.85, 5.5, 1.25, 4.2, 6.4, 'white_paint', 2, 3, glass='glass', lit=1, sill='zinc'); window('z', 12.85, 5.5, 1.1, Y2 + .8, Y2 + 2.1, 'white_paint', 2, 2, glass='glass', lit=1, sill='zinc')
out = 'w_front'; outer('w_red', 'z', 0, -8, 3.9, -.15, 3.3, -1, 'front'); outer('w_stone', 'z', 0, 3.9, 10, -.15, 3.3, -1, 'front'); outer(out, 'z', 0, -8, 10, 3.3, 13.0, -1, 'front'); outer(out, 'z', 13, -8, 10, -.15, 13.0, 1, 'back'); outer(out, 'x', -8, 0, 13, -.15, 13.0, -1, 'side'); outer(out, 'x', 10, 0, 13, -.15, 13.0, 1, 'side')
outer('w_green', 'z', 0, 10, 24, -.15, 3.5, -1, 'front'); outer('cream_brick', 'z', 0, 10, 24, 3.5, 13.65, -1, 'front'); outer('cream_brick', 'z', 13, 10, 24, -.15, 13.65, 1, 'back'); outer('cream_brick', 'x', 24, 0, 13, -.15, 13.65, 1, 'side')
fk = random.Random(37); some = lambda: 'w_linen' if fk.random() < .4 else None
window('z', 0, 8.4, 1.2, .95, 2.6, 'white_paint', 2, 2, fake=True, blind='p_grey', sill='lintel', reveal='w_stone')
[window('z', 0, x, 1.12, y + .16, y + 2.32, 'white_paint', 2, 3, fake=True, blind=some(), sill='lintel', reveal=out) for k, y in enumerate((F1, 6.67, 9.77)) for x in WX if k or x > 4]
[window('z', 0, x, 1.3, y, y + 1.75, 'white_paint', 2, 2, fake=True, blind=some(), sill='lintel', reveal='cream_brick') for y in (4.5, 7.6, 10.7) for x in (11.6, 14.3, 17.0, 19.7, 22.4)]
[window('z', 13, x, 1.1, y + .7, y + 2.2, 'white_paint', 2, 2, fake=True, sill='zinc', reveal=out) for y in (0, F1, 6.67, 9.77) for x in (-6, -3, 0, 2.6, 8.4)]; [window('z', 13, x, 1.2, y, y + 1.6, 'white_paint', 2, 2, fake=True, sill='zinc', reveal='cream_brick') for y in (4.5, 7.6, 10.7) for x in (11.6, 15, 18.6, 22)]
raise_walls(); trims(); windows(); print('walls'); redraw()
for q in St.nodes:
    if q['m'].startswith('home_window') and q['room'] != 'outside': q['shadow'] = False      # the panes would keep the sun out

# ================================================================ things of one's own
def corner_uv(n): u0, v0, u1, v1, _ = AT[n]; return [(u0 + (u1 - u0) * .03, v1 - (v1 - v0) * .05)] * 4
def pack(n, x, y, z, w, d=.10, ry=0):
    """a printed box: its front is a picture, the rest has the colour of its corner. The front looks to -z"""
    u0, v0, u1, v1, asp = AT[n]; h = w / asp; s = corner_uv(n)
    with at(x, y, z, ry):
        quad(SG, (-w / 2, 0, 0), (w / 2, 0, 0), (w / 2, h, 0), (-w / 2, h, 0), (0, 0, -1), [(u0, v0), (u1, v0), (u1, v1), (u0, v1)]); quad(SG, (-w / 2, h, 0), (w / 2, h, 0), (w / 2, h, d), (-w / 2, h, d), (0, 1, 0), s); [quad(SG, (q * w / 2, 0, 0), (q * w / 2, 0, d), (q * w / 2, h, d), (q * w / 2, h, 0), (q, 0, 0), s) for q in (-1, 1)]
    return h
def tin(n, x, y, z, r=.037, h=.11, neck=None, lid='steel'):
    u0, v0, u1, v1, _ = AT[n]; k = 10; an = [math.pi * 2 * i / k - math.pi / 2 for i in range(k + 1)]; V = [(x + r * math.cos(a), y + b, z + r * math.sin(a)) for b in (0, h) for a in an]; N = [(math.cos(a), 0, math.sin(a)) for _ in (0, 1) for a in an]
    St.geo.add(SG, V, N, [(u0 + (u1 - u0) * i / k, v) for v in (v0, v1) for i in range(k + 1)], [q for i in range(k) for q in ([i, i + 1, k + 2 + i], [i, k + 2 + i, k + 1 + i])])
    lathe(neck or lid, [(r, h), (r * .92, h + .004), (0, h + .003)] if not neck else [(r, h), (r * .9, h + .03), (r * .36, h + .09), (r * .36, h + .13), (0, h + .13)], x, y, z, 8, sharp=30)
def books(x0, x1, y, z, seed, hmax=.27, d=.15):
    """standing side by side; French backs are read from the bottom to the top"""
    q = random.Random(seed); x = x0
    while x < x1 - .05:
        t, h = q.uniform(.016, .044), q.uniform(.68, .97) * hmax; n = 'sp%d' % q.randrange(24); u0, v0, u1, v1, _ = AT[n]; s = corner_uv(n); zf = z + q.uniform(0, .022)
        quad(SG, (x, y, zf), (x + t, y, zf), (x + t, y + h, zf), (x, y + h, zf), (0, 0, -1), [(u0, v1), (u0, v0), (u1, v0), (u1, v1)]); quad('paper', (x, y + h - .004, zf + .004), (x + t, y + h - .004, zf + .004), (x + t, y + h - .004, zf + d), (x, y + h - .004, zf + d), (0, 1, 0)); [quad(SG, (a, y, zf), (a, y, zf + d), (a, y + h, zf + d), (a, y + h, zf), (g, 0, 0), s) for a, g in ((x, -1), (x + t, 1))]; x += t + (.05 if q.random() < .03 else .0012)
def pile(x, y, z, n, seed, ry=0):
    """books lying on each other"""
    q = random.Random(seed)
    for i in range(n):
        t, w, d = q.uniform(.016, .042), q.uniform(.18, .23), q.uniform(.12, .15); m = 'sp%d' % q.randrange(24); u0, v0, u1, v1, _ = AT[m]; s = corner_uv(m)
        with at(x + q.uniform(-.012, .012), y, z + q.uniform(-.012, .012), ry + q.uniform(-14, 14)): quad(SG, (-w / 2, 0, -d / 2), (w / 2, 0, -d / 2), (w / 2, t, -d / 2), (-w / 2, t, -d / 2), (0, 0, -1), [(u0, v0), (u1, v0), (u1, v1), (u0, v1)]); quad(SG, (-w / 2, t, -d / 2), (w / 2, t, -d / 2), (w / 2, t, d / 2), (-w / 2, t, d / 2), (0, 1, 0), s); quad(SG, (-w / 2, 0, d / 2), (w / 2, 0, d / 2), (w / 2, t, d / 2), (-w / 2, t, d / 2), (0, 0, 1), s); [quad('paper', (e * w / 2, 0, -d / 2), (e * w / 2, 0, d / 2), (e * w / 2, t, d / 2), (e * w / 2, t, -d / 2), (e, 0, 0)) for e in (-1, 1)]
        y += t
    return y
def sheet_of(mat, G):
    """a cloth out of rows of points, with normals of its own that look to -z"""
    V = np.array(G, float); du, dv = np.gradient(V, axis=1), np.gradient(V, axis=0); N = np.cross(du, dv); N /= np.maximum(np.linalg.norm(N, axis=2, keepdims=True), 1e-6); N = np.where(N[..., 2:3] > 0, -N, N); a, b = V.shape[:2]
    St.geo.add(mat, V.reshape(-1, 3), N.reshape(-1, 3), V[..., :2].reshape(-1, 2), [f for j in range(a - 1) for i in range(b - 1) for f in ([j * b + i, j * b + i + 1, (j + 1) * b + i + 1], [j * b + i, (j + 1) * b + i + 1, (j + 1) * b + i])])
def cloth(mat, x, y0, y1, w, z, seed=1, n=9):
    """something hung over a line: two sides, a little wavy"""
    ph = random.Random(seed).uniform(0, 6)
    for s in (-1, 1): sheet_of(mat, [[(x - w / 2 + w * i / n, y1 - (y1 - y0) * (1 if s < 0 else .82) * j / 3, z + s * (.012 + .018 * j / 3 + .010 * math.sin(ph + i * 1.3) * j / 3)) for i in range(n + 1)] for j in range(4)])
with part('wsofa'):
    for x in (-1.02, 1.02): rbox('w_sofa', x, .10, 0, .20, .50, .88, .06, 3)
    rbox('w_sofa', 0, .10, .34, 1.88, .74, .22, .07, 3); [rbox(m_, x, .22, -.10, .62, h_, .74, .06, 3, .03) for x, m_, h_ in ((-.63, 'w_worn', .185), (0, 'w_sofa', .22), (.63, 'w_sofa', .225))]; [rbox(m_, x, .42, .20 + d_, .60, .40, .17, .07, 3, .04) for x, m_, d_ in ((-.63, 'w_worn', .03), (0, 'w_sofa', 0), (.63, 'w_sofa', -.01))]; [box('wood_dark', x, 0, z, .05, .11, .05, .002) for x in (-1.0, 1.0) for z in (-.38, .36)]
    rbox('w_drape', -.80, .44, .02, .40, .38, .15, .07, 3, .06); rbox('w_quilt', .70, .45, .06, .42, .36, .14, .07, 3, .05)
    way = [(.475, .50), (.468, .78), (.42, .875), (.32, .885), (.225, .84), (.095, .70), (.075, .50), (.02, .475), (-.22, .478), (-.46, .462), (-.505, .40), (-.512, .24)]; sheet_of('w_blanket', [[(.42 + .56 * u + .035 * math.sin(k * .7 + 1) - .02 * u * k / 6, y + .004 * math.sin(u * 17 + k) + .012 * (z < -.4) * math.sin(u * 9), z - .010 * math.sin(u * 23 + k * .5) * (z < -.4)) for u in np.linspace(0, 1, 15)] for k, (z, y) in enumerate(way)])
with part('flamp_x'): lathe('brass', [(.15, 0), (.15, .02), (.02, .035)], 0, 0, 0, 20); cyl('brass', 0, .03, 0, .011, 1.32, 10); lathe(L('x', 2500), [(.21, 1.24), (.15, 1.54)], 0, 0, 0, 22); lathe('w_shade', [(.148, 1.541), (.0, 1.541)], 0, 0, 0, 22)
with part('tlamp_x'): lathe('p_teal', [(.05, 0), (.09, .05), (.10, .12), (.05, .20), (.02, .24)], 0, 0, 0, 18); lathe(L('x', 2500), [(.15, .23), (.09, .42)], 0, 0, 0, 20); lathe('w_shade', [(.09, .421), (0, .421)], 0, 0, 0, 20)
with part('blamp_x'): box('w_wood', 0, -.05, -.012, .09, .10, .024, .004); tube('brass', [(0, 0, -.02), (0, .02, -.10), (0, -.02, -.15)], .007, 8, .03); lathe(L('x', 2400), [(.085, -.15), (.05, -.03)], 0, 0, -.15, 18); lathe('w_shade', [(.05, -.029), (0, -.029)], 0, 0, -.15, 18)
with part('paper_x'): lathe(L('x', 2700), [(.21 * math.sin(t), -.62 - .20 * math.cos(t)) for t in np.linspace(.12, math.pi - .12, 11)], 0, 0, 0, 22, sharp=60); tube('p_white', [(0, 0, 0), (0, -.45, 0)], .004, 6)
with part('enamel_x'): tube('blk_paint', [(0, 0, 0), (0, -.66, 0)], .004, 6); lathe('w_enamel', [(.025, -.62), (.05, -.66), (.17, -.76), (.175, -.775)], 0, 0, 0, 24); lathe(L('x', 2600), [(0, -.80), (.028, -.79), (.034, -.76), (.02, -.72)], 0, 0, 0, 12)
with part('aguitar'):      # hangs by its head, its face looks to -z, y = 0 is the peg
    half = [(.055, 0), (.10, -.02), (.145, -.08), (.15, -.14), (.115, -.21), (.12, -.26), (.175, -.33), (.20, -.41), (.185, -.48), (.12, -.53), (0, -.545)]; P_ = [(x, y - .62) for x, y in half + [(-x, y) for x, y in half[-2::-1]]]; n_ = len(P_)
    for zz_, sg in ((-.10, -1), (-.012, 1)): St.geo.add('w_wood' if sg < 0 else 'rosewood', [(0, -.90, zz_)] + [(x, y, zz_) for x, y in P_], [(0, 0, sg)] * (n_ + 1), [(0, -.90)] + P_, [[0, i + 1, (i + 1) % n_ + 1] for i in range(n_)])
    for i in range(n_): (a, b), (c, d) = P_[i], P_[(i + 1) % n_]; nn = np.array([-(d - b), c - a, 0]); nn = nn / (np.linalg.norm(nn) or 1); nn = nn if nn[0] * (a + c) + nn[1] * (b + d + 1.8) > 0 else -nn; quad('rosewood', (a, b, -.10), (c, d, -.10), (c, d, -.012), (a, b, -.012), tuple(nn))
    an = np.linspace(0, 6.283, 21); St.geo.add('blk_paint', [(0, -.83, -.1008)] + [(.047 * math.cos(a), -.83 + .047 * math.sin(a), -.1008) for a in an], [(0, 0, -1)] * 22, [(0, 0)] + [(.047 * math.cos(a), .047 * math.sin(a)) for a in an], [[0, i + 1, i + 2] for i in range(20)]); box('rosewood', 0, -.80, -.112, .052, .66, .022, .004); box('wood_dark', 0, -.15, -.10, .07, .17, .018, .004); box('rosewood', 0, -1.05, -.106, .15, .022, .014, .003); [box('steel', -.018 + .0072 * i, -1.04, -.1255, .0009, .92, .0009, 0) for i in range(6)]; [cyl('chrome', s * .045, -.03 - .045 * i, -.10, .006, .02, 8, .001) for s in (-1, 1) for i in range(3)]
with part('gcase'):        # standing on its wide end, with everything stuck on it that sticks
    half = [(.08, 1.12), (.085, .62), (.13, .56), (.155, .47), (.135, .38), (.16, .30), (.205, .20), (.20, .08), (.13, .01), (0, 0)]; Q_ = half + [(-x, y) for x, y in half[-2::-1]]; m_ = len(Q_)
    for zz_, sg in ((-.14, -1), (0, 1)): St.geo.add('leather_blk', [(0, .3, zz_)] + [(x, y, zz_) for x, y in Q_], [(0, 0, sg)] * (m_ + 1), [(0, .3)] + Q_, [[0, i + 1, (i + 1) % m_ + 1] for i in range(m_)])
    for i in range(m_): (a, b), (c, d) = Q_[i], Q_[(i + 1) % m_]; nn = np.array([-(d - b), c - a, 0]); nn = nn / (np.linalg.norm(nn) or 1); nn = nn if nn[0] * (a + c) + nn[1] * (b + d - .7) > 0 else -nn; quad('leather_blk', (a, b, -.14), (c, d, -.14), (c, d, 0), (a, b, 0), tuple(nn)); tube('w_latch', [(a, b, -.07), (c, d, -.07)], .004, 5, 0)
    [box('w_latch', x, y, -.085, .035, .05, .03, .003) for x, y in ((.20, .16), (-.20, .16), (.10, .68), (-.10, .68))]; [card('stickers', k, (x, y, -.1405), (0, 0, -1), w, r) for k, x, y, w, r in (('s81', -.05, .22, .10, 8),) if k in ATLAS['stickers']]; card(SG, 'pc2', (.03, .40, -.1405), (0, 0, -1), .12, -11); card(SG, 'lp1', (-.02, .10, -.1405), (0, 0, -1), .09, 6)
with part('tourbag'):      # a duffel that has been in the hold for five weeks
    rbox('fabric_blk', 0, .03, 0, .66, .33, .31, .11, 5, .03); [box('p_orange', x, .355, 0, .035, .008, .30, .002) for x in (-.17, .17)]; [tube('blk_paint', [(.17, .20, s * .165), (.17, .34, s * .12), (.10, .47, s * .035), (-.10, .47, s * .035), (-.17, .34, s * .12), (-.17, .20, s * .165)], .013, 8, .06) for s in (-1, 1)]; box('blk_metal', 0, .363, 0, .52, .005, .012, .001); [cyl('rubber', x, 0, .13, .035, .02, 14, .003, 'x') for x in (-.27, .25)]; tube('p_orange', [(.17, .36, -.10), (.19, .30, -.172), (.20, .24, -.180)], .005, 6, .02)
with part('moka'): lathe('alu', [(.045, 0), (.048, .02), (.034, .075), (.032, .085), (.036, .09), (.052, .16), (.048, .165), (.02, .18), (0, .185)], 0, 0, 0, 8, sharp=10); tube('plast_blk', [(.045, .15, 0), (.095, .15, 0), (.085, .08, 0)], .009, 8, .015); cyl('plast_blk', 0, .185, 0, .009, .016, 8)
with part('pram'):
    for sx in (-1, 1):
        for sz in (-1, 1): lathe('rubber', [(.13, -.012), (.15, -.012), (.15, .012), (.13, .012), (.13, -.012)], sx * .24, .15, sz * .30, 20, 'x'); [tube('chrome', [(sx * .24, .15 + .13 * math.cos(a), sz * .30 + .13 * math.sin(a)), (sx * .24, .15 - .13 * math.cos(a), sz * .30 - .13 * math.sin(a))], .003, 4, 0) for a in (0, 1.05, 2.1)]
        tube('chrome', [(sx * .22, .15, -.30), (sx * .22, .42, .12), (sx * .22, .98, .52)], .011, 8, .05); tube('chrome', [(sx * .22, .15, .30), (sx * .22, .42, -.10), (sx * .22, .55, -.2)], .011, 8, .05)
    tube('rubber', [(-.22, .98, .52), (.22, .98, .52)], .016, 8); rbox('p_blue', 0, .44, -.02, .40, .28, .74, .10, 4); rbox('w_linen', 0, .66, .08, .36, .08, .50, .035, 3)
    an = np.linspace(0, math.pi, 11); G = [[(.21 * math.cos(a), .68 + .30 * math.sin(a) * (1 - .35 * b * b), -.36 + .36 * b) for a in an] for b in np.linspace(0, 1, 5)]; St.geo.add('p_blue', [p for r_ in G for p in r_], [(math.cos(a), math.sin(a), 0) for _ in range(5) for a in an], [(p[0], p[2]) for r_ in G for p in r_], [f for j in range(4) for i in range(10) for f in ([j * 11 + i, j * 11 + i + 1, (j + 1) * 11 + i + 1], [j * 11 + i, (j + 1) * 11 + i + 1, (j + 1) * 11 + i])]); box('p_blue', 0, .66, -.355, .40, .26, .012, .004)
with part('fireplace'):    # it has not worked since 1962; at the wall at +z
    [box('marble', s * .58, 0, -.12, .18, .98, .24, .006) for s in (-1, 1)]; [box('marble', s * .58, .84, -.135, .20, .10, .27, .006) for s in (-1, 1)]; box('marble', 0, .80, -.12, .98, .18, .22, .006); box('marble', 0, .98, -.16, 1.46, .035, .34, .008); box('marble', 0, 0, -.32, 1.40, .02, .42, .004); box('blk_brick', 0, .02, -.012, .98, .78, .02, 0); [box('blk_paint', s * .47, .02, -.12, .04, .78, .20, .002) for s in (-1, 1)]; box('brass', 0, 1.06, -.02, .98, 1.22, .035, .008); card(SG, 'mr_fire', (0, 1.67, -.040), (0, 0, -1), .88)
with part('dryrack'):
    [tube('p_white', [(sx * .46, 0, -.30 * s), (sx * .46, .90, .22 * s)], .009, 7, 0) for sx in (-1, 1) for s in (-1, 1)]; [tube('p_white', [(-.46, .90, z), (.46, .90, z)], .005, 6, 0) for z in np.linspace(-.24, .24, 7)]; [tube('p_white', [(sx * .46, .90, -.26), (sx * .46, .90, .26)], .008, 6, 0) for sx in (-1, 1)]
    [cloth(m_, x, .90 - h_, .905, w_, z, i) for i, (m_, x, h_, w_, z) in enumerate((('w_quilt', -.18, .52, .48, -.24), ('w_linen', .22, .60, .40, -.08), ('cloth_grey', -.24, .44, .34, .08), ('w_drape', .12, .34, .26, .08), ('towel_b', .33, .20, .10, .16), ('towel_b', .20, .20, .10, .16), ('w_blanket', -.16, .58, .52, .24)))]
with part('tub'):
    rbox('porcelain', 0, 0, 0, 1.5, .12, .70, .02, 2); [rbox('porcelain', 0, 0, s * .32, 1.5, .56, .07, .025, 3) for s in (-1, 1)]; [rbox('porcelain', s * .715, 0, 0, .07, .56, .70, .025, 3) for s in (-1, 1)]; box('tile_white', 0, 0, -.352, 1.5, .52, .012, .002); cyl('chrome', .58, .12, 0, .022, .004, 14, .001)
with part('homefridge'): rbox('w_enamel', 0, .05, .02, .58, 1.47, .56, .035, 3); rbox('w_enamel', 0, .07, -.29, .575, .93, .065, .028, 3); rbox('w_enamel', 0, 1.012, -.29, .575, .49, .065, .028, 3); box('blk_paint', 0, 0, 0, .54, .06, .50, .002); [tube('chrome', [(-.235, a, -.322), (-.235, a, -.352), (-.235, b, -.352), (-.235, b, -.322)], .008, 8, .015) for a, b in ((.72, .94), (1.06, 1.26))]
with part('letterbox'): box('w_wood', 0, 0, -.09, .26, .27, .18, .004); box('w_dado', 0, .012, -.184, .235, .246, .010, .003); box('blk_paint', 0, .20, -.1895, .17, .018, .002, 0); cyl('brass', .085, .06, -.192, .009, .006, 10, .001, 'z')

# ================================================================ the staircase
def flight(name, x, z0, y0, sg, open_):
    """17 steps from (x, y0, z0) along z in the direction sg; the banister stands on the side open_ (+1: +x)"""
    with obj(name, room='stairs', col='mesh', layer='Ground'):
        W = 1.15
        for i in range(NS):
            a, b, c, d = z0 + sg * i * RUN, z0 + sg * (i + 1) * RUN, y0 + i * RISE, y0 + (i + 1) * RISE; quad('planks', (x - W / 2, c, a), (x + W / 2, c, a), (x + W / 2, d, a), (x - W / 2, d, a), (0, 0, -sg)); quad('planks', (x - W / 2, d, a), (x + W / 2, d, a), (x + W / 2, d, b), (x - W / 2, d, b), (0, 1, 0)); box('wood_dark', x, d - .012, a + sg * .012, W - .01, .016, .045, .003)
            m = 'w_runner2' if i % 5 == 3 or i in (0, 1, 8) else 'w_runner'; quad(m, (x - .33, c, a - sg * .006), (x + .33, c, a - sg * .006), (x + .33, d + .005, a - sg * .006), (x - .33, d + .005, a - sg * .006), (0, 0, -sg)); quad(m, (x - .33, d + .006, a - sg * .012), (x + .33, d + .006, a - sg * .012), (x + .33, d + .006, b), (x - .33, d + .006, b), (0, 1, 0)); tube('brass', [(x - .36, c + .012, a - sg * .012), (x + .36, c + .012, a - sg * .012)], .005, 6, 0)
        z1, y1 = z0 + sg * NS * RUN, y0 + NS * RISE; xo = x + open_ * W / 2; [beam('wood_dark', (x + s * W / 2, y0 + .02, z0 + sg * .02), (x + s * W / 2, y1 - .02, z1), .045, .40, .004) for s in (-1, 1)]; k = np.array([0, -RUN, sg * RISE]); k = k / np.linalg.norm(k); quad('w_stair', (x - W / 2, y0 - .17, z0), (x + W / 2, y0 - .17, z0), (x + W / 2, y1 - .17, z1), (x - W / 2, y1 - .17, z1), tuple(k))
        tube('wood_dark', [(xo, y0 + .10, z0 - sg * .08), (xo, y0 + 1.02, z0 - sg * .08), (xo, y0 + 1.06, z0 + sg * .02), (xo, y1 + .92, z1), (xo, y1 + .92, z1 + sg * .10)], .026, 10, .05); [tube('blk_metal', [(xo, y0 + (i + .5) * RISE + .06, z0 + sg * (i + .5) * RUN), (xo, y0 + (i + .5) * RISE + .98, z0 + sg * (i + .5) * RUN)], .0075, 6, 0) for i in range(NS)]; lathe('brass', [(.0, 0), (.035, .02), (.04, .05), (.02, .085), (0, .09)], xo, y0 + 1.03, z0 - sg * .08, 14); cyl('wood_dark', xo, y0, z0 - sg * .08, .035, 1.04, 12)
flight('stair1', 6.32, ZT, 0, -1, -1); flight('stair2', 4.68, 4.9, F1, 1, 1)
with obj('upper', room='stairs', col='mesh', layer='Ground'): box('planks', 5.5, Y2 - .25, (ZT + 12.7) / 2, 2.8, .25, 12.7 - ZT, .004)
with obj('upper_rail', room='stairs', col='box'): tube('wood_dark', [(5.26, Y2 + .92, ZT + .04), (6.9, Y2 + .92, ZT + .04)], .026, 10); [tube('blk_metal', [(x, Y2, ZT + .04), (x, Y2 + .9, ZT + .04)], .0075, 6, 0) for x in np.arange(5.34, 6.88, .13)]
with obj('gap_rail', room='landing', col='box'): box('wood_dark', 5.5, F1, 4.90, .44, .95, .04, .004)
with obj('neighbours', room='stairs', col='none'):
    for x, z, s in ((6.88, 11.4, 1), (4.12, 11.4, -1)): box('w_dado', x, Y2, z, .04, 2.08, .90, .006); [box('white_paint', x - s * .005, Y2, z + e * .49, .06, 2.14, .09, .004) for e in (-1, 1)]; box('white_paint', x - s * .005, Y2 + 2.08, z, .06, .09, 1.07, .004); cyl('brass', x - s * .03, Y2 + 1.0, z - .36, .025, .03, 14, .004, 'x')
    box('w_dado', 5.0, 0, 12.68, .92, 2.1, .04, .006); [box('w_stair', 5.0 + e * .50, 0, 12.68, .09, 2.16, .06, .004) for e in (-1, 1)]; box('white_paint', 6.88, F1, 4.28, .06, 2.2, 1.06, .004); box('w_dado', 6.86, F1, 4.28, .05, 2.08, .90, .006); cyl('brass', 6.82, F1 + 1.0, 3.94, .025, .03, 14, .004, 'x')
St.room = 'stairs'; put('pram', 6.35, 0, 6.05, 168, col='box'); put('potted_plant_04', 5.75, 0, 12.45, 0, 1.3, col='none')
with on('entry', 'W', 2.6):
    with obj('letterboxes', col='box'): [St_put('letterbox', -.405 + (i % 4) * .27, 1.02 + .28 * (i // 4), 0) for i in range(8)]; box('w_wood', 0, 1.585, -.10, 1.12, .03, .22, .004)
    with obj('names', col='none', shadow=False): [sign('lb%d' % i, -.405 + (i % 4) * .27, 1.02 + .28 * (i // 4) + .135, -.1905, (0, 0, -1), .095) for i in range(8)]; [sign('nopub', -.405 + (i % 4) * .27, 1.02 + .28 * (i // 4) + .055, -.1905, (0, 0, -1), .07) for i in (1, 4, 6)]; [box('paper', -.405 + (i % 4) * .27, 1.02 + .28 * (i // 4) + .205, -.205, .15, .008, .05, 0, ry=6) for i in (4, 2)]
with on('entry', 'E', 2.4):
    with obj('entry_mirror', col='none'): box('brass', 0, .95, -.012, .94, 1.36, .024, .005); card(SG, 'mr_entry', (0, 1.63, -.026), (0, 0, -1), .84)
    sign('syndic', -1.0, 1.60, 0, (0, 0, -1), .21, 1.2); sign('door', -1.28, 1.56, 0, (0, 0, -1), .21, -2)
with on('stairs', 'E', 6.0): sign('velo', 0, 1.35, 0, (0, 0, -1), .14, 3)
for x, y, z, rm in ((5.5, 3.27, 2.4, 'entry'), (5.5, F1 + FH, 4.2, 'landing'), (6.3, Y2 - .25, 11.4, 'stairs'), (5.6, Y2 + 2.6, 8.4, 'stairs')): lamp('globe', x, y, z, 'h_stairs', 620, 2600, 7, drop=.8, room=rm, s=.8)
for x, y, z, a in ((4.106, 1.2, 1.2, -90), (4.106, 1.2, 9.9, -90), (4.106, F1 + 1.2, 3.75, -90)): put('switch', x, y, z, a, col='none', kind='switch', args=dict(circuit='h_stairs'), room='stairs')
print('stairs'); redraw()

# ================================================================ the hall: what one trips over
wire = lambda c, x, y, z, a, rm: put('switch', x, y, z, a, col='none', kind='switch', args=dict(circuit=c), room=rm)
St.room = 'home_hall'; ha = R_('home_hall')
with on(ha, 'N', 3.24):
    hooks(0, 5, 1.70, .16, (), 'w_wood')
    with obj('coats', col='none'):
        for i, (m_, w_, h_) in enumerate((('w_coat1', .38, .78), ('w_coat2', .42, .86), ('w_coat3', .34, .62))):
            x = -.26 + i * .26; z0_ = -.07 - .03 * (i % 2); half = lambda v: w_ * (.16 + .84 * min(1, v / .13) ** .6) * .5 * (1 + .22 * v); sheet_of(m_, [[(x + (u * 2 - 1) * half(v), 1.68 - h_ * v - .03 * abs(u * 2 - 1) * (v < .2), z0_ - .085 * math.cos((u - .5) * math.pi) * (.45 + .55 * v) - .010 * math.sin(u * 19 + i) * v) for u in np.linspace(0, 1, 17)] for v in (0, .03, .07, .12, .2, .4, .6, .8, 1)])
            for s_ in (-1, 1): X_ = x + s_ * w_ * .47; tube(m_, [(X_, 1.68 - h_ * .15, z0_ - .03), (X_ + s_ * .025, 1.68 - h_ * .45, z0_ - .045), (X_ + s_ * .01, 1.68 - h_ * .84, z0_ - .06)], .042, 9, .12)
            tube(m_, [(x - .055, 1.665, z0_ - .05), (x, 1.70, z0_ + .005), (x + .055, 1.665, z0_ - .05)], .018, 7, .04)
        tube('w_blanket', [(-.42, 1.68, -.08), (-.44, 1.25, -.10), (-.41, .98, -.09)], .032, 8, .1)
put('tourbag', 1.46, F1, 4.77, -11, col='box')
with at(1.46, F1, 4.77, -11):
    with obj('laminate', col='none'): card(SG, 'lam', (.20, .165, -.184), (0, .12, -1), .086, 7)
put('gcase', 3.66, F1, 5.05, 4, col='box')
with on(ha, 'S', 2.5):
    with obj('hallmirror', col='none'):
        box('w_wood', 0, 1.18, -.014, .52, .72, .026, .005); card(SG, 'mr_hall', (0, 1.54, -.029), (0, 0, -1), .44); box('w_wood', 0, .92, -.10, .56, .028, .20, .005); [box('w_wood', s * .22, .80, -.06, .02, .12, .10, .002) for s in (-1, 1)]; lathe('p_teal', [(.03, 0), (.075, .02), (.095, .05), (.088, .05), (.06, .02), (0, .014)], -.10, .948, -.10, 20); [tube('brass', [(-.10 + dx, .985, -.10 + dz), (-.10 + dx * .2, .975, -.09)], .003, 5, 0) for dx, dz in ((.04, .02), (-.03, .03), (.01, -.04))]; lathe('p_red', [(0, -.004), (.012, -.004), (.012, .004), (0, .004)], -.04, .99, -.08, 10)
        [sign('pc%d' % k, .20, 1.62 - k * .11, -.030, (0, 0, -1), .10, 6 - 9 * k) for k in (1, 3)]; [box('paper', .13, .949 + i * .004, -.10, .21, .003, .11, 0, ry=8 * i) for i in range(5)]
with obj('shoes', room='home_hall', col='none'): [rbox(m_, x, F1, z, .10, .085, .27, .035, 3, ry=a) for m_, x, z, a in (('leather_brown', 3.00, 4.95, 4), ('leather_brown', 3.12, 4.94, -5), ('p_white', 3.27, 4.93, 9), ('p_white', 3.40, 4.90, 18))]
lamp('globe', 2.3, F1 + FH, 4.45, 'h_hall', 700, 2600, 5, drop=.6, room='home_hall', s=.6); wire('h_hall', 2.0, F1 + 1.15, 3.906, 180, 'home_hall')
spot('home_hall', 3.42, F1, 4.32, -90); spot('home_hall', 2.52, F1, 4.42, 180, 'stand'); spot('home_hall', 1.36, F1, 4.36, 90, 'stand')

# ================================================================ the kitchen: the cups have an order
St.room = 'home_kitchen'; ki = R_('home_kitchen')
with on(ki, 'E', 2.6):       # local x = -z
    with obj('units', col='box'):
        for x0, x1 in ((-1.08, -.58), (-.04, 1.12)): box('cream_paint', (x0 + x1) / 2, .09, -.30, x1 - x0, .67, .56, .004); box('blk_paint', (x0 + x1) / 2, 0, -.28, x1 - x0, .09, .50, .001); n_ = max(1, round((x1 - x0) / .5)); [(box('white_paint', x0 + (x1 - x0) * (i + .5) / n_, .12, -.588, (x1 - x0) / n_ - .012, .71, .018, .004), cyl('brass', x0 + (x1 - x0) * (i + .5) / n_ + (.17 if i % 2 else -.17), .74, -.60, .012, .02, 10, .002, 'z')) for i in range(n_)]
    with obj('worktop', col='box'): [box('wood_counter', (a + b) / 2, .86, -.31, b - a, .04, .62, .005) for a, b in ((-1.10, -.56), (-.05, .24), (.80, 1.14))]; box('wood_counter', .52, .86, -.565, .57, .04, .11, .004); box('wood_counter', .52, .86, -.045, .57, .04, .09, .004)
    with obj('backsplash', col='none'): box('tile_metro', .02, .90, -.006, 2.30, .56, .010, 0)
    with obj('ksink', col='none'): [box('steel', .52 + a, .76, -.30 + b, c, .145, d, .002) for a, b, c, d in ((-.27, 0, .02, .44), (.27, 0, .02, .44), (0, -.21, .56, .02), (0, .21, .56, .02))]; box('steel', .52, .763, -.30, .55, .006, .43, .001); cyl('chrome', .52, .769, -.30, .03, .003, 14, .001)
    put('tap', .52, .90, -.07, 0, col='none', kind='tap', args=dict(sound='tap', seconds=8, what='tap')); put('electric_stove', -.31, 0, -.33, 0, col='box'); put('moka', -.42, .868, -.40, 200, col='none'); put('pot_enamel_01', -.18, .868, -.22, 40, col='none'); put('cutlery', .93, .90, -.14, 0, .7, col='none')
    with obj('shelf', col='none'):
        for y in (1.50, 1.80): box('w_wood', .16, y, -.12, 1.96, .026, .24, .004)
        [box('blk_metal', x, 1.40, -.10, .02, .42, .02, .001) for x in (-.7, .16, 1.02)]
        for i, c in enumerate(('p_white', 'p_yellow', 'p_teal', 'p_red', 'p_blue', 'p_green', 'p_orange', 'p_white')): x = -.72 + i * .125; lathe(c, [(.030, 0), (.038, .008), (.040, .085), (.036, .085), (.033, .012), (0, .012)], x, 1.526, -.13, 16); tube(c, [(x + .036, 1.590, -.13), (x + .066, 1.585, -.13), (x + .064, 1.548, -.13), (x + .036, 1.545, -.13)], .006, 6, .012)       # by colour, handles to the right, the chipped one last
        [lathe('w_enamel', [(.02, 0), (.055 + .02 * k, .016), (.05 + .02 * k, .018), (0, .005)], .42 + k * .20, 1.526 + j * .012, -.12, 18) for k in range(3) for j in range(5 - k)]
        for n, x, w in (('pk6', -.70, .09), ('pk7', -.58, .09), ('pk8', -.42, .13), ('pk4', -.27, .11), ('pk5', -.14, .11), ('pk2', .02, .12), ('pk13', .16, .10)): pack(n, x, 1.826, -.20, w, .07)
        [lathe('btl_clear', [(.045, 0), (.045, .13), (.036, .15), (.036, .16)], .36 + i * .115, 1.826, -.13, 12) for i in range(4)]; [cyl(m_, .36 + i * .115, 1.83, -.13, .040, h_, 12) for i, (m_, h_) in enumerate((('w_potato', .10), ('food_rice', .08), ('food_red', .11), ('w_onion', .05)))]
    put('vintage_electric_kettle', -.84, .90, -.30, 150, .8, col='none'); put('wooden_cutting_board', .06, .90, -.33, 90, .8, col='none'); put('lemon', .06, .92, -.30, 0, col='none'); put('food_kiwi_01', .12, .92, -.40, 0, col='none'); put('soap', .90, .90, -.10, 0, .7, col='none'); put('mug', .96, .90, -.40, 60, col='none')
    lamp('enamel', .5, FH, -.50, 'h_kit', 330, 2700, 3.5, drop=.85, room='home_kitchen'); spot('home_kitchen', -.31, 0, -.98, 0, 'work', 'cook'); spot('home_kitchen', .52, 0, -.98, 0, 'stand', '')
with on(ki, 'W', 2.0):       # local x = z
    put('homefridge', 0, 0, -.33, 0, col='box'); zf = -.33 - .325
    with obj('fridgedoor', col='none', shadow=False):
        sign('week', -.10, 1.10, zf, (0, 0, -1), .24, -.8); sign('n_soupe', .16, 1.20, zf, (0, 0, -1), .076, 4); sign('n_plante', .17, 1.105, zf - .001, (0, 0, -1), .076, -5); sign('photo', .16, .97, zf, (0, 0, -1), .088, 3); sign('n_list', -.14, .76, zf, (0, 0, -1), .10, 2); sign('n_cle', .02, .80, zf, (0, 0, -1), .076, -3); sign('photo1', .15, .80, zf, (0, 0, -1), .08, -6); sign('pc0', -.10, .58, zf, (0, 0, -1), .13, 5)
        [cyl(m_, x, y, zf - .008, .011, .008, 10, .002, 'z') for m_, x, y in (('p_red', -.10, 1.25), ('p_yellow', .16, 1.236), ('p_green', .17, 1.142), ('p_blue', .16, 1.02), ('p_red', -.14, .84), ('p_orange', .02, .838), ('p_white', .15, .845), ('p_teal', -.10, .622))]
    put('calathea_orbifolia_01_0', .02, 1.52, -.30, 30, 1.0, col='none'); sign('cal', .62, 1.62, 0, (0, 0, -1), .24, .6)
put('table2', 2.05, F1, 1.02, 0, col='box'); [(put('chair_cafe2' if s < 0 else 'chair_cafe', 2.05 + s * .61, F1, 1.02, 90 * s + (4 if s > 0 else -8), col='box'), spot('home_kitchen', 2.05 + s * .59, F1, 1.02, -90 * s, 'sit')) for s in (-1, 1)]
things((('mug', 1.86, .92, 30, .76), ('mug', 2.24, 1.10, 200, .76), ('croissant', 2.02, 1.18, 40, .775), ('plate', 2.02, 1.18, 0, .757), ('potted_plant_04', 2.10, .80, 0, .76), ('office_notepads_5', 1.84, 1.22, 14, .76)), F1, room='home_kitchen')
lamp('enamel', 2.05, F1 + FH, 1.02, 'h_kit', 420, 2600, 5, drop=.9, room='home_kitchen'); put('wicker_basket_01', 1.15, F1, .55, 20, col='none'); wire('h_kit', 2.12, F1 + 1.15, 3.694, 0, 'home_kitchen')
with obj('radk', room='home_kitchen', col='box'): St_put('radiator', 1.42, F1 + .08, .38, 180, (.8, 1, 1))
[put('pachira_aquatica_01_%d' % k, x, F1 + .14, .22, a, s_, col='none', room='home_kitchen') for k, x, a, s_ in ((5, 2.30, 0, .45), (1, 2.86, 90, .5))]

# ================================================================ the living room
St.room = 'home_sofa'; li = R_('home_sofa'); hy = size('small_wooden_table_01')[1] * .8 + .012
put('wsofa', -1.45, F1, 4.58, 0, col='box'); [spot('home_sofa', -1.45 + d, F1, 4.44, 180, 'sit') for d in (-.63, 0, .63)]
with obj('rug', room='home_sofa', col='none'): box('w_rug', -1.45, F1, 3.05, 2.5, .010, 1.65, .003); [box('w_rug2', -1.45, F1 + .002, 3.05 + z, 2.42, .011, w_, .001) for z, w_ in ((-.68, .05), (-.55, .10), (-.36, .03), (0, .22), (.36, .03), (.55, .10), (.68, .05))]
put('small_wooden_table_01', -1.45, F1 + .01, 3.20, 3, (1, .8, 1), col='box'); things((('mug', -1.20, 3.12, 40, hy), ('plate', -1.72, 3.28, 0, hy), ('lemon', -1.70, 3.27, 0, hy + .02)), F1, room='home_sofa')
with obj('openbook', room='home_sofa', col='none'): pile(-1.36, F1 + hy, 3.14, 2, 5, 20)
with on(li, 'W', 1.55):      # the fireplace; local x = z
    put('fireplace', 0, 0, 0, 0, col='box')
    with obj('mantel', col='none'): [sign('pc%d' % k, x, 1.015 + .05, -.10, (0, .1, -1), .148, a) for k, x, a in ((2, -.22, 3), (0, .10, -4))]; sign('photo2', .34, 1.07, -.12, (0, .1, -1), .088, 4); pile(-.52, 1.015, -.18, 3, 8, 90); [cyl('wax', x, 1.015, -.20, .02, h_, 10) for x, h_ in ((.50, .16), (.57, .10))]; pile(-.22, .02, -.18, 7, 21); pile(.12, .02, -.20, 5, 22, 80); lathe('p_teal', [(.05, 0), (.08, .08), (.04, .18), (.05, .21)], .33, .02, -.17, 14)
with on(li, 'E', 2.35):      # books and records; local x = -z
    with obj('bookcase', col='box'): [box('w_wood', x, 0, -.15, .028, 2.25, .30, .003) for x in (-1.0, 0, 1.0)]; [box('w_wood', 0, y, -.15, 2.0, .026, .30, .003) for y in (.06, .42, .78, 1.10, 1.42, 1.74, 2.224)]; box('w_wood', 0, 0, -.006, 2.0, 2.24, .012, 0)
    with obj('books', col='none'):
        k = 0
        for y, h_ in ((.806, .27), (1.126, .27), (1.446, .27), (1.766, .32)):
            for a, b in ((-.98, -.02), (.02, .98)): k += 1; books(a + (.30 if k == 4 else 0), a + .42 if k == 5 else b - (0 if k % 3 else .22), y, -.24, k, h_)
        for y, a, b in ((.088, -.98, -.02), (.446, -.98, -.02), (.446, .02, .98)):      # records, and their thin backs
            q = random.Random(int(y * 100 + a * 10)); x = a
            while x < b - .06: t = q.uniform(.004, .007); s = corner_uv('sp%d' % q.randrange(24)); quad(SG, (x, y, -.29), (x + t, y, -.29), (x + t, y + .31, -.29), (x, y + .31, -.29), (0, 0, -1), s); quad(SG, (x, y + .31, -.29), (x + t, y + .31, -.29), (x + t, y + .31, -.02), (x, y + .31, -.02), (0, 1, 0), s); x += t + .0008
        pack('lp0', .22, .088, -.27, .31, .03); pack('lp3', .60, .088, -.26, .31, .05); sign('photo1', -.44, 1.52, -.20, (0, .1, -1), .088, -3); lathe('btl_green', [(.03, 0), (.05, .06), (.02, .15), (.025, .17)], -.32, 1.446, -.14, 12); lathe('p_white', [(.05, 0), (.09, .08), (.08, .16)], .32, 1.446, -.14, 14)
    put('shrub_04_3', .32, 1.58, -.14, 0, 1.0, col='none'); lamp('tlamp', -.72, 2.25, -.15, 'h_sofa', 200, 2500, 4, drop=-.30, room='home_sofa')
with obj('hifi', room='home_sofa', col='box'): box('w_wood', -1.42, F1, .60, 1.0, .46, .40, .006); [box('white_paint', -1.42 + s * .25, F1 + .05, .805, .47, .37, .014, .004) for s in (-1, 1)]; box('wood_dark', -1.56, F1 + .46, .60, .44, .09, .34, .006); lathe('blk_gloss', [(.15, 0), (.15, .006), (0, .006)], -1.60, F1 + .552, .60, 28); lathe('p_orange', [(.05, 0), (0, .0008)], -1.60, F1 + .5585, .60, 18); tube('alu', [(-1.40, F1 + .57, .72), (-1.42, F1 + .575, .58), (-1.50, F1 + .565, .53)], .004, 6, .02); box('fabric_blk', -1.10, F1 + .46, .60, .20, .30, .22, .006)
# ------ the desk at the right-hand window: somebody has been working here all along
with obj('desk', room='home_sofa', col='box'): box('w_wood', -.10, F1 + .72, .66, 1.10, .03, .56, .005); [box('w_wood', -.10 + sx * .50, F1, .66 + sz * .23, .045, .72, .045, .004) for sx in (-1, 1) for sz in (-1, 1)]; box('w_wood', .20, F1 + .60, .66, .40, .11, .50, .004)
with obj('deskpapers', room='home_sofa', col='none'): card(SG, 'work', (.02, F1 + .7515, .76), (0, 1, 0), .21, 186); card(SG, 'work', (-.27, F1 + .7525, .70), (0, 1, 0), .21, 171); [box('paper', .30, F1 + .75 + .004 * i, .62, .21, .003, .297, 0, ry=3 * i) for i in range(7)]; pile(.34, F1 + .78, .50, 4, 31); cyl('p_red', -.12, F1 + .754, .84, .004, .14, 7, .001, 'x')
things((('mug', -.46, .84, 60, F1 + .75), ('laptop_mail', -.18, .50, 180, F1 + .75), ('desk_lamp_arm_01', -.56, .50, 130, F1 + .75, .7)), 0, room='home_sofa'); put('chair_cafe', -.12, F1, 1.32, 8, col='box'); spot('home_sofa', -.12, F1, 1.30, 180, 'sit', 'laptop scroll')
put('dryrack', -2.72, F1, 1.02, 14, col='box', room='home_sofa')
with on(li, 'N', -1.45):     # what is not there any more leaves its colour behind
    with obj('pale', col='none', shadow=False): [box('w_pale', x, y, -.0015, w_, h_, .003, 0) for x, y, w_, h_ in ((-.95, 1.20, .50, .72), (-.32, 1.12, .60, .86))]; [cyl('steel', x, y, -.004, .003, .008, 6, 0, 'z') for x, y in ((-.95, 1.95), (-.32, 2.0))]
    put('aguitar', .86, 2.12, -.01, 0, col='none')
with obj('flex', room='home_sofa', col='none'): tube('p_white', [(.30, F1 + .01, 4.98), (.05, F1 + .01, 5.03), (-.15, F1 + .12, 5.08)], .004, 5, .05)
lamp('flamp', .36, F1, 4.74, 'h_sofa', 520, 2500, 6, drop=-1.40, room='home_sofa'); put('potted_plant_01', -3.35, F1, 4.62, 60, 1.05, col='box'); put('potted_plant_02', .42, F1, 1.02, 0, .75, col='none'); light('lampwin', 'point', -2.2, F1 + 1.5, .9, 'h_sofa', 160, 2500, 3.5, room='home_sofa'); wire('h_sofa', .774, F1 + 1.15, 3.82, 90, 'home_sofa')
with obj('slippers', room='home_sofa', col='none'): rbox('leather_brown', -.55, F1, 4.0, .11, .06, .26, .025, 2, ry=30); rbox('leather_brown', -.38, F1, 3.92, .11, .06, .26, .025, 2, ry=70)
def dress(x, rm, mat, y1=2.44, seed=1, hw=.62):
    """net curtain and two heavier ones at a window over the street"""
    with obj('net', room=rm, col='none', shadow=False): curtain('w_net', (x - hw, .40), (x + hw, .40), F1 + .03, F1 + y1 - .02, .09, .022, seed, 5)
    with obj('drape', room=rm, col='none'): [curtain(mat, (x + min(s * hw, s * (hw + .30)), .46), (x + max(s * hw, s * (hw + .30)), .46), F1 + .02, F1 + y1, .085, .04, seed + 5 + s, 6) for s in (-1, 1)]; tube('w_wood', [(x - hw - .36, F1 + y1 + .01, .44), (x + hw + .36, F1 + y1 + .01, .44)], .014, 10); [lathe('w_wood', [(0, 0), (.026, .02), (0, .05)], x + s * (hw + .36), F1 + y1 - .01, .44, 10) for s in (-1, 1)]
dress(-2.75, 'home_sofa', 'w_drape', seed=3); dress(-.1, 'home_sofa', 'w_drape', seed=8, hw=.56)
with obj('knet', room='home_kitchen', col='none', shadow=False): curtain('w_net', (1.98, .37), (3.12, .37), F1 + .75, F1 + 1.35, .07, .02, 4, 4)
with obj('knetrod', room='home_kitchen', col='none'): tube('brass', [(1.94, F1 + 1.36, .37), (3.16, F1 + 1.36, .37)], .006, 8)
print('living room'); redraw()

# ================================================================ the bedroom: one side slept in
St.room = 'home_bed'; be = R_('home_bed'); BX = -5.80
with on(be, 'N', BX):
    with obj('bed', col='box'):
        box('w_wood', 0, .06, -1.03, 1.54, .22, 1.98, .01); box('w_wood', 0, 0, -.025, 1.60, .82, .05, .008); [box('w_wood', x, 0, z, .07, .08, .07, .002) for x in (-.70, .70) for z in (-.2, -1.9)]; rbox('w_linen', 0, .26, -1.02, 1.50, .22, 1.94, .06, 3)      # one box as high as its head: nobody walks over it
        rbox('w_quilt', .37, .43, -1.30, .80, .10, 1.36, .045, 3, .03); rbox('w_quilt', -.40, .44, -1.44, .74, .13, 1.06, .06, 4, .05); rbox('w_linen', -.32, .52, -.90, .62, .09, .22, .04, 3, .03, ry=16); rbox('w_linen', -.38, .46, -.34, .62, .13, .40, .06, 4, .05, ry=-7); rbox('w_linen', .38, .46, -.31, .64, .14, .40, .06, 4, .05); rbox('w_quilt', .02, .46, -1.98, 1.52, .06, .05, .02, 2)
    with obj('bedbooks', col='none'):
        y = pile(.42, .535, -.96, 6, 41, 12); pile(.30, .53, -1.34, 3, 47, -30); pile(.62, .53, -1.22, 2, 49, 70); [box('paper', .52, y + .001 + .002 * i, -.95, .15, .002, .21, 0, ry=20 + 4 * i) for i in range(2)]
    spot('home_bed', -.36, .50, -.44, 180, 'lie'); spot('home_bed', .36, .50, -.44, 180, 'lie')
    for s, c in ((-1, 'h_bed'), (1, 'h_bed2')):
        with obj('nightshelf', col='none'): box('w_wood', s * 1.02, .52, -.12, .34, .03, .24, .004)
        walllamp('blamp', s * 1.02, 1.12, c, 150, 2400, 3.2, .22, room='home_bed'); put('switch', s * .86, .86, -.006, 0, .8, col='none', kind='switch', args=dict(circuit=c), room='home_bed')
    things((('mug', -1.08, -.12, 50, .55), ('potted_plant_04', 1.08, -.12, 0, .55)), room='home_bed')
    with obj('nightthings', col='none'): pile(-.95, .55, -.12, 1, 3, 20); box('blk_gloss', .95, .55, -.14, .075, .009, .15, .003, ry=14); sign('photo', 0, 1.42, 0, (0, 0, -1), .088, 2)
with on(be, 'W', 2.25):      # local x = z
    with obj('wardrobe', col='box'): box('w_wood', 0, 0, -.24, 2.1, 2.16, .48, .008); [box('w_wood', x, .10, -.49, .68, 2.0, .022, .006) for x in (-.70, .70)]; card(SG, 'mr_ward', (0, 1.10, -.492), (0, 0, -1), .60); [cyl('brass', x, 1.05, -.505, .014, .02, 12, .003, 'z') for x in (-.40, .40)]
    put('cardboard_box_01_0', .62, 2.16, -.26, 90, .9, col='none')
    with obj('suitcase', col='none'): rbox('leather_brown', -.35, 2.16, -.24, .80, .22, .42, .03, 3); [box('brass', -.35 + s * .22, 2.24, -.452, .05, .05, .01, .002) for s in (-1, 1)]
with obj('chairclothes', room='home_bed', col='none'): rbox('cloth_grey', -4.42, F1 + .46, .78, .40, .07, .36, .03, 3, ry=8); rbox('w_quilt', -4.42, F1 + .53, .80, .36, .05, .30, .022, 3, ry=-12); rbox('w_drape', -4.40, F1 + .60, .60, .40, .26, .05, .02, 2, ry=6)
put('chair_cafe2', -4.42, F1, .78, 186, col='box', room='home_bed'); dress(-5.4, 'home_bed', 'w_linen', seed=12); lamp('paper', -5.6, F1 + FH, 1.75, 'h_bedtop', 420, 2600, 5.5, drop=.62, room='home_bed'); wire('h_bedtop', -3.946, F1 + 1.15, 2.72, 90, 'home_bed')
with obj('bedrug', room='home_bed', col='none'): box('w_rug2', -4.75, F1, 2.45, .60, .012, 1.2, .004)

# ================================================================ the bathroom: one toothbrush in the glass
St.room = 'home_bath'; ba = R_('home_bath')
with on(ba, 'N', 3.14):
    put('tub', 0, 0, -.355, 0, col='mesh'); put('shower', .56, .10, 0, 0, col='none', kind='tap', args=dict(seconds=600, sound='shower', what='shower'))
    with obj('showercurtain', col='none'): tube('p_white', [(-.76, 1.98, -.70), (.76, 1.98, -.70)], .011, 10); curtain('w_linen', (-.72, -.70), (-.12, -.70), .30, 1.96, .10, .035, 6, 6)
    spot('home_bath', .34, .12, -.36, 180, 'stand', 'shower')
    with obj('tubthings', col='none'): [cyl(m_, x, .56, -.035, .024, h_, 10, .006) for m_, x, h_ in (('p_teal', -.62, .19), ('p_white', -.55, .16), ('p_orange', -.47, .21))]; rbox('p_yellow', -.36, .56, -.04, .09, .05, .06, .02, 2)
with on(ba, 'N', 1.95): put('washer', 0, 0, -.32, 0, col='box'); put('towels_b', 0, .855, -.30, 20, col='none')
with obj('lessive', room='home_bath', col='none'): pack('pk19', 1.74, F1 + .855, 7.02, .17, .08, 10)
with on(ba, 'W', 6.32): put('wc', 0, 0, 0, 0, col='box'); spot('home_bath', 0, 0, -.75, 0, 'stand', 'toilet')
with on(ba, 'E', 5.78):      # local x = -z
    with obj('basin', col='box'): rbox('porcelain', 0, .70, -.20, .54, .15, .40, .05, 4)
    with obj('basin_in', col='none'): cyl('blk_paint', 0, .8502, -.20, .016, .001, 12, 0); box('porcelain', 0, 0, -.12, .14, .70, .14, .03); box('w_wood', 0, 1.14, -.012, .50, .66, .022, .004); card(SG, 'mr_bath', (0, 1.47, -.025), (0, 0, -1), .44); box('w_wood', 0, 1.06, -.06, .50, .016, .12, .003); lathe('btl_clear', [(.026, 0), (.032, .09), (.029, .09), (.024, .005), (0, .005)], .16, 1.076, -.07, 14); tube('p_red', [(.16, 1.085, -.07), (.176, 1.262, -.082)], .0045, 6, 0); box('p_white', .1775, 1.255, -.084, .012, .026, .016, .002); cyl('p_white', -.16, 1.076, -.07, .02, .12, 10, .005); rbox('p_green', -.05, 1.076, -.06, .13, .03, .03, .012, 2)
    put('tap', 0, .85, -.05, 0, col='none', kind='tap', args=dict(sound='tap', seconds=6, what='tap')); spot('home_bath', 0, 0, -.72, 0, 'stand', 'wash_face'); walllamp('sconce', 0, 1.98, 'h_bath', 420, 2800, 4, .28, room='home_bath')
with on(ba, 'E', 6.5): [put('calathea_orbifolia_01_%d' % k, x, 1.545, -.03, 40 * k, .7, col='none') for k, x in ((3, .18), (4, -.18))]
with on(ba, 'S', 3.3): put('towel_hung', 0, 1.62, -.04, 0, col='none')
with obj('towelrail', room='home_bath', col='none'): tube('chrome', [(3.02, F1 + 1.62, 5.33), (3.60, F1 + 1.62, 5.33)], .010, 8)
with obj('bathshelf', room='home_bath', col='none'): box('w_wood', 1.70, F1 + 1.70, 6.32, .20, .022, .56, .003)
put('fern_02_0', 1.86, F1 + 1.72, 6.32, 20, .6, col='none', room='home_bath'); wire('h_bath', 2.90, F1 + 1.15, 5.306, 180, 'home_bath'); print('flat'); redraw()

# ================================================================ the café
St.room = 'home_cafe'; ca = R_('home_cafe')
with on(ca, 'N', -3.3): bar_set(5.6, 'wood_dark', 'zinc', 'home_cafe', 'cafe', backmat='wood_dark', panel='boards', stools=0, n=0, workers=1, seed=37, taps=1, lum=700, fridge=True); things((('espresso', 1.35, -.32, 0, .90), ('mugs', .55, -.30, 0, .90), ('CashRegister_01', -.9, -.28, 0, .90, .7)), room='home_cafe')
for i, (x, z) in enumerate(((-6.6, 1.35), (-4.3, 1.35), (-6.6, 3.55), (-4.3, 3.55), (1.6, 1.45), (1.6, 3.75))):
    put('table2', x, 0, z, 0, col='box'); [put('bistro_wood', x + s * .62, 0, z, 90 * s + fk.uniform(-10, 10), col='box') for s in (-1, 1)]; things(((('cup', 'mug', 'pint')[i % 3], x + .14, z - .12, 40 * i, .762), ('plate_used' if i % 2 else 'salad', x - .1, z + .14, 0, .762)) if i in (0, 3, 4) else (('lemon', x, z, 0, .77),), room='home_cafe')
    if i % 2 == 0 or i > 3: lamp('globe', x, 3.27, z, 'cafe', 330, 2500, 4.5, drop=.8, room='home_cafe', s=.7)
for x, z, s in ((-6.6, 1.35, -1), (-4.3, 1.35, 1), (-6.6, 3.55, 1), (1.6, 1.45, 1), (1.6, 3.75, -1)): spot('home_cafe', x + s * .60, 0, z, -90 * s, 'sit')
with on(ca, 'E', 5.7): sign('slate', 0, 1.62, 0, (0, 0, -1), .62); sign('tarif', .75, 1.62, 0, (0, 0, -1), .30, .6)
with obj('cafedoor', room='home_cafe', col='none'): box('wood_dark', 3.68, 0, 7.4, .04, 2.05, .86, .005)
with on(ca, 'W', 2.5): put('ornate_mirror_01', 0, 1.35, -.02, 0, 1.5, col='none'); [sign('lp%d' % k, x, 1.75, 0, (0, 0, -1), .31, 1) for k, x in ((1, 1.1), (2, 1.6), (4, -1.2))]
put('potted_plant_01', 3.2, 0, .75, 40, 1.0, col='box', room='home_cafe'); put('potted_plant_02', -7.3, 0, 5.0, 0, 1.0, col='box', room='home_cafe')
with obj('cafeglass', room='home_cafe', col='none', shadow=False): sign('cafe2', -4.8, 2.42, .02, (0, 0, -1), 2.0); sign('cafe2', 1.35, 2.42, .02, (0, 0, -1), 2.0)

# ================================================================ the supermarket: eleven kinds of butter
St.room = 'home_shop'; sh = R_('home_shop')
with obj('joints', room='home_shop', col='none', shadow=False): [line_on_floor('p_grey', [(x, .3), (x, 10.4)], .006, .0015) for x in np.arange(10.9, 23.7, .6)]; [line_on_floor('p_grey', [(10.3, z), (23.7, z)], .006, .0016) for z in np.arange(.9, 10.4, .6)]; PKW = (.19, .16, .13, .13, .12, .12, .10, .10, .14, .20, .20, .08, .17, .11, .20, .08, .08, .08, .08, .20, .22, .16, .30, .22)
def shelf_row(x0, x1, y, z, kinds, seed, room_=.30, tag=True):
    """packs side by side along x, their fronts at z looking to -z, each kind three to five times; a price under each"""
    q = random.Random(seed); x = x0
    while x < x1 - .1:
        n = q.choice(kinds); lab = x
        for i in range(q.randint(3, 5)):
            w, h = (.078, .11) if n[0] == 't' else (.085, .26) if n[0] == 'b' else (PKW[int(n[2:])], PKW[int(n[2:])] / AT[n][4])
            if x + w > x1 or h > room_: x = max(x, x1 - .1) if h <= room_ else x; break
            if q.random() < .06: x += w + .006; continue
            if n[0] == 't': tin('tin%s' % n[1:], x + w / 2, y, z + .045); room_ > .24 and q.random() < .6 and tin('tin%s' % n[1:], x + w / 2, y + .118, z + .045)
            elif n[0] == 'b': tin('tin%s' % n[1:], x + w / 2, y, z + .045, .038, .14, neck='btl_green' if n in ('b11', 'b10') else 'p_sky')
            else: pack(n, x + w / 2, y, z + q.uniform(0, .012), w - .004, .14); (h * 2 < room_) and pack(n, x + w / 2, y + h, z + q.uniform(0, .012), w - .004, .14)
            x += w + .004
        else: pass
        if x > lab + .05:
            if tag: card(SG, 'pr%d' % q.randrange(6), (lab + .05, y - .022, z - .018), (0, 0, -1), .055)
            x += .015
GR = dict(a=['pk0', 'pk1', 'pk9', 'pk10', 'pk11', 'pk12'], b=['pk2', 'pk3', 'pk4', 'pk5', 'pk13', 't0', 't1', 't3', 't4'], c=['pk6', 'pk7', 'pk8', 'pk11', 't5', 't6', 't7', 't2'], d=['pk14', 'pk15', 'pk18', 'b8', 'b9', 'b10', 'b11'], e=['pk19', 'pk20', 'pk21', 'pk22', 'pk8'], f=['t2', 't0', 't4', 'pk15', 'pk13'])
def gondola(x, z0, z1, left, right, seed):
    zm, l_ = (z0 + z1) / 2, z1 - z0
    with obj('gondola', room='home_shop', col='box'): box('w_shelf', x, 0, zm, .84, .12, l_, .004); box('w_shelf', x, .12, zm, .05, 1.52, l_, .002); [box('w_shelf', x + s * .22, y, zm, .40, .022, l_ - .02, .002) for s in (-1, 1) for y in (.46, .82, 1.18)]; box('w_shelf', x, 1.64, zm, .08, .03, l_, .003)
    with obj('goods', room='home_shop', col='none'):
        for s, kinds in ((-1, left), (1, right)):
            with at(x, 0, zm, 90 if s < 0 else -90):       # their fronts look to -x or +x
                for j, y in enumerate((.12, .482, .842, 1.202)): shelf_row(-l_ / 2 + .03, l_ / 2 - .03, y, -.40, GR[kinds], seed * 40 + j + (10 if s > 0 else 0), .33 if j < 3 else .42)
    with obj('endcap', room='home_shop', col='box'): box('w_shelf', x, 0, z0 - .16, .80, .10, .30, .003); [box('w_shelf', x, y, z0 - .16, .80, .02, .30, .002) for y in (.50, .90)]; box('w_green', x, .10, z0 - .02, .80, 1.60, .03, .003)
    with obj('endgoods', room='home_shop', col='none'): [shelf_row(x - .38, x + .38, y, z0 - .29, GR['a' if seed % 2 else 'd'], seed + 30 + k, .34, False) for k, y in enumerate((.10, .52, .92))]; sign('promo%d' % (seed % 4), x, 1.62, z0 - .05, (0, 0, -1), .36)
gondola(15.25, 3.9, 8.0, 'a', 'b', 1); gondola(17.85, 3.9, 8.0, 'c', 'd', 2); gondola(20.45, 3.9, 8.0, 'e', 'f', 3)
# ------ the cold wall
def chiller(x, w, rows, seed):
    with obj('chiller', room='home_shop', col='box'): box('w_shelf', x, 0, 10.10, w, .34, .60, .006); box('w_shelf', x, .34, 10.36, w, 1.70, .06, .002); box('w_shelf', x, 2.02, 10.02, w, .16, .74, .006); [box('w_shelf', x + s * (w / 2 - .02), .34, 10.10, .04, 1.70, .60, .004) for s in (-1, 1)]; [box('w_shelf', x, y, 10.16, w - .08, .014, .40 if y > .5 else .5, .001) for y in (.36, .80, 1.16, 1.52)]; box('blk_metal', x, .08, 9.795, w - .1, .18, .01, .002); box(L('fridge', 5200), x, 1.99, 9.74, w - .1, .022, .04, .002)
    light('chill', 'spot', x, 2.0, 9.55, 'fridge', 800, 5200, 3.2, (0, -.8, .6), angle=140, inner=60, room='home_shop')
    with obj('chilled', room='home_shop', col='none'):
        for j, kinds in enumerate(rows): kinds and shelf_row(x - w / 2 + .06, x + w / 2 - .06, (.374, .814, 1.174, 1.534)[j], 9.98 - (.06 if j == 0 else 0), kinds, seed + j, .34)
chiller(13.0, 1.9, (['pk16', 'pk17'], ['pk16', 'pk17', 'pk18'], ['pk18', 'pk23'], ['pk23']), 50); chiller(17.0, 1.9, (['pk16'], ['pk23'], ['pk23', 'pk18'], ['pk15', 'pk18']), 60); chiller(19.0, 1.9, (['b8', 'b9'], ['b10', 'b9'], ['b10', 'b8'], ['pk18']), 70); chiller(15.0, 1.98, (None, None, None, None), 80)
with obj('butter', room='home_shop', col='none'):
    for j, (y, ks) in enumerate(((1.174, (0, 1, 2, 3, 4, 5)), (.814, (6, 7, 8, 9, 10)), (1.534, (10, 9, 5, 4, 1, 0)), (.374, (2, 3, 7, 8, 6)))):
        W = 1.84 / len(ks)
        for i, k in enumerate(ks):
            xc = 15.0 - .92 + W * (i + .5)
            for c in range(2):
                for t in range(4 if j != 2 else 2 + (i % 3)):
                    if k == 5 and j == 0 and t > 0 and c: continue        # the blue one is always nearly gone
                    pack('bu%d' % k, xc + (c - .5) * .122, y + t * .0525, 9.985 + .006 * (t % 2), .115, .07)
            card(SG, 'bp%d' % k, (xc, y - .020, 9.955), (0, 0, -1), .062)
# ------ vegetables along the left wall
VEG = (('w_carrot', 'c'), ('w_leek', 'l'), ('w_potato', 'o'), ('w_onion', 'o'), ('w_lemon', 'o'), ('w_apple', 'o'), ('w_lemon', 'b'), ('w_cabbage', 'g'), ('w_tomato', 'o'), ('w_cabbage', 's'), ('w_orange', 'o'), ('w_pumpkin', 'g'))
with on(sh, 'W', 5.2):       # local x = z
    with obj('vegstand', col='box'): box('w_wood', 0, 0, -.40, 4.3, .50, .76, .006); box('w_wood', 0, .50, -.20, 4.3, .34, .38, .006)
    with obj('vegcrates', col='none'):
        for i in range(12):
            x = -1.79 + (i % 6) * .715; low = i < 6; y, z = (.56, -.58) if low else (.90, -.20); m_, kd = VEG[i]; q = random.Random(i)
            with at(x, y, z, 0, 1, -16):
                box('w_wood', 0, 0, 0, .66, .02, .40, .002); [box('w_wood', 0, 0, s * .20, .68, .10, .014, .002) for s in (-1, 1)]; [box('w_wood', s * .335, 0, 0, .014, .10, .40, .002) for s in (-1, 1)]
                if kd in 'og': r_ = .042 if kd == 'o' else .088; n_ = int(.62 / (r_ * 2.05)); k_ = int(.38 / (r_ * 2.05)); [lathe(m_, [(r_ * math.sin(t), -r_ * math.cos(t) * (.92 if kd == 'o' else .8)) for t in np.linspace(.05, 3.09, 6)], -.31 + r_ + (a + .5 * (b % 2) * (l_ % 2)) * r_ * 2.05 + q.uniform(-.006, .006), .055 + r_ + l_ * r_ * 1.5, -.19 + r_ + b * r_ * 2.05 + l_ * r_ * .6, 9, sharp=60) for l_ in range(2 if kd == 'o' else 1) for a in range(n_ - l_) for b in range(k_ - l_)]
                elif kd == 'c': [tube(m_, [(-.28 + .56 * j / 34 + q.uniform(-.03, .03), .06 + .03 * (j % 4), -.15), (-.28 + .56 * j / 34, .07 + .03 * (j % 4), .14)], .015, 6, 0) for j in range(35)]
                elif kd == 'l': [(tube('p_white', [(-.28 + .035 * j, .08 + .02 * (j % 3), -.17), (-.28 + .035 * j, .08 + .02 * (j % 3), 0)], .015, 6, 0), tube(m_, [(-.28 + .035 * j, .08 + .02 * (j % 3), 0), (-.28 + .035 * j, .10 + .02 * (j % 3), .18)], .018, 5, 0)) for j in range(17)]
                elif kd == 'b': [tube(m_, [(-.24 + .12 * j + .03 * k, .07 + .03 * k, -.10), (-.22 + .12 * j + .03 * k, .11 + .03 * k, 0), (-.24 + .12 * j + .03 * k, .08 + .03 * k, .10)], .017, 6, .06) for j in range(5) for k in range(3)]
                else: [lathe(m_, [(.02, 0), (.09, .04), (.10, .09), (.05, .12), (0, .10)], -.21 + .21 * j, .06, -.02, 9, sharp=20) for j in range(3)]
            with at(x, y, z): card(SG, 'v%d' % i, (0, .02, -.235 if low else -.225), (0, .35, -1), .15)
    sign('h_leg', 0, 2.35, 0, (0, 0, -1), 2.0)
# ------ the till, the way out
with obj('checkout', room='home_shop', col='box'): box('w_shelf', 16.9, 0, 1.95, 2.5, .84, .58, .008); box('w_belt', 17.35, .84, 1.95, 1.45, .012, .46, .003); box('w_green', 16.9, .10, 2.246, 2.46, .22, .012, .002); box('steel', 16.36, .84, 1.95, .44, .014, .46, .003); box('blk_gloss', 16.36, .855, 1.95, .20, .003, .20, 0)
with obj('till_', room='home_shop', col='none'): box('blk_paint', 16.36, .85, 1.72, .05, .34, .05, .003); box('blk_paint', 16.36, 1.17, 1.72, .30, .22, .03, .005); card(SG, 'till', (16.36, 1.28, 1.703), (0, 0, -1), .26); box('p_grey', 17.0, .852, 1.95, .035, .04, .36, .006); pack('bu5', 17.75, .853, 1.98, .115, .07, 160); [lathe('w_lemon', [(.03 * math.sin(t), -.036 * math.cos(t)) for t in np.linspace(.05, 3.09, 6)], 17.95 + .07 * i, .888, 2.02 - .05 * i, 9) for i in range(3)]; pack('pk6', 17.55, .853, 1.90, .10, .07, 175)
things((('cardreader', 16.05, 2.12, 180, .86), ('office_notepads_5', 16.62, 1.80, 10, .855)), room='home_shop'); sign('sac', 17.0, .62, 2.247, (0, 0, 1), .42); spot('home_shop', 16.36, 0, 1.18, 0, 'work', 'guard')
with obj('gumrack', room='home_shop', col='box'): box('blk_metal', 18.35, 0, 2.05, .40, 1.25, .30, .004)
with obj('gums', room='home_shop', col='none'): [pack('pk11', 18.23 + .085 * i, .22 + .24 * j, 2.216, .075, .03, 180) for i in range(4) for j in range(4)]
with obj('baskets', room='home_shop', col='box'): [rbox('p_red', 11.1, .10 + .055 * i, 1.25, .46, .20, .32, .02, 2) for i in range(7)]
for n, x, z in (('h_beurre', 15.0, 9.3), ('h_epi', 15.25, 3.3), ('h_boire', 18.9, 9.3), ('h_prop', 20.45, 3.3), ('h_caisse', 16.9, 2.6)):
    with obj('hung', room='home_shop', col='none'): box('w_green', x, 2.52, z, 1.16, .26, .02, .003); [sign(n, x, 2.65, z + s * .0105, (0, 0, s), 1.1) for s in (-1, 1)]; [tube('steel', [(x + e * .5, 2.78, z), (x + e * .5, 3.2, z)], .002, 4, 0) for e in (-1, 1)]
[put('fridge_tall', 23.7 - .36, 0, z, 90, col='box', room='home_shop') for z in (4.4, 5.05, 5.7)]
with obj('freezer', room='home_shop', col='box'): box('w_shelf', 23.28, 0, 7.6, .78, .80, 2.0, .02); box('glass_frost', 23.28, .80, 7.6, .70, .02, 1.9, .004)
with on(sh, 'E', 1.9): sign('promo1', 0, 1.7, 0, (0, 0, -1), .56); sign('promo2', .75, 1.7, 0, (0, 0, -1), .56, .5)
with obj('stockdoor', room='home_shop', col='none'): box('p_grey', 22.3, 0, 10.38, .95, 2.1, .04, .005)
with obj('winposters', room='home_shop', col='none', shadow=False): sign('promo3', 19.6, 1.75, .20, (0, 0, -1), .56); sign('promo0', 22.2, 1.75, .20, (0, 0, -1), .56); sign('promo2', 17.4, 1.95, .20, (0, 0, -1), .50)
for x in (12.2, 15.25, 17.85, 20.45, 22.9):
    for z in (2.0, 5.0, 8.0): lamp('tubeline', x, 3.19, z, 'shop_work', 2300, 4400, 6.5, 90, room='home_shop')
for x, z, a in ((11.9, 5.6, -90), (13.4, 8.9, 0), (15.0, 9.0, 0), (16.55, 6.2, -90), (19.1, 5.6, 90), (22.2, 6.9, 90)): spot('home_shop', x, 0, z, a, 'stand')
print('shop'); redraw()

# ================================================================ roofs and the front
with obj('mansard', room='outside', col='none', layer='Ground'):
    E_, T_ = 13.0, 16.1; quad('slate', (-8, E_, -.02), (10, E_, -.02), (10, T_, 1.3), (-8, T_, 1.3), (0, .39, -.92)); quad('slate', (-8, E_, 13.02), (10, E_, 13.02), (10, T_, 11.7), (-8, T_, 11.7), (0, .39, .92)); [quad('zinc', (-8, T_, a), (10, T_, a), (10, 16.8, 6.5), (-8, 16.8, 6.5), (0, .99, -s * .13)) for a, s in ((1.3, 1), (11.7, -1))]
    for x, s in ((-8, -1), (10, 1)): St.geo.add(out, [(x, E_, 0), (x, E_, 13), (x, T_, 11.7), (x, 16.8, 6.5), (x, T_, 1.3)], [(s, 0, 0)] * 5, [(0, E_), (13, E_), (11.7, T_), (6.5, 16.8), (1.3, T_)], [[0, 1, 2], [0, 2, 3], [0, 3, 4]])
    for x in WX: box('zinc', x, 13.55, .62, 1.32, 1.85, 1.3, .02); box('void', x, 13.72, -.045, .96, 1.35, .02, 0); [box('white_paint', x + s * .50, 13.68, -.05, .07, 1.44, .05, .003) for s in (-1, 1)]; [box('white_paint', x, y, -.05, 1.06, .07, .05, .003) for y in (13.66, 15.08)]; box('white_paint', x, 13.7, -.055, .05, 1.4, .04, .002); box('zinc', x, 15.40, .56, 1.5, .08, 1.5, .02)
    for x in (-7.4, 3.6, 9.4): box('w_front', x, 14.6, 5.0, .7, 3.4, 2.6, .02); [lathe('food_pie', [(.11, 0), (.10, .5), (.13, .52), (.12, .60)], x, 18.0, 4.1 + .42 * i, 10) for i in range(5)]
flat_roof((10, 24, 0, 13), 13.65, 'cream_brick', 'slate', .35, .3)
with obj('front_dress', room='outside', col='none'):
    for y, h_, d_ in ((3.28, .20, .22), (6.42, .12, .10), (9.52, .12, .10), (12.72, .30, .40)): box('lintel', 1.0, y, -d_ / 2 + .02, 18.05, h_, d_, .012)
    for y in (F1, 6.67, 9.77):
        for x in WX: [box('lintel', x + s * .64, y + .12, -.02, .13, 2.24, .06, .004) for s in (-1, 1)]; box('lintel', x, y + 2.34, -.03, 1.46, .14, .09, .006); [box('blk_metal', x, y + yy, -.13, 1.16, .03, .03, .002) for yy in (.24, .98)]; [box('blk_metal', x - .55 + .11 * i, y + .25, -.13, .012, .74, .012, 0) for i in range(11)]; [box('blk_metal', x + s * .57, y + .96, -.07, .02, .02, .14, .001) for s in (-1, 1)]
    for x in WX: [box('white_paint', x + s * .95, 6.67 + .16, -.03, .46, 2.16, .035, .004) for s in (-1, 1)]
    box('w_red', -2.05, 2.86, -.10, 11.75, .52, .20, .01); sign('cafe', -2.1, 3.13, -.20, (0, 0, -1), 2.9); [box('w_red', x, 0, -.05, .22, 2.9, .10, .008) for x in (-7.88, -4.8, -2.06, -.52, 3.0, 3.76)]; [box('w_red', x, .12, -.03, w, .56, .05, .008) for x, w in ((-6.2, 2.2), (-3.4, 2.2), (1.35, 2.7))]
    box('w_stone', 5.2, 2.72, -.06, 1.9, .30, .14, .012); [box('w_stone', 5.2 + s * .84, 0, -.05, .24, 2.8, .12, .01) for s in (-1, 1)]; sign('n37', 5.2, 2.87, -.13, (0, 0, -1), .26); box('blk_metal', 6.3, 1.30, -.01, .11, .20, .02, .003); [cyl('steel', 6.27 + .03 * (i % 3), 1.35 + .035 * (i // 3), -.022, .010, .004, 8, .001, 'z') for i in range(12)]; sign('rue', 9.35, 3.0, 0, (0, 0, -1), .80)
    box('w_green', 17.0, 2.88, -.10, 13.9, .62, .22, .01); sign('shop', 14.6, 3.19, -.21, (0, 0, -1), 3.4); sign('shop2', 19.8, 3.19, -.21, (0, 0, -1), 3.6); [box('w_green', x, 0, -.05, .24, 2.9, .10, .008) for x in (10.12, 11.95, 14.1, 18.45, 23.3, 23.88)]
    for y in (3.55, 6.75, 9.85, 13.3): box('lintel', 17.0, y, -.05, 14.05, .16, .12, .008)
    for y in (4.5, 7.6, 10.7):
        for x in (11.6, 14.3, 17.0, 19.7, 22.4): box('red_brick', x, y + 1.77, -.012, 1.5, .24, .04, .003); [box('blk_metal', x, y + yy, -.10, 1.34, .025, .025, .002) for yy in (.12, .48)]; [box('blk_metal', x - .64 + .128 * i, y + .12, -.10, .010, .37, .010, 0) for i in range(11)]
light('cafe_out', 'point', -2.0, 2.6, -1.0, 'cafe', 420, 2500, 5, room='outside'); light('shop_out', 'point', 17, 2.7, -1.0, 'shop_work', 700, 4200, 6, room='outside'); light('door_out', 'point', 5.2, 2.5, -.6, 'h_door', 260, 2600, 4, room='outside')
with obj('mullions', room='home_bed', col='none'):       # the panes cast no shadow, and neither do their frames: these thin ones do, and the street lamp draws them on the ceiling
    for x in (-5.4, -2.75, -.1): [box('white_paint', x + dx, F1 + .16, .13, .05, 2.16, .012, 0) for dx in (-.535, 0, .535)]; [box('white_paint', x, F1 + .16 + dy, .13, 1.12, .045, .012, 0) for dy in (0, .70, 1.42, 2.12)]
with obj('bakery_note', room='outside', col='none', shadow=False): card(SG, 'lundi', (-1.32, 1.62, -11.2 + .06), (0, 0, 1), .30)
# only the places of the story, as many as the story counts (two more of the café's sit outside: grounds_home.py)
want = dict(home_hall=3, home_kitchen=4, home_sofa=4, home_bed=2, home_bath=3, home_shop=7, home_cafe=6); St.extra['spots'] = [q for q in St.extra['spots'] if q['place'] in want]
got = {k: sum(q['place'] == k for q in St.extra['spots']) for k in want}; print('SPOTS', got, 'right' if got == want else 'WRONG, wanted %s' % want)
Plan.site = dict(front=[5.2, 0, -2], width=8, depth=6, head=3, echo='small', crowdDoor=[5.2, 0, -.5], crowd=[]); finish_site()
