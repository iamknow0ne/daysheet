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
def cs(x, to=300, quiet=False):
    """runs an expression in the editor, at once. The answer also goes to a file, in case the bridge loses patience before the editor is done. Holding again each time keeps our turn."""
    t = time.time(); a = ''
    for turn in range(3):
        if os.path.exists(F): os.remove(F)
        ds('hold', '8'); a = ds('cs', 'System.IO.File.WriteAllText("Tools/Sites/tmp/began.txt", ""); string r; try { r = "" + (%s); } catch (System.Exception e) { r = "FAILED " + e; } System.IO.File.WriteAllText("Tools/Sites/tmp/job.txt", r); return "done";' % x, str(to)); s0 = time.time()
        if 'error' in a.lower() and 'timed out' not in a and not os.path.exists(F): quiet or print('the editor says', a[-260:], flush=True); quiet or sys.exit(2); return
        while not os.path.exists(F) and time.time() - s0 < (170 if 'timed out' in a else 8 if 'done' in a or not a else 60): time.sleep(.4)
        if os.path.exists(F): break
    time.sleep(.2); quiet or print('%4d s' % (time.time() - t), open(F).read()[:1800] if os.path.exists(F) else 'no answer ' + a[-300:], flush=True)
os.makedirs(P + '/Tools/Sites/tmp', exist_ok=True)
def job(a):
    if a[0] == 'refresh': print('refresh:', ds('build')[-600:], flush=True); a = a[1:]
    if a and a[0] == 'build':
        for i in a[1:]: cs('DS.Ed.GroundsBuild.All("%s")' % i); (i.endswith('_hotel') or i == 'home') and cs('DS.Ed.RoomsBuild.One("%s")' % i)
    elif a and a[0] == 'look':
        # one call an hour of the day, and a pause before it: the light of the sky needs a few frames to follow
        id = a[1]; v = views(id); ks = a[2] if len(a) > 2 and a[2] != '-' else ''.join(v); mins = [int(m) for m in (a[3] if len(a) > 3 else '630').split(',')]; rain = a[4] if len(a) > 4 else '0'; n = lambda q: ' '.join('%g' % x for x in q); big = len(ks) == 1; ac = 1 if big else 2 if len(ks) <= 4 else 3
        tick = lambda n: [(cs('DS.Ed.GroundsEye.Tick()', quiet=True), time.sleep(.7)) for _ in range(n)]
        tick(3); cs('DS.Ed.GroundsEye.Open("%s")' % id); tick(2)
        try:
            for m in mins:
                L = ['%s|%d|%s|%s|%s|%g' % (k, m, rain, n(v[k][0]), n(v[k][1]), v[k][2]) for k in ks]; cs('DS.Ed.GroundsEye.Hour(%d, %s)' % (m, rain)); time.sleep(.6); [(cs('DS.Ed.GroundsEye.Warm()', quiet=True), time.sleep(.5)) for _ in range(4)]
                cs('DS.Ed.GroundsEye.Sheet("g_%s%s", %d, %d, %d, %s)' % (id, '' if len(mins) == 1 else '_%d' % m, ac, 1440 if big else 900 if ac == 2 else 720, 810 if big else 506 if ac == 2 else 405, ', '.join('"%s"' % q for q in L)))
        finally: cs('DS.Ed.GroundsEye.Shut()'); tick(2)
    elif a and a[0] == 'join':
        for i in a[1:]: cs('DS.Ed.Sites.Join("%s")' % i); cs('DS.Ed.GroundsEye.Lost("%s")' % i)
    elif a and a[0] == 'mirror':
        # mirror munich leipzig 690: what the mirror probe of each place sees at that minute
        for i in a[1:-1]: [(cs('DS.Ed.GroundsEye.Tick()', quiet=True), time.sleep(.5)) for _ in range(2)]; cs('DS.Ed.GroundsEye.Open("%s")' % i); cs('DS.Ed.GroundsEye.Hour(%s, 0)' % a[-1]); time.sleep(.6); [(cs('DS.Ed.GroundsEye.Warm()', quiet=True), time.sleep(.5)) for _ in range(5)]; cs('DS.Ed.GroundsEye.Mirrors()'); cs('DS.Ed.GroundsEye.Shut()')
    elif a and a[0] == 'do':
        for x in a[1:]: cs(x)
# several jobs in one turn, with a + between them; the editor goes to the others after four minutes at the latest
jobs = ' '.join(sys.argv[1:]).split(' + ') if sys.argv[1] != 'do' else None; print(ds('hold', '8')[-160:], flush=True); t0 = time.time()
try:
    for q in jobs or [None]:
        if time.time() - t0 > 215: ds('release'); print('a pause for the others', flush=True); time.sleep(3); print(ds('hold', '8')[-160:], flush=True); t0 = time.time()
        job(q.split() if q else sys.argv[1:])
finally: ds('release'); print('released', flush=True)
