#!/usr/bin/env python3
"""Carries finished places and things from the main project into the web project.
  python3 Web/Tools/port.py                      everything that is there
  python3 Web/Tools/port.py paris bus lille ...  only these (a town: the name of its prefab in Resources/Sites)
Step 1 (here): copies what a prefab needs into Web/Assets/Source, without taking disk space twice (APFS clones). Only reads the main project.
Step 2 (Unity, in the background): merges, thins out, bakes the light, writes Web/Assets/Made. See Web/Assets/Editor/Port.cs.
Options: --copy only step 1 | --fast light with few rays."""
import json, os, re, subprocess, sys, time
W = os.path.realpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')); P = os.path.dirname(W); M = P + '/Assets/'; S = W + '/Assets/Source/'
U = '/Applications/Unity/Hub/Editor/6000.5.1f1/Unity.app/Contents/MacOS/Unity'; LOG = W + '/Logs/'
# the main project's shaders and ours: guid there -> file here
GIVE = {'6e4ae4064600d784cac1e41a9e6f2e59': 'Lit', 'c4edd00ff2db5b24391a4fcb1762e459': 'Glass'}
for a, b in dict(DSIn='In', DSInCut='InCut', DSOut='Out', DSOutCut='OutCut', DSRoad='Road', DSPaint='Paint', DSPane='Pane').items(): GIVE[re.search(r'guid: (\w+)', open(M + 'DS/Art/Set/BusShader/' + a + '.shadergraph.meta').read())[1]] = b
GIVE[re.search(r'guid: (\w+)', open(M + 'DS/Art/Sites/Grounds/Shader/GWater.shadergraph.meta').read())[1]] = 'Water'
GIVE[re.search(r'guid: (\w+)', open(M + 'DS/Art/Sites/Grounds/Shader/GPane.shadergraph.meta').read())[1]] = 'GPane'
SKIP = ('.cs', '.shadergraph', '.hlsl', '.shader', '.asmdef')
def guids():
    g = {}
    for r, d, f in os.walk(M):
        for n in f:
            if n.endswith('.meta'):
                m = re.search(rb'guid: (\w+)', open(os.path.join(r, n), 'rb').read(400))
                if m: g[m[1].decode()] = os.path.join(r, n[:-5])
    return g
def ours(name):
    """The guid of one of our shaders; a shader without a .meta gets one, always the same."""
    f = W + '/Assets/Shaders/' + name + '.shader.meta'
    if not os.path.exists(f):
        import hashlib; open(f, 'w').write('fileFormatVersion: 2\nguid: %s\nShaderImporter:\n  externalObjects: {}\n  defaultTextures: []\n  nonModifiableTextures: []\n  userData: \n  assetBundleName: \n  assetBundleVariant: \n' % hashlib.md5(('daysheet web ' + name).encode()).hexdigest())
    return re.search(r'guid: (\w+)', open(f).read())[1]
def here(p):
    """Where a file goes. Only the interface and the written lines stay in a folder called Resources: that is what the first download holds."""
    r = os.path.relpath(p, M + 'DS'); return S + (r if r.startswith(('Resources/Ui', 'Resources/Mind', 'Art/Ui')) else r.replace('Resources/', 'Files/', 1))
def newer(a, b): return not os.path.exists(b) or os.path.getmtime(a) > os.path.getmtime(b) + .001
def clone(a, b):
    os.makedirs(os.path.dirname(b), exist_ok=True); subprocess.run(['cp', '-c', '-p', a, b], check=True)
def copy(roots, g):
    """roots and everything they point at"""
    todo = list(roots); done = set(); n = 0
    while todo:
        p = todo.pop()
        if p in done or not os.path.exists(p): continue
        done.add(p); ext = os.path.splitext(p)[1]
        if ext in SKIP and '/Art/Ui/TMP/' not in p: continue
        q = here(p); text = None
        if ext in ('.prefab', '.mat', '.asset', '.unity'):
            with open(p, 'rb') as f: head = f.read(5)
            if head == b'%YAML': text = open(p, encoding='utf8').read()
        if newer(p, q) or newer(p + '.meta', q + '.meta'):
            n += 1; clone(p + '.meta', q + '.meta')
            if ext == '.mat' and text:
                s = re.search(r'm_Shader: \{fileID: -?\d+, guid: (\w+), type: 3\}', text)
                if s and s[1] not in GIVE and '/TMP/' not in p: print('!! NO SHADER HERE FOR', os.path.basename(p), '(it will be pink):', os.path.basename(g.get(s[1], s[1])))
                t = re.sub(r'm_Shader: \{fileID: -?\d+, guid: (\w+), type: 3\}', lambda m: 'm_Shader: {fileID: 4800000, guid: %s, type: 3}' % ours(GIVE[m[1]]) if m[1] in GIVE else m[0], text); t = re.sub(r'  m_ValidKeywords:\n(  - .*\n)+', '  m_ValidKeywords: []\n', t); t = re.sub(r'  disabledShaderPasses:\n(  - .*\n)+', '  disabledShaderPasses: []\n', t); os.makedirs(os.path.dirname(q), exist_ok=True)
                if os.path.exists(q): os.remove(q)
                open(q, 'w', encoding='utf8').write(t); st = os.stat(p); os.utime(q, (st.st_atime, st.st_mtime))
            else: clone(p, q)
        if text:
            for k in set(re.findall(r'guid: (\w{32})', text)):
                if k in g: todo.append(g[k])
    return n, len(done)
