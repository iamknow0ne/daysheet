"""Mama Roux's, Birmingham: a red brick stamping works, and inside it a street of New Orleans. Two rows of painted fronts with shutters, balconies of iron lace on both sides (one of them you can climb), a bar under each, a sky of small lamps, and at the back of the stage a house that leans. The outside does not warn you. Behind the painted houses is bare brick again: two rooms, a shower, a shower with a mop in it, and a tea urn the size of a man."""
view((.5, 1.65, 15), (.5, 2.2, 36), 18); X0, X1, HZ0, HZ1, XC, HY = -7.6, 8.6, 14.2, 39.6, .5, 6.6; ED, DK = 33.0, .9; BY, BW, BE = 3.0, -5.0, 6.5; RB, BK = 'red_brick', 'black_wall'
mats(dict(turq=_c((.045, .42, .40), (.2, .4)), turq2=_c((.10, .30, .42), (.2, .4)), rust=_c((.42, .12, .04), (.2, .4)), ochre=_c((.60, .34, .07), (.2, .4)), rosep=_c((.55, .20, .20), (.2, .4)), violet=_c((.20, .09, .27), (.2, .4)), mintp=_c((.30, .50, .36), (.2, .4)), deepg=_c((.03, .15, .08), (.25, .5)), lace=_c((.012, .022, .020), (.35, .6)), creamp=_c((.72, .62, .44), (.2, .4)), night=_c((.006, .009, .022), (0, .1)), gator=_t('leather_red_02', .5, (.10, .26, .07), (.2, .55)), blueslab=_t('concrete_wall_008', 1.6, (.50, .52, .60), (.1, .5)), crook=_t('raw_plank_wall', 1.8, (.30, .42, .46), (0, .3))))
# ---- plan: the works
CB = 'block_white'
room('foyer', -2.7, 3.2, 8.4, 13.8, 0, 3.3, dict(W=RB, E=RB, S=RB, N='turq'), 'conc_polish', 'charcoal', None, None, .4, '', 'corridor', ev=.12)
room('shop', X0, -2.9, 8.4, 13.8, 0, 3.3, dict(W=RB, E='ochre', S=RB, N='ochre'), 'conc_polish', 'charcoal', None, None, .36, '', 'small', ev=.1)
room('wc_public', 3.4, X1, 8.4, 13.8, 0, 3.0, dict(W='tile_white', E='tile_white', S='tile_white', N='mintp'), 'tile_floor', 'ceil_white', None, None, .52, 'wc_public', 'small', .3, 'deepg')
room('hall', X0, X1, HZ0, HZ1, 0, HY, dict(W=RB, E=RB, S=RB, N='blk_brick'), 'blueslab', None, None, None, .32, '', 'hall', ev=.05, top=True)
room('load', 9.4, 11.9, 24.4, 31.0, 0, 3.6, RB, 'conc_polish', 'boards_white', None, None, .5, 'stairs', 'corridor', ev=.15)
room('wc_back', 9.4, 11.9, 31.2, 32.7, 0, 2.7, dict(W=RB, E='p_white', S='p_white', N='tile_white'), 'tile_floor', 'ceil_white', None, None, .6, 'wc_back', 'small', .8)
room('office', 9.4, 11.9, 32.9, 34.9, 0, 2.7, dict(W=RB, E='p_white', S='p_white', N='p_white'), 'conc_polish', 'ceil_white', None, None, .58, 'office', 'small', .3, ev=.12)
room('corridor', 9.4, 11.9, 35.1, 36.7, 0, 3.4, dict(W=RB, E='p_white', S='p_white', N='p_white'), 'conc_polish', 'ceil_white', None, None, .5, 'corridor', 'corridor', ev=.12, name='corridor_b')
room('shower', 9.4, 11.9, 36.9, 38.15, 0, 2.6, 'tile_white', 'tile_floor', 'ceil_white', None, None, .62, 'shower', 'small', .8)
room('shower2', 9.4, 11.9, 38.35, HZ1, 0, 2.6, dict(W=RB, E='tile_white', S='tile_white', N='tile_white'), 'tile_floor', 'ceil_white', None, None, .55, 'shower', 'small', .8)
room('corridor', 12.1, 13.5, 24.4, HZ1, 0, 2.9, dict(W=RB, E=RB, S=RB, N='rust'), 'conc_polish', 'ceil_white', None, None, .5, 'corridor', 'corridor', ev=.15)
room('kitchen', 13.7, 16.6, 24.4, 26.9, 0, 2.9, dict(W='tile_white', E=RB, S='tile_white', N='tile_white'), 'tile_red', 'ceil_white', None, None, .6, 'kitchen', 'small', ev=.2)
room('resto', 13.7, 16.6, 27.1, 31.4, 0, 2.9, dict(W=RB, E=RB, S='mintp', N='mintp'), 'tile_red', 'boards_white', None, None, .52, 'resto', 'small', ev=.18)
room('dressing', 13.7, 16.6, 31.6, 36.0, 0, 2.9, RB, 'planks', 'boards_white', None, None, .45, 'dressing', 'small', .4, ev=.16)
room('dressing2', 13.7, 16.6, 36.2, HZ1, 0, 2.9, dict(W=RB, E=RB, S='violet', N=RB), 'planks', 'boards_white', None, None, .45, 'dressing2', 'small', .3, ev=.15)
for a in (('z', 8, -8, 9, -.15, 7.2, -1, 'front'), ('x', -8, 8, 40, -.15, 7.2, -1, 'side'), ('x', 9, 8, 24, -.15, 7.2, 1, 'side'), ('x', 9, 24, 40, 5.0, 7.2, 1, 'side'), ('z', 40, -8, 9, -.15, 7.2, 1, 'side')): outer(RB, *a)
for a in (('z', 24, 9, 17, -.15, 5.0, -1, 'annex'), ('x', 17, 24, 40, -.15, 5.0, 1, 'annex'), ('z', 40, 9, 17, -.15, 5.0, 1, 'annex')): outer(RB, *a)
def tag(item, side=1, w_=.28): return lambda s, w, h: sign(item, s * w / 2, 1.6, .023 * side, (0, 0, side), w_)
door('public', 'z', 8.2, 0, 1.9, 2.4, 0, 'dark_grey', double=True, into=-1, style='fire', back='turq', en="Mama Roux's", fr="Mama Roux's", trim='iron', room='outside')
hole('z', 14.0, .3, 2.6, 0, 2.7, 'hole', 'turq', arch=.6, step='blueslab'); hole('x', -2.8, 11.0, 2.2, 0, 2.4, 'hole', 'ochre', step='conc_polish')
door('wc', 'x', 3.3, 11.2, .95, 2.05, 0, 'deepg', into=1, hinge=1, en='Toilets', fr='Toilettes', trim='iron', room='foyer', extra=lambda s, w, h: sign('wc', s * w / 2, 1.58, -.022, (0, 0, -1), .4))
door('load', 'z', 24.2, 10.65, 2.0, 2.6, 0, 'deepg', double=True, into=1, maker=pleaf, back='iron', en='Load-in', fr='Chargement', trim='iron', room='outside')
door('loadin', 'x', 9.0, 27.6, 1.9, 2.4, 0, 'deepg', double=True, into=1, style='fire', back='turq', en='Stage', fr='Scène', trim='iron', room='load', start=1)
door('backstage', 'z', 24.2, 12.85, 1.0, 2.15, 0, 'rust', into=1, hinge=1, back='p_white', en='Artists', fr='Artistes', trim='iron', room='outside')
door('stage', 'x', 9.0, 35.9, 1.05, 2.1, DK, 'dark_grey', into=-1, hinge=1, style='fire', back='rust', en='Stage', fr='Scène', trim='iron', room='corridor_b', start=1)
hole('x', 12.0, 29.6, 1.2, 0, 2.2, 'hole', RB, step='conc_polish'); hole('x', 12.0, 35.9, 1.1, 0, 2.2, 'hole', RB, step='conc_polish'); hole('x', 13.6, 25.6, 1.0, 0, 2.2, 'hole', RB, step='tile_red'); hole('x', 13.6, 28.0, 1.2, 0, 2.2, 'hole', RB, step='tile_red'); hole('z', 27.0, 15.7, 1.3, 1.05, 2.0, 'hole', 'oak', step='oak')
for n_, c_, z_, it_, hi in (('dressing', 13.6, 32.4, 'dress1', 0), ('dressing2', 13.6, 37.0, 'dress2', 0)): door(n_, 'x', c_, z_, .88, 2.05, 0, 'turq' if n_ == 'dressing' else 'violet', into=1, hinge=hi, maker=pleaf, lock=n_, room='corridor', trim='iron', extra=tag(it_, -1))
door('wc_back', 'x', 12.0, 32.0, .82, 2.02, 0, 'p_white', into=-1, hinge=1, lock='wc_back', room='corridor', trim='iron', extra=lambda s, w, h: paper('p_both', s * w / 2, 1.6, .023, (0, 0, 1), .15, 0)); door('office', 'x', 12.0, 34.3, .84, 2.02, 0, 'p_white', into=-1, hinge=1, room='corridor', trim='iron', en='Production', fr='Production', start=1, extra=tag('office', 1))
door('shower', 'x', 12.0, 37.5, .82, 2.02, 0, 'p_white', into=-1, hinge=1, lock='shower', room='corridor', trim='iron', extra=tag('shower', 1)); door('shower2', 'x', 12.0, 39.0, .82, 2.02, 0, 'p_white', into=-1, hinge=1, lock='shower2', room='corridor', trim='iron', extra=tag('mop', 1, .34))
for x in (-6.2, -3.9, 4.6, 6.9): window('z', 8.2, x, 1.7, 1.5, 3.0, 'iron', 4, 3, 'glass_frost', .7, sill='blueslab', reveal=RB)
for x in (-6.2, -3.4, -.6, 2.2, 5.0, 7.6): window('z', 8.2, x, 1.9, 4.4, 6.4, 'iron', 4, 4, 'glass_dirty', .35 if x in (-3.4, 5.0) else 0, sill='blueslab', fake=True, arch=.18)
for z in (12, 16, 20): window('x', 8.8, z, 1.9, 4.2, 6.2, 'iron', 4, 4, 'glass_dirty', 0, sill='blueslab', fake=True, arch=.18)
for z, w in ((25.7, 1.3), (29.3, 1.6), (33.8, 1.4), (37.9, 1.3)): window('x', 16.8, z, w, 1.1, 2.4, 'iron', 3, 3, 'glass', .8, sill='blueslab', reveal=RB)
for x in (10.5, 15.4): window('z', 24.2, x, 1.5, 3.4, 4.4, 'iron', 3, 2, 'glass_dirty', .3, sill='blueslab', fake=True)
window('z', 24.2, 15.3, 1.3, 1.1, 2.4, 'iron', 3, 3, 'glass', .8, sill='blueslab', reveal='tile_white')
raise_walls(); trims(); windows(); print('walls'); redraw()
# ================================================================ outside: a factory that says nothing
for r, s in (((-8, .5, 8, 40), 0), ((.5, 9, 8, 40), 0)): pitched_roof(r, 7.2, 8.9, 'sheet_dark', .15, 'z', RB)
pitched_roof((9, 17, 24, 40), 5.0, 6.4, 'sheet_dark', .25, 'z', RB); St.room = 'outside'
with obj('front_dress', room='outside', col='none'):
    box('blueslab', .5, -.12, 7.95, 17.1, .72, .12, .01); box('blueslab', .5, 3.62, 7.95, 17.1, .20, .12, .01); [box(RB, x, -.12, 7.94, .52, 7.3, .14, .004) for x in (-7.75, -4.8 + .02, -2.0, .8, 3.6, 6.3, 8.75)]; box(RB, .5, 6.72, 7.92, 17.1, .12, .18, .003); box(RB, .5, 6.90, 7.88, 17.1, .30, .26, .003)
    ibeam('iron', -1.5, 7.92, 1.5, 7.92, 2.78, .26, .16); [box('p_yellow', s * 1.12, 0, 7.80, .16, .95, .16, .03) for s in (-1, 1)]; [tube('zinc', [(x, 7.0, 7.88), (x, 0, 7.88)], .055, 12) for x in (-7.35, 8.4)]; box('deepg', .5, 3.72, 7.90, 6.9, .62, .10, .012); [box('iron', .5 + s * 3.2, 3.80, 7.845, .05, .05, .02, .006) for s in (-1, 1)]
    box('iron', 6.9, .0, 7.93, .7, 1.4, .10, .006); [box('zinc', 5.7 + i * .12, 1.0, 7.90, .10, .5, .10, .01) for i in range(3)]; box('dark_grey', -5.6, .02, 7.6, 1.2, 1.1, .55, .03)
