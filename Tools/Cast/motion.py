"""Bakes every movement into Assets/DS/Resources/Cast/motion.bytes (read by Motions.cs): rotations on our skeleton at 30 frames a second.
Walking, sitting and talking come from the Universal Animation Library 1 and 2 (Quaternius, CC0). What it lacks is posed here with small moving targets and inverse kinematics.
  motion.py            bake        motion.py strip out.jpg [name ...]   stick figures to check by eye.     Axes from here on are Unity's: x right, y up, z ahead."""
import os, sys, json, struct, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mh
from mh import NAMES, IDX, PAR
HERE = os.path.dirname(os.path.abspath(__file__)); UAL = HERE + '/../dl/Cast/ual/'; OUT = HERE + '/../../Assets/DS/Resources/Cast/motion.bytes'; N = len(NAMES); FPS = 30; F = np.diag([-1., 1, 1]); FING = mh.FING
unit = lambda v: v / max(np.linalg.norm(v), 1e-9)

def m2q(M):
    m = M.reshape(-1, 3, 3); q = np.empty((len(m), 4)); t = np.trace(m, axis1=1, axis2=2); c = np.stack([m[:, 0, 0], m[:, 1, 1], m[:, 2, 2], t], 1).argmax(1)
    for i in range(3): k = c == i; j, l = (i + 1) % 3, (i + 2) % 3; a = m[k]; q[k, i] = 1 + a[:, i, i] - a[:, j, j] - a[:, l, l]; q[k, j] = a[:, j, i] + a[:, i, j]; q[k, l] = a[:, l, i] + a[:, i, l]; q[k, 3] = a[:, l, j] - a[:, j, l]
    k = c == 3; a = m[k]; q[k, 0] = a[:, 2, 1] - a[:, 1, 2]; q[k, 1] = a[:, 0, 2] - a[:, 2, 0]; q[k, 2] = a[:, 1, 0] - a[:, 0, 1]; q[k, 3] = 1 + t[k]; return (q / np.linalg.norm(q, axis=1, keepdims=True)).reshape(M.shape[:-2] + (4,))
def q2m(q): x, y, z, w = np.moveaxis(np.asarray(q, float), -1, 0); return np.stack([1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w), 2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w), 2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)], -1).reshape(np.shape(q)[:-1] + (3, 3))
def cont(q):
    for t in range(1, len(q)): q[t][(q[t] * q[t - 1]).sum(-1) < 0] *= -1
    return q
def rx(a): c, s = np.cos(np.radians(a)), np.sin(np.radians(a)); return np.array([[1, 0, 0], [0, c, -s], [0, s, c]])
def ry(a): c, s = np.cos(np.radians(a)), np.sin(np.radians(a)); return np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]])
def rz(a): c, s = np.cos(np.radians(a)), np.sin(np.radians(a)); return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]])
class Take:   # pos: hips above the ankle's rest, in leg lengths. rot: local rotations
    def __init__(s, pos, rot, foot=None): s.pos = pos; s.rot = rot; s.foot = foot
    n = property(lambda s: len(s.pos))

