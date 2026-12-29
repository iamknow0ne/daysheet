#!/usr/bin/env python3
"""Drives this project's own editor (whichever folder this file sits in). Never touches another project.
  ds.py up                 open the editor in a visible window and wait until it answers
  ds.py down               close it
  ds.py build              take in changed files, compile, print errors
  ds.py play [s] | stop    enter play mode and wait s seconds | leave it
  ds.py cs '<C#>' [s]      run C# in the editor or the running game; use return to print
  ds.py shot name ['<C#>' [s]]   run C#, wait s, save Captures/name.jpg from the main camera
  ds.py log [n]            last errors and warnings
  ds.py check [Set Cast]   compile the scripts outside the editor in a few seconds (all parts, or only the named ones). Do this BEFORE build.
  ds.py hold [minutes]     take the one shared editor for yourself (default 5, at most 10) | release. Unused for 90 s: the next in line gets it
Several builders share this one visible editor. Set DS_WHO=<your name>. build, play, stop, cs and shot wait while somebody else holds it.
"""
import fcntl, glob, json, os, re, signal, socket, struct, subprocess, sys, time
P = os.path.realpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
U = '/Applications/Unity/Hub/Editor/6000.5.1f1/Unity.app/Contents/MacOS/Unity'
LOG = P + '/Logs/ds_editor.log'; PID = P + '/Logs/ds_editor.pid'

WHO = os.environ.get('DS_WHO', 'lead'); HOLD = P + '/Temp_hold.json'; OUT = P + '/Logs/check'
def held():
    try: j = json.load(open(HOLD))
    except (OSError, ValueError): return None
    if j['until'] <= time.time() or not j['who']: return None
    if j['who'] != WHO and time.time() - j.get('used', j.get('since', 0)) > 90:            # thinking, not using: the next in line may go
        if 'ds.py' not in subprocess.run(['ps', '-o', 'command=', '-p', str(j.get('pid', 0))], capture_output=True, text=True).stdout: return None
    return j
def touch():
    try:
        j = json.load(open(HOLD))
        if j['who'] == WHO: j['used'] = time.time(); j['pid'] = os.getpid(); json.dump(j, open(HOLD, 'w'))
    except (OSError, ValueError, KeyError): pass
def hold(minutes=5, wait=2400):
    """One builder at a time in the editor, first come first served. Nobody keeps it longer than ten minutes while others wait."""
    e = time.time() + wait; told = 0; born = time.time(); Q = P + '/Temp_queue.json'
    with open(P + '/Logs/hold.lock', 'w') as l:
        while True:
            fcntl.flock(l, fcntl.LOCK_EX); h = held(); now = time.time()
            try: q = {k: v for k, v in json.load(open(Q)).items() if now - v[1] < 20}
            except (OSError, ValueError): q = {}
            others = {k: v for k, v in q.items() if k != WHO}
            if h and h['who'] == WHO:
                since = h.get('since', now); until = max(now + min(minutes, 10) * 60, h['until'])
                if others: until = min(until, max(since + 600, h['until']))
                json.dump({'who': WHO, 'until': until, 'since': since, 'used': now, 'pid': os.getpid()}, open(HOLD, 'w')); fcntl.flock(l, fcntl.LOCK_UN); return True
            first = min(q.get(WHO, [born])[0], born)
            if not h and all(first <= v[0] for v in others.values()):
                q.pop(WHO, None); json.dump(q, open(Q, 'w')); json.dump({'who': WHO, 'until': now + min(minutes, 10) * 60, 'since': now, 'used': now, 'pid': os.getpid()}, open(HOLD, 'w')); fcntl.flock(l, fcntl.LOCK_UN); return True
            q[WHO] = [first, now]; json.dump(q, open(Q, 'w')); fcntl.flock(l, fcntl.LOCK_UN)
            if now - told > 60: print('waiting: %s has the editor for up to %d s, %d ahead of you' % (h['who'] if h else 'nobody', h['until'] - now if h else 0, sum(v[0] < first for v in others.values())), flush=True); told = now
            if now > e: print('gave up waiting'); sys.exit(3)
            time.sleep(3)