sign('works', .5, 4.03, 7.846, (0, 0, -1), 6.4, 0, .003)
with obj('name', room='sign', col='none'):
    with at(1.98, 2.02, 7.90): letters("Mama Roux's", 'pacifico' if False else 'abril', .17, 'L.neon.4', .02)
light('name', 'point', 2.1, 2.1, 7.5, 'sign', 130, 3000, 2.6, room='sign', colour=(1, .55, .12))
with at(0, 2.98, 7.9): walllamp('bulkhead', 0, 0, 'court', 900, 3000, 6, out=.45)
with at(10.65, 3.0, 24.0): walllamp('bulkhead', 0, 0, 'court', 3200, 3600, 9, out=.6)
with at(13.7, 2.55, 24.0): walllamp('bulkhead', 0, 0, 'court', 900, 2800, 6, out=.4)
with obj('annexdress', room='outside', col='none'): box('blueslab', 13, -.12, 23.95, 8.1, .5, .12, .01); ibeam('iron', 9.4, 23.93, 11.9, 23.93, 2.98, .26, .16); [box('p_yellow', x, 0, 23.78, .16, .95, .16, .03) for x in (9.45, 11.85)]; tube('zinc', [(16.85, 4.9, 23.9), (16.85, 0, 23.9)], .05, 12)
sign('loadsign', 11.98 + .02, 1.9, 23.985, (0, 0, -1), .26); print('outside'); redraw()
# ================================================================ the street
St.room = 'hall'; q = random.Random(44)
with obj('sky', layer='Ground', col='none'):
    plate('night', [(X0, HZ0), (X1, HZ0), (X1, HZ1), (X0, HZ1)], HY, False)
