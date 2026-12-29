"""Blender: every candidate groom on a real head, front, side and back.   blender -b -P hair_view.py -- <folder for pictures> <npz> ...   (npz from hair_wear.py)"""
import sys, os, math, numpy as np, bpy
from mathutils import Vector
a = sys.argv[sys.argv.index('--') + 1:]; out, files = a[0], a[1:]; os.makedirs(out, exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
for e in ('BLENDER_EEVEE', 'BLENDER_EEVEE_NEXT'):
    try: sc.render.engine = e; break
    except TypeError: pass
S = 300; sc.render.resolution_x = S; sc.render.resolution_y = int(S * 1.2); sc.view_settings.view_transform = 'AgX'; sc.eevee.taa_render_samples = 24
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; bg = w.node_tree.nodes['Background']; bg.inputs[0].default_value = (.55, .6, .68, 1); bg.inputs[1].default_value = .6
Z = lambda V: np.stack([V[:, 0], -V[:, 2], V[:, 1]], 1)
for loc, sz, e in (((1.2, -1.6, 2.0), .8, 40), ((-1.8, .3, 1.7), .6, 30), ((.4, 1.6, 1.8), .6, 22)):
    l = bpy.data.lights.new('a', 'AREA'); l.energy = e; l.size = sz; o = bpy.data.objects.new('a', l); o.location = loc; bpy.context.collection.objects.link(o); o.rotation_euler = (Vector((0, 0, .75)) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()

def mesh(n, V, T, uv, mat, N=None):
    m = bpy.data.meshes.new(n); m.from_pydata(Z(V).tolist(), [], T.tolist()); m.update(); m.polygons.foreach_set('use_smooth', np.ones(len(m.polygons), bool))
    if uv is not None: l = m.uv_layers.new(); l.data.foreach_set('uv', uv[T.reshape(-1)].astype(np.float32).ravel())
    if N is not None: m.normals_split_custom_set_from_vertices(Z(N).tolist())
    o = bpy.data.objects.new(n, m); o.data.materials.append(mat); bpy.context.collection.objects.link(o); return o
def plain(c, r):
    m = bpy.data.materials.new('p'); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = (*c, 1); b.inputs['Roughness'].default_value = r; return m
def hairmat(tex, c):
    m = bpy.data.materials.new('h'); m.use_nodes = True; n = m.node_tree.nodes; L = m.node_tree.links; b = n['Principled BSDF']; t = n.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(tex); t.image.colorspace_settings.name = 'Non-Color'
    s = n.new('ShaderNodeSeparateColor'); L.new(t.outputs[0], s.inputs[0]); r = n.new('ShaderNodeMapRange'); L.new(s.outputs[0], r.inputs[0]); r.inputs[3].default_value = .25; r.inputs[4].default_value = 1.9
    v = n.new('ShaderNodeVectorMath'); v.operation = 'SCALE'; v.inputs[0].default_value = c; L.new(r.outputs[0], v.inputs[3]); L.new(v.outputs[0], b.inputs['Base Color']); b.inputs['Roughness'].default_value = .45
    g = n.new('ShaderNodeMath'); g.operation = 'GREATER_THAN'; g.inputs[1].default_value = .4; L.new(t.outputs[1], g.inputs[0]); L.new(g.outputs[0], b.inputs['Alpha']); return m

cam = bpy.data.cameras.new('c'); cam.lens = 85; co = bpy.data.objects.new('c', cam); bpy.context.collection.objects.link(co); sc.camera = co
for i, f in enumerate(files):
    d = np.load(f); objs = [mesh('head', d['BV'], d['BT'], None, plain((.55, .34, .25), .5), d['BN']), mesh('hair', d['V'], d['tri0'], d['uv'], hairmat(str(d['tex']), (.075, .042, .022)), d['N'])]
    top = d['BV'][:, 1].max(); c = np.array([0, top - .13, .03])
    for k, ang in enumerate((20, 90, 180)):
        r = math.radians(ang); p = Z(np.array([[c[0] + math.sin(r) * 1.0, c[1] + .06, c[2] + math.cos(r) * 1.0]]))[0]; co.location = p; co.rotation_euler = (Vector(Z(c[None])[0] - p)).to_track_quat('-Z', 'Y').to_euler()
        sc.render.filepath = f'{out}/{os.path.basename(f)[:-4]}_{k}.png'; bpy.ops.render.render(write_still=True)
    for o in objs: bpy.data.objects.remove(o)
