# A seven or eight string guitar as physics: one travelling wave per string, a pick, a palm, a pickup, then amp and cabinet.
import numpy as np, math
from numba import njit
from scipy.signal import resample_poly, butter, sosfilt, fftconvolve
SR = 48000


def loss(f, t1, th, fh=3000.):
    """Loop filter that lets the fundamental ring t1 seconds and fh ring th seconds."""
    g1 = 10 ** (-3 / (f * t1)); gh = 10 ** (-3 / (f * th)); r = min(gh / g1, .9999); w = 2 * math.pi * fh / SR; c = 1 - r * r; b = 2 * r * r * math.cos(w) - 2
    a = (-b - math.sqrt(max(b * b - 4 * c * c, 0))) / (2 * c); return min(g1, .99995), min(max(a, 0), .985)


@njit(cache=True, fastmath=True)
def _string(n, t0, t1, f0, vel, g, a, gl, slide, vib, beta, seed, kind, ap, m, out):
    """One string. Events are in order; the wave goes on from note to note, so a new pick lands on a string that still moves."""
    np.random.seed(seed); N = 8192; buf = np.zeros(N); w = 0; y1 = 0.; x = np.zeros((m, 2)); ne = len(t0); e = -1; ga = .0; aa = .8; f = f0[0]; ft = f; glide = 0.
    exl = 0; exn = 0; exv = 0.; lp = 0.; lpk = .5; nb = 0.; nb2 = 0.; dc = 0.; dp = 0.; tv = 0.; ena = 0.
    for i in range(n):
        while e + 1 < ne and i >= t0[e + 1]:                          # a new note
            e += 1; ga = g[e]; aa = a[e]; ft = f0[e]
            if slide[e] <= 0: f = ft
            if kind[e] != 3:                                          # 3: legato, no pick
                glide = gl[e] * vel[e]; exl = int(beta[e] * SR / ft); exl = max(exl, 6); exn = 0; exv = vel[e]; lpk = .35 + .45 * vel[e]
                k = .55 if ga > .9 else .25                           # the pick stops most of what was still moving
                for j in range(N): buf[j] *= k
            tv = 0.
        if e < 0: out[i] = 0; continue
        if i >= t1[e] and ga > .8: ga = .72; aa = max(aa, .6)         # let go
        nxt = t0[e + 1] if e + 1 < ne else n
        if nxt - i < 130 and kind[min(e + 1, ne - 1)] != 3: ga = min(ga, .9)   # the pick touches down
        if slide[e] > 0: f += (ft - f) * slide[e]
        tv += 1. / SR; glide *= .99982
        cur = f * (1 + glide) * (1 + vib[e] * math.sin(2 * math.pi * 5.4 * tv) * min(1., max(0., (tv - .18) * 4)))
        w0 = 2 * math.pi * cur / SR
        d = SR / cur
        pa = 1 - (2 / w0) * math.atan2(ap * math.sin(w0), 1 + ap * math.cos(w0)) if m > 0 else 0.
        pl = math.atan2(aa * math.sin(w0), 1 - aa * math.cos(w0)) / w0
        d -= m * pa + pl
        # excitation: the string is held by the pick, then released: a velocity pulse as long as the pick is far from the bridge, softened by its bevel
        s = 0.
        if exn < exl:
            s = exv
        if exn < exl + 40: exn += 1
        lp += (s - lp) * lpk; s = lp
        # read back
        ip = int(d); fr = d - ip; r0 = buf[(w - ip) & (N - 1)]; r1 = buf[(w - ip - 1) & (N - 1)]; rm = buf[(w - ip + 1) & (N - 1)]; r2 = buf[(w - ip - 2) & (N - 1)]
        v = r0 + fr * (.5 * (r1 - rm) + fr * (rm - 2.5 * r0 + 2 * r1 - .5 * r2 + fr * (.5 * (r2 - rm) + 1.5 * (r0 - r1))))
        for q in range(m):                                            # stiffness: high partials run ahead
            o = ap * v + x[q, 0] - ap * x[q, 1]; x[q, 0] = v; x[q, 1] = o; v = o
        y1 = (1 - aa) * v + aa * y1; v = ga * y1
        dc += (v - dc) * .0006; v = v - dc * .02
        buf[w & (N - 1)] = v + s * .5; out[i] = v + s * .5; w += 1


