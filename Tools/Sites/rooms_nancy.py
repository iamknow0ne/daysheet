"""Le Hublot, Nancy: somebody once wanted a ship, two hundred kilometres from any sea. Portholes everywhere, rivets that are painted on, a bar that looks into the hall through round glass, a deck with a rope rail from which three steps go down into a hull with white ribs. Backstage: the band's room with a sea painted by a school, a mess room, a galley with a quiche in it, a second room, and one shower with a porthole."""
view((.5, 1.0, 13), (.5, .8, 32), 18); X0, X1, FZ0, FZ1, HZ0, HZ1, XC, F, CEI = -6.6, 7.6, 6.4, 10.6, 11.0, 35.6, .5, -1.0, 4.0; ED, DK, DZ = 28.4, -.3, 12.8; NV, WH, BL = 'navy', 'shipwhite', 'brass'
mats(dict(navy=_c((.018, .045, .12), (.15, .4)), shipwhite=_c((.80, .81, .80), (.15, .4)), deckwood=_t('wood_floor_worn', 1.6, (1.15, .98, .76), (.05, .45)), hullred=_c((.42, .045, .035), (.2, .4)), rope=_t('hessian_230', .12, (1.05, .86, .62), (0, .2)), seablue=_c((.03, .16, .22), (.2, .5)), slate_b=_t('concrete_floor_worn_001', 2.2, (.44, .48, .54), (.1, .5)), rivl=_c((.10, .16, .28), (.1, .3)), rivd=_c((.006, .012, .035), (.1, .3)), plasterout=_t('painted_plaster_wall', 2.6, (1.02, 1.02, 1.0), (0, .3)), caulk=_c((.02, .02, .02), (.1, .4))))
PH = []
def porthole(ax, c, u, v, d=.62, A=NV, B=WH, glass='glass', lit=.7, room=None, ring=BL):
    """A round window through a wall. A: the wall towards the smaller coordinate, B: towards the larger one."""
    o = hole(ax, c, u, d, v - d / 2, v + d / 2, 'hole', bare=True); PH.append((o, ax, u, v, d, A, B, glass, lit, room, ring))
def ringdress(ax, u, v, d, c, s, ring=BL, n=28):
    """The brass ring of a porthole on the plane c, out towards s."""
    f = (lambda r, a, t: (c + s * t, v + r * math.sin(a), u + r * math.cos(a))) if ax == 'x' else (lambda r, a, t: (u + r * math.cos(a), v + r * math.sin(a), c + s * t))
    T_ = np.linspace(0, 2 * math.pi, n + 1); tube(ring, [f(d / 2 + .022, a, .012) for a in T_], .030, 8, 0, False); [tube(ring, [f(d / 2 + .022, a, .030), f(d / 2 + .022, a, .052)], .011, 7, 0) for a in np.linspace(0, 2 * math.pi, 9)[:-1] + .39]
def portholes():
    for k, (o, ax, u, v, d, A, B, glass, lit, room_, ring) in enumerate(PH):
        lo, hi = o['lo'], o['hi']; f = (lambda r, a, t: (t, v + r * math.sin(a), u + r * math.cos(a))) if ax == 'x' else (lambda r, a, t: (u + r * math.cos(a), v + r * math.sin(a), t)); R_1 = d / 2 * .985; q_ = lambda a: d / 2 / max(abs(math.cos(a)), abs(math.sin(a)))
        for t, s, m, rn in ((lo, -1, A, o['a']), (hi, 1, B, o['b'])):
            nrm = (s, 0, 0) if ax == 'x' else (0, 0, s)
            with obj('porthole', room=rn or 'outside', layer='Ground', col='none'):
                for i in range(32): a, b = i * math.pi / 16, (i + 1) * math.pi / 16; quad(m, f(R_1, a, t), f(q_(a), a, t), f(q_(b), b, t), f(R_1, b, t), nrm)
            with obj('portring', room=rn or 'outside', col='none'): ringdress(ax, u, v, d, t, s, ring)
        with obj('porttube', room=o['b'] or o['a'], layer='Ground', col='none'):
            for i in range(24): a, b = i * math.pi / 12, (i + 1) * math.pi / 12; m_ = (a + b) / 2; nn = (0, -math.sin(m_), -math.cos(m_)) if ax == 'x' else (-math.cos(m_), -math.sin(m_), 0); quad('dark_grey', f(R_1, a, lo), f(R_1, b, lo), f(R_1, b, hi), f(R_1, a, hi), nn)
        c_ = (lo + hi) / 2
        with obj('portglass', room=o['b'] or o['a'], col='box', shadow=False): cyl(glass, *((c_, v, u) if ax == 'x' else (u, v, c_)), R_1, .012, 30, 0, ax)
        if 'outside' in (o['a'], o['b']): s = 1 if o['a'] == 'outside' else -1; t = (hi if s > 0 else lo) + s * .35; Plan.panes.append(dict(p=[round(float(x), 3) for x in ((t, v, u) if ax == 'x' else (u, v, t))], d=[s, 0, 0] if ax == 'x' else [0, 0, s], size=[round(d * .88, 2)] * 2, share=lit, room=room_ or (o['b'] if s > 0 else o['a']), area=.78 * d * d))
def seen(ax, u, v, d, c, s, it, ring=BL):
    """A porthole that is only painted glass: behind it swims whatever the school thought of."""
    with obj('portring', col='none'): ringdress(ax, u, v, d, c, s, ring)
    sign(it, *((c + s * .010, v, u) if ax == 'x' else (u, v, c + s * .010)), (s, 0, 0) if ax == 'x' else (0, 0, s), d * 1.02)
