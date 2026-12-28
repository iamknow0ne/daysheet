# Drums, voice and synthesisers. Drums: Naked Drums (Wilkinson Audio, CC BY 4.0). Voices: 272 Merry Orks and the Hadzi-Fia vowels (Karoryfer, CC0). Synthesisers: made here.
import glob, os, numpy as np, soundfile as sf
from functools import lru_cache
from scipy.signal import resample_poly, butter, sosfilt, fftconvolve, sosfiltfilt
from strings import biq, squash, SR
D = os.environ.get('DS_SAMPLES', '/home/claude/show')
fl = lambda x, f, k='low', o=2: sosfilt(butter(o, np.array(f) / (SR / 2), k, output='sos'), x, axis=0)


@lru_cache(None)
def load(p):
    x, sr = sf.read(p); x = resample_poly(x, 160, 147, axis=0) if sr == 44100 else x
    m = np.abs(x if x.ndim == 1 else x.mean(1)); on = int(np.argmax(m > .12 * m[:int(.1 * SR)].max())); return x[max(0, on - 24):]


def eq(x, *bands):
    """bands: (kind, frequency, q, dB). Works on one or two channels."""
    if x.ndim == 2: return np.stack([eq(x[:, 0], *bands), eq(x[:, 1], *bands)], 1)
    x = x.copy()
    for k, f, q, db in bands: biq(x, k, f, SR, q, db)
    return x


def fade(x, a, tau): t = np.arange(len(x)) / SR; e = np.exp(-np.maximum(0, t - a) / tau); return x * (e if x.ndim == 1 else e[:, None])
def fit(x, n): return x[:n] if len(x) >= n else np.concatenate([x, np.zeros((n - len(x),) + x.shape[1:])])
def mono(x): return x if x.ndim == 1 else x.mean(1)
def stereo(x, pan=0.): return np.stack([x * np.cos((pan + 1) * np.pi / 4), x * np.sin((pan + 1) * np.pi / 4)], 1) * 1.414 if x.ndim == 1 else x


