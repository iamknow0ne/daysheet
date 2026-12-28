#!/usr/bin/env python3
"""Plays the songs in songs.py and writes one file per instrument, all starting on the same sample, plus a map of the sections and beats.
  render.py [song ...]     needs DS_SAMPLES (kit/, orks/, leg/) and writes to DS_OUT"""
import json, os, re, sys, time, numpy as np, soundfile as sf
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import strings as S, kit as K, songs as W
from strings import SR, biq, squash
O = os.environ.get('DS_OUT', '/home/claude/show/out')
rms = lambda x: float(np.sqrt((x ** 2).mean()) + 1e-12)
db = lambda x: 20 * np.log10(max(x, 1e-9))
g = lambda d: 10 ** (d / 20)


def timeline(song):
    """One bar of click first, then the sections, each with its own tempo and grid."""
    bpm = song['bpm']; t = 4 * 60 / bpm; out = []; bars = []; beats = [i * 60 / bpm for i in range(4)]; b0 = 0
    for s in song['secs']:
        q = 60 / (s.bpm or bpm); bar = q * s.beats; out.append(dict(sec=s, t=t, step=bar / s.grid, bar=bar, end=t + bar * s.bars, bpm=s.bpm or bpm))
        for i in range(s.bars): bars.append(t + i * bar); beats += [t + i * bar + k * q for k in range(s.beats)]
        t += bar * s.bars
    return out, bars, beats, t


def lanes(d, T, rng, kicks):
    """Drum strings to hits."""
    H = []; s = T['sec']; bars = W.rep(s.d, s.bars) if s.d else []
    for b, bar in enumerate(bars):
        for p, pat in bar.items():
            if pat == 'g': H += [(t, 'kick', v) for t, v in kicks if T['t'] + b * T['bar'] - .01 <= t < T['t'] + (b + 1) * T['bar'] - .01]; continue
            name = {'s': 'snare', 'k': 'kick'}.get(p, p); st = T['bar'] / len(pat)
            for i, c in enumerate(pat):
                if c != '.': H.append((T['t'] + b * T['bar'] + i * st, name, {'X': 1., 'x': .86, 'g': .22}[c] * (.93 if i % 4 else 1)))
    return H


def bassline(s, bars, song):
    if s.bass is None: return None
    if isinstance(s.bass, list): return W.rep(s.bass, s.bars)
    out = []; root = 0
    for b in bars:
        L = []
        for i, k in enumerate((W.tokens(b) + ['.'] * s.grid)[:s.grid]):
            m = re.match(r'(?:P|C:)(\d+)', k)
            if m: root = int(m[1])
            if s.bass.startswith('root'): L.append('%d' % root if i % 2 == 0 and k != '.' else '-' if k != '.' else '.'); continue
            if m: L.append(m[1])
            elif re.match(r'\d:\d', k): n = song['tune'][int(k[0])] + int(re.sub(r'\D', '', k[2:])) - 12; st, f = W.place(n, song['bass'], 0, 14, 3); L.append(f'{st}:{f}')
            elif k[0] == 'H': L.append('0')
            elif k == 'x': L.append('.')
            else: L.append(k.replace('~', ''))
        out.append(' '.join(L))
    return out


def bass_amp(di, seed, grit=1.):
    """Clean compressed low end, and a driven top that gives the clank its place between the guitars."""
    low = squash(K.fl(K.fl(di, 32, 'high'), 190), .05, 6, .012, .16); low = low / (np.percentile(np.abs(low), 99.5) + 1e-9); x = K.eq(di, ('hp', 240, .7, 0), ('pk', 850, .8, 5), ('pk', 2300, .8, 6)); x = x / (np.percentile(np.abs(x), 99.5) + 1e-9)
    u = S.resample_poly(x, 4, 1); u = np.tanh(u * 5 * grit + .1) - np.tanh(.1); u = np.tanh(u * 1.8); hi = S.resample_poly(u, 1, 4)[:len(di)]; hi = K.eq(hi, ('hp', 300, .7, 0), ('pk', 500, .8, -4), ('pk', 1900, .8, 4), ('lp', 5600, .8, 0)); hi = S.fftconvolve(hi, S.cabinet(77, 2.) * .4 + np.eye(1, 4096)[0] * .5)[:len(di)]
    return np.tanh(low * .82 + hi * .42 * grit)


