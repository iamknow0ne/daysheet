#!/usr/bin/env python3
"""grounds_tan.py [file ...]   looks through the meshes (Rooms/Mesh/*.dsm, Grounds/Mesh/**/*.gnd, Venue/Mesh/*.dsm) for points where a normal map has no direction to go by: the picture is folded there, the tangents
of the faces around the point cancel out (or have no length at all), and the renderer divides by nothing: one white spot with sparks. Says which mesh, which material, where."""
import glob, json, os, struct, sys
import numpy as np
P = os.path.realpath(os.path.dirname(os.path.abspath(__file__)) + '/../..') + '/Assets/DS/Art/'
def dsm(f):
    b = open(f, 'rb').read(); n = struct.unpack('<i', b[4:8])[0]; base = 8 + n
    for m in json.loads(b[8:8 + n])['meshes']:
        o = base + m['at']; k = m['verts']; V = np.frombuffer(b, '<f4', k * 3, o).reshape(-1, 3); U = np.frombuffer(b, '<f4', k * 2, o + k * 24).reshape(-1, 2); F = np.frombuffer(b, '<u4', m['idx'], o + k * 32).reshape(-1, 3).astype(int)
        for s in m['subs']: yield m['name'], s['mat'], V, U, F[s['start'] // 3:(s['start'] + s['count']) // 3]
mapped = {}
for d in (P + 'Sites/Rooms/Mesh/mats.json', P + 'Sites/Rooms/Mesh/more_mats.json', P + 'Venue/Mesh/mats.json'):
    if os.path.exists(d):
        q = json.load(open(d)); q = q['mats']; q = [dict(v, name=k) for k, v in q.items()] if isinstance(q, dict) else q
        for m in q: mapped.setdefault(m['name'], bool(m.get('tex')) and not m['name'].startswith(('sign_', 'poster', 'paper', 'sticker', 'scrawl', 'glow')))
tot = 0
for f in sys.argv[1:] or sorted(glob.glob(P + 'Sites/Rooms/Mesh/*.dsm') + glob.glob(P + 'Venue/Mesh/*.dsm')):
    bad = {}
    for name, mat, V, U, F in dsm(f):
        if not mapped.get(mat, False) or not len(F): continue
        e1, e2 = V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]]; d1, d2 = U[F[:, 1]] - U[F[:, 0]], U[F[:, 2]] - U[F[:, 0]]; r = d1[:, 0] * d2[:, 1] - d2[:, 0] * d1[:, 1]; T = (e1 * d2[:, 1:2] - e2 * d1[:, 1:2]); ar = np.linalg.norm(np.cross(e1, e2), axis=1); T = np.where(np.abs(r)[:, None] > 1e-12, T * np.sign(r)[:, None], 0); L = np.linalg.norm(T, axis=1, keepdims=True); T = np.divide(T, L, out=np.zeros_like(T), where=L > 1e-9) * ar[:, None]
        S = np.zeros((len(V), 3)); [np.add.at(S, F[:, i], T) for i in range(3)]; q = np.linalg.norm(S, axis=1, keepdims=True); S = np.where(q > 1e-9, S / np.maximum(q, 1e-9), [1., 0, 0])       # a point without any direction gets a fixed one from Unity: harmless
        n = np.cross(e1, e2); n = n / np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-12); x = np.where(np.abs(n[:, :1]) < .9, [[1., 0, 0]], [[0, 1., 0]]); x = np.cross(n, x); x /= np.maximum(np.linalg.norm(x, axis=1, keepdims=True), 1e-12); y = np.cross(n, x); P2 = [np.stack([(S[F[:, i]] * x).sum(1), (S[F[:, i]] * y).sum(1)], 1) for i in range(3)]
        cr = lambda p, q: p[:, 0] * q[:, 1] - p[:, 1] * q[:, 0]; c = [cr(P2[i], P2[(i + 1) % 3]) for i in range(3)]; turn = np.max([-(P2[i] * P2[(i + 1) % 3]).sum(1) for i in range(3)], axis=0); inside = ((c[0] > 0) & (c[1] > 0) & (c[2] > 0)) | ((c[0] < 0) & (c[1] < 0) & (c[2] < 0)); w = np.where((ar > 2e-5) & (inside | (turn > .999)))[0]       # somewhere inside the face the direction passes through nothing
        if len(w): bad.setdefault((name, mat), [0, V[F[w[0]]].mean(0).round(2).tolist()])[0] += len(w)
    if bad: tot += sum(b[0] for b in bad.values()); print(os.path.basename(f), len(bad), 'places:', '; '.join('%s/%s x%d at %s' % (n[:34], m, b[0], ' '.join('%.2f' % v for v in b[1])) for (n, m), b in sorted(bad.items(), key=lambda q: (q[0][1].startswith('ph_'), -q[1][0]))[:7]))
print('faces', tot)