class Kit:
    """Each hit is built once per velocity layer and round robin, already mixed the way a modern metal kit is: tight, bright, with the room folded in."""
    def __init__(s, room=1., tune=1.): s.room = room; s.tune = tune; s.memo = {}; s.count = {}

    def f(s, mic, art, v, i):
        l = sorted(glob.glob(f'{D}/kit/{mic}.{art}.{v}.*.flac')); return load(l[i % len(l)])

    def hit(s, piece, layer, i):
        k = (piece, layer, i)
        if k not in s.memo: s.memo[k] = getattr(s, piece)(layer, i)
        return s.memo[k]

    def kick(s, l, i):
        v = ('40', '50')[min(l, 1)]; n = int(.7 * SR); a = fit(s.f('kick_in', 'center', v, i), n); b = fit(s.f('kick_sub', 'center', v, i), n); r = fit(mono(s.f('kick_fr', 'center', v, i)), n)
        a = a / np.abs(a).max(); b = b / np.abs(b).max(); click = fade(fl(a, 2200, 'high'), .002, .012); body = fade(eq(a, ('hp', 38, .8, 0), ('pk', 62, 1.0, 2.5), ('pk', 330, .7, -11), ('pk', 700, .9, -5), ('pk', 4300, .8, 7), ('hs', 8000, .7, 3)), .055, .075)
        x = body + fade(fl(b, 95), .06, .085) * .75 + click * 1.3 + fl(r, 250, 'high') * 1.4 * s.room; x = np.tanh(x * 1.25) / 1.1; return fade(x, .2, .08)

    def snare(s, l, i):
        v = ('10', '20', '40', '50')[l]; n = int(1.0 * SR); t = fit(s.f('snare_top1', 'center', v, i), n); b = fit(s.f('snare_bot', 'center', v, i), n); o = fit(mono(s.f('snare_oh', 'center', v, i)), n); c = fit(s.f('snare_cr', 'center', v, i), n); r = fit(mono(s.f('snare_fr', 'center', v, i)), n)
        g = (1 / .47) if l > 1 else 1 / .30; x = eq(t, ('hp', 95, .7, 0), ('pk', 205, 1.2, 4.5), ('pk', 520, .9, -5), ('pk', 3500, .7, 4), ('hs', 7500, .7, 4)); x = fade(x, .05, .14) + fade(fl(b, 700, 'high'), .03, .1) * .42 + fl(o, 380, 'high') * .55
        w = fl(c * 1.6 + r * 1.9, [180, 9000], 'band'); w = squash(w, .03, 6, .003, .09); w = fade(w, .16, .055) * 2.6 * s.room; x = (x + w) * g; return np.tanh(x * 1.15) / 1.08

    def rim(s, l, i): n = int(.4 * SR); return eq(fit(s.f('snare_top1', 'sidestick', '50', i), n) * 2 + fit(mono(s.f('snare_oh', 'sidestick', '50', i)), n), ('hp', 180, .7, 0), ('pk', 1700, 1, 4))

    def tom(s, k, l, i):
        v = ('20', '30')[min(l, 1)]; n = int(1.5 * SR); t = fit(s.f(f'tom{k}_di', 'center', v, i), n); o = fit(s.f(f'tom{k}_oh', 'center', v, i), n); r = fit(s.f(f'tom{k}_fr', 'center', v, i), n); t = t / np.abs(t).max(); lo = {1: 135, 2: 115, 4: 82, 5: 62}[k]
        x = fade(eq(t, ('hp', lo * .7, .8, 0), ('pk', lo, 1.2, 4), ('pk', 420, .7, -9), ('pk', 4200, .8, 7), ('hs', 8000, .7, 2)), .12, {1: .16, 2: .19, 4: .25, 5: .28}[k]); return np.tanh(stereo(x, {1: -.45, 2: -.15, 4: .35, 5: .65}[k]) * .95 + fl(o, 300, 'high') * 2.2 + fl(r, 150, 'high') * 3 * s.room)
    def t1(s, l, i): return s.tom(1, l, i)
    def t2(s, l, i): return s.tom(2, l, i)
    def t3(s, l, i): return s.tom(4, l, i)
    def t4(s, l, i): return s.tom(5, l, i)

    def cym(s, m, art, v, i, g, secs, close='ch', hp=420):
        o = s.f(m + '_oh', art, v, i); c = s.f(m + '_' + close, art, v, i) if glob.glob(f'{D}/kit/{m}_{close}.{art}.{v}.*') else o * 0; n = int(min(secs * SR, len(o), len(c))); r = glob.glob(f'{D}/kit/{m}_fr.{art}.{v}.*'); x = fl(o[:n], hp, 'high') + fl(stereo(c[:n]), hp * 1.3, 'high') * .5
        if r: q = fit(s.f(m + '_fr', art, v, i), n); x = x + fl(q, 400, 'high') * 1.2 * s.room
        return fade(eq(x, ('pk', 900, .8, -3), ('hs', 9000, .7, 1.5)), secs * .55, secs * .2) * g
    def crash1(s, l, i): return s.cym('crash1', 'edge', ('20', '30')[min(l, 1)], i, 2.1, 4.2)
    def crash2(s, l, i): return s.cym('crash2', 'edge', ('20', '30')[min(l, 1)], i, 2.5, 4.6)
    def china(s, l, i): return s.cym('china1', 'edge', ('20', '30')[min(l, 1)], i, 2.8, 2.6)
    def china2(s, l, i): return s.cym('china2', 'edge', ('20', '30')[min(l, 1)], i, 2.4, 2.8)
    def splash(s, l, i): return s.cym('splash1', 'edge', '30', i, 2., 1.6)
    def choke(s, l, i): return s.cym('crash1', 'choke', '10', i, 2., 1.)
    def ride(s, l, i): return s.cym('ride', 'bow', ('20', '30')[min(l, 1)], i, .85, 3., 'di', 700)
    def bell(s, l, i): return s.cym('ride', 'bell', '10', i, 1.5, 3., 'di', 700)
    def hat(s, l, i): return s.cym('hats', 'tight', ('20', '30')[min(l, 1)], i, .95, .5, 'di', 600)
    def hatb(s, l, i): return s.cym('hats', 'half', ('20', '30')[min(l, 1)], i, 2.7, 1.3, 'di', 600)
    def hato(s, l, i): return s.cym('hats', 'open', ('20', '30')[min(l, 1)], i, 2.7, 2.2, 'di', 600)
    def foot(s, l, i): return s.cym('hats', 'pedal', '10', i, 2., .4, 'di', 600)


