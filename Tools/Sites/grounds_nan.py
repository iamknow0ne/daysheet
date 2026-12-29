#!/usr/bin/env python3
"""grounds_nan.py [files]   looks for what makes a shader divide by nothing: normals of length zero, normals that cancel out inside a triangle, points and uvs that are no numbers.
One such pixel in the picture of a mirror probe whitens every rough surface of a whole town."""
import glob, json, os, struct, sys
import numpy as np
P = os.path.realpath(os.path.dirname(os.path.abspath(__file__)) + '/../..') + '/Assets/DS/Art/Sites/Grounds/Mesh/'; tot = {}
for f in sys.argv[1:] or sorted(glob.glob(P + '**/*.gnd', recursive=True)):
    b = open(f, 'rb').read(); h = struct.unpack('<i', b[4:8])[0]
    for m in json.loads(b[8:8 + h])['meshes']:
        at = 8 + h + m['at']; n = m['verts']; V = np.frombuffer(b, '<f4', n * 3, at).reshape(-1, 3); N = np.frombuffer(b, 'i1', n * 4, at + n * 12).reshape(-1, 4)[:, :3].astype(float) / 127; U = np.frombuffer(b, '<f4', n * 2, at + n * 16).reshape(-1, 2); T = np.frombuffer(b, '<u4' if m['big'] else '<u2', m['idx'], at + n * 28).reshape(-1, 3).astype(int)
        z = np.linalg.norm(N, axis=1) < .1; bad = ~np.isfinite(V).all(1) | ~np.isfinite(U).all(1) | (np.abs(U).max(1) > 1e5); q = N[T]; e = min((float(np.linalg.norm(q[:, i] + q[:, j], axis=1).min()) for i, j in ((0, 1), (1, 2), (2, 0))), default=9) if len(T) else 9; opp = sum(int((np.linalg.norm(q[:, i] + q[:, j], axis=1) < .02).sum()) for i, j in ((0, 1), (1, 2), (2, 0)))
        if z.sum() or bad.sum() or opp: 
            s = {}
            for x in m['subs']: t = T[x['start'] // 3:(x['start'] + x['count']) // 3]; w = np.linalg.norm(N[t], axis=2).min(1) < .1; o = np.min([np.linalg.norm(N[t[:, i]] + N[t[:, j]], axis=1) for i, j in ((0, 1), (1, 2), (2, 0))], 0) < .02; (w.sum() + o.sum()) and s.update({x['mat']: (int(w.sum()), int(o.sum()))})
            tot[os.path.basename(f) + ':' + m['name']] = (int(z.sum()), int(bad.sum()), s)
print(len(tot), 'meshes with faults (points without a normal, points that are no numbers, by material: triangles without a normal, triangles whose normals cancel out)'); [print(' ', k, v) for k, v in list(tot.items())[:60]]
