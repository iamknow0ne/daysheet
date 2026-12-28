"""Rooms: what the other houses are made of, on top of Tools/Venue/mats.py. A picture is looked for in Sites/Rooms/Tex, then in the street's, then in La Maroquinerie's."""
def paint(r, g, b, s=(.25, .55)): return _c((r, g, b), s)
mats(dict(
    # walls
    block_white=_t('concrete_block_wall', 1.9, (1.02, 1.0, .94), (.05, .5)), block_grey=_t('concrete_block_wall', 1.9, (.62, .62, .61), (0, .35)), block_yellow=_t('concrete_block_wall', 1.9, (1.0, .72, .20), (.1, .55)), block_blue=_t('concrete_block_wall', 1.9, (.20, .42, .66), (.1, .55)), block_black=_t('concrete_block_wall', 1.9, (.13, .13, .135), (.1, .5)),
    brick_north=_t('red_bricks_04', 1.8, (1.05, .92, .86), (0, .4)), brick_dutch=_t('red_bricks_04', 1.8, (.72, .60, .56), (0, .4)), brick_works=_t('brown_brick_02', 1.25, (.60, .62, .66), (0, .4)), brick_ox=_t('cream_brick', 1.7, (.42, .105, .095), (.05, .6)), brick_white=_t('cream_brick', 1.7, (1.12, 1.12, 1.1), (.05, .5)), brick_black=_t('cream_brick', 1.7, (.17, .17, .18), (.05, .6)), brick_cellar=_t('castle_brick_02_red', 2.0, (.95, .90, .86), (0, .5)), brick_cellar_dark=_t('castle_brick_02_red', 2.0, (.40, .37, .36), (.1, .7)),
    lintel=_t('concrete_wall_008', 2.5, (1.35, 1.34, 1.28), (0, .35)), stone_base=_t('concrete_wall_008', 2.0, (.72, .71, .68), (0, .35)),
    sheet=_t('box_profile_metal_sheet', 2.0, (1, 1, 1), (.05, .6)), sheet_dark=_t('box_profile_metal_sheet', 2.0, (.30, .31, .32), (.05, .55)), sheet_white=_t('box_profile_metal_sheet', 2.0, (1.5, 1.5, 1.45), (.05, .55)), sheet_red=_t('box_profile_metal_sheet', 2.0, (.95, .26, .18), (.05, .55)), sheet_blue=_t('box_profile_metal_sheet', 2.0, (.22, .42, .72), (.05, .55)), sheet_green=_t('box_profile_metal_sheet', 2.0, (.25, .48, .36), (.05, .55)), sheet_ochre=_t('box_profile_metal_sheet', 2.0, (1.1, .74, .22), (.05, .55)),
    boards=_t('raw_plank_wall', 2.4, (1, .95, .88), (0, .4)), boards_dark=_t('raw_plank_wall', 2.4, (.42, .36, .31), (0, .45)), boards_white=_t('raw_plank_wall', 2.4, (1.6, 1.6, 1.5), (0, .35)), timber=_t('raw_plank_wall', 1.6, (.92, .72, .50), (.05, .5)), timber_dark=_t('raw_plank_wall', 1.6, (.28, .20, .15), (0, .4)),
    corten=_t('rust_coarse_01', 2.6, (1.0, .80, .66), (0, .35)), corten_dark=_t('rust_coarse_01', 2.6, (.52, .42, .36), (0, .35)), tiles_red=_t('clay_roof_tiles_02', 2.6, (.95, .80, .72), (0, .35)), tiles_dark=_t('clay_roof_tiles_02', 2.6, (.36, .36, .38), (0, .4)),
    stucco=_t('painted_plaster_wall', 3, (1.16, 1.09, .94), (0, .45)), stucco_warm=_t('painted_plaster_wall', 3, (1.05, .86, .62), (0, .45)), stucco_green=_t('painted_plaster_wall', 3, (.42, .56, .47), (0, .5)), stucco_red=_t('painted_plaster_wall', 3, (.52, .15, .13), (0, .5)), gilt=_t('steel', .8, (1.05, .74, .34), (0, .62)), black_wall=_t('painted_plaster_wall', 3, (.115, .115, .12), (.05, .55)), charcoal=_t('painted_plaster_wall', 3, (.22, .22, .23), (.05, .5)),
    woodwool=_t('hessian_230', .9, (1.05, 1.02, .92), (0, .1)), gypsum=_t('painted_plaster_wall', 3, (1.18, 1.18, 1.14), (0, .3)),
    # floors
    sport=_t('lino_grey', 2, (1.7, 1.15, .62), (.25, .85)), sport_green=_t('lino_grey', 2, (.55, 1.1, .75), (.25, .85)), lino_red=_t('lino_grey', 2, (1.5, .42, .30), (.2, .8)), lino_dark=_t('lino_grey', 2, (.42, .42, .44), (.2, .8)), lino_warm=_t('lino_grey', 2, (1.35, 1.15, .85), (.2, .8)), conc_polish=_t('concrete_floor_worn_001', 2.5, (.78, .77, .75), (.2, .95)), conc_black=_t('concrete_floor_worn_001', 2.5, (.30, .30, .31), (.15, .9)), floor_black=_t('wood_floor_worn', 2.4, (.20, .19, .19), (.1, .85)),
    # paint
    p_red=paint(.78, .10, .09, (.4, .7)), p_yellow=paint(.98, .72, .08, (.35, .65)), p_blue=paint(.08, .26, .62, (.35, .65)), p_sky=paint(.36, .66, .84, (.35, .65)), p_green=paint(.10, .46, .26, (.35, .65)), p_mint=paint(.55, .80, .68, (.3, .6)), p_orange=paint(.94, .38, .08, (.35, .65)), p_pink=paint(.92, .48, .60, (.35, .65)), p_ox=paint(.36, .075, .065, (.3, .6)), p_white=paint(1, .99, .96, (.35, .6)), p_teal=paint(.06, .34, .36, (.35, .6)), p_grey=paint(.50, .51, .52, (.3, .6)), p_anthracite=paint(.17, .18, .19, (.3, .55)), p_cream=paint(.96, .88, .70, (.3, .55)), p_brown=paint(.26, .15, .09, (.3, .6)), p_olive=paint(.30, .33, .18, (.25, .5)),
    tape_blue=_p((.10, .30, .72), .5), tape_red=_p((.78, .12, .10), .5), tape_green=_p((.12, .48, .22), .5), tape_white=_p((.92, .91, .87), .5), tape_yellow=_p((.95, .75, .10), .5),
    poly=dict(tint=[.80, .88, .86], smooth=[.45, .45], alpha='glass', opacity=.62), glass_red=dict(tint=[.75, .10, .06], smooth=[.9, .9], alpha='glass', opacity=.6), crystal=dict(tint=[.96, .95, .90], smooth=[.97, .97], alpha='glass', opacity=.32), curtain_red=_t('velvet', .6, (.62, .10, .12), (0, .3), double=True), curtain_green=_t('velvet', .6, (.12, .36, .22), (0, .3), double=True), curtain_cream=_t('cotton_jersey', .5, (1.15, 1.3, 1.15), (0, .2), double=True), curtain_blue=_t('velvet', .6, (.14, .22, .50), (0, .3), double=True),
    fabric_red=_t('hessian_230', .5, (.95, .20, .14), (0, .2)), fabric_blue=_t('hessian_230', .5, (.25, .48, .95), (0, .2)), mat_blue=paint(.10, .28, .58, (.45, .65)), foam_grey=_t('hessian_230', .3, (.45, .46, .50), (0, .1)), net=_p((.85, .85, .82), .3),
    asphalt_in=_t('asphalt', 2.5, (.9, .9, .9), (0, .5)), grating=_t('blk_metal', 1, (2.4, 2.4, 2.4), (.1, .6)),
))
SIGN = globals().get('SPEC', {}).get('id', 'none')
for f_ in [SIGN] + [q[:-5] for q in os.listdir(SITES + '/signs') if q.endswith('.json')]: MATS['sign_' + f_] = dict(tex='sign_' + f_, size=1, tint=[1, 1, 1], smooth=[.3, .3], alpha='clip')
def own_atlas():
    f = SITES + '/signs/%s.json' % SIGN
    if os.path.exists(f): atlas('sign', f); ATLAS['sign_' + SIGN] = ATLAS['sign']
own_atlas()
def sign(item, x, y, z, n, w=.24, roll=0, lift=.003, curl=0):
    """Something out of this house's own printed matter."""
    if item not in ATLAS.get('sign', {}): print('no sign', item); return
    card('sign_' + SIGN, item, (x, y, z), n, w, roll, lift=lift, curl=curl)
def lsign(item, x, y, w=.24, z=0, roll=0, lift=.004): sign(item, x, y, z, (0, 0, -1), w, roll, lift)
