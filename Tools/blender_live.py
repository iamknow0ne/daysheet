"""Runs inside a normal, visible Blender window and lets the build scripts work in it, step by step, so the owner can watch.
Started by bl.py. Listens on this Mac only, runs one script at a time on Blender's own thread."""
import bpy, io, json, queue, socket, sys, threading, traceback, contextlib
PORT = int(sys.argv[sys.argv.index('--') + 1]) if '--' in sys.argv else 9877
jobs = queue.Queue(); space = {'bpy': bpy, '__name__': '__live__'}

def serve():
    s = socket.socket(); s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1); s.bind(('127.0.0.1', PORT)); s.listen(4)
    while True:
        c, _ = s.accept(); threading.Thread(target=one, args=(c,), daemon=True).start()

def one(c):
    with c, c.makefile('rwb') as f:
        code = json.loads(f.readline())['code']; done = queue.Queue(); jobs.put((code, done))
        f.write((json.dumps(done.get()) + '\n').encode()); f.flush()

def redraw():
    for w in bpy.context.window_manager.windows:
        for a in w.screen.areas: a.tag_redraw()

def tick():
    try: code, done = jobs.get_nowait()
    except queue.Empty: return .05
    out = io.StringIO(); ok = True
    try:
        w = bpy.context.window_manager.windows[0]; a = next((x for x in w.screen.areas if x.type == 'VIEW_3D'), None)
        o = dict(window=w); 
        if a: o.update(area=a, region=next(r for r in a.regions if r.type == 'WINDOW'))
        with contextlib.redirect_stdout(out), bpy.context.temp_override(**o): exec(compile(code, '<live>', 'exec'), space)
    except Exception: ok = False; out.write(traceback.format_exc())
    redraw(); done.put({'ok': ok, 'out': out.getvalue()[-6000:]}); return .02

threading.Thread(target=serve, daemon=True).start(); bpy.app.timers.register(tick, persistent=True)