with obj('stars', col='none', shadow=False): [box(L('hall_house', 5200 if q.random() < .7 else 2600), q.uniform(X0 + .3, X1 - .3), HY - .018, q.uniform(HZ0 + .2, 32.4), .016, .016, .016, 0) for _ in range(170)]
with obj('steelsky', col='none'): [ibeam('night', X0, z, X1, z, HY - .02, .26, .14) for z in np.arange(17.0, 39, 3.6)]
def onwall(s, z, y=0, off=.14): return at((X0 + off) if s > 0 else (X1 - off), y, z, -90 if s > 0 else 90)      # local x runs along the wall, -z looks into the street
def shutters(m, w, h, y, turn=0):
    for s in (-1, 1):
        c = s * (w / 2 + w / 4 + .02); box(m, c, y, -.030, w / 2 - .02, h, .022, .002); [box(m, c, y + .06 + i * .085, -.047, w / 2 - .11, .055, .014, 0) for i in range(int((h - .1) / .085))]
def win(x, y, w, h, m, lit=0, frame='creamp', nx=2, ny=3, arch=False):
    box(L('windows', lit) if lit else 'void', x, y, -.010, w, h, .012, 0)
    with at(x, 0, 0): shutters(m, w, h, y)
    [box(frame, x + s * w / 2, y - .05, -.035, .07, h + .1, .06, .004) for s in (-1, 1)]; box(frame, x, y + h, -.045, w + .20, .11, .08, .006); box(frame, x, y - .08, -.055, w + .20, .07, .12, .006); [box(frame, x - w / 2 + w * i / nx, y, -.022, .028, h, .026, 0) for i in range(1, nx)]; [box(frame, x, y + h * i / ny, -.022, w, .026, .026, 0) for i in range(1, ny)]
def fdoor(x, w, h, m, frame='creamp', lit=2400):
    box(m, x, 0, -.022, w, h, .03, .003); [box(m, x + s * w / 4, .16, -.045, w / 2 - .13, h * .36, .016, .004) for s in (-1, 1)]; [box(L('windows', lit), x + s * w / 4, h * .48, -.041, w / 2 - .15, h * .42, .008, 0) for s in (-1, 1)]; [box(m, x + s * w / 4, h * .69, -.047, w / 2 - .15, .03, .012, 0) for s in (-1, 1)]; [box(frame, x + s * (w / 2 + .05), 0, -.04, .10, h + .45, .07, .005) for s in (-1, 1)]; box(frame, x, h, -.04, w + .2, .07, .07, .005); box(L('windows', lit), x, h + .07, -.02, w, .32, .012, 0); [box(frame, x + (i - 1) * w / 3, h + .07, -.03, .025, .32, .02, 0) for i in range(3)]; box(frame, x, h + .39, -.05, w + .30, .10, .10, .008); lathe('brass', [(0, -.02), (.022, 0), (0, .02)], x + .05, 1.02, -.07, 10, 'z')
def house(s, z0, z1, mat, shut, top, up, down=(), dado='blueslab', y0=0, corn='creamp'):
    """A painted front: up and down are what stands on the two floors, each (kind, place along the front, width, height, light)."""
    L_ = z1 - z0; sx = X0 + .07 if s > 0 else X1 - .07
    with obj('front', col='box'): box(mat, sx, y0, (z0 + z1) / 2, .14, top - y0, L_ - .01, .004)
    with obj('fronttrim', col='none', shadow=False):
        with onwall(s, (z0 + z1) / 2):
            box(corn, 0, top - .02, -.10, L_ + .04, .16, .34, .02); box(corn, 0, top - .34, -.03, L_, .12, .08, .008); n = max(3, int(L_ / .62)); [box(corn, -L_ / 2 + L_ * (i + .5) / n, top - .24, -.09, .09, .22, .20, .012) for i in range(n)]; [box(corn, e * (L_ / 2 - .09), y0, -.025, .16, top - y0 - .3, .06, .004) for e in (-1, 1)]; y0 or box(dado, 0, 0, -.02, L_, .42, .05, .004)
            for k, x, w, h, l in up: win(x, BY + (.12 if k == 'french' else .75), w, h, shut, l, corn)
            for k, x, w, h, l in down: fdoor(x, w, h, shut, corn, l or 2400) if k == 'door' else win(x, .72, w, h, shut, l, corn)
house(1, 15.6, 19.3, 'turq', 'rust', 6.0, (('french', -.95, .85, 2.1, 2400), ('french', .95, .85, 2.1, 0)), (('door', -.9, 1.0, 2.05, 2400), ('win', .95, .85, 1.55, 2200)))
house(1, 19.3, 25.5, 'ochre', 'deepg', 5.6, (('french', -2.1, .9, 1.95, 0), ('french', 0, .9, 1.95, 2300), ('french', 2.1, .9, 1.95, 2300)), y0=2.9)
house(1, 25.5, 28.9, 'rosep', 'turq2', 6.2, (('french', -.8, .85, 2.2, 2400), ('french', .8, .85, 2.2, 2400)), (('win', -.75, .8, 1.6, 0), ('door', .85, .95, 2.05, 2300)))
house(1, 28.9, 32.6, 'turq2', 'creamp', 5.7, (('win', 0, .95, 1.4, 2200),), (('win', -.9, .8, 1.5, 2400), ('win', .9, .8, 1.5, 0)))
house(-1, 14.4, 20.0, 'rust', 'turq', 5.8, (('french', -1.8, .9, 2.0, 2400), ('french', 0, .9, 2.0, 0), ('french', 1.8, .9, 2.0, 2300)), y0=2.9)
house(-1, 20.0, 23.4, 'mintp', 'rosep', 6.1, (('french', -.8, .85, 2.1, 0), ('french', .8, .85, 2.1, 2400)), (('door', -.85, .95, 2.05, 2300), ('win', .8, .8, 1.6, 2400)))
house(-1, 23.4, 26.5, 'violet', 'ochre', 5.6, (('french', 0, .95, 2.0, 2200),), (('win', -.7, .75, 1.55, 2200), ('win', .75, .75, 1.55, 0)))
print('fronts'); redraw()
def lace(n, w, h, y=0):
    """n motifs of iron lace, each w wide and h high, along local x."""
    for i in range(n):
        x = (i + .5) * w; tube('lace', [(x - w * .42, y + .03, 0), (x - w * .10, y + h * .20, 0), (x - w * .05, y + h * .48, 0), (x - w * .26, y + h * .62, 0), (x - w * .36, y + h * .46, 0), (x - w * .24, y + h * .36, 0)], .007, 5, .05); tube('lace', [(x + w * .42, y + .03, 0), (x + w * .10, y + h * .20, 0), (x + w * .05, y + h * .48, 0), (x + w * .26, y + h * .62, 0), (x + w * .36, y + h * .46, 0), (x + w * .24, y + h * .36, 0)], .007, 5, .05); tube('lace', [(x, y + h * .5, 0), (x - w * .20, y + h * .78, 0), (x, y + h - .03, 0), (x + w * .20, y + h * .78, 0), (x, y + h * .5, 0)], .006, 5, .04); lathe('lace', [(0, -.022), (.022, 0), (0, .022)], x, y + h * .5, 0, 7, 'z')