BUS = dict(kick='kick', snare='snare', rim='snare', t1='toms', t2='toms', t3='toms', t4='toms')
RR = dict(kick=8, snare=8, t1=6, t2=6, t3=6, t4=6, crash1=5, crash2=5, china=5, china2=5, splash=4, ride=6, bell=8, hat=8, hatb=8, hato=8, foot=4, choke=2, rim=3)
CHOKES = dict(hat='hats', hatb='hats', hato='hats', foot='hats', choke='crash1')


def drums(hits, n, room=1., seed=0, slop=.0022):
    """hits: (time, piece, velocity 0..1). A new hat stops the last one; a choke stops the crash."""
    k = Kit(room); r = np.random.default_rng(seed); out = {b: np.zeros((n, 2)) for b in ('kick', 'snare', 'toms', 'cymbals')}; hats = []
    for t, p, v in sorted(hits, key=lambda h: h[0]):
        L = 1; v = float(np.clip(v * (1 + r.normal(0, .045)), .05, 1.05))
        if p == 'snare': L = 3 if v > .82 else 2 if v > .55 else 1 if v > .28 else 0
        elif p == 'kick': L = 1 if v > .7 else 0
        else: L = 1 if v > .6 else 0
        i = k.count.get(p, int(r.integers(0, 9))); k.count[p] = i + 1; x = stereo(k.hit(p, L, i % RR[p])); a = int((t + r.normal(0, slop) * (.4 if p == 'kick' else 1)) * SR); a = max(a, 0)
        if a >= n: continue
        if p in ('hat', 'hatb', 'hato', 'foot'):
            for (b0, m) in hats[-1:]:                                      # the pedal or the next stroke closes it
                e = min(b0 + m, n)
                if a < e: d = np.arange(e - a) / SR; out['cymbals'][a:e] -= hats_buf[a - b0:e - b0] * (1 - np.exp(-d / .012))[:, None]
            hats_buf = x * v; hats.append((a, len(x)))
        e = min(a + len(x), n); g = v if p != 'snare' or v > .5 else v * 1.1; out[BUS.get(p, 'cymbals')][a:e] += x[:e - a] * g
    out['kick'] = out['kick'].mean(1); out['snare'] = out['snare'].mean(1); return out


@lru_cache(None)
def hall(secs, bright=5200., seed=1, pre=.02):
    r = np.random.default_rng(seed); n = int(secs * 1.3 * SR); t = np.arange(n) / SR; h = np.zeros((n, 2))
    for lo, hi, m in ((120, 500, 1.15), (500, 2000, 1.), (2000, bright, .6)):
        h += fl(r.normal(size=(n, 2)), [lo, hi], 'band') * np.exp(-6.9 * t / (secs * m))[:, None]
    h *= np.minimum(1, t / .012)[:, None]; h = np.concatenate([np.zeros((int(pre * SR), 2)), h]); return h / np.sqrt((h ** 2).sum(0))


def wet(x, secs=2., mix=.3, bright=5200., seed=1, pre=.02):
    x = stereo(x); h = hall(secs, bright, seed, pre); y = np.stack([fftconvolve(x[:, c], h[:, c])[:len(x)] for c in (0, 1)], 1); return x * (1 - mix * .5) + y * mix


def echo(x, time, fb=.4, mix=.3, bright=3500):
    x = stereo(x); d = int(time * SR); y = np.zeros_like(x); s = x.copy(); g = mix
    for k in range(7):
        s = np.concatenate([np.zeros((d, 2)), s[:-d]])[:, ::-1]; s = fl(s, bright); y += s * g; g *= fb
        if g < .01: break
    return x + y


