#!/usr/bin/env python3
"""bg.py name command...   runs a job in a session of its own, so it outlives the connection. Words go to Tools/Set/tmp/name.log and end with DONE."""
import os, subprocess, sys, time
P = os.path.realpath(os.path.dirname(os.path.abspath(__file__)) + '/../../..'); f = P + '/Tools/Set/tmp/%s.log' % sys.argv[1]
if os.fork(): sys.exit()
os.setsid()
if os.fork(): os._exit(0)
o = open(f, 'w'); os.dup2(o.fileno(), 1); os.dup2(o.fileno(), 2); os.dup2(os.open('/dev/null', os.O_RDONLY), 0); os.chdir(P); t = time.time(); r = subprocess.run(sys.argv[2:]).returncode; print('DONE', r, round(time.time() - t), 's', flush=True)
