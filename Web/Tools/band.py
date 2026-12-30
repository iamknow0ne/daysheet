#!/usr/bin/env python3
"""The recordings, instrument by instrument, for the page: Assets/DS/Resources/Show/Music/<song>/*.ogg -> Build/band/<song>/NN.bin and Build/band/band.json. Ten seconds a piece, five small stereo files in it, two instruments in each. Tools/page/band.js plays them."""
import hashlib, json, math, os, subprocess, struct
from concurrent.futures import ThreadPoolExecutor
import numpy as np
W = os.path.realpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')); os.chdir(W); M = '../Assets/DS/Resources/Show/Music/'; R = 48000; SEG, LAP = 10, .1; F = '/opt/homebrew/bin/ffmpeg'
PAIRS = [('kick', 'snare', 6), ('toms', 'cymbals', 5), ('bass', 'gtrL', 5), ('gtrR', 'synth', 5), ('vox', 'click', 5)]; ORDER = [n for a, b, _ in PAIRS for n in (a, b)]
def read(p): return np.frombuffer(subprocess.run([F, '-v', 'error', '-i', p, '-ac', '1', '-ar', str(R), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32)
def small(x, q): return subprocess.run([F, '-v', 'error', '-f', 'f32le', '-ar', str(R), '-ac', '2', '-i', '-', '-c:a', 'libmp3lame', '-joint_stereo', '0', '-q:a', str(q), '-compression_level', '1', '-map_metadata', '-1', '-id3v2_version', '0', '-f', 'mp3', '-'], input=x.astype(np.float32).tobytes(), capture_output=True, check=True).stdout
book = {}
for song in ('cold', 'glass', 'signal'):
    src = [M + song + '/' + n + '.ogg' for n in ORDER]; v = hashlib.md5(''.join(f'{os.path.getsize(p)}' for p in src).encode() + open(__file__, 'rb').read()).hexdigest()[:8]; d = 'Build/band/' + song; note = d + '/note.json'
    if os.path.exists(note) and json.load(open(note))['v'] == v: book[song] = json.load(open(note)); print(song, 'is there'); continue
    os.makedirs(d, exist_ok=True); [os.remove(d + '/' + f) for f in os.listdir(d)]; a = [read(p) for p in src]; long = max(map(len, a)); lap = int(LAP * R); a = [np.pad(x, (lap, long - len(x) + lap + SEG * R)) for x in a]; n = math.ceil(long / (SEG * R))
    def one(k):
        i = k * SEG * R; l = SEG * R + 2 * lap; parts = [small(np.stack([a[2 * j][i:i + l], a[2 * j + 1][i:i + l]], 1), q) for j, (_, _, q) in enumerate(PAIRS)]; open(f'{d}/{k:02d}.bin', 'wb').write(struct.pack('<5I', *map(len, parts)) + b''.join(parts)); return sum(map(len, parts))
    with ThreadPoolExecutor(4) as ex: size = sum(ex.map(one, range(n)))
    book[song] = dict(n=n, v=v); json.dump(book[song], open(note, 'w')); print(song, n, 'pieces', round(size / 1e6, 1), 'MB,', round(size * 8 / 1000 / (long / R)), 'kbit/s')
json.dump(book, open('Build/band/band.json', 'w')); print(ORDER)
