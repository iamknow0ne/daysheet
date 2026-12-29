"""Hair made by the MakeHuman community (hair01: CC0, hair02 and hair03: CC BY, credited in docs/CREDITS.md). Reads the index of each package over the net and takes only the files asked for.
hair_fetch.py list | thumbs | get <asset folder> ..."""
import sys, os, io, zipfile, subprocess, collections
B = 'https://files.makehumancommunity.org/asset_packs/'; P = {'hair01': 'hair01/hair01_cc0.zip', 'hair02': 'hair02/hair02_ccby.zip', 'hair03': 'hair03/hair03_ccby.zip'}
D = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'dl', 'Cast', 'hair')); os.makedirs(D, exist_ok=True)

class Far(io.RawIOBase):
    """A file on the net, read piece by piece."""
    def __init__(s, u): s.u = u; s.p = 0; h = subprocess.run(['curl', '-sIL', u], capture_output=True, text=True).stdout.lower(); s.n = int([l for l in h.splitlines() if l.startswith('content-length')][-1].split(':')[1]); s.c = {}
    def seekable(s): return True
    def readable(s): return True
    def tell(s): return s.p
    def seek(s, o, w=0): s.p = o if w == 0 else s.p + o if w == 1 else s.n + o; return s.p
    def read(s, n=-1):
        if n < 0: n = s.n - s.p
        n = min(n, s.n - s.p); K = 1 << 20; out = b''
        while n > 0:
            k = s.p // K
            if k not in s.c:
                if len(s.c) > 24: s.c.pop(next(iter(s.c)))
                s.c[k] = subprocess.run(['curl', '-sL', '--retry', '3', '-r', f'{k*K}-{min((k+1)*K, s.n)-1}', s.u], capture_output=True).stdout
            d = s.c[k][s.p - k * K:][:n]
            if not d: raise IOError('nothing came')
            out += d; s.p += len(d); n -= len(d)
        return out

what = sys.argv[1]
for k, u in P.items():
    z = zipfile.ZipFile(Far(B + u)); by = collections.defaultdict(list)
    for i in z.infolist():
        q = i.filename.split('/')
        if not i.is_dir() and 'hair' in q: by[q[q.index('hair') + 1]].append(i)
    for a, l in sorted(by.items()):
        if what == 'list': print(k, a, sum(i.compress_size for i in l) // 1024, 'KB', ' '.join(i.filename.split('/')[-1] for i in l))
        for i in l:
            n = i.filename.split('/')[-1]
            if what == 'thumbs' and n.endswith('.thumb'): os.makedirs(D + '/thumbs', exist_ok=True); open(f'{D}/thumbs/{k}_{a}.png', 'wb').write(z.read(i))
            if what == 'get' and a in sys.argv[2:] and '..' not in n and not any(q in n.lower() for q in ('norm', 'nrm', 'spec', 'bump', 'thumb', 'chrome')): os.makedirs(f'{D}/{a}', exist_ok=True); open(f'{D}/{a}/{n}', 'wb').write(z.read(i)); print(a, n, i.file_size)
    if what == 'list': print(*[i.filename for i in z.infolist() if 'hair/' not in i.filename][:6])
