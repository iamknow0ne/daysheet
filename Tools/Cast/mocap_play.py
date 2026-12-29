"""Steers a stick person through the book of walks, the way Gait.cs does in the game, and measures it: do the feet slide, does it go where it is told, how fast does it answer.
  mocap_play.py out.jpg [man,easy] [script]      also out.npz for a film"""
import sys, os, struct, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mocap as mc
from mocap import mul, inv, rot, yaw
class Book:
    def __init__(s, path=mc.OUT):
        b = open(path, 'rb').read(); _, n, m, F, nb, nr = struct.unpack('<4s5i', b[:24]); at = 24; s.banks = {}; q = []
        for i in range(nb): nm, k = struct.unpack('<12si', b[at:at + 16]); q.append((nm.rstrip(b'\0').decode(), k)); at += 16
        s.ranges = [struct.unpack('<3i', b[at + 12 * i:at + 12 * i + 12]) for i in range(nr)]; at += 12 * nr; s.names = [x for x, _ in q]
        def A(t, c, sh): nonlocal at; k = np.dtype(t).itemsize * c; x = np.frombuffer(b, t, c, at).reshape(sh); at += k; return x
        s.mu = A('<f4', F, F); s.sc = A('<f4', F, F); s.rot = A('<i2', n * m * 4, (n, m, 4)) / 32767.; s.hip = A('<f4', n * 3, (n, 3)); s.vel = A('<f4', n * 3, (n, 3)); s.down = A('u1', n, n); s.X = A('<f2', n * F, (n, F)).astype(np.float32); s.n = n
        s.end = np.zeros(n, int); s.start = np.zeros(n, int); s.bank = np.zeros(n, int)
        for a, k, c in s.ranges: s.start[a:a + k] = a; s.end[a:a + k] = a + k; s.bank[a:a + k] = c
W = np.array([.75] * 6 + [1.] * 6 + [1.] * 3 + [1.0, 1.0, 1.1, 1.1, 1.2, 1.2] + [1.3, 1.3, 1.5, 1.5, 1.7, 1.7]) ** 2
def damp_v(x, v, goal, hl, dt): y = 2 * .6931 / hl; j0 = x - goal; j1 = v + j0 * y; e = np.exp(-y * dt); return e * (j0 + j1 * dt) + goal, e * (v - j1 * y * dt)   # critically damped
wrap = lambda a: (a + np.pi) % (2 * np.pi) - np.pi

