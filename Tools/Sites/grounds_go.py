#!/usr/bin/env python3
"""grounds_go.py "job" "job" ...   starts grounds_u.sh on its own, so that it outlives the shell that called it. Words go to /tmp/gu.log. Refuses while an earlier one is still running."""
import subprocess, sys, os
PID = '/tmp/gu.pid'
def alive(): 
    try: q = int(open(PID).read()); return 'grounds_u.sh' in subprocess.run(['ps', '-o', 'command=', '-p', str(q)], capture_output=True, text=True).stdout
    except Exception: return False
if alive(): sys.exit('one is running')
os.chdir(os.path.dirname(os.path.abspath(__file__)) + '/../..'); p = subprocess.Popen(['nice', '-n', '10', '/bin/zsh', 'Tools/Sites/grounds_u.sh', *sys.argv[1:]], stdout=open('/tmp/gu.log', 'w'), stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL, start_new_session=True); open(PID, 'w').write(str(p.pid)); print('started', p.pid)