# ---- plan: the ship
room('foyer', -3.0, X1, FZ0, FZ1, 0, 3.0, dict(W=WH, E=WH, S=WH, N=NV), None, 'shipwhite', None, None, .52, '', 'small', ev=.18)
room('wc_public', X0, -3.2, FZ0, FZ1, 0, 2.8, dict(W='tile_white', E='tile_white', S='tile_white', N='seablue'), 'tile_floor', 'ceil_white', None, None, .58, 'wc_public', 'small', .3, NV)
room('hall', X0, X1, HZ0, HZ1, F, CEI, dict(W=NV, E=NV, S=NV, N='blk_plaster'), 'slate_b', None, None, None, .30, '', 'hall', ev=.05, top=True)
# ---- plan: the dry land beside it
room('office', 8.4, 10.1, 18.4, 21.0, 0, 2.6, WH, 'deckwood', 'ceil_white', None, (NV, 1.0), .58, 'office', 'small', .3, ev=.12)
room('wc_back', 8.4, 10.1, 21.2, 22.8, 0, 2.6, dict(W='tile_white', E='tile_white', S='tile_white', N='seablue'), 'tile_floor', 'ceil_white', None, None, .6, 'wc_back', 'small', .8)
room('shower', 8.4, 10.1, 23.0, 25.4, 0, 2.6, dict(W='seablue', E='tile_white', S='tile_white', N='tile_white'), 'tile_floor', 'ceil_white', None, None, .6, 'shower', 'small', .8)
room('corridor', 10.3, 11.7, 18.4, HZ1, 0, 2.7, dict(W=WH, E=WH, S=WH, N='hullred'), 'deckwood', 'ceil_white', None, (NV, 1.1), .52, 'corridor', 'corridor', ev=.16)
room('corridor', 8.4, 10.1, 30.2, 32.0, 0, 2.6, dict(W=WH, E=WH, S=WH, N=WH), 'deckwood', 'ceil_white', None, (NV, 1.1), .5, 'corridor', 'corridor', ev=.12, name='corridor_b')
room('kitchen', 11.9, 14.6, 18.4, 20.5, 0, 2.6, dict(W='tile_white', E=WH, S='tile_white', N='tile_white'), 'tile_floor', 'ceil_white', None, None, .62, 'kitchen', 'small', ev=.2)
room('resto', 11.9, 14.6, 20.7, 25.6, 0, 2.7, WH, 'deckwood', 'ceil_white', None, (NV, 1.0), .54, 'resto', 'small', ev=.2)
room('dressing', 11.9, 14.6, 25.8, 31.0, 0, 2.7, dict(W='seablue', E=WH, S=WH, N=WH), 'deckwood', 'ceil_white', None, None, .5, 'dressing', 'small', .4, ev=.18)
room('dressing2', 11.9, 14.6, 31.2, HZ1, 0, 2.7, dict(W=WH, E=WH, S=NV, N=NV), 'deckwood', 'ceil_white', None, None, .48, 'dressing2', 'small', .3, ev=.18)
PO = 'plasterout'
for a in ((NV, 'z', 6, -7, 8, -.15, 1.05, -1, 'hull'), (PO, 'z', 6, -7, 8, 1.05, 6.6, -1, 'front'), (PO, 'x', -7, 6, 36, -.15, 6.6, -1, 'side'), (NV, 'x', 8, 6, 18, -.15, 1.05, 1, 'hull'), (PO, 'x', 8, 6, 18, 1.05, 6.6, 1, 'side'), (PO, 'x', 8, 18, 36, 3.3, 6.6, 1, 'side'), (PO, 'z', 36, -7, 8, -.15, 6.6, 1, 'side'), (PO, 'z', 18, 8, 15, -.15, 3.3, -1, 'annex'), (PO, 'x', 15, 18, 36, -.15, 3.3, 1, 'annex'), (PO, 'z', 36, 8, 15, -.15, 3.3, 1, 'annex')): outer(*a)
def tag(item, side=1, w_=.28): return lambda s, w, h: sign(item, s * w / 2, 1.6, .023 * side, (0, 0, side), w_)
door('public', 'z', 6.2, 1.0, 1.7, 2.35, 0, NV, double=True, into=-1, style='port', back=NV, en='Le Hublot', fr='Le Hublot', trim=BL, room='outside')
hole('z', 10.8, 4.9, 2.6, 0, 2.35, 'hole', WH, arch=.45, step='deckwood'); door('wc', 'x', -3.1, 7.4, .92, 2.05, 0, NV, into=-1, hinge=1, en='Toilets', fr='Toilettes', trim=BL, room='foyer', extra=lambda s, w, h: sign('wc', s * w / 2, 1.58, .022, (0, 0, 1), .4))
door('load', 'x', 7.8, 15.0, 1.7, 2.3, 0, NV, double=True, into=1, style='fire', back=NV, en='Load-in', fr='Chargement', trim='iron', room='outside'); door('backstage', 'z', 18.2, 11.0, 1.0, 2.1, 0, 'hullred', into=1, hinge=1, back='hullred', en='Artists', fr='Artistes', trim='iron', room='outside', extra=lambda s, w, h: sign('private', s * w / 2, 1.6, -.02, (0, 0, -1), .3))
door('stage', 'x', 8.0, 31.1, 1.05, 2.05, 0, NV, into=-1, hinge=1, style='port', back=NV, en='Stage', fr='Scène', trim=BL, room='corridor_b', start=1); hole('x', 10.2, 31.1, 1.1, 0, 2.15, 'hole', WH, step='deckwood'); hole('x', 11.8, 19.4, .85, 0, 2.05, 'hole', WH, step='tile_floor'); hole('x', 11.8, 21.7, 1.15, 0, 2.15, 'hole', WH, step='deckwood')
for n_, c_, z_, it_, sd, hi in (('office', 10.2, 20.3, 'office', 1, 1), ('dressing', 11.8, 26.5, 'dress1', -1, 0), ('dressing2', 11.8, 32.0, 'dress2', -1, 0), ('shower', 10.2, 24.4, 'shower', 1, 1)): door(n_, 'x', c_, z_, .84, 2.05, 0, WH, into=-sd, hinge=hi, lock=None if n_ == 'office' else n_, start=1 if n_ == 'office' else 0, room='corridor', trim=BL, en='Production' if n_ == 'office' else '', fr='Production' if n_ == 'office' else '', extra=tag(it_, sd))
door('wc_back', 'x', 10.2, 22.0, .8, 2.05, 0, WH, into=-1, hinge=1, lock='wc_back', room='corridor', trim=BL, extra=lambda s, w, h: paper('p_both', s * w / 2, 1.6, .023, (0, 0, 1), .15, 0))
for x in (-2.0, 3.0, 4.4, 5.8): porthole('z', 6.2, x, 1.72, .82, PO, WH, 'glass', .8, 'foyer')
for x in (-5.9, -4.6): porthole('z', 6.2, x, 1.85, .62, PO, 'tile_white', 'glass_frost', .8, 'wc_public')
porthole('x', 7.8, 8.4, 1.72, .82, WH, PO, 'glass', .8, 'foyer')
for x in (-2.35, -1.05, .25, 1.55): porthole('z', 10.8, x, 1.78, .78, NV, NV, 'glass', 0)
porthole('x', 8.0, 24.6, 1.72, .50, NV, 'seablue', 'glass_frost', 0)
for z, r_, m in ((19.45, 'kitchen', WH), (22.0, 'resto', WH), (23.3, 'resto', WH), (24.6, 'resto', WH), (27.2, 'dressing', WH), (28.5, 'dressing', WH), (29.8, 'dressing', WH), (32.6, 'dressing2', WH), (34.0, 'dressing2', WH)): porthole('x', 14.8, z, 1.62, .78, m, PO, 'glass', .9, r_)
porthole('z', 18.2, 13.2, 1.72, .70, PO, 'tile_white', 'glass', .9, 'kitchen')
for x in (-5.6, -3.4, -1.2, 1.0, 3.2, 5.4): window('z', 6.2, x, 1.5, 4.1, 5.2, NV, 3, 1, 'glass_dirty', .5 if x in (-1.2, 3.2) else 0, sill=WH, fake=True)
raise_walls(); trims(); windows(); portholes(); print('walls'); redraw()
# ================================================================ outside: a ship that never left
flat_roof((-7, 8, 6, 36), 6.6, PO, 'zinc', .15, .3, NV); flat_roof((8, 15, 18, 36), 3.3, PO, 'zinc', .15, .25, NV); St.room = 'outside'
def rivets(ax, c, s, u0, u1, ys, step=.31, off=.0012):
    """Painted on, light from the upper left, always."""
    for y in ys:
        for u in np.arange(u0 + step / 2, u1, step):
            for m, dx, dy, r in (('rivd', .004, -.004, .017), ('rivl', -.002, .002, .012)): p = (c + s * off * (1 if m == 'rivd' else 1.6), y + dy, u + dx * s) if ax == 'x' else (u - dx * s, y + dy, c + s * off * (1 if m == 'rivd' else 1.6)); n = (s, 0, 0) if ax == 'x' else (0, 0, s); V = [p] + [((p[0], p[1] + r * math.sin(a), p[2] + r * math.cos(a)) if ax == 'x' else (p[0] + r * math.cos(a), p[1] + r * math.sin(a), p[2])) for a in np.linspace(0, 2 * math.pi, 9)[:-1]]; St.geo.add(m, V, [n] * 9, [(0, 0)] * 9, [[0, i + 1, (i + 1) % 8 + 1] for i in range(8)])