class Walker:
    def __init__(s, bk, banks, seed=0, leg=.87):
        s.b = bk; s.leg = leg; ids = [bk.names.index(x) for x in banks]; ok = np.isin(bk.bank, ids) & (np.arange(bk.n) < bk.end - 12); s.rows = np.flatnonzero(ok); s.bias = np.zeros(bk.n); 
        for r, i in enumerate(ids): s.bias[bk.bank == i] = r * .35
        s.X = bk.X[s.rows]; s.XM = (bk.X[s.rows][:, mc.MIRROR] * mc.SIGN); s.B = s.bias[s.rows]; s.pos = np.zeros(2); s.vel = np.zeros(2); s.acc = np.zeros(2); s.face = 0.; s.fv = 0.; idle = [r for r in bk.ranges if np.abs(bk.vel[r[0]:r[0] + min(r[1], 40), :2]).max() < .05 and r[2] in ids]; s.row = idle[0][0] + 5 if idle else s.rows[0]; s.t = 0.; s.mir = False; s.vis = np.zeros(2); s.vface = 0.; s.wait = 0; s.jumps = 0; q, h = s.pose(s.row, 0., False); s.q = q; s.h = h; s.oq = np.zeros((mc.M, 3)); s.ow = np.zeros((mc.M, 3)); s.oh = np.zeros(3); s.ov = np.zeros(3); s.pq, s.ph = q, h; s.lock = [None, None]; s.err = np.zeros((2, 3))
    def pose(s, row, f, mir):
        b = s.b; r2 = min(row + 1, b.end[row] - 1); q0, q1 = b.rot[row], b.rot[r2]; sg = np.sign((q0 * q1).sum(-1, keepdims=True)); q = q0 * (1 - f) + q1 * sg * f; q = q / np.linalg.norm(q, axis=-1, keepdims=True); h = b.hip[row] * (1 - f) + b.hip[r2] * f
        if mir: q = q[mc.SWAP] * [1, -1, -1, 1]; h = h * [-1, 1, 1]
        return q, h
    def step(s, dt, want, wface, hv=.22, hr=.20):
        """want: velocity in the world (m/s), wface: where to face."""
        b = s.b; L = s.leg
        # the body that obeys: a mass on springs
        P, VV, FF = [], [], []; p, v, a = s.pos.copy(), s.vel.copy(), s.acc.copy(); goal = s.face + wrap(wface - s.face)
        y = 2 * .6931 / hv
        def pred(t): j0 = v - want; j1 = a + j0 * y; e = np.exp(-y * t); return e * (-j1 / (y * y) + (-j0 - j1 * t) / y) + j1 / (y * y) + j0 / y + want * t + p
        def predf(t): return damp_v(s.face, s.fv, goal, hr, t)[0]
        traj = [(pred(t), predf(t)) for t in (1 / 3, 2 / 3, 1.)]
        s.pos = pred(dt); nv = np.array([damp_v(v[i], a[i], want[i], hv, dt) for i in range(2)]); s.vel, s.acc = nv[:, 0], nv[:, 1]; s.face, s.fv = damp_v(s.face, s.fv, goal, hr, dt)
        # what the eye sees: goes with the capture, pulled gently on to the body that obeys
        row = s.row; vl = b.vel[row].astype(float); sx = -1 if s.mir else 1; s.rate = 1.
        lv = np.array([vl[0] * sx, vl[1]]); spd, want_s = np.linalg.norm(lv) * L, np.linalg.norm(s.vel)
        if spd > .5 and want_s > .3: s.rate = np.clip(want_s / spd, .88, 1.18)
        s.vface += vl[2] * sx * dt * s.rate; c, sn = np.cos(s.vface), np.sin(s.vface); s.vis = s.vis + np.array([lv[0] * c + lv[1] * sn, -lv[0] * sn + lv[1] * c]) * L * dt * s.rate
        k = 1 - .5 ** (dt / .16); s.vis = s.vis + (s.pos - s.vis) * k; d = s.vis - s.pos; m = np.linalg.norm(d); lim = .16; s.vis = s.pos + d * min(1, lim / max(m, 1e-9)); e = wrap(s.face - s.vface); s.vface += e * (1 - .5 ** (dt / .14)); e = wrap(s.vface - s.face); s.vface = s.face + np.clip(e, -.6, .6)
        # play on
        s.t += dt * 30 * s.rate; 
        while s.t >= 1: s.t -= 1; s.row = min(s.row + 1, b.end[s.row] - 1)
        # look for something better
        s.wait -= dt; still = np.linalg.norm(want) < .05 and np.linalg.norm(s.vel) < .08 and abs(wrap(wface - s.face)) < .12; idle = np.abs(b.vel[s.row, :2]).max() < .06 and abs(b.vel[s.row, 2]) < .15 and b.down[s.row] == 3; over = s.row >= b.end[s.row] - 3
        if (s.wait <= 0 and not (still and idle)) or over:
            s.wait = .13; x = (b.X[s.row][mc.MIRROR] * mc.SIGN if s.mir else b.X[s.row]).astype(float).copy(); c, sn = np.cos(-s.vface), np.sin(-s.vface); g = []
            for q, _ in traj: d = q - s.vis; g += [(d[0] * c + d[1] * sn) / L, (-d[0] * sn + d[1] * c) / L]
            for _, f in traj: g += [np.sin(f - s.vface), np.cos(f - s.vface)]
            x[15:] = (np.array(g) - b.mu[15:]) / b.sc[15:]; w = W; c0 = ((s.X - x) ** 2 @ w) + s.B; c1 = ((s.XM - x) ** 2 @ w) + s.B; i0, i1 = c0.argmin(), c1.argmin(); m = c1[i1] < c0[i0]; best = s.rows[i1 if m else i0]; cb = min(c0[i0], c1[i1]); xx = b.X[s.row][mc.MIRROR] * mc.SIGN if s.mir else b.X[s.row]; now = ((xx - x) ** 2 @ w) + s.bias[s.row]
            if over or (cb < now * .93 - .15 and not (m == s.mir and abs(best - s.row) < 9)):
                s.jumps += 1; q1, h1 = s.pose(best, 0., m); q2, h2 = s.pose(min(best + 1, b.end[best] - 1), 0., m); dq = mul(s.q, inv(q1)); s.oq = log(dq); s.oh = s.h - h1; w0 = log(mul(s.q, inv(s.pq))) / dt; w1 = log(mul(q2, inv(q1))) * 30; s.ow = np.clip(w0 - w1, -8, 8); s.ov = np.clip((s.h - s.ph) / dt - (h2 - h1) * 30, -2, 2); s.row, s.mir, s.t = best, m, 0.
        s.pq, s.ph = s.q, s.h; hl = .11; y = 2 * .6931 / hl; j = s.ow + s.oq * y; e = np.exp(-y * dt); s.oq = e * (s.oq + j * dt); s.ow = e * (s.ow - j * y * dt); j = s.ov + s.oh * y; s.oh = e * (s.oh + j * dt); s.ov = e * (s.ov - j * y * dt); q, h = s.pose(s.row, s.t, s.mir); s.q = mul(exp(s.oq), q); s.h = h + s.oh; dn = int(b.down[s.row]); s.dn = (dn >> 1 | (dn & 1) << 1) if s.mir else dn; return s
def log(q): q = q * np.sign(q[..., 3:] + 1e-12); n = np.linalg.norm(q[..., :3], axis=-1, keepdims=True); return q[..., :3] * np.where(n < 1e-6, 2., 2 * np.arctan2(n, q[..., 3:]) / np.maximum(n, 1e-9))
def exp(v): a = np.linalg.norm(v, axis=-1, keepdims=True); return np.concatenate([v * np.where(a < 1e-6, .5, np.sin(a / 2) / np.maximum(a, 1e-9)), np.cos(a / 2)], -1)

