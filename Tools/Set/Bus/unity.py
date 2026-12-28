#!/usr/bin/env python3
"""unity.py 'C# expression' ...   takes the shared editor and runs each expression inside it. Long work outlives the bridge: the editor writes its answer to a file and we wait for that.
'build' takes in changed scripts first. The editor is given back at the end, whatever happens."""
import json, os, subprocess, sys, time
P = os.path.realpath(os.path.dirname(os.path.abspath(__file__)) + '/../../..'); E = dict(os.environ, DS_WHO='Bus'); F = P + '/Tools/Set/tmp/job.txt'
def ds(*a): return subprocess.run(['python3', P + '/Tools/ds.py', *a], env=E, capture_output=True, text=True, cwd=P).stdout.strip()
print(ds('hold', '10')[-200:], flush=True)
try:
    for x in sys.argv[1:]:
        t = time.time()
        if x == 'build': print('build:', ds('build')[-700:], flush=True); continue
        if os.path.exists(F): os.remove(F)
        code = 'EditorApplication.delayCall += () => { string r; try { r = "" + (%s); } catch (System.Exception e) { r = "FAILED " + e; } System.IO.File.WriteAllText("Tools/Set/tmp/job.txt", r); }; return "started";' % x
        a = ds('cs', code); 
        while not os.path.exists(F) and time.time() - t < 420: time.sleep(1); 
        time.sleep(.3); print('%4d s' % (time.time() - t), x[:70], '->', open(F).read()[:1500] if os.path.exists(F) else 'no answer ' + a[-300:], flush=True)
finally: ds('release'); print('released', flush=True)
