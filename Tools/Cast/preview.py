"""Cycles contact sheet of heads:  preview.py out.jpg [size] spec spec ...   spec = style[+beard][@g][:seed]  e.g. short+b_full@1:4"""
import sys, os, numpy as np, bpy, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mh, kit
from PIL import Image
T = kit.HERE + '/../dl/Cast/tex/'; out = sys.argv[1]; size = int(sys.argv[2]); specs = sys.argv[3:]
Z = lambda V: np.stack([V[:, 0], -V[:, 2], V[:, 1]], 1)
def mesh(name, V, tris, uv, mat, N=None, col=None):
    m = bpy.data.meshes.new(name); m.from_pydata(Z(V).tolist(), [], tris.tolist()); m.update(); l = m.uv_layers.new(); idx = tris.reshape(-1); l.data.foreach_set('uv', uv[idx].astype(np.float32).ravel())
    if col is not None: a = m.color_attributes.new('col', 'FLOAT_COLOR', 'POINT'); a.data.foreach_set('color', col.astype(np.float32).ravel())
    m.polygons.foreach_set('use_smooth', np.ones(len(m.polygons), bool)); 
    if N is not None: m.normals_split_custom_set_from_vertices(Z(N).tolist())
    o = bpy.data.objects.new(name, m); o.data.materials.append(mat); bpy.context.collection.objects.link(o); return o
def img(n, data=False): i = bpy.data.images.load(T + n + '.png', check_existing=True); i.colorspace_settings.name = 'Non-Color' if data else 'sRGB'; return i
def skinmat(tone, sheet):
    m = bpy.data.materials.new('skin'); m.use_nodes = True; n = m.node_tree.nodes; L = m.node_tree.links; b = n['Principled BSDF']; t = n.new('ShaderNodeTexImage'); t.image = img(f'skinh_a_{sheet:02d}'); mx = n.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.blend_type = 'MULTIPLY'; mx.inputs[0].default_value = 1; mx.clamp_result = False
    L.new(t.outputs[0], mx.inputs[6]); mx.inputs[7].default_value = (tone[0] * 4, tone[1] * 4, tone[2] * 4, 1); L.new(mx.outputs[2], b.inputs['Base Color']); b.inputs['Roughness'].default_value = .47; b.inputs['Subsurface Weight'].default_value = .35; b.inputs['Subsurface Radius'].default_value = (1, .35, .2); b.inputs['Subsurface Scale'].default_value = .006; return m
def hairmat(c, tex='hair'):
    m = bpy.data.materials.new('hair'); m.use_nodes = True; n = m.node_tree.nodes; L = m.node_tree.links; b = n['Principled BSDF']; t = n.new('ShaderNodeTexImage'); t.image = img(tex, True); s = n.new('ShaderNodeSeparateColor'); L.new(t.outputs[0], s.inputs[0]); a = n.new('ShaderNodeVertexColor'); a.layer_name = 'col'; q = n.new('ShaderNodeSeparateColor'); L.new(a.outputs[0], q.inputs[0])
    k = None
    for x, lo, hi in ((s.outputs[0], .55, 1.5), (s.outputs[1], .35, 1.15), (q.outputs[2], .25, 1.05), (q.outputs[1], .75, 1.25)):
        r = n.new('ShaderNodeMapRange'); L.new(x, r.inputs[0]); r.inputs[3].default_value = lo; r.inputs[4].default_value = hi
        if k is None: k = r.outputs[0]
        else: w = n.new('ShaderNodeMath'); w.operation = 'MULTIPLY'; L.new(k, w.inputs[0]); L.new(r.outputs[0], w.inputs[1]); k = w.outputs[0]
    v = n.new('ShaderNodeVectorMath'); v.operation = 'SCALE'; v.inputs[0].default_value = c; L.new(k, v.inputs[3]); L.new(v.outputs[0], b.inputs['Base Color']); b.inputs['Roughness'].default_value = .42; b.inputs['Anisotropic'].default_value = .6; L.new(t.outputs[1], b.inputs['Alpha']); return m
def plain(c, r=.4): m = bpy.data.materials.new('p'); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = (*c, 1); b.inputs['Roughness'].default_value = r; return m
FEAT = [f.split('/')[1] for f in kit.FEATURES]
def person(g, seed, amount=.55, age=.55):
    r = np.random.RandomState(seed); t = mh.macro(gender=g, age=age, muscle=.5, weight=.5); 
    if seed:
        q = ['head-' + s for s in ('oval', 'round', 'rectangular', 'square', 'triangular', 'invertedtriangular', 'diamond')]; t['head/' + q[r.randint(7)]] = .3 + .5 * r.rand()
        for f in kit.FEATURES:
            v = r.normal(0, .5) * amount
            for up, dn in kit.ENDS:
                n = f + (up if v > 0 else dn)
                if os.path.exists(mh.DATA + '/targets/' + n + '.target'):
                    t[n] = min(abs(v), 1)
                    if '/l-' in n: t[n.replace('/l-', '/r-')] = min(abs(v), 1)
                    break
    return mh.shape(t)
