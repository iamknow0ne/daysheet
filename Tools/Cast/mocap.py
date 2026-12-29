"""Real people's walking onto our skeleton. Source: 100STYLE by Ian Mason (CC BY 4.0), fetched by mocap_fetch.py.
Their rest pose is ours (T-pose, nothing turned), so rotations carry over; the world is mirrored in x to become Unity's.
A Walk holds, 30 times a second: rot (22 joints), hip (the pelvis seen from the root, in leg lengths), the root's own speed and turn, which feet are down.
  mocap.py look [file ...]      numbers: speeds, turns, contacts
  mocap.py bake                 Resources/Cast/walks.bytes for Walks.cs"""
import os, sys, struct, csv, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from scipy.ndimage import gaussian_filter1d as gauss
HERE = os.path.dirname(os.path.abspath(__file__)); SRC = HERE + '/../dl/Cast/style/'; OUT = HERE + '/../../Assets/DS/Resources/Cast/walks.bytes'; FPS = 30
J = ['Hips', 'Chest', 'Chest2', 'Chest3', 'Chest4', 'Neck', 'Head', 'RightCollar', 'RightShoulder', 'RightElbow', 'RightWrist', 'LeftCollar', 'LeftShoulder', 'LeftElbow', 'LeftWrist', 'RightHip', 'RightKnee', 'RightAnkle', 'RightToe', 'LeftHip', 'LeftKnee', 'LeftAnkle', 'LeftToe']
# ours, in the order they are written: name in Rig.cs, joint there whose world turn we take
BODY = [('hips', 'Hips'), ('spine', 'Chest'), ('chest', 'Chest2'), ('upper', 'Chest4'), ('neck', 'Neck'), ('head', 'Head')] + [(a + s, S + b) for s, S in (('L', 'Left'), ('R', 'Right')) for a, b in (('clav', 'Collar'), ('arm', 'Shoulder'), ('fore', 'Elbow'), ('hand', 'Wrist'))] + [(a + s, S + b) for s, S in (('L', 'Left'), ('R', 'Right')) for a, b in (('thigh', 'Hip'), ('shin', 'Knee'), ('foot', 'Ankle'), ('toe', 'Toe'))]
NAME = [a for a, _ in BODY]; AT = {n: i for i, n in enumerate(NAME)}; PAR = [-1, 0, 1, 2, 3, 4, 3, 6, 7, 8, 3, 10, 11, 12, 0, 14, 15, 16, 0, 18, 19, 20]; M = len(BODY); LEG = .8696
SWAP = [AT[n[:-1] + ('R' if n[-1] == 'L' else 'L')] if n[-1] in 'LR' else i for i, n in enumerate(NAME)]

# quaternions, x y z w
def mul(a, b): ax, ay, az, aw = np.moveaxis(a, -1, 0); bx, by, bz, bw = np.moveaxis(b, -1, 0); return np.stack([aw * bx + ax * bw + ay * bz - az * by, aw * by - ax * bz + ay * bw + az * bx, aw * bz + ax * by - ay * bx + az * bw, aw * bw - ax * bx - ay * by - az * bz], -1)
def inv(q): return q * [-1, -1, -1, 1]
def rot(q, v): t = 2 * np.cross(q[..., :3], v); return v + q[..., 3:] * t + np.cross(q[..., :3], t)
def axis(i, a): q = np.zeros(a.shape + (4,)); q[..., i] = np.sin(a / 2); q[..., 3] = np.cos(a / 2); return q
def yaw(a): return axis(1, a)
def cont(q):
    s = np.sign((q[1:] * q[:-1]).sum(-1)); s[s == 0] = 1; q[1:] *= np.cumprod(s, 0)[..., None]; return q

# ---------- reading: any BVH, whatever its bones call themselves and however they lie at rest ----------
LIKE = {  # joint names there -> ours
    'style': dict(hips='Hips', spine='Chest', chest='Chest2', upper='Chest4', neck='Neck', head='Head', clav='Collar', arm='Shoulder', fore='Elbow', hand='Wrist', thigh='Hip', shin='Knee', foot='Ankle', toe='Toe'),
    'accad': dict(hips='Hips', spine='Spine', chest='Spine', upper='Spine1', neck='Neck', head='Head', clav='Shoulder', arm='Arm', fore='ForeArm', hand='Hand', thigh='UpLeg', shin='Leg', foot='Foot', toe='ToeBase')}