with obj('front_dress', room='outside', col='none'):
    box('hullred', .5, -.12, 5.96, 15.1, .30, .08, .008); box(WH, .5, 1.02, 5.95, 15.1, .07, .10, .008); box('hullred', 8.03, -.12, 12.0, .08, .30, 12, .008); box(WH, 8.04, 1.02, 12.0, .10, .07, 12, .008); box(NV, .5, 3.35, 5.90, 15.2, .16, .22, .02); box(NV, .5, 5.55, 5.94, 15.1, .10, .12, .01); [tube('zinc', [(x, 6.5, 5.9), (x, 0, 5.9)], .05, 12) for x in (-6.9, 7.9)]
    box(NV, 1.0, 2.62, 5.35, 3.2, .10, 1.25, .03); [tube(BL, [(1.0 + s * 1.45, 2.70, 4.85), (1.0 + s * 1.45, 3.45, 5.98)], .014, 8) for s in (-1, 1)]
    pts = [(-7.0, 6.05), (8.0, 6.05), (8.0, 18.0)]; [[tube(WH, [(a[0], y, a[1]), (b[0], y, b[1])], .020 if y > 7.4 else .012, 8, 0) for y in (6.98, 7.24, 7.52)] for a, b in zip(pts, pts[1:])]; [tube(WH, [(x, 6.7, 6.05), (x, 7.52, 6.05)], .018, 8) for x in np.linspace(-7, 8, 12)]; [tube(WH, [(8.0, 6.7, z), (8.0, 7.52, z)], .018, 8) for z in np.linspace(7.3, 18, 9)]        # the upper deck's rail
    lathe('hullred', [(.95, 0), (.92, 2.1), (.98, 2.12), (.98, 2.2), (.86, 2.2), (.86, 2.0)], 1.6, 6.7, 14.5, 32); lathe(WH, [(.945, .0), (.945, .5), (.96, .5), (.96, 0)][::-1], 1.6, 7.75, 14.5, 32); lathe(NV, [(.965, 0), (.955, .32), (.94, .32)][::-1], 1.6, 8.55, 14.5, 32) if False else None        # a funnel
    tube(WH, [(-3.6, 6.6, 9.0), (-3.6, 12.6, 9.0)], .055, 12); tube(WH, [(-4.8, 10.6, 9.0), (-2.4, 10.6, 9.0)], .030, 9); [tube('dark_grey', [(-3.6, 12.4, 9.0), (x, 7.5, z)], .006, 5) for x, z in ((-6.9, 6.1), (1.8, 6.1), (-3.6, 14.0))]
    for i, m in enumerate((NV, WH, 'hullred', NV, WH, 'hullred', WH, NV, 'hullred')): t = (i + .5) / 9; x, y, z = -3.6 + 5.4 * t, 12.3 - 4.9 * t, 9.0 - 2.9 * t; St.geo.add(m, [(x, y, z), (x + .34, y - .31, z - .18), (x + .12, y - .52, z - .10)], [(0, 0, -1)] * 3, [(0, 0), (1, 0), (.5, 1)], [[0, 1, 2]]); St.geo.add(m, [(x, y, z), (x + .34, y - .31, z - .18), (x + .12, y - .52, z - .10)], [(0, 0, 1)] * 3, [(0, 0), (1, 0), (.5, 1)], [[0, 2, 1]])
    # an anchor, chained, so that nobody takes it
    with at(-6.1, 0, 5.2, 0): tube('iron', [(0, .10, 0), (0, 1.55, .12)], .050, 12); tube('iron', [(-.36, 1.28, .10), (.36, 1.28, .10)], .034, 10); tube('iron', [(-.62, .52, .02), (-.48, .20, 0), (0, .07, 0), (.48, .20, 0), (.62, .52, .02)], .050, 10, .12); [lathe('iron', [(0, .16), (.085, 0), (0, -.02)], s * .62, .52, .02, 8) for s in (-1, 1)]; tube('iron', [(.11 * math.cos(a), 1.67 + .11 * math.sin(a), .13) for a in np.linspace(0, 2 * math.pi, 15)], .020, 8, 0, False)
