"""Stills from Blender with real light, to judge shapes and mood before anything goes to Unity.
SHOTS = [(name, eye, target, fov, light), ...] set by the caller; light: day, night or lamps."""
import importlib, sys, os
sys.path.insert(0, os.path.expanduser('~/vibecoding/DaySheet/Tools/Set/Bus')); import kit; importlib.reload(kit); from kit import *
from mathutils import Matrix
def ready(samples=48, w=1280, h=720):
    sc = bpy.context.scene; sc.render.engine = 'CYCLES'; pr = bpy.context.preferences.addons['cycles'].preferences; pr.compute_device_type = 'METAL'; pr.get_devices()
    for d in pr.devices: d.use = d.type == 'METAL'
    c = sc.cycles; c.device = 'GPU'; c.samples = samples; c.use_adaptive_sampling = True; c.adaptive_threshold = .04; c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'; c.max_bounces = 10; c.diffuse_bounces = 6; c.sample_clamp_indirect = 8; sc.render.resolution_x = w; sc.render.resolution_y = h; sc.render.resolution_percentage = 100
    sc.render.image_settings.file_format = 'JPEG'; sc.render.image_settings.quality = 88; sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'None'
LIGHT = dict(day=dict(sky=(.80, .88, 1.0, 3.0), alley=.05, lamp=0, read=0, ev=4.6), bunk=dict(sky=(.80, .88, 1.0, 3.0), alley=.08, lamp=0, read=0, ev=6.2), lamps=dict(sky=(.80, .88, 1.0, 1.2), alley=.25, lamp=6, read=0, ev=.8), read=dict(sky=(.80, .88, 1, .6), alley=.1, lamp=0, read=18, ev=1.6), night=dict(sky=(1, .52, .2, .10), alley=.25, lamp=0, read=0, ev=4.4), out=dict(sky=(.80, .88, 1, 1.0), alley=.2, lamp=2, read=0, ev=.3))
def light(k):
    L = LIGHT[k]; sc = bpy.context.scene; w = sc.world or bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; b = w.node_tree.nodes.get('Background') or w.node_tree.nodes.new('ShaderNodeBackground'); b.inputs[0].default_value = (*L['sky'][:3], 1); b.inputs[1].default_value = L['sky'][3]; sc.view_settings.exposure = L['ev']
    for n, d in MATS.items():
        m = bpy.data.materials.get(n)
        if m and d.get('glow'):
            q = next(x for x in m.node_tree.nodes if x.type == 'BSDF_PRINCIPLED'); q.inputs['Emission Strength'].default_value = {'lamp': L['lamp'] * d['glow'][3] / 900, 'alley': L['alley'] * 4, 'bunk': L['read'], 'always': .25}.get(d.get('group'), 0)
def shot(name, eye, at, fov=68, k='day', dof=0):
    light(k); sc = bpy.context.scene; c = bpy.data.objects.get('eye') or bpy.data.objects.new('eye', bpy.data.cameras.new('eye')); c.name = 'eye'
    if not c.users_collection: sc.collection.objects.link(c)
    e, a = tob(A(eye, float)), tob(A(at, float)); f = a - e; f /= np.linalg.norm(f); r = np.cross(f, (0, 0, 1)); r /= np.linalg.norm(r); u = np.cross(r, f); m = np.eye(4); m[:3, 0] = r; m[:3, 1] = u; m[:3, 2] = -f; m[:3, 3] = e; c.matrix_world = Matrix(m.tolist())
    c.data.sensor_fit = 'VERTICAL'; c.data.angle = math.radians(fov); c.data.clip_start = .01; sc.camera = c; sc.render.filepath = ROOT + '/Captures/' + name + '.jpg'; t = time.time(); bpy.ops.render.render(write_still=True); print(name, round(time.time() - t, 1), 's')
if globals().get('SHOTS'):
    ready(*globals().get('SIZE', (48, 1280, 720)))
    for q in SHOTS: shot(*q)
