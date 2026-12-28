#!/usr/bin/env python3
"""grounds_unity.py build lille ghent    takes the shared editor, makes the prefabs of these sites, gives it back
   grounds_unity.py look lille [views] [minutes] [rain]   a contact sheet to Captures/g_<id>.jpg. views: letters of VIEWS below (default all), minutes: 630,1140,30
   grounds_unity.py do 'C# expression' ...       'refresh' takes in changed scripts first"""
import json, os, subprocess, sys, time
P = os.path.realpath(os.path.dirname(os.path.abspath(__file__)) + '/../..'); E = dict(os.environ, DS_WHO='Grounds'); F = P + '/Tools/Sites/tmp/job.txt'
def ds(*a): return subprocess.run(['python3', P + '/Tools/ds.py', *a], env=E, capture_output=True, text=True, cwd=P).stdout.strip()
VIEWS = dict(a=((-21, 1.65, -1.0), (0, 1.9, -3.2), 68), b=((-19, 1.65, -1.1), (-46, 2.4, -4.6), 68), c=((1, 1.65, -8.3), (4, 1.9, 6), 72), d=((3.5, 1.65, 6.5), (0, 2.3, -9), 72), e=((15.5, 1.65, -1.0), (-6, 1.8, -3.6), 68), f=((-8, 1.65, -8.4), (20, 2.6, -3), 68), g=((-5, 1.65, 26), (-4.4, 2.0, 0), 68), h=((-34, 30, -34), (6, 0, 8), 60))
def views(id):
    v = dict(VIEWS); f = P + '/Tools/Sites/grounds_views.json'; v.update({k: q for k, q in json.load(open(f)).get(id, {}).items()} if os.path.exists(f) else {}); return v
def cs(x, to=600):
    if os.path.exists(F): os.remove(F)
    t = time.time(); a = ds('cs', 'EditorApplication.delayCall += () => { string r; try { r = "" + (%s); } catch (System.Exception e) { r = "FAILED " + e; } System.IO.File.WriteAllText("Tools/Sites/tmp/job.txt", r); }; return "started";' % x)
    while not os.path.exists(F) and time.time() - t < to: time.sleep(.5)
    time.sleep(.2); print('%4d s' % (time.time() - t), open(F).read()[:1800] if os.path.exists(F) else 'no answer ' + a[-300:], flush=True)
os.makedirs(P + '/Tools/Sites/tmp', exist_ok=True); a = sys.argv[1:]; print(ds('hold', '8')[-160:], flush=True)
try:
    if a[0] == 'refresh': print('refresh:', ds('build')[-600:], flush=True); a = a[1:]
    if a and a[0] == 'build':
        for i in a[1:]: cs('DS.Ed.GroundsBuild.All("%s")' % i)
    elif a and a[0] == 'look':
        # one call an hour of the day, and a pause before it: the light of the sky needs a few frames to follow
        id = a[1]; v = views(id); ks = a[2] if len(a) > 2 and a[2] != '-' else ''.join(v); mins = [int(m) for m in (a[3] if len(a) > 3 else '630').split(',')]; rain = a[4] if len(a) > 4 else '0'; n = lambda q: ' '.join('%g' % x for x in q); big = len(ks) == 1; ac = 1 if big else 2 if len(ks) <= 4 else 3
        cs('DS.Ed.GroundsEye.Open("%s")' % id); time.sleep(.6)
        try:
            for m in mins:
                L = ['%s|%d|%s|%s|%s|%g' % (k, m, rain, n(v[k][0]), n(v[k][1]), v[k][2]) for k in ks]; cs('DS.Ed.GroundsEye.Hour(%d, %s)' % (m, rain)); time.sleep(1.5 if len(mins) > 1 or m < 400 or m > 1100 else .3)
                cs('DS.Ed.GroundsEye.Sheet("g_%s%s", %d, %d, %d, %s)' % (id, '' if len(mins) == 1 else '_%d' % m, ac, 1440 if big else 900 if ac == 2 else 720, 810 if big else 506 if ac == 2 else 405, ', '.join('"%s"' % q for q in L)))
        finally: cs('DS.Ed.GroundsEye.Shut()')
    elif a and a[0] == 'join':
        for i in a[1:]: cs('DS.Ed.Sites.Join("%s")' % i)
    elif a and a[0] == 'do':
        for x in a[1:]: cs(x)
finally: ds('release'); print('released', flush=True)