rv = obj('rivets', room='outside', col='none', shadow=False)
with rv: rivets('z', 6, -1, -6.8, .0, (.34, .88)); rivets('z', 6, -1, 2.0, 7.9, (.34, .88)); rivets('x', 8, 1, 6.2, 14.0, (.34, .88)); rivets('x', 8, 1, 16.0, 17.9, (.34, .88))
with obj('name', room='sign', col='none'):
    with at(1.0, 3.62, 5.86): letters('LE HUBLOT', 'abril', .50, 'L.sign.3000', .06, BL)
light('name', 'point', -.2, 3.9, 5.0, 'sign', 800, 3000, 6, room='sign'); light('name', 'point', 2.2, 3.9, 5.0, 'sign', 800, 3000, 6, room='sign')
put('lifebuoy', 3.7 - 1.0, .62 + 1.9 - .55, 5.93, 0, 1.0, room='outside', col='none') if False else None
for x in (-.35, 2.35):
    with at(x, 2.05, 6.0): walllamp('bulkhead', 0, 0, 'court', 420, 2700, 5, out=.35)
with at(8.0, 2.75, 15.0, -90): walllamp('bulkhead', 0, 0, 'court', 3200, 3600, 9, out=.6)
with at(11.0, 2.5, 18.0): walllamp('bulkhead', 0, 0, 'court', 1000, 2800, 6, out=.4)
with obj('annexdress', room='outside', col='none'): box(NV, 11.5, -.12, 17.95, 7.1, .90, .12, .01); box(WH, 11.5, .78, 17.94, 7.1, .06, .14, .008)
sign('quai', 8.052, 2.05, 13.4, (1, 0, 0), .8); sign('equipage', 12.0, 2.45, 17.985, (0, 0, -1), .001); print('outside'); redraw()
# ================================================================ the deck and the bar
view((1.2, 1.65, 6.9), (-1, 1.4, 11), 12); St.room = 'foyer'
def deck(x0, x1, z0, z1, y, along_x=True, w=.115):
    """Planks with black seams."""
    plate('deckwood', [(x0, z0), (x1, z0), (x1, z1), (x0, z1)], y)
    if along_x: [box('caulk', (x0 + x1) / 2, y + .0004, z, x1 - x0, .0008, .007, 0) for z in np.arange(z0 + w, z1, w)]
    else: [box('caulk', x, y + .0004, (z0 + z1) / 2, .007, .0008, z1 - z0, 0) for x in np.arange(x0 + w, x1, w)]
with obj('deckfloor', layer='Ground', col='mesh'): deck(-3.0, X1, FZ0, FZ1, 0)
with on('foyer', 'N', -.4): bar_set(4.6, NV, 'deckwood', back='plain', backmat=NV, pend=None, taps=3, workers=2, n=7, k=2700, seed=211, foot=BL, panel='boards', h=1.1, lum=650, fridge=False)
with obj('bottlerail', col='none'): [box(BL, -.4, y, 10.50, 4.4, .02, .14, .003) for y in (1.18,)]
with on('foyer', 'N', -.4): rowof(['spirit', 'spirit2', 'spirit3', 'wine'], 4.2, -.11, 1.202, .15, 33)
zone('hallbar', -3.0, 2.2, -.1, 3.0, 7.6, FZ1, 'small'); sign('drinks', 2.75, 1.9, FZ1 - .006, (0, 0, -1), .46); [lamp('globe', x, 2.995, 9.2, 'hallbar', 520, 2700, 4.5, drop=.45, shadow=x == -.4, s=.75) for x in (-1.9, -.4, 1.1)]
with obj('ribs_foyer', col='none'): [(box(WH, x, 2.84, 8.5, .10, .16, 4.2, .006)) for x in np.arange(-2.2, 7.4, 1.4)]
with on('foyer', 'E', 9.35): box_set('box', 1.4, z=-.95)
zone('box', 5.4, X1, -.1, 3.0, 7.9, FZ1, 'small'); sign('box', X1 - .006, 2.3, 9.6, (-1, 0, 0), .7); lamp('globe', 5.0, 2.995, 8.2, 'foyer', 1000, 2700, 6, drop=.4, shadow=True, s=.85)
put('lifebuoy', 7.0, 1.55, FZ1 - .05, 0, .9, room='foyer', col='none'); put('ship_pinnace', -2.3, 1.12, 6.78, 90, .016, room='foyer', col='none')
with obj('modelshelf', col='box'): box(NV, -2.3, 0, 6.72, 1.1, 1.10, .56, .01)
with obj('foyersigns', col='none', shadow=False): sign('capitaine', -2.994, 1.75, 8.9, (1, 0, 0), .46, 1); [sign('poster%d' % i, -2.994, 1.65, z, (1, 0, 0), .48, r) for i, z, r in ((0, 9.6, 1), (3, 10.2, -1))]; sign('evac', 2.45, 1.6, 6.406, (0, 0, 1), .34); sign('hall', 4.9, 2.62, FZ1 - .006, (0, 0, -1), .7)
put('exit', 1.0, 2.55, 6.46, 180, room='foyer', col='none'); put('extinguisher', -.35, 0, 6.65, 180, room='foyer', col='none'); guards(1.0, 6.0, -1, 2.5)
St.room = 'wc_public'
with on('wc_public', 'N', -4.9): [stall((i - 1) * 1.0, 1.0, 1.5, NV, 2.0, 'wc_public', True, i == 1, 3, 1910 + i, i == 2) for i in range(3)]
with on('wc_public', 'S', -5.25): basins(0, 3, .7, mirror=False)
with on('wc_public', 'W', 7.6): urinals(0, 2, .72)
lamp('panel', -4.9, 2.795, 8.4, 'wc', 1700, 3600, 5.5); sign('pompe', -3.206, 1.7, 8.6, (-1, 0, 0), .36, 1); print('bar'); redraw()
# ================================================================ the hull
view((.5, 1.0, 13), (.5, .8, 32), 18); St.room = 'hall'; RB = [13.4 + 2.45 * i for i in range(9)] + [35.45]
ARC = [(0, 1.7), (.06, 2.2), (.22, 2.7), (.52, 3.2), (.96, 3.62), (1.5, 3.88), (2.1, 4.0)]
with obj('hullplanks', layer='Ground', col='none'):
    plate(NV, [(X0 + 2.1, HZ0), (X1 - 2.1, HZ0), (X1 - 2.1, HZ1), (X0 + 2.1, HZ1)], CEI, False)
    for x0, s in ((X0, 1), (X1, -1)):
        for (a, ya), (b, yb) in zip(ARC, ARC[1:]): quad(NV, (x0 + s * a, ya, HZ0), (x0 + s * b, yb, HZ0), (x0 + s * b, yb, HZ1), (x0 + s * a, ya, HZ1), (s * (yb - ya), -(b - a), 0))
