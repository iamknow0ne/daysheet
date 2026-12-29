"""EXIL, Göttingen: a student club in the cellar of a timbered house. Three aisles of brick vault you can touch with a guitar, pillars covered in stickers, one of them exactly in front of the stage; the bar is a niche dug under the yard. Backstage is above, on the ground floor: a kitchen, one crowded room, a landing with a sofa, a shower behind the boiler."""
F = -3.2; view((1.5, F + 1.65, 8), (1.5, F + 1.3, 24), 18); X0, X1 = -4.6, 7.6; BR, BD = 'brick_cellar', 'brick_cellar_dark'; CE = -.2; SPR, CRN = -.95, -.27; C1, C2 = -.6, 3.6; XC = 1.5; ZE = 21.3; WP = 'kalk'
mats(dict(kalk=_t('painted_plaster_wall', 3, (1.16, 1.12, 1.0), (0, .4)), kalk_ocker=_t('painted_plaster_wall', 3, (.98, .70, .36), (0, .4)), balken=_t('raw_plank_wall', 1.6, (.20, .13, .09), (0, .4)), keller=_t('concrete_floor_worn_001', 2.0, (.42, .38, .36), (.2, .95)), sockel=_t('concrete_wall_008', 1.8, (.58, .54, .48), (0, .3))))
room('hall', X0, X1, 7.0, 28.0, F, CE, dict(W=BR, E=BR, S=BR, N='blk_brick'), 'keller', None, None, None, .3, '', 'hall', ev=.05, top=True)
room('niche', 7.75, 9.95, 8.4, 14.6, F, -.7, BD, 'keller', None, None, None, .3, 'hallbar', 'hall', ev=.05, top=True)
room('wc_public', 2.2, 7.7, 3.4, 6.8, F, -.55, 'tile_white', 'tile_floor', 'charcoal', None, None, .5, 'wc_public', 'small', .3, 'p_green')
room('foyer', -4.7, 1.5, 3.3, 9.2, 0, 3.0, dict(W='p_ox', E='kalk_ocker', S=WP, N=WP), None, 'ceil_white', 'balken', None, .45, '', 'corridor', ev=.15)
room('resto', 1.65, 7.7, 3.3, 9.2, 0, 3.0, dict(W=WP, E='p_mint', S=WP, N='kalk_ocker'), 'tile_cement', 'ceil_white', 'balken', None, .55, 'resto', 'small', ev=.25)
room('office', -4.7, 2.45, 9.35, 12.3, 0, 2.8, WP, 'planks', 'ceil_white', 'balken', None, .55, 'office', 'small', .3)
room('dressing2', 2.6, 6.15, 9.35, 12.3, 0, 2.8, dict(W='p_teal', S=WP, N=WP, E=None), 'planks', 'ceil_white', 'balken', None, .5, 'dressing2', 'small', .2)
room('corridor', 6.15, 7.7, 9.35, 19.35, 0, 2.8, dict(W=WP, E=WP, S=WP, N=WP), 'lino_dark', 'ceil_white', 'balken', None, .5, 'corridor', 'corridor', ev=.2)
room('wc_back', 4.3, 6.0, 12.45, 13.8, 0, 2.6, 'tile_white', 'tile_floor', 'ceil_white', None, None, .6, 'wc_back', 'small', .8)
room('shower', 3.0, 6.0, 13.95, 16.6, 0, 2.8, dict(W='brick_cellar', E='tile_white', S='tile_white', N='tile_white'), 'tile_floor', 'ceil_white', None, None, .5, 'shower', 'small', .8)
room('dressing', .8, 6.0, 16.75, 22.3, 0, 2.8, dict(W='red_brick', E=WP, S='p_ox', N=WP), 'planks', 'ceil_white', 'balken', None, .42, 'dressing', 'small', .4, ev=.2)
room('stairs', 6.15, 7.7, 19.5, 25.6, F, 2.8, dict(W=WP, E=BR, S=WP, N=WP), None, 'ceil_white', None, None, .45, 'stairs', 'corridor', ev=.2)
panel(BR, 'x', 6.0, 20.4, 25.75, F, CE, -1, 'hall'); panel(BR, 'z', 20.4, 6.0, X1, F, CE, -1, 'hall'); panel(BR, 'z', 25.75, 6.0, X1, F, CE, 1, 'hall')
for c in (C1, C2):
    for s in (-1, 1): panel(BR, 'x', c + s * .28, 7.0, ZE, F, SPR + .02, s, 'hall', 'arcade')
    panel(BR, 'z', ZE, c - .28, c + .28, F, CE, 1, 'hall', 'arcade')
    for z in (8.75, 12.25, 15.75, 19.25): hole('x', c, z, 2.92, F, -1.02, 'hole', BR, .72, step='keller')
