"""Real people walking: takes single files out of the 100STYLE dataset (Ian Mason, CC BY 4.0, https://zenodo.org/records/8127870) without loading the 1.5 GB archive.
mocap_fetch.py list [word] | get <Style>[:FW,BW,...] ..."""
import sys, os, io, zipfile, subprocess, shutil
U = 'https://zenodo.org/api/records/8127870/files/100STYLE.zip/content'; D = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'dl', 'Cast', 'style')); os.makedirs(D, exist_ok=True); SIZE = 1468515354

class Far(io.RawIOBase):
    def __init__(s): s.p = 0; s.c = {}
    def seekable(s): return True
    def readable(s): return True
    def tell(s): return s.p
    def seek(s, o, w=0): s.p = o if w == 0 else s.p + o if w == 1 else SIZE + o; return s.p
    def read(s, n=-1):
        n = min(SIZE - s.p if n < 0 else n, SIZE - s.p); K = 4 << 20; out = b''
        while n > 0:
            k = s.p // K
            if k not in s.c:
                if len(s.c) > 6: s.c.pop(next(iter(s.c)))
                want = min((k + 1) * K, SIZE) - k * K
                for _ in range(5):
                    d = subprocess.run(['curl', '-sL', '--retry', '4', '-r', f'{k*K}-{k*K+want-1}', U], capture_output=True).stdout
                    if len(d) == want: break
                else: raise IOError('nothing came')
                s.c[k] = d
            d = s.c[k][s.p - k * K:][:n]; out += d; s.p += len(d); n -= len(d)
        return out

z = zipfile.ZipFile(Far()); L = [i for i in z.infolist() if not i.is_dir() and '__MACOSX' not in i.filename]
if sys.argv[1] == 'list':
    for i in L:
        if len(sys.argv) < 3 or sys.argv[2].lower() in i.filename.lower(): print(i.filename, i.compress_size // 1024, 'KB')
else:
    want = {}
    for a in sys.argv[2:]: s, _, k = a.partition(':'); want[s] = k.split(',') if k else None
    for i in L:
        n = os.path.basename(i.filename)
        if n.endswith('.csv'): open(f'{D}/{n}', 'wb').write(z.read(i)); continue
        if not n.endswith('.bvh') or '_' not in n: continue
        s, k = n[:-4].rsplit('_', 1)
        if s in want and (want[s] is None or k in want[s]) and not os.path.exists(f'{D}/{n}'):
            open(f'{D}/{n}.part', 'wb').write(z.read(i)); os.rename(f'{D}/{n}.part', f'{D}/{n}'); print(n, i.file_size // 1024, 'KB', flush=True)
    print('END')
