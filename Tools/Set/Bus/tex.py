#!/usr/bin/env python3
"""Surfaces for the bus and the street: copied from the owner's other projects (all CC0) or fetched from Poly Haven and ambientCG (CC0),
packed for HDRP.  <name>_d.jpg colour, _n.jpg normal (OpenGL), _m.png metal, occlusion, height, smoothness.
Run with ~/vibecoding/Pave/Tools/.venv/bin/python Tools/Set/Bus/tex.py. Files that exist are kept."""
import concurrent.futures as cf, glob, io, json, os, sys, urllib.request as u, zipfile
import numpy as np
from PIL import Image
P = os.path.realpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../..')); V = os.path.expanduser('~/vibecoding/')
OUT = {'b': P + '/Assets/DS/Art/Set/BusTex/', 's': P + '/Assets/DS/Art/Set/StreetTex/'}
for o in OUT.values(): os.makedirs(o, exist_ok=True)
def get(url, n=4):
    for k in range(n):
        try: return u.urlopen(u.Request(url, headers={'User-Agent': 'ds-game'}), timeout=180).read()
        except Exception as e: err = e
    print('FAIL', url, err, flush=True)
def im(x): return Image.open(io.BytesIO(x) if isinstance(x, bytes) else x)
def g(x, s):
    if x is None: return None
    a = np.asarray(im(x)).astype(np.float32)
    if a.ndim == 3: a = a[..., 0]
    if a.max() > 255: a = a / 257
    return np.asarray(Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).resize(s, Image.LANCZOS))
def save(out, name, d, n, rough, ao=None, met=None, hgt=None, size=2048):
    o = OUT[out] + name; c = im(d).convert('RGB'); c.thumbnail((size, size), Image.LANCZOS); s = c.size; c.save(o + '_d.jpg', quality=93)
    N = im(n).convert('RGB'); N.thumbnail((size, size), Image.LANCZOS); N.save(o + '_n.jpg', quality=95)
    r = g(rough, s); z = np.zeros(s[::-1], np.uint8); a = g(ao, s); m = g(met, s); h = g(hgt, s)
    if h is not None: lo, hi = np.percentile(h, (1, 99)); h = np.clip((h.astype(np.float32) - lo) / max(hi - lo, 1) * 255, 0, 255).astype(np.uint8)
    Image.fromarray(np.dstack([z if m is None else m, z + 255 if a is None else a, z + 128 if h is None else h, 255 - r]), 'RGBA').save(o + '_m.png', compress_level=4)
def ph(out, name, i, size=2048):
    d = json.loads(get('https://api.polyhaven.com/files/' + i)); r = '2k'; k = next(k for k in ('Diffuse', 'diff', 'col', 'col_1', 'col_01', 'coll1') if k in d)
    a = get(d['arm'][r]['jpg']['url']); q = Image.open(io.BytesIO(a)).convert('RGB').split(); b = []
    for c in q: f = io.BytesIO(); c.save(f, 'PNG'); b.append(f.getvalue())
    save(out, name, get(d[k][r]['jpg']['url']), get(d['nor_gl'][r]['jpg']['url']), b[1], b[0], b[2], get(d['Displacement'][r]['jpg']['url']) if 'Displacement' in d else None, size)
def acg(out, name, i, size=2048):
    z = zipfile.ZipFile(io.BytesIO(get(f'https://ambientcg.com/get?file={i}_2K-JPG.zip'))); f = lambda k: next((z.read(n) for n in z.namelist() if n.endswith(k + '.jpg')), None)
    save(out, name, f('_Color'), f('_NormalGL'), f('_Roughness'), f('_AmbientOcclusion'), f('_Metalness'), f('_Displacement'), size)
def disk(out, name, i, size=2048):
    f = lambda k: next(iter(glob.glob(V + f'ZombieBagarre-work/Arms/Tools/dl/tex/{i}/*_{k}.jpg')), None)
    save(out, name, f('Color'), f('NormalGL'), f('Roughness'), f('AmbientOcclusion'), f('Metalness'), f('Displacement'), size)
def copy(out, name, base, size=2048):
    """d, n and an HDRP mask that are packed already"""
    b = V + base; d = next(f for e in ('_d.jpg', '_d.png') for f in [b + e] if os.path.exists(f)); n = next((f for e in ('_n.jpg', '_n.png') for f in [b + e] if os.path.exists(f)), None); m = next(f for e in ('_k.png', '_m.png') for f in [b + e] if os.path.exists(f)); o = OUT[out] + name
    c = im(d); a = c.mode == 'RGBA' and np.asarray(c)[..., 3].min() < 250; c = c.convert('RGBA' if a else 'RGB'); c.thumbnail((size, size), Image.LANCZOS); c.save(o + ('_d.png' if a else '_d.jpg'), **({} if a else dict(quality=93)))
    if n: k = im(n).convert('RGB'); k.thumbnail((size, size), Image.LANCZOS); k.save(o + '_n.jpg', quality=95)
    k = im(m).convert('RGBA'); k.thumbnail((size, size), Image.LANCZOS); k.save(o + '_m.png', compress_level=4)
