#!/usr/bin/env python3
"""The people's kit for a page: every piece loses its finest level of triangles and the corners only that level used.
Reads what Tools/Cast/kit.py wrote (see Assets/DS/Scripts/Cast/Kit.cs):  lean.py from to"""
import json, os, struct, sys
import array
SIZE = [4, 4, 2, 2, 1, 2, 1]
def load(f):
    b = open(f, 'rb').read(); m, k = struct.unpack('<ii', b[4:12]); at = 12 + m; meta = json.loads(b[12:12 + m]); d = {}
    for _ in range(k):
        l, t = struct.unpack('<ii', b[at:at + 8]); n = b[at + 8:at + 8 + l].decode(); at += 8 + l; c, w = struct.unpack('<ii', b[at:at + 8]); at += 8; d[n] = [t, w, b[at:at + c * SIZE[t]]]; at += c * SIZE[t]
    return b[:4], meta, d
def save(f, head, meta, d):
    m = json.dumps(meta, separators=(',', ':')).encode(); o = [head, struct.pack('<ii', len(m), len(d)), m]
    for n, (t, w, b) in d.items(): e = n.encode(); o += [struct.pack('<ii', len(e), t), e, struct.pack('<ii', len(b) // SIZE[t], w), b]
    os.makedirs(os.path.dirname(f), exist_ok=True); open(f, 'wb').write(b''.join(o))
def ints(q): a = array.array({0: 'f', 1: 'i', 2: 'H', 3: 'h', 4: 'B', 5: 'H', 6: 'b'}[q[0]]); a.frombytes(q[2]); return a
def pick(q, use, per):
    s = SIZE[q[0]] * per; b = q[2]; return [q[0], q[1], b''.join(b[i * s:i * s + s] for i in use)]
def half(h): return struct.unpack('<e', struct.pack('<H', h))[0]
def cards(t, share):
    """hair is made of little ribbons: keeps some of them, whole, and always the same ones"""
    up = {}
    def top(v):
        while up.setdefault(v, v) != v: up[v] = up[up[v]]; v = up[v]
        return v
    for i in range(0, len(t), 3): a = top(t[i]); up[top(t[i + 1])] = a; up[top(t[i + 2])] = a
    o = array.array('i'); [o.extend(t[i:i + 3]) for i in range(0, len(t), 3) if (top(t[i]) * 2654435761 % 4294967296) / 4294967296 < share]; return o
def lean(d, p, keep=0):
    n = 'p/%s/' % p['name']; T = [array.array('i', ints(d[n + 'tri%d' % l])) if n + 'tri%d' % l in d else array.array('i') for l in range(4)]
    if len(T[1]) < 900 or len(T[0]) < 9000 or p['name'].startswith(('brow', 'lash')): return
    if p['name'] == 'body':      # the head keeps everything, because that is what you talk to; the rest is under clothes most of the time
        uv = array.array('f'); q = d[n + 'uv']; uv = [half(v) for v in ints(q)] if q[0] == 5 else ints(q); head = [uv[i * 2] > .632 and .135 < uv[i * 2 + 1] < .829 for i in range(p['verts'])]
        fine = array.array('i'); [fine.extend(T[0][i:i + 3]) for i in range(0, len(T[0]), 3) if head[T[0][i]] or head[T[0][i + 1]] or head[T[0][i + 2]]]; [fine.extend(T[1][i:i + 3]) for i in range(0, len(T[1]), 3) if not (head[T[1][i]] and head[T[1][i + 1]] and head[T[1][i + 2]])]; T = [fine, T[1], T[2], T[3]]
    elif p['name'].startswith(('h_', 'b_')): T = [cards(T[0], .55), T[1], T[2] or T[1], T[3] or T[2] or T[1]]
    else: T = [T[1], T[2] or T[1], T[3] or T[2] or T[1], T[3] or T[2] or T[1]]
    used = sorted(set().union(*(set(t) for t in T))); new = {v: i for i, v in enumerate(used)}; verts = p['verts']; rows = p['rows']
    vi = ints(d[n + 'vi']) if n + 'vi' in d else None; ru = sorted({vi[v] for v in used}) if vi is not None else used; rn = {r: i for i, r in enumerate(ru)}
    for l in range(4): d[n + 'tri%d' % l] = [1, d.get(n + 'tri%d' % l, [1, 0])[1], array.array('i', (new[v] for v in T[l])).tobytes()]
    if vi is not None: d[n + 'vi'] = [1, d[n + 'vi'][1], array.array('i', (rn[vi[v]] for v in used)).tobytes()]
    for k, per in (('uv', 2), ('rest', 3), ('ao', 1), ('slot', 4), ('col', 4)):
        if n + k in d: assert len(ints(d[n + k])) == verts * per, (n, k); d[n + k] = pick(d[n + k], used, per)
    for k, per in (('off', 3), ('n', 3), ('t', 3), ('bi', 4), ('bw', 4)):
        if n + k in d: assert len(ints(d[n + k])) == rows * per, (n, k); d[n + k] = pick(d[n + k], ru, per)
    if n + 'ptr' in d:
        q = ints(d[n + 'ptr']); idx = d[n + 'idx']; w = d[n + 'w']; a = array.array('i', [0]); ib = []; wb = []; si, sw = SIZE[idx[0]], SIZE[w[0]]
        for r in ru: ib.append(idx[2][q[r] * si:q[r + 1] * si]); wb.append(w[2][q[r] * sw:q[r + 1] * sw]); a.append(a[-1] + q[r + 1] - q[r])
        d[n + 'ptr'] = [1, d[n + 'ptr'][1], a.tobytes()]; d[n + 'idx'] = [idx[0], idx[1], b''.join(ib)]; d[n + 'w'] = [w[0], w[1], b''.join(wb)]
    else:
        for k in ('idx', 'w'): d[n + k] = pick(d[n + k], ru, 4)
    p['verts'] = len(used); p['rows'] = len(ru)
    if 'lods' in p: p['lods'] = [len(t) // 3 for t in T]
if __name__ == '__main__':
    a, b = sys.argv[1:3]; s0 = s1 = 0
    for r, _, q in os.walk(a):
        for f in sorted(q):
            if not f.endswith('.bytes') or f == 'motion.bytes': continue
            x = os.path.join(r, f); y = os.path.join(b, os.path.relpath(x, a)); h, m, d = load(x); [lean(d, p) for p in m['parts']]; save(y, h, m, d); s0 += os.path.getsize(x); s1 += os.path.getsize(y)
    print('kit: %.0f MB became %.0f MB' % (s0 / 1e6, s1 / 1e6))
