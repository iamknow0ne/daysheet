#!/usr/bin/env python3
"""Room beds (loops, in stereo) and small sounds, cut from CC0 recordings (Freesound, list in snd_get.py) and layered with synthesis."""
import os, sys, glob, numpy as np, soundfile as sf
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit as K, strings as S
from kit import eq, fl, mono, stereo, wet
from strings import SR, squash
D = os.environ.get('DS_SAMPLES', '/home/claude/show') + '/fs'; O = os.environ.get('DS_OUT', '/home/claude/show/out'); os.makedirs(O + '/bed', exist_ok=True); os.makedirs(O + '/fx', exist_ok=True)
r = np.random.default_rng(12); T = lambda s: np.arange(int(s * SR)) / SR
def g(i): x, sr = sf.read(f'{D}/{i}.wav'); x = mono(x); return S.resample_poly(x, 160, 147) if sr == 44100 else x
def lv(x, d): return x / (np.sqrt((x ** 2).mean()) + 1e-9) * 10 ** (d / 20)
def loop(x, f=1.5):
    n = int(f * SR); w = np.sqrt(np.linspace(0, 1, n)); w = w if x.ndim == 1 else w[:, None]; y = x[:-n].copy(); y[:n] = x[:n] * w + x[-n:] * w[::-1]; return y