def render(events, n, tune, seed=0, B=.35, pick=.09, pos=.055, glide=.012, hum=1.5e-5):
    """events: (time s, string index from low, fret, velocity, length s, kind, extras). kind: 0 open, 1 palm, 2 dead, 3 legato, 4 harmonic. Returns the direct signal."""
    rng = np.random.default_rng(seed); mix = np.zeros(n)
    for s, base in enumerate(tune):
        ev = sorted([e for e in events if e[1] == s], key=lambda e: e[0])
        if not ev: continue
        t0 = np.array([max(0, int(e[0] * SR)) for e in ev]); t1 = np.array([int((e[0] + e[4]) * SR) for e in ev]); K = np.array([e[5] for e in ev]); fr = np.array([float(e[2]) for e in ev]); X = [e[6] if len(e) > 6 else {} for e in ev]
        f = base * 2 ** (fr / 12) * np.array([2 ** (rng.normal(0, 2.2) / 1200) for _ in ev]); V = np.array([e[3] for e in ev]) * (1 + rng.normal(0, .035, len(ev)))
        low = np.clip((110 - f) / 70, 0, 1); G = np.zeros(len(ev)); A = np.zeros(len(ev)); gl = glide * (.35 + low) * np.ones(len(ev))
        for i, k in enumerate(K):
            if k == 1: tm = X[i].get('tight', .5); T1, Th = .34 - .2 * tm, .030 - .012 * tm
            elif k == 2: T1, Th = .035, .012; f[i] *= rng.uniform(.99, 1.03); gl[i] = 0
            elif k == 4: T1, Th = 3.2, 2.2; f[i] = base * X[i].get('n', 5) * 1.0; gl[i] = 0
            else: T1, Th = 6.5 * (90 / max(f[i], 60)) ** .35 + 1.2, 1.5 * (100 / max(f[i], 60)) ** .55
            G[i], A[i] = loss(f[i], T1, Th)
        sl = np.array([x.get('slide', 0.) for x in X]); vb = np.array([x.get('vib', 0.) for x in X]); be = np.clip(pick * (1 + rng.normal(0, .12, len(ev))) * 2 ** (fr / 12), .04, .4)
        ap = -np.clip(B * (1 - s / max(len(tune) - 1, 1) * .75), 0, .8); o = np.zeros(n); _string(n, t0, t1, f, V, G, A, gl, sl, vb, be, seed * 31 + s, K, ap, 4, o)
        # the pickup hears the string at one point: a comb that depends on the note
        d = np.interp(np.arange(n), t0, 2 * pos * SR / f * 2 ** (fr / 12), left=60) if len(ev) > 1 else np.full(n, 2 * pos * SR / f[0]); ix = np.arange(n) - d; i0 = np.floor(ix).astype(int); q = ix - i0; i0 = np.clip(i0, 0, n - 2)
        o = o - .82 * (o[i0] * (1 - q) + o[i0 + 1] * q)
        # pick on winding: a short bright scrape just before each release, strongest on wound strings
        L = int(.009 * SR); env = np.exp(-np.arange(L) / (.0016 * SR)); wound = 1. if s < len(tune) - 3 else .35
        for i in range(len(ev)):
            if K[i] == 3: continue
            p = t0[i] - int(.0012 * SR); z = rng.normal(size=L) * env * V[i] * .085 * wound * (1.5 if K[i] in (1, 2) else 1.)
            if p > 0 and p + L < n: o[p:p + L] += z
        mix += o
    mix = sosfilt(butter(2, [28 / (SR / 2), .93], 'band', output='sos'), mix); return mix * .16 + rng.normal(size=n) * hum


@njit(cache=True, fastmath=True)
def _biq(x, b0, b1, b2, a1, a2):
    z1 = 0.; z2 = 0.
    for i in range(len(x)):
        v = x[i]; y = b0 * v + z1; z1 = b1 * v - a1 * y + z2; z2 = b2 * v - a2 * y; x[i] = y