def play(song):
    t0 = time.time(); rng = np.random.default_rng(sum(map(ord, song['id']))); T, bars, beats, end = timeline(song); tail = 4.; n = int((end + tail) * SR); style = song.get('style', 'metal'); tune = song['tune']
    evL, evR, evLead, evC, evB, trk, H, kicksAll = [], [], [], {'L': [], 'R': []}, [], [], [], []
    pads, seq, drops, rises, vox, sing = [], [], [], [], [], []
    for x in T:
        s = x['sec']; st = x['step']; seq16 = x['bar'] / 16
        for side, ev in (('gl', evL), ('gr', evR)):
            src = getattr(s, side) or s.g
            if not src: continue
            e = W.guitar(W.rep(src, s.bars), x['t'], st, tune, s.grid, np.random.default_rng(int(x['t'] * 100) + (side == 'gr') * 7919), s.tight, .92 * s.amp); (trk if side == 'gl' and s.lead else ev).extend(e)
        base = W.rep(s.gr or s.g, s.bars) if (s.gr or s.g) else []
        kk = []
        for b, bar in enumerate(base):
            for i, k in enumerate(W.tokens(bar)[:s.grid]):
                if (re.match(r'(P|C:|0m|0$|x)', k) and k not in '.-'): kk.append((x['t'] + b * x['bar'] + i * st, .9 if 'm' in k else .97))
        H += lanes(s.d, x, rng, kk)
        if s.lead: evLead += W.lead(s.lead, x['t'], x['bar'] / 16, tune, rng)
        if s.clean:
            both = not (s.g or s.gl or s.gr)
            for side in ('L', 'R') if both else (s.who,): evC[side] += W.lead([(a + (0 if side == s.who or not both else .0), m + (0 if side == s.who or not both else 12 if m < 62 else 0), d) for a, m, d in s.clean], x['t'], x['bar'] / 16, tune, rng, .55 if side == s.who else .4)
        bl = bassline(s, base, song)
        if bl:
            for e in W.guitar(bl, x['t'], st, song['bass'], s.grid, rng, .15, .95): evB.append(e)
        pads += [(x['t'] + a * seq16, d * seq16, W.hz(C), v) for a, d, C, v in (s.pads or [])]; seq += [(x['t'] + a * seq16, float(W.hz(m)), v, p) for a, m, v, p in (s.seq or [])]; drops += [x['t'] + a * seq16 for a in s.drops]
        if s.rise: rises.append((max(x['t'], x['end'] - 4 * x['bar']), x['end'] - .02))
        u = 60 / x['bpm'] / 4 if s.grid == 16 else x['bar'] / 32 * 1.
        vox += [(x['t'] + a * u, w, d * u, .95) for a, w, d in (s.vox or [])]; sing += [(x['t'] + a * x['bar'] / 16, d * x['bar'] / 16 * .96, m, .7) for a, d, m in (s.sing or [])]
    low = tune[0]; drive = dict(metal=1., wide=.62, raw=.42, tape=.2)[style]; stem = {}
    def rhythm(ev, seed, bright=0.): return S.amp(S.render(ev, n, W.hz(tune), seed), seed, drive, 1. if low > 31 else .85, bright) if ev else np.zeros(n)
    left, right, track = rhythm(evL, 11, .5), rhythm(evR, 23, -.3), rhythm(trk, 37)
    ld = S.amp(S.render(evLead, n, W.hz(tune), 5, pick=.13, pos=.1), 51, drive * 1.1, 1.3, -1.5, True, -3.) if evLead else np.zeros(n)
    eighth = 60 / song['bpm'] * .75; cl = {}
    for side in 'LR':
        if evC[side]: c = S.clean(S.render(evC[side], n, W.hz(tune), 61 + (side == 'R'), pick=.16, pos=.14) * 1.5); cl[side] = K.mono(K.wet(K.echo(c, eighth, .42, .4), 2.8, .45, 6000)) * .8
        else: cl[side] = np.zeros(n)
    ld = K.mono(K.wet(K.echo(ld, eighth, .35, .22, 2800), 1.8, .22)) if evLead else ld
    norm = lambda x, mask=None: x / (np.percentile(np.abs(x[np.abs(x) > 1e-3]), 90) + 1e-9) if np.abs(x).max() > 2e-3 else x
    ref = rms(right[np.abs(right) > 1e-3]) if np.abs(right).max() > 2e-3 else .1
    stem['gtrL'] = left / ref * .085 + (ld / rms(ld[np.abs(ld) > 1e-3]) * .085 if evLead else 0) + (cl['L'] / rms(cl['L'][np.abs(cl['L']) > 1e-3]) * .05 if evC['L'] else 0); stem['gtrR'] = right / ref * .085 + (cl['R'] / rms(cl['R'][np.abs(cl['R']) > 1e-3]) * .05 if evC['R'] else 0)
    print(song['id'], 'guitars', round(time.time() - t0)); b = S.render(evB, n, W.hz(song['bass']), 3, B=.2, pick=.11, pos=.12, glide=.006) if evB else np.zeros(n); b = bass_amp(b, 3, dict(metal=1., wide=.6, raw=.8, tape=.15)[style]) if evB else b; stem['bass'] = b * .23
    d = K.drums(H, n, dict(metal=1., wide=1.7, raw=1.3, tape=.5)[style], 9); stem.update(kick=d['kick'] * .40, snare=d['snare'] * .82, toms=d['toms'] * .72, cymbals=d['cymbals'] * .46)
    sy = np.zeros((n, 2))
    if pads: sy += K.wet(K.pad(pads, n, 1500 if style != 'tape' else 900), 3.2, .5) * .55
    if seq: sy += K.wet(K.echo(K.pluck(seq, n), eighth, .45, .35), 2.6, .4, 7000) * .5
    for a, z in rises: sy += K.riser(a, z, n) * .42
    if drops: sy += K.stereo(K.drop(drops, n)) * .3
    if trk: sy += K.stereo(track / ref * .06, -.85)
    stem['synth'] = sy; vx = np.zeros((n, 2))
    if vox: vx += K.wet(K.echo(K.scream(vox, n), 60 / song['bpm'], .3, .16), 1.7, .22) * .72
    if sing: vx += K.wet(K.echo(K.sing(sing, n), eighth, .35, .22), 2.4, .3) * .50
    stem['vox'] = vx
    ck = np.zeros(n)
    for i, t in enumerate(beats): m = int(.03 * SR); k = int(t * SR); tt = np.arange(m) / SR; ck[k:k + m] += np.sin(2 * np.pi * (1760 if i % 4 == 0 else 1175) * tt) * np.exp(-tt / .007) * (.6 if i % 4 == 0 else .4)
    stem['click'] = ck
    for k in stem: stem[k] = np.clip(np.tanh(stem[k] * 1.02), -1, 1) if k != 'click' else stem[k]
    mix = sum(K.stereo(stem[k]) for k in ('kick', 'snare', 'toms', 'cymbals', 'bass', 'synth', 'vox')) + K.stereo(stem['gtrL'], -.8) + K.stereo(stem['gtrR'], .8); raw = mix.copy()
    mix = squash(mix, .32, 2.2, .02, .18); mix = K.eq(mix, ('ls', 70, .7, 1.), ('pk', 330, .8, -1.5), ('hs', 9000, .7, 1.5)); mix = np.tanh(mix * 1.7) * .92
    os.makedirs(f'{O}/{song["id"]}', exist_ok=True)
    kinds = [dict(name=x['sec'].name, kind=x['sec'].kind, energy=x['sec'].energy, start=round(x['t'], 4), end=round(x['end'], 4), bpm=x['bpm'], bars=x['sec'].bars, beats=x['sec'].beats) for x in T]
    ac = lambda *p: sorted({round(t, 3) for t, q, v in H if q in p}); J = dict(id=song['id'], title=song['title'], bpm=song['bpm'], key=song['key'], length=round(n / SR, 4), end=round(end, 4), sections=kinds, bars=[round(b, 4) for b in bars], beats=[round(b, 4) for b in beats], kick=ac('kick'), snare=[round(t, 3) for t, q, v in sorted(H) if q == 'snare' and v > .5], crash=ac('crash1', 'crash2', 'china', 'china2'), toms=ac('t1', 't2', 't3', 't4'), words=[[round(a, 3), round(d * len(w.split('|')), 3)] for a, w, d, v in vox] + [[round(a, 3), round(d, 3)] for a, d, m, v in sing], left=sorted({round(e[0], 2) for e in evL + evLead + evC['L']}), right=sorted({round(e[0], 2) for e in evR + evC['R']}))
    json.dump(J, open(f'{O}/{song["id"]}/{song["id"]}.json', 'w'), separators=(',', ':'))
    for k, x in dict(stem, mix=mix).items(): sf.write(f'{O}/{song["id"]}/{k}.wav', x, SR, subtype='PCM_24' if k == 'mix' else 'PCM_16')
    print(song['id'], 'done in', round(time.time() - t0), 's, length', round(n / SR, 1)); return stem, raw, mix, J


if __name__ == '__main__':
    want = sys.argv[1:] or [s['id'] for s in W.ALL]
    for s in W.ALL:
        if s['id'] in want: play(s)
