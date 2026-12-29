#!/usr/bin/env python3
"""The people's kit for a page: the same pieces with far fewer corners, because every person in a room is sewn from them (on the Mac a body has a hundred thousand).
Reads what Tools/Cast/kit.py wrote (see Assets/DS/Scripts/Cast/Kit.cs). Needs numpy and meshoptimizer (Web/build.sh makes the environment):  lean.py from to"""
import json, os, struct, sys
import numpy as np, meshoptimizer as mo
import ctypes as C; from meshoptimizer import simplifier as _s
_f = _s.lib.meshopt_simplifyWithAttributes; _u, _r, _b = C.POINTER(C.c_uint), C.POINTER(C.c_float), C.POINTER(C.c_ubyte); _f.argtypes = [_u, _u, C.c_size_t, _r, C.c_size_t, C.c_size_t, _r, C.c_size_t, _r, C.c_size_t, _b, C.c_size_t, C.c_float, C.c_uint, _r]; _f.restype = C.c_size_t      # the Python wrapper forgets to say what goes in
KIND = ['<f4', '<i4', '<u2', '<i2', 'u1', '<f2', 'i1']
def load(f):
    b = open(f, 'rb').read(); m, k = struct.unpack('<ii', b[4:12]); at = 12 + m; meta = json.loads(b[12:12 + m]); d = {}
    for _ in range(k):
        l, t = struct.unpack('<ii', b[at:at + 8]); n = b[at + 8:at + 8 + l].decode(); at += 8 + l; c, w = struct.unpack('<ii', b[at:at + 8]); at += 8; a = np.frombuffer(b, KIND[t], c, at).copy(); d[n] = [t, w, a]; at += a.nbytes
    return b[:4], meta, d
def save(f, head, meta, d):
    m = json.dumps(meta, separators=(',', ':')).encode(); o = [head, struct.pack('<ii', len(m), len(d)), m]
    for n, (t, w, a) in d.items(): e = n.encode(); a = np.ascontiguousarray(a, KIND[t]); o += [struct.pack('<ii', len(e), t), e, struct.pack('<ii', a.size, w), a.tobytes()]
    os.makedirs(os.path.dirname(f), exist_ok=True); open(f, 'wb').write(b''.join(o))
def thin(tri, pos, count, error, normal=None):
    """meshoptimizer: down to count triangles, or as far as nothing moves by more than error (metres)"""
    tri = tri.astype(np.uint32).reshape(-1); pos = np.ascontiguousarray(pos, np.float32); out = np.zeros_like(tri); w = np.full(3, .0025, np.float32)
    n = mo.simplify_with_attributes(out, tri, pos, np.ascontiguousarray(normal, np.float32), w, target_index_count=count * 3, target_error=error, options=mo.SIMPLIFY_ERROR_ABSOLUTE) if normal is not None else mo.simplify(out, tri, pos, target_index_count=count * 3, target_error=error, options=mo.SIMPLIFY_ERROR_ABSOLUTE)
    return out[:n].astype(np.int32)
def cards(t, share):
    """hair is made of little ribbons: keeps some of them, whole, and always the same ones"""
    up = {}
    def top(v):
        while up.setdefault(v, v) != v: up[v] = up[up[v]]; v = up[v]
        return v
    L = t.tolist()
    for i in range(0, len(L), 3): a = top(L[i]); up[top(L[i + 1])] = a; up[top(L[i + 2])] = a
    return np.array([v for i in range(0, len(L), 3) if (top(L[i]) * 2654435761 % 4294967296) / 4294967296 < share for v in L[i:i + 3]], np.int32)
def normals(pos, t):
    a = t.reshape(-1, 3); q = np.cross(pos[a[:, 1]] - pos[a[:, 0]], pos[a[:, 2]] - pos[a[:, 0]]); key = np.unique(np.round(pos * 20000).astype(np.int64), axis=0, return_inverse=True)[1].reshape(-1); n = np.zeros((key.max() + 1, 3)); [np.add.at(n, key[a[:, k]], q) for k in range(3)]; n = n[key]; return n / np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-12)
