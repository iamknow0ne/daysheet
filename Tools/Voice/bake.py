#!/usr/bin/env python3
"""The voices of the browser version, where nothing can speak by itself: Web/Voice/<language>/<name>.mp3 and the list Resources/Mind/spoken.txt.
   First   Tools/quiet.sh record     speaks every written line (tmp/takes/*.wav) with the voices of the game (Supertonic 3).
   Then    Tools/Voice/.venv/bin/python Tools/Voice/bake.py
   A machine listens to every take (Parakeet, if it is on this Mac); lines it does not understand are spoken again, up to three times, and the best take is kept.
   bake.py --ears off     only makes the small files."""
import os, re, shutil, subprocess, sys, tempfile, time, unicodedata
from concurrent.futures import ThreadPoolExecutor
H = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(H)); OUT = ROOT + '/Web/Voice'; IN = ROOT + '/tmp/takes'; KEEP = ROOT + '/tmp/kept'; os.environ['HF_HUB_OFFLINE'] = '1'; ear = None
if 'off' not in sys.argv:
    try:
        from mlx_audio.stt.utils import load_model as ears; ear = ears('mlx-community/parakeet-tdt-0.6b-v3')
    except Exception as e: print('nobody listens:', e)
NUM = set('zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen twenty thirty forty fifty sixty seventy eighty ninety hundred thousand million first half past un une deux trois quatre cinq sept huit neuf dix onze douze treize quatorze quinze seize vingt vingts trente quarante cinquante soixante cent cents mille millions et and h heure heures pm am'.split())
def plain(s): s = unicodedata.normalize('NFD', s.lower()); return ' '.join(w for w in re.sub(r'[^a-z0-9]+', ' ', ''.join(c for c in s if not unicodedata.combining(c))).split() if w not in NUM and not re.fullmatch(r'\d+(st|nd|rd|th|h|e|er)?', w))
def far(a, b):
    d = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        p, d[0] = d[0], i
        for j, y in enumerate(b, 1): p, d[j] = d[j], min(d[j] + 1, d[j - 1] + 1, p + (x != y))
    return d[-1] / max(6, len(a))
wav = lambda n: IN + '/' + n.replace('/', '_') + '.wav'; ALL = [l.rstrip('\n').split('\t') for l in open(IN + '/list.tsv', encoding='utf8')]; L = {l[0]: l for l in ALL}
def small(n):
    p = f'{OUT}/{n}.mp3'; os.makedirs(os.path.dirname(p), exist_ok=True); subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', wav(n), '-ar', '24000', '-ac', '1', '-b:a', '32k' if L[n][5:] == ['small'] else '40k', p], check=True)
def listen(names):
    r = {}; t = time.time()
    for i, n in enumerate(names, 1):
        try: r[n] = far(plain(L[n][4]), plain(ear.generate(wav(n)).text))
        except Exception as e: r[n] = 1
        if i % 500 == 0: print(i, 'heard', int(time.time() - t), 's', flush=True)
    return r
there = [n for n in L if os.path.exists(wav(n))]; mp3 = lambda n: f'{OUT}/{n}.mp3'; new = [n for n in there if not os.path.exists(mp3(n)) or os.path.getmtime(mp3(n)) < os.path.getmtime(wav(n))]; print(len(L), 'lines,', len(there), 'spoken,', len(new), 'new', flush=True)
hear = [n for n in new if L[n][5:] != ['small']]      # small talk is too short to judge by letters
if ear and hear:
    os.makedirs(KEEP, exist_ok=True); best = listen(hear); print('letters wrong per hundred: %.1f' % (100 * sum(best.values()) / len(best)), flush=True)
    for go in range(3):
        bad = [n for n in hear if best[n] > .16]; print('round', go, 'doubtful', len(bad), flush=True)
        if not bad: break
        for n in bad: shutil.copy(wav(n), KEEP)
        open(IN + '/again.txt', 'w').write('\n'.join(bad) + '\n'); subprocess.run(['bash', ROOT + '/Tools/quiet.sh', 'record', 'tmp/takes/again.txt'], cwd=ROOT, stdout=subprocess.DEVNULL)
        now = listen(bad)
        for n in bad:
            if now[n] < best[n]: best[n] = now[n]
            else: shutil.copy(KEEP + '/' + os.path.basename(wav(n)), wav(n))
    for n in sorted(hear, key=lambda n: -best[n])[:40]: print('%.2f' % best[n], L[n][1], L[n][2], L[n][4][:90])
    print('letters wrong per hundred: %.1f' % (100 * sum(best.values()) / len(best)))
with ThreadPoolExecutor(6) as x: list(x.map(small, new))
open(ROOT + '/Assets/DS/Resources/Mind/spoken.txt', 'w').write('\n'.join(sorted(there)) + '\n')
for l in ('en', 'fr'):
    for f in os.listdir(f'{OUT}/{l}'):
        if f'{l}/{f[:-4]}' not in L: os.remove(f'{OUT}/{l}/{f}')
print(len(there), 'files')
