#!/usr/bin/env python3
"""Fewer triangles for walls and things: leaves out what would move the surface by less than can be seen, however few or many that is, so that a flat panel never gets a hole.
Port.cs writes the meshes into a file, this answers with new lists of corners:  few.py from to"""
import struct, sys
import numpy as np
from lean import mo
OPT = mo.SIMPLIFY_ERROR_ABSOLUTE | mo.SIMPLIFY_SPARSE
def thin(t, pos, att, w, count, err, prune): out = np.zeros_like(t); n = mo.simplify_with_attributes(out, t, pos, att, w, target_index_count=count * 3, target_error=err, options=OPT | (mo.SIMPLIFY_PRUNE if prune else 0)); return out[:n].copy()
if __name__ == '__main__':
    b = open(sys.argv[1], 'rb').read(); at = 4; o = []; many = struct.unpack('<i', b[:4])[0]; s0 = s1 = 0
    def take(kind, n):
        global at; a = np.frombuffer(b, kind, n, at); at += a.nbytes; return a
    for _ in range(many):
        nv, ns, most = take('<i4', 3); fine, rough = take('<f4', 2); pos = take('<f4', nv * 3).reshape(-1, 3).copy(); att = take('<f4', nv * 9).reshape(-1, 9).copy(); subs = [take('<u4', take('<i4', 1)[0]).copy() for _ in range(ns)]; every = sum(len(t) for t in subs) or 1
        # corners that say the same thing are one corner: many of the builders' meshes give every triangle its own three
        big = float(np.ptp(pos, axis=0).max()) or 1; key = np.concatenate([np.round(pos / big * 60000), np.round(att[:, :3] * 60), np.round(att[:, 3:5] * 2000), np.round(att[:, 5:] * 60)], 1).astype(np.int64); _, first, to = np.unique(key, axis=0, return_index=True, return_inverse=True); rep = first[to.reshape(-1)].astype(np.uint32); subs = [rep[t] for t in subs]
        w = np.array([.0025] * 3 + [.2, .2] + [.004] * 4, np.float32) * min(1, float(fine) / .0012 * .7 + .3)
        for t in subs:
            r = thin(t, pos, att, w, 0, float(fine), False) if len(t) >= 60 else t; goal = max(12, int(most * len(t) / every))
            if len(r) > goal * 3.6: r = thin(r, pos, att, w * .6, goal, float(rough), True)
            if len(r) == 0: r = t
            s0 += len(t) // 3; s1 += len(r) // 3; o += [struct.pack('<i', len(r)), r.astype('<u4').tobytes()]
    open(sys.argv[2], 'wb').write(b''.join(o)); print('%d meshes, %dk triangles became %dk' % (many, s0 // 1000, s1 // 1000))