def lean(d, p):
    n = 'p/%s/' % p['name']; T = [d[n + 'tri%d' % l][2].astype(np.int32) if n + 'tri%d' % l in d else np.zeros(0, np.int32) for l in range(4)]; name = p['name']; verts, rows = p['verts'], p['rows']; rest = d[n + 'rest'][2].astype(np.float32).reshape(-1, 3) if n + 'rest' in d else None
    if name.startswith(('h_', 'b_')):      # hair and beards: the second level, and enough ribbons of the first that no skin looks through
        T = [np.concatenate([T[1], cards(T[0], .10 if name[0] == 'h' else 0)]) if name[0] == 'h' else T[1], T[1], T[2] if len(T[2]) else T[1], T[3] if len(T[3]) else T[2]]
    elif rest is None or len(T[0]) < 900 * 3 or name.startswith(('brow', 'lash')): return
    elif name == 'body':
        uv = d[n + 'uv'][2].astype(np.float32).reshape(-1, 2); head = (uv[:, 0] > .632) & (uv[:, 1] > .135) & (uv[:, 1] < .829); t = T[0].reshape(-1, 3); is_ = head[t].any(axis=1); N = normals(rest, T[0]); lock = None
        face = thin(t[is_], rest, 17000, .0005, N); flesh = thin(t[~is_], rest, 9000, .0012, N); mid = np.concatenate([thin(face, rest, 6000, .0015, N), thin(flesh, rest, 3500, .003, N)]); far = np.concatenate([thin(face, rest, 1600, .005), thin(flesh, rest, 1300, .008)]); T = [np.concatenate([face, flesh]), mid, far, far]
    else:
        N = normals(rest, T[0]); goal = min(4200, len(T[0]) // 3); a = thin(T[0], rest, goal, .0011, N); a = a if len(a) < goal * 4.2 else thin(a, rest, goal, .003); a = a if len(a) < goal * 4.2 else thin(a, rest, goal, .007); b = thin(a, rest, 1500, .003, N); c = thin(b, rest, 600, .007); T = [a, b, c, c]
    used = np.unique(np.concatenate(T)); new = np.full(verts, -1, np.int32); new[used] = np.arange(len(used)); vi = d[n + 'vi'][2].astype(np.int32) if n + 'vi' in d else None; ru = np.unique(vi[used]) if vi is not None else used; rn = np.full(rows, -1, np.int32); rn[ru] = np.arange(len(ru))
    for l in range(4): d[n + 'tri%d' % l] = [1, d.get(n + 'tri%d' % l, [1, 0])[1], new[T[l]]]
    if vi is not None: d[n + 'vi'] = [1, d[n + 'vi'][1], rn[vi[used]]]
    def pick(k, use, per, all_):
        if n + k in d: q = d[n + k]; assert q[2].size == all_ * per, (n, k, q[2].size, all_ * per); q[2] = q[2].reshape(all_, per)[use].reshape(-1)
    for k, per in (('uv', 2), ('rest', 3), ('ao', 1), ('slot', 4), ('col', 4)): pick(k, used, per, verts)
    for k, per in (('off', 3), ('n', 3), ('t', 3), ('bi', 4), ('bw', 4)): pick(k, ru, per, rows)
    if n + 'ptr' in d:
        q = d[n + 'ptr'][2].astype(np.int64); take = np.concatenate([np.arange(q[r], q[r + 1]) for r in ru]) if len(ru) else np.zeros(0, np.int64); d[n + 'idx'][2] = d[n + 'idx'][2][take]; d[n + 'w'][2] = d[n + 'w'][2][take]; d[n + 'ptr'] = [1, d[n + 'ptr'][1], np.concatenate([[0], np.cumsum(q[ru + 1] - q[ru])]).astype(np.int32)]
    else: pick('idx', ru, 4, rows); pick('w', ru, 4, rows)
    p['verts'] = int(len(used)); p['rows'] = int(len(ru))
    if 'lods' in p: p['lods'] = [int(len(t) // 3) for t in T]
if __name__ == '__main__':
    a, b = sys.argv[1:3]; s0 = s1 = 0; most = []
    for r, _, q in os.walk(a):
        for f in sorted(q):
            if not f.endswith('.bytes') or f in ('motion.bytes', 'walks.bytes'): continue
            x = os.path.join(r, f); y = os.path.join(b, os.path.relpath(x, a)); h, m, d = load(x); [lean(d, p) for p in m['parts']]; save(y, h, m, d); s0 += os.path.getsize(x); s1 += os.path.getsize(y); most += [(p['verts'], p['name'], p.get('lods')) for p in m['parts']]
    print('kit: %.0f MB became %.0f MB; most corners: %s' % (s0 / 1e6, s1 / 1e6, sorted(most, reverse=True)[:12]))