hole('z', 6.95, -3.86, 1.46, F, CE, 'hole', bare=True)
panel(BR, 'x', -3.0, 7.0, 9.3, F, SPR, 1, 'hall'); panel(BR, 'x', -3.12, 7.0, 9.3, F, SPR, -1, 'hall'); panel(BR, 'z', 9.3, -3.12, -3.0, F, SPR, 1, 'hall')
SK, FA = 'sockel', 'kalk'
outer('kalk_ocker', 'z', 3, -5, 8, .7, 3.3, -1, 'front'); outer(SK, 'z', 3, -5, 8, -.15, .7, -1, 'front'); outer(FA, 'x', 8, 3, 29, -.15, 9.5, 1, 'yard'); outer(FA, 'x', -5, 3, 29, -.15, 9.5, -1, 'yard'); outer(FA, 'z', 29, -5, 8, -.15, 9.5, 1, 'yard')
# ---- ways
door('public', 'z', 3.15, -2.0, 1.5, 2.3, 0, 'p_ox', double=True, into=-1, maker=pleaf, en='Exil', fr='Exil', trim='balken', room='outside', extra=lambda s, w, h: stick_wall((0, -.018), (s * w, -.018), .5, 1.9, 24, -s, seed=4, scr=4, clump=3))
door('load', 'x', 7.85, 20.05, 1.05, 2.15, 0, 'p_green', into=1, hinge=0, style='fire', back='p_cream', en='Load-in. Steep.', fr='Chargement. Raide.', trim='balken', room='outside', extra=lambda s, w, h: sign('step', s * w / 2, 1.5, .025, (0, 0, 1), .36, 2))
door('backstage', 'x', 7.85, 16.0, .92, 2.1, 0, 'p_ox', into=1, hinge=1, maker=pleaf, en='Artists', fr='Artistes', trim='balken', room='outside', extra=lambda s, w, h: sign('private', s * w / 2, 1.55, .022, (0, 0, 1), .28))
door('stairs', 'z', 19.425, 6.95, .92, 2.05, 0, 'p_cream', into=-1, hinge=0, style='port', en='Stage: down', fr='Scène : en bas', trim='balken', room='corridor', start=1, extra=lambda s, w, h: sign('stage_r', s * w / 2, 1.05, -.023, (0, 0, -1), .26))
hole('x', 6.075, 25.04, 1.0, F, F + 2.1, 'hole', BR, step='keller')
door('wc', 'z', 6.9, 4.6, .95, 2.05, F, 'p_green', into=-1, hinge=0, en='Toilets', fr='Toilettes', trim='balken', room='hall', extra=lambda s, w, h: (sign('wc', s * w / 2, 1.6, .023, (0, 0, 1), .38), stick_wall((0, .0235), (s * w, .0235), .3, 1.4, 30, s, seed=9, scr=8, clump=4)))
for z in (9.95, 13.05): hole('x', 7.675, z, 2.7, F, -1.05, 'hole', BR, .55, step='keller')
door('restof', 'x', 1.575, 7.9, .9, 2.05, 0, 'p_cream', into=1, hinge=1, start=1, en='Kitchen', fr='Cuisine', room='foyer', trim='balken', extra=lambda s, w, h: sign('private', s * w / 2, 1.6, -.023, (0, 0, -1), .28))
door('restoc', 'z', 9.275, 6.95, .9, 2.05, 0, 'p_cream', into=1, hinge=1, start=1, en='Backstage', fr='Coulisses', room='corridor', trim='balken')
door('office', 'z', 9.275, .6, .86, 2.05, 0, 'p_yellow', into=1, hinge=0, start=1, en='Production', fr='Production', room='foyer', trim='balken', extra=lambda s, w, h: sign('office', s * w / 2, 1.6, -.023, (0, 0, -1), .26)); door('office2', 'x', 2.525, 11.2, .84, 2.05, 0, 'p_yellow', into=-1, hinge=1, en='Production', fr='Production', room='dressing2', trim='balken')
def G_(item, k): return lambda s, w, h: (sign(item, s * w / 2, 1.62, -.023, (0, 0, -1), .27), stick_wall((0, -.0235), (s * w, -.0235), .3, 1.95, 22, -s, seed=k, scr=5, clump=3))
door('wc_back', 'x', 6.075, 13.1, .78, 2.05, 0, 'p_mint', into=-1, hinge=0, lock='wc_back', room='corridor', trim='balken', extra=G_('men', 51) if False else (lambda s, w, h: (paper('p_both', s * w / 2, 1.65, -.023, (0, 0, -1), .14, 0), stick_wall((0, -.0235), (s * w, -.0235), .3, 1.4, 16, -s, seed=51, scr=5, clump=3)))); door('shower', 'x', 6.075, 15.7, .82, 2.05, 0, 'p_mint', into=-1, hinge=1, lock='shower', room='corridor', trim='balken', extra=G_('shower', 52)); door('dressing', 'x', 6.075, 18.3, .88, 2.05, 0, 'p_ox', into=-1, hinge=1, lock='dressing', room='corridor', trim='balken', extra=G_('dress1', 53))
# ---- windows
for x in (-4.0, .45): window('z', 3.15, x, .95 if x < 0 else 1.2, 1.0, 2.5, 'p_white', 2, 3, 'glass_dirty', .6, sill=SK, reveal=WP, arch=.18)
for x in (3.2, 5.9): window('z', 3.15, x, 1.5, 1.0, 2.5, 'p_white', 2, 3, 'glass', .75, sill=SK, reveal=WP, arch=.18)
for z in (6.4, 11.2, 13.2): window('x', 7.85, z, 1.0, 1.05, 2.4, 'p_white', 2, 3, 'glass_dirty', .55, sill=SK, reveal=WP, arch=.12)
window('x', 7.85, 23.6, .9, .6, 1.8, 'p_white', 2, 2, 'glass_dirty', .5, sill=SK, reveal=BR)
JZ = 2.72
for f, y in enumerate((3.95, 6.95)):
    for i in range(6): x = -4.0 + i * 2.2; window('z', JZ, x, .92, y, y + 1.45, 'p_white', 2, 3, fake=True, blind='L.windows.2700' if (i * 3 + f) % 5 == 0 else 'curtain_cream' if (i + f) % 2 else None, sill='balken', reveal=FA)
for z in np.arange(5, 28, 3.8):
    for y in (4.0, 7.0): window('x', 8.0, z, .95, y, y + 1.4, 'p_white', 2, 3, fake=True, blind='L.windows.2700' if int(z * 7 + y) % 6 == 0 else 'curtain_cream' if int(z) % 2 else None, sill=SK, reveal=FA)
outer(FA, 'z', JZ, -5.15, 8.15, 3.3, 9.6, -1, 'jetty')
raise_walls(); trims(); windows(); print('walls'); redraw()
# ================================================================ the house: timber, crooked since 1540
St.room = 'outside'; pitched_roof((-5.15, 8.15, JZ, 29), 9.55, 15.6, 'tiles_red', .35, 'z', FA)
def timbering(ax, c, u0, u1, floors, s, wins, seed=1):
    """Beams on a plastered wall: sills, posts beside every window, rails between them, braces at the ends. wins: (middle, half width, sill, head) of each floor's windows."""
    q = random.Random(seed); P = (lambda u, y, d: (c + s * d, y, u)) if ax == 'x' else (lambda u, y, d: (u, y, c + s * d))
    for (y0, y1), row in zip(floors, wins):
        for y in (y0 + .1, y1 - .1): beam('balken', P(u0, y, .03), P(u1, y, .03), .10, .20, .008)
        us = sorted([u0 + .12, u1 - .12] + [w[0] + k * (w[1] + .10) for w in row for k in (-1, 1)]); us = [u for i, u in enumerate(us) if i == 0 or u - us[i - 1] > .16]
        for u in us: beam('balken', P(u + q.uniform(-.015, .015), y0, .035), P(u + q.uniform(-.02, .02), y1, .035), .10, .16, .008)
        for a, b in zip(us, us[1:]):
            w = next((w for w in row if a < w[0] < b), None)
            if w: [beam('balken', P(a, y, .03), P(b, y, .03), .09, .13, .006) for y in (w[2] - .12, w[3] + .08)]
            else: beam('balken', P(a, (y0 + y1) / 2, .03), P(b, (y0 + y1) / 2, .03), .09, .13, .006); (b - a > .8 and q.random() < .8) and beam('balken', P(a, y0 + .2, .022), P(b, (y0 + y1) / 2, .022), .07, .13, .006)
        for a, b in ((us[0], us[1]), (us[-1], us[-2])): beam('balken', P(a, y1 - .2, .026), P(b, y0 + .2, .026), .08, .15, .006)
