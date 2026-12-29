#!/usr/bin/env python3
"""grounds_whole.py   are all files of Grounds whole? Mesh files as long as their own list says, json that can be read, prefabs and materials that end where they should."""
import glob, json, os, struct
P = os.path.realpath(os.path.dirname(os.path.abspath(__file__)) + '/../..'); A = P + '/Assets/DS/Art/Sites/Grounds/'; bad = []; n = 0
for f in glob.glob(A + 'Mesh/**/*.gnd', recursive=True):
    b = open(f, 'rb').read(); n += 1
    try:
        assert b[:4] == b'GND1'; h = struct.unpack('<i', b[4:8])[0]; end = 8 + h
        for m in json.loads(b[8:8 + h])['meshes']: q = m['verts'] * (12 + 4 + 8 + 4) + m['idx'] * (4 if m['big'] else 2); end = max(end, 8 + h + m['at'] + q + (-q % 4)); assert sum(s['count'] for s in m['subs']) == m['idx']
        assert end == len(b), (end, len(b))
    except Exception as e: bad.append((os.path.relpath(f, A), repr(e)[:90]))
for f in glob.glob(A + 'Mesh/*.json') + glob.glob(P + '/Tools/Sites/grounds_*.json') + glob.glob(P + '/Tools/Sites/specs/*.json'):
    n += 1
    try: json.load(open(f))
    except Exception as e: bad.append((f, repr(e)[:90]))
for f in glob.glob(A + '*.prefab') + glob.glob(A + 'Mat/*.mat'):
    n += 1; b = open(f, 'rb').read(); (b[:5] == b'%YAML' and b[-1:] == b'\n' and b'<<<<<<<' not in b) or bad.append((os.path.relpath(f, A), 'cut off'))
    os.path.exists(f + '.meta') or bad.append((os.path.relpath(f, A), 'no meta'))
for f in glob.glob(A + '**/*.tmp', recursive=True): bad.append((f, 'left over'))
print(n, 'files, not whole:', bad or 'none')
