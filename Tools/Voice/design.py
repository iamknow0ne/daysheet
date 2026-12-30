#!/usr/bin/env python3
"""Invents a voice for everybody in cast.json with Ming 3.0: each speaks one text in their own language, seven tries, and the best try becomes the sample all their later lines are spoken after.
   design.py [names...]      samples: cast/<name>.wav, what is said in them: cast/<name>.txt, how they were judged: cast/notes.json"""
import json, os, sys, time
import numpy as np, soundfile as sf
import mlx.core as mx
from mlx_audio.tts.utils import load_model
from mlx_audio.tts.models.bailingmm.bailingmm import ming3_instruction
H = os.path.dirname(os.path.abspath(__file__)); M = os.path.expanduser('~/Library/Application Support/iamknow0ne/Day Sheet/voices/ming'); C = H + '/cast'; os.makedirs(C, exist_ok=True)
def pitch(x, sr):
    """middle pitch of the voiced parts, how much it moves, and how much of the clip is voice"""
    n = int(sr * .04); out = []; loud = np.sqrt(np.mean(x ** 2)) + 1e-9
    for i in range(0, len(x) - n, n // 2):
        w = x[i:i + n] - x[i:i + n].mean(); r = np.sqrt(np.mean(w ** 2))
        if r < loud * .35: continue
        a = np.correlate(w, w, 'full')[n - 1:]; lo, hi = int(sr / 380), int(sr / 65); k = lo + int(a[lo:hi].argmax())
        if a[k] > .45 * a[0]: out.append(sr / k)
    return (float(np.median(out)), float(np.std(np.log2(out))) * 12, len(out)) if len(out) > 5 else (0, 0, 0)
def heard(x, sr, text):
    """what a machine understands of it against what should have been said: a sample with a word missing spoils every line after it (0: all there)"""
    import difflib, re, tempfile
    global ear
    try: ear
    except NameError:
        os.environ['HF_HUB_OFFLINE'] = '1'
        try:
            from mlx_audio.stt.utils import load_model as ears; ear = ears('mlx-community/parakeet-tdt-0.6b-v3')
        except Exception as e: ear = None; print('nobody listens:', e)
    if ear is None: return 0
    with tempfile.NamedTemporaryFile(suffix='.wav', delete=False) as f: p = f.name
    sf.write(p, x, sr); t = ear.generate(p).text; os.unlink(p); a, b = (re.sub(r'\W+', ' ', q.lower()).split() for q in (text, t)); return 1 - difflib.SequenceMatcher(None, a, b).ratio()
if __name__ == '__main__':
    cast = json.load(open(H + '/cast.json', encoding='utf8')); names = sys.argv[1:] or [n for n in cast if not os.path.exists(f'{C}/{n}.wav')]; model = load_model(M); notes = json.load(open(C + '/notes.json')) if os.path.exists(C + '/notes.json') else {}
    for n in names:
        n, _, only = n.partition('='); lang, style, text = cast[n]; best = None      # name=4: exactly the fourth try
        for seed in [int(only)] if only else range(1, 8):
            mx.random.seed(seed * 101 + len(n)); t0 = time.time(); r = next(model.generate(text=text, instruct=ming3_instruction(style=style), use_zero_spk_emb=True, lang_code=lang, verbose=False)); x = np.array(r.audio, dtype=np.float32).reshape(-1); sr = r.sample_rate; f, wide, voiced = pitch(x, sr); sec = len(x) / sr; pace = len(text) / max(.1, sec)
            woman = '女' in style; right = 150 < f < 300 if woman else 70 < f < 190; v = (2 if right else 0) + min(wide, 5) * .15 - abs(pace - 15) * .12 - (3 if sec > 22 or sec < 4 else 0); e = heard(x, sr, text); v -= e * 8; print(f'{n:8s} {seed} missed {e:.2f} {sec:5.1f} s in {time.time() - t0:4.1f} s, pitch {f:4.0f} Hz +-{wide:.1f}, {pace:4.1f} letters/s, {v:.2f}', flush=True)
            if best is None or v > best[0]: best = (v, x, sr, seed, f, pace)
        v, x, sr, seed, f, pace = best; sf.write(f'{C}/{n}.wav', x * min(1, .9 / (np.abs(x).max() + 1e-6)), sr); open(f'{C}/{n}.txt', 'w', encoding='utf8').write(text); notes[n] = dict(seed=seed, pitch=round(f), pace=round(pace, 1), lang=lang); json.dump(notes, open(C + '/notes.json', 'w'), indent=1)
