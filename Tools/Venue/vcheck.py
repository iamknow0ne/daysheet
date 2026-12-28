"""Compiles our C# from Tools/Venue/cs together with the rest, before it goes into Assets. vcheck.py put: also copies it in when it is clean."""
import glob, os, shutil, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H + '/..'); sys.dont_write_bytecode = True; os.environ['DS_WHO'] = 'VenueT'
import ds
P = ds.P; mine = sorted(glob.glob(H + '/cs/*.cs')); ED = {'VenueMeshImporter', 'VenueMats', 'VenueBuild', 'VenueEye', 'VenueNav', 'VenueProbes'}
ed = [f for f in mine if os.path.basename(f)[:-3] in ED]; rt = [f for f in mine if f not in ed]; real = glob.glob
def g(p, **k):
    r = real(p, **k)
    if '/Scripts/Set/' in p: r = [f for f in r if '/Set/Venue/' not in f] + rt
    if '/DS/Editor/**' in p: r = [f for f in r if '/Editor/Venue/' not in f] + ed
    return r
ds.glob.glob = g; ds.OUT = P + '/Logs/check_venue'; 
import io, contextlib
o = io.StringIO()
with contextlib.redirect_stdout(o): all_ok = ds.check([])
t = o.getvalue(); print(t); ok = 'ERRORS' not in t.split('Editor')[0].split('Set')[-1] and not any('enue' in l or 'House.cs' in l for l in t.splitlines() if 'error' in l); print('ours clean' if ok else 'NOT CLEAN', '| all clean' if all_ok else '| others have errors')
if ok and 'put' in sys.argv:
    for f, d in [(f, '/Assets/DS/Scripts/Set/Venue/') for f in rt] + [(f, '/Assets/DS/Editor/Venue/') for f in ed]:
        os.makedirs(P + d, exist_ok=True); t = P + d + os.path.basename(f)
        if not os.path.exists(t) or open(t).read() != open(f).read(): shutil.copyfile(f, t); print('put', os.path.basename(f))
sys.exit(0 if ok else 1)