def release():
    h = held()
    if h and h['who'] == WHO: json.dump({'who': '', 'until': 0}, open(HOLD, 'w'))
def focus():
    """Brings this editor's window to the front: Unity only takes in changed files while it has the focus."""
    q = editor_pid()
    if q: subprocess.run(['osascript', '-l', 'JavaScript', '-e', 'ObjC.import("AppKit"); $.NSRunningApplication.runningApplicationWithProcessIdentifier(%d).activateWithOptions(3)' % q], capture_output=True)
ORDER = ['Sim', 'Core', 'Set', 'Cast', 'Mind', 'Ui', 'Show', 'Play', 'Editor']
def check(only=()):
    C = U.split('/MacOS/')[0] + '/Resources/Scripting'; csc = sorted(glob.glob(C + '/DotNetSdk/sdk/*/Roslyn/bincore/csc.dll'))[0]; os.makedirs(OUT, exist_ok=True); bad = False
    refs = glob.glob(C + '/Managed/UnityEngine/*.dll') + [d for d in glob.glob(P + '/Library/ScriptAssemblies/*.dll') if '/DS.' not in d and 'Assembly-CSharp' not in d] + glob.glob(P + '/Library/PackageCache/com.unity.nuget.newtonsoft-json*/Runtime/Newtonsoft.Json.dll') + [d for d in glob.glob(C + '/NetStandard/**/*.dll', recursive=True) if 'Extensions' not in d]
    for part in ORDER:
        src = glob.glob(P + ('/Assets/DS/Editor/**/*.cs' if part == 'Editor' else '/Assets/DS/Scripts/%s/**/*.cs' % part), recursive=True); src = [f for f in src if '~/' not in f]
        dll = OUT + '/DS.%s.dll' % part
        if not src: continue
        if only and part not in only and part not in ('Sim', 'Core') and os.path.exists(dll): refs.append(dll); continue
        os.makedirs(OUT + '/' + WHO, exist_ok=True); tmp = OUT + '/%s/DS.%s.dll' % (WHO, part); rsp = OUT + '/%s/%s.rsp' % (WHO, part)      # the file name is the assembly's identity
        open(rsp, 'w').write('\n'.join(['-target:library', '-nologo', '-nostdlib+', '-noconfig', '-langversion:9.0', '-unsafe', '-warn:0', '-define:DS_HDRP;UNITY_EDITOR;UNITY_6000_0_OR_NEWER;UNITY_STANDALONE_OSX;UNITY_STANDALONE;ENABLE_INPUT_SYSTEM;DEBUG', '-out:"%s"' % tmp] + ['-r:"%s"' % r for r in refs] + ['"%s"' % f for f in src]))
        r = subprocess.run([C + '/DotNetSdk/dotnet', csc, '@' + rsp], capture_output=True, text=True).stdout; er = sorted(set(l.replace(P + '/Assets/DS/', '') for l in r.split('\n') if ': error ' in l))
        if er:
            print(part, 'ERRORS\n' + '\n'.join(e[:260] for e in er[:25])); bad = True
            if os.path.exists(dll): refs.append(dll)
        else: os.replace(tmp, dll); refs.append(dll); print(part, 'ok')
    return not bad

def rx(s, n):
    b = b''
    while len(b) < n:
        c = s.recv(n - len(b))
        if not c: raise EOFError
        b += c
    return b
def status():
    for f in glob.glob(os.path.expanduser('~/.unity-mcp/unity-mcp-status-*.json')):
        try: j = json.load(open(f))
        except ValueError: continue
        q = j.get('project_path', '')
        if os.path.realpath(q[:-7] if q.endswith('/Assets') else q) == P: yield f, j