# ---------- the library ----------
def ual(path):
    b = open(path, 'rb').read(); n = struct.unpack('<I', b[12:16])[0]; j = json.loads(b[20:20 + n]); B = b[28 + n:]; ND = j['nodes']; par = {c: i for i, q in enumerate(ND) for c in q.get('children', [])}
    def acc(i): a = j['accessors'][i]; v = j['bufferViews'][a['bufferView']]; w = {'SCALAR': 1, 'VEC3': 3, 'VEC4': 4, 'MAT4': 16}[a['type']]; o = v.get('byteOffset', 0) + a.get('byteOffset', 0); return np.frombuffer(B, '<f4', a['count'] * w, o).reshape(-1, w) if w > 1 else np.frombuffer(B, '<f4', a['count'], o)
    nm = {q['name']: i for i, q in enumerate(ND)}; m = {}; old = 'DEF-hips' in nm; T = lambda a, b_: nm[a if old else b_]; m['hips'] = T('DEF-hips', 'pelvis')
    for a, x, y in (('spine', 'DEF-spine.001', 'spine_01'), ('chest', 'DEF-spine.002', 'spine_02'), ('upper', 'DEF-spine.003', 'spine_03'), ('neck', 'DEF-neck', 'neck_01'), ('head', 'DEF-head', 'Head')): m[a] = T(x, y)
    for s in 'LR':
        l = s.lower()
        for a, x, y in (('clav', 'shoulder', 'clavicle'), ('arm', 'upper_arm', 'upperarm'), ('fore', 'forearm', 'lowerarm'), ('hand', 'hand', 'hand'), ('thigh', 'thigh', 'thigh'), ('shin', 'shin', 'calf'), ('foot', 'foot', 'foot'), ('toe', 'toe', 'ball')): m[a + s] = T(f'DEF-{x}.{s}', f'{y}_{l}')
        for a, x, y in (('thumb', 'thumb', 'thumb'), ('index', 'f_index', 'index'), ('mid', 'f_middle', 'middle'), ('ring', 'f_ring', 'ring'), ('pinky', 'f_pinky', 'pinky')):
            for i in (1, 2, 3): m[f'{a}{i}{s}'] = T(f'DEF-{x}.0{i}.{s}', f'{y}_0{i}_{l}')
    def world(anim, times):
        n = len(times); L = {}
        for i, q in enumerate(ND): L[i] = [np.tile(q.get('translation', [0, 0, 0]), (n, 1)).astype(float), np.tile(q.get('rotation', [0, 0, 0, 1]), (n, 1)).astype(float), np.tile(q.get('scale', [1, 1, 1]), (n, 1)).astype(float)]
        if anim is not None:
            for c in anim['channels']:
                s = anim['samplers'][c['sampler']]; t = acc(s['input']); v = acc(s['output']).astype(float); i = c['target']['node']; p = c['target']['path']
                if s.get('interpolation') == 'CUBICSPLINE': v = v.reshape(len(t), 3, -1)[:, 1]
                if p == 'rotation': v = cont(v.copy())
                k = {'translation': 0, 'rotation': 1, 'scale': 2}.get(p)
                if k is not None: L[i][k] = np.stack([np.interp(times, t, v[:, d]) for d in range(v.shape[1])], 1)
        G = {}
        def g(i):
            if i in G: return G[i]
            t, r, s = L[i]; R = q2m(r / np.linalg.norm(r, axis=1, keepdims=True)); M = R * s[:, None, :]
            if i in par: PR, PT = g(par[i]); G[i] = (PR @ M, PT + np.einsum('tij,tj->ti', PR, t))
            else: G[i] = (M, t)
            return G[i]
        R, P = {}, {}
        for a, i in m.items(): M, t = g(i); u, _, v = np.linalg.svd(M); R[a] = u @ v; P[a] = t
        return R, P
    A = {a['name']: a for a in j['animations']}; R0, P0 = world(A['A_TPose'], np.array([0.])); P = np.zeros((N, 3))
    for a in m: P[IDX[a]] = P0[a][0]
    for s in 'LR': P[IDX['armT' + s]] = P[IDX['arm' + s]]; P[IDX['foreT' + s]] = P[IDX['fore' + s]]
    tail = {f'{f}3{s}': 2 * P[IDX[f'{f}3{s}']] - P[IDX[f'{f}2{s}']] for f in FING for s in 'LR'}; Q = mh.bindrot(P, tail); L0 = np.linalg.norm(P[IDX['thighL']] - P[IDX['shinL']]) + np.linalg.norm(P[IDX['shinL']] - P[IDX['footL']]); ho = P[IDX['hips']][1] - P[IDX['thighL']][1]; ank = P[IDX['footL']][1]
    def take(name, a=0, b=None):
        an = A[name]; dur = max(acc(s['input']).max() for s in an['samplers']); b = dur if b is None else b; t = np.arange(a, b + 1e-4, 1 / FPS); R, PP = world(an, t); D = np.tile(np.eye(3), (len(t), N, 1, 1))
        for x in m: D[:, IDX[x]] = F @ (R[x] @ R0[x][0].T @ Q[IDX[x]]) @ F
        for s in 'LR': D[:, IDX['armT' + s]] = D[:, IDX['arm' + s]]; D[:, IDX['foreT' + s]] = D[:, IDX['fore' + s]]
        for x in ('jaw', 'eyeL', 'eyeR'): D[:, IDX[x]] = D[:, IDX['head']]
        L = np.stack([D[:, i] if PAR[i] < 0 else np.swapaxes(D[:, PAR[i]], -1, -2) @ D[:, i] for i in range(N)], 1); p = PP['hips'] * [-1, 1, 1]; p = (p - [0, ank + ho, 0]) / L0; return Take(p, cont(m2q(L)))
    return take

# ---------- an average adult to pose and to measure on ----------
O = np.zeros((N, 3)); _f = lambda n, x, y, z: O.__setitem__(IDX[n], (x, y, z))
_f('spine', 0, .10, 0); _f('chest', 0, .12, 0); _f('upper', 0, .13, -.01); _f('neck', 0, .18, 0); _f('head', 0, .10, .02); _f('jaw', 0, .02, .02); _f('eyeL', -.03, .07, .07); _f('eyeR', .03, .07, .07)
for s, x in (('L', -1), ('R', 1)):
    _f('clav' + s, .03 * x, .12, .01); _f('arm' + s, .14 * x, 0, -.02); _f('armT' + s, .14 * x, 0, -.02); _f('fore' + s, .28 * x, 0, 0); _f('foreT' + s, .13 * x, 0, 0); _f('hand' + s, .26 * x, 0, 0)
    for k, g in enumerate(('index', 'mid', 'ring', 'pinky')): _f(f'{g}1{s}', .09 * x, 0, .03 - .02 * k); _f(f'{g}2{s}', .035 * x, 0, 0); _f(f'{g}3{s}', .025 * x, 0, 0)
    _f(f'thumb1{s}', .025 * x, -.015, .03); _f(f'thumb2{s}', .035 * x, -.015, .015); _f(f'thumb3{s}', .03 * x, 0, 0); _f('thigh' + s, .095 * x, -.045, 0); _f('shin' + s, 0, -.425, 0); _f('foot' + s, 0, -.425, -.02); _f('toe' + s, 0, -.055, .13)
LEG, FOOTH, HIPOFF = .85, .085, .045
def world(t):
    G = np.zeros((t.n, N, 3, 3)); P = np.zeros((t.n, N, 3)); L = q2m(t.rot)
    for i in range(N):
        if PAR[i] < 0: G[:, i] = L[:, i]; P[:, i] = t.pos * LEG + [0, FOOTH + HIPOFF, 0]
        else: G[:, i] = G[:, PAR[i]] @ L[:, i]; P[:, i] = P[:, PAR[i]] + np.einsum('tij,j->ti', G[:, PAR[i]], O[i])
    return P, G
