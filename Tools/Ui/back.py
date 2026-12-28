import os, sys, time
sys.path.insert(0, os.path.expanduser('~/vibecoding/DaySheet/Tools')); os.environ['DS_WHO'] = 'Ui'; import ds
for c in ('EditorApplication.isPlaying=false; return 1;', 'DS.Ed.UiBuild.Size(0,0); UnityEditor.SceneManagement.EditorSceneManager.OpenScene("Assets/DS/Scenes/Game.unity"); return 1;'):
    try: print(ds.cs(c, 15))
    except Exception as e: print(type(e).__name__)
    time.sleep(3)
ds.release()