def biq(x, kind, f, sr, q=.707, db=0.):
    A = 10 ** (db / 40); w = 2 * math.pi * f / sr; c = math.cos(w); al = math.sin(w) / (2 * q)
    if kind == 'lp': b = ((1 - c) / 2, 1 - c, (1 - c) / 2); a = (1 + al, -2 * c, 1 - al)
    elif kind == 'hp': b = ((1 + c) / 2, -(1 + c), (1 + c) / 2); a = (1 + al, -2 * c, 1 - al)
    elif kind == 'pk': b = (1 + al * A, -2 * c, 1 - al * A); a = (1 + al / A, -2 * c, 1 - al / A)
    elif kind == 'ls': s = 2 * math.sqrt(A) * al; b = (A * ((A + 1) - (A - 1) * c + s), 2 * A * ((A - 1) - (A + 1) * c), A * ((A + 1) - (A - 1) * c - s)); a = ((A + 1) + (A - 1) * c + s, -2 * ((A - 1) + (A + 1) * c), (A + 1) + (A - 1) * c - s)
    else: s = 2 * math.sqrt(A) * al; b = (A * ((A + 1) + (A - 1) * c + s), -2 * A * ((A - 1) + (A + 1) * c), A * ((A + 1) + (A - 1) * c - s)); a = ((A + 1) - (A - 1) * c + s, 2 * ((A - 1) - (A + 1) * c), (A + 1) - (A - 1) * c - s)
    _biq(x, b[0] / a[0], b[1] / a[0], b[2] / a[0], a[1] / a[0], a[2] / a[0]); return x


@njit(cache=True, fastmath=True)
def _tube(x, gain, bias, hp, lp, sag):
    """A triode: soft on one side, hard on the other, coupled to the next, with a bias that moves when it is hit hard."""
    c = 0.; l = 0.; s = 0.; o = math.tanh(bias)
    for i in range(len(x)):
        v = x[i] * gain; s += (abs(v) - s) * sag; b = bias - min(.35, s * .02); v = v + b
        y = math.tanh(v) if v < 0 else math.tanh(v * .82) * 1.08
        y -= o; l += (y - l) * lp; c += (l - c) * hp; x[i] = l - c


@njit(cache=True)
def _gate(x, key, on, off, att, rel, hold):
    e = 0.; g = 0.; op = False; h = 0
    for i in range(len(x)):
        a = abs(key[i]); e = max(a, e * .9988)
        if e > on: op = True; h = hold
        elif e < off:
            h -= 1
            if h <= 0: op = False
        g += ((1. if op else 0.) - g) * (att if op else rel); x[i] *= g