def bones2(a, goal, la, lb, pole):
    d = goal - a; D = np.clip(np.linalg.norm(d), abs(la - lb) + .01, (la + lb) * .998); d = unit(d); p = unit(pole - d * (pole @ d)); x = (la * la - lb * lb + D * D) / (2 * D); y = np.sqrt(max(la * la - x * x, 0)); e = a + d * x + p * y; return unit(e - a), unit(a + d * D - e), p
def frame(x, y): return np.stack([x, y, np.cross(x, y)], 1)

def solve(p):
    """One frame from a description. hips: point; tilt: pelvis turn (3x3); spine/neck: bend, turn, lean in degrees; handL/R: dict(at, fingers, palm, elbow, grip); footL/R: dict(at, knee, turn, tip)."""
    R = [np.eye(3)] * N; P = np.zeros((N, 3)); set_ = lambda n, m: R.__setitem__(IDX[n], m); R[0] = p.get('tilt', np.eye(3)); P[0] = np.array(p['hips'], float)
    def go(n): i = IDX[n]; P[i] = P[PAR[i]] + R[PAR[i]] @ O[i]
    b, t, l = p.get('spine', (0, 0, 0)); E = ry(t / 3) @ rx(b / 3) @ rz(l / 3)
    for n in ('spine', 'chest', 'upper'): go(n); set_(n, R[PAR[IDX[n]]] @ E)
    b, t, l = p.get('neck', (0, 0, 0)); E = ry(t / 2) @ rx(b / 2) @ rz(l / 2)
    for n in ('neck', 'head'): go(n); set_(n, R[PAR[IDX[n]]] @ E)
    for n in ('jaw', 'eyeL', 'eyeR'): go(n); set_(n, R[IDX['head']])
    for s, sx in (('L', -1.), ('R', 1.)):
        U = R[IDX['upper']]; h = p.get('hand' + s) or {}; go('clav' + s); set_('clav' + s, U @ rz(h.get('shrug', 0) * sx)); go('arm' + s); go('armT' + s); a = P[IDX['arm' + s]]
        goal = np.array(h['at'], float) if 'at' in h else a + U @ np.array([.10 * sx, -.50, .06]); 
        if h.get('rel') == 'chest': goal = P[IDX['upper']] + U @ goal
        pole = np.array(h.get('elbow', (.5 * sx, -.35, -.8)), float); pole = U @ pole if h.get('rel') == 'chest' or 'elbow' not in h else pole; u, f, _ = bones2(a, goal, .28, .26, pole); z = f - u * (f @ u); z = unit(z) if np.linalg.norm(z) > .02 else unit(np.cross(u, U @ np.array([0, -sx, 0]))); X = u * sx; y = np.cross(z, X); set_('arm' + s, frame(X, y)); set_('armT' + s, frame(X, y)); go('fore' + s); go('foreT' + s); Xf = f * sx; Rf = frame(Xf, y); set_('fore' + s, Rf); set_('foreT' + s, Rf); go('hand' + s)
        fd = np.array(h['fingers'], float) if 'fingers' in h else f; pm = np.array(h['palm'], float) if 'palm' in h else None
        if h.get('rel') == 'chest': fd = U @ fd if 'fingers' in h else fd; pm = U @ pm if pm is not None else None
        fd = unit(fd); H = frame(fd * sx, -unit(pm - fd * (pm @ fd))) if pm is not None else frame(fd * sx, unit(y - fd * (y @ fd))); set_('hand' + s, H); g = h.get('grip', .25)
        for k, n in enumerate(FING):
            c = np.broadcast_to(g, 5)[k] if np.ndim(g) else g
            for i in (1, 2, 3):
                go(f'{n}{i}{s}'); par = R[PAR[IDX[f'{n}{i}{s}']]]; set_(f'{n}{i}{s}', par @ (rz(-sx * c * (75, 95, 60)[i - 1]) if k else ry(-sx * c * 24) @ rz(-sx * c * (14, 26, 34)[i - 1])))
        f = p.get('foot' + s) or {}; T = R[0]; go('thigh' + s); a = P[IDX['thigh' + s]]; goal = np.array(f.get('at', (.10 * sx, FOOTH, -.01)), float); d, e, k = bones2(a, goal, .425, .4255, np.array(f.get('knee', (.12 * sx, .0, 1)), float)); x = unit(np.cross(-d, k)); set_('thigh' + s, np.stack([x, -d, np.cross(x, -d)], 1)); go('shin' + s); x2 = unit(x - e * (x @ e)); set_('shin' + s, np.stack([x2, -e, np.cross(x2, -e)], 1)); go('foot' + s); set_('foot' + s, ry(f.get('turn', 9 * sx)) @ rx(f.get('tip', 0))); go('toe' + s); set_('toe' + s, R[IDX['foot' + s]] @ rx(-f.get('tip', 0) * .6 if f.get('tip', 0) > 0 else 0))
    G = np.array(R); L = np.array([G[i] if PAR[i] < 0 else G[PAR[i]].T @ G[i] for i in range(N)]); return (P[0] - [0, FOOTH + HIPOFF, 0]) / LEG, L
def film(sec, fn):
    n = int(sec * FPS); q = [solve(fn(i / n, i / FPS)) for i in range(n)]; return Take(np.array([a for a, _ in q]), cont(m2q(np.array([b for _, b in q]))))