with obj('ribs', col='none'):                                                    # white ribs, like a boat turned over
    for z in RB:
        for x0, s in ((X0, 1), (X1, -1)):
            z_ = z; low = 0 if z < DZ + .8 else F; box(WH, x0 + s * .07, F, z_, .14, 2.7, .13, .008) if not (s < 0 and 13.6 < z < 16.2) else box(WH, x0 + s * .07, 2.42, z_, .14, .1, .13, 0); [beam(WH, (x0 + s * (a + .06), ya - .02, z_), (x0 + s * (b + .05), yb - .06, z_), .13, .15, .004) for (a, ya), (b, yb) in zip(ARC, ARC[1:])]
        beam(WH, (X0 + 2.1, CEI - .07, z), (X1 - 2.1, CEI - .07, z), .13, .15, .004)
    [box(WH, x, CEI - .10, 24.4, .16, .12, 22.4, .006) for x in (XC,)]; [box(WH, x + s * .05, 1.02 + F + .3, 24, .06, .12, 22.8, .008) for x, s in ((X0, 1), (X1, -1))] if False else None
with obj('hallrivets', col='none', shadow=False):
    for z0, z1 in zip(RB[:-1], RB[1:]): rivets('x', X0, 1, z0 + .1, z1 - .1, (F + .28, F + 2.42), .30); z0 > 16.5 and rivets('x', X1, -1, z0 + .1, z1 - .1, (F + .28, F + 2.42), .30)
for i, z in enumerate((14.6, 17.1, 19.5, 22.0, 24.4)): seen('x', z, F + 1.72 + .55, .84, X0, 1, 'mer%d' % (i % 5 + 1))
for i, z in enumerate((19.5, 22.0)): seen('x', z, F + 1.72 + .55, .84, X1, -1, 'mer%d' % ((i + 2) % 5 + 1))
# the deck at the back, the gangway along the wall
GX = 5.85
with obj('bridge', layer='Ground', col='mesh'): deck(X0, X1, HZ0, DZ, 0); deck(GX, X1, DZ, 16.0, 0, False); quad(NV, (X0, F, DZ), (GX, F, DZ), (GX, 0, DZ), (X0, 0, DZ), (0, 0, 1)); quad(NV, (GX, F, DZ), (GX, F, 16.0), (GX, 0, 16.0), (GX, 0, DZ), (-1, 0, 0))
with at((GX + X1) / 2, F, 16.0 + 3.5, 180): ramp(X1 - GX, 1.0, 3.5, 'deckwood', side=NV)
with obj('bridgelip', col='none'): box(WH, (X0 + GX) / 2, -.10, DZ + .02, GX - X0, .10, .04, .006); box(WH, GX - .02, -.10, 14.4, .04, .10, 3.2, .006)
with at(2.6, F, DZ + 4 * .30 - .0, 180): stair(2.4, 4, .25, .30, 'deckwood', side=NV, nose=BL, rails=(-1, 1), rail=BL)
def ropes(pts, y, h=1.02):
    """Posts with brass heads and three ropes that sag."""
    for a, b in zip(pts, pts[1:]):
        L_ = math.hypot(b[0] - a[0], b[1] - a[1]); n = max(1, round(L_ / 1.5)); P_ = [(a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n) for i in range(n + 1)]
        for x, z in P_: tube(WH, [(x, y, z), (x, y + h, z)], .026, 10); lathe(BL, [(0, .055), (.03, .035), (.036, 0), (.02, -.02)][::-1], x, y + h, z, 12)
        for p, q_ in zip(P_, P_[1:]): [tube('rope', [(p[0] + (q_[0] - p[0]) * t, y + yy - sg * 4 * t * (1 - t), p[1] + (q_[1] - p[1]) * t) for t in np.linspace(0, 1, 9)], .015, 7, 0) for yy, sg in ((.94, .035), (.64, .045), (.34, .05))]
with obj('roperail', col='mesh'): ropes([(X0 + .1, DZ - .08), (1.35, DZ - .08)], 0); ropes([(3.85, DZ - .08), (GX + .02, DZ - .08), (GX + .02, 16.0)], 0)
with obj('ramprail', col='mesh'): tube(BL, [(GX + .04, .95, 16.0), (GX + .04, F + .95, 19.5)], .022, 10); [tube(BL, [(GX + .04, -t, 16 + 3.5 * t), (GX + .04, .95 - t, 16 + 3.5 * t)], .016, 8) for t in (.33, .66, .99)]
put('lifebuoy', -1.0, .50, DZ + .02, 180, .95, room='hall', col='none'); put('lifebuoy', -5.0, .50, DZ + .02, 180, .95, room='hall', col='none'); [put('life_jacket', x, 1.35, HZ0 + .10, 180, .9, room='hall', col='none') for x in (-4.6, -3.9)]
with obj('jackethooks', col='none'): [box(BL, x, 1.92, HZ0 + .03, .05, .05, .06, .008) for x in (-4.6, -3.9)]
print('hull'); redraw()
stage_set(XC, ED, 8.4, 5.6, .7, F, 2.95, CEI - .16, mon=-1, pa=5.15, rear=33.8, stick=14, front='deckwood', truss=8.8, legs=True, bright=1.0)
with at(XC, F, 18.6): foh_set(3.2, 1.9, .2, None)
zone('foh', -1.5, 2.5, F - .1, 2.6, 17.4, 20.0, 'hall')
with obj('wingdeck', room='wings', layer='Ground', col='mesh'):
    for a, b in ((X0, -3.7), (4.7, X1)): plate('blk_ply', [(a, ED), (b, ED), (b, HZ1), (a, HZ1)], DK); quad('blk_ply', (a, F, ED + .02), (b, F, ED + .02), (b, DK, ED + .02), (a, DK, ED + .02), (0, 0, -1))
    plate('blk_ply', [(-3.7, 33.98), (4.7, 33.98), (4.7, HZ1), (-3.7, HZ1)], DK)
