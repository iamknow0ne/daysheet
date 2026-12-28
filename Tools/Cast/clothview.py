"""clothview.py out.jpg name,name  [name,name ...]   plain renders of garments on the body, front and three-quarter back"""
import sys, os, numpy as np, bpy, math, mathutils
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mh, kit, cloth
from PIL import Image
out = sys.argv[1]; res = []; Z = lambda V: np.stack([V[:, 0], -V[:, 2], V[:, 1]], 1); COL = [(.045, .045, .05), (.09, .09, .10), (.5, .48, .44), (.25, .07, .05)]
for spec in sys.argv[2:]:
    bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; sc.render.engine = 'CYCLES'; sc.cycles.samples = 20; sc.cycles.use_denoising = True; sc.render.resolution_x = 420; sc.render.resolution_y = 760; sc.view_settings.exposure = 1.1; w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.5, .53, .58, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .5
    names = spec.split(','); g = None
    def add(V, F, c, r=.8, slot=None):
        m = bpy.data.meshes.new('m'); m.from_pydata(Z(V).tolist(), [], [[int(v) for v in f if v >= 0] for f in F]); m.update(); m.polygons.foreach_set('use_smooth', np.ones(len(m.polygons), bool)); o = bpy.data.objects.new('m', m); bpy.context.collection.objects.link(o)
        for q in (c if isinstance(c, list) else [c]): t = bpy.data.materials.new('p'); t.use_nodes = True; b = t.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = (*q, 1); b.inputs['Roughness'].default_value = r; o.data.materials.append(t)
        if slot is not None: m.polygons.foreach_set('material_index', slot)
    for n in names:
        d = np.load(kit.TMP + f'cloth_{n}.npz', allow_pickle=True); g = float(d['g']) if g is None or n in ('tee', 'jeans') else g
    B = kit.ref(g); bd = cloth.body(g); add(B, bd['F'], (.5, .33, .25), .5)
    for n in names:
        d = np.load(kit.TMP + f'cloth_{n}.npz', allow_pickle=True); V = d['V'] + 0
        if float(d['g']) != g: R = kit.ref(float(d['g'])); from scipy.spatial import cKDTree; _, j = cKDTree(R[:13380]).query(V, k=4); V = V + (B - R)[j].mean(1)
        s = d['slot'][:, 3].astype(int); add(V, d['F'], COL, .85, np.array([s[f[0]] for f in d['F']]))
    for loc, sz, e in (((1.6, -2.2, 1.6), 1.2, 90), ((-2.0, .6, 1.2), .8, 50), ((.5, 2.5, 1.5), 1, 50)): l = bpy.data.lights.new('a', 'AREA'); l.energy = e; l.size = sz; o = bpy.data.objects.new('a', l); o.location = loc; bpy.context.collection.objects.link(o); o.rotation_euler = (mathutils.Vector((0, 0, 0)) - mathutils.Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
    cam = bpy.data.cameras.new('c'); cam.lens = 62; co = bpy.data.objects.new('c', cam); bpy.context.collection.objects.link(co); sc.camera = co
    for ang in (-20, 150): a = math.radians(ang); co.location = (math.sin(a) * 3.55, -math.cos(a) * 3.55, .2); co.rotation_euler = (mathutils.Vector((0, 0, .0)) - co.location).to_track_quat('-Z', 'Y').to_euler(); sc.render.filepath = '/tmp/cv.png'; bpy.ops.render.render(write_still=True); res.append(Image.open('/tmp/cv.png').convert('RGB').copy())
im = Image.new('RGB', (420 * len(res), 760))
for i, a in enumerate(res): im.paste(a, (i * 420, 0))
im.save(out, quality=90)