W = lambda t, k=1, p=0.: np.sin((t * k + p) * 2 * np.pi)      # loops when k is whole
def bump(t, a, b, s=.06): e = lambda x: x * x * (3 - 2 * x); return e(np.clip((t - a) / s, 0, 1)) * e(np.clip((b - t) / s, 0, 1))
def mix(a, b, k): return np.array(a, float) * (1 - k) + np.array(b, float) * k

# ---------- poses made here ----------
STAND = .996 * LEG + FOOTH + HIPOFF - .012; SIT = .50
def stand(t, sway=.012, w=.6): return dict(hips=(sway * W(t) + .012 * w, STAND - .010 + .002 * W(t, 2), 0), spine=(3 + W(t, 2) * .8, 2 * W(t, 1, .3), -1.5 * w), neck=(4 + 1.5 * W(t, 1, .1), 5 * W(t, 1, .55), 0), footL=dict(at=(-.12, FOOTH, .03), turn=-16), footR=dict(at=(.10, FOOTH, -.03), turn=10))
def seat(t, h=SIT, feet=.40, wide=.11, back=8): return dict(hips=(0, h, 0), tilt=rx(-back), spine=(back + 6 + W(t, 2) * .7, 1.5 * W(t), 0), neck=(6 + 1.5 * W(t, 1, .2), 5 * W(t, 1, .6), 0), footL=dict(at=(-wide - .02, FOOTH, feet), knee=(-.15, 1, .6), turn=-10), footR=dict(at=(wide, FOOTH, feet - .05), knee=(.15, 1, .6), turn=12))
C = {}
def clip(sec, loop=True):
    def d(f): C[f.__name__] = (sec, loop, f); return f
    return d
