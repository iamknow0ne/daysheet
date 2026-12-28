"""Venue: the downloaded props, thinned out and turned to face -z."""
PH = {  # id: (triangles, turn, split, scale)
}
import json as _j
module('ph'); names = []; size_of = globals().setdefault('SIZE', {})
heavy = {'potted_plant_01': 9000, 'potted_plant_02': 9000, 'potted_plant_04': 9000, 'shrub_01': 7000, 'shrub_02': 7000, 'shrub_04': 7000, 'pachira_aquatica_01': 9000, 'calathea_orbifolia_01': 8000, 'fern_02': 7000, 'Sofa_01': 7000, 'sofa_02': 7000, 'sofa_03': 7000}
small = {k: 1200 for k in 'lemon food_apple_01 food_kiwi_01 food_lime_01 bananas croissant cigarette_pack medical_tape brass_pan_01 brass_pot_01 pot_enamel_01 wooden_bowl_01 wooden_bowl_02 yellow_onion clipboard hamburger_buns dustpan plunger wall_clock fire_alarm office_notepads'.split()}
split = {'wine_bottles_01', 'modular_industrial_pipes_01', 'modular_airduct_circular_01', 'mounted_fluorescent_lights', 'stationery_supplies', 'office_notepads', 'book_encyclopedia_set_01', 'planter_box_01', 'planter_box_02', 'shrub_01', 'shrub_02', 'shrub_04', 'pachira_aquatica_01', 'metal_trash_can', 'fern_02', 'calathea_orbifolia_01', 'cardboard_box_01', 'trashbag'}
for i in sorted(os.listdir(HERE + '/dl')):
    if not os.path.exists(HERE + '/dl/%s/done' % i) or i in ('modular_electric_cables', 'chess_set'): continue
    try: got = load(i, heavy.get(i, small.get(i, 4500)), i in split)
    except Exception as e: print('FAIL', i, repr(e)[:160]); continue
    for n, s, t in got: names.append(n); size_of[n] = s
PARTS_OF['ph'] = names; finish(True); _j.dump(size_of, open(HERE + '/dl/sizes.json', 'w'))
print(' '.join('%s:%sx%sx%s' % (n, *size_of[n]) for n in names))
# a table of everything, to look at
n = 0
for k in names:
    c = pmesh(k); s = max(size_of[k]); f = 1 / max(s, .01) * .85; o = bpy.data.objects.new('show_' + k, c); m = T((n % 16) * 1.1, 0, (n // 16) * 1.25 - 60, 0, f); show(o, m); n += 1
rows = -(-n // 16)
import math as _m
for part in range(2):
    z0 = -60 + part * rows / 2 * 1.25; zc = z0 + (rows / 2 - 1) * .5 * 1.25
    snap('ph%d' % part, (8.2, 9.5, zc - 9), (8.2, 0, zc - .3), 30, 1800, 1100)