def gallery(s, z0, z1, xf, posts, real, zr=None):
    # zr: where the rail begins; before it the stair arrives
    """A balcony along the fronts: boards, posts, lace."""
    xw = X0 if s > 0 else X1; a, b = min(xw, xf), max(xw, xf); zr = z0 if zr is None else zr
    with obj('gallery', layer='Ground', col='mesh'): plate('planks', [(a, z0), (b, z0), (b, z1), (a, z1)], BY); plate('boards', [(a, z0), (b, z0), (b, z1), (a, z1)], BY - .16, False); quad('lace', (xf, BY - .16, z0), (xf, BY - .16, z1), (xf, BY, z1), (xf, BY, z0), (s, 0, 0)); [quad('lace', (a, BY - .16, z), (b, BY - .16, z), (b, BY, z), (a, BY, z), (0, 0, n)) for z, n in ((z0, -1), (z1, 1))]
    with obj('galleryposts', col='box'): [cyl('lace', xf - s * .06, 0, z, .045, BY - .1, 14, .003) for z in posts]
    with obj('gallerydress', col='none'):
        for z in posts: lathe('lace', [(.10, 0), (.10, .10), (.06, .16), (.05, .30)], xf - s * .06, 0, z, 14); lathe('lace', [(.05, 0), (.085, .06), (.085, .10), (.05, .12)], xf - s * .06, BY - .30, z, 14); [tube('lace', [(xf - s * .06, BY - .75, z), (xf - s * .06, BY - .55, z + k * .10), (xf - s * .06, BY - .24, z + k * .20), (xf - s * .06, BY - .20, z + k * .48)], .014, 7, .06) for k in (-1, 1)]
        with at(xf - s * .02, 0, zr, -90): n = round((z1 - zr) / .46); lace(n, (z1 - zr) / n, .84, BY + .08); m = round((z1 - zr) / .34); lace(m, (z1 - zr) / m, .30, BY - .46)
        [box('lace', xf - s * .02, y, (zr + z1) / 2, .035, .028, z1 - zr, .003) for y in (BY + .06, BY - .48)]; box('lace', xf - s * .02, BY + .94, (zr + z1) / 2, .06, .035, z1 - zr, .006)
        for z in np.arange(zr + .3, z1, .9):                                     # beads that somebody threw
            if q.random() < .75: c = q.choice(['violet', 'deepg', 'gilt', 'turq']); d = q.uniform(.18, .45); tube(c, [(xf - s * .02, BY + .97, z), (xf - s * .055, BY + .93 - d, z + .05), (xf - s * .03, BY + .90 - d * 1.1, z + .09), (xf - s * .055, BY + .93 - d, z + .13), (xf - s * .02, BY + .97, z + .17)], .008, 5, .04)
    with obj('galleryrail', col='mesh'): [tube('lace', [(xf - s * .03, BY + y, zr), (xf - s * .03, BY + y, z1)], .012, 6) for y in (.3, .62)]; [tube('lace', [(xf - s * .03, BY, z), (xf - s * .03, BY + .95, z)], .016, 6) for z in np.linspace(zr + .02, z1 - .02, 9)]; [railing('lace', [(a + .16, z), (b - .03, z)], BY, .97, 'bars', 1.2) for z in ((z1,) if real else (z0, z1))]
gallery(1, HZ0, 31.0, BW, (15.7, 19.3, 25.5, 28.2, 30.9), True, 15.56); gallery(-1, HZ0, 26.4, BE, (14.5, 20.0, 23.2, 26.3), False)
with at(-.80, 0, 14.86, -90): stair(1.22, 16, BY / 16, .2625, 'planks', side='crook', nose='brass', rails=(-1,), rail='lace')                    # up to the west balcony
with obj('stairgap', col='mesh'): railing('lace', [(BW + .04, 15.52), (BW + .04, 15.6)], BY, .97, 'bars', .3) if False else None
print('galleries'); redraw()
# ---- the lower bars, and what sits above one of them
with on('hall', 'W', 22.4): bar_set(5.2, 'deepg', 'timber', back='shelves', backmat='veneer_red', pend=None, taps=4, workers=3, n=8, k=2300, seed=163, foot='brass', panel='frames', h=1.1, lum=700)
with on('hall', 'E', 17.2): bar_set(3.9, 'turq', 'timber', back='shelves', backmat='veneer_red', pend=None, taps=1, workers=1, n=4, k=2300, seed=171, foot='brass', panel='boards', h=1.1, lum=600, fridge=False)
zone('hallbar', X0, -4.4, -.1, 2.9, 19.4, 25.4, 'hall'); zone('hallbar', 5.2, X1, -.1, 2.9, 14.9, 19.6, 'hall')
with onwall(1, 22.0, 2.10, .22):
    with obj('alligator', col='none'):                                           # stuffed, and holding his pint since the opening night
        lathe('gator', [(0, -.62), (.06, -.60), (.13, -.40), (.165, -.1), (.16, .15), (.11, .42), (.07, .75), (.035, 1.15), (0, 1.40)], 0, .16, 0, 14, 'x'); lathe('gator', [(0, 0), (.05, .01), (.075, .10), (.10, .30), (.12, .42)], -1.02, .19, 0, 12, 'x'); box('gator', -.92, .10, 0, .38, .035, .13, .015); [box('creamp', -1.05 + i * .045, .135, s * .055, .012, .03, .012, 0) for i in range(8) for s in (-1, 1)]; [lathe('gator', [(0, -.03), (.032, 0), (0, .03)], -.70, .30, s * .055, 9) for s in (-1, 1)]; [lathe('gilt', [(0, -.012), (.013, 0), (0, .012)], -.725, .31, s * .066, 8) for s in (-1, 1)]; [box('gator', -.5 + i * .11, .30 - abs(i - 5) * .008, 0, .05, .035, .02, .004) for i in range(14)]
        [tube('gator', [(x, .13, s * .10), (x - .05, .06, s * .22), (x - .10, .015, s * .24)], .032, 8, .04) for x in (-.36, .34) for s in (-1, 1)]; tube('gator', [(-.44, .20, -.12), (-.60, .22, -.24), (-.70, .30, -.26)], .030, 8, .05)
    put('pint', -.72, .30, -.27, 0, 1.1, col='none'); sign('gator', .75, .10, -.18, (0, 0, -1), .30)
def votive(x, y, z, c, n=3, lm=0):
    for i in range(n): u = x + (i - (n - 1) / 2) * .09; cyl(['rosep', 'deepg', 'violet', 'ochre', 'creamp'][(i + c) % 5], u, y, z + .03 * (i % 2), .027, .15 + .03 * (i % 2), 12, .003); lathe(L('hall_house', 1900), [(0, 0), (.006, .010), (0, .032)], u, y + .155 + .03 * (i % 2), z + .03 * (i % 2), 7)
with obj('candles', col='none', shadow=False):
    votive(-5.75, 1.11, 24.6, 0, 4); votive(-5.75, 1.11, 20.3, 2, 3); votive(6.75, 1.11, 18.7, 1, 3)
with onwall(-1, 21.75, 0, .14):                                                  # a small altar beside a door, for luck with the sound check
    with obj('altar', col='box'): box('violet', 1.45, 0, -.16, .62, .82, .30, .01); box('gilt', 1.45, .82, -.16, .70, .03, .36, .006)
    with obj('altartop', col='none', shadow=False): votive(1.35, .85, -.20, 0, 5); [tube(c, [(1.2 + i * .1, .86, -.34), (1.25 + i * .1, .62, -.345), (1.32 + i * .1, .86, -.34)], .007, 5, .04) for i, c in enumerate(('gilt', 'deepg', 'violet', 'turq'))]
    put('concrete_cat_statue', 1.62, .85, -.14, 10, .5, col='none'); sign('luck', 1.45, 1.45, -.004, (0, 0, -1), .36, 1)
for s, z, it in ((1, 19.3, 'rue1'), (-1, 23.4, 'rue2'), (1, 28.9, 'rue3')):
    with onwall(s, z, 0, .14): sign(it, .32, 2.42, -.004, (0, 0, -1), .62)