def bvh(path, kind):
    """World turns and places of our joints and their ends, Unity's axes, metres, 30 a second."""
    h, m = open(path, errors='replace').read().replace('\r', '').split('MOTION'); off, par, ch, order, stack = {}, {}, {}, [], []; name = None
    for l in h.splitlines():
        q = l.split()
        if not q: continue
        if q[0] in ('ROOT', 'JOINT'): name = q[1]; par[name] = stack[-1] if stack else None; order.append(name)
        elif q[0] == 'End': name = '_' + stack[-1]; par[name] = stack[-1]
        elif q[0] == '{': stack.append(name)
        elif q[0] == '}': stack.pop()
        elif q[0] == 'OFFSET': off[name] = np.array(list(map(float, q[1:4]))) * .01
        elif q[0] == 'CHANNELS': ch[name] = q[2:]
    ln = m.strip().split('\n'); dt = float(ln[1].split()[-1]); D = np.array(' '.join(ln[2:]).split(), dtype=np.float64); D = D[:len(D) // sum(map(len, ch.values())) * sum(map(len, ch.values()))].reshape(-1, sum(map(len, ch.values()))); G, P = {}, {}; i = 0; F = np.array([-1., 1, 1])
    for n in order:
        L = np.tile([0., 0, 0, 1], (len(D), 1)); T = np.tile(off[n], (len(D), 1))
        for c in ch[n]:
            v = D[:, i]; i += 1
            if c.endswith('position'): T[:, 'XYZ'.index(c[0])] = v * .01
            else: L = mul(L, axis('XYZ'.index(c[0]), np.radians(v)))
        if par[n] is None: G[n] = L; P[n] = T
        else: G[n] = mul(G[par[n]], L); P[n] = P[par[n]] + rot(G[par[n]], T)
    for n in par:
        if n[0] == '_': P[n] = P[par[n]] + rot(G[par[n]], off[n])
    g, p, k = {}, {}, LIKE[kind]
    for a, src in k.items():
        for S, L in ((('L', 'Left'), ('R', 'Right')) if a in ('clav', 'arm', 'fore', 'hand', 'thigh', 'shin', 'foot', 'toe') else (('', ''),)): g[a + S] = cont(G[L + src] * [1, -1, -1, 1]); p[a + S] = P[L + src] * F
    for S, L in (('L', 'Left'), ('R', 'Right')): p['tip' + S] = P['_' + L + k['hand']] * F; p['end' + S] = P['_' + L + k['toe']] * F
    p['top'] = P['_' + k['head']] * F; st = max(1, round(1 / 30 / dt)); return {a: x[::st] for a, x in g.items()}, {a: x[::st] for a, x in p.items()}

unit = lambda v: v / np.maximum(np.linalg.norm(v, axis=-1, keepdims=True), 1e-9)
def frame(x, y):   # turn whose x and y axes are these (y is made square to x)
    x = unit(x); y = unit(y - x * (x * y).sum(-1, keepdims=True)); z = np.cross(x, y); return m2q(np.stack([x, y, z], -1))
def m2q(m):
    t = np.trace(m, axis1=-2, axis2=-1); q = np.empty(m.shape[:-2] + (4,)); c = np.stack([m[..., 0, 0], m[..., 1, 1], m[..., 2, 2], t], -1).argmax(-1)
    for i in range(3): k = c == i; j, l = (i + 1) % 3, (i + 2) % 3; a = m[k]; q[k, i] = 1 + a[:, i, i] - a[:, j, j] - a[:, l, l]; q[k, j] = a[:, j, i] + a[:, i, j]; q[k, l] = a[:, l, i] + a[:, i, l]; q[k, 3] = a[:, l, j] - a[:, j, l]
    k = c == 3; a = m[k]; q[k, 0] = a[:, 2, 1] - a[:, 1, 2]; q[k, 1] = a[:, 0, 2] - a[:, 2, 0]; q[k, 2] = a[:, 1, 0] - a[:, 0, 1]; q[k, 3] = 1 + t[k]; return q / np.linalg.norm(q, axis=-1, keepdims=True)
def mean(q, w): M_ = np.einsum('ti,tj,t->ij', q, q, w); return np.linalg.eigh(M_)[1][:, -1]
def look(d): return yaw(np.arctan2(d[:, 0], d[:, 2]))

def meant(g, p):
    """What our bones would do, judged only by where the joints are; and how sure that is."""
    T, w = {}, {}; one = np.ones(len(p['hips'])); right = p['thighR'] - p['thighL']; T['hips'] = frame(right, p['spine'] - p['hips'] * .5 - (p['thighL'] + p['thighR']) * .25); sh = p['armR'] - p['armL']; T['upper'] = frame(sh, p['neck'] - p['upper']); T['spine'] = frame(right * .7 + sh * .3, p['upper'] - p['spine']); T['chest'] = frame(right * .4 + sh * .6, p['upper'] - p['spine']); T['neck'] = frame(sh, p['head'] - p['neck'])
    T['head'] = T['upper']
    for S, sx in (('L', -1.), ('R', 1.)):
        u, f = unit(p['fore' + S] - p['arm' + S]), unit(p['hand' + S] - p['fore' + S]); n = np.cross(u, f) * -sx; b = np.linalg.norm(n, axis=1); T['clav' + S] = frame((p['arm' + S] - p['clav' + S]) * sx, p['neck'] - p['upper']); T['arm' + S] = frame(u * sx, n); T['fore' + S] = frame(f * sx, n); T['hand' + S] = T['fore' + S]; w['arm' + S] = w['fore' + S] = w['hand' + S] = np.clip(b - .2, 0, 1) ** 2 + 1e-6
        a, c = unit(p['thigh' + S] - p['shin' + S]), unit(p['shin' + S] - p['foot' + S]); k = np.cross(c, a); s_ = np.linalg.norm(k, axis=1); T['thigh' + S] = frame(np.cross(a, np.cross(k, a)), a); T['shin' + S] = frame(np.cross(c, np.cross(k, c)), c); w['thigh' + S] = w['shin' + S] = np.clip(s_ - .2, 0, 1) ** 2 + 1e-6
    for x in T: w.setdefault(x, one)
    return T, w

class Actor:
    """How this performer's bones lie: one fixed turn for each, learnt from all the takes together."""
    def __init__(s, kind, files, stand):
        s.kind = kind; A = {}; W_ = {}
        for f in files:
            g, p = bvh(SRC0[kind] + f + '.bvh', kind); T, w = meant(g, p)
            for x in T: A.setdefault(x, []).append(mul(inv(g[x]), T[x])); W_.setdefault(x, []).append(w[x])
        s.c = {x: mean(np.concatenate(A[x]), np.concatenate(W_[x])) for x in A}
        # feet are square to the floor when somebody just stands there; a head looks ahead on the whole
        g, p = bvh(SRC0[kind] + stand + '.bvh', kind); n = len(p['hips']); q = slice(n // 4, 3 * n // 4)
        for S in 'LR': d = p['toe' + S] - p['foot' + S]; F_ = look(d); s.c['foot' + S] = mean(mul(inv(g['foot' + S]), F_)[q], np.ones(n)[q]); s.c['toe' + S] = mean(mul(inv(g['toe' + S]), F_)[q], np.ones(n)[q])
        # somebody who just stands there stands like our own figure at rest: straight, whatever the markers on their belt said
        for x, t in dict(hips=0, spine=2, chest=3, upper=4, neck=8, head=1).items(): z = rot(mul(g[x], np.tile(s.c[x], (n, 1)))[q], np.array([0, 0, 1.])); d = np.radians(t) - np.arctan2(-z[:, 1].mean(), np.hypot(z[:, 0], z[:, 2]).mean()); s.c[x] = mul(s.c[x], axis(0, d))
        s.leg = float(np.median(np.linalg.norm(p['thighL'] - p['shinL'], axis=1) + np.linalg.norm(p['shinL'] - p['footL'], axis=1))); s.ankle = float(np.median(np.concatenate([p['footL'][q, 1], p['footR'][q, 1]]))); s.ball = float(np.median(np.concatenate([p['toeL'][q, 1], p['toeR'][q, 1]]))); s.hip = float(np.median((p['thighL'][q, 1] + p['thighR'][q, 1]) / 2))
    def read(s, f): g, p = bvh(SRC0[s.kind] + f + '.bvh', s.kind); return {x: mul(g[x], np.tile(s.c[x], (len(g[x]), 1))) for x in g}, p

CUT = {r['STYLE_NAME']: r for r in csv.DictReader(open(SRC + 'Frame_Cuts.csv'))} if os.path.exists(SRC + 'Frame_Cuts.csv') else {}

class Walk:
    """One recording, seen from a root that glides along the floor under the person."""
    def __init__(s, act, file, a=0., b=1e9, smooth=.13):
        G, P = act.read(file); n = len(P['hips']); lo, hi = 0, n
        if act.kind == 'style': st, kd = file.rsplit('_', 1); lo, hi = int(CUT[st][kd + '_START']) // 2, int(CUT[st][kd + '_STOP']) // 2
        lo, hi = lo + int(a * 30), min(hi, lo + int(min(b, 1e6) * 30)); G = {k: v[lo:hi] for k, v in G.items()}; P = {k: v[lo:hi] for k, v in P.items()}; s.act = act; s.name = file; s.n = hi - lo; leg = act.leg
        hp = (P['thighL'] + P['thighR']) / 2; c = (hp + P['upper']) / 2; sg = smooth * 30; r = np.stack([gauss(c[:, 0], sg, mode='nearest'), 0 * c[:, 0], gauss(c[:, 2], sg, mode='nearest')], 1); f = rot(G['hips'], np.array([0, 0, 1.])) + rot(G['upper'], np.array([0, 0, 1.])); f[:, 1] = 0; f = gauss(unit(f), .20 * 30, axis=0, mode='nearest'); s.face = np.unwrap(np.arctan2(f[:, 0], f[:, 2])); iy = yaw(-s.face); s.root = r[:, [0, 2]]
        W = np.stack([G[j] for j in NAME], 1); W = mul(iy[:, None], W); s.rot = cont(np.stack([W[:, i] if PAR[i] < 0 else mul(inv(W[:, PAR[i]]), W[:, i]) for i in range(M)], 1)); h = rot(iy, hp - r); h[:, 1] = hp[:, 1] - act.ankle; s.hip = h / leg
        v = np.gradient(r, axis=0) * 30; s.vel = rot(iy, v)[:, [0, 2]] / leg; s.turn = np.gradient(s.face) * 30; loc = lambda p: rot(iy, p - r) / leg; s.ank = np.stack([loc(P['footL']), loc(P['footR'])], 1); s.toe = np.stack([loc(P['toeL']), loc(P['toeR'])], 1); dn = []; s.slip = []
        for S in 'LR':
            t, k = P['toe' + S], P['foot' + S]; vt = np.linalg.norm(np.gradient(t, axis=0) * 30, axis=1); vk = np.linalg.norm(np.gradient(k, axis=0) * 30, axis=1); d = ((vt < .38) & (t[:, 1] < act.ball + .035)) | ((vk < .38) & (k[:, 1] < act.ankle + .035)); d = gauss(d.astype(float), 1.) > .5; dn.append(d)
        s.down = np.stack(dn, 1); s.ankv = np.stack([rot(iy, np.gradient(P['foot' + S], axis=0) * 30) / leg for S in 'LR'], 1); s.hipv = rot(iy, np.gradient(hp, axis=0) * 30) / leg

# ---------- who and what ----------
SRC0 = dict(style=SRC, accad=HERE + '/../dl/Cast/accad/')
def group(d):
    import glob; return sorted(os.path.relpath(p, SRC0['accad'])[:-4] for p in glob.glob(SRC0['accad'] + d + '/*.bvh'))
_act = {}
def actor(f):
    k = f.split('/')[0] if '/' in f else 'style'
    if k not in _act:
        if k == 'style': _act[k] = Actor('style', ['Neutral_FW', 'Neutral_FR'], 'Neutral_ID')
        else: F_ = group(k); _act[k] = Actor('accad', [x for x in F_ if any(q in x for q in ('Walk', 'Run', 'Stand', 'Step'))], [x for x in F_ if x.endswith('_Stand') and '_A' in x][0])
    return _act[k]
def load(f, a=0., b=1e9): t = actor(f); return t, Walk(t, f, a, b)

# ---------- the book of walks ----------
def acc(d, *w, no=('Skip', 'Hop', 'Leap', 'Crawl', 'Lie', 'Crouch', 'Box', 'Jump', 'Swing', 'Ready', 'Bow')): return [f for f in group(d) if any(k in f for k in w) and not any(k in f for k in no)]
MOVES = ('Walk', 'Run', 'Stand', 'SideStep', 'Sidestep', 'Sway')
# name: what it holds. A person looks in a few of these, the first ones first (Gait.cs)
RUNS1 = ('C01_StandToRun', 'C02_RunToStand', 'C04_RunToWalk', 'C05_WalkToRun')      # he sprints; only his ways in and out of it are ours
def men(): return [f for f in acc('Male1_bvh', *MOVES) if '_C' not in f or any(k in f for k in RUNS1)] + [f for f in acc('Male2_bvh', *MOVES) if not ('_C' in f and ('SideStep' in f or 'Back' in f))]
def women(): return [f for f in acc('Female1_bvh', *MOVES) if not ('_C' in f and ('SideStep' in f or 'Back' in f))]
BANKS = lambda: dict(
    man=[(f, 0, 99) for f in men()], woman=[(f, 0, 99) for f in women()],
    easy=[('Neutral_FW', 0, 45), ('Neutral_SW', 0, 45), ('Neutral_BW', 0, 25), ('Neutral_TR1', 0, 50), ('Neutral_ID', 0, 15)], jog=[('Rushed_FR', 0, 40), ('Neutral_FR', 0, 20)], dodge=[('CrowdAvoidance_FW', 0, 45), ('CrowdAvoidance_SW', 0, 30), ('CrowdAvoidance_TR1', 0, 25)],
    box=[(f, 0, 99) for f in ('Male1_bvh/Male1_B20_WalkWithBox', 'Male2_bvh/Male2_B20_WalkWithBox', 'Female1_bvh/Female1_B20_WalkWithBox')],
    drunk=[('Drunk_FW', 0, 60), ('Drunk_TR1', 0, 30), ('Drunk_ID', 0, 15)], sad=[('Depressed_FW', 0, 45), ('Depressed_TR1', 0, 25), ('Depressed_ID', 0, 15)], pockets=[('HandsInPockets_FW', 0, 40), ('HandsInPockets_TR1', 0, 25), ('HandsInPockets_ID', 0, 15)], phone=[('OnPhoneRight_FW', 0, 35), ('OnPhoneRight_ID', 0, 12)],
    heavy=[('Heavyset_FW', 0, 40), ('Heavyset_ID', 0, 12)], rush=[('Rushed_FW', 0, 45), ('Rushed_TR1', 0, 30)], proud=[('Proud_FW', 0, 40), ('Proud_ID', 0, 7)], glad=[('Elated_FW', 0, 35), ('Elated_ID', 0, 8)], folded=[('ArmsFolded_ID', 0, 15)])
AHEAD = (10, 20, 30); FEAT = 27
def features(w):
    """What the search looks at: both feet, how they move, how the pelvis moves, where the way leads and where one looks, a third, two thirds and a whole second on. All seen from the root, in leg lengths."""
    n = w.n; leg = w.act.leg; X = [w.ank[:, 0], w.ank[:, 1], w.ankv[:, 0], w.ankv[:, 1], w.hipv]; i = np.arange(n); iy = yaw(-w.face)
    v0, v1 = w.root[-1] - w.root[-2], w.turn[-1] / 30
    for k in AHEAD:
        j = np.minimum(i + k, n - 1); over = (i + k - j)[:, None]; p = w.root[j] + v0 * over * (np.linalg.norm(v0) * 30 > .15) - w.root; q = rot(iy, np.stack([p[:, 0], 0 * p[:, 0], p[:, 1]], 1)); X.append(q[:, [0, 2]] / leg)
    for k in AHEAD: j = np.minimum(i + k, n - 1); d = w.face[j] - w.face; X.append(np.stack([np.sin(d), np.cos(d)], 1))
    return np.concatenate(X, 1)
MIRROR = np.array([3, 4, 5, 0, 1, 2, 9, 10, 11, 6, 7, 8, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26]); SIGN = np.array([-1, 1, 1] * 5 + [-1, 1] * 3 + [-1, 1] * 3)
def bake():
    B = BANKS(); names, first, R, H, V, D, X, ranges = [], [], [], [], [], [], [], []; at = 0
    for b, l in B.items():
        names.append(b); first.append(len(ranges)); t = 0
        for f, a_, b_ in l:
            _, w = load(f, a_, b_); ranges.append((at, w.n, len(names) - 1)); R.append(w.rot); H.append(w.hip); V.append(np.concatenate([w.vel, w.turn[:, None]], 1)); D.append(w.down[:, 0] + 2 * w.down[:, 1]); X.append(features(w)); at += w.n; t += w.n
        print(f'{b:8s} {len(l):3d} takes {t/30:5.0f} s')
    # the moods were acted for a camera far away: their backs and heads are drawn part of the way back to how people really stand
    tone = dict(sad=.40, drunk=.70, heavy=.75, proud=.55, glad=.65, pockets=.75, rush=.60, phone=.8, folded=.8); of = lambda b: np.concatenate([r for r, g in zip(R, ranges) if names[g[2]] == b]); calm = of('easy')
    for b, k in tone.items():
        T = of(b)
        for j in range(1, 6): m0, m1 = mean(calm[:, j], np.ones(len(calm))), mean(T[:, j], np.ones(len(T))); d = mul(m0[None], inv(m1[None])); d = d * np.sign(d[:, 3:]); d = d * (1 - k) + np.array([0, 0, 0, 1.]) * k; d /= np.linalg.norm(d); print('   ', b, NAME[j], 'straightened by %.0f degrees' % np.degrees(2 * np.arccos(min(1, d[0, 3])))) if j in (1, 5) else 0; [r.__setitem__((slice(None), j), mul(np.tile(d, (len(r), 1)), r[:, j])) for r, g in zip(R, ranges) if names[g[2]] == b]
    R, H, V, D, X = (np.concatenate(q) for q in (R, H, V, D, X)); base = np.concatenate([np.arange(a_, a_ + n) for a_, n, b in ranges if names[b] in ('man', 'woman', 'easy')]); mu = X[base].mean(0); mu[[0, 3]] = 0; sd = X[base].std(0)
    sc = np.array([sd[k].mean() for k in ([0, 1, 2],) * 3 + ([3, 4, 5],) * 3 + ([6, 7, 8],) * 3 + ([9, 10, 11],) * 3 + ([12, 13, 14],) * 3 + ([15, 16],) * 2 + ([17, 18],) * 2 + ([19, 20],) * 2 + ([21, 22],) * 2 + ([23, 24],) * 2 + ([25, 26],) * 2]); mu2 = (mu + mu[MIRROR] * SIGN) / 2; sc2 = (sc + sc[MIRROR]) / 2
    q = np.clip(R * np.sign(R[..., 3:] + 1e-12), -1, 1)
    with open(OUT, 'wb') as o:
        o.write(struct.pack('<4s5i', b'DSW1', len(R), M, FEAT, len(names), len(ranges)))
        for n, k in zip(names, first): o.write(struct.pack('<12si', n.encode(), k))
        for r in ranges: o.write(struct.pack('<3i', *r))
        o.write(mu2.astype('<f4').tobytes()); o.write(sc2.astype('<f4').tobytes()); o.write((q * 32767).round().astype('<i2').tobytes()); o.write(H.astype('<f4').tobytes()); o.write(V.astype('<f4').tobytes()); o.write(D.astype('u1').tobytes()); o.write(np.clip((X - mu2) / sc2, -30, 30).astype('<f2').tobytes())
    print(len(R), 'frames', '%.0f s' % (len(R) / 30), os.path.getsize(OUT) // 1024, 'KB')

if __name__ == '__main__':
    if sys.argv[1] == 'bake': bake()
    if sys.argv[1] == 'look':
        import glob
        for d in ('Male1_bvh', 'Female1_bvh', 'Male2_bvh'):
            F_ = sorted(os.path.relpath(p, SRC0['accad'])[:-4] for p in glob.glob(SRC0['accad'] + d + '/*_[ABC]*.bvh')); pick = [f for f in F_ if any(k in f for k in ('Walk', 'Run', 'Stand', 'Step'))]; stand = [f for f in F_ if f.endswith('_Stand') and '_A' in f][0]; act = Actor('accad', pick, stand); print(d, 'leg %.3f ankle %.3f ball %.3f hip %.3f' % (act.leg, act.ankle, act.ball, act.hip))
            for f in F_:
                if not any(k in f for k in sys.argv[2:] or ('Walk', 'Step', 'Run', 'Stand')): continue
                w = Walk(act, f); sp = np.linalg.norm(w.vel, axis=1) * act.leg; print(f"  {f.split('/')[1]:34s} {w.n/30:4.1f}s speed {sp[2]:.2f} {np.percentile(sp,[10,50,90]).round(2)} {sp[-3]:.2f}  turned {np.degrees(w.face[-1]-w.face[0]):5.0f}  down {w.down.mean(0).round(2)}  hip {np.percentile(w.hip[:,1],[5,50,95]).round(3)}  foot slip {np.mean(np.linalg.norm(w.ankv[:,:,[0,2]],axis=2)[w.down])*act.leg if w.down.any() else 0:.2f}")