with obj('fachwerk', room='outside', col='none'):
    timbering('z', JZ, -5.15, 8.15, ((3.3, 6.35), (6.45, 9.55)), -1, [[(-4.0 + i * 2.2, .46, y, y + 1.45) for i in range(6)] for y in (3.95, 6.95)], 3); timbering('x', 8.0, 3.0, 29, ((3.3, 6.35), (6.45, 9.5)), 1, [[(z, .475, y, y + 1.4) for z in np.arange(5, 28, 3.8)] for y in (4.0, 7.0)], 4)
    for x in np.arange(-5.0, 8.1, .55): box('balken', x, 3.12, 2.86, .16, .18, .34, .01); 
    for x in np.arange(-5.0, 8.1, .55): box('balken', x, 6.33, JZ - .06, .14, .14, .14, .01)
    for y, w in ((11.4, 4.6), (13.3, 2.4)): beam('balken', (1.5 - w, y, JZ - .03), (1.5 + w, y, JZ - .03), .1, .18)
    for x in (-2.6, -.6, 1.5, 3.6, 5.6): beam('balken', (x, 9.6, JZ - .035), (x, 9.6 + (15.4 - 9.6) * (1 - abs(x - 1.5) / 6.6), JZ - .035), .10, .17)
    [beam('balken', (1.5 + s * 6.4, 9.65, JZ - .05), (1.5, 15.45, JZ - .05), .14, .24) for s in (-1, 1)]
    quad(FA, (-5.15, 3.3, JZ), (8.15, 3.3, JZ), (8.15, 3.3, 3.0), (-5.15, 3.3, 3.0), (0, -1, 0)); [quad(FA, (x, 3.3, JZ), (x, 3.3, 3.0), (x, 9.6, 3.0), (x, 9.6, JZ), (s, 0, 0)) for x, s in ((-5.15, -1), (8.15, 1))]
    box(SK, 1.5, -.12, 2.95, 13.0, .82, .12, .01); [box(SK, x, -.12, 2.86, 1.0, .55, .12, .02) for x in (3.2, 5.9)]; [box('iron', x + dx, .02, 2.80, .02, .34, .02, .002) for x in (3.2, 5.9) for dx in (-.3, -.15, 0, .15, .3)]
    box('sockel', -2.0, -.13, 2.6, 2.0, .125, .8, .012); [tube('zinc', [(x, 9.4, JZ - .08), (x, 3.2, JZ - .08), (x, 2.9, 2.9), (x, 0, 2.9)], .045, 12, .1) for x in (-4.95, 7.95)]
with obj('schild', room='sign', col='none'):                                    # an iron arm over the lane
    tube('iron', [(-3.25, 3.55, JZ), (-3.25, 3.55, JZ - 1.35)], .022, 10); tube('iron', [(-3.25, 2.95, 2.95), (-3.25, 3.52, JZ - 1.0)], .014, 8); box('iron', -3.25, 2.62, JZ - .75, .06, .82, 1.0, .01); [tube('iron', [(-3.25, 3.42, JZ - .75 + d), (-3.25, 3.55, JZ - .75 + d)], .006, 6) for d in (-.4, .4)]
    for s in (-1, 1): sign('name', -3.25 + s * .031, 3.03, JZ - .75, (s, 0, 0), .84)
    with at(-2.0, 2.42, 2.95): letters('exil', 'typew', .30, 'L.sign.2700', .05, 'iron')
light('schild', 'point', -2.0, 2.7, 2.1, 'sign', 1100, 2700, 6, room='sign')
with obj('posterbox', room='outside', col='none'): box('balken', -.75, .95, 2.96, 1.15, 1.35, .06, .006); sign('poster3', -1.02, 1.62, 2.925, (0, 0, -1), .48, 1); sign('poster0', -.48, 1.6, 2.925, (0, 0, -1), .48, -1); sign('neigh', 1.55, 1.7, 2.995, (0, 0, -1), .4, 1)
with at(8.0, 2.75, 20.05, -90): walllamp('bulkhead', 0, 0, 'court', 3600, 3300, 9, out=.6)
with at(8.0, 2.5, 16.0, -90): walllamp('bulkhead', 0, 0, 'court', 1500, 2700, 6, out=.5)
with obj('yard_dress', room='outside', col='none'): sign('head', 8.004, 2.42, 19.0, (1, 0, 0), .001) if False else None; tube('zinc', [(8.08, 9.4, 28.6), (8.08, 0, 28.6)], .05, 12); [put_ for put_ in ()]; box('sockel', 8.2, -.13, 20.05, .5, .125, 1.5, .01); box('sockel', 8.2, -.13, 16.0, .5, .125, 1.3, .01)
print('house'); redraw()
# ================================================================ vaults
St.room = 'hall'
def rib(mat, z0, z1, a, b, ys, yc, d=.11):
    """A band of brick under a vault."""
    soffit(mat, 'z', z0, z1, a, b, ys - .001, yc - d, 14); p, q = curve(a, b, ys, yc, 14), curve(a, b, ys - .001, yc - d, 14)
    for z, s in ((z0, -1), (z1, 1)): [quad(mat, (*p[i], z), (*p[i + 1], z), (*q[i + 1], z), (*q[i], z), (0, 0, s)) for i in range(14)]