for s, z, y in ((1, 17.4, 2.3), (1, 27.2, 2.3), (-1, 21.7, 2.35), (-1, 24.95, 2.3), (1, 30.8, 2.3)):       # gaslight
    with onwall(s, z, y, .14): tube('lace', [(0, .10, 0), (0, .22, -.12), (0, .16, -.24)], .012, 7, .05); walllamp('globe', 0, -.02, 'hall_house', 380, 2150, 5, out=.24, z=-.24)
for i, z in enumerate((17.2, 20.6, 24.0)): festoon((BW + .02, BY + 1.0, z), (BE - .02, BY + 1.0, z + 1.4), 'hall_house', None, .55, 2250, 300 if i != 1 else 380, .55, 7)
festoon((BW + .02, BY + 1.0, 28.0), (X1 - .2, 4.6, 29.6), 'hall_house', None, .5, 2250, 320, .55, 7)
with obj('underlamps', col='none'): pass
for s, xs, zs in ((1, -5.6, (20.6, 22.4, 24.2)), (-1, 7.2, (16.2, 18.2))): [lamp('shade', xs, BY - .165, z, 'hallbar', 420, 2300, 4, drop=.35, shadow=False, s=.7) for z in zs]
print('street'); redraw()
# ================================================================ the stage, and the house that leans
stage_set(XC, ED, 8.8, 5.8, DK, 0, 3.4, HY - .05, mon=-1, pa=5.35, rear=38.75, stick=26, front='crook', truss=9.4, legs=True, back=False, bright=1.25); empty('Backdrop', XC, DK + 1.95, 38.71, 180); St.room = 'stage'
P_ = lambda x, y, z=0: (XC + x, DK + y, 39.0 + z)
with obj('leaning', col='none'):
    for poly, m in (([(-3.5, 0), (3.7, 0), (3.95, 3.25), (-3.85, 3.0)], 'crook'), ([(-3.7, 3.0), (3.8, 3.25), (3.2, 5.05), (-3.05, 4.75)], 'rust')): quad(m, *[P_(*p) for p in poly], (0, 0, -1), [(p[0], p[1]) for p in poly])
    quad('violet', P_(-3.4, 4.7, -.02), P_(3.5, 5.0, -.02), P_(1.2, 5.55, -.02), P_(-1.6, 5.5, -.02), (0, 0, -1)); beam('creamp', P_(-4.0, 3.0, -.10), P_(4.1, 3.26, -.10), .16, .20, .02); beam('creamp', P_(-3.3, 4.72, -.10), P_(3.5, 5.04, -.10), .18, .24, .02); [beam('creamp', P_(a, 0, -.04), P_(b, 3.05, -.04), .16, .08, .006) for a, b in ((-3.45, -3.75), (3.62, 3.88))]
    def tilt(pts, m, fr='creamp', sh='turq', lit=2300):                          # a window that has had a drink
        quad(L('windows', lit) if lit else 'void', *[P_(*p, -.012) for p in pts], (0, 0, -1)); [beam(fr, P_(*a, -.03), P_(*b, -.03), .07, .06, .006) for a, b in zip(pts, pts[1:] + pts[:1])]; mid = lambda a, b, t=.5: (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t); beam(fr, P_(*mid(pts[0], pts[1]), -.024), P_(*mid(pts[3], pts[2]), -.024), .03, .03, 0); beam(fr, P_(*mid(pts[0], pts[3]), -.024), P_(*mid(pts[1], pts[2]), -.024), .03, .03, 0)
        for a, b, s in ((pts[0], pts[3], -1), (pts[1], pts[2], 1)): c = [(a[0] + s * .07, a[1]), (a[0] + s * .47, a[1] + .06), (b[0] + s * .47, b[1] - .04), (b[0] + s * .07, b[1])]; quad(sh, *[P_(*p, -.03) for p in (c if s > 0 else [c[1], c[0], c[3], c[2]])], (0, 0, -1)); [beam(sh, P_(a[0] + s * .10, a[1] + (b[1] - a[1]) * t + .02, -.04), P_(a[0] + s * .44, a[1] + (b[1] - a[1]) * t + .05, -.04), .03, .02, 0) for t in np.linspace(.08, .92, 12)]
    tilt([(-2.7, .85), (-1.75, .80), (-1.85, 2.45), (-2.85, 2.35)], 0); tilt([(1.75, .80), (2.70, .90), (2.80, 2.50), (1.80, 2.55)], 0, lit=0); tilt([(-2.3, 3.45), (-1.5, 3.48), (-1.45, 4.45), (-2.25, 4.40)], 0, sh='deepg'); tilt([(-.35, 3.55), (.50, 3.60), (.45, 4.60), (-.32, 4.52)], 0, sh='deepg', lit=2200); tilt([(1.55, 3.62), (2.35, 3.68), (2.20, 4.66), (1.5, 4.60)], 0, sh='deepg')
    quad('deepg', *[P_(*p, -.014) for p in [(-.62, 0), (.52, 0), (.66, 2.38), (-.50, 2.30)]], (0, 0, -1)); [beam('creamp', P_(*a, -.03), P_(*b, -.03), .11, .08, .008) for a, b in (((-.68, 0), (-.56, 2.32)), ((.58, 0), (.72, 2.42)), ((-.62, 2.34), (.78, 2.44)))]; lathe('brass', [(0, -.02), (.028, 0), (0, .02)], *P_(.36, 1.05, -.05), 10, 'z')
sign('number', XC + .06, DK + 2.62, 38.985, (0, 0, -1), .26, 4)
with obj('wingdeck', room='wings', layer='Ground', col='mesh'):
    for a, b in ((X0, -3.9), (4.9, X1)): plate('blk_ply', [(a, ED), (b, ED), (b, HZ1), (a, HZ1)], DK); quad('blk_ply', (a, 0, ED + .02), (b, 0, ED + .02), (b, DK, ED + .02), (a, DK, ED + .02), (0, 0, -1))
    plate('blk_ply', [(-3.9, 38.78), (4.9, 38.78), (4.9, HZ1), (-3.9, HZ1)], DK)
