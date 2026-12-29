"""Rooms: the second box of borrowed things (Poly Haven, CC0), shared by all houses. First  Tools/Venue/.venv/bin/python Tools/Sites/rooms_more.py  (downloads, small pictures), then  zsh Tools/Sites/rooms_more.sh  (thins them out in Blender, writes Mesh/more.dsm)."""
import json, os, sys
H = os.path.dirname(os.path.abspath(__file__)); DL = '/private/tmp/ds_rooms'; PROP = H + '/../../Assets/DS/Art/Sites/Rooms/Prop'
WANT = dict(marble_bust_01=3000, BarberShopChair_01=4500, horse_statue_01=3000, television_02=1500, vintage_radio_transceiver=1500, old_bed_frame=3000, vintage_day_bed=3500, vintage_grandfather_clock_01=2500, ornate_mirror_01=3000, wine_barrel_01=1600, wooden_barrels_01=3000, lifebuoy=900, life_jacket=1500, outdoor_table_chair_set_01=5000, modern_arm_chair_01=3000, mid_century_lounge_chair=3500,
    painted_wooden_sofa=2500, vintage_suitcase=1500, concrete_cat_statue=1600, garden_gnome=1800, rubber_duck_toy=700, wooden_bookshelf_worn=2500, ClassicConsole_01=2500, CoffeeCart_01=5000, boombox=1800, gothic_statue=3500, metal_tool_chest=1800, bench_vice_01=1600, drill_press_01=2500, fancy_picture_frame_01=1200, wooden_picnic_table=1600, wooden_bucket_01=1200, brass_candleholders=1800,
    ship_pinnace=5000, bull_head=2500, wooden_lantern_01=1500, vintage_telephone_wall_clock=1800, street_lamp_01=2500, covered_car=3500, tool_cart=2500, Chandelier_03=6000, chinese_screen_panels=2000, baseball_bat=400, vintage_oil_lamp=1500, brass_goblets=900, Rockingchair_01=2500, CoffeeTable_01=1500, wooden_crate_02=900, trowel_01=500)
if __name__ == '__main__' and 'bpy' not in sys.modules:
    import importlib.util, concurrent.futures as cf
    from PIL import Image
    s = importlib.util.spec_from_file_location('fetch', H + '/../Venue/fetch.py'); F = importlib.util.module_from_spec(s); s.loader.exec_module(F); F.H = DL; F.ART = DL + '/art'; os.makedirs(PROP, exist_ok=True)
    with cf.ThreadPoolExecutor(5) as ex: [print('FAIL', r) for r in ex.map(F.safe, [(F.prop, i) for i in WANT]) if r]
    n = 0
    for f in sorted(os.listdir(F.ART + '/Prop')):
        im = Image.open(F.ART + '/Prop/' + f); side = 512 if f[:-4].endswith(('_m', '_n')) else 1024; im.thumbnail((side, side), Image.LANCZOS); o = PROP + '/' + f; im.save(o, **(dict(quality=86) if f.endswith('.jpg') else dict(compress_level=9))); n += os.path.getsize(o)
    print(len(os.listdir(PROP)), 'pictures', round(n / 1e6, 1), 'MB')
elif 'bpy' in sys.modules and globals().get('MORE_BUILD'):
    was_ = HERE; HERE = DL; new_ = []
    for i_, t_ in WANT.items():
        if not os.path.exists(DL + '/dl/%s/done' % i_): print('no', i_); continue
        try: new_ += load(i_, t_)
        except Exception as e: print('FAIL', i_, repr(e)[:160])
    HERE = was_; write_dsm(OUT + '/Mesh/more.dsm', [(n, LIB[n]) for n, _, _ in new_]); used_ = {m for n, _, _ in new_ for m in LIB[n].by}
    json.dump(dict(meshes=[dict(name=n, size=s, tris=t) for n, s, t in new_], mats={m: MATS[m] for m in used_}), open(OUT + '/Mesh/more_mats.json', 'w')); print(' '.join('%s:%sx%sx%s' % (n, *s) for n, s, _ in new_)); print(round(os.path.getsize(OUT + '/Mesh/more.dsm') / 1e6, 1), 'MB')
