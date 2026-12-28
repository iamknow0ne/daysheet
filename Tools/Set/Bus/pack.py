"""Traces the light inside the bus and writes everything Unity needs. Runs without a window, on the file the window saved:
  Blender -b Tools/Set/Bus/bus.blend -P Tools/Set/Bus/pack.py -- mesh light [size samples]
mesh: writes the shapes. light: bakes daylight, floor strips, lamps and reading lamps into one picture each, per deck."""
import bpy, json, math, os, struct, sys, time
import numpy as np
sys.path.insert(0, os.path.expanduser('~/vibecoding/DaySheet/Tools/Set/Bus')); from mats import MATS
ROOT = os.path.expanduser('~/vibecoding/DaySheet'); OUT = ROOT + '/Assets/DS/Art/Set/'; ARG = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else ['mesh']
XR = 4.81; A = np.array; T0 = time.time()
def say(*a): print('[%4ds]' % (time.time() - T0), *a, flush=True)
def tou(v): return np.stack([-v[..., 0], v[..., 2], -v[..., 1]], -1)

# ---------------------------------------------------------------- read the scene as plain arrays, one entry per face corner of every triangle
class Obj: pass
def read(o):
    me = o.data; me.calc_loop_triangles(); nt = len(me.loop_triangles); q = Obj(); q.name = o.name; q.tag = {k: (v if isinstance(v, (int, float, str)) else list(v)) for k, v in o.items() if not k.startswith('_') and k != 'cycles'}
    V = np.zeros(len(me.vertices) * 3, 'f'); me.vertices.foreach_get('co', V); V = tou(V.reshape(-1, 3)); L = np.zeros(len(me.loops), 'i'); me.loops.foreach_get('vertex_index', L); N = np.zeros(len(me.loops) * 3, 'f'); me.corner_normals.foreach_get('vector', N); N = tou(N.reshape(-1, 3)); U = np.zeros(len(me.loops) * 2, 'f'); me.uv_layers['uv0'].data.foreach_get('uv', U); U = U.reshape(-1, 2); C = np.zeros(len(me.loops) * 4, 'f'); me.color_attributes['Col'].data.foreach_get('color', C); C = C.reshape(-1, 4)
    t = np.zeros(nt * 3, 'i'); me.loop_triangles.foreach_get('loops', t); t = t.reshape(-1, 3)[:, ::-1]; mi = np.zeros(nt, 'i'); me.loop_triangles.foreach_get('material_index', mi); q.V, q.N, q.U, q.C, q.vi = V[L[t]], N[t], U[t], C[t], L[t]; q.mats = [m.name for m in me.materials]; q.mi = mi
    if q.name[:2] in ('U_', 'L_'):      # floors look up and walls look in: Unity only draws the side that faces you, and the light is traced on that side too
        nn = np.cross(q.V[:, 1] - q.V[:, 0], q.V[:, 2] - q.V[:, 0]); nn /= np.maximum(np.linalg.norm(nn, axis=1, keepdims=True), 1e-12); m = q.V.mean(1); is_ = lambda *n: np.isin(mi, [i for i, x in enumerate(q.mats) if x in n])
        bad = is_('carpet', 'floor', 'laminate_grey') & (nn[:, 1] < -.95) & (np.minimum(abs(m[:, 1] - 2.22), abs(m[:, 1] - .36)) < .012) | is_('lining', 'lining_dark', 'felt_wall', 'laminate') & (abs(nn[:, 2]) > .95) & (abs(m[:, 2]) > 1.195) & (nn[:, 2] * m[:, 2] > 0)
        for a in (q.V, q.N, q.U, q.C, q.vi): a[bad] = a[bad][:, ::-1].copy()
        q.N[bad] *= -1; bad.any() and say(q.name, int(bad.sum()), 'triangles turned round')
    return q
def section(q):
    if q.name.startswith('L_') or q.name == 'D_lounge': return np.ones(len(q.V), int)
    if q.name in ('U_lounge', 'D_rear', 'U_door_back'): return np.full(len(q.V), 2)
    if q.name.startswith('U_'): return np.where(q.V[:, :, 0].mean(1) > XR, 2, 0)
    return np.zeros(len(q.V), int)
def kind(q):
    if q.name.startswith('C_'): return 'cs' if q.tag['state'] == 'shut' else 'co'
    if q.name.startswith('B_'): return 'bi' if q.tag['state'] == 'in' else 'bo'
    return 'st'
