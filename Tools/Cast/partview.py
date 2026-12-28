"""partview.py out.jpg gender part,part,... ...   finished pieces on the canonical body, from the files the game loads"""
import sys, os, json, struct, numpy as np, bpy, math, mathutils
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mh, kit
from PIL import Image, ImageDraw
def load(f):
    b = open(f, 'rb').read(); m, k = struct.unpack('<ii', b[4:12]); at = 12 + m; A = {}; ty = ['<f4', '<i4', '<u2', '<i2', 'u1', '<f2', 'i1']
    for _ in range(k): l, t = struct.unpack('<ii', b[at:at + 8]); n = b[at + 8:at + 8 + l].decode(); at += 8 + l; c, w = struct.unpack('<ii', b[at:at + 8]); at += 8; z = np.dtype(ty[t]).itemsize * c; A[n] = np.frombuffer(b[at:at + z], ty[t]).reshape(-1, w) if w > 1 else np.frombuffer(b[at:at + z], ty[t]); at += z
    return json.loads(b[12:12 + m]), A
Z = lambda V: np.stack([V[:, 0], -V[:, 2], V[:, 1]], 1); COL = [(.05, .05, .055), (.35, .33, .30), (.35, .35, .36), (.25, .07, .05)]; res = []; g = float(sys.argv[2])
for spec in sys.argv[3:]:
    bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; sc.render.engine = 'CYCLES'; sc.cycles.samples = 14; sc.cycles.use_denoising = True; sc.render.resolution_x = 300; sc.render.resolution_y = 560; sc.view_settings.exposure = 1.2; w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.5, .53, .58, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .8; B = kit.ref(g); hide = set(); mats = []
    for c in COL + [(.5, .33, .25)]: t = bpy.data.materials.new('p'); t.use_nodes = True; b = t.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = (*c, 1); b.inputs['Roughness'].default_value = .75; mats.append(t)
    def add(V, F, mi): m = bpy.data.meshes.new('m'); m.from_pydata(Z(V).tolist(), [], [[int(x) for x in f] for f in F]); m.update(); m.polygons.foreach_set('use_smooth', np.ones(len(m.polygons), bool)); [m.materials.append(x) for x in mats]; m.polygons.foreach_set('material_index', np.array(mi, np.int32)); o = bpy.data.objects.new('m', m); bpy.context.collection.objects.link(o)
    for n in spec.split(','):
        J, A = load(kit.OUT + f'parts/{n}.bytes'); p = f'p/{n}/'; pt, ix, ww = A[p + 'ptr'], A[p + 'idx'].astype(int), A[p + 'w']; V = np.zeros((len(pt) - 1, 3)); r = np.repeat(np.arange(len(pt) - 1), np.diff(pt)); np.add.at(V, r, B[ix] * ww[:, None]); V = V + A[p + 'off']; F = A[p + 'vi'][A[p + 'tri0'].reshape(-1, 3)]; s = A[p + 'slot'][:, 3].astype(int); add(V, F, s[A[p + 'tri0'].reshape(-1, 3)[:, 0]]); hide |= set(A.get(p + 'hide', []).tolist() if p + 'hide' in A else [])
    F = [list(dict.fromkeys(f)) for f, q in zip(kit.mh.base()[2], kit.mh.base()[4]) if q == 'body' and not all(v in hide for v in f)]; add(B, F, [4] * len(F))
    for loc, e in (((1.6, -2.2, 1.6), 90), ((-2.0, .6, 1.2), 60), ((.5, 2.5, 1.5), 70)): l = bpy.data.lights.new('a', 'AREA'); l.energy = e; l.size = 1; o = bpy.data.objects.new('a', l); o.location = loc; bpy.context.collection.objects.link(o); o.rotation_euler = (-mathutils.Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
    cam = bpy.data.cameras.new('c'); cam.lens = 64; co = bpy.data.objects.new('c', cam); bpy.context.collection.objects.link(co); sc.camera = co
    for ang in (-28, 160): a = math.radians(ang); co.location = (math.sin(a) * 3.5, -math.cos(a) * 3.5, .2); co.rotation_euler = (-co.location).to_track_quat('-Z', 'Y').to_euler(); sc.render.filepath = '/tmp/ww.png'; bpy.ops.render.render(write_still=True); q = Image.open('/tmp/ww.png').convert('RGB').copy(); ImageDraw.Draw(q).text((3, 3), spec, fill=(255, 60, 0)); res.append(q)
im = Image.new('RGB', (300 * min(len(res), 6), 560 * -(-len(res) // 6)))
for i, a in enumerate(res): im.paste(a, (i % 6 * 300, i // 6 * 560))
im.save(sys.argv[1], quality=88)
