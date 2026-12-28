#!/usr/bin/env python3
"""Works in a visible Blender window.
  bl.py up [port]            open the window (default port 9877; give each builder its own)
  bl.py run file.py [port]   run a script in it          bl.py do '<python>' [port]   run a line in it
  bl.py down [port]          close that window only"""
import json, os, signal, socket, subprocess, sys, time
B = '/Applications/Blender.app'; T = os.path.dirname(os.path.abspath(__file__)); a = sys.argv[1:] or ['']
port = int(a[-1]) if a[-1].isdigit() else 9877; PID = T + '/../Logs/blender_%d.pid' % port
def send(code, to=900):
    s = socket.create_connection(('127.0.0.1', port), timeout=to); f = s.makefile('rwb'); f.write((json.dumps({'code': code}) + '\n').encode()); f.flush(); r = json.loads(f.readline()); s.close()
    print(r['out'], end=''); return r['ok']
def there():
    try: socket.create_connection(('127.0.0.1', port), timeout=1).close(); return True
    except OSError: return False
if a[0] == 'up':
    if not there():
        subprocess.run(['open', '-na', B, '--args', '--factory-startup', '--window-geometry', '80', '80', '1500', '950', '--python', T + '/blender_live.py', '--', str(port)], check=True)
        for _ in range(90):
            if there(): break
            time.sleep(1)
    r = subprocess.run(['pgrep', '-f', 'blender_live.py -- %d' % port], capture_output=True, text=True).stdout.split(); open(PID, 'w').write(r[0] if r else ''); print('up' if there() else 'did not open')
elif a[0] == 'run': sys.exit(0 if send("__file__=%r\n" % os.path.abspath(a[1]) + open(a[1]).read()) else 1)
elif a[0] == 'do': sys.exit(0 if send(a[1]) else 1)
elif a[0] == 'down': os.kill(int(open(PID).read()), signal.SIGTERM)
else: print(__doc__)