STREET = 'street' in ARG
objs = [] if STREET else [read(o) for c in ('upper', 'curtains', 'beds', 'lower', 'dress') if c in bpy.data.collections for o in bpy.data.collections[c].objects if o.type == 'MESH']; objs.sort(key=lambda q: q.name); say(len(objs), 'objects,', sum(len(q.V) for q in objs), 'triangles')
outside = [] if STREET else [read(o) for o in bpy.data.collections['outside'].objects if o.type == 'MESH'] if 'outside' in bpy.data.collections else []

# ---------------------------------------------------------------- a second set of texture coordinates: every flat piece gets its own place on one sheet
def weight(q):
    n = q.tag.get('bunk', -1)
    if n == 14: return 1.35
    if n >= 0: return .55 if kind(q) != 'cs' and kind(q) != 'co' else .7
    return .8 if q.name in ('U_walls', 'U_frames', 'U_partitions') else .9 if q.name.startswith('D_') else 1.0
def islands(q):
    """faces that share a corner and its texture coordinate belong together"""
    n = len(q.V); key = np.stack([q.vi.ravel().astype(np.int64), np.round(q.U[..., 0].ravel() * 4096).astype(np.int64), np.round(q.U[..., 1].ravel() * 4096).astype(np.int64)], 1); _, k = np.unique(key, axis=0, return_inverse=True); k = k.reshape(n, 3); lab = np.arange(n)
    while True:
        m = np.full(k.max() + 1, n); [np.minimum.at(m, k[:, c], lab) for c in range(3)]; new = np.minimum(lab, m[k].min(1)); new = new[new]
        if (new == lab).all(): break
        lab = new
    return np.unique(lab, return_inverse=True)[1].ravel()
def unwrap(sec, size):
    """returns per object the uv1 of its triangles in this section"""
    rects = []; parts = []
    for q in objs:
        s = section(q) == sec
        if not s.any() or kind(q) == 'co': continue          # an open curtain uses the same place as the closed one
        lab = islands(q); q.lab = lab; e1 = q.V[:, 1] - q.V[:, 0]; e2 = q.V[:, 2] - q.V[:, 0]; a3 = np.linalg.norm(np.cross(e1, e2), axis=1); u1 = q.U[:, 1] - q.U[:, 0]; u2 = q.U[:, 2] - q.U[:, 0]; au = np.abs(u1[:, 0] * u2[:, 1] - u1[:, 1] * u2[:, 0]); m = lab.max() + 1; A3 = np.bincount(lab, a3, m); AU = np.bincount(lab, au, m); sc = np.sqrt(np.maximum(A3, 1e-10) / np.maximum(AU, 1e-12)) * weight(q); sc = np.minimum(sc, 50)
        lo = np.full((m, 2), 1e9); hi = -lo
        for c in range(3): np.minimum.at(lo, lab, q.U[:, c]); np.maximum.at(hi, lab, q.U[:, c])
        d = (hi - lo) * sc[:, None]; flat = AU < 1e-9; d[flat] = np.maximum(np.sqrt(A3[flat])[:, None], 1e-4); d = np.minimum(d, 14); use = np.unique(lab[s]); turn = d[:, 1] > d[:, 0]; parts.append((q, s, lo, sc, turn, len(rects), use)); rects += [(max(d[i]), min(d[i])) for i in use]
    R = A(rects); order = np.argsort(-R[:, 1]); pad = 2
    def place(px):
        w = np.ceil(R[:, 0] * px).astype(int) + 2 * pad + 1; h = np.ceil(R[:, 1] * px).astype(int) + 2 * pad + 1; P = np.zeros((len(R), 2), int); x = y = row = 0
        for i in order:
            if w[i] > size: return None
            if x + w[i] > size: x = 0; y += row; row = 0
            if y + h[i] > size: return None
            P[i] = x, y; x += w[i]; row = max(row, h[i])
        return P
    a, b = 5., 1200.
    for _ in range(18):
        c = math.sqrt(a * b)
        if place(c) is not None: a = c
        else: b = c
    P = place(a); say('deck', sec, len(R), 'pieces,', round(1000 / a, 1), 'mm a texel')
    for q, s, lo, sc, turn, off, use in parts:
        idx = np.full(len(lo), -1); idx[use] = np.arange(len(use)) + off; l = q.lab; u = (q.U - lo[l][:, None]) * sc[l][:, None, None]; u = np.where(turn[l][:, None, None], u[..., ::-1], u); o = P[idx[l]] + pad + .5; uv = (np.clip(u, 0, 14) * a + o[:, None]) / size
        if not hasattr(q, 'U1'): q.U1 = np.zeros_like(q.U)
        q.U1[s] = uv[s]; q.pid = np.where(s, idx[l], getattr(q, 'pid', np.zeros(len(l), int)))
    for q in objs:     # the open curtain borrows from the closed one
        if kind(q) == 'co': c = next(x for x in objs if x.name == q.name.replace('open', 'shut')); q.U1 = c.U1; q.pid = c.pid
