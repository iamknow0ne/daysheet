# runs a shell line detached from this terminal: bg.py '<line>' ; output in Logs/ui_run.log, last line END
import os, subprocess, sys
P = os.path.realpath(os.path.dirname(os.path.realpath(__file__)) + '/../..'); os.environ['DS_WHO'] = 'Ui'; l = open(P + '/Logs/ui_run.log', 'w')
subprocess.Popen(['/bin/sh', '-c', sys.argv[1] + '; echo END'], cwd=P, stdout=l, stderr=l, stdin=subprocess.DEVNULL, start_new_session=True)