def main():
    bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; sc.render.engine = 'CYCLES'; sc.cycles.samples = 28; sc.cycles.use_denoising = True; sc.render.resolution_x = size; sc.render.resolution_y = int(size * 1.2); sc.cycles.transparent_max_bounces = 24; sc.view_settings.view_transform = 'AgX'; sc.view_settings.exposure = .4
    w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.5, .55, .62, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .45
    for loc, sz, e in (((1.2, -1.6, 2.0), 1.2, 38), ((-1.8, .3, 1.6), .8, 22)): l = bpy.data.lights.new('a', 'AREA'); l.energy = e; l.size = sz; o = bpy.data.objects.new('a', l); o.location = loc; bpy.context.collection.objects.link(o); d = np.array([0, 0, .72]) - loc; o.rotation_euler = __import__('mathutils').Vector(d).to_track_quat('-Z', 'Y').to_euler()
    cam = bpy.data.cameras.new('c'); cam.lens = 60; co = bpy.data.objects.new('c', cam); bpy.context.collection.objects.link(co); sc.camera = co; bd = np.load(kit.TMP + 'body.npz'); k = kit.Kit(); base = mh.base(); body = [i for i in range(len(base[2])) if base[4][i] == 'body']; S, NF, NT, U = kit.smooth([base[2][i] for i in body], [base[3][i] for i in body], len(base[0]), len(base[1])); vi, ti, tri = kit.split(NF, NT); uv = (U @ base[1])[ti]; tri = tri.astype(int); hd = uv[tri][:, :, 0].min(1) > .632; hd &= uv[tri][:, :, 1].min(1) > .14; tri = tri[hd]; uv = (uv - [.63, .13]) / [.37, .70]
    TONE = dict(m=(.60, .36, .25), f=(.66, .42, .31)); HC = dict(brown=(.05, .026, .013), black=(.011, .009, .008), blond=(.30, .19, .09), red=(.22, .055, .018), grey=(.33, .32, .30)); res = []
    eg = mh.find('high-poly'); tg = mh.find('teeth_base'); lg = mh.find('eyelashes01')
    for q in specs:
        sp, _, seed = q.partition(':'); seed = int(seed or 0); sp, _, hc = sp.partition('#'); sp, _, g = sp.partition('@'); g = float(g or 1); B = person(g, seed); objs = []; view = 25
        V = (S @ B)[vi]; N = mh.normals(S @ B, NF)[vi]; objs.append(mesh('head', V, tri, uv, skinmat(TONE['m' if g > .5 else 'f'], 0 if g > .5 else 3), N))
        E = eg.fit(B); objs.append(mesh('eye', E, mh.tris(eg.F), np.zeros((len(E), 2)), plain((.55, .53, .5), .1))); ey = [E[E[:, 0] > 0].mean(0), E[E[:, 0] <= 0].mean(0)]
        for e in ey: a = np.linspace(0, 6.283, 25)[:-1]; ir = np.stack([np.cos(a) * .0062, np.sin(a) * .0062, 0 * a], 1); pc = e + [0, 0, .0124]; objs.append(mesh('iris', np.concatenate([[pc], pc + ir]), np.array([[0, i + 1, (i + 1) % 24 + 1] for i in range(24)]), np.zeros((25, 2)), plain((.03, .017, .01), .05)))
        gv = lg.fit(B); s0, _, _ = None, None, None; lvi, lti, ltr = kit.split(lg.F, lg.FT); objs.append(mesh('lash', gv[lvi], ltr.astype(int), lg.T[lti], hairmat((.01, .008, .007), 'lash')))
        for st in sp.split('+') + (['brow_m'] if g > .5 else ['brow_f']):
            f = kit.TMP + f'hair_{st}.npz'
            if not os.path.exists(f): continue
            d = np.load(f); rows = np.load(kit.TMP + f'hair_{st}.npz'); n = d['tri0'].max() + 1; R = kit.ref(float(d['g'])); tr = __import__('scipy.spatial', fromlist=['cKDTree']).cKDTree(R[:13380]); dd, j = tr.query(d['V'][:n], k=3); ww = 1 / (dd + 1e-4); ww /= ww.sum(1, keepdims=True); W = d['V'][:n] + ((B - R)[j] * ww[..., None]).sum(1)
            objs.append(mesh(st, W, d['tri0'], d['uv'][:n], hairmat(HC[hc or 'brown']), d['N'][:n], d['col'][:n]))
        top = V[:, 1].max(); c = np.array([0, top - .115, .05]); 
        for ang in ((22,) if size < 300 else (22, 115)):
            a = math.radians(ang); p = Z(np.array([[c[0] + math.sin(a) * .85, c[1] + .02, c[2] + math.cos(a) * .85]]))[0]; co.location = p; co.rotation_euler = (__import__('mathutils').Vector(Z(c[None])[0] - p)).to_track_quat('-Z', 'Y').to_euler(); cam.lens = 85; f = '/tmp/pv.png'; sc.render.filepath = f; bpy.ops.render.render(write_still=True); res.append((q, Image.open(f).convert('RGB').copy()))
        for o in objs: bpy.data.objects.remove(o)
    from PIL import ImageDraw
    n = len(res); cols = min(n, max(1, 1900 // size)); im = Image.new('RGB', (cols * size, -(-n // cols) * int(size * 1.2))); dr = ImageDraw.Draw(im)
    for i, (q, a) in enumerate(res): im.paste(a, (i % cols * size, i // cols * int(size * 1.2))); dr.text((i % cols * size + 4, i // cols * int(size * 1.2) + 4), q, fill=(255, 80, 0))
    im.save(out, quality=90)
main()
