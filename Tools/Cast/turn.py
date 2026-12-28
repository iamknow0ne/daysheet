#!/usr/bin/env python3
"""turn.py name step step ...   My turn in the shared editor, detached from whoever started it: waits in the queue, builds (again if somebody's file is broken), runs each step, gives the editor back.
A step is C#, or: play <s> | stop | wait <s> | stay <s> (keep the editor that long or until Logs/cast_go exists).   Output: Logs/cast_<name>.log, last line END."""
import os, subprocess, sys, time
R = os.path.realpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../..')); L = R + '/Logs/cast_%s.log' % sys.argv[1]
if '--here' not in sys.argv:
    if 'build' in sys.argv and subprocess.run([sys.executable, R + '/Tools/Cast/check.py']).returncode: print('NOT QUEUED: fix this first'); sys.exit(1)
    open(L, 'w').close(); subprocess.Popen([sys.executable, os.path.abspath(__file__)] + sys.argv[1:] + ['--here'], start_new_session=True, stdin=subprocess.DEVNULL, stdout=open(L, 'a'), stderr=subprocess.STDOUT, cwd=R); print('queued'); sys.exit()
E = dict(os.environ, DS_WHO='Cast', PYTHONUNBUFFERED='1'); steps = [a for a in sys.argv[2:] if a != '--here']
def ds(*a, t=420):
    try: return subprocess.run([sys.executable, 'Tools/ds.py', *a], capture_output=True, text=True, env=E, timeout=t).stdout
    except subprocess.TimeoutExpired: return 'timed out'
def say(s): print(time.strftime('%H:%M:%S ') + s.strip()[:1800], flush=True)
subprocess.run([sys.executable, 'Tools/ds.py', 'hold', '10'], env=E); say('MY TURN')
try:
    for s in steps:
        if s == 'build':
            for k in range(7):
                o = ds('build')
                if 'compiled ok' in o: say('compiled ok'); break
                say(o[-700:]); time.sleep(20)
        elif s.startswith('play'): say('play ' + ds('play', s.split()[1])[-900:])
        elif s == 'stop': ds('stop'); time.sleep(3); say('stopped')
        elif s.startswith('wait'): time.sleep(float(s.split()[1]))
        elif s.startswith('stay'):
            e = time.time() + float(s.split()[1]); g = R + '/Logs/cast_go'; say('staying')
            while time.time() < e and not os.path.exists(g): time.sleep(1)
            if os.path.exists(g): os.remove(g)
        else: say(s[:60] + ' -> ' + ds('cs', s, '400')[-1500:])
finally: ds('stop') if any(s.startswith('play') for s in steps) else None; ds('release'); say('END')