SIZE = {0: 4096, 1: 4096, 2: 2048}
if len(ARG) > 1 and ARG[-2].isdigit(): SIZE = {k: int(v * int(ARG[-2]) / 4096) for k, v in SIZE.items()}
SPP = int(ARG[-1]) if ARG[-1].isdigit() else 96
if not STREET: [unwrap(s, SIZE[s]) for s in SIZE]

# ---------------------------------------------------------------- shapes for Unity
def write(path, groups):
    """groups: name -> (tag, list of (object, triangle mask))"""
    with open(path, 'wb') as f:
        f.write(b'DSM1'); f.write(struct.pack('<i', len(groups)))
        for name, (tag, L) in groups.items():
            V, N, U, U1, C, M = [], [], [], [], [], []
            for q, s in L: V.append(q.V[s]); N.append(q.N[s]); U.append(q.U[s]); U1.append(q.U1[s] if hasattr(q, 'U1') else q.U[s] * 0); C.append(q.C[s]); M.append(A([hash_(x) for x in q.mats])[q.mi[s]])
            V, N, U, U1, C, M = map(np.concatenate, (V, N, U, U1, C, M)); C8 = np.clip(np.round(C * 255), 0, 255).astype(np.uint8); extra = tag.pop('_open', None); X = [V.reshape(-1, 3), N.reshape(-1, 3), U.reshape(-1, 2), U1.reshape(-1, 2)] + ([extra[0].reshape(-1, 3), extra[1].reshape(-1, 3)] if extra else []); X = np.concatenate(X, 1).astype('f'); K = np.concatenate([np.round(X * 2e4).astype(np.int32), C8.reshape(-1, 4).astype(np.int32)], 1)
            _, first, inv = np.unique(np.ascontiguousarray(K).view(np.dtype((np.void, K.dtype.itemsize * K.shape[1]))).ravel(), return_index=True, return_inverse=True); X = X[first]; c8 = C8.reshape(-1, 4)[first]; T = inv.reshape(-1, 3)
            for b in (name, json.dumps(tag)): b = b.encode(); f.write(struct.pack('<i', len(b))); f.write(b)
            f.write(struct.pack('<ii', len(X), 1 if extra else 0)); f.write(X[:, 0:3].tobytes()); f.write(X[:, 3:6].tobytes()); f.write(X[:, 6:8].tobytes()); f.write(X[:, 8:10].tobytes()); f.write(c8.tobytes())
            if extra: f.write(X[:, 10:13].tobytes()); f.write(X[:, 13:16].tobytes())
            ms = np.unique(M); f.write(struct.pack('<i', len(ms)))
            for m in ms: b = NAMES[m].encode(); t = T[M == m].astype('<i4'); f.write(struct.pack('<i', len(b))); f.write(b); f.write(struct.pack('<i', t.size)); f.write(t.tobytes())
    say(os.path.basename(path), len(groups), 'meshes', round(os.path.getsize(path) / 1e6, 1), 'MB')
NAMES = []
def hash_(n):
    if n not in NAMES: NAMES.append(n)
    return NAMES.index(n)
