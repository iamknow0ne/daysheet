"""Connexion Live, Toulouse: an old printing house of pink brick. The bar is at street level, its front set with lead type, lamps made of ink rollers; in the middle of its floor a pane of glass through which one looks at the heads of the crowd. A wide stair goes down under brick arches to the hall. Beside the stage the paper store is a dressing room, and next to it the owner's mother cooks."""
view((1, -.75, 18), (1, 0, 34), 18); X0, X1, Z1_, XC, F = -5.6, 7.6, 37.6, 1.0, -2.4; BZ0, BZ1, HZ, TOP = 2.4, 15.6, 15.9, 3.0; PK, WP, ST = 'brick_pink', 'white_plaster', 'stone_warm'; Plan.deep = -2.7
mats(dict(brick_pink=_t('cream_brick', 1.7, (.92, .64, .52), (0, .4)), brick_pink_d=_t('cream_brick', 1.7, (.56, .36, .29), (0, .4)), stone_warm=_t('concrete_wall_008', 2.5, (1.35, 1.20, .98), (0, .35)), pastel=_c((.42, .58, .74), (.3, .55)), ink=_c((.03, .03, .035), (.6, .9)), lead=_t('steel', .5, (.46, .46, .48), (0, .5)), floorglass=dict(tint=[.50, .58, .56], smooth=[.96, .96], alpha='glass', opacity=.10)))
with part('roller_x'):                                                           # an ink roller, opened along one side, with a tube in it
    cyl('ink', -.58, 0, 0, .075, 1.16, 24, .004, 'x') if False else tube('ink', [(-.58, 0, 0), (.58, 0, 0)], .072, 22, 0); box(L('x', 2600), 0, -.082, 0, 1.06, .020, .055, .004); [tube('brass', [(s * .58, 0, 0), (s * .70, 0, 0)], .030, 14, 0) for s in (-1, 1)]; [tube('steel', [(s * .66, .02, 0), (s * .66, .60, 0)], .007, 6, 0) for s in (-1, 1)]
def roller(x, y, z, circ, ry=0, lm=700, k=2600, shadow=False, room=None, rng=5):
    put(relit('roller_x', circ, k), x, y, z, ry, 1, room=room or St.room, col='none'); light('roller', 'point', x, y - .28, z, circ, lm, k, rng, shadow=shadow, room=room or St.room)
