#!/usr/bin/env python3
"""One turn in the shared editor: look.py <prefix> '<w>x<h> names...' ['<w>x<h> names...'] [build] [assets]"""
import glob, os, re, subprocess, sys, time
P = os.path.realpath(os.path.dirname(os.path.realpath(__file__)) + '/../..'); os.chdir(P); sys.path.insert(0, 'Tools'); os.environ['DS_WHO'] = 'Ui'; import ds, signal
signal.signal(signal.SIGTERM, lambda *a: sys.exit(9)); say = lambda *a: print(*a, flush=True); pre = sys.argv[1]; runs = [a for a in sys.argv[2:] if re.match(r'\d+x\d+ ', a)]; ds.hold(10); t0 = time.time()
def ask(c, to=60):
    if (ds.held() or {}).get('who') != 'Ui': say('the turn is over'); sys.exit(4)
    for k in range(6):
        try: return ds.cs(c, to)
        except Exception as e: say('again', type(e).__name__); time.sleep(6); ds.ready(90)
def size(w, h): return ask('return DS.Ed.UiBuild.Size(%d,%d);' % (w, h))
try:
    if 'build' in sys.argv:
        for _ in range(6):
            q = subprocess.run([sys.executable, 'Tools/ds.py', 'build'], capture_output=True, text=True); r = q.stdout + q.stderr[-120:]; say(r[-700:])
            if 'compiled ok' in r: break
            if 'ERRORS' in r and 'DS/Scripts/Ui' in r: sys.exit(1)
            time.sleep(12)
        else: sys.exit(1)
    if 'assets' in sys.argv:
        try: say(ds.cs('return DS.Ed.UiBuild.Letters();', 400))
        except Exception as e: say('assets', type(e).__name__)
        time.sleep(4); ds.ready()
    ask('var s=UnityEditor.SceneManagement.EditorSceneManager.GetActiveScene(); if(s.isDirty) UnityEditor.SceneManagement.EditorSceneManager.SaveScene(s); UnityEditor.SceneManagement.EditorSceneManager.OpenScene("Assets/DS/Scenes/UiTest.unity"); return 1;')
    w, h = map(int, runs[0].split()[0].split('x')); say(size(w, h)); os.makedirs('Captures/Ui', exist_ok=True); [os.remove(f) for f in glob.glob('Captures/Ui/' + pre + '*.jpg')]; n = ds.size(); ds.play(5)
    for i, r in enumerate(runs):
        w, h = map(int, r.split()[0].split('x')); i and size(w, h); say(ask('return DS.UiTest.It==null?"no test":DS.UiTest.It.ready+" "+DS.UiTest.Shots("%s","%s");' % (r.split(' ', 1)[1], pre + ('' if i == 0 else 'n_'))))
        for _ in range(100):
            time.sleep(1.2)
            if ask('return DS.UiTest.done.ToString();', 10) != 'False': break
    say('fps', ask('return (1f/Time.smoothDeltaTime).ToString("0");')); ds.errs(n, 10)
finally:
    try:
        if (ds.held() or {}).get('who') != 'Ui': raise IOError('not mine any more')
        ds.cs('EditorApplication.isPlaying=false; return 1;'); time.sleep(2); ds.ready(60); ds.cs('DS.Ed.UiBuild.Size(0,0); UnityEditor.SceneManagement.EditorSceneManager.OpenScene("Assets/DS/Scenes/Game.unity"); return 1;')
    except Exception as e: say('put back:', type(e).__name__)
    ds.release(); say('%.0f s' % (time.time() - t0))
    if os.path.exists('Tools/Ui/shots.zip'): os.remove('Tools/Ui/shots.zip')
    f = glob.glob('Captures/Ui/' + pre + '*.jpg'); f and subprocess.run(['zip', '-qj', 'Tools/Ui/shots.zip'] + f)