def shapes():
    os.makedirs(OUT + 'BusMesh', exist_ok=True); G = {}
    def put(g, q, s, **t):
        if s.any(): e = G.setdefault(g, (dict(t), [])); e[1].append((q, s))
    for q in objs:
        sec = section(q)
        if kind(q) == 'co': continue
        if kind(q) == 'cs': o = next(x for x in objs if x.name == q.name.replace('shut', 'open')); put('curtain_%02d' % q.tag['bunk'], q, sec >= 0, deck=0, bunk=q.tag['bunk'], _open=(o.V, o.N))
        elif q.name.startswith('B_'): put('bed_%s_%02d' % (q.tag['state'], q.tag['bunk']), q, sec >= 0, deck=0, **q.tag)
        elif q.name.startswith('D_bunk'): put('things_%02d' % q.tag['bunk'], q, sec >= 0, deck=0, **q.tag)
        elif 'door' in q.tag: put(q.name[2:] if q.name.startswith('L_') else 'deck_' + q.name[2:], q, sec >= 0, deck=int(sec[0]), **q.tag)
        else:
            for d, n in enumerate(('upper', 'lower', 'rear')): put(n, q, sec == d, deck=d)
    write(OUT + 'BusMesh/inside.busmesh', G); G = {}
    for q in outside: put(('tr_' if 'trailer' in q.name else 'out_') + q.name[2:], q, np.ones(len(q.V), bool), deck=-1, **q.tag)
    if G: write(OUT + 'BusMesh/outside.busmesh', G)
    json.dump(dict(mats=list(MATS.values())), open(OUT + 'BusMesh/mats.json', 'w'), indent=0)
if STREET: G = {}; [G.setdefault(q.name[2:], (dict(q.tag), [(q, np.ones(len(q.V), bool))])) for q in (read(o) for o in bpy.data.collections['street'].objects)]; write(OUT + 'BusMesh/street.busmesh', G); json.dump(dict(mats=list(MATS.values())), open(OUT + 'BusMesh/mats.json', 'w'), indent=0)
if 'mesh' in ARG: shapes()

# ---------------------------------------------------------------- light
def flat(n, sec, img):
    m = bpy.data.materials.new('b_%s_%d' % (n, sec)); d = MATS[n]; m.use_nodes = True; t = m.node_tree; t.nodes.clear(); N = t.nodes.new; L = t.links.new; o = N('ShaderNodeOutputMaterial'); vc = N('ShaderNodeVertexColor'); vc.layer_name = 'Col'; mul = N('ShaderNodeMix'); mul.data_type = 'RGBA'; mul.blend_type = 'MULTIPLY'; mul.inputs[0].default_value = 1; mul.inputs[6].default_value = (*[min(.85, x) for x in (d['alb'] if d['tex'] != 'bus_print' else (.55, .55, .52))], 1); L(vc.outputs[0], mul.inputs[7])
    if d.get('glass'): b = N('ShaderNodeBsdfTransparent'); b.inputs[0].default_value = (*d['tint_glass'], 1); s = b.outputs[0]
    else:
        b = N('ShaderNodeBsdfDiffuse'); L(mul.outputs[2], b.inputs[0]); s = b.outputs[0]; ge = N('ShaderNodeNewGeometry'); ad = N('ShaderNodeVectorMath'); ad.operation = 'ADD'; ad.name = 'tilt'; ad.inputs[1].default_value = (0, 0, 0); nz = N('ShaderNodeVectorMath'); nz.operation = 'NORMALIZE'; L(ge.outputs['Normal'], ad.inputs[0]); L(ad.outputs[0], nz.inputs[0]); L(nz.outputs[0], b.inputs['Normal'])
        if d.get('thin'): tr = N('ShaderNodeBsdfTranslucent'); L(mul.outputs[2], tr.inputs[0]); ms = N('ShaderNodeMixShader'); ms.inputs[0].default_value = d['thin']; L(s, ms.inputs[1]); L(tr.outputs[0], ms.inputs[2]); s = ms.outputs[0]
        if d.get('glow'): em = N('ShaderNodeEmission'); em.name = 'glow'; em.inputs[0].default_value = (*d['glow'][:3], 1); em.inputs[1].default_value = 0; aa = N('ShaderNodeAddShader'); L(s, aa.inputs[0]); L(em.outputs[0], aa.inputs[1]); s = aa.outputs[0]
    L(s, o.inputs[0]); im = N('ShaderNodeTexImage'); im.image = img; im.select = True; t.nodes.active = im; return m
