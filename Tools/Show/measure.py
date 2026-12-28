#!/usr/bin/env python3
"""Looks at a rendered song: level per instrument and section, balance by octave, loudness, tightness against the grid. Draws a picture."""
import sys, os, json, numpy as np, soundfile as sf, pyloudnorm as pyln
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
O = os.environ.get('DS_OUT', '/home/claude/show/out'); id = sys.argv[1]; J = json.load(open(f'{O}/{id}/{id}.json')); SR = 48000
N = [k for k in 'kick snare toms cymbals bass gtrL gtrR synth vox'.split()]; X = {k: sf.read(f'{O}/{id}/{k}.wav')[0] for k in N + ['mix']}
db = lambda x: 20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-9); mono = lambda x: x if x.ndim == 1 else x.mean(1)
print(id, J['title'], 'length', J['length'], 'LUFS', round(pyln.Meter(SR).integrated_loudness(X['mix']), 1), 'peak', round(20 * np.log10(np.abs(X['mix']).max()), 2)); print('%-12s' % 'section', *['%6s' % k[:6] for k in N], '   mix  crest corr')
for s in J['sections']:
    a, b = int(s['start'] * SR), int(s['end'] * SR); m = X['mix'][a:b]; print('%-12s' % s['name'][:12], *['%6.1f' % db(X[k][a:b]) for k in N], '%6.1f %5.1f %5.2f' % (db(m), 20 * np.log10(np.abs(m).max() + 1e-9) - db(m), np.corrcoef(m[:, 0], m[:, 1])[0, 1]))
E = [31, 63, 125, 250, 500, 1000, 2000, 4000, 8000, 16000]
def octs(x): p = np.abs(np.fft.rfft(x)) ** 2; f = np.fft.rfftfreq(len(x), 1 / SR); v = np.array([10 * np.log10(p[(f >= e / 1.414) & (f < e * 1.414)].sum() + 1e-9) for e in E]); return v - v.max()
print('octaves     ', *['%6d' % e for e in E])
for s in J['sections']:
    if s['kind'] in ('chorus', 'riff', 'breakdown', 'verse'): print('%-12s' % s['name'][:12], *['%6.1f' % v for v in octs(mono(X['mix'])[int(s['start'] * SR):int(s['end'] * SR)])])
# tightness: where the guitar really starts against where it was written, and how silent it is between
for k in ('gtrL', 'gtrR'):
    x = np.abs(X[k]); w = 96; e = np.sqrt(np.convolve(x ** 2, np.ones(w) / w, 'same')); r = []
    for t in J['left' if k == 'gtrL' else 'right']:
        i = int(t * SR); q = e[max(0, i - 2400):i + 1900]
        if len(q) < 4000 or q[:1200].max() > .012: continue
        j = np.argmax(q > .03);
        if q.max() > .03: r.append((j - 2400) / SR * 1000)
    if r: r = np.array(r); print(k, 'clean starts', len(r), 'late by', round(r.mean(), 1), 'ms, spread', round(r.std(), 1), 'ms')
fig, ax = plt.subplots(len(N) + 2, 1, figsize=(17, 17), sharex=True); t = np.arange(0, len(X['mix']), 24) / SR
for a, k in zip(ax, N + ['mix']): a.plot(t, mono(X[k])[::24][:len(t)], lw=.25); a.set_ylabel(k); a.set_ylim(-1, 1)
ax[-1].specgram(mono(X['mix']), NFFT=2048, Fs=SR, noverlap=512, vmin=-130, vmax=-40); ax[-1].set_ylim(0, 12000)
for s in J['sections']:
    for a in ax: a.axvline(s['start'], color='r', lw=.6)
    ax[0].text(s['start'], 1.05, s['name'], fontsize=9)
plt.tight_layout(); plt.savefig(f'{O}/{id}.png', dpi=60)
for k in ('gtrR', 'gtrL', 'bass', 'kick', 'snare'):
    for s in J['sections']:
        if s['kind'] in ('riff', 'chorus', 'breakdown'): print('%-5s %-12s' % (k, s['name'][:12]), *['%6.1f' % v for v in octs(mono(X[k])[int(s['start'] * SR):int(s['end'] * SR)])])