SPANS = ((X0, C1 - .28), (C1 + .28, C2 - .28), (C2 + .28, X1))
with obj('vault', room='hall', layer='Ground', col='none'):
    for a, b in SPANS:
        soffit(BR, 'z', 7.0, ZE, a, b, SPR, CRN, 14); arch_over(BR, 'z', ZE, 1, a, b, SPR, CRN, CE, 14); [rib(BR, z - .24, z + .24, a, b, SPR, CRN) for z in (10.5, 14.0, 17.5, 21.04)]
    zb = [ZE + .02 + i * 1.115 for i in range(7)]; [soffit(BR, 'x', X0, X1 if w > 25.6 else 6.0, u, w, CE - .20, CE - .05, 6) for u, w in zip(zb, zb[1:])]
    [soffit(BD, 'x', 7.75, 9.95, 8.4 + 3.1 * i, 11.5 + 3.1 * i, -1.35, -.72, 12) for i in range(2)]; [arch_over(BD, 'x', x, s, 8.4 + 3.1 * i, 11.5 + 3.1 * i, -1.35, -.72, -.7, 12) for i in range(2) for x, s in ((7.75, 1), (9.95, -1))][:0]
with obj('girders', col='none'):
    for z in zb: ibeam('iron', X0, z, X1 if z > 25.3 else 6.0, z, CE - .14, .24, .12)
    [ibeam('iron', x, ZE, x, 28, CE - .38, .28, .16) for x in (-3.6, 6.4)][:0]
with obj('pillarbase', col='none'):
    for c in (C1, C2):
        for z in (10.5, 14.0, 17.5, 21.01): box(SK, c, F, z, .68, .28, .70 if z < 20 else .68, .03); box(SK, c, -1.86, z, .66, .12, .68, .02)
print('vaults'); redraw()
with obj('pillarstickers', col='none', shadow=False):
    k = 0
    for c in (C1, C2):
        for z in (10.5, 14.0, 17.5, 21.01):
            for x, u0, u1, sd in ((c - .283, z - .27, z + .27, 1), (c + .283, z - .27, z + .27, -1)): stick_wall((x, u0), (x, u1), F + .3, F + 1.75, 20 if z > 15 else 12, sd, (.07, .15), seed=100 + k, scr=3, clump=3); k += 1
    for c in (C1, C2): stick_wall((c - .27, ZE + .003), (c + .27, ZE + .003), F + .3, F + 2.0, 26, 1, (.07, .16), seed=200 + k, scr=4, clump=3); k += 1
sign('pillar', C2, F + 1.62, ZE + .006, (0, 0, 1), .42, -2, .012); sign('head', -2.7, -1.30, 9.32, (0, 0, 1), .001) if False else None
with at(-3.84, 0, 4.72): stair(1.42, 17, .1882, .27, 'keller') if False else None
# the way down for the audience: it is a hole in the floor of the entrance
with obj('foyerfloor', room='foyer', layer='Ground'): plate('terrazzo', [(-4.7, 3.3), (1.5, 3.3), (1.5, 9.2), (-4.7, 9.2)], 0, True, [[(-4.62, 4.65), (-3.12, 4.65), (-3.12, 9.2 - .02), (-4.62, 9.2 - .02)]]); [quad(BR, (a[0], -.6, a[1]), (b[0], -.6, b[1]), (b[0], 0, b[1]), (a[0], 0, a[1]), n) for a, b, n in (((-3.12, 4.65), (-3.12, 9.18), (-1, 0, 0)), ((-4.62, 9.18), (-3.12, 9.18), (0, 0, -1)))]
with at(-3.87, F, 4.66 + 17 * .27, 180): stair(1.46, 17, .1882, .27, 'keller', side=BR, nose='tape_yellow', rails=(1,), rail='p_ox')
with obj('stairwell', room='hall', layer='Ground', col='mesh'): panel_ = [face(BR, 'x', -4.6, 4.65, 7.0, F, 0, 1), face(BR, 'x', -3.12, 4.65, 7.0, F, 0, -1), face(BR, 'z', 4.65, -4.6, -3.12, F, 0, 1)]; plate('keller', [(-4.6, 6.5), (-3.12, 6.5), (-3.12, 7.0), (-4.6, 7.0)], F)
railing('p_ox', [(-3.05, 4.6), (-3.05, 9.1)], 0, 1.02, 'bars', 1.5)
print('stairs'); redraw()
# ================================================================ stage
stage_set(XC, 22.2, 8.2, 5.6, .5, F, 2.12, CE - .12, mon=-1, pa=3.55, rear=27.62, stick=44, front='blk_ply', truss=8.6, legs=False, hoists=(-.4, .4), bright=.8)
with obj('wingdeck', room='wings', layer='Ground'): plate('blk_ply', [(X0, 22.4), (-2.6, 22.4), (-2.6, 28), (X0, 28)], F + .5); quad('blk_ply', (X0, F, 22.4), (-2.6, F, 22.4), (-2.6, F + .5, 22.4), (X0, F + .5, 22.4), (0, 0, -1))
with obj('wingstep', room='wings', layer='Ground'): box('blk_ply', 5.95, F, 26.9, .62, .25, 1.5, .01); box('blk_ply', -3.6, F, 22.2, 1.2, .25, .34, .01)
curtain('velvet', (X0 + .05, 22.45), (-3.0, 22.45), F + .52, CE - .5, .19, .05, 4, 6)
with obj('stagewall', col='none', shadow=False): stick_wall((X0 + .003, 22.6), (X0 + .003, 27.8), F + 1.0, F + 2.3, 40, -1, seed=61, scr=12, clump=5); stick_wall((5.998, 20.6), (5.998, 24.0), F + .6, F + 2.2, 50, 1, seed=62, scr=10, clump=5); sign('head', XC, -.78, 22.12, (0, 0, -1), .001) if False else None
with at(XC, F, 11.9): foh_set(2.8, 1.8, 0, None, rail=False)
with on('niche', 'E', 11.95):
    bar_set(4.9, 'wood_dark', 'wood_counter', back='crates', backmat='iron', fridge=False, pend='bulb', pendy=1.72, taps=2, workers=2, n=8, k=2300, seed=31, foot=None, panel='boards', h=1.1, gap=.92, deep=.5, lum=650)
    with obj('barnic', col='none'): sign('drinks', 2.35, 1.75, -.004, (0, 0, -1), .55); box('wood_dark', -.5, 1.62, -.14, 3.6, .035, .24, .004)
    with at(-.5, 0, -.14): 
        with obj('bottles', col='none'): rowof(['spirit', 'spirit2', 'spirit3', 'wine'], 3.3, 0, 1.655, .11, 5)
