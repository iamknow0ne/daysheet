"""Venue: a windowless editor on a private copy of the project (/private/tmp/ds_venue), so that long work never blocks the shared window.
own.py up | sync (project -> copy) | run a.cs b.cs (sync, build, run) | home (results -> project) | down"""
import glob, os, shutil, signal, subprocess, sys, time
H = os.path.dirname(os.path.abspath(__file__)); P = os.path.realpath(H + '/../..'); C = '/private/tmp/ds_venue'; sys.dont_write_bytecode = True; os.environ['DS_WHO'] = 'Venue'
U = '/Applications/Unity/Hub/Editor/6000.5.1f1/Unity.app/Contents/MacOS/Unity'; LOG = C + '/Logs/ds_editor.log'; PID = C + '/Logs/ds_editor.pid'
def rs(a, b, *x): subprocess.run(['rsync', '-a', *x, a, b], check=True)
def sync():
    for d in ('Assets/DS/Scripts/', 'Assets/DS/Editor/', 'Tools/'): rs(P + '/' + d, C + '/' + d, '--delete', '--delete-excluded', '--exclude=.venv', '--exclude=/Venue/dl', '--exclude=/Show', '--exclude=/Mind', '--exclude=/Ui', '--exclude=/Cast') if d.endswith('Editor/') else rs(P + '/' + d, C + '/' + d, '--delete', '--exclude=.venv', '--exclude=/Venue/dl')
    drop()
    for f in glob.glob(H + '/cs/*.cs'):
        b = os.path.basename(f); shutil.copyfile(f, C + ('/Assets/DS/Editor/Venue/' if b[:-3] in ('VenueMeshImporter', 'VenueMats', 'VenueBuild', 'VenueEye') else '/Assets/DS/Scripts/Set/Venue/') + b)
    for d in ('Mesh/', 'Tex/', 'Prop/', 'Cards/'): rs(P + '/Assets/DS/Art/Venue/' + d, C + '/Assets/DS/Art/Venue/' + d, '--delete')
def drop():
    for n in ('Play', 'Ui', 'Cast', 'Mind', 'Show'):                      # other people's work in progress: only the empty assemblies stay
        for f in glob.glob(C + '/Assets/DS/Scripts/' + n + '/**/*.cs*', recursive=True): os.remove(f)
    for n in ('Show', 'Mind', 'Ui', 'Cast'):
        shutil.rmtree(C + '/Assets/DS/Editor/' + n, ignore_errors=True); m = C + '/Assets/DS/Editor/' + n + '.meta'; os.path.exists(m) and os.remove(m)
def up():
    os.makedirs(C + '/Logs', exist_ok=True); l = C + '/Temp/UnityLockfile'
    if os.path.exists(l): os.remove(l)
    e = dict(os.environ, UNITY_MCP_ALLOW_BATCH='1'); q = subprocess.Popen(['nice', '-n', '3', U, '-batchmode', '-projectPath', C, '-accept-apiupdate', '-logFile', LOG], env=e, start_new_session=True, stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); open(PID, 'w').write(str(q.pid))
sys.path.insert(0, C + '/Tools')
def d():
    import ds; assert ds.P == C, ds.P; return ds
def home():
    for a in ('Mat/', 'Air/'): rs(C + '/Assets/DS/Art/Venue/' + a, P + '/Assets/DS/Art/Venue/' + a)
    for m in ('Mat.meta', 'Air.meta'): os.path.exists(P + '/Assets/DS/Art/Venue/' + m) or shutil.copy(C + '/Assets/DS/Art/Venue/' + m, P + '/Assets/DS/Art/Venue/' + m)
    os.makedirs(P + '/Assets/DS/Resources/Set', exist_ok=True); [shutil.copy(f, P + '/Assets/DS/Resources/Set/') for f in glob.glob(C + '/Assets/DS/Resources/Set/Venue.prefab*')]; m = P + '/Assets/DS/Resources/Set.meta'; os.path.exists(m) or shutil.copy(C + '/Assets/DS/Resources/Set.meta', m); print('home')
k = sys.argv[1]
if k == 'up': up(); print('ready' if d().ready(1500) else 'not ready')
elif k == 'sync': sync()
elif k == 'home': home()
elif k == 'down': os.kill(int(open(PID).read()), signal.SIGTERM)
elif k == 'run':
    s = d()
    if '-' not in sys.argv: sync(); ok = s.build()
    else: ok = True
    if ok:
        for f in sys.argv[2:]:
            if f == '-': continue
            t = time.time(); print('==', f, flush=True); o = C + '/Logs/venue_out.txt'; os.path.exists(o) and os.remove(o); r = s.cs('System.Func<string> go = () => { ' + open(H + '/' + f).read() + ' }; string zz; try { zz = go(); } catch (System.Exception ex9) { zz = "EXCEPTION " + ex9; } System.IO.File.WriteAllText("Logs/venue_out.txt", zz ?? "null"); return "ok";', 60)
            if r != 'ok' and 'timed out' not in str(r): print('REFUSED', str(r)[:900], flush=True); continue
            while not os.path.exists(o) and s.alive() and time.time() - t < 1500: time.sleep(1)
            time.sleep(.3); print(open(o).read()[:6000] if os.path.exists(o) else r, flush=True); print(round(time.time() - t), 's', flush=True)
    for f in glob.glob(C + '/Captures/venue_*.jpg'): shutil.copy2(f, P + '/Captures/')