# ---- plan
room('foyer', X0, X1, BZ0, BZ1, 0, 3.5, dict(W=PK, E=PK, S=PK, N=PK), None, 'boards', None, None, .42, '', 'small', ev=.15)
room('wc_public', 1.7, X1, 3.0, 9.8, F, -.32, dict(W='tile_white', E='tile_white', S='tile_white', N=PK), 'tile_red', 'ceil_white', None, None, .5, 'wc_public', 'small', .3, 'timber_dark')
room('shop', X0, 1.5, 4.6, 9.8, F, -.32, dict(W=PK, E=WP, S=PK, N=PK), 'conc_polish', 'charcoal', None, None, .35, '', 'small', ev=.1)
room('under', X0, X1, 10.1, HZ + .3, F, -.32, dict(W=PK, E=PK, S=PK, N=None), 'conc_polish', None, None, None, .35, '', 'hall', ev=.05)
room('hall', X0, X1, HZ + .3, Z1_, F, TOP, dict(W=PK, E=PK, S=None, N='blk_brick'), 'conc_polish', None, None, None, .36, '', 'hall', ev=.05, top=True)
CR = 'p_cream'
room('corridor', 8.4, 12.4, 20.4, 22.3, 0, 2.8, CR, 'tile_red', 'ceil_white', None, ('pastel', 1.2), .55, 'corridor', 'corridor', ev=.15)
room('office', 12.6, 14.6, 20.4, 22.3, 0, 2.8, CR, 'tile_red', 'ceil_white', None, None, .6, 'office', 'small', .3, ev=.1)
room('corridor', 8.4, 9.7, 22.5, Z1_, -1.6, 2.8, dict(W=PK, E=CR, S=CR, N='p_red'), None, 'ceil_white', None, None, .5, 'corridor', 'corridor', ev=.15, name='corridor_b')
room('resto', 9.9, 14.6, 22.5, 28.0, 0, 2.8, dict(W='tile_white', E=PK, S=CR, N='pastel'), 'tile_red', 'boards_white', None, None, .5, 'resto', 'small', ev=.2)
room('dressing', 9.9, 14.6, 28.2, 31.3, 0, 2.8, dict(W=PK, E=PK, S=CR, N=PK), 'planks', 'boards', None, None, .42, 'dressing', 'small', .4, ev=.2)
room('dressing2', 9.9, 14.6, 31.5, 34.4, 0, 2.8, dict(W=CR, E=PK, S=PK, N=CR), 'planks', 'boards_white', None, None, .5, 'dressing2', 'small', .3, ev=.15)
room('wc_back', 9.9, 12.0, 34.6, Z1_, 0, 2.7, 'tile_white', 'tile_floor', 'ceil_white', None, None, .6, 'wc_back', 'small', .8)
room('shower', 12.2, 14.6, 34.6, Z1_, 0, 2.7, dict(W='tile_white', E='tile_white', S='tile_white', N='tile_green'), 'tile_floor', 'ceil_white', None, None, .6, 'shower', 'small', .8)
outer(PK, 'z', 2, -6, 8, -.15, 8, -1, 'front'); outer(PK, 'x', -6, 2, 38, -.15, 8, -1, 'side'); outer(PK, 'x', 8, 2, 20, -.15, 8, 1, 'side'); outer(PK, 'x', 8, 20, 38, 5.7, 8, 1, 'side'); outer(PK, 'z', 38, -6, 8, -.15, 8, 1, 'side')
outer(PK, 'z', 20, 8, 15, -.15, 6, -1, 'annex'); outer(PK, 'x', 15, 20, 38, -.15, 6, 1, 'annex'); outer(PK, 'z', 38, 8, 15, -.15, 6, 1, 'annex')
def tag(item, side=1, w_=.28): return lambda s, w, h: sign(item, s * w / 2, 1.6, .023 * side, (0, 0, side), w_)
door('public', 'z', 2.2, -2.0, 2.0, 2.5, 0, 'pastel', double=True, into=-1, style='port', maker=pleaf, back='pastel', en='Connexion', fr='Connexion', trim=ST, room='outside')
hole('z', 9.95, -3.4, 2.4, F, -.42, 'hole', PK, step='conc_polish'); door('wc', 'z', 9.95, 4.4, .95, 2.0, F, 'pastel', into=-1, hinge=0, en='Toilets', fr='Toilettes', trim='timber_dark', room='under', maker=pleaf, extra=lambda s, w, h: sign('wc', s * w / 2, 1.58, .022, (0, 0, 1), .4))
for x, w in ((.9, 2.4), (4.3, 2.4)): hole('z', 15.75, x, w, .95, 2.75, 'hole', PK, arch=.7, step=ST)
door('load', 'x', 7.8, 17.0, 1.7, 2.5, 0, 'pastel', double=True, into=-1, maker=pleaf, back='iron', en='Load-in', fr='Chargement', trim=ST, room='outside')
door('backstage', 'z', 20.2, 11.0, 1.05, 2.15, 0, 'pastel', into=1, hinge=1, maker=pleaf, back=CR, en='Artists', fr='Artistes', trim=ST, room='outside', extra=lambda s, w, h: sign('private', s * w / 2, 1.6, -.02, (0, 0, -1), .3))
door('stage', 'x', 8.0, 36.7, 1.4, 2.2, -1.6, 'dark_grey', double=True, into=-1, style='fire', back='p_red', en='Stage', fr='Scène', trim='iron', room='corridor_b', start=1)
door('office', 'x', 12.5, 21.4, .86, 2.05, 0, 'pastel', into=1, hinge=1, room='corridor', trim='timber_dark', en='Production', fr='Production', start=1, extra=tag('office', -1)); hole('z', 22.4, 9.05, 1.2, 0, 2.2, 'hole', 'timber_dark', step='tile_red')
door('resto', 'x', 9.8, 24.0, .95, 2.1, 0, 'pastel', into=1, hinge=1, maker=pleaf, room='corridor_b', trim='timber_dark', en='Maman', fr='Chez Maman', start=1, extra=tag('cater', -1))
for n_, z_, it_ in (('dressing', 29.2, 'dress1'), ('dressing2', 32.6, 'dress2')): door(n_, 'x', 9.8, z_, .9, 2.05, 0, 'timber_dark', into=1, hinge=0, maker=pleaf, lock=n_, room='corridor_b', trim='timber_dark', extra=tag(it_, -1))
door('wc_back', 'z', 34.5, 11.2, .84, 2.02, 0, WP, into=1, hinge=1, lock='wc_back', room='dressing2', trim='timber_dark', extra=lambda s, w, h: paper('p_both', s * w / 2, 1.6, -.023, (0, 0, -1), .15, 0)); door('shower', 'z', 34.5, 13.4, .84, 2.02, 0, WP, into=1, hinge=1, lock='shower', room='dressing2', trim='timber_dark', extra=lambda s, w, h: sign('shower', s * w / 2, 1.6, -.023, (0, 0, -1), .26))
for x in (1.6, 5.2): window('z', 2.2, x, 2.2, .7, 2.9, 'pastel', 3, 3, 'glass', .8, sill=ST, reveal=PK, arch=.5)
window('z', 2.2, -4.7, 1.0, .9, 2.6, 'pastel', 2, 3, 'glass', .8, sill=ST, reveal=PK, arch=.3)
for x in (-4.7, -2.0, 1.6, 5.2): window('z', 2.2, x, 1.15, 4.6, 6.7, 'white_paint', 2, 3, 'glass_dirty', .5 if x in (-2.0, 5.2) else 0, sill=ST, fake=True)
for z in (6.0, 10.0): window('x', 7.8, z, 1.4, 1.95, 2.9, 'pastel', 3, 1, 'glass_dirty', .7, sill=ST, reveal=PK, arch=.25)
window('z', 20.2, 13.6, 1.1, 1.0, 2.15, 'pastel', 2, 2, 'glass', .8, sill=ST, reveal=CR); window('z', 20.2, 9.3, 1.0, 1.0, 2.15, 'pastel', 2, 2, 'glass', .7, sill=ST, reveal=CR)
for z, w, r_ in ((24.0, 1.3, PK), (26.4, 1.3, PK), (29.7, 1.2, PK), (33.0, 1.2, PK)): window('x', 14.8, z, w, .95, 2.2, 'pastel', 2, 2, 'glass', .9, sill=ST, reveal=r_, arch=.12)
window('x', 14.8, 36.2, .8, 1.5, 2.2, 'pastel', 1, 1, 'glass_frost', .8, sill=ST, reveal='tile_white')
for x in (10.2, 13.2): window('z', 20.2, x, 1.0, 3.7, 5.2, 'white_paint', 2, 2, 'glass_dirty', .3, sill=ST, fake=True)
raise_walls(); trims(); windows(); print('walls'); redraw()
# ================================================================ outside: brick and stone
pitched_roof((-6, 8, 2, 38), 8.0, 10.6, 'tiles_red', .5, 'z', PK); pitched_roof((8, 15, 20, 38), 6.0, 7.6, 'tiles_red', .4, 'z', PK); St.room = 'outside'
with obj('front_dress', room='outside', col='none'):
    for x in (-5.75, -3.35, -.45, 3.4, 7.75): box(PK, x, -.12, 1.92, .5, 8.0, .18, .004); [box(ST, x, y, 1.90, .56, .22, .24, .01) for y in (0, 3.55, 7.45)]
    box(ST, 1, 3.72, 1.92, 14.0, .26, .22, .012); box(ST, 1, -.12, 1.94, 13.9, .42, .14, .01); [box(ST, 1, y, 1.97, 14.0, .10, .08, .004) for y in (.9, 1.7, 2.5, 5.3, 6.1)]
    for j in range(3): [box('tiles_red', -6 + .14 + i * .28, 7.62 + j * .13, 1.92 - j * .10, .20, .10, .22, .03) for i in range(50)]                 # a row of roof tiles laid in mortar, as they do here
    for x in (-4.7, -2.0, 1.6, 5.2): [box('pastel', x + s * .86, 4.6, 1.94, .55, 2.1, .04, .004) for s in (-1, 1)]; [box('pastel', x + s * .86, 4.7 + i * .16, 1.915, .45, .07, .014, .002) for s in (-1, 1) for i in range(12)]; box(ST, x, 6.76, 1.92, 1.6, .16, .14, .01)
    box('ink', -2.0, 2.92, 1.5, 2.6, .08, 1.0, .006); [tube('iron', [(-2 + s * 1.2, 2.98, 1.05), (-2 + s * 1.2, 3.8, 1.98)], .012, 8) for s in (-1, 1)]; [tube('zinc', [(x, 7.6, 1.86), (x, 0, 1.86)], .05, 12) for x in (-5.35, 7.35)]