zone('hallbar', 3.9, 7.7, F - .1, -.4, 8.4, 14.7, 'hall')
with on('hall', 'S', -1.45): merch_set(2.5, tables=1, lampy=2.05)
light('merch2', 'point', -1.45, F + 1.9, 9.0, 'merch', 300, 3000, 4)
stains([(-4.2, 7.2, 9, 22)], 90, 11, F + .0015, (.15, .9)); mess([(-4.2, 7.2, 9, 22)], 34, y=F)
with obj('neonexil', room='hall', col='none'):
    with at(X0 + .06, F + 1.75, 12.25, -90): letters('exil', 'pacifico', .42, 'L.neon.3', .03, 'L.neon.3')
light('neonexil', 'point', X0 + .7, F + 1.8, 12.25, 'neon', 420, 5000, 5, room='hall', colour=(.2, 1, .5))
for z in (15.2, 17.6, 19.8): put('bench_wood', X0 + .24, F, z, 90, room='hall'); [spot('tiers', X0 + .26, F, z + d, 90, 'sit', '', (XC, F + 1.7, 24)) for d in (-.45, .45)]
lk = (XC, F + 1.7, 24); q = random.Random(4)
for x, z in ((-2.4, 10.2), (-3.2, 14.0), (-1.8, 16.2), (5.2, 15.4), (6.2, 17.0), (5.0, 18.6), (.6, 14.6), (2.6, 15.0), (6.4, 19.4), (-2.6, 19.0)): spot('tiers', x, F, z, q.uniform(-10, 10), 'stand', '', lk)
pit_spots(-3.4, 5.6, 16.4, 21.2, 20, F, lk); [s.update(p=[s['p'][0] + (.55 if min(abs(s['p'][0] - C1), abs(s['p'][0] - C2)) < .5 else 0), s['p'][1], s['p'][2]]) for s in St.extra['spots'] if s['place'] == 'pit']; zone('pit', X0, X1, F - .2, CE, 16.0, 22.2, 'hall'); zone('tiers', X0, X1, F - .2, CE, 7.0, 16.0, 'hall'); zone('tiers', X0, -2.4, F - .2, CE, 16, 21.5, 'hall'); zone('tiers', 4.0, X1, F - .2, CE, 16, 20.4, 'hall')
crowd((-3.2, 5.8, 19.0, 21.9, F, True, 0), (-4.0, -1.1, 14.4, 19.0, F, False, .35), (-.1, 3.1, 13.6, 19.0, F, False, .2), (4.1, 7.2, 14.8, 20.0, F, False, .5)); Plan.site.update(crowdDoor=[-3.8, F, 9.8], echo='low')
for a, b in SPANS:
    m = (a + b) / 2
    for z in (12.2, 15.8, 19.2): put(relit('batten_x', 'hall_work', 4000), m, CRN - .02, z, 90, room='hall', col='none')
for x, z in ((-2.7, 12.6), (1.5, 15.8), (5.7, 12.6), (-2.7, 18.6), (5.7, 18.4), (1.5, 20.2)): light('hall_work', 'point', x, -.72, z, 'hall_work', 2700, 4000, 7.5, shadow=(x, z) in ((1.5, 15.8),))
for x, z in ((-2.7, 10.6), (-2.7, 14.6), (-2.7, 18.4), (1.5, 9.2), (1.5, 14.2), (1.5, 17.6), (5.7, 9.4), (5.7, 16.6)): put(relit('bulb_x', 'hall_house', 2200), x, CRN - .03, z, 0, (1, .55, 1), room='hall', col='none'); light('house', 'point', x, -.78, z, 'hall_house', 420, 2200, 5.5, shadow=(x, z) in ((1.5, 14.2), (5.7, 9.4)))
put('exit', -3.8, F + 2.42, 9.2 - 2.15, 180, room='hall', col='none'); put('extinguisher', -2.6, F, 7.3, 180, room='hall', col='none')
for x, y, z, ry, p in ((-3.3, F + .5, 26.6, 100, 'lean'), (-3.4, F + .5, 25.4, 100, 'stand'), (6.75, F, 27.0, 250, 'stand'), (7.2, F, 26.3, 260, 'lean'), (6.8, F, 25.7, 240, 'stand')): spot('wings', x, y, z, ry, p, '', (XC, F + 1.7, 25))
zone('wings', X0, -2.6, F - .1, CE, 22.2, 28, 'hall'); zone('wings', 5.6, X1, F - .1, CE, 25.3, 28, 'hall')
with at(0, F, 0): cases([('case_cube', 7.25, 27.6, 0, 2)], 'wings'); things([('waterpack', 7.25, 27.6, 5, 1.45)], 0, room='wings')
with at(0, F + .5, 0): cases([('case_long', -3.9, 27.65, 0, 1), ('case_cube', -4.2, 23.0, 0, 1)], 'wings'); things([('towels', -3.9, 27.65, 0, .73)], 0, room='wings')
light('wing', 'point', -3.7, F + 2.2, 25.4, 'running', 80, 6000, 4, room='wings', colour=(.12, .25, 1)); light('wing', 'point', 6.8, F + 2.3, 26.8, 'running', 80, 6000, 4, room='wings', colour=(.12, .25, 1)); light('wing_work', 'point', 6.8, -.7, 26.8, 'stage_work', 900, 4300, 5, room='wings'); light('wing_work', 'point', -3.7, -.8, 25.6, 'stage_work', 900, 4300, 5, room='wings')
St.room = 'wc_public'
with on('wc_public', 'E', 5.1): [stall((i - 1) * .95, .95, 1.5, 'p_green', 1.95, 'wc_public', True, i == 1, 16, 110 + i, i == 2) for i in range(3)]
with on('wc_public', 'S', 4.2): basins(-.6, 2, .7, trough='steel')
with on('wc_public', 'W', 5.4): urinals(0, 2, .7)
for x in (3.4, 5.2): lamp('batten', x, -.555, 5.0, 'wc', 900, 3500, 4.5)
print('cellar'); redraw()
# ================================================================ the load-in stairs
St.room = 'stairs'
with obj('landing', layer='Ground'): plate('keller', [(6.15, 19.35), (7.86, 19.35), (7.86, 20.62), (6.15, 20.62)], 0); quad(BR, (6.15, F, 20.62), (7.7, F, 20.62), (7.7, 0, 20.62), (6.15, 0, 20.62), (0, 0, 1)); plate('keller', [(6.0, 24.0), (7.7, 24.0), (7.7, 25.6), (6.0, 25.6)], F)
with at(6.925, F, 20.62 + 16 * .242, 180): stair(1.5, 16, .2, .242, 'keller', side=BR, nose='tape_yellow', rails=(-1, 1), rail='p_ox')
with obj('stairtext', col='none', shadow=False): sign('step', 6.154, 1.55, 21.0, (1, 0, 0), .5, 1); sign('head', 6.925, 1.0, 25.595, (0, 0, -1), .7); stick_wall((6.153, 20.6), (6.153, 25.0), -1.2, 1.2, 60, -1, seed=65, scr=12, clump=8); stick_wall((7.698, 20.8), (7.698, 25.0), -2.2, -.2, 40, 1, seed=66, scr=10, clump=6)
with at(6.18, .9, 22.6, -90): walllamp('bulkhead', 0, 0, 'stairs', 1000, 3000, 6)
with at(7.68, F + 2.1, 24.4, 90): walllamp('bulkhead', 0, 0, 'stairs', 800, 3000, 5)
for x, y, z, ry, p in ((7.3, 0, 19.75, 200, 'stand'), (6.5, 0, 20.2, 90, 'lean'), (6.9, F, 24.8, 270, 'stand'), (7.3, F, 24.7, 270, 'lean')): spot('stairs', x, y, z, ry, p)
spot('stairs', 6.75, -5 * .2, 20.62 + 5 * .242 - .1, 0, 'sit')
# ================================================================ ground floor
view((-1.2, 1.65, 8.7), (-3.4, 1.2, 4), 17); St.room = 'foyer'
with on('foyer', 'E', 5.0): box_set('box', 1.5, 'small_wooden_table_01', z=-1.0) if False else box_set('box', 1.5)
sign('box', 1.494, 2.4, 5.0, (-1, 0, 0), .8); zone('box', -.3, 1.5, -.1, 2.7, 3.9, 6.2, 'small')
with on('foyer', 'N', -1.4): hooks(0, 12, 1.75, .16, [('shirt_grey', 2), ('shirt_plain', 5), ('shirt_grey', 8), ('tee3', 10)], 'balken'); sign('cloak', 0, 2.25, -.003, (0, 0, -1), .8)
def layers(r, side, u0, u1, y0, y1, n, seed, w=(.42, .56)):
    r = R_(r); q = random.Random(seed); c, nx = {'W': (r.x0, (1, 0, 0)), 'E': (r.x1, (-1, 0, 0)), 'S': (r.z0, (0, 0, 1)), 'N': (r.z1, (0, 0, -1))}[side]; f = (lambda u, y: (c, y, u)) if side in 'WE' else (lambda u, y: (u, y, c))
    with obj('layers', room=r.id, col='none', shadow=False): [sign('poster%d' % q.randint(0, 5), *f(q.uniform(u0 + .3, u1 - .3), q.uniform(y0 + .35, y1 - .35)), nx, q.uniform(*w), q.gauss(0, 3), .0015 + i * .0002) for i in range(n)]