def build(name, L, sec, img):
    """one mesh out of many pieces, with flat materials"""
    V, N, U, C, M, P = [], [], [], [], [], []
    for q, s in L: V.append(q.V[s]); N.append(q.N[s]); U.append(q.U1[s] if hasattr(q, 'U1') else q.U[s] * 0); C.append(q.C[s]); M.append(A([hash_(x) for x in q.mats])[q.mi[s]]); P.append(q.pid[s] if hasattr(q, 'pid') else np.zeros(s.sum(), int))
    if not V: return None
    V, N, U, C, M, P = map(np.concatenate, (V, N, U, C, M, P)); n = len(V); back = lambda v: np.stack([-v[..., 0], -v[..., 2], v[..., 1]], -1); me = bpy.data.meshes.new(name); co = back(V)[:, ::-1].reshape(-1, 3); me.vertices.add(n * 3); me.vertices.foreach_set('co', co.astype('f').ravel()); me.loops.add(n * 3); me.loops.foreach_set('vertex_index', np.arange(n * 3)); me.polygons.add(n); me.polygons.foreach_set('loop_start', np.arange(n) * 3); me.polygons.foreach_set('loop_total', np.full(n, 3)); ms = np.unique(M); me.polygons.foreach_set('material_index', np.searchsorted(ms, M).astype('i')); me.polygons.foreach_set('use_smooth', np.ones(n, bool))
    for m in ms: me.materials.append(flat(NAMES[m], sec, img))
    me.uv_layers.new(name='uv1').data.foreach_set('uv', U[:, ::-1].reshape(-1, 2).astype('f').ravel()); me.color_attributes.new('Col', 'FLOAT_COLOR', 'CORNER').data.foreach_set('color', C[:, ::-1].reshape(-1, 4).astype('f').ravel()); g = me.color_attributes.new('Pid', 'FLOAT_COLOR', 'CORNER'); g.data.foreach_set('color', np.repeat(np.stack([(P + 1) % 1024, (P + 1) // 1024, P * 0, P * 0 + 1], 1), 3, 0).astype('f').ravel()); me.update(calc_edges=True); me.normals_split_custom_set(back(N)[:, ::-1].reshape(-1, 3).astype('f').tolist()); o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o); return o
def bake_all():
    sc = bpy.context.scene
    for c in list(bpy.data.collections): bpy.data.collections.remove(c)
    for o in list(bpy.data.objects): bpy.data.objects.remove(o)
    for n in MATS:
        if MATS[n].get('glass'): MATS[n]['tint_glass'] = (.34, .36, .37) if n == 'glass' else (.8, .82, .82)
    img = {s: bpy.data.images.new('atlas%d' % s, SIZE[s], SIZE[s], alpha=True, float_buffer=True) for s in SIZE}; B = {}
    thin = {hash_(n) for n in MATS if MATS[n].get('thin') or MATS[n].get('glass')}
    for s in SIZE:
        for k in ('st', 'bi', 'bo', 'cs', 'co'):
            L = [(q, (section(q) == s)) for q in objs if kind(q) == k and (section(q) == s).any()]
            if k == 'st': tm = lambda q: np.isin(A([hash_(x) for x in q.mats])[q.mi], list(thin)); B[s, 'st'] = build('st%d' % s, [(q, m & ~tm(q)) for q, m in L], s, img[s]); B[s, 'th'] = build('th%d' % s, [(q, m & tm(q)) for q, m in L if (m & tm(q)).any()], s, img[s])
            elif L: B[s, k] = build('%s%d' % (k, s), L, s, img[s])
    hull = build('hull', [(q, np.ones(len(q.V), bool)) for q in outside if not any(x in q.name for x in ('wheel', 'trailer'))], 9, bpy.data.images.new('none', 8, 8)); say('built the bake scene')
    # sky over a narrow street: bright strip above, pale fronts to the sides, wet road below
    w = bpy.data.worlds.new('sky'); sc.world = w; w.use_nodes = True; t = w.node_tree; bg = t.nodes['Background']; tc = t.nodes.new('ShaderNodeTexCoord'); sp = t.nodes.new('ShaderNodeSeparateXYZ'); cr = t.nodes.new('ShaderNodeValToRGB'); t.links.new(tc.outputs['Generated'], sp.inputs[0]); mp = t.nodes.new('ShaderNodeMapRange'); mp.inputs[1].default_value = -1; mp.inputs[2].default_value = 1; t.links.new(sp.outputs[2], mp.inputs[0]); t.links.new(mp.outputs[0], cr.inputs[0]); t.links.new(cr.outputs[0], bg.inputs[0]); e = cr.color_ramp.elements; e[0].position = .49; e[0].color = (.10, .105, .11, 1); e[1].position = .80; e[1].color = (.92, .97, 1.05, 1); [setattr(e.new(p), 'color', c) for p, c in ((.51, (.26, .25, .235, 1)), (.70, (.30, .295, .285, 1)))]
    sc.render.engine = 'CYCLES'; pr = bpy.context.preferences.addons['cycles'].preferences; pr.compute_device_type = 'METAL'; pr.get_devices(); [setattr(d, 'use', d.type == 'METAL') for d in pr.devices]; c = sc.cycles; c.device = 'GPU'; c.samples = SPP; c.use_adaptive_sampling = False; c.use_denoising = False; c.max_bounces = 12; c.diffuse_bounces = 9; c.transparent_max_bounces = 12; c.sample_clamp_indirect = 3; c.sample_clamp_direct = 0; sc.render.bake.margin = 3; sc.render.bake.margin_type = 'EXTEND'; sc.render.bake.use_clear = False
    glow = lambda **g: [setattr(m.node_tree.nodes['glow'].inputs[1], 'default_value', g.get(MATS[m.name.split('_', 1)[1].rsplit('_', 1)[0]]['group'], 0)) for m in bpy.data.materials if m.name.startswith('b_') and m.node_tree.nodes.get('glow')]
    def tilt(v): [setattr(m.node_tree.nodes['tilt'].inputs[1], 'default_value', v) for m in bpy.data.materials if m.name.startswith('b_') and m.node_tree.nodes.get('tilt')]
    def show(cur, bed):
        for (s, k), o in B.items():
            if o: o.hide_render = k in ('cs', 'co', 'bi', 'bo') and k not in (cur, bed)
    def shoot(o, kindof='DIFFUSE', f={'DIRECT', 'INDIRECT'}):
        for x in bpy.context.selected_objects: x.select_set(False)
        o.select_set(True); bpy.context.view_layer.objects.active = o; bpy.ops.object.bake(type=kindof, pass_filter=f, margin=3, use_clear=False)
    def grab(s): a = np.zeros(SIZE[s] ** 2 * 4, 'f'); img[s].pixels.foreach_get(a); return np.nan_to_num(a, nan=0, posinf=0, neginf=0).reshape(SIZE[s], SIZE[s], 4)
    def clear(s): img[s].pixels.foreach_set(np.zeros(SIZE[s] ** 2 * 4, 'f'))
    # who is who on the sheet, so smoothing never crosses from one piece to the next
    ids = {}
    for s in SIZE:
        clear(s); swap = []
        for (q, k), o in B.items():
            if q == s and o and k != 'co':
                for m in o.data.materials:
                    t = m.node_tree; pa = t.nodes.new('ShaderNodeVertexColor'); pa.layer_name = 'Pid'; em = t.nodes.new('ShaderNodeEmission'); t.links.new(pa.outputs[0], em.inputs[0]); out = next(x for x in t.nodes if x.type == 'OUTPUT_MATERIAL'); old = out.inputs[0].links[0].from_socket; t.links.new(em.outputs[0], out.inputs[0]); swap.append((t, out, old))
        c.samples = 1; [shoot(o, 'EMIT', set()) for (q, k), o in B.items() if q == s and o and k != 'co']; a = grab(s); ids[s] = np.round(a[..., 0]).astype(np.int32) + 1024 * np.round(a[..., 1]).astype(np.int32); [t.links.new(old, out.inputs[0]) for t, out, old in swap]
    c.samples = SPP; say('pieces marked')
    def colour_of(s, ks):
        clear(s); c.samples = 1; [shoot(B[s, k], 'DIFFUSE', {'COLOR'}) for k in ks if B.get((s, k))]; c.samples = SPP; return grab(s)[..., :3]
    def calm(a, s):
        """a stray bright texel is one that outshines all but its brightest neighbour: bring it down to them"""
        I = ids[s]
        for _ in range(3):
            L0 = a @ A((.3, .6, .1), 'f'); t1 = np.zeros_like(L0); t2 = t1.copy(); t3 = t1.copy()
            for dy in (-2, -1, 0, 1, 2):
                for dx in (-2, -1, 0, 1, 2):
                    if dy or dx: b = np.where(np.roll(I, (dy, dx), (0, 1)) == I, np.roll(L0, (dy, dx), (0, 1)), 0); n1 = np.maximum(t1, b); r = np.minimum(t1, b); n2 = np.maximum(t2, r); r = np.minimum(t2, r); t1, t2, t3 = n1, n2, np.maximum(t3, r)
            a = a * np.minimum(1, (t3 * 1.02 + 1e-7) / np.maximum(L0, 1e-7))[..., None].astype('f')
        return a
    def smooth(a, s, n=4):
        if a.min() >= 0: a = calm(a, s)
        I = ids[s]; lum = lambda x: x @ A((.3, .6, .1), 'f')
        for lv in range(n):
            st = 1 << lv; acc = a.copy(); wt = np.ones(a.shape[:2], 'f'); L0 = lum(a)
            for dy, dx in ((0, 1), (1, 0), (0, -1), (-1, 0), (1, 1), (1, -1), (-1, 1), (-1, -1)):
                b = np.roll(a, (dy * st, dx * st), (0, 1)); J = np.roll(I, (dy * st, dx * st), (0, 1)); L1 = lum(b); k = (J == I) * np.exp(-np.abs(L1 - L0) / (.30 * (np.abs(L0) + np.abs(L1)) + (1e-5 if n > 2 else .03)) * (1 + lv)) * (.75 if dx and dy else 1); acc += b * k[..., None].astype('f'); wt += k.astype('f')
            a = acc / wt[..., None]
        return a
    def mend(a, s, levels=4):
        """fills the holes that few rays leave in weak light. first a wide average inside each piece, then a second one that follows the steps of the first, so real shadows stay"""
        I = ids[s]; W = ((0, 1), (1, 0), (0, -1), (-1, 0), (1, 1), (1, -1), (-1, 1), (-1, -1))
        def run(x, guide):
            for lv in range(levels):
                st = 1 << lv; acc = x.copy(); wt = np.ones(I.shape, 'f')
                for d in W:
                    sh = (d[0] * st, d[1] * st); k = (np.roll(I, sh, (0, 1)) == I).astype('f') * (.7 if d[0] and d[1] else 1)
                    if guide is not None: g1 = np.roll(guide, sh, (0, 1)); k *= np.exp(-np.abs(g1 - guide) / (.12 * (g1 + guide) + 1e-6))
                    acc += np.roll(x, sh, (0, 1)) * k[..., None]; wt += k
                x = acc / wt[..., None]
            return x
        wide = run(a, None)
        return wide if a.min() < 0 else run(a, wide @ A((.3, .6, .1), 'f'))
    def spread(a, s, n=4):
        """colour runs out over the gaps between pieces, so filtering at the edge stays clean"""
        ok = ids[s] > 0; a = a.copy()
        for _ in range(n):
            acc = np.zeros_like(a); w = np.zeros(ok.shape, 'f')
            for d in ((0, 1), (1, 0), (0, -1), (-1, 0)): o2 = np.roll(ok, d, (0, 1)); acc += np.roll(a, d, (0, 1)) * o2[..., None]; w += o2
            f = ~ok & (w > 0); a[f] = acc[f] / w[f][:, None]; ok = ok | f
        return a
    def save(a, s, n):
        d = OUT + 'BusLight/4k/'; os.makedirs(d, exist_ok=True); o = bpy.data.images.new(n, SIZE[s], SIZE[s], alpha=False, float_buffer=True); o.colorspace_settings.name = 'Non-Color'; p = np.concatenate([a, np.ones(a.shape[:2] + (1,), 'f')], -1).astype('f'); o.pixels.foreach_set(p.ravel()); st = sc.render.image_settings; st.file_format = 'OPEN_EXR'; st.color_depth = '16'; st.exr_codec = 'ZIP'; st.color_mode = 'RGB'; sc.view_settings.view_transform = 'Raw'; o.save_render(d + n + '.exr', scene=sc); bpy.data.images.remove(o); say('saved', n, 'mean', round(float(a[ids[s] > 0].mean()), 4))
    alb = {}
    def light(s, sky, g, cur, beds=('bi', 'bo')):
        """everything of one deck under one light. thin cloth is seen with what shines through it"""
        bg.inputs[1].default_value = sky; glow(**g); clear(s); show(cur, 'bi'); [shoot(B[s, k]) for k in ('st', 'bi') if B.get((s, k))]
        if s == 0 and B.get((0, 'bo')): show(cur, 'bo'); shoot(B[0, 'bo']); show(cur, 'bi')
        a = grab(s); ks = [k for k in ('th', cur) if B.get((s, k))]
        if ks:
            key = (s, cur); alb.setdefault(key, colour_of(s, ks)); glow(**g); clear(s); [shoot(B[s, k], 'COMBINED', {'DIRECT', 'INDIRECT', 'DIFFUSE', 'TRANSMISSION'}) for k in ks]; b = grab(s)[..., :3]; al = alb[key]; m = al.max(-1) > 1e-4; a[..., :3][m] = b[m] / np.maximum(al[m], .012)
        return a[..., :3]
    only = [x for x in ARG if x.startswith('d')]; decks = [int(x[1:]) for x in only] or ([] if any(x.startswith('clean') for x in ARG) else [1, 0, 2])
    # what a shiny thing sees: the whole room from its middle, once per light. seen looking along +x, up is up
    from mathutils import Matrix
    cam = bpy.data.objects.new('pano', bpy.data.cameras.new('pano')); sc.collection.objects.link(cam); sc.camera = cam; cam.data.type = 'PANO'
    for o_ in (cam.data, getattr(cam.data, 'cycles', None)):
        try: o_.panorama_type = 'EQUIRECTANGULAR'
        except Exception: pass
    show('cs', 'bi'); sc.render.resolution_x, sc.render.resolution_y, sc.render.resolution_percentage = 1024, 512, 100; st = sc.render.image_settings; st.file_format = 'OPEN_EXR'; st.color_depth = '16'; st.color_mode = 'RGB'; c.use_denoising = True; c.samples = 128
    for s, at in ((0, (.9, 3.55, 0)), (1, (-1.2, 1.5, .05)), (2, (5.45, 3.35, 0))):
        f, u = A((-1, 0, 0.)), A((0, 0, 1.)); r = np.cross(f, u); m = np.eye(4); m[:3, 0] = r; m[:3, 1] = u; m[:3, 2] = -f; m[:3, 3] = (-at[0], -at[2], at[1]); cam.matrix_world = Matrix(m.tolist())
        for n, sky, g in (('D', 1, {}), ('A', 0, dict(alley=40)), ('L', 0, dict(lamp=40))): bg.inputs[1].default_value = sky; glow(**g); sc.render.filepath = OUT + 'BusLight/4k/env%d_%s.exr' % (s, n); bpy.ops.render.render(write_still=True)
        say('room', s, 'seen')
    c.use_denoising = False; c.samples = SPP
    # decks that were traced earlier: only take the stray texels out
    for s in [int(x[5:]) for x in ARG if x.startswith('clean')]:
        for n in 'DEABLRG':
            p = OUT + 'BusLight/4k/lm%d_%s.exr' % (s, n)
            if os.path.exists(p): o_ = bpy.data.images.load(p); o_.colorspace_settings.name = 'Non-Color'; a = np.zeros(SIZE[s] ** 2 * 4, 'f'); o_.pixels.foreach_get(a); a = a.reshape(SIZE[s], SIZE[s], 4)[..., :3].copy(); bpy.data.images.remove(o_); save(spread(mend(a, s), s), s, 'lm%d_%s' % (s, n))
    for s in decks:
        P = {0: [('D', 1, {}, 'cs'), ('E', 1, {}, 'co'), ('A', 0, dict(alley=40), 'cs'), ('B', 0, dict(alley=40), 'co'), ('L', 0, dict(lamp=40), 'cs'), ('R', 0, dict(bunk=100), 'cs')], 1: [('D', 1, {}, 'cs'), ('A', 0, dict(alley=40), 'cs'), ('L', 0, dict(lamp=40), 'cs')], 2: [('D', 1, {}, 'cs'), ('L', 0, dict(lamp=40), 'cs')]}[s]
        for n, sky, g, cur in P: tilt((0, 0, 0)); save(spread(mend(calm(light(s, sky, g, cur), s), s), s), s, 'lm%d_%s' % (s, n))
        # how much brighter each piece would be if it leaned along x, y or z (in the game's axes)
        mix = (1, {}, 'cs') if s == 0 else (.6, dict(lamp=8 if s == 1 else 14, alley=4), 'cs'); c.samples = max(32, SPP // 2); base = smooth(light(s, *mix), s, 4); G = np.zeros_like(base); D = .55
        for i, ax in enumerate(((-1, 0, 0), (0, 0, 1), (0, -1, 0))): tilt(tuple(D * x for x in ax)); e = smooth(light(s, *mix), s, 4); G[..., i] = np.clip(np.nan_to_num((e - base) @ A((.3, .6, .1))) / np.maximum(base @ A((.3, .6, .1)), 1e-5) / D, -1.6, 1.6)
        tilt((0, 0, 0)); c.samples = SPP; save(spread(mend(G, s), s), s, 'lm%d_G' % s)
if 'light' in ARG: bake_all()
say('finished')