with obj('name', room='sign', col='none'):
    with at(-2.0, 3.04, 1.06): letters('CONNEXION', 'typew', .46, 'L.sign.2700', .07, 'ink')
sign('impr', 5.58, 4.29, 1.985, (0, 0, -1), 3.3, 0, .012); light('letters', 'point', -2.0, 3.5, .1, 'sign', 1400, 2700, 6, room='sign'); light('canopy', 'spot', -2.0, 2.88, 1.4, 'court', 1500, 2700, 6, (0, -1, 0), angle=130, inner=50, room='court')
with at(8.0, 3.0, 17.0, -90): walllamp('bulkhead', 0, 0, 'court', 3600, 3300, 10, out=.6)
with at(11.0, 2.7, 20.0): walllamp('bulkhead', 0, 0, 'court', 1500, 2700, 7, out=.5)
print('outside'); redraw()
# ================================================================ the bar over the hall
view((6.8, 1.65, 3.2), (-3, .6, 14), 16); St.room = 'foyer'; SV = (X0, -2.7, HZ - 14 * .29, BZ1); GF = (-1.2, 4.8, 11.2, 14.6)
def slabs_(y, up, mat, vo=True):
    for a, b, c, d in ((X0, X1, BZ0, GF[2]), (SV[1], GF[0], GF[2], BZ1), (GF[1], X1, GF[2], BZ1), (GF[0], GF[1], GF[3], BZ1), (X0, SV[1], GF[2], SV[2])): c = max(c, 10.1) if not up else c; d > c and plate(mat, [(a, c), (b, c), (b, d), (a, d)], y, up)
with obj('barfloor', layer='Ground', col='mesh'): slabs_(0, True, 'planks'); [quad('timber_dark', (a[0], -.32, a[1]), (b[0], -.32, b[1]), (b[0], 0, b[1]), (a[0], 0, a[1]), n) for a, b, n in (((SV[1], SV[2]), (SV[1], BZ1), (-1, 0, 0)), ((X0, SV[2]), (SV[1], SV[2]), (0, 0, 1)), ((GF[0], GF[2]), (GF[0], GF[3]), (1, 0, 0)), ((GF[1], GF[2]), (GF[1], GF[3]), (-1, 0, 0)), ((GF[0], GF[2]), (GF[1], GF[2]), (0, 0, 1)), ((GF[0], GF[3]), (GF[1], GF[3]), (0, 0, -1)))]
with obj('barunder', room='under', layer='Ground', col='none'): slabs_(-.32, False, 'boards_dark'); plate('boards_dark', [(X0, BZ1), (X1, BZ1), (X1, HZ + .3), (X0, HZ + .3)], -.32, False); quad(PK, (X0, -.32, HZ + .3), (X1, -.32, HZ + .3), (X1, 0, HZ + .3), (X0, 0, HZ + .3), (0, 0, 1))
panel(PK, 'z', HZ + .3, X0, X1, 0, TOP, 1, 'hall') if False else None
with obj('hallback', room='hall', layer='Ground', col='mesh'): face(PK, 'z', HZ + .02, X0, X1, 0, TOP, 1, [(-.3, 2.1, .95, 2.75), (3.1, 5.5, .95, 2.75)]); plate(ST, [(X0, BZ1 + .0), (5.9, BZ1), (5.9, HZ + .3), (X0, HZ + .3)], .0)
with obj('glassfloor', layer='Ground', col='mesh', shadow=False): box('floorglass', (GF[0] + GF[1]) / 2, -.05, (GF[2] + GF[3]) / 2, GF[1] - GF[0] - .02, .045, GF[3] - GF[2] - .02, 0)
with obj('glasssteel', col='none'): [box('ink', x, -.17, (GF[2] + GF[3]) / 2, .06, .12, GF[3] - GF[2], .004) for x in np.linspace(GF[0] + .03, GF[1] - .03, 7)]; [box('ink', (GF[0] + GF[1]) / 2, -.17, z, GF[1] - GF[0], .12, .06, .004) for z in (GF[2] + .03, (GF[2] + GF[3]) / 2, GF[3] - .03)]; [box('brass', (GF[0] + GF[1]) / 2, -.004, z, GF[1] - GF[0] + .1, .010, .05, .001) for z in GF[2:]]; [box('brass', x, -.004, (GF[2] + GF[3]) / 2, .05, .010, GF[3] - GF[2] + .1, .001) for x in GF[:2]]
with obj('barbeams', col='none'): [box('timber_dark', 1, 3.22, z, 13.2, .26, .20, .012) for z in np.arange(3.6, 15.4, 2.0)]
with obj('stairgapwall', layer='Ground', col='none'): quad(PK, (X0, -.33, SV[2] - .3), (X0, -.33, HZ + .3), (X0, .001, HZ + .3), (X0, .001, SV[2] - .3), (1, 0, 0))      # the thickness of the floor, seen from the stair
with obj('stairrail', col='mesh'): railing('ink', [(SV[1] + .06, BZ1 - .05), (SV[1] + .06, SV[2] - .06)], 0, 1.02, 'bars', 1.4)
with at((X0 + SV[1]) / 2, F, HZ, 180): stair(SV[1] - X0 - .06, 14, 2.4 / 14, .29, ST, side=PK, nose='brass', rails=(-1, 1), rail='ink')
with on('foyer', 'E', 7.4): bar_set(7.4, 'timber_dark', 'oak', back='shelves', backmat='timber_dark', pend=None, taps=3, workers=3, n=9, k=2600, seed=103, foot='brass', h=1.1, lum=800)
with on('foyer', 'E', 7.4):                                                      # lead type in the front of the bar: whole sentences, back to front
    with obj('lettres', col='none'):
        q = random.Random(31); zc = -(.56 + 1.05 + .3) - .3 - .006; x = -3.6
        for r_ in range(9):
            x = -3.6; y = .14 + r_ * .096
            while x < 3.6: w = q.choice([.03, .045, .06, .06, .08, .11]); q.random() < .93 and box(q.choice(['lead', 'lead', 'lead', 'ink', 'brass']), x + w / 2, y, zc - q.uniform(0, .010), w - .004, .088, .030, .002); x += w