PH = dict(rel='chest', at=(.085, -.10, .30), fingers=(-.25, .62, .62), palm=(-.15, .55, -.80), elbow=(.35, -1, -.1), grip=(.5, .30, .32, .38, .45))
@clip(8)
def phone(t, s): p = stand(t); p['handR'] = dict(PH, grip=(.35 + .25 * max(0, W(t, 9)), .30, .32, .38, .45)); p['neck'] = (27 + 2 * W(t), 3 * W(t, 1, .4), 3); p['handL'] = dict(at=(-.235, .86, .05), palm=(1, 0, -.2), fingers=(0, -1, .15), grip=.35); return p
@clip(8)
def pockets(t, s): p = stand(t, .018); [p.__setitem__('hand' + k, dict(at=(.205 * x, .955, .035), fingers=(-.25 * x, -1, .22), palm=(-x, 0, -.1), elbow=(.8 * x, 0, -.7), grip=(.1, .15, .15, .2, .2), shrug=4)) for k, x in (('L', -1), ('R', 1))]; return p
@clip(8)
def guard(t, s): p = stand(t, .008, .1); p['footL'] = dict(at=(-.17, FOOTH, 0), turn=-14); p['footR'] = dict(at=(.17, FOOTH, 0), turn=14); p['handR'] = dict(at=(.035, .93, .185), fingers=(-.75, -.6, .1), palm=(0, -.2, -1), grip=.35); p['handL'] = dict(at=(-.035, .94, .205), fingers=(.75, -.6, .05), palm=(0, -.2, -1), grip=.3); p['neck'] = (1, 22 * W(t), 0); return p
@clip(8)
def lean(t, s): p = dict(hips=(0, STAND - .045, -.10), tilt=rx(-9), spine=(6 + W(t, 2) * .7, 2 * W(t), 0), neck=(9, 7 * W(t, 1, .3), 2), footL=dict(at=(-.09, FOOTH, .17), turn=-12), footR=dict(at=(.10, .40, -.155), knee=(.1, .2, 1), turn=6, tip=58)); [p.__setitem__('hand' + k, dict(at=(.205 * x, .93, -.02), fingers=(-.25 * x, -1, .22), palm=(-x, 0, -.1), elbow=(.8 * x, 0, -.5), grip=.15)) for k, x in (('L', -1), ('R', 1))]; return p
@clip(8)
def smoke(t, s): p = stand(t, .016); k = bump(t, .30, .52, .09); at = mix((.235, .97, .16), (.045, 1.555, .165), k); p['handR'] = dict(at=at, fingers=mix((-.2, -.5, .8), (-.55, .80, -.1), k), palm=mix((-1, 0, -.1), (-.3, .1, -1), k), elbow=(.6, -.8, -.2), grip=(.35, .12, .12, .55, .6)); p['neck'] = (3 - 10 * bump(t, .56, .72, .06), 8 * W(t, 1, .6), 0); p['handL'] = dict(at=(-.205, .955, .035), fingers=(.25, -1, .22), palm=(1, 0, -.1), elbow=(-.8, 0, -.7), grip=.15); return p
@clip(8)
def drink(t, s): p = stand(t, .014); k = bump(t, .36, .56, .10); at = mix((.17, 1.12, .27), (.045, 1.50, .175), k); p['handR'] = dict(at=at, fingers=mix((-.8, .1, .55), (-.75, .35, .5), k), palm=mix((-.5, 0, -.85), (-.45, -.1, -.85), k), elbow=(.6, -.8, -.1), grip=(.45, .5, .5, .52, .55)); p['neck'] = (3 - 17 * bump(t, .42, .54, .06), 6 * W(t, 1, .1), 0); return p
@clip(6)
def hold(t, s): p = stand(t, .012); p['handR'] = dict(at=(.17, 1.12 + .006 * W(t, 2), .27), fingers=(-.8, .1, .55), palm=(-.5, 0, -.85), elbow=(.6, -.8, -.1), grip=(.45, .5, .5, .52, .55)); return p
@clip(6)
def desk(t, s): p = stand(t, .02); p['spine'] = (14, 5 * W(t), 0); p['neck'] = (22 - 16 * bump(t, .62, .95, .08), 10 * W(t, 1, .2), 0); p['handR'] = dict(at=(.17 + .07 * W(t, 2, .1), 1.005 + .008 * W(t, 6), .40 + .035 * W(t, 3)), fingers=(-.12, -.25, 1), palm=(0, -1, -.1), grip=.22); p['handL'] = dict(at=(-.20 + .05 * W(t, 1, .4), 1.005 + .006 * W(t, 5), .37), fingers=(.12, -.25, 1), palm=(0, -1, -.1), grip=.2); return p
@clip(4)
def wash(t, s): p = stand(t, .006, .1); p['spine'] = (22, 0, 0); p['neck'] = (26, 0, 0); a = W(t, 6); p['handR'] = dict(at=(.045 + .015 * a, 1.03 + .012 * W(t, 6, .25), .40 + .02 * a), fingers=(-.45, -.35, .8), palm=(-.9, -.2, -.3), grip=.25); p['handL'] = dict(at=(-.045 + .015 * a, 1.02 - .012 * W(t, 6, .25), .40 - .02 * a), fingers=(.45, -.35, .8), palm=(.9, -.1, -.3), grip=.25); return p
@clip(2)
def coil(t, s): p = stand(t, .012); a = t * 2 * np.pi; p['spine'] = (8, 5 * W(t), 0); p['neck'] = (24, -4, 0); p['handL'] = dict(at=(-.13, 1.10, .27), fingers=(.55, .2, .7), palm=(.2, .9, -.2), elbow=(-.6, -.8, 0), grip=(.3, .5, .5, .5, .5)); p['handR'] = dict(at=(.10 + .13 * np.cos(a), 1.10 + .16 * np.sin(a), .29 + .05 * np.sin(a)), fingers=(-.75, -.1, .6), palm=(-.4, -.5, -.6), elbow=(.8, -.6, 0), grip=.55); return p
@clip(4)
def case(t, s): p = stand(t, .004, 0); p['spine'] = (-5, 0, 0); p['neck'] = (6, 0, 0); [p.__setitem__('hand' + k, dict(at=(.24 * x, .80, .20), fingers=(-.15 * x, -.75, .6), palm=(-1 * x, .2, -.1), elbow=(.5 * x, 0, -.9), grip=.75, shrug=-3)) for k, x in (('L', -1), ('R', 1))]; return p
@clip(4)
def sell(t, s): p = stand(t, .015); p['spine'] = (7, 7 * W(t), 0); p['neck'] = (8, 12 * W(t, 1, .1), 3 * W(t)); k = bump(t, .15, .60, .10); p['handR'] = dict(at=mix((.18, 1.0, .30), (.24, 1.12, .52), k), fingers=mix((-.3, -.2, .9), (-.05, .15, 1), k), palm=mix((0, -1, 0), (-.5, .8, 0), k), grip=.25); p['handL'] = dict(at=(-.20, 1.0, .30), fingers=(.25, -.25, .9), palm=(0, -1, 0), grip=.2); return p
# sitting
@clip(8)
def sitlap(t, s): p = seat(t); p['spine'] = (22, 0, 0); p['neck'] = (16 + 2 * W(t), 3 * W(t, 1, .3), 0); p['handR'] = dict(at=(.095 + .012 * W(t, 5), .775 + .004 * W(t, 13), .40), fingers=(-.18, -.15, 1), palm=(0, -1, 0), elbow=(.8, -.5, -.4), grip=(.2, .22 + .08 * W(t, 11), .22 + .08 * W(t, 13), .22, .22)); p['handL'] = dict(at=(-.095 + .010 * W(t, 4), .775 + .004 * W(t, 11), .40), fingers=(.18, -.15, 1), palm=(0, -1, 0), elbow=(-.8, -.5, -.4), grip=(.2, .22 + .08 * W(t, 12), .22 + .08 * W(t, 9), .22, .22)); return p
@clip(8)
def siteat(t, s):
    p = seat(t); k = max(bump(t, .12, .30, .08), bump(t, .60, .78, .08)); p['spine'] = (18 + 7 * k, 0, 0); p['neck'] = (22 - 10 * k, 6 * W(t, 1, .4), 0); H = STAND - SIT
    p['handR'] = dict(at=mix((.13, .80, .38), (.035, 1.115, .235), k), fingers=mix((-.35, -.45, .8), (-.75, .35, -.1), k), palm=mix((-.5, -.8, 0), (-.1, -.1, -1), k), elbow=(.9, -.4, -.2), grip=(.5, .5, .55, .6, .6)); p['handL'] = dict(at=(-.17, .775, .33), fingers=(.5, -.1, .8), palm=(0, -1, 0), elbow=(-.9, -.4, -.3), grip=.3); return p