with at(7.6, 0, ED - 3.1): ramp(1.6, DK, 3.1, 'blk_ply')
with at(-4.55 - 1.0, 0, ED - 5 * .28): stair(1.0, 5, DK / 5, .28, 'blk_ply', nose='alu', rails=(1,))
with obj('blacks', room='wings', col='none'): curtain('velvet', (-5.0, ED + .1), (-3.95, ED + .1), DK + .02, 5.4, .2, .055, 6, 8); curtain('velvet', (4.95, ED + .1), (6.7, ED + .1), DK + .02, 5.4, .2, .055, 6, 8); [tube('blk_metal', [(a, 5.43, ED + .1), (b, 5.43, ED + .1)], .022, 10) for a, b in ((X0, -3.9), (4.9, X1))]
for i in range(7): put('barrier', XC - 3.0 + i, 0, ED - 1.2, 0, room='hall')
with at(XC, 0, 22.4): foh_set(3.4, 2.0, .2, None)
zone('foh', -1.5, 2.5, -.1, 3.6, 21.0, 23.8, 'hall')
for i, (x, z) in enumerate(((-4.2, 17.6), (5.6, 21.6), (5.7, 25.0), (-4.2, 27.4))): put('barrel_table', x, 0, z, 0, room='hall'); put(['pint', 'beer', 'cup', 'pint'][i], x + .1, size('barrel_table')[1] + .002, z, 0, room='hall', col='none')
with at(0, 0, 0): stains([(-4.6, 6, 15, 31)], 60, 101, .002, (.15, .8)); mess([(-4.6, 6.0, 16, 31)], 22)
with obj('hallsigns', col='none', shadow=False): sign('hall', .3, 3.05, HZ0 + .006, (0, 0, 1), .001); sign('balc', -1.35, 1.75, HZ0 + .006, (0, 0, 1), .42); sign('ears', 3.0, 1.7, HZ0 + .006, (0, 0, 1), .5); [sign('poster%d' % i, x, 1.7, HZ0 + .006, (0, 0, 1), .5, r) for i, x, r in ((1, 2.2, 1), (4, 3.9, -1))]; sign('way', .3, 2.92, HZ0 + .006, (0, 0, 1), .6)
put('exit', 1.95, 2.75, HZ0 + .06, 180, room='hall', col='none'); put('extinguisher', 4.7, 0, HZ0 + .25, 180, room='hall', col='none')
lk = (XC, DK, 36); q = random.Random(17)
for x, z in ((2.4, 16.0), (4.2, 16.6), (-1.6, 17.2), (.6, 17.6), (-3.2, 19.0), (3.2, 19.2), (-3.4, 21.4), (4.4, 20.6), (-3.2, 23.6), (3.9, 23.2), (-2.4, 25.2), (4.2, 26.2)): spot('tiers', x, 0, z, q.uniform(-12, 12), 'stand', '', lk)
for x, z, ry in ((-3.6, 17.7, 25), (5.0, 21.7, -20), (5.1, 25.1, -22)): spot('tiers', x, 0, z, ry, 'lean', '', lk)
for z in (18.2, 21.4, 24.0, 27.0, 29.6): spot('tiers', BW - .42, BY, z, 40, 'lean', '', lk)
pit_spots(-4.0, 5.4, 26.8, 31.2, 20, 0, lk); zone('pit', BW, X1, -.2, HY, 26.5, ED, 'hall'); zone('pit', X0, BW, -.2, 2.9, 26.5, ED, 'hall'); zone('tiers', X0, X1, -.2, HY, HZ0, 26.5, 'hall'); zone('tiers', X0, BW, 2.9, HY, 26.5, 31.1, 'hall')
crowd((-3.8, 5.0, 28.6, 31.6, 0, True, 0), (-4.4, 5.8, 24.6, 28.6, 0, False, .3), (-4.4, -1.7, 17.6, 24.6, 0, False, .55), (2.7, 5.6, 17.4, 24.6, 0, False, .55), (X0 + .5, BW - .3, 16.4, 30.6, BY, False, .75)); Plan.site.update(crowdDoor=[.3, 0, 14.9], echo='hall')
for z in (18.8, 24.2, 29.6):
    for x in (-2.0, 3.6): put(relit('batten_x', 'hall_work', 4300), x, HY - .30, z, 90, room='hall', col='none')
    light('hall_work', 'point', .8, HY - .9, z, 'hall_work', 7600, 4300, 12)
light('hall_work_s', 'spot', XC, HY - .5, 24.4, 'hall_work', 14000, 4300, 15, (0, -1, .04), angle=150, inner=90, shadow=True); light('moon', 'spot', 5.2, HY - .4, 20.6, 'hall_house', 3400, 7600, 14, (-.45, -1, .30), angle=112, inner=40, shadow=True); light('bar1', 'point', -4.2, 3.9, 23.2, 'hall_house', 420, 2200, 6, shadow=True)
Plan.sees['foyer'] = ['hall', 'shop']; Plan.sees['shop'] = ['foyer']; Plan.sees['hall'] = ['foyer', 'wings', 'load']; Plan.sees['corridor'] = ['load', 'corridor_b', 'kitchen', 'resto']; Plan.sees['load'] = ['corridor', 'hall']; Plan.sees['corridor_b'] = ['corridor', 'wings']; Plan.sees['kitchen'] = ['resto', 'corridor']; Plan.sees['resto'] = ['kitchen', 'corridor']
for x, z, ry, p in ((5.5, 34.8, 262, 'stand'), (5.8, 36.6, 250, 'lean'), (7.4, 38.4, 235, 'stand'), (-4.6, 37.6, 100, 'stand'), (-6.2, 38.6, 110, 'lean'), (6.6, 37.8, 240, 'stand')): spot('wings', x, DK, z, ry, p, '', (XC, DK, 36))
zone('wings', X0, -3.9, -.1, HY, ED, HZ1, 'hall'); zone('wings', 4.9, X1, -.1, HY, ED, HZ1, 'hall')
with at(0, DK, 0): cases([('case_cube', -7.1, 34.4, 0, 2), ('case_cube', -7.1, 35.3, 0, 1), ('case_cube', 8.1, 39.1, 0, 2)], 'wings')
for x, z in ((6.9, 36.6), (-6.2, 36.6)): light('wing', 'point', x, 2.9, z, 'running', 110, 6000, 5.5, room='wings', colour=(.12, .25, 1)); light('wing_work', 'point', x, 4.6, z, 'stage_work', 1700, 4200, 7, room='wings')
print('stage'); redraw()
# ================================================================ foyer: still a factory
view((0, 1.65, 9), (0, 1.4, 14), 12); St.room = 'foyer'
with on('foyer', 'E', 9.5): box_set('box', 1.5, z=-.95)
zone('box', 1.2, 3.2, -.1, 3.2, 8.4, 10.6, 'small'); sign('box', 3.194, 2.35, 9.5, (-1, 0, 0), .8)
with obj('foyersigns', col='none', shadow=False): sign('safety', -2.694, 1.9, 9.4, (1, 0, 0), .5); sign('evac', -2.694, 1.6, 12.8, (1, 0, 0), .34); sign('shoes', 2.6, 1.8, 13.794, (0, 0, -1), .42, 2); sign('gumbo', -1.9, 1.75, 13.794, (0, 0, -1), .52, -1)
put('exit', 0, 2.62, 8.46, 180, room='foyer', col='none'); put('extinguisher', -2.45, 0, 13.2, -90, room='foyer', col='none'); guards(0, 8.0, -1, 2.6); put('metal_tool_chest', -2.35, 0, 8.75, -90, .9, room='foyer')
for z in (9.8, 12.4): lamp('batten', .2, 3.295, z, 'foyer', 1300, 3600, 6, shadow=z > 12)
St.room = 'shop'
with on('shop', 'W', 11.1): merch_set(4.0, lampy=2.3)
with on('shop', 'S', -5.2): put('number_rail', 0, 0, -.40, 0, .85, col='box'); [put(k, -.6 + j * .24, 1.31, -.44, 90 + jit(5), (.9, 1.0, 1.5), col='none') for j, k in enumerate(('shirt_grey', 'shirt_plain', 'tee3', 'shirt_grey'))]
sign('cloak', -5.2, 2.05 + .9, 8.406, (0, 0, 1), .8); lamp('shade', -4.6, 3.295, 11.6, 'foyer', 1000, 2700, 6, drop=.7, shadow=True)
St.room = 'wc_public'
with on('wc_public', 'E', 11.0): [stall((i - 2) * .98, .98, 1.5, 'deepg', 2.0, 'wc_public', True, i == 3, 6, 1410 + i, i == 4) for i in range(5)]
with on('wc_public', 'S', 5.2): basins(0, 3, .7)
with on('wc_public', 'N', 5.3): urinals(0, 3, .72)
for z in (9.8, 12.4): put(relit('panel_x', 'wc', 3600), 5.4, 2.995, z, 0, 1, room='wc_public', col='none'); light('wc', 'point', 5.4, 2.5, z, 'wc', 1300, 3600, 5.5)
print('foyer'); redraw()
# ================================================================ behind the painted houses
view((12.8, 1.65, 25), (12.8, 1.3, 38), 16); St.room = 'load'
for z in (26.0, 29.4): lamp('batten', 10.65, 3.595, z, 'stairs', 2300, 4000, 7, shadow=z < 27)
cases([('case_long', 9.82, 30.2, 90, 2), ('case_low', 11.45, 25.6, 90, 2)], 'load'); put('trolley', 11.4, 0, 27.3, 90, room='load'); put('covered_car', 0, 0, 0, 0) if False else None
with obj('backfronts', col='none'):                                              # the fronts seen from behind: timber, paint pots, a street sign face down
    [beam('timber', (9.46, .05, z), (9.46, 3.4, z), .07, .10, .004) for z in (24.9, 26.2)]; [beam('timber', (9.46, y, 24.9), (9.46, y, 26.2), .07, .10, .004) for y in (.6, 2.0, 3.3)]