def importers():
    os.makedirs(W + '/Assets/Editor/Taken', exist_ok=True)
    for f in ('Venue/VenueMeshImporter.cs', 'Sites/GroundsImporter.cs'):      # they read the builders' own mesh files
        a = M + 'DS/Editor/' + f; b = W + '/Assets/Editor/Taken/' + os.path.basename(f)
        if newer(a, b): clone(a, b); clone(a + '.meta', b + '.meta')
def unity(method, *args, log='port'):
    os.makedirs(LOG, exist_ok=True); f = LOG + log + '.log'; t = time.time()
    if subprocess.run(['pgrep', '-f', 'Unity.* -projectPath ' + W + '( |$)'], capture_output=True).stdout: print('The web project is already open in another Unity.'); sys.exit(2)
    r = subprocess.run(['nice', '-n', '10', U, '-batchmode', '-projectPath', W, '-buildTarget', 'WebGL', '-accept-apiupdate', '-logFile', f, '-executeMethod', method, *args, '-quit']).returncode; said = [l.strip() for l in open(f, errors='replace') if l.startswith('WEB ') or 'error CS' in l or 'Shader error' in l]
    print('\n'.join(dict.fromkeys(said))[-6000:]); print('unity', r, '%.0f s' % (time.time() - t)); return r
if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if not x.startswith('--')]; o = [x for x in sys.argv[1:] if x.startswith('--')]; R = M + 'DS/Resources/'; subprocess.run([sys.executable, W + '/Tools/shaders.py'], check=True); [ours(n) for n in set(GIVE.values())]; importers(); g = guids()
    towns = sorted(f[:-7] for f in os.listdir(R + 'Sites') if f.endswith('.prefab')); want = a or ['ui', 'cast', 'show', 'bus', 'paris', *towns]
    def under(*ds): return [os.path.join(r, f) for d in ds for r, _, q in os.walk(R + d if not d.startswith('/') else M + 'DS' + d) for f in q if not f.endswith(('.meta', '.DS_Store'))]
    for w in want:
        roots = [R + 'Set/Bus.prefab'] if w == 'bus' else [R + 'Set/Street.prefab', R + 'Set/Venue.prefab', R + 'Play/Nav.asset'] if w == 'paris' else [R + 'Sites/%s.prefab' % w, R + 'Sites/%s_nav.asset' % w]
        if w == 'ui': roots = under('Ui', 'Mind', '/Art/Ui/TMP')
        if w == 'cast':
            roots = [R + 'Cast/' + f for f in ('small.asset', 'heads.asset', 'bodies.asset', 'wear.asset', 'crowd.asset')] + under('Show/Crowd'); to = W + '/Assets/Made/Files/Cast'; subprocess.run([W + '/Tools/.venv/bin/python', W + '/Tools/lean.py', R + 'Cast', to], check=True); clone(R + 'Cast/motion.bytes', to + '/motion.bytes'); clone(R + 'Cast/walks.bytes', to + '/walks.bytes')
        if w == 'show': roots = [f for f in under('Show/Gear', 'Show/Mat', 'Show/Music', 'Show/Fx', 'Show/Shots', 'Show/Bed') if '/Music/' not in f or f.endswith(('mix.ogg', 'map.json'))]      # the songs as one mix
        if not os.path.exists(roots[0]): print('no such place:', w, '- there are ui cast show bus paris', *towns); sys.exit(1)
        print(w, '%d files taken over, %d in all' % copy(roots, g))
    if '--copy' not in o: sys.exit(unity('DS.WebEd.Port.Run', '-ds.places', ','.join(want), *(['-ds.fast'] if '--fast' in o else [])))