sign('drinks', X1 - .006, 1.95, 11.6 - .05, (-1, 0, 0), .5); zone('hallbar', 4.2, X1, -.1, 3.4, 3.2, 11.6, 'small')
for i, z in enumerate((4.4, 6.4, 8.4, 10.4)): roller(5.7, 2.35, z, 'hallbar', 90, 520, shadow=i == 1)
for t, (x, z) in enumerate(((-3.9, 5.2), (-3.9, 8.0), (-1.2, 8.8), (1.6, 6.0), (1.9, 9.0))): put('bistro_wood', x, 0, z, 20 * t, room='foyer', col='box'); [put(['chair_cafe', 'chair_cafe2'][k % 2], x + .62 * math.cos(a), 0, z + .62 * math.sin(a), 90 - math.degrees(a) + jit(9), room='foyer', col='none') for k, a in enumerate((.5 + t, 2.6 + t, 4.7 + t))]; put(['pint', 'mug', 'beer'][t % 3], x + .1, size('bistro_wood')[1] + .002, z, 30, room='foyer', col='none')
for x, z in ((-3.9, 6.6), (-1.4, 6.8), (1.8, 7.6), (1.8, 12.9), (-3.9, 10.4)): roller(x, 2.5, z, 'foyer', 0, 620, 2600, shadow=x == 1.8 and z < 8)
with on('foyer', 'S', .2 - .2) if False else on('foyer', 'W', 3.6): box_set('box', 1.4, z=-.95)
sign('box', X0 + .006, 2.5, 3.6, (1, 0, 0), .8); zone('box', X0, -3.7, -.1, 3.2, 2.7, 4.6, 'small')
with obj('barwall', col='none', shadow=False): sign('hall', -4.1, 2.75, 15.594, (0, 0, -1), .7); sign('verre', 2.6, 1.55 + 1.35, 15.594, (0, 0, -1), .001); sign('verre', X0 + .006, 1.7, 9.6, (1, 0, 0), .42, 1); sign('papier', X0 + .006, 2.75, 6.4, (1, 0, 0), 1.7); [sign('poster%d' % i, X0 + .006, 1.7, z, (1, 0, 0), .5, r) for i, z, r in ((0, 5.6, 1), (3, 6.2, -1), (5, 10.4, 1))]; sign('evac', -.7, 1.6, 2.406, (0, 0, 1), .38); sign('ears', 6.6, 2.3, 15.594, (0, 0, -1), .5)
put('exit', -2.0, 2.7, 2.46, 180, room='foyer', col='none'); put('extinguisher', -.7, 0, 2.65, 180, room='foyer', col='none'); guards(-2.0, 2.0, -1, 2.6); put('drill_press_01', 6.9, 0, 13.4, 90, 1.4, room='foyer'); put('potted_plant_01', -5.1, 0, 11.2, 0, .9, room='foyer') if False else None
print('bar'); redraw()
# ================================================================ below
St.room = 'shop'
with on('shop', 'S', -2.0): merch_set(3.8, lampy=1.95)
with on('shop', 'W', 8.2): put('number_rail', 0, 0, -.40, 0, .85, col='box'); [put(k, -.6 + j * .24, 1.31, -.44, 90 + jit(5), (.9, 1.0, 1.5), col='none') for j, k in enumerate(('shirt_grey', 'shirt_plain', 'tee3', 'shirt_grey'))]
sign('cloak', X0 + .006, F + 1.95, 8.2, (1, 0, 0), .8); lamp('bulkhead', -2.0, -.325, 7.6, 'foyer', 800, 2700, 5) if False else light('shop', 'point', -2.0, -.7, 7.6, 'foyer', 900, 2700, 5.5); put(relit('bulkhead_x', 'foyer', 2700), -2.0, -.325, 7.6, 0, 1.2, room='shop', col='none', rx=-90)
St.room = 'wc_public'
with on('wc_public', 'E', 6.2): [stall((i - 2) * .98, .98, 1.5, 'pastel', 1.95, 'wc_public', True, i == 1, 6, 1110 + i, i == 4) for i in range(5)]
with on('wc_public', 'W', 5.0): basins(0, 3, .7)
with on('wc_public', 'S', 3.4): urinals(0, 2, .7)
for z in (4.6, 7.8): put(relit('panel_x', 'wc', 3600), 4.4, -.325, z, 0, 1, room='wc_public', col='none'); light('wc', 'point', 4.4, -.75, z, 'wc', 1200, 3600, 5)
# ================================================================ the hall under the arches
view((1, -.75, 18), (1, 0, 34), 18); St.room = 'hall'; AR = [18.6 + 3.8 * i for i in range(6)]
with obj('arches', col='none'):                                                  # brick arches right across, a boarded ceiling lies on them
    for z in AR:
        for c, s in ((z - .28, -1), (z + .28, 1)): arch_over(PK, 'z', c, s, X0, X1, -1.1, 2.25, TOP, 26)
        soffit('brick_pink_d', 'z', z - .28, z + .28, X0, X1, -1.1, 2.25, 26)