def port():
    for n in range(240):
        for f, j in status():
            if j.get('reason') != 'reloading' and not j.get('reloading'): return j['unity_port']
        if n in (4, 60, 150): focus()                      # after a reload the bridge only wakes when the window has had the focus
        if n > 8 and not editor_pid(): break
        time.sleep(1)
    raise IOError('no bridge: is the editor up?')
def nap():
    """True when the editor has not blinked for a while: asleep behind other windows."""
    for f, j in status():
        try: return time.time() - __import__('datetime').datetime.fromisoformat(j['last_heartbeat'][:19] + '+00:00').timestamp() > 12
        except (KeyError, ValueError): return False
    return False
def call(kind, params, to=60):
    if nap(): focus(); time.sleep(1.5)
    for k in range(5):
        try:
            s = socket.create_connection(('127.0.0.1', port()), timeout=to); s.settimeout(to); h = b''
            while not h.endswith(b'\n'): h += s.recv(1)
            m = json.dumps({'type': kind, 'params': params}).encode(); s.sendall(struct.pack('>Q', len(m)) + m)
            while True:
                n = struct.unpack('>Q', rx(s, 8))[0]
                if n: r = json.loads(rx(s, n)); s.close(); return r
        except (EOFError, ConnectionError):
            if k == 4: raise
            if k in (1, 3): focus()
            time.sleep(2 + 2 * k)
def cs(code, to=60):
    r = call('execute_code', {'action': 'execute', 'code': code, 'safety_checks': False, 'compiler': 'auto'}, to); r = r.get('result', r)
    return (r.get('data') or {}).get('result', r) if r.get('success') else r
def ready(t=1800):
    e = time.time() + t; n = 0
    while time.time() < e:
        n += 1
        if n in (1, 25): focus()
        try:
            if cs('return (EditorApplication.isCompiling||EditorApplication.isUpdating).ToString();', 8) == 'False': return True
        except Exception: pass
        if not alive(): return False
        time.sleep(1)
    return False
def alive():
    try: os.kill(int(open(PID).read()), 0); return True
    except Exception: return False
def size(): return os.path.getsize(LOG) if os.path.exists(LOG) else 0
def tail(n):
    with open(LOG, 'rb') as f: f.seek(n); return f.read().decode('utf8', 'replace')
def errs(n, top=10):
    L = tail(n).split('\n'); c = {}
    for i, l in enumerate(L):
        if re.search(r'Exception|(^|\s)[Ee]rror[: ]', l) and 'ErrorCode' not in l and 'Curl' not in l:
            k = l[:220] + ''.join(' < ' + q.strip()[:110] for q in L[i + 1:i + 5] if '(at ' in q or 'at DS.' in q); c[k] = c.get(k, 0) + 1
    for k, v in list(c.items())[:top]: print(v, 'x', k)
def editor_pid():
    r=subprocess.run(['pgrep','-fl','Contents/MacOS/Unity -projectPath '+P],capture_output=True,text=True).stdout
    for l in r.splitlines():
        q=l.split(' ',1)
        if 'AssetImportWorker' not in l and '-batchmode' not in l.lower() and l.split('-projectPath ',1)[-1].split(' -')[0].strip()==P: return int(q[0])
def up():
    """Opens a normal, visible editor window: the owner wants to watch the build."""
    if alive(): print('already up'); return
    for f, _ in list(status()): os.remove(f)
    os.makedirs(P + '/Logs', exist_ok=True); lock = P + '/Temp/UnityLockfile'
    if os.path.exists(lock): os.remove(lock)
    left = P + '/Temp/__Backupscenes'                                                 # a question nobody is there to answer: restore the scene of a test?
    if os.path.isdir(left): os.makedirs(P + '/tmp/scenes', exist_ok=True); os.rename(left, P + '/tmp/scenes/' + str(int(time.time())))
    subprocess.run(['open','-na',U.split('/Contents/')[0],'--args','-projectPath',P,'-accept-apiupdate','-logFile',LOG],check=True)
    for _ in range(60):
        q=editor_pid()
        if q: open(PID,'w').write(str(q)); break
        time.sleep(1)
    else: print('no editor process'); return
    time.sleep(5); ok = ready()
    if ok and os.path.exists(P + '/Assets/DS/Scenes/Game.unity'): cs('UnityEditor.SceneManagement.EditorSceneManager.OpenScene("Assets/DS/Scenes/Game.unity"); return "ok";')
    print('up' if ok else 'did not start'); errs(0)