@clip(8)
def sitphone(t, s): p = seat(t, back=14); p['spine'] = (26, 0, 0); p['neck'] = (24 + 2 * W(t), 2 * W(t, 1, .4), 2); p['handR'] = dict(PH, at=(.065, -.17, .27), grip=(.35 + .25 * max(0, W(t, 9)), .30, .32, .38, .45)); p['handL'] = dict(at=(-.12, .60, .27), fingers=(.5, -.15, .8), palm=(0, -1, 0), grip=.25); return p
@clip(8)
def sitback(t, s): p = seat(t, .47, .52, .17, 20); p['spine'] = (12, 3 * W(t), 0); p['neck'] = (10, 9 * W(t, 1, .2), 3); p['handR'] = dict(at=(.17, .57, .30), fingers=(-.3, -.3, .9), palm=(0, -1, 0), grip=.3); p['handL'] = dict(at=(-.18, .57, .28), fingers=(.3, -.3, .9), palm=(0, -1, 0), grip=.25); return p
@clip(8)
def stool(t, s): p = seat(t, .79, .30, .13, 4); p['footL'] = dict(at=(-.15, .33, .27), knee=(-.3, .6, 1), turn=-18, tip=12); p['footR'] = dict(at=(.13, .33, .25), knee=(.3, .6, 1), turn=16, tip=12); p['spine'] = (14, 3 * W(t), 0); p['handR'] = dict(at=(.14, .90, .27), fingers=(-.4, -.3, .85), palm=(0, -1, 0), grip=.3); p['handL'] = dict(at=(-.14, .89, .26), fingers=(.4, -.3, .85), palm=(0, -1, 0), grip=.3); return p
@clip(6)
def drive(t, s): p = seat(t, .50, .50, .12, 10); p['neck'] = (4, 9 * W(t), 0); [p.__setitem__('hand' + k, dict(at=(.19 * x, 1.0 + .012 * x * W(t, 2), .46), fingers=(-.3 * x, .5, .8), palm=(-.8 * x, -.4, .3), elbow=(.8 * x, -.8, 0), grip=.65)) for k, x in (('L', -1), ('R', 1))]; return p
# lying: head at -z, feet at +z, back on y = 0
def flat(t, roll=0): return dict(hips=(0, .115, 0), tilt=ry(180) @ rx(-90) @ ry(180) @ ry(roll))
@clip(8)
def lie(t, s): b = W(t, 2) * .6; p = dict(hips=(0, .115, 0), tilt=rx(-90), spine=(2 + b, 0, 0), neck=(18, 4 * W(t), 0), footL=dict(at=(-.10, .10, .86), knee=(-.3, 1, 0), turn=0, tip=-62), footR=dict(at=(.12, .10, .84), knee=(.3, 1, 0), turn=0, tip=-58), handR=dict(at=(.05, .235 + .003 * b, -.16), fingers=(-.9, .05, .2), palm=(0, -1, 0), elbow=(.9, -.4, 0), grip=.25), handL=dict(at=(-.27, .06, .08), fingers=(-.05, 0, 1), palm=(.2, -1, 0), elbow=(-.8, -.6, 0), grip=.3)); return p
@clip(8)
def lieph(t, s): p = lie(t, s); p['neck'] = (30, 0, 0); p['handR'] = dict(at=(.05, .47, -.30), fingers=(-.45, .72, -.35), palm=(-.1, -.15, -1), elbow=(.9, -.3, .3), grip=(.35 + .25 * max(0, W(t, 9)), .3, .32, .38, .45)); return p
@clip(8)
def sleep(t, s): b = W(t, 2); T = ry(0) @ rx(-90) @ ry(-72); p = dict(hips=(0, .165, 0), tilt=T, spine=(24 + b * .9, 0, 0), neck=(16, 0, 9), footL=dict(at=(.34, .10, .56), knee=(1, .1, -.1), turn=80, tip=-10), footR=dict(at=(.26, .07, .62), knee=(1, 0, -.1), turn=80, tip=-10), handL=dict(at=(.38, .075, -.34), fingers=(.6, -.1, -.6), palm=(0, -1, 0), elbow=(.5, .5, .5), grip=.35), handR=dict(at=(.30, .06, -.52), fingers=(-.2, 0, -1), palm=(0, 1, 0), elbow=(.9, -.3, .5), grip=.35)); return p
# the band
def rock(t, dip=.045, wide=.21, k=4): p = dict(hips=(.012 * W(t), STAND - dip - .012 * abs(W(t, k / 2)), 0), spine=(9 + 3 * W(t, k, .25), 4 * W(t), 0), neck=(12 + 8 * W(t, k, .25), 7 * W(t, 1, .2), 0), footL=dict(at=(-wide, FOOTH, .10), knee=(-.3, 0, 1), turn=-20), footR=dict(at=(wide - .03, FOOTH, -.10), knee=(.3, 0, 1), turn=22)); return p
@clip(4)
def guitar(t, s): p = rock(t); n = .05 * np.sign(W(t)) * bump(abs((t * 2) % 1 - .5) * 2, .1, 1.1, .3); st = W(t, 16); p['handL'] = dict(at=(-.40 - n, 1.13 + n * .5, .235), fingers=(.35, .85, -.15), palm=(.35, .05, -1), elbow=(-.35, -1, .1), grip=(.3, .42 + .1 * W(t, 8), .45, .42 + .1 * W(t, 8, .4), .5)); p['handR'] = dict(at=(.12, 1.005 + .035 * st, .245), fingers=(-.85, -.45, .15), palm=(0, .1, -1), elbow=(.95, .15, -.2), grip=(.5, .55, .5, .5, .5)); return p
@clip(4)
def bass(t, s): p = rock(t, .06, .24); p['handL'] = dict(at=(-.47 - .04 * np.sign(W(t, 1, .1)), 1.10, .235), fingers=(.35, .85, -.15), palm=(.35, .05, -1), elbow=(-.35, -1, .1), grip=.45); a = W(t, 8); p['handR'] = dict(at=(.10, .955, .25), fingers=(-.45, -.88, .1), palm=(-.1, 0, -1), elbow=(.95, .15, -.2), grip=(.2, .30 + .14 * a, .30 - .14 * a, .4, .4)); return p
@clip(2)
def drums(t, s):
    p = seat(t, .56, .38, .19, 2); u = lambda x: max(0, W(t, 4, x)) ** .6; b2 = bump(t % .5 * 2, .42, .66, .10); p['spine'] = (13 + 3 * W(t, 4, .25), 5 * W(t, 1), 0); p['neck'] = (12 + 7 * W(t, 4, .25), 9 * W(t, 1, .2), 0)
    p['handR'] = dict(at=(.02 - .02 * W(t), .98 + .13 * u(0), .44), fingers=(-.25, -.15 + .75 * u(0), 1), palm=(-.35, -1, 0), elbow=(.9, -.2, -.2), grip=.72); p['handL'] = dict(at=(-.16, .82 + .30 * b2, .36 + .02 * b2), fingers=(.35, -.10 + 1.0 * b2, 1), palm=(.35, -1, 0), elbow=(-.9, -.4, -.2), grip=.72); k = max(0, W(t, 4, .5)); p['footR'] = dict(at=(.19, FOOTH + .02 + .02 * k, .44), knee=(.4, 1, .6), turn=18, tip=-14 * k); p['footL'] = dict(at=(-.24, FOOTH + .02, .40), knee=(-.4, 1, .6), turn=-22, tip=-8 * max(0, W(t, 4))); return p