with at(6.95, F, ED - 2.4): ramp(1.25, .7, 2.4, 'blk_ply')
with at(-5.7, F, ED - 4 * .28): stair(1.1, 4, .175, .28, 'blk_ply', nose='alu', rails=(1,))
with at(7.0, DK, 31.1, 90):
    with obj('hatchsteps', room='wings', layer='Ground', col='mesh'): stair(1.2, 2, .15, .30, 'blk_ply', nose='tape_yellow')
with obj('blacks', room='wings', col='none'): curtain('velvet', (-5.1, ED + .1), (-3.75, ED + .1), DK + .02, 3.45, .2, .055, 6, 8); curtain('velvet', (4.75, ED + .1), (6.25, ED + .1), DK + .02, 3.45, .2, .055, 6, 8); [tube('blk_metal', [(a, 3.48, ED + .1), (b, 3.48, ED + .1)], .022, 10) for a, b in ((X0 + .9, -3.7), (4.7, X1 - .9))]
for i in range(7): put('barrier', XC - 3.0 + i, F, ED - 1.2, 0, room='hall')
with on('hall', 'W', 16.4): merch_set(3.6, lampy=2.3)
zone('merch', X0, -3.9, F - .1, 2.6, 14.2, 18.6, 'hall'); sign('cloak', 5.9 - .3 - 5.0, 1.9, HZ0 + .006, (0, 0, 1), .001)
with on('hall', 'S', -5.6, 1.0): [put('number_rail', 0, 0, -.32, 0, .8, col='box')] if False else None
for i, (x, z) in enumerate(((3.9, 15.4), (4.6, 20.8), (-4.6, 20.6), (-5.6, 23.4))): put('barrel_table', x, F, z, 0, room='hall'); put(['pint', 'beer', 'cup', 'pint'][i], x + .1, F + size('barrel_table')[1] + .002, z, 0, room='hall', col='none')
with obj('hallsigns', col='none', shadow=False): [sign('poster%d' % i, X1 - .006, F + 1.6, z, (-1, 0, 0), .5, r) for i, z, r in ((1, 23.6, 1), (4, 24.8, -1))]; sign('way', 4.9, 2.62, HZ0 + .006, (0, 0, 1), .6); sign('ears', 3.1, 1.7, HZ0 + .006, (0, 0, 1), .5); sign('aquarium', X0 + .006, F + 1.25, 18.3, (1, 0, 0), .44, -1); sign('passerelle', X1 - .006, 1.6, 13.6, (-1, 0, 0), .46)
put('exit', 4.9, 2.42, HZ0 + .06, 180, room='hall', col='none'); put('extinguisher', 7.2, 0, HZ0 + .25, 180, room='hall', col='none')
with at(0, F, 0): stains([(-5, 5, 15, 27)], 40, 141, .002, (.12, .6)); mess([(-5, 5, 15, 27)], 14)
lk = (XC, DK, 31); q = random.Random(81)
for x, z in ((-1.6, 15.2), (.6, 15.0), (4.9, 17.4), (-2.6, 17.2), (3.4, 17.8), (-3.2, 19.6), (3.6, 19.8), (-2.4, 21.4)): spot('tiers', x, F, z, q.uniform(-10, 10), 'stand', '', lk)
for x, z, ry in ((3.3, 15.5, 20), (4.0, 20.9, 20), (-4.0, 20.7, -20)): spot('tiers', x, F, z, ry, 'lean', '', lk)
for x in (-5.6, -3.2, -1.6, .2): spot('tiers', x, 0, DZ - .45, jit(6), 'lean', '', lk)
pit_spots(-4.2, 5.0, 22.6, 26.2, 20, F, lk); zone('pit', X0, X1, F - .2, CEI, 21.9, ED, 'hall'); zone('tiers', X0, X1, F - .2, CEI, HZ0, 21.9, 'hall')
crowd((-3.8, 4.8, 24.2, 27.0, F, True, 0), (-5.0, 5.4, 21.8, 24.2, F, False, .3), (2.8, 5.6, 15.0, 21.8, F, False, .5), (-3.6, -1.7, 14.6, 21.8, F, False, .5), (-6.0, .8, 11.4, 12.5, 0, False, .7)); Plan.site.update(crowdDoor=[4.9, 0, 11.6], echo='hall')
for z in (15.2, 20.0, 24.8):
    for x in (-2.6, 3.6): put(relit('batten_x', 'hall_work', 4200), x, CEI - .16, z, 90, room='hall', col='none')
    light('hall_work', 'point', XC, 3.0, z, 'hall_work', 5600, 4200, 11)
