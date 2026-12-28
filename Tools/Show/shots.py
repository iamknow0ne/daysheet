#!/usr/bin/env python3
"""Single hits and phrases for line check, soundcheck and the workbench, cut from the same instruments as the songs."""
import os, sys, numpy as np, soundfile as sf
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import strings as S, kit as K, songs as W
from render import bass_amp
from strings import SR
O = os.environ.get('DS_OUT', '/home/claude/show/out') + '/shots'; os.makedirs(O, exist_ok=True)
def save(n, x, p=.8): x = x / np.abs(x).max() * p; e = np.where(np.abs(K.mono(x)) > .002)[0][-1] + 2400; x = x[:e]; sf.write(f'{O}/{n}.wav', K.mono(x), SR, subtype='PCM_16')
k = K.Kit(.6)
for p, l in (('kick', 1), ('snare', 3), ('t1', 1), ('t2', 1), ('t3', 1), ('t4', 1), ('hat', 1), ('hato', 1), ('crash1', 1), ('crash2', 1), ('china', 1), ('ride', 1), ('bell', 1)):
    for i in range(3 if p in ('kick', 'snare', 'hat') else 2): save(f'{p}_{i}', K.stereo(k.hit(p, l, i)))
T = W.DROP_A; n = 3 * SR; rng = np.random.default_rng(1)
def gt(tok, secs=2.5, step=.17, tune=T, seed=1, drive=1.): e = W.guitar([tok], .05, step, tune, 16, rng, .5); m = int(secs * SR); return S.amp(S.render(e, m, W.hz(tune), seed), seed, drive)
for i, (nm, t) in enumerate((('chug_0', '0m'), ('chug_1', '0m 0m 0m'), ('chug_2', '0m . 0m 0m P1 -'), ('chord_0', 'P0 - - - - - - -'), ('chord_1', 'P5 - - - P3 - - -'), ('chord_2', 'C:0,0,0,2 - - - - - - - - -'), ('riff_0', '0m 0m . 0m . . 0m . P6 - - - P5 - - -'), ('riff_1', '0m . 0m 0m 2:7 . 2:8 . 2:7 . 2:5 . P1 - - -'), ('harm_0', 'H7~ - - - - - - -'))): save(nm, gt(t, 3.2, seed=i + 3), .6)
save('clean_0', S.clean(S.render(W.lead([(0, 57, 10), (2, 64, 10), (4, 69, 10), (6, 72, 10), (8, 76, 12)], .05, .17, T, rng, .6), 4 * SR, W.hz(T), 3, pick=.16, pos=.14)), .5)
for i, t in enumerate(('0 - - - - - -', '0 . 0 . 3 - 1 -', '5 - - 3 - - 0 - - -')): save(f'bass_{i}', bass_amp(S.render(W.guitar([t], .05, .19, [21, 28, 33, 38, 43], 16, rng, .15), 3 * SR, W.hz([21, 28, 33, 38, 43]), 5, B=.2, pick=.11, pos=.12), 5), .7)
save('drop_0', K.drop([.02], 3 * SR), .8); save('pad_0', K.wet(K.pad([(.05, 2.5, W.hz([45, 57, 60, 64, 71]), .8)], 6 * SR), 3, .5), .5); save('seq_0', K.wet(K.pluck([(.05 + i * .17, float(W.hz(m)), .5, 0) for i, m in enumerate([69, 76, 72, 77, 69, 76, 71, 74])], 4 * SR), 2.4, .4), .5)
save('vox_0', K.wet(K.scream([(.3, 'w u n', .5, 1.), (1.1, 't oo', .5, 1.)], 3 * SR), 1.2, .15), .6); save('vox_1', K.wet(K.scream([(.3, 'hey', .6, 1.)], 2 * SR), 1.2, .15), .6); save('vox_2', K.wet(K.sing([(.2, 1.2, 50, .7), (1.4, 1.6, 53, .7)], 4 * SR), 1.6, .2), .6)
# the plain sound of a muted electric guitar in the hands, for the workbench and for noodling
for i, t in enumerate(('0 - - - - - - -', '1:0 - - - - - - -', '2:7 . 2:8 . 2:7 . 2:5 -')): x = S.render(W.guitar([t], .05, .17, T, 16, rng, .5), 3 * SR, W.hz(T), 9 + i); save(f'dry_{i}', S.K.eq(x) if hasattr(S, 'K') else K.eq(x, ('hp', 260, .7, 0), ('pk', 2600, .8, 6), ('ls', 300, .7, -8)), .35)
print(sorted(os.listdir(O)))