with obj('piers', col='mesh'): [box(PK, x + s * .17, F, z, .34, 1.32, .62, .006) for z in AR for s, x in ((1, X0), (-1, X1)) if not (x > 0 and z < 27)] + [box(ST, x + s * .19, -1.1, z, .42, .12, .70, .01) for z in AR for s, x in ((1, X0), (-1, X1)) if not (x > 0 and z < 27)]
with obj('ceiling', layer='Ground', col='none'): plate('boards_dark', [(X0, HZ), (X1, HZ), (X1, Z1_), (X0, Z1_)], TOP, False); [box('timber_dark', x, TOP - .20, 26.8, .16, .20, 21.4, .008) for x in np.arange(-4.6, 7.4, 1.4)]
# the ramp for the cases
RX0 = 5.95
with obj('ramp', layer='Ground', col='mesh'):
    plate('conc_polish', [(RX0, HZ), (X1, HZ), (X1, 18.1), (RX0, 18.1)], 0); L_ = 8.3; quad('conc_polish', (RX0, 0, 18.1), (X1, 0, 18.1), (X1, F, 18.1 + L_), (RX0, F, 18.1 + L_), (0, L_, 2.4)); St.geo.add(PK, [(RX0, F, HZ + .3), (RX0, 0, HZ + .3), (RX0, 0, 18.1), (RX0, F, 18.1 + L_)], [(-1, 0, 0)] * 4, [(16, F), (16, 0), (18.1, 0), (26.4, F)], [[0, 1, 2], [0, 2, 3]]); quad(PK, (RX0, F, HZ + .3), (X1, F, HZ + .3), (X1, -.32, HZ + .3), (RX0, -.32, HZ + .3), (0, 0, -1))
with obj('ramprail', col='mesh'):
    tube('p_yellow', [(RX0 + .05, .98, HZ + .35), (RX0 + .05, .98, 18.1), (RX0 + .05, F + .98, 18.1 + L_)], .024, 11, .05); tube('p_yellow', [(RX0 + .05, .5, HZ + .35), (RX0 + .05, .5, 18.1), (RX0 + .05, F + .5, 18.1 + L_)], .016, 8, .05); [tube('p_yellow', [(RX0 + .05, y, z), (RX0 + .05, y + .98, z)], .018, 8) for y, z in [(0, HZ + .4), (0, 18.1)] + [(-2.4 * t, 18.1 + L_ * t) for t in (.2, .4, .6, .8, 1)]]
    for i in range(1, 14): t = i / 14; box('tape_yellow', RX0 + .85, -2.4 * t + .004, 18.1 + L_ * t, 1.4, .006, .05, 0) if i % 3 == 0 else None
sign('rampe', X1 - .006, 1.4, 18.6, (-1, 0, 0), .4)
stage_set(XC, 31.6, 8.4, 5.6, .8, F, 3.05, TOP - .22, mon=-1, pa=4.6, rear=37.3, stick=24, truss=8.8, bright=1.2, legs=True)
with at(XC - .6, F, 20.0): foh_set(3.4, 1.9, .2, None)
zone('foh', -2.0, 2.4, F - .1, 1.5, 18.6, 21.3, 'hall')
with obj('wingdeck', room='wings', layer='Ground', col='mesh'):
    plate('blk_ply', [(X0, 31.6), (-3.2, 31.6), (-3.2, Z1_), (X0, Z1_)], -1.6); quad('blk_ply', (X0, F, 31.62), (-3.2, F, 31.62), (-3.2, -1.6, 31.62), (X0, -1.6, 31.62), (0, 0, -1)); plate('blk_ply', [(5.2, 31.6), (8.42, 31.6), (8.42, Z1_), (5.2, Z1_)], -1.6); quad('blk_ply', (5.2, F, 31.62), (6.1, F, 31.62), (6.1, -1.6, 31.62), (5.2, -1.6, 31.62), (0, 0, -1))
