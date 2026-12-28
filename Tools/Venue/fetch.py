#!/usr/bin/env python3
"""Venue: fetches CC0 surfaces and props from Poly Haven. Surfaces (2k) -> Assets/DS/Art/Venue/Tex/<id>_d.jpg _n.jpg _m.png (metal, occlusion, height, smoothness).
Props (1k maps) -> Tools/Venue/dl/<id>/ (model for Blender) and Assets/DS/Art/Venue/Prop/<material>_d/_n/_m. Files already there are left alone."""
import concurrent.futures as cf, io, json, os, sys, urllib.request as u
import numpy as np
from PIL import Image
H = os.path.dirname(os.path.abspath(__file__)); ART = os.path.join(H, '../../Assets/DS/Art/Venue'); HEAD = {'User-Agent': 'ds-game'}
SURF = '''painted_brick whitewashed_brick white_bricks painted_worn_brick factory_brick painted_concrete painted_concrete_02 concrete_floor_painted concrete_floor_worn_001 hangar_concrete_floor
concrete_wall_008 concrete_wall_004 damaged_plaster painted_plaster_wall peeling_painted_wall plastered_wall_04 white_plaster_02 white_plaster_rough_01 beige_wall_001 black_painted_planks plywood wood_floor_worn dark_wooden_planks
herringbone_parquet old_wooden_floor_02 wood_table_worn wood_table_001 oak_veneer_01 linoleum_brown old_linoleum_flooring_01 interior_tiles long_white_tiles square_tiles_02 square_tiled_wall worn_tile_floor dirty_tiles old_mosaic_floor
terrazzo_tiles rubber_tiles metal_plate patterned_cobblestone cobblestone_floor_08 grey_roof_01 velour_velvet hessian_230 dirty_carpet terry_cloth rusty_painted_metal grey_plaster_02 red_brick_03 ceiling_interior cotton_jersey
rosewood_veneer1 brown_leather yellow_plaster rust_coarse_01'''.split()
PROP = '''Sofa_01 sofa_02 sofa_03 ArmChair_01 GreenChair_01 SchoolChair_01 WoodenChair_01 painted_wooden_chair_01 painted_wooden_chair_02 dining_chair_02 bar_chair_round_01 metal_stool_01 metal_stool_02 wooden_stool_01 wooden_stool_02
coffee_table_round_01 industrial_coffee_table CoffeeTable_01 WoodenTable_01 WoodenTable_02 WoodenTable_03 wooden_table_02 small_wooden_table_01 round_wooden_table_01 round_wooden_table_02 gallinera_chair gallinera_table side_table_01 metal_office_desk desk_lamp_arm_01
drawer_cabinet steel_frame_shelves_01 steel_frame_shelves_03 painted_wooden_shelves wooden_display_shelves_01 vintage_electric_kettle vintage_microwave electric_stove brass_pan_01 brass_pot_01 pot_enamel_01 wooden_bowl_01 wooden_bowl_02 wooden_cutting_board
carrot_cake croissant bananas lemon food_apple_01 food_kiwi_01 wine_bottles_01 CheeseBox_01 jug_01 plastic_thermos standing_chalkboard_01 hanging_industrial_lamp caged_hanging_light industrial_caged_sconce industrial_pipe_lamp mounted_fluorescent_lights
modern_ceiling_lamp_01 fire_alarm korean_fire_extinguisher_01 security_camera_01 power_box_01 modular_industrial_pipes_01 modular_airduct_circular_01 modular_electric_cables exterior_aircon_unit plastic_crate_01 plastic_crate_02 plastic_crate_03 cardboard_box_01 trashbag
metal_trash_can WetFloorSign_01 plastic_broom dustpan plunger bleach_bottle all_purpose_cleaner multi_cleaner_5_litre wooden_ladder_02 hand_truck metal_toolbox medical_box clipboard binder_notebook office_notepads stationery_supplies classic_laptop wall_clock
dartboard cigarette_pack medical_tape Television_01 potted_plant_01 potted_plant_02 potted_plant_04 planter_box_01 planter_box_02 shrub_01 shrub_02 shrub_04 pachira_aquatica_01 plastic_monobloc_chair_01 throw_pillows_01 hanging_picture_frame_01 worn_metal_rack
chess_set painted_wooden_bench calathea_orbifolia_01 yellow_onion hamburger_buns food_lime_01 wicker_basket_01 book_encyclopedia_set_01 painted_wooden_cabinet old_tyre fern_02 CashRegister_01 modern_wooden_cabinet folding_wooden_stool'''.split()

def get(url, tries=4):
    for k in range(tries):
        try: return u.urlopen(u.Request(url, headers=HEAD), timeout=120).read()
        except Exception as e: err = e
    raise IOError('%s %s' % (url, err))
