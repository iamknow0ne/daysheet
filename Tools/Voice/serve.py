#!/usr/bin/env python3
"""The voices of the people: Ming 3.0 on this Mac's graphics chip, behind a small door on 127.0.0.1. The game starts it and it ends with the game.
   serve.py PORT KEY [folder of the model] [folder of the samples]
   POST /say {"who": "gareth", "words": "...", "lang": "en", "feel": "amused", "steps": 10}  ->  16 bit mono sound, X-Rate says how fast it is played.   With "live": true the sound comes piece by piece while it is made.   GET /health"""
import json, os, sys, threading, time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import numpy as np
import mlx.core as mx
from mlx_audio.tts.utils import load_model
from mlx_audio.tts.models.bailingmm.bailingmm import MING3_TARGET_LANGUAGES, _add_period, ming3_instruction
from mlx_audio.utils import load_audio
H = os.path.dirname(os.path.abspath(__file__)); PORT, KEY = int(sys.argv[1]), sys.argv[2]; M = sys.argv[3] if len(sys.argv) > 3 else os.path.expanduser('~/Library/Application Support/iamknow0ne/Day Sheet/voices/ming'); C = sys.argv[4] if len(sys.argv) > 4 else H + '/cast'
# how a feeling is played: what is asked of the voice, and a sound before the words now and then
FEEL = dict(calm=({}, ''), amused=(dict(emotion='高兴'), '[Laughter]'), warm=(dict(speed='慢速'), ''), excited=(dict(emotion='高兴', speed='快速'), ''), proud=(dict(emotion='高兴'), ''), shy=(dict(volume='低'), '[Uhm]'), tired=(dict(speed='慢速', volume='低'), '[Sigh]'), sad=(dict(emotion='悲伤', speed='慢速'), '[Sigh]'), worried=(dict(emotion='恐惧'), ''), annoyed=(dict(emotion='厌恶'), '[Dissatisfaction-hnn]'), angry=(dict(emotion='愤怒'), ''), surprised=(dict(emotion='惊讶'), '[Surprise-oh]'), whisper=(dict(volume='低', speed='慢速'), ''))
OFTEN = dict(amused=.22, shy=.25, tired=.4, sad=.35, annoyed=.25, surprised=.4)
model = load_model(M); lock = threading.Lock(); texts = {}; rng = np.random.default_rng(); RATE = 44100
def sample(who): p = f'{C}/{who}'; texts.setdefault(who, open(p + '.txt', encoding='utf8').read() if os.path.exists(p + '.wav') else None); return p + '.wav', texts[who]
def finish(x):
    """no silence at the ends, everybody equally loud, no clicks"""
    loud = np.flatnonzero(np.abs(x) > .012)
    if len(loud) == 0: return x[:1]
    x = x[max(0, loud[0] - RATE // 60):loud[-1] + RATE // 12]; v = x[np.abs(x) > .03]; g = min(5, .13 / (np.sqrt(np.mean(v ** 2)) + 1e-6)) if len(v) else 1; x = np.tanh(x * g * 1.1) * .95; f = min(len(x) // 2, RATE // 120); r = np.linspace(0, 1, f); x[:f] *= r; x[-f:] *= r[::-1]; return x
def speak(who, words, lang, feel, steps, seed=None):
    wav, said = sample(who); how, tag = FEEL.get(feel, FEEL['calm'])
    if tag and rng.random() < OFTEN.get(feel, 0): words = tag + ' ' + words
    a = dict(text=words, lang_code=lang, ddpm_steps=steps, verbose=False)
    if how: a['instruct'] = ming3_instruction(**how)
    if said: a.update(ref_audio=wav, ref_text=said)
    most = 2.5 + len(words) * .13; x = None
    for go in range(2):
        mx.random.seed(int(rng.integers(1 << 30)) if seed is None else seed + go); r = next(model.generate(max_tokens=int(most * 12.5), **a)); x = finish(np.array(r.audio, dtype=np.float32).reshape(-1))
        if .15 < len(x) / RATE < most: break          # now and then it doesn't know when to stop: once more
    return x[:int(most * RATE)]
prompts = {}
def live(who, words, lang, feel, steps):
    """the same, handed over piece by piece: a piece is safe one step (80 ms) behind the end of what has been made"""
    wav, said = sample(who); how, tag = FEEL.get(feel, FEEL['calm'])
    if tag and rng.random() < OFTEN.get(feel, 0): words = tag + ' ' + words
    if said and who not in prompts: prompts[who] = model._encode_prompt_latent(load_audio(wav, sample_rate=RATE)); mx.eval(prompts[who])
    language = MING3_TARGET_LANGUAGES.get(lang); prompt = 'Please generate speech based on the following description.\n' + (f'Target language: {language}.\n' if language else ''); most = int((2.5 + len(words) * .13) * 12.5)
    mx.random.seed(int(rng.integers(1 << 30))); a = dict(prompt=prompt, text=_add_period(' '.join(words.split())), instruction=ming3_instruction(**how) if how else None, max_decode_steps=most, cfg=2.0, sigma=.25, temperature=0.0, flow_steps=steps)
    if said: a.update(prompt_text=said, prompt_latent=prompts[who])
    made = []; sent = None; keep = None; gain = None; F = RATE // 100; next_ = 5; STEP = 3528; k = np.linspace(0, 1, F)
    def level(x):
        n = len(x) // (2 * F); r = np.sqrt(np.mean(x[:n * 2 * F].reshape(n, -1) ** 2, axis=1) + 1e-9); v = r[r > .3 * r.max()]; return float(np.clip(.12 / np.sqrt(np.mean(v ** 2)), .4, 7)) if n and r.max() > .004 else 1.
    def piece(last):
        nonlocal sent, keep, gain
        x = np.array(model.audio.decode(mx.concatenate(made, axis=1), use_cache=False, last_chunk=True)[0][0], dtype=np.float32); g = level(x); loud = np.flatnonzero(np.abs(x) * g > .03)
        if len(loud) == 0: return None
        if sent is None: sent = max(0, loud[0] - RATE // 50); first = True
        else: first = False
        end = min(len(x), loud[-1] + RATE // 10) if last else len(x) - STEP
        if end - sent < F * 2: return None
        y = x[sent:end + F].copy()
        if keep is not None: y[:F] = keep * (1 - k) + y[:F] * k            # yesterday's end into today's beginning
        keep = y[-F:].copy() if not last and len(y) >= end - sent + F else None; y = y[:end - sent]; y = y * np.linspace(gain or g, g, len(y)); gain = g; y = np.tanh(y * 1.1) * .95
        if first: y[:F // 2] *= k[::2][:F // 2]
        if last: y[-F:] *= k[::-1]
        sent = end; return (np.clip(y, -1, 1) * 32767).astype('<i2').tobytes()
    for l, end in model.sample(**a):
        mx.eval(l); made.append(l)
        if len(made) >= next_ and not end:
            b = piece(False); next_ = len(made) + (4 if b is None else 6)
            if b: yield b
    b = piece(True)
    if b: yield b
class Door(BaseHTTPRequestHandler):
    protocol_version = 'HTTP/1.0'
    def log_message(self, *a): pass
    def out(self, code, body=b'', **h):
        self.send_response(code); [self.send_header(k.replace('_', '-'), str(v)) for k, v in h.items()]; self.send_header('Content-Length', str(len(body))); self.end_headers(); self.wfile.write(body)
    def do_GET(self): self.out(200 if self.path == '/health' else 404, b'ok')
    def do_POST(self):
        if self.headers.get('Authorization') != 'Bearer ' + KEY: return self.out(403)
        try:
            j = json.loads(self.rfile.read(int(self.headers['Content-Length']))); t = time.time()
            if j.get('live'):
                with lock:
                    self.send_response(200); self.send_header('X-Rate', str(RATE)); self.end_headers()
                    for b in live(str(j['who']), str(j['words'])[:400], j.get('lang', 'en'), j.get('feel', 'calm'), int(j.get('steps', 10))): self.wfile.write(b); self.wfile.flush()
                return
            with lock: x = speak(str(j['who']), str(j['words'])[:400], j.get('lang', 'en'), j.get('feel', 'calm'), int(j.get('steps', 8)))
            self.out(200, (np.clip(x, -1, 1) * 32767).astype('<i2').tobytes(), X_Rate=RATE, X_Took=round(time.time() - t, 2))
        except (BrokenPipeError, ConnectionResetError): pass
        except Exception as e: print('failed', repr(e), flush=True); self.out(500, repr(e).encode())
if __name__ == '__main__':
    with lock: list(live('theo' if os.path.exists(C + '/theo.wav') else '_', 'One, two.', 'en', 'calm', 4))
    print('ready', flush=True); ThreadingHTTPServer(('127.0.0.1', PORT), Door).serve_forever()