layers('foyer', 'W', 3.4, 9.1, .9, 2.6, 26, 5); layers('foyer', 'E', 5.9, 7.3, .7, 2.6, 8, 6); sign('neigh', -2.0, 2.65, 3.304, (0, 0, 1), .5); [box('balken', x, 2.78, 6.25, .16, .22, 5.9, .01) for x in (-3.6, -1.9, -.2)]
for x, z in ((-1.4, 4.6), (-1.4, 7.6)): lamp('globe', x, 2.995, z, 'foyer', 1200, 2500, 5.5, drop=.95, shadow=z < 5)
guards(-2.0, 3.0, -1, 2.1); [s.update(p=[s['p'][0] + (.9 if s['p'][0] < -3 else 0), 0, s['p'][2]]) for s in St.extra['spots'] if s['place'] == 'door' and s['p'][2] > 3]; put('exit', -2.0, 2.62, 3.36, 180, room='foyer', col='none')
light('stairfoot', 'point', -3.85, -.4, 6.2, 'foyer', 700, 2500, 5, room='foyer')
# the kitchen where everybody eats
view((7.2, 1.65, 8.7), (2.4, .9, 4.4), 17); St.room = 'resto'
with on('resto', 'E', 5.7):
    kitchen_line(3.6, True, False, 8)
with on('resto', 'N', 4.4):
    with obj('counter'): box('balken', 0, 0, -.28, 2.9, .92, .52, .006); box('oak', 0, .92, -.29, 3.0, .04, .58, .008); [box('p_mint', -1.08 + i * .72, .1, -.545, .66, .74, .014, .004) for i in range(4)]
    things([('urn', -1.2, -.28, 0), ('mugs', -.8, -.28, 0), ('vintage_electric_kettle', -.3, -.28, 30), ('mugs', .1, -.28, 90), ('crate_yellow', .65, -.28, 0), ('bananas', 1.15, -.3, 10)], .96); [spot('bar', x, 0, -.9, 0, 'stand' if i % 2 else 'lean', 'coffee beer water snack', (x, 1.2, 0)) for i, x in enumerate((-1.1, -.4, .3, 1.0))]
    with obj('kitshelf', col='none'): box('oak', 0, 1.55, -.13, 2.6, .03, .24, .004); box('oak', 0, 1.9, -.13, 2.6, .03, .24, .004)
    things([('mugs', -1.0, -.13, 0, 1.58), ('mugs', -.7, -.13, 80, 1.58), ('bowls', -.2, -.13, 0, 1.58), ('jug_01', .2, -.13, 0, 1.58), ('plates', .7, -.13, 0, 1.58), ('pot_enamel_01', -.8, -.13, 0, 1.93), ('brass_pot_01', .1, -.13, 0, 1.93, .8), ('book_encyclopedia_set_01_2', .8, -.13, 0, 1.93)])
