#!/usr/bin/env python3
"""grounds_home_look.py a|b|c|name ...   stills of home as the game lights it (RoomsEye: circuits, panes and bounce by hour), the bus put away as the game does: Captures/rooms/u_home_<i>.jpg -> Captures/h_<name>.jpg"""
import json, os, shutil, subprocess, sys, time
P = os.path.realpath(os.path.dirname(os.path.abspath(__file__)) + '/../..'); os.chdir(P); E = dict(os.environ, DS_WHO='Grounds')
V = dict(a=dict(hall=(690, 'work', (3.78, 5.2, 4.36), (1.4, 4.35, 4.62), 92), kit=(570, 'off', (1.2, 5.15, 3.4), (2.9, 4.5, 1.0), 96), fridge=(570, 'off', (2.75, 5.05, 1.6), (.9, 4.75, 2.15), 84), sofa=(960, 'off', (.35, 5.15, 3.75), (-3.0, 4.35, 1.4), 96), sit=(960, 'off', (-1.45, 4.72, 4.35), (-1.5, 4.75, .2), 96), books=(960, 'off', (-3.2, 5.15, 2.6), (.7, 4.7, 2.9), 96)),
         b=dict(bed=(180, 'off', (-6.1, 4.42, 3.2), (-5.3, 5.75, .9), 100), bed2=(1290, 'work', (-4.3, 5.2, .9), (-6.4, 4.3, 3.4), 92), bath=(1290, 'work', (2.2, 5.2, 5.55), (3.1, 4.6, 7.2), 96), shop=(1080, 'work', (12.6, 1.65, 1.3), (18.0, 1.1, 9), 92), butter=(1080, 'work', (15, 1.6, 8.6), (15, 1.15, 10.2), 76), veg=(1080, 'work', (13.4, 1.65, 3.2), (10.6, 1.0, 6.4), 88)),
         c=dict(str1=(620, 'off', (-9, 1.65, -9.4), (4.5, 3.0, 0), 88), str2=(1260, 'work', (-5.5, 1.65, -9.8), (.5, 4.0, 0), 88), str3=(620, 'work', (22, 1.65, -1.2), (-10, 2.4, -7), 84), door=(620, 'off', (5.2, 1.65, -1.75), (5.2, 1.6, 3), 88), entry=(1100, 'work', (5.4, 1.65, 1.0), (5.3, 1.9, 8), 90), cafe=(780, 'work', (2.9, 1.65, 6.6), (-5, 1.2, 2.4), 92)),
         d=dict(back=(1100, 'work', (5.0, 1.65, 10.9), (5.6, 1.9, 3), 92), sofa2=(1260, 'work', (.35, 5.15, 3.75), (-3.0, 4.35, 1.4), 96), kit2=(1230, 'work', (2.6, 5.15, 3.5), (1.9, 4.4, .6), 92), till=(1080, 'work', (18.6, 1.65, 3.9), (15.4, 1.0, 1.0), 88), school=(700, 'off', (17, 1.65, -1.0), (24, 2.2, -11), 92), bar=(1130, 'work', (-6.4, 1.65, 3.0), (-1.5, 1.2, 8), 92)))
V['e'] = dict(gc1=(630, 'work', (3.35, 4.7, 4.15), (3.66, 4.1, 5.0), 60), gc2=(1350, 'work', (3.5, 4.5, 4.25), (3.66, 4.1, 5.0), 40), cafe1=(630, 'work', (-3.3, 1.62, 7.31), (-3.3, 1.2, 1), 92), cafe2=(1080, 'work', (-7.2, 1.2, 1.35), (0, 1.1, 2.4), 92), cafe3=(630, 'work', (-1.4, 1.65, .8), (-3.5, 1.2, 8), 92), cafe4=(1080, 'work', (-1.4, 1.65, .8), (-3.5, 1.2, 8), 92))
M = dict(hall=((2.5, 5.11, 3.96), (2.5, 5.0, 5.2), 74, 440, 640), fire=((-3.70, 5.24, 1.55), (.6, 4.9, 1.9), 72, 880, 1120), entry=((6.82, 1.63, 2.4), (4.1, 1.45, 2.4), 70, 840, 1260), bath=((3.82, 5.04, 5.78), (1.6, 4.8, 6.0), 68, 440, 600), ward=((-7.12, 4.67, 2.25), (-4.0, 4.5, 2.35), 48, 480, 1536)); MIR = sys.argv[1:] == ['mirrors']
q = {}
for k in sys.argv[1:]: q.update(V[k] if k in V else {n: v for g in V.values() for n, v in g.items() if n == k} if not MIR else V['a'])
json.dump(dict(looks=[dict(minute=m, state=s, at=a, to=t, fov=f) for m, s, a, t, f in q.values()]), open('Captures/rooms/home_looks.json', 'w'))
def ds(*a): return subprocess.run(['python3', 'Tools/ds.py', *a], env=E, capture_output=True, text=True).stdout.strip()
def cs(x, t=150): r = ds('cs', x, str(t)); print(r[-240:], flush=True); return r
bus = lambda on: cs('int n = 0; foreach (var g in UnityEngine.SceneManagement.SceneManager.GetActiveScene().GetRootGameObjects()) if (g.name == "Bus") { g.SetActive(%s); n++; } return "bus " + n;' % on, 30)
print(ds('hold', '7')[-100:])
try:
    cs('return DS.Ed.RoomsEye.Hide();'[:200]); bus('false'); time.sleep(1); cs('return DS.Ed.RoomsEye.Open("home");'); time.sleep(1.5); cs('return "" + DS.Ed.GroundsEye.Tick();', 30); time.sleep(1); t0 = time.time()
    if MIR:
        cs('return DS.Ed.RoomsEye.Run("home", 0, 0);', 60); os.makedirs('Tools/Sites/mirrors', exist_ok=True); v3 = lambda t: 'new UnityEngine.Vector3(%sf, %sf, %sf)' % t
        for n, (a, t, f, w, h) in M.items(): cs('return DS.Ed.RoomsEye.Shot(UnityEngine.GameObject.Find("/rooms_open"), "mirror_%s", "work", %s, %s, %s, %d, %d);' % (n, v3(a), v3(t), f, w, h), 60); shutil.copy('Captures/rooms/mirror_%s.jpg' % n, 'Tools/Sites/mirrors/%s.jpg' % n)
        q = {}
    for i, n in enumerate(q):
        if os.path.exists('Captures/rooms/u_home_%d.jpg' % i): os.remove('Captures/rooms/u_home_%d.jpg' % i)
        cs('return DS.Ed.RoomsEye.Run("home", %d, %d);' % (i, i), 60); f = 'Captures/rooms/u_home_%d.jpg' % i; os.path.exists(f) and shutil.copy(f, 'Captures/h_%s.jpg' % n)
finally: bus('true'); cs('return DS.Ed.RoomsEye.Shut();', 60); ds('release'); print('FIN', *('h_' + n for n in q))
