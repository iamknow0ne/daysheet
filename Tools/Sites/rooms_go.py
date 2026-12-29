"""rooms_go.py stay...: starts rooms_q.sh on its own feet, so that it lives on when the window it was called from closes. Takes back an older queue of mine first."""
import os, subprocess, sys
H = os.path.dirname(os.path.abspath(__file__)); R = H + '/../..'
subprocess.run(['bash', H + '/rooms_stop.sh']); subprocess.Popen(['bash', 'Tools/Sites/rooms_q.sh', *sys.argv[1:]], cwd=R, stdin=subprocess.DEVNULL, stdout=open(R + '/Logs/rooms_u.log', 'w'), stderr=subprocess.STDOUT, start_new_session=True); print('queue started:', len(sys.argv) - 1, 'stays')