zone('bar', 2.7, 6.0, -.1, 3, 7.6, 9.2, 'small'); zone('kitchen', 6.3, 7.7, -.1, 3, 3.6, 7.6, 'small')
with at(3.55, 0, 5.6, 0):
    with obj('table', room='resto'): box('wood_counter', 0, .71, 0, 2.6, .05, .95, .008); [box('balken', sx * 1.05, 0, sz * .34, .09, .71, .09, .006) for sx in (-1, 1) for sz in (-1, 1)]
    q = random.Random(9); CH_ = ['chair_cafe', 'SchoolChair_01', 'WoodenChair_01', 'painted_wooden_chair_01', 'dining_chair_02', 'bistro_wood', 'chair_cafe3']
    CH_ = [c for c in CH_ if c != 'WoodenChair_01']
    for i in range(4):
        for s in (-1, 1): x = -.95 + i * .63; put(CH_[(i * 2 + (s > 0)) % len(CH_)], x, 0, s * .72, (180 if s < 0 else 0) + q.uniform(-12, 12), room='resto'); spot('resto', x, 0, s * .70, 0 if s < 0 else 180, 'sit')
    put('stockpot', 0, .76, 0, 20, room='resto', col='none'); [put(q.choice(['plate_used', 'bowls', 'pint', 'mug', 'beer', 'lemon', 'baguettes']), -1.15 + i * .2, .76, q.uniform(-.34, .34), q.uniform(0, 360), col='none', room='resto') for i in range(12) if abs(-1.15 + i * .2) > .3]
for i in range(6): spot('resto', 2.2 + i * .62, 0, 6.95 + .1 * (i % 2), 200, 'stand', 'breakfast lunch dinner coffee snack hang meeting')
with obj('restowall', col='none', shadow=False): sign('menu', 1.655, 1.75, 5.6, (1, 0, 0), .6); sign('wifi', 1.655, 1.7, 6.2, (1, 0, 0), .22); sign('day', 1.655, 1.7, 5.05, (1, 0, 0), .22); [sign('poster%d' % i, 1.655, 1.75, z, (1, 0, 0), .46, jit(2)) for i, z in ((2, 3.85), (4, 4.45))]
for x, z in ((3.5, 5.6), (5.4, 7.8)): lamp('shade', x, 2.995, z, 'resto', 1300, 2700, 6, drop=.8, shadow=x < 4)
St.room = 'office'
with on('office', 'N', -2.4): office_set(2.0, 1)
with on('office', 'W', 10.6): put('drawer_cabinet', 0, 0, -.28, 0, (.9, .8, .9)); things([('printer', -.2, -.28, 0), ('chargers', .3, -.28, 0)], 1.5)
with on('office', 'S', -2.2): put('sofa_02', 0, 0, -.45, 0, .85); 
with on('office', 'N', .6): put('foldtable', 0, 0, -.4, 0, (.8, 1, .8)); things([('binder_notebook', -.2, -.4, 5), ('medical_box', .35, -.38, 0)], .75); put('chair_cafe', 0, 0, -1.0, 170, col='none'); spot('office', 0, 0, -.98, 0, 'sit', 'laptop settle')
spot('office', -.6, 0, 10.5, 60, 'stand'); lamp('globe', -1.6, 2.795, 10.8, 'office', 1500, 3000, 6, drop=.9, s=.9, shadow=True)
St.room = 'dressing2'
with on('dressing2', 'W', 10.1): sofa('sofa_02', .35, -.45, 0, 2, 'dressing2', .92) if False else None
with on('dressing2', 'N', 4.5): sofa('sofa_03', 0, -.52, 0, 3, 'dressing2', .84)
with on('dressing2', 'S', 4.3): snack_table(0, 1.6, seed=61); put('mirror_bulbs', 1.2, .95, -.03, 0, .7, col='none')
put('GreenChair_01', 3.15, 0, 9.95, 215, .9, room='dressing2'); spot('dressing2', 3.2, 0, 10.0, 35, 'sit'); put('gallinera_table', 4.4, 0, 11.0, 5, .9, room='dressing2', col='none'); coffee_mess(4.4, 11.0, .44, 22, 4, .2); [spot('dressing2', x, 0, z, r, 'stand') for x, z, r in ((5.6, 10.9, 200), (5.7, 10.0, 230))]
lamp('bulb', 4.4, 2.795, 10.9, 'dressing2', 1200, 2600, 5.5, drop=.65, shadow=True); layers('dressing2', 'N', 2.7, 6.1, 1.2, 2.5, 7, 63); sign('dress2', 2.604, 1.6, 10.2, (1, 0, 0), .28)
St.room = 'corridor'
for z in (11.0, 14.4, 17.8): lamp('bulb', 6.95, 2.795, z, 'corridor', 800, 2700, 5, drop=.65, shadow=z == 14.4)
with obj('corwall', col='none', shadow=False): stick_wall((7.698, 9.5), (7.698, 19.2), .8, 2.3, 110, 1, seed=71, scr=16, clump=11, holes=[(6.1, 7.2, 0, 2.2), (1.2, 2.5, .9, 2.5), (3.2, 4.4, .9, 2.5)]); stick_wall((6.153, 12.4), (6.153, 19.3), .9, 2.4, 80, -1, seed=72, scr=12, clump=9, holes=[(.2, 1.2, 0, 2.2), (2.8, 3.8, 0, 2.2), (5.4, 6.5, 0, 2.2)]); sign('stage_r', 6.95, 2.35, 19.345, (0, 0, -1), .3); sign('evac', 7.696, 1.7, 18.6, (-1, 0, 0), .34)
for x, z, ry, p in ((7.4, 10.4, -90, 'lean'), (7.4, 12.2, -90, 'lean'), (6.45, 14.5, 90, 'lean'), (7.4, 14.8, -90, 'stand'), (6.45, 16.9, 90, 'lean'), (7.4, 17.6, -90, 'lean')): spot('corridor', x, 0, z, ry, p)
put('extinguisher', 7.5, 0, 19.0, 90, room='corridor', col='none')
St.room = 'wc_back'
with on('wc_back', 'W', 13.1): put('wc', 0, 0, -.34, 0, col='box'); spot('wc_back', 0, 0, -.95, 0, 'stand', 'toilet')
with on('wc_back', 'S', 5.4): put('sink', 0, .86, 0, 0, (.7, 1, .65)); put('tap', 0, .86, -.05, 0, (.85, .85, .85), col='none', kind='tap', args=dict(sound='tap', seconds=6, what='tap')); spot('wc_back', 0, 0, -.6, 0, 'stand', 'wash_face')
with obj('wcb', col='none', shadow=False): stick_wall((4.4, 13.798), (5.9, 13.798), .7, 2.3, 40, -1, seed=84, scr=22, clump=5)
lamp('bulb', 5.2, 2.595, 13.1, 'wc_back', 700, 2700, 3.5, drop=.6)
St.room = 'shower'                                                              # where the boiler lives
with on('shower', 'S', 4.6): shower_set(0, 1.0, .95, 'curtain', 'cloth_white')
with obj('kessel', col='box'): cyl('p_orange', 3.75, 0, 15.75, .52, 1.75, 30, .06)
with obj('kesselrohr', col='none'):
    cyl('galva', 3.75, 1.75, 15.75, .13, 1.05, 20); box('iron', 4.28, .35, 15.75, .06, .5, .42, .02); lathe('glass', [(0, 0), (.06, .01)], 4.32, 1.35, 15.75, 14, 'x'); cyl('p_white', 4.24, 1.28, 15.75, .07, .04, 18, .004, 'x'); [tube(m, [(3.4, .3 + i * .12, 16.2), (3.1, .3 + i * .12, 16.45), (3.1, 2.6, 16.45), (3.1, 2.6, 14.1 + i * .1), (5.8, 2.6, 14.1 + i * .1)], .032, 10, .08) for i, m in enumerate(('p_red', 'p_blue', 'brass'))]; box('iron', 3.1, .7, 14.6, .16, .5, .7, .02); [cyl('p_red', 3.2, .9 + i * .2, 14.4 + i * .2, .06, .02, 14, .004, 'x') for i in range(3)]
