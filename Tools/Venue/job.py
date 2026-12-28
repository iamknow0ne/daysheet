"""job.py name command...: runs it on its own, output in dl/log/<name>.log, 'EXIT n' at the end."""
import os, subprocess, sys
H = os.path.dirname(os.path.abspath(__file__)); os.makedirs(H + '/dl/log', exist_ok=True); f = H + '/dl/log/%s.log' % sys.argv[1]; c = ' '.join(sys.argv[2:])
subprocess.Popen(['zsh', '-c', 'cd "%s"; export DS_WHO=Venue PYTHONDONTWRITEBYTECODE=1; { %s ; } > "%s" 2>&1; echo "EXIT $?" >> "%s"' % (os.path.realpath(H + '/../..'), c, f, f)], start_new_session=True, stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