with at(6.83, F, 28.75): ramp(1.46, .8, 2.88, 'blk_ply')
with at(-4.9, F, 30.5): stair(1.0, 4, .2, .28, 'blk_ply', nose='alu', rails=(1,))
with obj('blacks', room='wings', col='none'): curtain('velvet', (-4.3, 31.7), (-3.35, 31.7), -1.58, 1.4, .2, .055, 6, 8); curtain('velvet', (5.35, 31.7), (6.05, 31.7), -1.58, 1.4, .2, .055, 6, 8); [tube('blk_metal', [(a, 1.43, 31.7), (b, 1.43, 31.7)], .022, 10) for a, b in ((X0, -3.2), (5.2, X1))]
with obj('wingblack', room='wings', col='box'): box('void', -3.8, -1.6, 31.73, 1.0, 2.2, .03, 0)
for i in range(8): put('barrier', XC - 3.5 + i, F, 30.4, 0, room='hall')
for z in (23.0, 25.4, 27.8): put('wooden_barrels_01' if False else 'barrel_table', X0 + .85, F, z, 0, room='hall')
for x, z in ((3.6, 12.0), (.2, 13.6)): put('barrel_table', x, F, z, 0, room='under')
with obj('hallsigns', col='none', shadow=False): sign('encres', X0 + .006, -.55, 20.5, (1, 0, 0), 1.9); sign('way', X0 + .006, -.3, 24.3, (1, 0, 0), .5); [sign('poster%d' % i, X0 + .006, F + 1.55, z, (1, 0, 0), .5, r) for i, z, r in ((1, 24.3, 1), (4, 26.6, -1), (2, 28.2, 0))]; sign('ears', 5.9, F + 1.6, 10.106, (0, 0, 1), .5); sign('impr', 1.0, F + 1.72, 10.106, (0, 0, 1), 2.4)
put('exit', -4.1, -.55, HZ + .36, 180, room='hall', col='none'); put('extinguisher', X0 + .25, F, 22.0, -90, room='hall', col='none'); put('hosereel', X0 + .01, F + 1.3, 29.6, -90, room='hall', col='none')
with at(0, F, 0): stains([(-5, 5.6, 17, 30)], 44, 71, .002, (.15, .8)); mess([(-5, 5.6, 17, 30)], 18)
lk = (XC, 0, 34); q = random.Random(15)
for x, z in ((-3.4, 18.8), (3.8, 18.6), (4.6, 20.4), (-3.6, 22.0), (3.4, 22.2), (.6, 22.4), (-1.8, 22.8), (4.8, 23.8), (2.2, 14.2), (-.6, 12.2), (4.4, 13.6), (5.6, 12.4)): spot('tiers', x, F, z, q.uniform(-10, 10), 'stand', '', lk)
for z in (23.0, 25.4, 27.8): spot('tiers', X0 + 1.45, F, z, 24, 'lean', '', lk)
pit_spots(-2.8, 4.8, 24.8, 29.2, 20, F, lk); zone('pit', -4.0, X1, F - .2, 2.8, 24.4, 31.6, 'hall'); zone('tiers', X0, X1, F - .2, -.3, 10.1, 24.4, 'hall'); zone('tiers', X0, -4.0, F - .2, 2.8, 24.4, 29.4, 'hall')
crowd((-2.8, 5.4, 27.4, 29.8, F, True, 0), (-3.6, 5.6, 23.8, 27.4, F, False, .3), (2.2, 5.6, 18.4, 23.8, F, False, .55), (-1.0, 6.4, 11.4, 15.4, F, False, .7)); Plan.site.update(crowdDoor=[-4.1, F, 17.0], echo='hall')
for z in (20.5, 24.3, 28.1):
    for x in (-2.0, 4.0): put(relit('batten_x', 'hall_work', 4100), x, 2.75, z, 90, room='hall', col='none')
    light('hall_work', 'point', XC, 1.6, z, 'hall_work', 6800, 4100, 12); [roller(x, 1.25, z, 'hall_house', 90, 520, 2450, shadow=z == 24.3 and x < 0, rng=7) for x in (-2.6, 4.2)]