light('hall_work_s', 'spot', XC, 3.7, 20.4, 'hall_work', 11000, 4200, 14, (0, -1, .04), angle=154, inner=90, shadow=True)
for x, z, sh in ((-2.8, 12.0, 0), (2.4, 12.0, 0), (-3.4, 15.9, 1), (4.2, 18.2, 1), (-3.4, 21.6, 0), (4.2, 23.4, 0)): put('wooden_lantern_01', x, 2.62, z, 30 * x, .8, room='hall', col='none') if False else lamp('globe', x, 3.85, z, 'hall_house', 460, 2500, 6.5, drop=.55, shadow=bool(sh), s=.75)
for z in (15.8, 20.8, 24.2): light('sea', 'point', X0 + .9, 1.4, z, 'hall_house', 190, 6000, 4, colour=(.10, .55, 1))
light('sea', 'point', X1 - .9, 1.4, 20.8, 'hall_house', 190, 6000, 4, colour=(.10, .55, 1))
Plan.sees['foyer'] = ['hall']; Plan.sees['hall'] = ['foyer', 'wings', 'corridor_b']; Plan.sees['corridor'] = ['corridor_b', 'kitchen', 'resto']; Plan.sees['corridor_b'] = ['corridor', 'wings', 'stage']; Plan.sees['resto'] = ['corridor', 'kitchen']; Plan.sees['kitchen'] = ['corridor', 'resto']
for x, z, ry, p in ((5.3, 30.0, 262, 'stand'), (5.4, 32.4, 250, 'lean'), (6.6, 33.8, 235, 'stand'), (-4.5, 32.6, 100, 'stand'), (-5.6, 33.8, 110, 'lean'), (5.3, 34.4, 220, 'stand')): spot('wings', x, DK, z, ry, p, '', (XC, DK, 31))
zone('wings', X0, -3.7, F, CEI, ED, HZ1, 'hall'); zone('wings', 4.7, X1, F, CEI, ED, HZ1, 'hall')
with at(0, DK, 0): cases([('case_cube', -6.0, 30.2, 0, 2), ('case_cube', -6.0, 31.1, 0, 1), ('case_cube', 7.1, 35.1, 0, 1)], 'wings')
for x, z in ((6.2, 33.0), (-5.2, 32.2)): light('wing', 'point', x, 1.7, z, 'running', 100, 6000, 5, room='wings', colour=(.12, .25, 1)); light('wing_work', 'point', x, 2.7, z, 'stage_work', 1500, 4200, 6, room='wings')
for x, y, z, ry, p in ((6.2, 0, 14.4, 60, 'stand'), (6.4, 0, 15.7, 100, 'stand'), (6.8, -.5, 17.75, 180, 'stand'), (6.7, F, 20.2, 0, 'stand'), (9.0, 0, 13.2, 60, 'lean'), (9.4, 0, 16.4, 120, 'stand')): spot('stairs', x, y, z, ry, p)
zone('stairs', GX, X1, F - .1, 3.0, 13.2, 21.0, 'hall'); zone('stairs', 8.0, 10.8, -.2, 3.0, 12.4, 17.8, 'court'); print('hall'); redraw()
# ================================================================ crew only
view((11, 1.65, 19), (11, 1.2, 34), 14); St.room = 'corridor'
for z in (20.0, 24.4, 28.8, 33.6): lamp('bulkhead', 11.0, 2.695, z, 'corridor', 900, 2800, 5.5, shadow=z in (24.4, 33.6)) if False else (put(relit('bulkhead_x', 'corridor', 2800), 11.0, 2.695, z, 0, 1.1, room='corridor', col='none', rx=-90), light('corridor', 'point', 11.0, 2.3, z, 'corridor', 760, 2800, 5.5, shadow=z in (24.4, 33.6)))
put(relit('bulkhead_x', 'corridor', 2800), 9.25, 2.595, 31.1, 0, 1, room='corridor_b', col='none', rx=-90); light('corridor_b', 'point', 9.25, 2.2, 31.1, 'corridor', 420, 2800, 4, room='corridor_b')
with obj('handrope', col='none'): [tube('rope', [(10.36, 1.02 - .05 * 4 * t * (1 - t), a + (b - a) * t) for t in np.linspace(0, 1, 9)], .016, 7, 0) for a, b in ((25.2, 26.7), (26.7, 28.2), (28.2, 29.7))]; [lathe(BL, [(.03, 0), (.03, .01), (.012, .02), (.012, .06), (0, .065)], 10.30, 1.02, z, 12, 'x') for z in (25.2, 26.7, 28.2, 29.7)]
with obj('corsigns', col='none', shadow=False): sign('day', 11.694, 1.65, 23.4, (-1, 0, 0), .22); sign('wifi', 11.694, 1.65, 23.75, (-1, 0, 0), .22); sign('evac', 10.306, 1.65, 18.9, (1, 0, 0), .34); sign('stage_l', 11.694, 1.8, 30.4 + .7, (-1, 0, 0), .34); sign('equipage', 10.306, 1.75, 28.95, (1, 0, 0), .46); [sign('poster%d' % i, *p, .46, r) for i, p, r in ((5, (10.306, 1.75, 25.95, (1, 0, 0)), 1), (1, (10.306, 1.75, 33.6, (1, 0, 0)), -1), (3, (11.694, 1.65, 34.6, (-1, 0, 0)), 1))]
for x, z, ry, p in ((10.55, 19.3, 90, 'stand'), (11.45, 23.0, 270, 'lean'), (10.6, 27.4, 90, 'lean'), (11.45, 28.6, 270, 'lean'), (10.55, 33.2, 90, 'lean'), (11.0, 35.0, 180, 'stand')): spot('corridor', x, 0, z, ry, p)
St.room = 'office'
with on('office', 'S', 9.2): office_set(1.5, 83)
[spot('office', x, 0, z, r, 'stand') for x, z, r in ((8.75, 20.6, 170), (9.7, 20.05, 200))]; lamp('globe', 9.25, 2.595, 19.8, 'office', 1000, 2800, 4.5, drop=.3, shadow=True, s=.7)
St.room = 'kitchen'                                                              # the galley, with the quiche
with on('kitchen', 'N', 13.4): put('range', -.75, 0, -.42, 0, col='box'); put('kit_table', .42, 0, -.37, 0, (1.0, 1, 1), col='box'); things([('pan', -.9, -.35, 30)], .92); things([('tart', .2, -.40, 0), ('plates', .65, -.3, 0), ('bowls', .9, -.3, 0)], .91); spot('kitchen', -.75, 0, -1.08, 0, 'work', 'cook'); spot('kitchen', .35, 0, -1.02, 0, 'work', '')
with on('kitchen', 'S', 13.55): put('fridge_small', .55, 0, -.31, 0) if False else None
sign('quiche', 13.9, 1.45, 20.494, (0, 0, -1), .34, 2); lamp('panel', 13.3, 2.595, 19.3, 'kitchen', 1500, 3600, 5, shadow=True)
with obj('panrail', col='none'): tube(BL, [(12.3, 1.72, 20.42), (13.2, 1.72, 20.42)], .010, 8)
St.room = 'resto'
dining(13.55, 23.5, 90, 8, tw=2.7, table='wooden_table_02', chairs=['painted_wooden_chair_01', 'chair_cafe', 'dining_chair_02'], seed=91, ccol='none')
with on('resto', 'W', 24.1):
    with obj('teashelf'): box(NV, 0, 0, -.20, 1.6, .90, .36, .008); box('deckwood', 0, .90, -.20, 1.66, .03, .42, .004)
    things([('vintage_electric_kettle', -.55, -.2, 20), ('mugs', -.2, -.2, 0), ('mugs', .1, -.2, 90), ('wicker_basket_01', .5, -.2, 0)], .932); [spot('bar', x, 0, -.68, 0, 'stand' if i % 2 else 'lean', 'coffee beer water snack', (x, 1.2, 0)) for i, x in enumerate((-.6, -.2, .2, .6))]
