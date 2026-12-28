"""Rooms: the few surfaces La Maroquinerie does not have, from Poly Haven (CC0), 2k, masks at 1k. Run with Tools/Venue/.venv/bin/python. Files already there are left alone."""
import importlib.util, io, os, sys, urllib.request
import numpy as np
from PIL import Image
H = os.path.dirname(os.path.abspath(__file__)); s = importlib.util.spec_from_file_location('fetch', H + '/../Venue/fetch.py'); F = importlib.util.module_from_spec(s); s.loader.exec_module(F); OUT = H + '/../../Assets/DS/Art/Sites/Rooms/Tex'; os.makedirs(OUT, exist_ok=True)
SURF = 'concrete_block_wall box_profile_metal_sheet raw_plank_wall castle_brick_02_red red_bricks_04 clay_roof_tiles_02 brown_brick_02'.split(); GREY = {'box_profile_metal_sheet': 128, 'concrete_block_wall': 190}                       # painted by our own tints, so the picture itself has no colour
def one(i):
    o = '%s/%s' % (OUT, i)
    if os.path.exists(o + '_m.png'): return
    d = F.info(i); k = next(k for k in ('Diffuse', 'diff', 'col', 'col_1', 'col_01', 'coll1') if k in d); disp = d.get('Displacement')
    for e, u in (('_d', d[k]['2k']['jpg']['url']), ('_n', d['nor_gl']['2k']['jpg']['url'])):
        im = Image.open(io.BytesIO(F.get(u))).convert('RGB')
        if e == '_d' and i in GREY: g = np.asarray(im.convert('L')).astype(float); im = Image.fromarray(np.clip(g / g.mean() * GREY[i], 0, 255).astype(np.uint8)).convert('RGB')
        im.save(o + e + '.jpg', quality=88)
    F.pack(F.get(d['arm']['1k']['jpg']['url']), F.get(disp['1k']['jpg']['url']) if disp else None, o + '_m.png')
for i in sys.argv[1:] or SURF:
    try: one(i); print(i)
    except Exception as e: print('FAIL', i, e)
