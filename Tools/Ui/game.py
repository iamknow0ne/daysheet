#!/usr/bin/env python3
"""One turn in Game.unity with the interface joined up: takes a still after each step."""
import glob, os, subprocess, sys, time
P = os.path.realpath(os.path.dirname(os.path.realpath(__file__)) + '/../..'); os.chdir(P); sys.path.insert(0, 'Tools'); os.environ['DS_WHO'] = 'Ui'; import ds, signal
signal.signal(signal.SIGTERM, lambda *a: sys.exit(9)); say = lambda *a: print(*a, flush=True); ds.hold(10); t0 = time.time(); pre = 'g_'
def ask(c, to=60):
    if (ds.held() or {}).get('who') != 'Ui': say('the turn is over'); sys.exit(4)
    for k in range(5):
        try: return ds.cs(c, to)
        except Exception as e: say('again', type(e).__name__); time.sleep(6); ds.ready(90)
tap = 'foreach(var t in UnityEngine.Object.FindObjectsByType<DS.Tap>()) if(t.name=="%s"){t.did(); return "pressed";} return "no such thing";'
steps = [('DS.Ui.Saved=()=>"La Maroquinerie, 14:32"; DS.UiTest.Go("title"); return DS.Tour.road!=null;', 2, 'title'), ('DS.UiTest.Go("photo"); return 1;', 8, 'photo'), ('DS.UiTest.Go("create3"); return 1;', 1.5, 'road'), (tap % 'next', 16, 'wake'),
  ('return DS.Tour.road.story.now!=null?DS.Tour.road.story.now.sit.id:"nothing yet";', 4, 'world'), ('DS.Phone.locked=true; DS.Phone.Raise(); return DS.Phone.Now%1440/60f;', 2, 'lock'), ('DS.Phone.It.OpenThread("partner"); return DS.Pocket.threads.Count;', 1.5, 'partner'),
  ('DS.Phone.It.CallUp("partner"); return DS.Happening.Open+" "+(DS.Tour.road.story.now!=null?DS.Tour.road.story.now.sit.id:"none");', 12, 'call'), (tap % 'do 1', 1.8, 'after'), ('DS.Pilot.It.Rise(); return DS.Hands.prompt;', 9, 'up'), ('DS.Phone.Raise("sheet"); return DS.Ui.Busy;', 1.5, 'sheet'),
  ('DS.Phone.Lower(); foreach(var a in DS.Lives.It.bodies.Values) if(a.isActiveAndEnabled&&a.who.act!="sleep"){DS.Ev.TalkTo?.Invoke(a.who); return a.who.id;} return "nobody";', 2, 'talk'), (tap % 'say 1', 9, 'answer'), ('DS.Talk.End(); DS.Ui.ShowDiary(); return 1;', 12, 'diary')]
try:
    if 'build' in sys.argv:
        for _ in range(6):
            q = subprocess.run([sys.executable, 'Tools/ds.py', 'build'], capture_output=True, text=True); r = q.stdout + q.stderr[-120:]; say(r[-900:])
            if 'compiled ok' in r: break
            if 'ERRORS' in r and 'DS/Scripts/Ui' in r: sys.exit(1)
            time.sleep(12)
        else: sys.exit(1)
        try: say(ds.cs('return DS.Ed.UiBuild.Letters();', 400))
        except Exception as e: say('letters', type(e).__name__)
        time.sleep(3); ds.ready()
    ask('var s=UnityEditor.SceneManagement.EditorSceneManager.GetActiveScene(); if(s.name!="Game"){ if(s.isDirty) UnityEditor.SceneManagement.EditorSceneManager.SaveScene(s); UnityEditor.SceneManagement.EditorSceneManager.OpenScene("Assets/DS/Scenes/Game.unity"); } return DS.Ed.UiBuild.Size(1920,1080);')
    os.makedirs('Captures/Ui', exist_ok=True); [os.remove(f) for f in glob.glob('Captures/Ui/g_*.jpg')]; n = ds.size(); ds.play(14)
    for code, wait, name in steps:
        say(name, ask(code)); time.sleep(wait); f = 'Captures/Ui/%s%s.jpg' % (pre, name); ask('DS.Eye.file="%s"; return 1;' % f); time.sleep(1.2)
    say('fps', ask('return (1f/Time.smoothDeltaTime).ToString("0");')); ds.errs(n, 14)
finally:
    try:
        if (ds.held() or {}).get('who') != 'Ui': raise IOError('not mine any more')
        ds.cs('EditorApplication.isPlaying=false; return 1;'); time.sleep(2); ds.ready(60); ds.cs('return DS.Ed.UiBuild.Size(0,0);')
    except Exception as e: say('put back:', type(e).__name__)
    ds.release(); say('%.0f s' % (time.time() - t0)); os.path.exists('Tools/Ui/shots.zip') and os.remove('Tools/Ui/shots.zip'); f = glob.glob('Captures/Ui/' + pre + '*.jpg'); f and subprocess.run(['zip', '-qj', 'Tools/Ui/shots.zip'] + f)