@clip(8)
def sing(t, s): p = rock(t, .04, .20, 8); p['neck'] = (-5 + 5 * W(t, 4, .25), 8 * W(t, 1, .3), 0); p['handR'] = dict(rel='chest', at=(.035, .20, .205), fingers=(-.75, .40, .35), palm=(-.25, -.15, -1), elbow=(.8, -.7, .1), grip=(.45, .62, .64, .64, .64)); k = bump(t, .45, .85, .12); p['handL'] = dict(at=mix((-.30, .95, .12), (-.36, 1.30, .42), k), fingers=mix((0, -1, .3), (-.1, .4, 1), k), palm=mix((1, 0, 0), (.6, .6, -.2), k), grip=.25); return p
@clip(8)
def scream(t, s): p = sing(t, s); p['hips'] = (0, STAND - .14, -.03); p['spine'] = (30 + 4 * W(t, 8), 6 * W(t), 0); p['neck'] = (-14, 6 * W(t, 2), 0); return p
@clip(2)
def bang(t, s): a = W(t, 2); p = rock(t, .07, .23); p['spine'] = (26 + 16 * a, 0, 0); p['neck'] = (22 + 34 * W(t, 2, -.08), 0, 0); return p
# the crowd: arms loose
@clip(2)
def nod(t, s): p = stand(t, .015); p['neck'] = (8 + 11 * W(t, 4), 4 * W(t), 0); p['hips'] = (.015 * W(t), STAND - .018 - .010 * W(t, 4), 0); return p
@clip(2)
def bop(t, s): p = rock(t, .05, .17); p['handR'] = dict(at=(.22, 1.08 + .04 * W(t, 4), .24), fingers=(-.2, .6, .7), palm=(-1, 0, 0), grip=.6); p['handL'] = dict(at=(-.24, 1.0 + .03 * W(t, 4), .20), fingers=(.2, .2, .9), palm=(1, 0, 0), grip=.6); return p
@clip(2)
def jump(t, s):
    f = (t * 4) % 1; air = max(0, np.sin(f * np.pi * 1.35)) if f < .74 else 0; low = .085 * bump(f, .72, 1.2, .14) + .05 * max(0, 1 - f * 8); y = air * .17; p = rock(t, .03 + low, .13); p['hips'] = (0, STAND - .03 - low + y, 0); tip = 34 * min(1, air * 2); p['footL'] = dict(at=(-.13, FOOTH + y * .92 + .05 * min(1, air * 2), -.02 * air), turn=-10, tip=tip); p['footR'] = dict(at=(.12, FOOTH + y * .88 + .05 * min(1, air * 2), .02), turn=10, tip=tip)
    p['handR'] = dict(at=(.20, 1.74 + .10 * air, .22), fingers=(-.05, 1, .15), palm=(0, .1, 1), elbow=(.8, 0, .4), grip=.75, shrug=12); p['handL'] = dict(at=(-.26, 1.10 + .14 * air, .22), fingers=(.1, .6, .7), palm=(1, 0, 0), grip=.6); return p
@clip(4)
def hands(t, s): p = rock(t, .03, .16); [p.__setitem__('hand' + k, dict(at=(.24 * x + .07 * W(t, 2), 1.82 + .03 * W(t, 4), .16), fingers=(.10 * x, 1, .1), palm=(0, 0, 1), elbow=(.8 * x, 0, .3), grip=.12, shrug=14)) for k, x in (('L', -1), ('R', 1))]; return p
@clip(2)
def clap(t, s): a = abs(W(t, 3)); p = stand(t, .012); [p.__setitem__('hand' + k, dict(at=((.025 + .10 * a) * x, 1.24, .34), fingers=(-.25 * x, .75, .6), palm=(-x, .1, 0), elbow=(.8 * x, -.7, 0), grip=.12)) for k, x in (('L', -1), ('R', 1))]; return p
@clip(4)
def film_(t, s): p = nod(t, s); p['handR'] = dict(at=(.06, 1.66, .34), fingers=(-.2, .95, .1), palm=(0, 0, 1), elbow=(.8, -.4, .3), grip=.35); p['neck'] = (-6, 0, 0); return p

