"""What the grounds are made of, on top of the materials of the bus and of rue Boyer (Tools/Set/Bus/mats.py), in the same words. shader: out (weathered, wet in the rain), cut (the same with holes),
road, pane, lit (plain HDRP/Lit: grass, bark, leaves). Many are pale on purpose: the vertex colour of each house, car or box gives them their own colour. Writes grounds mats.json for GroundsMats.cs."""
import json, os
import mats as base
P = os.path.dirname(os.path.realpath(__file__)); f = P + '/grounds_means.json'; MEAN = dict(base.MEAN); MEAN.update(json.load(open(f)) if os.path.exists(f) else {}); MATS = base.MATS; OWN = []
def M(n, *a, **k): base.M('g_' + n, *a, **k); OWN.append('g_' + n)
W_ = dict(ex=1, kind=1, wear=.8, dirt=.8, drink=.9)
# walls. tile: one over the size of the picture in metres
M('brick', 'church_bricks_02', (.42, .40, .38), 1.0, .66, 1., (.05, .3), **W_); M('brickd', 'brick_wall_10', (.38, .37, .36), .55, .70, 1., (.1, .4), **W_); M('brickr', 'red_brick_03', (.42, .40, .38), 1.0, .72, 1., (.05, .3), **W_); M('brickw', 'painted_worn_brick', (.60, .59, .56), .3, .55, 1., (.05, .3), **W_)
M('stucco', 'render_b', (.62, .61, .59), .15, .28, .9, (.05, .3), **W_); M('stucco2', 'grey_plaster_02', (.60, .59, .57), .2, .40, 1., (.05, .3), **W_); M('stucco3', 'beige_wall_001', (.62, .61, .59), .3, .33, 1., (.05, .3), **W_); M('ruin', 'damaged_plaster', (.42, .40, .37), .6, .40, 1., (.05, .3), **W_); M('conc', 'concrete_wall_008', (.34, .335, .32), .2, .40, 1., (.05, .35), **W_)
M('trim', 'plaster_white', (.60, .59, .56), .1, .5, .6, (.08, .32), ex=1, kind=2, wear=.7, drink=.7, dirt=.6); M('beam', 'planks', (.60, .58, .55), .3, .55, 1.2, (.1, .35), ex=1, wear=.5, drink=.7, dirt=.4); M('wood', 'planks', (.33, .25, .17), .8, .5, 1., (.1, .35), ex=1, wear=.5, drink=.8, dirt=.6)
# roofs
M('tiles', 'roof_09', (.34, .32, .30), .9, .25, 1.4, (.1, .35), ex=1, kind=3, drink=.8, wear=.3); M('slate', 'slate', (.10, .105, .115), .2, 1., 1., (.2, .5), ex=1, kind=3, drink=.4, wear=.3); M('tar', 'asphalt', (.05, .05, .052), 0, .4, .8, (.1, .4), ex=1, kind=3, drink=.6)
# metal and paint. the colour comes from the shape
M('paint', 'plastic', 1, 0, .8, .4, (.3, .5), ex=1, wear=.55, drink=.12, dirt=.5); M('sheet', 'corrugated', (.62, .62, .62), .1, .5, 1.2, (.25, .5), .15, ex=1, wear=.7, drink=.15, dirt=.7); M('box', 'container_side', (.80, .80, .80), 0, .515, 1.2, (.2, .5), ex=1, wear=.9, drink=.15, dirt=.8); M('rust', 'rust_coarse_01', (.16, .075, .038), .9, .45, 1., (.05, .3), ex=1, wear=.4, drink=.6, dirt=.4); M('galva', 'steel', (.42, .43, .44), 0, .9, .4, (.35, .6), .9, ex=1, wear=.5, drink=.1); M('chrome', None, (.6, .6, .6), smo=(.85, .85), metal=1, ex=1)
M('rubber', 'rubber', .02, 0, 3, .8, (.05, .3), ex=1, wear=.6); M('cloth', 'linen', (.80, .79, .76), 0, 2, .8, (.05, .2), ex=1, drink=.6); M('card', 'cardboard', (.38, .25, .14), .8, 1.2, .6, (.05, .2), ex=1); M('plate', 'steel', (.12, .12, .125), 0, .8, .8, (.3, .55), .6, ex=1, wear=.5, drink=.1)
# ground
M('klinker', 'herringbone_pavement', (.125, .085, .070), .7, .5, 1., (.05, .35), road=1, kind=1); M('setts', 'cobblestone_square', (.120, .114, .104), .4, .62, 1.2, (.1, .4), road=1, kind=1); M('slabs', 'concrete_pavement_02', (.150, .147, .140), .2, .55, 1., (.05, .35), road=1, kind=2); M('gravel', 'gravel_floor_02', (.16, .150, .134), .3, .5, 1.3, (.02, .25), road=1, kind=1); M('ballast', 'gravel_floor_02', (.070, .062, .055), .4, .62, 1.6, (.02, .25), road=1, kind=1); M('concfl', 'concrete_floor_worn_001', (.17, .165, .155), .2, .4, 1., (.05, .4), road=1, kind=1); M('tarmac', 'asphalt_worn', (.105, .104, .102), .2, .28, 1., (.05, .35), road=1, kind=1)
M('paintline', 'plaster_white', (.42, .41, .38), 0, .5, .5, (.1, .3), ex=1, drink=.5, wear=.8)
M('grass', 'leafy_grass', (.062, .070, .030), .8, .5, 1.3, (.0, .25), shader='lit'); M('soil', 'leafy_grass', (.055, .045, .032), .3, .4, 1.3, (.0, .2), shader='lit')
# trees
M('bark', 'bark_platanus', (.12, .108, .092), .6, .66, 1.2, (.05, .35), shader='lit'); M('barkd', 'bark_platanus', (.050, .045, .038), .4, .8, 1.2, (.05, .35), shader='lit'); M('twigs', 'twigs', (.055, .050, .042), 1, 1, 0, (.05, .2), shader='litcut'); M('needle', 'leafy_grass', (.020, .032, .016), .5, .6, 1.5, (.0, .2), shader='lit'); M('hedge', 'leafy_grass', (.030, .042, .018), .7, .8, 1.5, (.0, .25), shader='lit'); M('straw', None, (.30, .25, .13), smo=(.2, .2), shader='lit')
# far away: haze does the rest
M('far', None, 1, smo=(.1, .1), ex=1); M('water', None, (.012, .017, .013), smo=(.95, .95), shader='water', wave=(.13, .05, .96), flow=(0, 1)); M('river', None, (.020, .030, .026), smo=(.95, .95), shader='water', wave=(.20, .7, .94), flow=(1, 0)); M('snow', None, 1, smo=(.1, .2), ex=1)
# prints, lights
M('print', 'grounds_print', 1, 1, 1, 0, (.12, .25), cut=.4, ex=1, drink=.4); M('printlit', 'grounds_print', 1, 1, 1, 0, (.6, .6), cut=.4, glow=(1, .96, .88, -90), ex=1); M('print2', 'grounds_print2', 1, 1, 1, 0, (.12, .25), cut=.4, ex=1, drink=.4); M('print2lit', 'grounds_print2', 1, 1, 1, 0, (.6, .6), cut=.4, glow=(1, .96, .88, -90), ex=1); M('lampcold', None, .8, smo=(.5, .5), glow=(.82, .92, 1, 3000), ex=1); M('lampwarm', None, .8, smo=(.5, .5), glow=(1, .72, .42, 1800), ex=1); M('bulb', None, .8, smo=(.5, .5), glow=(1, .62, .30, 900), ex=1); M('red', None, .4, smo=(.6, .6), glow=(1, .05, .03, 700), ex=1); M('green', None, .4, smo=(.6, .6), glow=(.1, 1, .35, 500), ex=1); M('neon', None, .6, smo=(.5, .5), glow=(1, .12, .10, 900), ex=1); M('neonb', None, .6, smo=(.5, .5), glow=(.15, .45, 1, 900), ex=1)
M('led', None, .5, smo=(.6, .6), ex=1); M('led_lit', None, .5, smo=(.6, .6), glow=(1, .80, .58, 24000), ex=1)
M('pane', None, .01, smo=(.95, .95), pane=1, room=[.62, 3.5, 0, 0]); M('pane_shop', None, .01, smo=(.95, .95), pane=1, room=[.35, 4.5, 1, 0]); M('pane_dim', None, .01, smo=(.95, .95), pane=1, room=[.40, 3.5, 0, .37]); M('pane_busy', None, .01, smo=(.95, .95), pane=1, room=[.78, 3.5, 0, .11]); M('pane_office', None, .01, smo=(.95, .95), pane=1, room=[.18, 6, 0, .7]); M('pane_cafe', None, .01, smo=(.95, .95), pane=1, room=[.95, 5.5, 1, .3])
for n, c in dict(white=(.55, .55, .54), silver=(.34, .35, .36), grey=(.12, .125, .13), black=(.012, .012, .014), red=(.20, .018, .018), blue=(.03, .06, .16), green=(.03, .075, .05), sand=(.32, .27, .19), yellow=(.55, .36, .03)).items(): M('car_' + n, None, c, smo=(.86, .86), ex=1, wear=.5, drink=.05)
for n in OWN:
    d = MATS[n]; m = MEAN.get(d['tex'] or '', [1, 1, 1]); l = .2126 * m[0] + .7152 * m[1] + .0722 * m[2]; whole = d['tex'] in ('grounds_print', 'grounds_print2', 'twigs')
    if d['tex'] and d['tex'] not in MEAN and not whole: print('no mean colour for', d['tex'])
    d['tint'] = [a if whole or not d['tex'] else a / max(l + (c - l) * d['sat'], .002) for a, c in zip(d['alb'], m)] + [1 if whole else d['sat']]
def write(path):
    keep = ('name', 'tex', 'tile', 'n', 'metal', 'wear', 'drink', 'dirt', 'kind', 'shader'); out = []
    for n in OWN:
        d = MATS[n]; q = {k: d[k] for k in keep if d.get(k) is not None}; q['shader'] = d.get('shader') or ('pane' if d.get('pane') else 'road' if d.get('road') else 'cut' if d.get('cut') else 'out'); q.update(tint=[round(x, 5) for x in d['tint']], smo=d['smo'], glow=list(d.get('glow', [])), room=list(d.get('room', [])), wave=list(d.get('wave', [])), flow=list(d.get('flow', []))); out.append(q)
    json.dump(dict(mats=out), open(path, 'w'), indent=None)