W = 'ZombieBagarre-work/World/Assets/ZB/Art/World/Surf/'; T = 'Pave/Assets/Pave/Art/Tex/'; G = 'Pave/Assets/Pave/Art/Gen/'
JOBS = [(ph, 'b', 'terry', 'terry_cloth'), (ph, 'b', 'velour', 'velour_velvet'), (ph, 'b', 'melange', 'jogging_melange'), (ph, 'b', 'leatherette', 'fabric_leather_02'), (ph, 'b', 'poplin', 'stretch_poplin'), (ph, 'b', 'fleece', 'polar_fleece'), (ph, 'b', 'denim', 'denim_fabric_03'), (ph, 'b', 'suede', 'scuba_suede'), (ph, 'b', 'linen', 'rough_linen'), (ph, 'b', 'dirtycarpet', 'dirty_carpet'),
    (acg, 'b', 'carpet', 'Carpet004'), (acg, 'b', 'carpet_loop', 'Carpet001'), (acg, 'b', 'felt', 'Fabric034'), (acg, 'b', 'plastic', 'Plastic018A'), (acg, 'b', 'plastic_scratched', 'Plastic013B'), (acg, 'b', 'cardboard', 'Cardboard004'), (acg, 'b', 'paper', 'Paper001'), (acg, 'b', 'tape', 'Tape001'), (acg, 'b', 'vinyl_floor', 'Rubber001'),
    (disk, 'b', 'wood_dark', 'Wood051'), (disk, 'b', 'wood_walnut', 'Wood060'), (disk, 'b', 'wood_light', 'Wood049'), (disk, 'b', 'leather_black', 'Leather026'), (disk, 'b', 'leather_brown', 'Leather028'), (disk, 'b', 'steel', 'Metal046A'), (disk, 'b', 'alu', 'Metal055A'), (disk, 'b', 'rubber', 'Rubber004'), (disk, 'b', 'imperf', 'SurfaceImperfections003'), (disk, 'b', 'scratch', 'Scratches003'), (disk, 'b', 'weave', 'Fabric061'), (disk, 'b', 'weave_dark', 'Fabric030'),
    (copy, 's', 'asphalt', T + 'asphalt_02'), (copy, 's', 'asphalt_worn', W + 'worn_asphalt'), (copy, 's', 'pavement', G + 'trottoir'), (copy, 's', 'granite', G + 'granit'), (copy, 's', 'setts', G + 'paves'), (copy, 's', 'render_a', G + 'enduit_a'), (copy, 's', 'render_b', G + 'enduit_b'), (copy, 's', 'render_c', G + 'enduit_c'), (copy, 's', 'gable', G + 'pignon'), (copy, 's', 'stone', G + 'taille_a'), (copy, 's', 'stone_c', G + 'taille_c'), (copy, 's', 'zinc', G + 'zinc'), (copy, 's', 'slate', G + 'ardoise'), (copy, 's', 'shutter0', G + 'persienne0'), (copy, 's', 'shutter1', G + 'persienne1'), (copy, 's', 'shutter2', G + 'persienne2'), (copy, 's', 'ironwork', G + 'ferronnerie'),
    (copy, 's', 'brick', W + 'red_brick_03'), (copy, 's', 'plaster_old', W + 'damaged_plaster'), (copy, 's', 'metal_green', W + 'green_metal_rust'), (copy, 's', 'metal_blue', W + 'blue_metal_plate'), (copy, 's', 'corrugated', W + 'corrugated_iron_02'), (copy, 's', 'metal_rust', W + 'rusty_painted_metal'), (copy, 's', 'plaster_white', T + 'white_plaster_02'), (copy, 's', 'concrete', T + 'brushed_concrete'), (copy, 's', 'planks', T + 'worn_planks'), (copy, 's', 'tiles', G + 'carrelage'), (copy, 's', 'concrete_wall', W + 'concrete_wall_008')]
def run(j):
    f, o, n, *a = j
    if os.path.exists(OUT[o] + n + '_m.png'): return
    try: f(o, n, *a); print('ok', n, flush=True)
    except Exception as e: print('SKIP', n, repr(e)[:140], flush=True)
if __name__ == '__main__':
    only = sys.argv[1:]
    with cf.ThreadPoolExecutor(4) as ex: list(ex.map(run, [j for j in JOBS if not only or j[2] in only]))
    print('done')
