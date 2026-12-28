"""Venue: what things are made of. tex: picture; size: metres it covers; tint: multiplies it; smooth: the mask's smoothness is stretched to this range (or a fixed value without a picture)."""
def _t(tex, size, tint=(1, 1, 1), smooth=(0, 1), **k): return dict(tex=tex, size=size, tint=list(tint), smooth=list(smooth), maps=True, **k)
def _p(tint, s=.4, metal=0, **k): return dict(tint=list(tint), smooth=[s, s], metal=metal, **k)
def _c(tint, s=(.25, .55), **k): return dict(tex='paint', size=1.1, tint=list(tint), smooth=list(s), maps=True, **k)
mats(dict(
    # the hall
    blk_brick=_t('blk_brick', 1.7), blk_plaster=_t('blk_plaster', 3), blk_ply=_t('blk_ply', 2.4), worn_edge=_t('worn_edge', [4, .05]), stage_top=_t('stage_top', 1, k4=True), pit_floor=_t('pit_floor', 1, k4=True), floor_hall=_t('hangar_concrete_floor', 3, (1.25, 1.2, 1.15), (.1, .75)),
    conc=_t('concrete_wall_008', 2.5), conc_dark=_t('concrete_wall_008', 2.5, (.34, .34, .35)), conc_floor=_t('concrete_floor_worn_001', 2.5, (1, .98, .95), (.05, .7)), red_brick=_t('red_brick_03', 1.35, (.8, .78, .78)),
    blk_paint=_c((.21, .21, .215)), blk_gloss=_c((.15, .15, .155), (.5, .75)), blk_metal=_t('blk_metal', 1), fabric_blk=_t('hessian_230', .5, (.24, .25, .29), (0, .2)), velvet=_t('velvet', .6, (.21, .21, .23), (0, .3), double=True), velvet_red=_t('velvet', .6, (.62, .10, .12), (0, .35), double=True), foam=_t('hessian_230', .3, (.17, .17, .19), (0, .1)),
    # plain things
    white_paint=_c((1, .98, .93)), grey_paint=_c((.55, .56, .56)), dark_grey=_c((.32, .33, .34)), red_paint=_c((.78, .11, .10), (.4, .7)), yellow_paint=_c((.98, .78, .12)), blue_paint=_c((.12, .24, .44)), green_paint=_c((.15, .33, .27)), cream_paint=_c((.95, .88, .72)), orange=_c((.95, .42, .10)), brown_paint=_c((.35, .22, .15)),
    steel=_t('steel', 1), galva=_t('galva', 1.2), chrome=_p((.86, .86, .86), .93, 1), alu=_t('steel', .7, (1.05, 1.05, 1.05), (0, .62)), brass=_t('steel', .8, (1.25, .98, .52), (0, .85)), iron=_p((.20, .20, .21), .38, .6),
    plast_blk=_c((.17, .17, .175), (.3, .55)), plast_grey=_c((.42, .43, .44), (.3, .55)), plast_white=_c((1, .99, .96), (.4, .65)), rubber=_c((.13, .13, .135), (.1, .3)), porcelain=_p((.93, .93, .91), .92), seat_blk=_p((.10, .10, .10), .6), leather_blk=_t('brown_leather', .8, (.42, .55, .80), (.2, .8)), leather_brown=_t('brown_leather', .8, (1, 1, 1), (.2, .8)),
    glass=dict(tint=[.92, .97, .95], smooth=[.96, .96], alpha='glass', opacity=.07), glass_frost=dict(tint=[.88, .92, .92], smooth=[.5, .5], alpha='glass', opacity=.75), glass_dirty=dict(tint=[.80, .84, .80], smooth=[.9, .9], alpha='glass', opacity=.16), mirror=_p((.34, .36, .36), .95, 1), btl_green=_p((.10, .22, .10), .93), btl_brown=_p((.23, .10, .04), .93), btl_clear=dict(tint=[.80, .88, .88], smooth=[.95, .95], alpha='glass', opacity=.22), amber=_p((.75, .42, .10), .9), water=dict(tint=[.75, .85, .88], smooth=[.97, .97], alpha='glass', opacity=.25),
    cup=_p((.86, .87, .84), .55), wax=_p((.93, .90, .80), .5),
    # rooms
    cream_brick=_t('cream_brick', 1.7), cream_plaster=_t('cream_plaster', 3), white_plaster=_t('painted_plaster_wall', 3, (1.18, 1.17, 1.10)), grey_plaster=_t('white_plaster_02', 3), facade=_t('beige_wall_001', 3, (1.32, 1.34, 1.36)), facade_old=_t('painted_worn_brick', 2.2, (1.10, 1.13, 1.32)), facade_grey=_t('grey_plaster_02', 4, (1.25, 1.22, 1.18)), damaged=_t('damaged_plaster', 2.6),
    lino_grey=_t('lino_grey', 2), ceil_tile=_t('ceil_tile', 1.2), tile_metro=_t('tile_metro', 1.6), tile_white=_t('tile_white', 1.5), tile_floor=_t('tile_floor', 1.6), tile_green=_t('tile_green', 1.56), tile_cement=_t('tile_cement', 1.6), tile_red=_t('tile_red', 1.6), terrazzo=_t('terrazzo_tiles', 2), cork=_t('cork', .8), ceil_white=_t('painted_plaster_wall', 3, (1.2, 1.2, 1.15), (0, .4)),
    parquet=_t('herringbone_parquet', 2, (.85, .80, .74), (.1, .85)), planks=_t('old_wooden_floor_02', 2.4, (1.1, 1.05, 1)), floor_wood=_t('wood_floor_worn', 2.4, (.8, .74, .68)), wood_counter=_t('wood_table_worn', 1.5, (1, 1, 1), (.1, .95)), wood_dark=_t('wood_table_001', 1.2, (1.1, 1, .95)), oak=_t('oak_veneer_01', 1.2), ply=_t('plywood', 2.4), rosewood=_t('rosewood_veneer1', 1.2, (.8, .8, .8)),
    # gear
    case=_t('case', .8), case_blue=_t('case', .8, (1.0, 1.5, 2.6)), case_red=_t('case', .8, (3, .9, .8)), carpet=_t('dirty_carpet', 1.6, (.9, .9, .95), (0, .2)), towel_w=_t('towel', .35, (1, 1, .98)), towel_b=_t('towel', .35, (.10, .10, .11)), cloth_blk=_t('cotton_jersey', .3, (.17, .20, .21), (0, .25), double=True), cloth_white=_t('cotton_jersey', .3, (1.2, 1.45, 1.5), (0, .25), double=True), cloth_grey=_t('cotton_jersey', .3, (.5, .6, .62), (0, .25), double=True), paper=_p((.92, .91, .88), .25), card=_p((.62, .47, .32), .2), tape_w=_p((.88, .87, .82), .35), tape_y=_p((.90, .74, .10), .4), tape_b=_p((.07, .07, .075), .5),
    # outside
    cobble=_t('patterned_cobblestone', 3), cobble2=_t('cobblestone_floor_08', 2.4, (.8, .8, .8)), slates=_t('grey_roof_01', 3), zinc=_t('galva', 2.4, (.95, .98, 1.02), (0, .55)), rusty=_t('rust_coarse_01', 1.5), soil=_t('dirty_carpet', .6, (.7, .5, .35), (0, .1)),
    # food
    food_dal=_p((.80, .45, .10), .6), food_green=_p((.22, .38, .10), .5), food_rice=_p((.93, .90, .80), .35), food_meat=_p((.45, .22, .09), .6), food_soup=_p((.85, .42, .08), .75), food_bread=_p((.72, .46, .20), .25), food_pie=_p((.75, .50, .22), .45), food_red=_p((.62, .10, .07), .6),
    void=_p((0, 0, 0), 0),
    leaf=_p((.14, .24, .08), .35), flame=dict(tint=[.4, .6, 1], smooth=[0, 0], emit=[.3, .5, 1]),
    stickers=dict(tex='stickers', size=1, tint=[1, 1, 1], smooth=[.45, .45], alpha='clip'), papers=dict(tex='papers', size=1, tint=[1, 1, 1], smooth=[.2, .2], alpha='clip'), posters=dict(tex='posters', size=1, tint=[1, 1, 1], smooth=[.3, .3], alpha='clip'), scrawl=dict(tex='scrawl', size=1, tint=[1, 1, 1], smooth=[.35, .35], alpha='fade'), glow=dict(tex='glow', size=1, tint=[.3, .3, .3], smooth=[.7, .7], emit=[1, 1, 1], emit_tex=True),
))
for g in LIB.values():                                                           # the downloaded props bring their own
    for n in g.by:
        if n.startswith('ph_'): MATS.setdefault(n, dict(tex=n[3:], size=1, tint=[1, 1, 1], smooth=[0, 1], maps=True, alpha='clip' if (tex_file(n[3:], '_d') or '').endswith('.png') else ''))
for k in ('stickers', 'papers', 'posters', 'scrawl', 'glow'): atlas(k, HERE + '/%s.json' % k)
def write_mats(): json.dump(dict(mats=[dict(name=k, tex=v.get('tex', ''), size=list(v['size']) if isinstance(v.get('size'), (list, tuple)) else [v.get('size', 1)] * 2, tint=v['tint'], smooth=v['smooth'], metal=v.get('metal', 0), alpha=v.get('alpha', ''), opacity=v.get('opacity', 1), emit=v.get('emit', []), emit_tex=v.get('emit_tex', False), dbl=v.get('double', False), k4=v.get('k4', False)) for k, v in MATS.items()]), open(ART + '/Mesh/mats.json', 'w'))
for m in list(bpy.data.materials):
    if m.name.startswith('v_'): bpy.data.materials.remove(m)
for m in list(bpy.data.meshes):
    if m.name.startswith('p_') and m.users == 0: bpy.data.meshes.remove(m)
    elif m.name.startswith('p_'): m.name = 'old_' + m.name
for i in bpy.data.images:
    if i.source == 'FILE': i.reload()
print(len(MATS), 'materials')
