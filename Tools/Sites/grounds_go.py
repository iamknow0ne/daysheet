#!/usr/bin/env python3
"""grounds_go.py "job" "job" ...   starts grounds_u.sh on its own, so that it outlives the shell that called it. Words go to /tmp/gu.log. Refuses while an earlier one is still running."""
import subprocess, sys, os
if subprocess.run(['pgrep', '-f', 'zsh Tools/Sites/grounds_u.sh'], capture_output=True).stdout.strip(): sys.exit('one is running')
os.chdir(os.path.dirname(os.path.abspath(__file__)) + '/../..'); p = subprocess.Popen(['nice', '-n', '10', '/bin/zsh', 'Tools/Sites/grounds_u.sh', *sys.argv[1:]], stdout=open('/tmp/gu.log', 'w'), stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL, start_new_session=True); print('started', p.pid)
