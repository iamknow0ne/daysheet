#!/usr/bin/env python3
"""Records the written talks (Resources/Mind/talks.txt) for the browser, where nothing can speak by itself: Web/Voice/<language>/<name>.mp3 and the list Resources/Mind/spoken.txt.
   bake.py [who ...]      Lines that are there already are kept. A machine listens to every take (Parakeet, if it is on this Mac) and the one it understands best is used."""
import os, re, subprocess, sys, time, unicodedata, wave
H = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(H)); OUT = ROOT + '/Web/Voice'; only = sys.argv[1:]
M = os.path.expanduser('~/Library/Application Support/iamknow0ne/Day Sheet/voices/ming'); sys.argv = ['serve.py', '0', '-', M, H + '/cast']; sys.path.insert(0, H); os.environ['HF_HUB_OFFLINE'] = '1'
import numpy as np, serve
try:
    from mlx_audio.stt.utils import load_model as ears; ear = ears('mlx-community/parakeet-tdt-0.6b-v3')
except Exception as e: ear = None; print('nobody listens:', e)
def name(lang, who, words):
    h = 2166136261
    for b in f'{lang}|{who}|{words}'.encode(): h = ((h ^ b) * 16777619) & 0xffffffff
    return f'{lang}/{h:08x}'
def lines():
    who = None
    for l in open(ROOT + '/Assets/DS/Resources/Mind/talks.txt', encoding='utf8'):
        l = l.strip()
        if l.startswith('# '): who = l[2:]
        m = re.match(r'^[=<] (\w+) \| (.+?) \|\| (.+)$', l)
        if m: yield who, m[1], 'en', m[2]; yield who, m[1], 'fr', m[3]
NUM = set('zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen twenty thirty forty fifty sixty seventy eighty ninety hundred thousand million first half past un une deux trois quatre cinq sept huit neuf dix onze douze treize quatorze quinze seize vingt vingts trente quarante cinquante soixante cent cents mille millions et and h heure heures pm am'.split())
def plain(s): s = unicodedata.normalize('NFD', s.lower()); return ' '.join(w for w in re.sub(r'[^a-z0-9]+', ' ', ''.join(c for c in s if not unicodedata.combining(c))).split() if w not in NUM and not re.fullmatch(r'\d+(st|nd|rd|th|h|e|er)?', w))
def far(a, b):
    d = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        p, d[0] = d[0], i
        for j, y in enumerate(b, 1): p, d[j] = d[j], min(d[j] + 1, d[j - 1] + 1, p + (x != y))
    return d[-1] / max(6, len(a))
def heard(x, words):
    if ear is None: return 0
    import mlx.core as mx, tempfile
    with tempfile.NamedTemporaryFile(suffix='.wav', delete=False) as f: p = f.name
    save(x, p); t = ear.generate(p).text; os.unlink(p); return far(plain(words), plain(t))
def save(x, p):
    w = wave.open(p, 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(serve.RATE); w.writeframes((np.clip(x, -1, 1) * 32767).astype('<i2').tobytes()); w.close()
def said(s): return s.replace('—', ', ').replace('…', '...').replace('«', '').replace('»', '').replace('"', '').strip()
ALL = list(lines()); done = bad = 0; t0 = time.time()
for who, feel, lang, words in ALL:
    n = name(lang, who, words); p = f'{OUT}/{n}.mp3'
    if os.path.exists(p) or only and who not in only: continue
    os.makedirs(os.path.dirname(p), exist_ok=True); best = None; s = said(words); s = re.sub(r'^\.\.\.\s*', '', s)
    for go in range(4):
        x = serve.speak(who, s, lang, feel if go < 3 else 'calm', 10, seed=1000 * go + 7); sec = len(x) / serve.RATE; e = heard(x, s); slow = max(0, sec - (1.6 + len(s) * .085)) * .1; e += slow
        if best is None or e < best[0]: best = (e, x)
        if e < .1: break
    save(best[1], '/tmp/ds_bake.wav' if False else OUT + f'/_take{os.getpid()}.wav'); subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', OUT + f'/_take{os.getpid()}.wav', '-ar', '24000', '-ac', '1', '-b:a', '40k', p], check=True); done += 1
    if best[0] > .2: bad += 1; print(f'{best[0]:.2f} {who} {lang} {words[:90]}', flush=True)
    if done % 50 == 0: print(f'{done} lines, {time.time() - t0:.0f} s', flush=True)
if os.path.exists(OUT + f'/_take{os.getpid()}.wav'): os.remove(OUT + f'/_take{os.getpid()}.wav')
have = {name(l, w, t) for w, f, l, t in ALL}; there = sorted(n for n in have if os.path.exists(f'{OUT}/{n}.mp3')); open(ROOT + '/Assets/DS/Resources/Mind/spoken.txt', 'w').write('\n'.join(there) + '\n')
for l in ('en', 'fr'):
    for f in os.listdir(f'{OUT}/{l}') if os.path.isdir(f'{OUT}/{l}') else []:
        if f'{l}/{f[:-4]}' not in have: os.remove(f'{OUT}/{l}/{f}')
print(f'{done} recorded, {bad} doubtful, {len(there)} of {len(have)} there')