def down():
    if alive(): os.kill(int(open(PID).read()), signal.SIGTERM)
    for _ in range(20):
        if not alive(): break
        time.sleep(.5)
    else: os.kill(int(open(PID).read()), signal.SIGKILL)
    print('down')
def playing(): return cs('return EditorApplication.isPlaying.ToString();') == 'True'
def build():
    if playing(): cs('EditorApplication.isPlaying=false; return 1;'); time.sleep(2); ready()
    try: cs('''var m=typeof(EditorApplication).GetMethod("CanReloadAssemblies",System.Reflection.BindingFlags.Static|System.Reflection.BindingFlags.NonPublic|System.Reflection.BindingFlags.Public); int n=0; while(!(bool)m.Invoke(null,null)&&n<30){EditorApplication.UnlockReloadAssemblies();n++;} return "locks undone "+n;''', 20)             # a reload lock left behind by anybody would keep new code out for ever
    except Exception: pass
    focus(); n = size()
    try: call('refresh_unity', {'mode': 'force', 'scope': 'all', 'compile': 'request', 'wait_for_ready': False}, 120)
    except (EOFError, OSError): pass                                               # it hung up because it is already reloading: that is what we asked for
    time.sleep(3); ready()
    x = tail(n); er = sorted(set(re.findall(r'.*error CS.*|.*Shader error.*|Shader Graph at .*error.*', x))); bad = cs('return EditorUtility.scriptCompilationFailed.ToString();') != 'False'
    print('ERRORS\n' + '\n'.join(e[:300] for e in er[:16]) if er or bad else 'compiled ok'); return not (er or bad)
def play(w):
    if playing(): cs('EditorApplication.isPlaying=false; return 1;'); time.sleep(2); ready()
    n = size(); cs('EditorApplication.isPlaying=true; return 1;'); time.sleep(3); ready(180); time.sleep(w); errs(n)
def shot(name, code, w):
    n = size()
    if code: r = cs(code); r not in (None, 1, '1') and print('->', r)
    time.sleep(w); f = P + '/Captures/%s.jpg' % name
    if os.path.exists(f): os.remove(f)
    print(cs('DS.Eye.file="Captures/%s.jpg"; return "fps "+(1f/Time.smoothDeltaTime).ToString("0");' % name))
    for _ in range(40):
        if os.path.exists(f) and os.path.getsize(f): break
        time.sleep(.25)
    else: print('no picture')
    print(f); errs(n)
if __name__ == '__main__':
    a = sys.argv[1:] or ['help']; k = a[0]
    if k in ('build', 'play', 'stop', 'cs', 'shot'):
        hold(3); import atexit; atexit.register(touch)
    if k == 'hold': hold(float(a[1]) if len(a) > 1 else 5); print('yours'); sys.exit()
    if k == 'release': release(); sys.exit()
    if k == 'check': sys.exit(0 if check(a[1:]) else 1)
    if k == 'up': up()
    elif k == 'down': down()
    elif k == 'build': sys.exit(0 if build() else 1)
    elif k == 'play': play(float(a[1]) if len(a) > 1 else 4)
    elif k == 'stop': cs('EditorApplication.isPlaying=false; return 1;')
    elif k == 'cs': n = size(); print(cs(a[1], float(a[2]) if len(a) > 2 else 60)); time.sleep(.3); errs(n)
    elif k == 'shot': shot(a[1], a[2] if len(a) > 2 else '', float(a[3]) if len(a) > 3 else 1.5)
    elif k == 'log': errs(0, int(a[1]) if len(a) > 1 else 20)
    else: print(__doc__)