[spot('stairs', x, 0, z, r, p) for x, z, r, p in ((10.4, 25.2, 20, 'stand'), (11.5, 28.6, 270, 'lean'), (10.4, 28.8, 200, 'stand'), (8.0, 28.4, 330, 'stand'), (6.4, 27.8, 60, 'stand'), (10.0, 23.0, 150, 'stand'))]; zone('stairs', X1 - 2.6, X1, -.1, 2.9, 26.5, 29.4, 'hall'); zone('stairs', 9.0, 12.0, -.2, 3.4, 21.8, 24.3, 'court')
St.room = 'corridor'
for z in (25.6, 29.6, 33.6, 37.6): lamp('bulb', 12.8, 2.895, z, 'corridor', 800, 2700, 5.5, drop=.35, shadow=z in (29.6, 37.6))
with obj('corsigns', col='none', shadow=False): sign('day', 12.106, 1.65, 26.0, (1, 0, 0), .22); sign('wifi', 12.106, 1.65, 26.4, (1, 0, 0), .22); sign('evac', 13.494, 1.65, 24.8, (-1, 0, 0), .001); sign('stage_l', 13.494, 1.8, 35.9, (-1, 0, 0), .34); [sign('poster%d' % i, *p, .48, r) for i, p, r in ((3, (13.494, 1.65, 29.9), 1), (0, (13.494, 1.65, 30.5), -1), (5, (12.106, 1.65, 30.9), 1))] if False else [sign('poster%d' % i, x, 1.65, z, (s, 0, 0), .48, r) for i, x, z, s, r in ((3, 13.494, 29.9, -1, 1), (0, 13.494, 30.5, -1, -1), (5, 12.106, 27.6, 1, 1))]; sign('bricks', 12.8, 1.7, HZ1 - .006, (0, 0, -1), .5)
for x, z, ry, p in ((12.35, 26.8, 90, 'lean'), (13.25, 29.2, 270, 'lean'), (12.35, 31.0, 90, 'lean'), (13.25, 34.0, 270, 'lean'), (12.4, 38.2, 90, 'stand'), (12.8, 24.95, 0, 'stand')): spot('corridor', x, 0, z, ry, p)
with at(11.55, 0, 35.9, -90): stair(1.5, 5, DK / 5, .26, 'conc_polish', side=RB, nose='tape_yellow', rails=(1,), rail='p_yellow')
with obj('stagelanding', room='corridor_b', layer='Ground', col='mesh'): plate('conc_polish', [(9.4, 35.1), (10.26, 35.1), (10.26, 36.7), (9.4, 36.7)], DK)
put(relit('bulkhead_x', 'corridor', 2800), 10.65, 3.395, 35.9, 0, 1.1, room='corridor_b', col='none', rx=-90); light('corridor_b', 'point', 10.65, 2.7, 35.9, 'corridor', 700, 2800, 5, room='corridor_b')
St.room = 'office'
with on('office', 'W', 33.9): office_set(1.6, 41)
[spot('office', x, 0, z, r, 'stand') for x, z, r in ((11.2, 33.3, 270), (11.0, 34.6, 240))]; lamp('panel', 10.6, 2.695, 33.9, 'office', 1200, 3500, 4.5, shadow=True)
St.room = 'kitchen'
with on('kitchen', 'S', 15.6): put('range', -.75, 0, -.42, 0, col='box'); put('kit_table', .25, 0, -.37, 0, (.75, 1, 1), col='box'); things([('stockpot', -.9, -.35, 0), ('pan', -.55, -.5, 30)], .92); things([('wooden_cutting_board', .1, -.42, 5), ('yellow_onion', .2, -.4, 0), ('plates', .55, -.3, 0)], .91); spot('kitchen', -.75, 0, -1.12, 0, 'work', 'cook'); spot('kitchen', .3, 0, -1.05, 0, 'work', '')
with on('kitchen', 'N', 14.35):                                                  # the urn
    with obj('bertha', col='box'): cyl('steel', 0, .22, -.44, .36, 1.35, 34, .01); cyl('chrome', 0, 1.57, -.44, .375, .05, 34, .012); lathe('chrome', [(.36, 0), (.30, .10), (.12, .17), (.05, .18), (.05, .22), (0, .23)], 0, 1.62, -.44, 30); cyl('blk_metal', 0, 0, -.44, .30, .22, 26, .004); cyl('chrome', 0, .60, -.44, .368, .03, 34, .003); cyl('chrome', 0, 1.20, -.44, .368, .03, 34, .003)
    with obj('berthatap', col='none'): tube('chrome', [(0, .82, -.79), (0, .82, -.90), (0, .74, -.92)], .016, 10, .03); box('blk_metal', 0, .84, -.87, .012, .09, .03, .003); tube('glass_frost', [(.15, .95, -.79), (.15, 1.45, -.79)], .010, 8); box('L.gear.1', -.14, 1.02, -.785, .03, .03, .012, .003); box('blk_metal', 0, .42, -.92, .34, .02, .26, .003); [box('blk_metal', s * .15, .22, -.88, .02, .20, .02, 0) for s in (-1, 1)]
    put('mug', .04, .44, -.92, 40, col='none'); sign('bertha', 0, 1.38, -.812, (0, 0, -1), .30, 0, .02)
spot('bar', 14.0, 0, 25.45, 20, 'stand', 'coffee water', (14.35, 1.1, 26.4)); spot('bar', 14.7, 0, 25.5, 350, 'stand', 'coffee water', (14.35, 1.1, 26.4)); put(relit('panel_x', 'kitchen', 3600), 15.1, 2.895, 25.7, 0, 1, room='kitchen', col='none'); light('kitchen', 'point', 15.1, 2.4, 25.7, 'kitchen', 1500, 3600, 5, shadow=True); zone('bar', 13.7, 15.0, -.1, 2.9, 25.0, 26.9, 'small')
St.room = 'resto'
dining(15.12, 29.55, 90, 8, tw=2.6, table='wooden_table_02', chairs=['painted_wooden_chair_01', 'chair_cafe', 'chair_cafe2', 'dining_chair_02'], seed=51, ccol='none')
with on('resto', 'S', 14.45):
    with obj('teatable'): box('oak', 0, 0, -.22, 1.1, .90, .40, .008); box('marble', 0, .90, -.23, 1.16, .035, .46, .006)
    things([('mugs', -.35, -.22, 0), ('mugs', -.05, -.24, 90), ('wicker_basket_01', .35, -.22, 0)], .937)