zone('bar', 11.9, 12.75, -.1, 2.7, 23.2, 25.0, 'small'); [spot('resto', x, 0, z, r, 'stand', 'breakfast lunch dinner snack hang meeting') for x, z, r in ((12.5, 21.3, 40), (13.5, 21.2, 0), (14.2, 21.3, 330), (12.4, 25.3, 120), (13.5, 25.3, 180), (14.2, 25.35, 200))]
with obj('restowall', col='none', shadow=False): sign('menu', 12.5, 1.75, 20.706, (0, 0, 1), .5); sign('noeuds', 13.4, 1.75, 25.594, (0, 0, -1), .8); sign('cater', 14.0, 1.75, 20.706, (0, 0, 1), .001)
[lamp('globe', 13.4, 2.695, z, 'resto', 900, 2650, 5, drop=.45, shadow=z < 23, s=.85) for z in (22.6, 24.4)]
St.room = 'dressing'
sign('mural', 11.906, 1.42, 29.1, (1, 0, 0), 3.7)
with on('dressing', 'E', 28.5): sofa('sofa_03', 0, -.52, 0, 3)
with on('dressing', 'N', 13.3): mirror_table(0, 2.4, 2)
with on('dressing', 'S', 13.75): sofa('sofa_02', 0, -.44, 0, 2, s=.86)
with on('dressing', 'W', 30.45) if False else on('dressing', 'E', 30.0 + .55 - .0) if False else on('dressing', 'W', 27.55): None
put('wine_barrel_01', 12.95, 0, 27.95, 0, (.75, .55, .75), room='dressing', col='none'); coffee_mess(12.95, 27.95, size('wine_barrel_01')[1] * .55, 231, 4, .14)
with on('dressing', 'E', 26.75) if False else on('dressing', 'S', 12.4) if False else at(0, 0, 0): None
for x, z, ry, o in ((12.4, 27.2, 60, 'warmup stretch call_home'), (12.5, 29.0, 270, ''), (12.45, 29.9, 270, 'call_home'), (12.4, 28.3, 110, 'snack water beer coffee')): spot('dressing', x, 0, z, ry, 'stand', o)
lamp('globe', 13.2, 2.695, 28.4, 'dressing', 1300, 2600, 6, drop=.45, shadow=True)
St.room = 'dressing2'
with on('dressing2', 'E', 33.4): sofa('sofa_02', 0, -.44, 0, 2, 'dressing2')
with on('dressing2', 'N', 13.3): mirror_table(0, 2.0, 1, 'dressing2', kind='plain', lum=560, place='dressing2')
with on('dressing2', 'S', 13.5): hooks(0, 6, 1.7, .18, [('towel_hung', 1), ('shirt_grey', 3), ('towel_hung_b', 4)], BL)
put('fridge_small', 12.22, 0, 35.2, -90, room='dressing2'); put('life_jacket', 11.99, 1.25, 33.6, -90, .9, room='dressing2', col='none'); [spot('dressing2', x, 0, z, r, 'stand', o) for x, z, r, o in ((12.7, 34.5, 200, 'water beer'), (12.6, 33.3, 90, ''), (13.6, 32.2, 60, ''), (12.6, 32.4, 60, ''))]; lamp('globe', 13.2, 2.695, 33.4, 'dressing2', 1200, 2650, 5.5, drop=.45, shadow=True, s=.85)
St.room = 'wc_back'
with on('wc_back', 'W', 22.0): put('wc', 0, 0, -.34, 0, col='box'); spot('wc_back', 0, 0, -.98, 0, 'stand', 'toilet')
with on('wc_back', 'S', 9.55): put('sink', 0, .86, 0, 0, (.6, 1, .6)); put('tap', 0, .86, -.05, 0, (.8, .8, .8), col='none', kind='tap', args=dict(sound='tap', seconds=6, what='tap')); spot('wc_back', 0, 0, -.60, 0, 'stand', 'wash_face')
put(relit('bulkhead_x', 'wc_back', 3000), 9.3, 2.59, 22.0, 0, .9, room='wc_back', col='none', rx=-90); light('wc_back', 'point', 9.3, 2.2, 22.0, 'wc_back', 750, 3000, 4)
St.room = 'shower'
with on('shower', 'S', 9.0): shower_set(0, 1.05, .95, 'curtain', 'cloth_white')
with on('shower', 'N', 9.1): hooks(0, 5, 1.65, .2, [('towel_hung', 1), ('towel_hung_b', 3)], BL)
sign('hublot', 8.406, 1.32, 24.6, (1, 0, 0), .30); put(relit('bulkhead_x', 'shower', 3000), 9.25, 2.59, 24.2, 0, 1, room='shower', col='none', rx=-90); light('shower', 'point', 9.25, 2.2, 24.2, 'shower', 850, 3000, 4)
finish_site()
V_ = [((XC, 1.65, 12.2), (XC, .7, 32)), ((XC, DK + 1.65, 31.4), (.5, .8, 11)), ((4.8, F + 1.65, 25.4), (-6.0, .9, 14)), ((-4.6, F + 1.65, 25.6), (6.6, .5, 14)), ((2.6, 1.65, 6.9), (-1.6, 1.4, 11)), ((-2.4, 1.65, 7.2), (6.6, 1.3, 9.4)), ((-1.0, 1.65, 11.6), (5.6, .9, 14.4)), ((11.0, 1.65, 18.8), (11.0, 1.2, 34)), ((12.3, 1.65, 21.0), (14.0, .9, 25)), ((14.2, 1.65, 20.1 - .9), (12.4, 1.0, 20.4)), ((14.2, 1.65, 26.4), (12.0, 1.1, 30.6)), ((12.3, 1.65, 31.6), (14.3, .9, 35)), ((9.9, 1.65, 25.1), (8.4, 1.3, 23.2)), ((-5.6, 1.7, -2.5), (1.4, 3.4, 6)), ((21, 1.7, 7), (9, 2.6, 18)), ((-3.6, 1.65, 6.8), (-5.8, 1.1, 10.2)), ((6.7, 1.65, 13.2), (6.6, -.4, 24)), ((9.9, 1.65, 20.7), (9.0, 1.1, 18.5))]
shots('nancy', V_)
looks(*[(s, m, *V_[i]) for s, m, i in (('work', 690, 0), ('doors', 1160, 0), ('doors', 1160, 1), ('doors', 1160, 2), ('doors', 1160, 3), ('work', 690, 4), ('doors', 1160, 4), ('doors', 1160, 5), ('doors', 1160, 6), ('work', 690, 7), ('doors', 1160, 8), ('work', 690, 9), ('doors', 1160, 10), ('work', 690, 11), ('work', 690, 12), ('work', 690, 13), ('doors', 1200, 13), ('work', 690, 14), ('show', 1290, 1))])