def contacts(t, speed):
    P, _ = world(t); o = np.zeros((t.n, 2))
    for k, s in enumerate('LR'):
        for j in ('foot', 'toe'): p = P[:, IDX[j + s]]; v = np.gradient(p, axis=0) * FPS; v[:, 2] += speed * LEG; o[:, k] = np.maximum(o[:, k], (p[:, 1] < (.125 if j == 'foot' else .060)) & (np.hypot(v[:, 0], v[:, 2]) < .35 + .22 * speed * LEG))
    return o
def pace(t):   # how fast an in-place walk would travel: the speed of whatever foot is down
    P, _ = world(t); v = []
    for s in 'LR': p = P[:, IDX['foot' + s]]; d = -np.gradient(p[:, 2]) * FPS; low = p[:, 1] < p[:, 1].min() + .022; v += list(d[low & (d > .15)])
    return float(np.median(v)) / LEG if v else 0.
FROM = dict(idle=(1, 'Idle_Loop', 1), talk=(1, 'Idle_Talking_Loop', 1), dance=(1, 'Dance_Loop', 1), fix=(1, 'Fixing_Kneeling', 1), use=(1, 'Interact', 0), jog=(1, 'Jog_Fwd_Loop', 1), pick=(1, 'PickUp_Table', 0), push=(1, 'Push_Loop', 1), sitin=(1, 'Sitting_Enter', 0), sit=(1, 'Sitting_Idle_Loop', 1), sittalk=(1, 'Sitting_Talking_Loop', 1), sitout=(1, 'Sitting_Exit', 0), walk=(1, 'Walk_Loop', 1), stroll=(1, 'Walk_Formal_Loop', 1), eat=(2, 'Consume', 0), fold=(2, 'Idle_FoldArms_Loop', 1), rail=(2, 'Idle_Rail_Loop', 1), call=(2, 'Idle_TalkingPhone_Loop', 1), rise=(2, 'LayToIdle', 0), carry=(2, 'Walk_Carry_Loop', 1), no=(2, 'Idle_No_Loop', 1), yes=(2, 'Yes', 0))
def everything():
    L = {1: ual(UAL + 'AnimationLibrary_Godot_Standard.glb'), 2: ual(UAL + 'UAL2_Standard.glb')}; out = []
    for n, (l, src, lp) in FROM.items():
        t = L[l](src)
        if lp: t = Take(t.pos[:-1], t.rot[:-1])
        sp = pace(t) if n in ('walk', 'stroll', 'jog', 'carry', 'push') else 0; out.append((n, lp, sp, t))
    for n, (sec, lp, f) in C.items(): out.append((n.rstrip('_'), int(lp), 0, film(sec, f)))
    return out
def bake():
    A = everything(); os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, 'wb') as f:
        f.write(struct.pack('<4sii', b'ZBMO', N, len(A)))
        for n, lp, sp, t in A: c = contacts(t, sp); f.write(struct.pack('<24siiff', n.encode(), t.n, lp, sp, 0)); f.write(np.concatenate([t.pos, (c[:, 0] + 2 * c[:, 1])[:, None]], 1).astype('<f4').tobytes()); f.write((np.clip(t.rot, -1, 1) * 32767).round().astype('<i2').tobytes())
    print(len(A), 'clips', os.path.getsize(OUT) // 1024, 'KB', ' '.join('%s %.2f' % (n, sp * LEG) for n, _, sp, _ in A if sp))
def strip(out, names, cols=6, S=150):
    from PIL import Image, ImageDraw
    A = [a for a in everything() if not names or a[0] in names]; per = 2; im = Image.new('RGB', (cols * S * per, -(-len(A) // per) * S), (24, 24, 28)); d = ImageDraw.Draw(im)
    for r, (n, lp, sp, t) in enumerate(A):
        P, _ = world(t); ox, oy = (r % per) * cols * S, r // per * S; d.text((ox + 3, oy + 3), n, fill='yellow')
        for c in range(cols):
            p = P[int(c * (t.n - 1) / (cols - 1))]; a = np.radians(0 if c < 2 else 70 if c < 4 else 35); q = np.stack([-p[:, 0] * np.cos(a) + p[:, 2] * np.sin(a), p[:, 1]], 1) * S * .47; X = lambda i: (ox + c * S + S / 2 + q[i, 0], oy + S - 8 - q[i, 1])
            for i in range(1, N):
                if NAMES[i][:3] in ('eye', 'jaw'): continue
                d.line([X(PAR[i]), X(i)], fill=(255, 120, 90) if NAMES[i][-1] == 'R' else (110, 170, 255) if NAMES[i][-1] == 'L' else (230, 230, 230), width=2)
            h = X(IDX['head']); d.ellipse([h[0] - 5, h[1] - 14, h[0] + 6, h[1] - 1], outline=(230, 230, 230))
    im.save(out, quality=88)
if __name__ == '__main__': strip(sys.argv[2], sys.argv[3:]) if sys.argv[1:2] == ['strip'] else bake()