SCRIPT = [(1.5, 0, 0, 0), (4, 1.45, 0, None), (3, 1.45, 90, None), (3, 1.45, -90, None), (2, 0, 0, 0), (3, 0, 0, 90), (3, .8, 90, None), (3, 3.0, 0, None), (2, 3.0, 120, None), (2.5, 0, 0, None), (3, 1.2, 180, 0), (3, 1.0, 90, 0), (2, 0, 0, 0)]   # seconds, speed, way it goes (degrees), where it faces (None: ahead)
if __name__ == '__main__':
    import motion as mo, mocap_view as mv
    bk = Book(); banks = (sys.argv[2] if len(sys.argv) > 2 else 'man,easy').split(','); w = Walker(bk, banks); dt = 1 / 30; F = []; sec = []; face = 0.
    for k, (T, v, d, fc) in enumerate(SCRIPT):
        for _ in range(int(T / dt)):
            a = np.radians(d); face = a if fc is None and v > 0 else np.radians(fc) if fc is not None else face; w.step(dt, np.array([np.sin(a), np.cos(a)]) * v, face); F.append((w.q.copy(), w.h.copy(), w.vis.copy(), w.vface, w.dn, w.pos.copy(), w.face, w.vel.copy(), w.row, w.mir)); sec.append(k)
    Q = np.array([f[0] for f in F]); H = np.array([f[1] for f in F]); V = np.array([f[2] for f in F]); A = np.array([f[3] for f in F]); D = np.array([f[4] for f in F]); sec = np.array(sec)
    t = mv.full(Q, H); G = np.zeros((t.n, mo.N, 3, 3)); P = np.zeros((t.n, mo.N, 3)); R = mo.q2m(t.rot)
    for i in range(mo.N):
        if mo.PAR[i] < 0: G[:, i] = R[:, i]; P[:, i] = H * mo.LEG + [0, mo.FOOTH + mo.HIPOFF, 0]
        else: G[:, i] = G[:, mo.PAR[i]] @ R[:, i]; P[:, i] = P[:, mo.PAR[i]] + np.einsum('tij,j->ti', G[:, mo.PAR[i]], mo.O[i])
    wp = rot(yaw(A)[:, None], P) + np.stack([V[:, 0], 0 * V[:, 0], V[:, 1]], 1)[:, None]; an = [mo.IDX['footL'], mo.IDX['footR']]; tp = [mo.IDX['toeL'], mo.IDX['toeR']]; vf = np.minimum(np.linalg.norm(np.gradient(wp[:, an], axis=0)[..., [0, 2]], axis=-1), np.linalg.norm(np.gradient(wp[:, tp], axis=0)[..., [0, 2]], axis=-1)) * 30; on = np.stack([(D & 1) > 0, (D & 2) > 0], 1)
    print('jumps %d in %.0f s' % (w.jumps, len(F) * dt))
    for k in range(len(SCRIPT)):
        m = sec == k; print(f'{str(SCRIPT[k]):24s} slide {vf[m][on[m]].mean() if on[m].any() else 0:.2f} m/s  worst 5% {np.percentile(vf[m][on[m]],95) if on[m].any() else 0:.2f}   seen-obeyed {np.linalg.norm(V[m]-np.array([f[5] for f in F])[m],axis=1).mean()*100:.0f} cm {np.degrees(np.abs(wrap(A[m]-np.array([f[6] for f in F])[m]))).mean():.0f} deg   takes {sorted(set(bk.names[bk.bank[F[i][8]]] for i in np.flatnonzero(m)))}')
    np.savez(sys.argv[1][:-4] + '.npz', wp=wp, V=V, A=A, D=D)
    from PIL import Image, ImageDraw
    S = 150; cols = 13; rows = len(SCRIPT); im = Image.new('RGB', (cols * S, rows * S), (22, 22, 26)); d = ImageDraw.Draw(im)
    for r in range(rows):
        ids = np.flatnonzero(sec == r); d.text((4, r * S + 3), str(SCRIPT[r]), fill='yellow')
        for c in range(cols):
            k = ids[min(int(c * 4.6), len(ids) - 1)]; ox, oy = c * S + S / 2, (r + 1) * S - 10; X = lambda q: (ox + ((q[0] - V[k, 0]) * -.5 + (q[2] - V[k, 1]) * .866) * S * .46, oy - q[1] * S * .50 + ((q[0] - V[k, 0]) * .1) * S)
            for A_, B_ in mv.BONES: d.line([X(wp[k, mo.IDX[A_]]), X(wp[k, mo.IDX[B_]])], fill=(255, 120, 90) if B_[-1] == 'R' else (110, 170, 255) if B_[-1] == 'L' else (240, 240, 240), width=2)
            h = X(wp[k, mo.IDX['head']] + [0, .10, 0]); d.ellipse([h[0] - 7, h[1] - 9, h[0] + 7, h[1] + 9], outline=(240, 240, 240))
    im.save(sys.argv[1], quality=88)
