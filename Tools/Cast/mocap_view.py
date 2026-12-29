"""Stick figures: the performer in grey, our skeleton in colour.   mocap_view.py out.jpg <accad file or style file> ..."""
import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mocap as mc, motion as mo
from PIL import Image, ImageDraw
def full(rot22, hip):
    q = np.zeros((len(rot22), mo.N, 4)); q[..., 3] = 1
    for i, n in enumerate(mc.NAME): q[:, mo.IDX[n]] = rot22[:, i]
    for s in 'LR': q[:, mo.IDX['armT' + s]] = q[:, mo.IDX['arm' + s]]
    return mo.Take(hip - [0, 0, 0], q)
def ours(w):   # points of our average body, standing where the performer stands
    t = full(w.rot, w.hip); t.pos = w.hip - [0, 0, 0]; G = np.zeros((t.n, mo.N, 3, 3)); P = np.zeros((t.n, mo.N, 3)); L = mo.q2m(t.rot)
    for i in range(mo.N):
        if mo.PAR[i] < 0: G[:, i] = L[:, i]; P[:, i] = w.hip * mo.LEG + [0, mo.FOOTH + mo.HIPOFF, 0]
        else: G[:, i] = G[:, mo.PAR[i]] @ L[:, i]; P[:, i] = P[:, mo.PAR[i]] + np.einsum('tij,j->ti', G[:, mo.PAR[i]], mo.O[i])
    return P
BONES = [('hips', 'spine'), ('spine', 'chest'), ('chest', 'upper'), ('upper', 'neck'), ('neck', 'head')] + [(a + s, b + s) for s in 'LR' for a, b in (('clav', 'arm'), ('arm', 'fore'), ('fore', 'hand'), ('thigh', 'shin'), ('shin', 'foot'), ('foot', 'toe'))] + [('upper', 'clavL'), ('upper', 'clavR'), ('hips', 'thighL'), ('hips', 'thighR')]
if __name__ == '__main__':
    S = 210; cols = 9; files = sys.argv[2:]; im = Image.new('RGB', (cols * S, len(files) * S * 2), (22, 22, 26)); d = ImageDraw.Draw(im)
    for r, f in enumerate(files):
        act, w = mc.load(f); P = ours(w); G, p = act.read(f); lo = 0
        if act.kind == 'style': st, kd = f.rsplit('_', 1); lo = int(mc.CUT[st][kd + '_START']) // 2
        d.text((4, r * 2 * S + 3), f, fill='yellow')
        for c in range(cols):
            k = int((c + .5) * w.n / cols); iy = mc.yaw(-w.face[k:k + 1]); R = np.array([w.root[k, 0], 0, w.root[k, 1]])
            for v, ang in ((0, 35), (1, 90)):
                a = np.radians(ang); ox, oy = c * S + S / 2, (r * 2 + v + 1) * S - 12
                def X(q): return ox + (-q[0] * np.cos(a) + q[2] * np.sin(a)) * S * .46, oy - q[1] * S * .50
                for A, B in BONES:
                    s0 = [mc.rot(iy, (p[j][lo + k] - R)[None])[0] / act.leg * .85 for j in (A, B)]; d.line([X(s0[0]), X(s0[1])], fill=(105, 105, 110), width=5)
                for A, B in BONES: d.line([X(P[k, mo.IDX[A]]), X(P[k, mo.IDX[B]])], fill=(255, 120, 90) if B[-1] == 'R' else (110, 170, 255) if B[-1] == 'L' else (240, 240, 240), width=2)
                hd = X(P[k, mo.IDX['head']] + [0, .10, .02]); nose = X(P[k, mo.IDX['head']] + mc.rot(np.array([0, 0, 0, 1.]), np.array([0, .08, .1]))); d.ellipse([hd[0] - 9, hd[1] - 11, hd[0] + 9, hd[1] + 11], outline=(240, 240, 240))
    im.save(sys.argv[1], quality=88)