sign('boiler', 4.29, 1.05, 15.75, (1, 0, 0), .32, -3, .03)
with on('shower', 'E', 14.5): hooks(0, 4, 1.7, .2, [('towel_hung', 0), ('towel_hung_b', 2)], 'oak')
put('towels', 3.6, 1.76, 15.6, 30, room='shower', col='none'); lamp('bulkhead', 4.9, 2.75, 15.3, 'shower', 900, 2900, 4.5, light_=False) if False else lamp('batten', 4.9, 2.795, 15.2, 'shower', 1200, 3300, 4.5)
St.room = 'dressing'; view((5.5, 1.65, 17.2), (1.4, .8, 21.8), 16)
with on('dressing', 'N', 3.4): mirror_table(-.4, 3.0, 2)
with on('dressing', 'W', 19.2): sofa('sofa_03', 0, -.55, 0, 3, s=.86)
with on('dressing', 'S', 2.4): sofa('sofa_02', 0, -.48, 0, 2, s=.9)
with on('dressing', 'E', 20.6): snack_table(0, 2.0, seed=71); 
put('fridge_small', 5.7, 0, 19.35, 90, room='dressing') if False else None
sofa('ArmChair_01', 4.5, 17.35, 160, 1, s=.86); put('industrial_coffee_table', 2.9, 0, 19.0, 90, (1.1, .72, 1.1), room='dressing'); coffee_mess(2.9, 19.0, .455, 23, 9, .32)
with on('dressing', 'W', 21.3): rail_set(0, -.36, 9, 5) if False else None
things([('case_small', 5.5, 21.95, 20), ('coil', 3.9, 20.4, 0), ('bin', 1.05, 21.0, 0), ('crate_red', 1.1, 17.05, 90), ('crate_red', 1.1, 17.05, 85, .285), ('throw_pillows_01', 1.35, 18.55, -85, .36)], 0, room='dressing')
for x, z, ry, o in ((4.9, 20.9, 90, 'water beer snack coffee'), (4.9, 20.1, 90, 'snack water beer coffee'), (4.2, 18.9, 200, 'warmup stretch call_home'), (4.6, 19.5, 230, '')): spot('dressing', x, 0, z, ry, 'stand', o)
for x, z in ((2.8, 19.0), (4.6, 20.6)): put(relit('pendant_x', 'dressing', 2600), x, 1.9, z, 0, room='dressing', col='none'); light('dressing', 'point', x, 1.82, z, 'dressing', 1200, 2600, 5.5, shadow=x < 3)
with obj('drs', col='none', shadow=False): stick_wall((3.7, 16.752), (5.9, 16.752), .8, 2.5, 44, 1, seed=47, scr=9, clump=4); stick_wall((5.998, 16.9), (5.998, 17.8), .8, 2.3, 20, 1, seed=48, scr=4, clump=2); [sign('poster%d' % i, .806, y, z, (1, 0, 0), .5, r) for i, y, z, r in ((0, 1.9, 18.3, 2), (3, 1.95, 19.0, -1), (5, 1.9, 19.8, 1), (1, 1.95, 21.4, -2))]; sign('day2', 5.996, 1.7, 21.9, (-1, 0, 0), .21); [box('balken', 3.4, 2.62, z, 5.2, .18, .16, .008) for z in (18.2, 20.2)]
finish_site()
V_ = [((1.5, F + 1.65, 9.6), (1.5, F + 1.25, 24)), ((XC, F + 2.1, 26), (XC, F + 1.3, 8)), ((-3.6, F + 1.65, 10.2), (5.8, F + 1.2, 19)), ((3.0, F + 1.6, 15.4), (8.6, F + 1.2, 11.0)), ((5.6, F + 1.65, 18.8), (-3, F + 1.2, 22.5)), ((.8, 1.65, 8.6), (-3.6, .8, 4.2)), ((-3.85, 1.4, 4.3), (-3.4, F + .8, 9.4)), ((6.0, 1.65, 8.5), (2.6, .8, 4.2)), ((6.95, 1.65, 9.8), (6.95, 1.4, 19)), ((5.4, 1.65, 17.3), (1.6, .7, 21.6)), ((5.9, 1.65, 9.7), (3.0, .9, 11.8)), ((5.7, 1.65, 16.3), (3.4, 1.2, 14.6)), ((6.9, 1.5, 19.7), (6.9, F + .6, 25)), ((1.5, 1.7, -4.5), (1.5, 4.8, 3)), ((14, 1.7, 12), (8, 2.6, 19)), ((5.2, F + 1.65, 6.4), (3.0, F + 1.1, 3.6))]
shots('goettingen', V_)
looks(*[(s, m, *V_[i]) for s, m, i in (('work', 690, 0), ('doors', 1160, 0), ('show', 1290, 1), ('doors', 1160, 2), ('doors', 1160, 3), ('work', 690, 4), ('doors', 1160, 5), ('doors', 1160, 6), ('work', 690, 7), ('work', 690, 8), ('doors', 1160, 9), ('work', 690, 10), ('work', 690, 11), ('work', 690, 12), ('work', 690, 13), ('doors', 1200, 13), ('work', 690, 14), ('doors', 1160, 15))])