saw = lambda ph: 2 * (ph - np.floor(ph + .5))
def adsr(n, a, r, hold): t = np.arange(n) / SR; return np.minimum(1, t / a) * np.where(t < hold, 1, np.exp(-(t - hold) / r))


def pad(notes, n, bright=1600., seed=3, a=.35, r=.6, detune=.12):
    """notes: (time, length, [Hz], level): seven detuned saws a side through a slow filter."""
    g = np.random.default_rng(seed); out = np.zeros((n, 2))
    for t, d, F, v in notes:
        i = int(t * SR); m = min(n - i, int((d + r * 5) * SR));
        if m <= 0: continue
        tt = np.arange(m) / SR; y = np.zeros((m, 2))
        for f in F:
            for c in (0, 1):
                for _ in range(4): df = f * 2 ** (g.normal(0, detune) / 12); y[:, c] += saw(df * tt + g.uniform()) + .3 * np.sin(2 * np.pi * df / 2 * tt)
        out[i:i + m] += y * adsr(m, a, r, d)[:, None] * v / (4 * len(F) ** .7)
    return fl(fl(out, bright, 'low', 2), 90, 'high') * .5


def pluck(notes, n, seed=5, bright=3.):
    """notes: (time, Hz, level, pan): a glassy two-operator pluck for sequences."""
    out = np.zeros((n, 2))
    for t, f, v, p in notes:
        i = int(t * SR); m = min(n - i, int(.9 * SR))
        if m <= 0: continue
        tt = np.arange(m) / SR; y = np.sin(2 * np.pi * f * tt + bright * np.exp(-tt / .09) * np.sin(2 * np.pi * f * 2.003 * tt)) * np.exp(-tt / .16) * np.minimum(1, tt / .002); out[i:i + m] += stereo(y, p) * v
    return out * .35


def drop(times, n, f0=78., f1=27., d=1.5):
    out = np.zeros(n)
    for t in times:
        i = int(t * SR); m = min(n - i, int(d * 1.6 * SR)); tt = np.arange(max(m, 0)) / SR; f = f1 + (f0 - f1) * np.exp(-tt / .16); y = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt / (d * .5)) * np.minimum(1, tt / .004); out[i:i + m] += np.tanh(y * 1.8) * .8
    return out


def riser(t0, t1, n, seed=7):
    r = np.random.default_rng(seed); i, j = int(t0 * SR), int(t1 * SR); m = j - i; u = np.linspace(0, 1, m); out = np.zeros((n, 2)); x = r.normal(size=(m, 2)); y = np.zeros((m, 2)); B = 2048
    for k in range(6): c = 300 * 2 ** (k * .85); w = np.exp(-((u * 6 - k) / 1.1) ** 2); y += fl(x, [c * .8, c * 1.25], 'band') * w[:, None]
    tone = saw(np.cumsum(110 * 2 ** (u * 2)) / SR); y = y / y.std() * .16 + fl(tone, 2500)[:, None] * .1; out[i:j] = y * (u ** 1.8)[:, None]; return out


P = dict(b='b_from_bit', k='c_from_cat', ch='ch_from_chop', d='d_from_door', f='f_from_fan', g='g_from_get', h='h_from_hat', l='l_from_leg', m='m_from_man', n='n_from_nice', p='p_from_pit', r='r_from_rat', s='s_from_send', sh='sh_from_shop', t='t_from_time', dh='th_from_that', v='v_from_van', w='w_from_wet', z='z_from_zip',
         ay='ay_from_day', air='ea_from_bear', oh='o_from_go', ow='ow_from_cow', eye='y_from_sky', ar='a_from_car', a='a_from_pat', e='e_from_pet', ee='ea_from_meat', er='i_from_girl', i='i_from_pit', o='o_from_pot', aw='oo_from_door', oo='oo_from_too', u='u_from_luck', ugh='ugh', hey='hey', argh='argh', inhale='inhale')