light('hall_work_s', 'spot', XC, 2.3, 24.3, 'hall_work', 12000, 4100, 13, (0, -1, .04), angle=152, inner=90, shadow=True); light('hall_work_b', 'point', 1.6, -.9, 13.0, 'hall_work', 2000, 4100, 8); light('under', 'point', 4.8, -.8, 12.8, 'hall_house', 420, 2500, 5.5); light('under', 'point', -.8, -.8, 12.6, 'hall_house', 420, 2500, 5.5); [put(relit('bulkhead_x', 'hall_house', 2500), x, -.325, z, 0, 1, room='under', col='none', rx=-90) for x, z in ((5.6, 12.8), (-1.9, 12.6))]
Plan.sees['foyer'] = ['hall', 'under']; Plan.sees['hall'] = ['foyer', 'under', 'wings']; Plan.sees['under'] = ['hall', 'foyer']
for x, z, ry, p in ((6.0, 33.4, 262, 'stand'), (7.2, 34.6, 250, 'lean'), (6.4, 35.6, 240, 'stand'), (-4.4, 36.4, 105, 'stand'), (-5.1, 32.6, 95, 'lean')): spot('wings', x, -1.6, z, ry, p, '', (XC, 0, 34))
zone('wings', X0, -3.2, -1.9, 2.8, 31.6, Z1_, 'hall'); zone('wings', 5.2, X1, -1.9, 2.8, 31.6, Z1_, 'hall')
with at(0, -1.6, 0): cases([('case_cube', 5.9, 37.0, 0, 1), ('case_cube', -5.1, 37.1, 0, 2)], 'wings'); put('towels', 5.9, .62, 37.0, 0, room='wings', col='none')
light('wing', 'point', 6.4, .4, 34.6, 'running', 100, 6000, 5, room='wings', colour=(.12, .25, 1)); light('wing', 'point', -4.4, .4, 34.6, 'running', 100, 6000, 5, room='wings', colour=(.12, .25, 1)); light('wing_work', 'point', 6.4, 1.6, 34.6, 'stage_work', 1500, 4200, 6, room='wings'); light('wing_work', 'point', -4.4, 1.6, 34.6, 'stage_work', 1500, 4200, 6, room='wings')
for x, y, z, ry, p in ((9.4, 0, 16.0, 60, 'lean'), (9.8, 0, 18.4, 110, 'stand'), (6.8, 0, 16.6, 250, 'stand'), (6.3, 0, 17.6, 90, 'lean'), (7.3, -2.4 * .45, 18.1 + L_ * .45, 190, 'stand')): spot('stairs', x, y, z, ry, p)
zone('stairs', RX0, 11.5, -2.4, 2.8, 15.4, 24.0, 'hall'); print('hall'); redraw()
# ================================================================ beside the stage
view((9, 1.65, 21), (9, 1, 34), 16); St.room = 'corridor_b'
with obj('corfloor', layer='Ground', col='mesh'): plate('tile_red', [(8.4, 22.5), (9.7, 22.5), (9.7, 33.62), (8.4, 33.62)], 0); quad(CR, (8.4, -1.6, 33.62), (9.7, -1.6, 33.62), (9.7, 0, 33.62), (8.4, 0, 33.62), (0, 0, 1)); plate('blk_ply', [(8.4, 33.6), (9.7, 33.6), (9.7, Z1_), (8.4, Z1_)], -1.6)
with at(9.05, -1.6, 33.62 + 9 * .245, 180): stair(1.28, 9, 1.6 / 9, .245, 'blk_ply', nose='tape_yellow', rails=(1,), rail='p_yellow')
for z in (25.0, 30.0, 35.4): roller(9.05, 2.3, z, 'corridor', 0, 520, 2700, rng=5) if z < 33 else (put(relit('bulkhead_x', 'corridor', 2700), 9.05, 2.79, z, 0, 1.1, room='corridor_b', col='none', rx=-90), light('corridor', 'point', 9.05, 2.0, z, 'corridor', 800, 2700, 6))
with obj('corsigns', col='none', shadow=False): sign('stage_r', 8.406, 1.75, 32.4, (1, 0, 0), .34); sign('day', 8.406, 1.65, 23.4, (1, 0, 0), .22); sign('wifi', 8.406, 1.65, 23.7, (1, 0, 0), .22); [sign('poster%d' % i, 8.406, 1.65, z, (1, 0, 0), .5, r) for i, z, r in ((0, 26.4, 1), (3, 27.0, -1), (2, 30.6, 0))]; sign('evac', 11.9, 1.65, 20.406, (0, 0, 1), .34)
St.room = 'corridor'; roller(10.0, 2.35, 21.3, 'corridor', 0, 620, 2700, shadow=True); put('bench_wood', 9.3, 0, 20.62, 180, (.7, 1, .9), room='corridor') if False else None
for x, z, ry, p in ((8.75, 20.9, 60, 'stand'), (12.1, 21.9, 230, 'lean'), (8.65, 25.6, 90, 'lean'), (9.45, 27.4, 270, 'lean'), (8.65, 29.4, 90, 'lean'), (9.0, 33.0, 180, 'stand')): spot('corridor', x, 0, z, ry, p)
St.room = 'office'
with on('office', 'E', 21.35): office_set(1.6, 22)
[spot('office', x, 0, z, r, 'stand') for x, z, r in ((13.0, 21.95, 120), (13.0, 20.75, 60))]; lamp('shade', 13.6, 2.795, 21.35, 'office', 1000, 2900, 4.5, drop=.45, shadow=True, s=.85)
# the mother's kitchen: everybody at her table
St.room = 'resto'
with on('resto', 'W', 26.4): kitchen_line(2.9, True, True, 24, 'steel')
dining(13.0, 24.8, 90, 6, tw=2.4, table='wooden_table_02', chairs=['painted_wooden_chair_01', 'chair_cafe', 'dining_chair_02', 'chair_cafe2'], seed=31, ccol='none'); dining(13.0, 26.87, 90, 4, tw=1.7, table='wooden_table_02', chairs=['painted_wooden_chair_01', 'chair_cafe', 'chair_cafe2'], seed=32, ccol='none')
[spot('resto', x, 0, z, r, 'stand', 'breakfast lunch dinner snack hang meeting') for x, z, r in ((11.7, 25.4, 260), (11.7, 26.2, 270), (11.8, 27.2, 270), (12.0, 23.0, 200))]
with on('resto', 'S', 11.4):
    with obj('buffetm'): box('timber_dark', 0, 0, -.22, 1.7, .92, .40, .008); box('marble', 0, .92, -.23, 1.8, .04, .48, .008)
    things([('vintage_electric_kettle', -.6, -.22, 20), ('mugs', -.2, -.22, 0), ('mugs', .1, -.22, 90), ('wicker_basket_01', .55, -.22, 0)], .96); [spot('bar', x, 0, -.72, 0, 'stand' if i % 2 else 'lean', 'coffee beer water snack', (x, 1.2, 0)) for i, x in enumerate((-.65, -.2, .25, .7))]
zone('bar', 10.4, 12.4, -.1, 2.7, 22.5, 23.5, 'small'); zone('kitchen', 9.9, 11.5, -.1, 2.7, 24.8, 28.0, 'small')
with obj('mamanwall', col='none', shadow=False): sign('maman', 14.594, 1.75, 25.2, (-1, 0, 0), .34, 2); sign('menu', 13.6, 1.75, 27.994, (0, 0, -1), .46); sign('casse', 12.6, 1.6, 27.994, (0, 0, -1), .36, -2)
lamp('shade', 13.1, 2.795, 24.4, 'resto', 1000, 2550, 5, drop=.7, shadow=True); lamp('shade', 13.1, 2.795, 26.8, 'resto', 900, 2550, 5, drop=.7); light('hob', 'point', 10.9, 2.0, 26.4, 'kitchen', 900, 3000, 4)
print('mother'); redraw()
# the paper store
St.room = 'dressing'
with obj('reams', col='box'):                                                    # what was left when the press stopped
    q = random.Random(12)
    for k in range(2): [box('timber_dark', 10.5 + i * 1.1, .02 + k * .62, 31.08, 1.04, .03, .36, .004) for i in range(2)]; [box(q.choice(['p_cream', 'p_white', 'p_cream', 'p_pink', 'pastel']), 10.15 + i * .36 + q.uniform(-.02, .02), .05 + k * .62 + j * .095, 31.08, .31, .09, .30, .003) for i in range(6) for j in range(q.choice([2, 4, 5, 5]))]