[spot('bar', x, 0, 27.95, 180, 'stand', 'coffee beer water snack', (x, 1.1, 27.3)) for x in (14.2, 14.75)]; zone('bar', 13.7, 15.05, -.1, 2.9, 27.1, 28.2, 'small')
[spot('resto', x, 0, z, r, 'stand', 'breakfast lunch dinner snack hang meeting') for x, z, r in ((14.0, 28.9, 80), (14.0, 29.7, 90), (14.0, 30.5, 100), (14.05, 31.1, 120), (14.6, 28.0, 60), (13.95, 28.35, 80))]
with obj('restowall', col='none', shadow=False): sign('menu', 14.3, 1.75, 31.394, (0, 0, -1), .5); sign('cater', 15.0, 2.35, 27.106, (0, 0, 1), .001); sign('gumbo', 15.6, 1.8, 31.394, (0, 0, -1), .44, 1)
[lamp('shade', 15.15, 2.895, z, 'resto', 1000, 2550, 5, drop=.75, shadow=z < 29, s=.95) for z in (28.7, 30.3)]
St.room = 'dressing'
with on('dressing', 'E', 33.65): sofa('sofa_03', 0, -.52, 0, 3, s=.9)
with on('dressing', 'N', 15.1): mirror_table(0, 2.6, 2)
with on('dressing', 'S', 15.5): sofa('sofa_02', 0, -.44, 0, 2, s=.88)
put('gallinera_table', 15.1, 0, 33.2, 0, .8, room='dressing', col='none'); coffee_mess(15.1, 33.2, .39, 181, 4, .18)
with on('dressing', 'W', 34.0): snack_table(0, 1.0, seed=83)
for x, z, ry, o in ((14.7, 33.8, -90, 'snack water beer coffee'), (14.7, 34.25, -90, 'water beer snack coffee'), (14.15, 33.0, 60, 'warmup stretch call_home'), (15.3, 34.4, 200, '')): spot('dressing', x, 0, z, ry, 'stand', o)
lamp('shade', 15.0, 2.895, 33.7, 'dressing', 1300, 2550, 6, drop=.6, shadow=True)
St.room = 'dressing2'
with on('dressing2', 'E', 38.6): sofa('sofa_02', 0, -.44, 0, 2, 'dressing2', .92)
with on('dressing2', 'S', 15.6): mirror_table(0, 1.7, 1, 'dressing2', kind='plain', lum=500, place='dressing2')
with on('dressing2', 'N', 14.9): hooks(0, 6, 1.7, .18, [('towel_hung', 1), ('shirt_grey', 3), ('towel_hung_b', 4)], 'timber_dark')
put('fridge_small', 13.98 + .04, 0, 39.2, -90, room='dressing2'); [spot('dressing2', x, 0, z, r, 'stand', o) for x, z, r, o in ((14.65, 39.1, 270, 'water beer'), (14.5, 37.9, 90, ''), (14.4, 37.0, 60, ''), (15.3, 38.0, 140, ''))]; lamp('shade', 15.0, 2.895, 38.0, 'dressing2', 1100, 2600, 5.5, drop=.6, shadow=True)
St.room = 'wc_back'
with on('wc_back', 'W', 31.95): put('wc', 0, 0, -.34, 0, col='box'); spot('wc_back', 0, 0, -.98, 0, 'stand', 'toilet')
with on('wc_back', 'S', 11.15): put('sink', 0, .86, 0, 0, (.7, 1, .7)); put('tap', 0, .86, -.05, 0, (.8, .8, .8), col='none', kind='tap', args=dict(sound='tap', seconds=6, what='tap')); spot('wc_back', 0, 0, -.62, 0, 'stand', 'wash_face')
lamp('panel', 10.65, 2.695, 31.95, 'wc_back', 850, 3400, 4)
St.room = 'shower'
with on('shower', 'W', 37.5): shower_set(0, 1.0, .95, 'curtain', 'cloth_white')
with on('shower', 'N', 11.2): hooks(0, 4, 1.65, .2, [('towel_hung', 1), ('towel_hung_b', 3)], 'timber_dark')
St.room = 'shower2'
with on('shower2', 'W', 38.95): shower_set(0, 1.0, .95, 'open', 'cloth_white')
with on('shower2', 'N', 10.9):                                                   # the mop
    with obj('mopset', col='none'): lathe('p_red', [(.10, 0), (.13, .02), (.155, .27), (.162, .275), (.15, .28), (.125, .03), (0, .03)], 0, 0, -.30, 22); tube('timber', [(.02, .10, -.30), (.16, 1.42, -.04)], .012, 8); lathe('cloth_white', [(0, .16), (.05, .14), (.075, .05), (.06, 0), (0, .0)], .01, .05, -.30, 12)
for r_, z in (('shower', 37.5), ('shower2', 38.95)): put(relit('bulkhead_x', 'shower', 3300), 10.9, 2.59, z, 0, 1, room=r_, col='none', rx=-90); light(r_, 'point', 10.9, 2.2, z, 'shower', 850, 3300, 4, room=r_)
finish_site()
V_ = [((.3, 1.65, 14.8), (.5, 2.8, 34)), ((XC, DK + 1.65, 36.0), (.4, 2.6, 16)), ((3.6, 1.65, 26.6), (-7.0, 2.2, 21)), ((-3.6, 1.65, 25.6), (8.0, 2.4, 19.0)), ((-5.6, BY + 1.65, 16.4), (2.0, 2.0, 34)), ((-3.6, 1.65, 20.0), (-7.4, 2.0, 22.8)), ((2.4, 1.65, 28.4), (.3, 3.2, 39)), ((-1.0, 1.65, 9.0), (.8, 1.6, 15)), ((-3.2, 1.65, 13.2), (-7, 1.2, 9.6)), ((12.8, 1.65, 24.8), (12.7, 1.3, 36)), ((14.1, 1.65, 27.6), (15.8, .9, 31)), ((16.2, 1.65, 24.9), (14.0, 1.1, 26.9)), ((14.1, 1.65, 32.1), (16.2, .8, 35.6)), ((14.1, 1.65, 36.8), (16.2, .8, 39.2)), ((-3.2, 1.7, -1), (1.2, 3.6, 8)), ((20, 1.7, 15), (12, 2.6, 25)), ((4.6, 1.65, 13.2), (7.6, .9, 9.6)), ((11.7, 1.65, 30.6), (10.0, 1.2, 25)), ((13.2, 1.65, 36.0), (9.0, 1.8, 35.8))]
shots('birmingham', V_)
looks(*[(s, m, *V_[i]) for s, m, i in (('work', 690, 0), ('doors', 1160, 0), ('doors', 1160, 1), ('doors', 1160, 2), ('doors', 1160, 3), ('doors', 1160, 4), ('doors', 1160, 5), ('doors', 1160, 6), ('doors', 1160, 7), ('doors', 1160, 8), ('work', 690, 9), ('doors', 1160, 10), ('work', 690, 11), ('doors', 1160, 12), ('work', 690, 14), ('doors', 1200, 14), ('work', 690, 15), ('work', 690, 18), ('show', 1290, 1))])