VOW = 'ay air oh ow eye ar a e ee er i o aw oo u'.split()


def scream(lines, n, low=.86, seed=2):
    """lines: (time, 'n oh | s i g | n u l', seconds per syllable, level). Consonants and vowels are cut together, sung an octave of dirt below."""
    r = np.random.default_rng(seed); out = np.zeros((n, 2))
    def take(k, rr):
        l = sorted(glob.glob(f'{D}/orks/samples/*/{P[k]}_rr*.wav')); x = mono(load(l[rr % len(l)])); m = int(len(x) / low); return np.interp(np.arange(m) * low, np.arange(len(x)), x)
    for t, text, d, v in lines:
        for c, lay in ((-.35, 0), (.35, 1), (0, 2)):
            at = t + r.normal(0, .008)
            for syl in text.split('|'):
                ph = syl.split(); hold = d; p = at
                for q in ph:
                    x = take(q, lay + int(r.integers(0, 3)));
                    if q in VOW: x = x[:int((hold + .05) * SR)]; k = min(len(x), int(.07 * SR)); x = x.copy(); x[-k:] *= np.linspace(1, 0, k); g = 1.; adv = hold * .86
                    else: x = x / (np.abs(x).max() + 1e-9) * .5; adv = len(x) / SR * .42; g = 1.
                    if q not in VOW and p == at and q in 'b k t p s sh f d g n m h w'.split(): p -= adv * .8        # consonants land before the beat
                    i = int(p * SR); e = min(n, i + len(x))
                    if 0 <= i < n: out[i:e] += stereo(x[:e - i], c) * v * g * (.55 if lay == 2 else .4)
                    p += adv
                at += d
    y = eq(out, ('hp', 130, .7, 0), ('pk', 350, .8, -3), ('pk', 2600, .8, 5), ('hs', 7000, .7, 2)); y = squash(y, .12, 5, .004, .12); return np.tanh(y * 2.6) * .55


NOTE = dict(c=0, db=1, d=2, eb=3, e=4, f=5, gb=6, g=7, ab=8, a=9, bb=10, b=11)
def sing(notes, n, seed=4, shift=1.0):
    """notes: (time, length, midi, level): a real sung vowel, moved to pitch, with slides and doubles."""
    r = np.random.default_rng(seed); F = {}
    for f in glob.glob(f'{D}/leg/Samples/vowel_sustain/a/*.wav'): q = os.path.basename(f)[8:-4]; F[NOTE[q[:-1]] + 12 * int(q[-1])] = f     # their c4 is middle C minus an octave: measured below
    out = np.zeros((n, 2)); last = None
    for t, d, m, v in notes:
        best = min(F, key=lambda k: abs(k - m)); x = mono(load(F[best])); ratio = 2 ** ((m - best) / 12)
        for c, det in ((0, 0), (-.7, 6), (.7, -7)):
            L = int((d + .25) * SR); tt = np.arange(L) / SR; cents = det + r.normal(0, 4) + 14 * np.sin(2 * np.pi * 5.1 * tt + r.uniform(0, 6)) * np.clip((tt - .35) * 2, 0, 1); glide = 0 if last is None else np.clip((last - m) * 100, -300, 300) * np.exp(-tt / .035)
            pos = np.cumsum(ratio * 2 ** ((cents + glide) / 1200)); lo, hi = .35 * SR, len(x) - .3 * SR; span = hi - lo; pos = np.where(pos < hi, pos, lo + (pos - lo) % max(span, 1)); y = np.interp(pos, np.arange(len(x)), x) * np.minimum(1, tt / .05) * np.where(tt < d, 1, np.exp(-(tt - d) / .07))
            i = int((t + r.normal(0, .012) * (c != 0)) * SR); i = max(i, 0); e = min(n, i + L); out[i:e] += stereo(y[:max(0, e - i)], c) * v * (.7 if c == 0 else .38)
        last = m
    return squash(eq(out, ('hp', 160, .7, 0), ('pk', 3000, .8, 3), ('hs', 9000, .7, 3)), .1, 3, .006, .15) * 1.6
