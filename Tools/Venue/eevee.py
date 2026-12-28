sc = bpy.context.scene; w = sc.world or bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; bg = w.node_tree.nodes.get('Background'); bg.inputs[0].default_value = (.6, .7, .8, 1); sc.view_settings.view_transform = 'AgX'
for n in ('V_ph', 'V_parts'):
    c = bpy.data.collections.get(n)
    if c: c.hide_render = True
F_ = STAGE
for nm, eye, to, lens, sky, ev in (('e_dress', (16.7, F_ + 1.65, 36.3), (12.6, F_ + .85, 39), 17, .02, 1.2), ('e_hall', (5.6, -1.35, 21.9), (0, -3.1, 33), 17, .02, 1.6), ('e_cor', (12, F_ + 1.65, 34.9), (20, F_ + 1.3, 34.75), 17, .02, 1.0), ('e_court', (2.2, 1.65, 4.9), (1.4, 2.1, 15), 16, 1.0, .4)):
    bg.inputs[1].default_value = sky; sc.view_settings.exposure = ev; snap(nm, eye, to, lens, 1280, 720, 'BLENDER_EEVEE'); print(nm)