def cabinet(seed, bright=0., size=4096):
    """Impulse response of a closed 4x12 with a dynamic microphone near the edge of the dust cap.
    The curve follows published close-microphone responses of that kind of speaker; the fine ripple (cone break-up, box, floor) is drawn per seed, so left and right are two different speakers."""
    r = np.random.default_rng(seed); n = 16384; f = np.fft.rfftfreq(n, 1 / SR); f[0] = 1
    P = [(20, -34), (45, -17), (70, -5), (95, 1.5), (120, 3.2), (160, 1.2), (240, -1.5), (380, -4.2), (520, -3.8), (750, -1.5), (1100, 0), (1600, 2.2), (2100, 4.6), (2700, 5.6), (3300, 3.8), (3900, 3.2), (4600, 4.1), (5300, 1.2), (6100, -4), (7000, -10), (8500, -17.5), (11000, -28), (16000, -44), (24000, -60)]
    lf = np.log(f); db = np.interp(lf, [math.log(p[0]) for p in P], [p[1] for p in P])
    for _ in range(46): c = math.exp(r.uniform(math.log(350), math.log(9000))); wd = r.uniform(.012, .06); db += r.normal(0, 1.5 + .8 * (c > 1500)) * np.exp(-((lf - math.log(c)) / wd) ** 2)
    db += bright * np.interp(lf, [math.log(1200), math.log(3500), math.log(9000)], [0, 1, 1])
    m = 10 ** (db / 20); cep = np.fft.irfft(np.log(m)); cep[1:n // 2] *= 2; cep[n // 2 + 1:] = 0; h = np.fft.irfft(np.exp(np.fft.rfft(cep)))[:size]
    e = h.copy()
    for d, g in ((.00068, .10), (.0013, -.075), (.0021, .05), (.0047, .045), (.0093, .03)): k = int(d * SR * r.uniform(.92, 1.08)); e[k:] += h[:-k] * g
    e *= np.interp(np.arange(size), [0, size * .5, size], [1, .7, 0]); return e / np.sqrt((np.abs(np.fft.rfft(e, n)) ** 2)[(f > 200) & (f < 3000)].mean())


def amp(di, seed=0, drive=1., tight=1., bright=0., gate=True, low=0., os=8):
    """Overdrive pedal for tightness, four gain stages, tone stack, power stage, cabinet. Oversampled so the high gain does not fold back."""
    x = di.copy(); key = sosfilt(butter(2, 70 / (SR / 2), 'high', output='sos'), di); x = biq(x, 'pk', 3400, SR, 1.1, 5.); x = biq(x, 'lp', 7000, SR, .8)          # resonance of a hot humbucker and its cable
    dry = x.copy(); x = biq(x, 'hp', 160 * tight, SR, .6); mid = biq(x.copy(), 'pk', 780, SR, .6, 9.)
    out = np.zeros(len(x) + 8192); B = SR * 12; pad = 4096; ir = cabinet(seed * 7 + 5, bright) * .62 + np.roll(cabinet(seed * 7 + 6, -5. + bright), 3) * .45; h = os * SR
    for i in range(0, len(x), B):                                    # in blocks: eight times the samples is a lot of memory
        a = max(0, i - pad); s = mid[a:i + B + 512].astype(np.float64); u = resample_poly(s, os, 1); u *= 4.2; u = np.tanh(u + .12) - math.tanh(.12)
        biq(u, 'lp', 5200, h, .6); u *= 1.25
        k = lambda fc: 1 - math.exp(-2 * math.pi * fc / h)
        _tube(u, 3.4 * drive, .18, k(38 * tight), k(9000), k(6)); biq(u, 'hp', 95 * tight, h, .55)
        _tube(u, 5.6 * drive, -.22, k(60 * tight), k(8200), k(6)); biq(u, 'pk', 650, h, .7, -2.)
        _tube(u, 4.6 * drive, .16, k(45), k(7600), k(5)); _tube(u, 2.1, -.1, k(22), k(9500), k(4))
        biq(u, 'ls', 130, h, .8, 3.2 + low); biq(u, 'pk', 430, h, .7, -4.2); biq(u, 'pk', 1500, h, .8, 1.); biq(u, 'hs', 3000, h, .7, 2.6)       # tone stack
        u = np.tanh(u * 1.35) / 1.2; biq(u, 'pk', 92, h, 1.1, 2.6); biq(u, 'hs', 3600, h, .7, 1.8)                                              # power stage: damping lets the box speak
        y = resample_poly(u, 1, os)[i - a:i - a + B]; out[i:i + len(y)] += y
    y = fftconvolve(out[:len(x)], ir)[:len(x)]
    if gate: _gate(y, key, .010, .0042, .02, .0022, 240)
    y = biq(y, 'hp', 72, SR, .75); y = biq(y, 'pk', 230, SR, 1.1, -1.5); return y * .3


def clean(di, seed=0, room=.0, comp=True):
    """A clean channel: a little compression, scooped, wide air. Time effects are added by the caller."""
    x = biq(di.copy(), 'pk', 3000, SR, 1.0, 3.); x = biq(x, 'hp', 90, SR, .7); x = biq(x, 'pk', 420, SR, .8, -3.5); x = biq(x, 'hs', 5000, SR, .7, 3.); x = np.tanh(x * 1.6) / 1.6
    if comp: x = squash(x, .05, 4, .004, .12) * 2.2
    return x


@njit(cache=True)
def _comp(x, key, th, ratio, a, r, g):
    e = 0.
    for i in range(len(key)):
        v = abs(key[i]); e += (v - e) * (a if v > e else r); g[i] = 1. if e <= th else (e / th) ** (1 / ratio - 1)


def squash(x, th, ratio, att, rel, key=None):
    k = x if key is None else key; k = np.abs(k).max(1) if k.ndim > 1 else k; g = np.empty(len(k)); _comp(x if x.ndim == 1 else k, k, th, ratio, 1 - math.exp(-1 / (att * SR)), 1 - math.exp(-1 / (rel * SR)), g); return x * (g if x.ndim == 1 else g[:, None])