def info(i): return json.loads(get('https://api.polyhaven.com/files/' + i))
def grey(b, size=None):
    a = np.asarray(Image.open(io.BytesIO(b))).astype(np.float32); a = a[..., 0] if a.ndim == 3 else a
    if a.max() > 255: a = a / 257
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)); return im.resize(size, Image.LANCZOS) if size and im.size != size else im
def pack(arm, disp, path):
    a = np.asarray(Image.open(io.BytesIO(arm)).convert('RGB')); h, w = a.shape[:2]; d = np.full((h, w), 128, np.float32)
    if disp: d = np.asarray(grey(disp, (w, h))).astype(np.float32); lo, hi = np.percentile(d, (1, 99)); d = np.clip((d - lo) / max(hi - lo, 1) * 255, 0, 255)
    Image.fromarray(np.dstack([a[..., 2], a[..., 0], d.astype(np.uint8), 255 - a[..., 1]]).astype(np.uint8), 'RGBA').save(path, compress_level=4)
def surface(i):
    o = f'{ART}/Tex/{i}'; os.makedirs(ART + '/Tex', exist_ok=True)
    if os.path.exists(o + '_m.png'): return
    d = info(i); key = next(k for k in ('Diffuse', 'diff', 'col', 'col_1', 'col_01', 'coll1') if k in d)
    open(o + '_d.jpg', 'wb').write(get(d[key]['2k']['jpg']['url'])); open(o + '_n.jpg', 'wb').write(get(d['nor_gl']['2k']['jpg']['url'])); disp = d.get('Displacement')
    pack(get(d['arm']['2k']['jpg']['url']), get(disp['1k']['jpg']['url']) if disp else None, o + '_m.png')
KEYS = ('_diff_', '_nor_gl_', '_arm_', '_alpha_', '_rough_', '_metal_', '_ao_', '_col_', '_opacity_', '_emissive_', '_emission_', '_mask_')
def prop(i):
    o = f'{H}/dl/{i}'; t = ART + '/Prop'; os.makedirs(o, exist_ok=True); os.makedirs(t, exist_ok=True)
    if os.path.exists(o + '/done'): return
    q = info(i); q = (q['fbx'].get('1k') or list(q['fbx'].values())[0])['fbx']; open(f'{o}/{i}.fbx', 'wb').write(get(q['url'])); part = {}
    for n, v in q.get('include', {}).items():
        s = os.path.splitext(os.path.basename(n))[0]
        for k in KEYS:
            if k in s + '_': part.setdefault((s + '_').split(k)[0], {})[k.strip('_')] = v['url'].replace('/exr/', '/jpg/').replace('.exr', '.jpg'); break
    for base, m in part.items():
        f = f'{t}/{base}'; c = m.get('diff') or m.get('col')
        if not c: continue
        rgb = Image.open(io.BytesIO(get(c))).convert('RGB'); al = m.get('alpha') or m.get('opacity')
        if al: a = grey(get(al), rgb.size); rgb = rgb.convert('RGBA'); rgb.putalpha(a); rgb.save(f + '_d.png', compress_level=4)
        else: rgb.save(f + '_d.jpg', quality=93)
        if 'nor_gl' in m: Image.open(io.BytesIO(get(m['nor_gl']))).convert('RGB').save(f + '_n.jpg', quality=93)
        if 'arm' in m: pack(get(m['arm']), None, f + '_m.png')
        elif 'rough' in m:
            r = np.asarray(grey(get(m['rough']))); me = np.asarray(grey(get(m['metal']), r.shape[::-1])) if 'metal' in m else 0 * r; ao = np.asarray(grey(get(m['ao']), r.shape[::-1])) if 'ao' in m else 0 * r + 255
            Image.fromarray(np.dstack([me, ao, 0 * r + 128, 255 - r]).astype(np.uint8), 'RGBA').save(f + '_m.png', compress_level=4)
        e = m.get('emissive') or m.get('emission')
        if e: open(f + '_e.jpg', 'wb').write(get(e))
    json.dump(list(part), open(o + '/done', 'w'))
def safe(j):
    f, i = j
    try: f(i); return None
    except Exception as e: return '%s: %s' % (i, str(e)[:120])
if __name__ == '__main__':
    jobs = [(surface, i) for i in SURF] + [(prop, i) for i in PROP]
    if len(sys.argv) > 2: jobs = [(surface if sys.argv[1] == 'surf' else prop, i) for i in sys.argv[2:]]
    with cf.ThreadPoolExecutor(6) as ex:
        for n, r in enumerate(ex.map(safe, jobs)):
            if r: print('FAIL', r, flush=True)
            if n % 20 == 19: print(n + 1, 'of', len(jobs), flush=True)
    print('done', flush=True)