sign('papier', 11.2, 2.2, 31.294, (0, 0, -1), 1.5)
with on('dressing', 'E', 29.45): sofa('sofa_03', 0, -.52, 0, 3, s=.82)
with on('dressing', 'S', 12.4): mirror_table(0, 2.8, 2)
with on('dressing', 'N', 13.15): sofa('sofa_02', 0, -.44, 0, 2, s=.8)
put('CoffeeTable_01', 13.0, 0, 29.8, 0, (.62, .85, .7), room='dressing'); coffee_mess(13.0, 29.8, .445, 121, 5, .2)
with on('dressing', 'W', 30.5): snack_table(0, 1.1, seed=59)
for x, z, ry, o in ((10.85, 30.2, -90, 'snack water beer coffee'), (10.85, 30.65, -90, 'water beer snack coffee'), (10.9, 29.1, 80, 'warmup stretch call_home'), (11.8, 29.9, 100, '')): spot('dressing', x, 0, z, ry, 'stand', o)
roller(11.4, 2.3, 29.8, 'dressing', 0, 800, 2550, shadow=True); roller(13.4, 2.3, 29.8, 'dressing', 0, 700, 2550)
St.room = 'dressing2'
with on('dressing2', 'E', 33.0): sofa('sofa_02', 0, -.44, 0, 2, 'dressing2', .88)
with on('dressing2', 'S', 12.4): mirror_table(0, 1.9, 1, 'dressing2', kind='plain', lum=500, place='dressing2')
with on('dressing2', 'W', 33.8): put('fridge_small', 0, 0, -.3, 0)
with on('dressing2', 'N', 12.3): hooks(0, 5, 1.7, .16, [('shirt_grey', 1), ('towel_hung', 3)], 'timber_dark')
[spot('dressing2', x, 0, z, r, 'stand') for x, z, r in ((10.8, 32.2, 60), (12.0, 33.4, 300), (13.2, 33.9, 200))]; roller(12.2, 2.35, 32.9, 'dressing2', 0, 900, 2650, shadow=True)
St.room = 'wc_back'
with on('wc_back', 'N', 10.6): put('wc', 0, 0, -.34, 0, col='box'); spot('wc_back', 0, 0, -.98, 0, 'stand', 'toilet')
with on('wc_back', 'W', 35.6): put('sink', 0, .86, 0, 0, (.8, 1, .8)); put('tap', 0, .86, -.06, 0, (.9, .9, .9), col='none', kind='tap', args=dict(sound='tap', seconds=6, what='tap')); spot('wc_back', 0, 0, -.62, 0, 'stand', 'wash_face')
put(relit('bulkhead_x', 'wc_back', 3000), 11.0, 2.69, 36.2, 0, 1, room='wc_back', col='none', rx=-90); light('wc_back', 'point', 11.0, 2.3, 36.2, 'wc_back', 800, 3000, 4)
St.room = 'shower'
with on('shower', 'N', 13.4): shower_set(0, 1.1, .95, 'curtain', 'cloth_white')
with on('shower', 'W', 35.5): hooks(0, 5, 1.65, .2, [('towel_hung', 1), ('towel_hung_b', 3)], 'timber_dark')
put(relit('bulkhead_x', 'shower', 3000), 13.4, 2.69, 35.8, 0, 1, room='shower', col='none', rx=-90); light('shower', 'point', 13.4, 2.3, 35.8, 'shower', 900, 3000, 4)
finish_site()
V_ = [((XC, F + 1.65, 22.6), (XC, -.2, 34)), ((XC, .05, 35.4), (XC, -.4, 16)), ((5.2, F + 1.65, 29.6), (-5, -.6, 16.6)), ((-4.0, 1.65, 3.4), (5, .8, 13)), ((1.8, 1.65, 10.4), (1.8, -1.2, 13.6)), ((-1.6, 1.65, 5.6), (7, 1.1, 8.6)), ((.8, 1.65, 15.2), (1.4, -.9, 26)), ((2.0, F + 1.6, 15.6), (1.8, .6, 12.4)), ((7.0, 1.65, 16.4), (6.4, -.8, 27)), ((9.05, 1.65, 22.8), (9.05, .6, 37)), ((10.3, 1.65, 22.8), (13.6, .9, 27.4)), ((10.2, 1.65, 28.5), (13.8, .9, 31.0)), ((-1.0, 1.7, -7), (1.6, 4.0, 2)), ((18, 1.7, 9), (9.6, 2.6, 19)), ((1.0, F + 1.65, 9.4), (-4, F + 1.2, 5.2)), ((10.2, 1.65, 34.0), (14.2, .9, 32)), ((-4.2, 1.65, 10.6), (-4.1, -1.6, 17))]
shots('toulouse', V_)
looks(*[(s, m, *V_[i]) for s, m, i in (('work', 690, 0), ('doors', 1160, 0), ('doors', 1160, 1), ('doors', 1160, 2), ('doors', 1160, 3), ('doors', 1200, 4), ('doors', 1160, 5), ('doors', 1160, 6), ('doors', 1160, 7), ('work', 690, 8), ('work', 690, 9), ('work', 690, 10), ('doors', 1160, 11), ('work', 690, 12), ('doors', 1200, 12), ('work', 690, 13), ('doors', 1160, 14), ('work', 690, 15), ('doors', 1160, 16), ('show', 1290, 1))])
