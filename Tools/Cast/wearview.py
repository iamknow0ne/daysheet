"""wearview.py out.jpg gender name[+name...] ...   ready-made garments on the body, front and back"""
import sys, os, glob, numpy as np, bpy, math, mathutils
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mh, kit
from PIL import Image, ImageDraw
W = kit.HERE + '/../dl/Cast/w/'; Z = lambda V: np.stack([V[:, 0], -V[:, 2], V[:, 1]], 1); res = []
def find(n): return mh.Garment(glob.glob(W + '**/' + n + '/*.mhclo', recursive=True)[0])
if __name__ == '__main__':
    out, g = sys.argv[1], float(sys.argv[2])
    for spec in sys.argv[3:]:
        bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; sc.render.engine = 'CYCLES'; sc.cycles.samples = 12; sc.cycles.use_denoising = True; sc.render.resolution_x = 230; sc.render.resolution_y = 420; sc.view_settings.exposure = .6; w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.5, .53, .58, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .7; B = kit.ref(g); hide = set(); G = [find(n) for n in spec.split('+')]
        def add(V, F, T=None, FT=None, tex=None, c=(.5, .33, .25)):
            m = bpy.data.meshes.new('m'); m.from_pydata(Z(V).tolist(), [], [list(dict.fromkeys(f)) for f in F]); m.update(); m.polygons.foreach_set('use_smooth', np.ones(len(m.polygons), bool)); o = bpy.data.objects.new('m', m); bpy.context.collection.objects.link(o); t = bpy.data.materials.new('p'); t.use_nodes = True; b = t.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = (*c, 1); b.inputs['Roughness'].default_value = .8; o.data.materials.append(t)
            if tex and 'diffuse' in tex: l = m.uv_layers.new(); uv = [T[t_] for f, ft in zip(F, FT) for t_ in list(ft)[:len(dict.fromkeys(f))]]; l.data.foreach_set('uv', np.array(uv, np.float32).ravel()[:len(l.data) * 2]); i = t.node_tree.nodes.new('ShaderNodeTexImage'); i.image = bpy.data.images.load(tex['diffuse']); t.node_tree.links.new(i.outputs[0], b.inputs['Base Color']); t.node_tree.links.new(i.outputs[1], b.inputs['Alpha'])
        for q in G: hide |= set(q.dele); add(q.fit(B), q.F, q.T, q.FT, q.tex())
        F, _ = mh.body_faces(hide=hide); add(B, F)
        for loc, e in (((1.6, -2.2, 1.6), 90), ((-2.0, .6, 1.2), 50), ((.5, 2.5, 1.5), 60)): l = bpy.data.lights.new('a', 'AREA'); l.energy = e; l.size = 1; o = bpy.data.objects.new('a', l); o.location = loc; bpy.context.collection.objects.link(o); o.rotation_euler = (-mathutils.Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
        cam = bpy.data.cameras.new('c'); cam.lens = 62; co = bpy.data.objects.new('c', cam); bpy.context.collection.objects.link(co); sc.camera = co
        for ang in (-25, 160): a = math.radians(ang); co.location = (math.sin(a) * 3.55, -math.cos(a) * 3.55, .2); co.rotation_euler = (-co.location).to_track_quat('-Z', 'Y').to_euler(); sc.render.filepath = '/tmp/wv.png'; bpy.ops.render.render(write_still=True); a = Image.open('/tmp/wv.png').convert('RGB').copy(); ImageDraw.Draw(a).text((3, 3), spec[:36] + ' %d' % sum(len(q.V0) for q in G), fill=(255, 60, 0)); res.append(a)
    n = len(res); c = 8; im = Image.new('RGB', (230 * c, 420 * -(-n // c)))
    for i, a in enumerate(res): im.paste(a, (i % c * 230, i // c * 420))
    im.save(out, quality=88)