def lay(ids, secs, gate=None):
    """A long mono layer from several clips, joined by slow crossfades, each at the same level."""
    out = np.zeros(int((secs + 3) * SR)); p = 0; k = 0
    while p < len(out):
        x = lv(squash(g(ids[k % len(ids)]), .05, 2.5, .05, .6), -20); a = int(.1 * SR); x = x[a:len(x) - a]; f = min(int(1.2 * SR), len(x) // 4); w = np.ones(len(x)); w[:f] = np.sin(np.linspace(0, np.pi / 2, f)); w[-f:] = np.cos(np.linspace(0, np.pi / 2, f)); x = x * w; e = min(len(out), p + len(x)); out[p:e] += x[:e - p]; p += len(x) - f; k += 1
    return out
def wide(ids, secs): x = lay(ids, secs); y = lay(ids[1:] + ids[:1], secs); y = np.roll(y, int(3.7 * SR)); return np.stack([x * .85 + y * .3, y * .85 + x * .3], 1)[:int((secs + 1.5) * SR)]
def noise(secs, lo, hi): return fl(r.normal(size=(int((secs + 1.5) * SR), 2)), [lo, hi], 'band')
def hum(secs, f, a): t = T(secs + 1.5); return stereo(sum(v * np.sin(2 * np.pi * f * k * t + k) for k, v in a.items()))
def sprinkle(ids, secs, n, lo=.2, hi=1., gap=None):
    out = np.zeros((int((secs + 1.5) * SR), 2))
    for _ in range(n): x = g(ids[r.integers(len(ids))]); x = x / np.abs(x).max() * r.uniform(lo, hi); i = r.integers(0, max(1, len(out) - len(x))); m = min(len(x), len(out) - i); out[i:i + m] += stereo(x[:m], r.uniform(-.8, .8))
    return out
def bed(n, x, d): x = loop(x); x = lv(x, d); x = np.tanh(x * 1.0) if np.abs(x).max() > .95 else x; sf.write(f'{O}/bed/{n}.wav', x, SR, subtype='PCM_16'); print('bed', n, round(len(x) / SR, 1))
def cut(x, a=0, b=None, fi=.003, fo=.03): x = x[int(a * SR):None if b is None else int(b * SR)].copy(); p, q = int(fi * SR), min(int(fo * SR), len(x) // 2); x[:p] *= np.linspace(0, 1, p); x[-q:] *= np.linspace(1, 0, q); return x
def trim(x, th=.03, tail=.12): m = np.abs(x); k = np.where(m > th * m.max())[0]; return cut(x[max(0, k[0] - 200):k[-1] + int(tail * SR)])
def fx(n, x, p=.7): x = x / np.abs(x).max() * p; sf.write(f'{O}/fx/{n}.wav', mono(x), SR, subtype='PCM_16')

# ---- beds
def beds():
    s = 26
    snore = np.zeros((int((s + 1.5) * SR), 2)); a = trim(fl(g('419783'), 1400)); b = trim(fl(g('432996'), 900)); snore[:min(len(a), len(snore))] += stereo(a, -.7)[:len(snore)] * .5; b = b[:len(snore) - 3 * SR]; snore[3 * SR:3 * SR + len(b)] += stereo(b, .6) * .28
    bed('bunk', lv(noise(s, 60, 420), -30) + lv(wide(['413566', '372548'], s), -31) + lv(hum(s, 50, {1: .3, 2: 1, 3: .2, 4: .35}), -42) + snore * .10 + lv(fl(wide(['263523', '336648'], s), 260), -36), -33)
    bed('bus_parked', lv(wide(['413566', '241701'], s), -31) + lv(noise(s, 90, 900), -38) + lv(hum(s, 50, {1: .4, 2: 1, 4: .5, 6: .15}), -40) + lv(fl(wide(['263523', '336648', '263527'], s), 520), -33), -32)
    dr = lv(wide(['404975', '215685'], s), -22) + lv(fl(wide(['54909'], s), 420), -26) + lv(noise(s, 35, 130), -25) + lv(noise(s, 300, 2600), -38); t = T(s + 1.5); dr *= (1 + .12 * np.sin(2 * np.pi * t / 7.3) + .08 * np.sin(2 * np.pi * t / 2.9))[:len(dr), None]
    bed('bus_drive', dr, -23)
    bed('street', lv(wide(['263523', '263527', '336648'], s), -22) + lv(wide(['93110'], s), -31), -25)
    bed('court', lv(fl(wide(['263527', '263523'], s), 1100), -31) + lv(wide(['244947', '260121'], s), -31), -31)
    bed('night', lv(fl(wide(['336648', '93110'], s), 1500), -31) + lv(noise(s, 60, 500), -36), -33)
    bed('resto', lv(wide(['174229', '414297', '260122'], s), -24) + sprinkle(['406428', '406438', '406443', '419969', '214848', '377500'], s, 26, .02, .12) + lv(noise(s, 100, 1500), -40), -26)
    bed('hall', lv(wet(fl(wide(['241701', '372548'], s), 900), 1.6, .5), -32) + lv(hum(s, 50, {2: 1, 4: .4, 6: .3}), -46), -34)
    bed('backstage', lv(fl(wide(['372548', '241701'], s), 700), -33) + lv(hum(s, 100, {1: 1, 2: .5, 3: .3, 5: .12}), -41) + lv(noise(s, 200, 3000), -46), -34)
    bed('small', lv(noise(s, 80, 700), -40) + lv(wide(['413566'], s), -38), -40)
    bed('shower', lv(wide(['119145', '238393', '238950'], s), -21) + lv(noise(s, 90, 380), -34), -22)
    bed('murmur_few', wet(lv(wide(['260121', '260124', '335585'], s), -26), 1.3, .4), -28)
    bed('murmur', wet(lv(wide(['260123', '17123', '340928', '340934'], s), -22) + lv(wide(['128017', '260122'], s), -27), 1.5, .4), -23)
    bed('murmur_full', wet(lv(wide(['17123', '340934', '340928', '267250', '340931'], s), -20) + lv(wide(['397010', '260123'], s), -28), 1.5, .4), -20)
    bed('roar', wet(lv(wide(['346685', '346689', '267247', '397435', '267246'], s), -17) + lv(wide(['397434', '182825'], s), -21), 1.4, .3), -17)
    bed('clap', wet(lv(wide(['277024', '354037', '196091', '429149'], s), -18), 1.4, .3), -19)
    c = lv(g('424793'), -18); bed('bus_idle', lv(wide(['54909'], 11), -26) + lv(noise(11, 28, 90), -28), -24)
    # the kick of somebody else's concert, for the walls, is made in the game from the mix itself

# ---- small sounds
def steps():
    def hits(i, n, lo=None, hp=None, gap=.28):
        x = g(i); m = np.convolve(np.abs(x), np.ones(480) / 480, 'same'); out = []; m2 = m.copy()
        while len(out) < n and m2.max() > .18 * m.max(): p = int(np.argmax(m2)); a = max(0, p - int(.05 * SR)); out.append(cut(x, a / SR, a / SR + gap, .006, .09)); m2[max(0, p - int(.3 * SR)):p + int(.3 * SR)] = 0
        return out
    def put(name, L, *e):
        for k, x in enumerate(L[:6]): fx(f'step_{name}_{k}', eq(x, *e) if e else x, .55)
    put('tile', hits('138058', 3) + hits('138060', 3), ('hp', 70, .7, 0), ('hs', 2500, .7, 6)); put('wood', hits('405114', 4) + hits('405112', 2), ('hp', 50, .7, 0)); put('concrete', hits('431902', 5), ('hp', 60, .7, 0)); put('wet', hits('404472', 6)); put('stairs', hits('232567', 5), ('hp', 60, .7, 0))
    base = hits('405114', 4) + hits('405112', 2); put('stage', [wet(stereo(fl(x, 3500)), .25, .35)[:, 0] + eq(np.pad(x, (0, 0)), ('pk', 95, .9, 9), ('lp', 600, .7, 0)) * .8 for x in base]); put('carpet', [eq(x, ('lp', 1500, .7, 0), ('hp', 70, .7, 0)) for x in hits('138052', 6)])
    m = trim(g('421134')); put('metal', [np.interp(np.arange(int(len(m) / q)) * q, np.arange(len(m)), m) for q in (.92, .97, 1., 1.05, 1.1)])

def small():
    door = {'door': '413272', 'door_slam': '413274', 'door_loud': '388490', 'door_metal': '48980', 'door_fire': '406197', 'door_squeak': '398919', 'door_heavy': '402464', 'shed': '334683', 'door_quick': '428347'}
    for n, i in door.items(): fx(n, trim(g(i)))
    x = g('379373'); fx('bus_door', cut(x, 1., 6., .02, .4)); fx('bus_door_air', cut(g('409230'), 0, 5., .02, .5))
    for k, i in enumerate(('388477', '388478', '393457', '393458')): fx(f'zip_{k}', trim(g(i), .06)[:int(1.6 * SR)], .5)
    fx('cloth', trim(g('396429')), .4); q = trim(g('396429')); rail = eq(r.normal(size=int(.45 * SR)), ('bp' if False else 'hp', 2500, .7, 0), ('pk', 4200, 2, 9)) * np.interp(T(.45), [0, .05, .35, .45], [0, 1, .6, 0]); fx('curtain', fl(q, 3000)[:int(.7 * SR)] * .6 + np.pad(rail, (0, int(.7 * SR) - len(rail))) * .1 * np.abs(q).max(), .4)
    for n, i, p in (('pour', '432775', .5), ('steam', '153290', .4), ('coffee_machine', '333450', .5), ('coffee_button', '410783', .5), ('stir', '376862', .35), ('cup', '377500', .5), ('spoon', '214848', .35), ('cough_0', '399624', .5), ('cough_1', '399627', .5), ('sigh', '399641', .35), ('sip', '320139', .4), ('laugh', '399089', .5), ('laugh_few', '381375', .5), ('keys', '412036', .5), ('lighter', '424384', .4), ('sizzle', '133448', .3), ('flush', '416944', .6), ('wash', '421800', .4), ('clink', '404477', .4), ('bottles', '416288', .5), ('switch', '249931', .5), ('till', '32903', .4), ('shutter', '398412', .5), ('drip', '365655', .4), ('breath', '430627', .3)): fx(n, trim(g(i))[:int(6 * SR)], p)
    b = lv(np.concatenate([g('244797')[:int(5 * SR)]]), -20); n = len(b); w = r.normal(size=n); whistle = sum(np.sin(2 * np.pi * np.cumsum(1900 * h * (1 + .02 * np.interp(np.arange(n), [0, n], [-3, 1]))) / SR) / h for h in (1, 2)); fx('kettle', (b + fl(w, [300, 3500], 'band') * np.linspace(.02, .25, n)) * np.interp(np.arange(n), [0, .85 * n, .9 * n, n], [.3, 1, 1, 0]), .45)
    for k, i in enumerate(('398981', '398982', '398983', '398984')): fx(f'can_crush_{k}', trim(g(i)), .5)
    t = T(.9); fx('can_open', fl(r.normal(size=len(t)), 1800, 'high') * (np.exp(-t / .004) * 1.2 + .5 * np.exp(-np.maximum(0, t - .03) / .16) * (t > .03)) + np.sin(2 * np.pi * 2300 * t) * np.exp(-t / .006), .5)
    v = trim(g('256211'))[:int(.5 * SR)]; t = T(1.6); buzz = np.tanh(3 * np.sin(2 * np.pi * 172 * t)) * .5 + .4 * fl(r.normal(size=len(t)), [900, 3500], 'band') * (np.sin(2 * np.pi * 172 * t) > .3); e = ((t < .42) | ((t > .62) & (t < 1.04))).astype(float); e = np.convolve(e, np.ones(700) / 700, 'same'); fx('phone_vibe', eq(buzz * e, ('hp', 120, .7, 0), ('lp', 2800, .7, 0), ('pk', 172, 2, 6)), .4); fx('phone_table', eq(buzz * e, ('pk', 420, 1, 8), ('pk', 1700, 1, 6)), .55)
    t = T(.05); fx('tap', np.sin(2 * np.pi * 1500 * t) * np.exp(-t / .004), .2); t = T(.35); fx('ping', sum(np.sin(2 * np.pi * f * t) * np.exp(-np.maximum(0, t - d) / .09) * (t > d) for f, d in ((987, 0), (1318, .09))), .3)
    c = trim(g('386404')); fx('case_close', c, .7); fx('case_open', np.concatenate([cut(c, 0, .22), cut(c, .1, .5) * .5]), .5)
    clips = g('405043'); m = np.convolve(np.abs(clips), np.ones(480) / 480, 'same')
    for k in range(4): p = int(np.argmax(m)); fx(f'latch_{k}', cut(clips, max(0, p / SR - .05), p / SR + .28, .004, .1), .5); m[max(0, p - SR // 2):p + SR // 2] = 0
    for k, i in enumerate(('386203', '386206', '386204', '386209')): fx(f'ratchet_{k}', trim(g(i)), .5)
    x = lay(['406883', '113524'], 6)[:int(6.5 * SR)]; rumble = fl(r.normal(size=len(x)), [45, 220], 'band'); sf.write(f'{O}/fx/case_roll.wav', loop(lv(x, -20) * .8 + lv(rumble, -20) * (1 + .5 * np.sin(2 * np.pi * 2.6 * np.arange(len(x)) / SR)), .6) * .9, SR, subtype='PCM_16'); fx('wheel_squeak', trim(g('389687')), .35)
    fx('gaffer_0', trim(g('245194')), .6); fx('gaffer_1', trim(g('245200')), .6); fx('peel', trim(g('428569'))[:int(1.5 * SR)], .4)
    for k, (a, b) in enumerate(((0, .9), (3, 4))): fx(f'coins_{k}', cut(g('418860'), a, b), .5)
    for n, i in (('whoo_0', '333421'), ('whoo_1', '333420'), ('whoo_2', '333418'), ('whoo_3', '274510'), ('whoo_4', '161340')): fx(n, mono(wet(np.pad(trim(g(i)), (0, SR)), 1.3, .35)), .6)
    for k, i in enumerate(('267247', '267248', '346684', '182825', '124022')): fx(f'cheer_{k}', mono(wet(np.pad(trim(g(i))[:int(9 * SR)], (0, SR)), 1.4, .35)), .8)
    x = trim(g('424793')); sf.write(f'{O}/fx/clap_beat.wav', mono(wet(x, 1.2, .3)) * .7, SR, subtype='PCM_16')
    # electric things
    t = T(.35); fx('jack_in', np.exp(-t / .01) * np.sin(2 * np.pi * 70 * t) + .25 * np.sin(2 * np.pi * 50 * t) * np.interp(t, [0, .02, .25, .35], [0, 1, .6, 0]) + fl(r.normal(size=len(t)), 1500, 'high') * np.exp(-t / .004) * .5, .6); t = T(4); h = sum(np.sin(2 * np.pi * 50 * k * t + k) * a for k, a in ((1, .5), (2, 1), (3, .7), (5, .4), (7, .3), (9, .2), (13, .12))) + fl(r.normal(size=len(t)), 2000, 'high') * .25; fx('hum_loop', h, .35)
    t = T(2.2); fx('feedback', np.tanh(np.sin(2 * np.pi * np.cumsum(1230 + 6 * np.sin(2 * np.pi * 4 * t)) / SR) * np.interp(t, [0, 1., 1.9, 2.2], [.02, 1, 1, 0]) * 1.6), .5); t = T(.12); fx('talkback', np.exp(-t / .003) * np.sin(2 * np.pi * 900 * t) + fl(r.normal(size=len(t)), [400, 3000], 'band') * .05, .3)
    t = T(.7); snap = sum(np.sin(2 * np.pi * f * t * (1 + .1 * np.exp(-t / .03))) * np.exp(-t / d) * a for f, d, a in ((196, .12, 1), (831, .05, .7), (2210, .02, .8), (3900, .012, .6))) + fl(r.normal(size=len(t)), 1500, 'high') * np.exp(-t / .008); fx('string_snap', snap, .7); t = T(.18); fx('pick_drop', np.sin(2 * np.pi * 3100 * t) * np.exp(-t / .012) + np.roll(np.sin(2 * np.pi * 3400 * t) * np.exp(-t / .008) * .5, int(.07 * SR)), .3)
    for k in range(3): t = T(.09); fx(f'peg_{k}', fl(r.normal(size=len(t)), [500 + 200 * k, 3800], 'band') * np.exp(-t / .014) + .5 * np.sin(2 * np.pi * (620 + 60 * k) * t) * np.exp(-t / .012), .3)
    for k in range(3): t = T(.14); f = 1900 + 140 * k; fx(f'sticks_{k}', sum(np.sin(2 * np.pi * f * q * t) * np.exp(-t / d) for q, d in ((1, .018), (2.42, .01), (3.9, .006))) + fl(r.normal(size=len(t)), 2500, 'high') * np.exp(-t / .003), .6)
    t = T(3.); fx('haze', fl(r.normal(size=len(t)), [900, 7000], 'band') * np.interp(t, [0, .2, 2.4, 3], [0, 1, .8, 0]), .35); t = T(1.2); servo = np.sin(2 * np.pi * np.cumsum(340 + 260 * np.sin(np.pi * t / 1.2)) / SR); fx('mover', (servo * .4 + fl(r.normal(size=len(t)), [300, 2500], 'band') * .5) * np.sin(np.pi * t / 1.2) ** .5, .2)
    t = T(.16); fx('reader_ok', np.sin(2 * np.pi * 1800 * t) * (t < .07) + np.sin(2 * np.pi * 2400 * t) * (t > .08), .3); t = T(.5); fx('reader_no', np.sign(np.sin(2 * np.pi * 420 * t)) * ((t < .14) | ((t > .2) & (t < .34))) * .5, .25); t = T(1.4); fx('horn', sum(np.sin(2 * np.pi * f * t + .4 * np.sin(2 * np.pi * f * 2 * t)) for f in (330, 392)) * np.interp(t, [0, .04, 1.2, 1.4], [0, 1, 1, 0]), .5)
    t = T(.5); fx('marker', fl(r.normal(size=len(t)), [1800, 6000], 'band') * (.5 + .5 * np.sin(2 * np.pi * 7 * t)) * np.interp(t, [0, .05, .4, .5], [0, 1, .8, 0]), .25); t = T(.6); fx('towel', fl(r.normal(size=len(t)), [200, 2400], 'band') * np.sin(np.pi * t / .6) ** 2, .25); t = T(2.); fx('air_brake', fl(r.normal(size=len(t)), [500, 9000], 'band') * np.exp(-t / .35) + fl(r.normal(size=len(t)), 200) * np.exp(-t / .1), .5)
    x = trim(g('398919')); fx('tap_turn', cut(x, 0, .5) * .6, .3); fx('suit', trim(g('391777'))[:int(1.2 * SR)], .4)
if __name__ == '__main__': beds(); steps(); small(); print(len(glob.glob(O + '/fx/*.wav')), 'small sounds')
