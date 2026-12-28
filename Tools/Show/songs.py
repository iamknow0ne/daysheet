# The set, written down. A bar is a string of tokens on a grid; drums are one string per piece. Everything here is original.
#   0m palm mute on the lowest string, 5 open fret 5, 2:7 string 2 fret 7, P3 power chord, C:0,0,0,2 any shape, x dead, H7 harmonic, - hold, . silence, ~ vibrato, / slide in, l legato
import re, numpy as np

DROP_A = [33, 40, 45, 50, 55, 59, 64]; DROP_FS = [30, 37, 42, 47, 52, 56, 61, 66]; DROP_E = [28, 35, 40, 45, 50, 54, 59, 64]; STD_D = [38, 45, 50, 55, 59, 64]; STD_E = [40, 45, 50, 55, 59, 64]
hz = lambda m: 440 * 2 ** ((np.asarray(m, float) - 69) / 12)


class Sec:
    def __init__(s, name, bars, kind, energy, g=None, gl=None, gr=None, d=None, bass='g', grid=16, beats=4, bpm=None, lead=None, clean=None, pads=None, seq=None, vox=None, sing=None, drops=(), rise=False, amp=1., fill=None, tight=.5, hush=False, who='R'):
        s.__dict__.update(locals()); del s.__dict__['s']


def rep(x, bars):
    """A list of bars repeated to the length of the section."""
    x = x if isinstance(x, list) else [x]; return [x[i % len(x)] for i in range(bars)]


def tokens(bar): return bar.split()


def guitar(bars, t0, step, tune, steps, rng, tight=.5, vel=.9):
    """Bars of tokens to string events."""
    flat = [t for b in bars for t in (tokens(b) + ['.'] * steps)[:steps]]; ev = []; n = len(flat)
    for i, k in enumerate(flat):
        if k in '.-': continue
        j = i + 1
        while j < n and flat[j] == '-': j += 1
        t = t0 + i * step; L = (j - i) * step * .985; m = 'm' in k; o = {}
        if '~' in k: o['vib'] = .007
        if '/' in k: o['slide'] = .0011
        down = (i % 2 == 0); v = vel * (1.06 if i % 4 == 0 else .97 if down else .92); jit = rng.normal(0, .0021)
        if m: o['tight'] = tight; L = min(L, step * 1.0)
        if k == 'x' or k.startswith('x'):
            for s in (0, 1, 2): ev.append((t + jit + s * .0006, s, 0, v * .7, .03, 2, o))
            continue
        if k[0] == 'H': ev.append((t + jit, 0 if ':' not in k else int(k[1]), 0, v, L, 4, dict(o, n=int(re.sub(r'\D', '', k.split(':')[-1] if ':' in k else k[1:]))))); continue
        if k[0] == 'P': f = int(re.match(r'P(\d+)', k)[1]); shape = [(s, f) for s in (0, 1, 2)]
        elif k[0] == 'C': shape = [(s, int(re.sub(r'\D', '', q))) for s, q in enumerate(k[2:].split(',')) if re.sub(r'\D', '', q) != '']
        else: q = re.match(r'(?:(\d):)?(\d+)', k); shape = [(int(q[1] or 0), int(q[2]))]
        for c, (s, f) in enumerate(shape if down else shape[::-1]): ev.append((t + jit + c * rng.uniform(.0008, .0024), s, f, v * (1 - .05 * c) * (1. if len(shape) == 1 else .8), L, 1 if m else 3 if 'l' in k else 0, o))
    return ev


def place(midi, tune, lo=2, hi=17, prefer=9):
    """Where a guitarist would play a note."""
    best = None
    for s, b in enumerate(tune):
        f = midi - b
        if lo <= f <= hi and (best is None or abs(f - prefer) < abs(best[1] - prefer)): best = (s, f)
    return best or (len(tune) - 1, midi - tune[-1])


def lead(notes, t0, step, tune, rng, vel=.9):
    ev = []; last = None
    for q in notes:
        i, m, d = q[:3]; o = q[3] if len(q) > 3 else ''
        s, f = place(m, tune) if last is None or 'l' not in o else (last, m - tune[last]); last = s; x = {}
        if '~' in o: x['vib'] = .009
        if '/' in o: x['slide'] = .0016
        ev.append((t0 + i * step + rng.normal(0, .004), s, f, vel, d * step * .97, 3 if 'l' in o else 1 if 'm' in o else 0, x))
    return ev


R = lambda s, n: ' '.join([s] * n)
D = dict  # a drum bar

# ------------------------------------------------------------------ 1. Cold Start: seven strings, drop A, fast, a chorus that opens
A1 = '0m . 0m 0m P3 . 0m 0m 0m . P1 - 0m . 0m 0m'; A2 = '0m . 0m 0m P5 . 0m 0m P3 - P1 - 0m . x .'; A4 = '0m . 0m 0m 2:7 . 2:8 . 2:7 . 2:5 . P1 - - -'
V1 = '0m 0m . 0m . . 0m . 0m 0m . 0m . . P1 .'; V2 = '0m 0m . 0m . . 0m . 0m . 0m . P3 - P1 -'; V4 = '0m 0m . 0m . . 0m . P6 - - - P5 - - -'
thr = D(k='x.xx..x.x.xx..x.', s='....X.......X...', hatb='x...x...x...x...'); dbeat = D(k='x..x..x.x..x..x.', s='....X.......X...', crash2='x...x...x...x...')
vd = D(k='g', s='....X..g.g..X..g', ride='x...x...x...x...'); vd2 = D(k='g', s='....X..g.g..X.gg', hat='x.x.x.x.x.x.x.x.')
blast = D(k='x.x.x.x.x.x.x.x.', s='.x.x.x.x.x.x.x.x', ride='x.x.x.x.x.x.x.x.'); dk = D(k='xxxxxxxxxxxxxxxx', s='....X.......X...', crash1='x...x...x...x...')
ch1 = D(k='x.....x...x.....', s='........X.......', crash1='x.......x.......', hato='....x.......x...'); ch2 = D(k='x..x..x...x..x..', s='........X.....g.', crash2='x...x...x...x...')
f1 = D(k='x.......x.......', s='x.xxx...........', t1='.....xxx........', t2='........xxx.....', t4='...........xxxxx'); f2 = D(k='xxxxxxxxxxxxxxxx', s='x..x..x..x..x.xx')
B1 = '0m . . 0m . . 0m . . . . . 0m 0m 0m .'; B2 = '. . 0m . 0m . . . H7~ - - - - - . .'; B3 = '0m . . 0m . . 0m . . . . . 0m . P1 -'; B4 = '. . 0m 0m . . 0m . P3/ - - - P1 - - -'
bd = D(k='g', s='........X.......', china='x...x...x...x...'); bdx = D(k='g', s='........X.....gg', china='x...x...x...x...', t4='............x...')
COLD = dict(id='cold', title='Cold Start', bpm=178, tune=DROP_A, bass=[21, 28, 33, 38, 43], key='A minor', secs=[
    Sec('Tape', 6, 'intro', .15, pads=[(0, 96, [33, 40, 45, 52], .8)], seq=[(i * 4, m, .5, (-1) ** i * .6) for i, m in enumerate([69, 76, 72, 77, 69, 76, 71, 74] * 3)], rise=True, d=[{}] * 5 + [D(foot='x...x...x...x...')], bass=None),
    Sec('Riff', 8, 'riff', .85, g=[A1, A2, A1, A4], d=[dict(thr, crash1='x...............')] + [thr] * 6 + [f1], drops=(0,)),
    Sec('Verse', 16, 'verse', .6, g=[V1, V2, V1, V4], d=[vd, vd, vd, vd2] * 3 + [vd, vd, vd, f2], vox=[(0, 'w ay k | i n | dh u | d ar k', 2.6), (32, 'w air | i z | dh u | d aw', 2.6), (64, 'n ay m | u v | dh u | t ow n', 2.6), (96, 'eye | n oo | b ee | f aw', 2.6), (128, 'dh u | s ay m | w eye t | r oo m', 2.6), (160, 'dh u | s ay m | b ee r', 3.4), (192, 'oo | t er n d | dh u | l eye t s', 2.6), (224, 'a n d | l e f t | m ee | h ee r', 3.)]),
    Sec('Lift', 8, 'pre', .75, g=[R('P8', 16), R('P8', 16), R('P3', 16), R('P3', 16), R('P5', 16), R('P5', 16), R('P10', 16), 'P10 P10 P10 P10 P10 P10 P10 P10 P7 P7 P7 P7 . . . .'], d=[blast] * 4 + [dk] * 3 + [f2], pads=[(0, 32, [53, 60, 65], .6), (32, 32, [48, 55, 64], .6), (64, 32, [50, 57, 65], .6), (96, 28, [55, 62, 71], .7)], rise=True, bass='root'),
    Sec('Chorus', 16, 'chorus', 1., g=['C:8,8,8,10 - - - - - P8 - - - P8 - - - P8m P8m', 'C:8,8,8,10 - - - - - - - P7 - - - P5 - - -', 'C:0,0,0,2 - - - - - P0 - - - P0 - - - 0m 0m', 'C:0,0,0,2 - - - - - - - P3 - - - P1 - - -', 'C:3,3,3,5 - - - - - P3 - - - P3 - - - P3m P3m', 'C:3,3,3,5 - - - - - - - P5 - - - P7 - - -', 'C:10,10,10,12 - - - - - P10 - - - P10 - - - P10m P10m', 'C:10,10,10,12 - - - P7 - - - P8 - - - P7 - - -'],
        d=[ch1, ch2] * 7 + [ch1, f1], pads=[(0, 32, [53, 60, 67, 69], .8), (32, 32, [57, 60, 64, 71], .8), (64, 32, [48, 60, 64, 67], .8), (96, 32, [55, 59, 62, 69], .8)] * 1 + [(128, 32, [53, 60, 67, 69], .8), (160, 32, [57, 60, 64, 71], .8), (192, 32, [48, 60, 64, 67], .8), (224, 32, [55, 59, 62, 69], .8)],
        lead=[(0, 72, 12, '~'), (12, 74, 4, ''), (16, 76, 16, '~'), (32, 76, 8, ''), (40, 77, 8, 'l'), (48, 74, 16, '~'), (64, 72, 12, '~'), (76, 74, 4, ''), (80, 76, 8, ''), (88, 79, 8, '/'), (96, 78, 4, ''), (100, 79, 12, '~'), (112, 74, 16, '~'), (128, 81, 12, '~/'), (140, 79, 4, ''), (144, 76, 16, '~'), (160, 76, 8, ''), (168, 77, 8, 'l'), (176, 74, 16, '~'), (192, 72, 8, ''), (200, 76, 8, ''), (208, 79, 16, '~'), (224, 83, 16, '~/'), (240, 79, 15, '~')],
        sing=[(0, 12, 48), (12, 4, 50), (16, 16, 52), (32, 8, 52), (40, 8, 53), (48, 14, 50), (64, 12, 48), (76, 4, 50), (80, 16, 52), (96, 28, 50), (128, 12, 53), (140, 4, 55), (144, 16, 52), (160, 8, 52), (168, 8, 53), (176, 14, 50), (192, 12, 48), (204, 4, 50), (208, 16, 52), (224, 28, 55)], vox=[(0, 'k oh l d', 6.), (6, 's t ar t', 7.), (128, 'k oh l d', 6.), (134, 's t ar t', 7.)]),
    Sec('Riff again', 4, 'riff', .85, g=[A1, A2, A1, 'P1 - - - P1 - - - P1 - . . . . . .'], d=[thr, thr, thr, D(k='x...x...x.......', s='x...x...x.......', crash1='x...x...........', choke='........x.......')]),
    Sec('Call', 2, 'silence', .05, g=['. . . . . . . . . . . . . . . .'], d=[{}, {}], vox=[(6, 'w air', 5.), (12, 'ar', 5.), (18, 'w ee', 9.)], bass=None, hush=True),
    Sec('Breakdown', 16, 'breakdown', 1., g=[B1, B2, B3, B4], d=[bd, bd, bd, bdx] * 3 + [bd, bd, bd, f2], drops=(0, 64, 128, 192), vox=[(0, 'argh', 6.), (64, 'w air | ar | w ee', 4.), (128, 'argh', 8.)], tight=.75, amp=1.05),
    Sec('Last chorus', 8, 'chorus', 1., g=['C:8,8,8,10 - - - - - P8 - - - P8 - - - P8m P8m', 'C:8,8,8,10 - - - - - - - P7 - - - P5 - - -', 'C:0,0,0,2 - - - - - P0 - - - P0 - - - 0m 0m', 'C:0,0,0,2 - - - - - - - P3 - - - P1 - - -', 'C:3,3,3,5 - - - - - P3 - - - P3 - - - P3m P3m', 'C:3,3,3,5 - - - - - - - P5 - - - P7 - - -', 'C:10,10,10,12 - - - - - P10 - - - P10 - - - P10m P10m', 'P10 - - - P7 - - - P3 - - - P1 - - -'], d=[dk] * 7 + [f2], pads=[(0, 32, [53, 60, 67, 69], .8), (32, 32, [57, 60, 64, 71], .8), (64, 32, [48, 60, 64, 67], .8), (96, 32, [55, 59, 62, 69], .8)],
        lead=[(0, 84, 12, '~/'), (12, 83, 4, ''), (16, 81, 16, '~'), (32, 76, 8, ''), (40, 77, 8, 'l'), (48, 81, 16, '~'), (64, 84, 12, '~'), (76, 86, 4, ''), (80, 88, 16, '~/'), (96, 86, 12, '~'), (108, 83, 4, ''), (112, 79, 16, '~')], sing=[(0, 12, 53), (12, 4, 55), (16, 16, 57), (32, 16, 52), (48, 14, 53), (64, 12, 52), (76, 4, 53), (80, 16, 55), (96, 28, 55)]),
    Sec('End', 3, 'outro', .5, g=['P0 - - - - - - - - - - - - - - -', '- - - - - - - - - - - - - - - -', '- - - - - - . . . . . . . . . .'], d=[D(k='x...............', crash1='x...............', crash2='x...............', t4='x...............'), {}, {}], drops=(0,)),
])

# ------------------------------------------------------------------ 2. Slow Glass: eight strings, drop F sharp, a clean start, a riff of seven against four
cell = '0m . . 0m 0m . . 0m . P5 - . x .'
def poly(cell, bars, tail): f = (tokens(cell) * 20)[:bars * 16 - len(tokens(tail))] + tokens(tail); return [' '.join(f[i * 16:i * 16 + 16]) for i in range(bars)]
G2 = poly(cell, 4, '0m 0m . 0m P1 - P3 -'); G2b = poly(cell, 4, 'P8 - - - P7 - P6 -')
arp = lambda C: [(i * 2, C[k], 10) for i, k in enumerate([0, 2, 3, 4, 3, 5, 4, 2])]
CL = [[42, 49, 57, 61, 64, 68], [38 + 12, 57, 61, 64, 66, 69], [45, 52, 57, 61, 64, 71], [40, 52, 56, 59, 66, 68]]
clean4 = [(a + 16 * b, m, d) for b, C in enumerate(CL) for a, m, d in arp(C)]
sd = D(k='g', s='........X.......', hatb='x...x...x...x...'); sd2 = D(k='g', s='........X..g..g.', ride='x...x...x...x...'); amb = D(rim='........x.......', bell='x.......x...x...', k='x.........x.....')
c2 = D(k='x..x......x..x..', s='........X.......', crash1='x...x...x...x...'); c2b = D(k='x..x..x...x..x.x', s='........X.....x.', crash2='x...x...x...x...')
PD = lambda n=1, v=.8: [(i * 64 + a, 16, C, v) for i in range(n) for a, C in ((0, [42, 57, 61, 68]), (16, [50, 57, 61, 66]), (32, [45, 57, 64, 71]), (48, [40, 56, 59, 66]))]
GLASS = dict(id='glass', title='Slow Glass', bpm=118, tune=DROP_FS, bass=[30, 37, 42, 47, 52], key='F sharp minor', secs=[
    Sec('Glass', 8, 'intro', .2, clean=clean4 + [(a + 64, m, d) for a, m, d in clean4], pads=PD(2, .6), d=[{}] * 4 + [D(bell='x.......x.......'), amb, amb, D(k='x.........x.....', s='............ggxX', hato='............x...')], sing=[(64, 16, 49), (80, 14, 52), (96, 16, 49), (112, 14, 47)], bass=None),
    Sec('Riff in seven', 8, 'riff', .85, g=G2 + G2b, d=[dict(sd, crash1='x...............')] + [sd] * 6 + [D(k='g', s='........X.x.xx..', t2='............x.x.', t4='..............xx')], drops=(0,), tight=.65),
    Sec('Verse', 16, 'verse', .55, gl=[' '.join(['.'] * 16)] * 8 + G2 + G2b, gr=G2 + G2 + G2 + G2b, clean=clean4 + [(a + 64, m, d) for a, m, d in clean4], who='L', d=[sd2] * 15 + [D(k='g', s='....x...X...xxxx')], sing=[(0, 14, 49), (16, 8, 50), (24, 8, 49), (32, 14, 45), (48, 14, 47), (64, 14, 49), (80, 8, 52), (88, 8, 50), (96, 14, 49), (112, 14, 47)], vox=[(128, 's l oh', 6.), (136, 'g l a s', 6.), (160, 'oo | s ee | dh u | r oh d', 4.), (192, 's l oh', 6.), (200, 'g l a s', 6.), (224, 'oo | d oh n t | s ee | m ee', 4.)], tight=.65),
    Sec('Chorus', 16, 'chorus', 1., g=['C:8,8,8,10 - - - - - - - - - P8 - - - P8 -', 'C:8,8,8,10 - - - - - - - P7 - - - P5 - - -', 'C:3,3,3,5 - - - - - - - - - P3 - - - P3 -', 'C:3,3,3,5 - - - - - - - P5 - - - P7 - - -', 'C:0,0,0,2 - - - - - - - - - P0 - - - P0 -', 'C:0,0,0,2 - - - - - - - 0m . 0m 0m P3 - - -', 'C:10,10,10,12 - - - - - - - - - P10 - - - P10 -', 'C:10,10,10,12 - - - - - - - P8 - - - P7 - - -'], d=[c2, c2b] * 7 + [c2, D(k='xxxxxxxxxxxxxxxx', s='x...x...x.x.xxxx', crash1='x...............')], pads=[(i * 32 + 128 * j, 32, C, .9) for j in (0, 1) for i, C in enumerate(([50, 57, 61, 66], [45, 57, 64, 71], [42, 57, 61, 68], [52, 59, 64, 68]))],
        lead=[(0, 78, 14, '~'), (14, 76, 2, ''), (16, 73, 16, '~'), (32, 76, 14, '~'), (46, 73, 2, 'l'), (48, 71, 16, '~'), (64, 73, 8, ''), (72, 76, 8, ''), (80, 80, 16, '~/'), (96, 78, 8, ''), (104, 76, 8, 'l'), (112, 71, 16, '~'), (128, 81, 14, '~/'), (142, 80, 2, ''), (144, 78, 16, '~'), (160, 76, 14, '~'), (174, 73, 2, 'l'), (176, 71, 16, '~'), (192, 73, 8, ''), (200, 80, 8, '/'), (208, 85, 16, '~/'), (224, 83, 16, '~'), (240, 80, 15, '~')],
        sing=[(0, 14, 54), (14, 2, 52), (16, 14, 49), (32, 14, 52), (46, 2, 49), (48, 14, 47), (64, 8, 49), (72, 8, 52), (80, 14, 56), (96, 8, 54), (104, 8, 52), (112, 14, 47), (128, 14, 54), (142, 2, 56), (144, 14, 54), (160, 14, 52), (176, 14, 47), (192, 8, 49), (200, 8, 52), (208, 14, 56), (224, 28, 52)]),
    Sec('Under the ice', 8, 'bridge', .25, clean=clean4 + [(a + 64, m, d) for a, m, d in clean4], pads=PD(2, .8), seq=[(i * 2, [73, 80, 85, 78, 76, 80, 83, 76][i % 8], .35, .7 * (-1) ** i) for i in range(64)], d=[{}, {}, amb, amb, amb, amb, D(k='x...x...x...x...', t4='x.x.x.x.x.x.x.x.'), D(k='x.x.x.x.x.x.x.x.', t4='x.x.x.x.x.x.....', s='x.x.x.x.xxxxxxxx')], rise=True, bass=None),
    Sec('Line', 12, 'solo', .9, gr=G2 + G2b + G2, gl=G2 + G2b + G2, who='L', d=[dict(sd, crash2='x...............')] + [sd] * 10 + [D(k='g', s='x.x.X.x.x.x.xxxx')], tight=.65,
        lead=[(i + 16 * b, m, 1, 'l' if i % 4 else '') for b, C in enumerate([[73, 76, 80, 85], [74, 78, 81, 86], [73, 76, 81, 85], [71, 76, 80, 83]]) for i, m in enumerate([C[0], C[1], C[2], C[3], C[2], C[1]] * 2 + [C[0], C[1], C[2], C[3]])] + [(64, 85, 12, '~/'), (76, 83, 2, ''), (78, 81, 2, 'l'), (80, 80, 14, '~'), (96, 78, 6, ''), (102, 80, 2, 'l'), (104, 81, 8, '~'), (112, 83, 8, ''), (120, 88, 8, '~/')] + [(128 + i + 16 * b, m, 1, 'l' if i % 3 else '') for b, C in enumerate([[73, 80, 85], [74, 81, 86], [76, 81, 88]]) for i, m in enumerate(C * 5 + C[:1])] + [(176, 90, 14, '~/')], pads=PD(3, .5), drops=(0,)),
    Sec('Chorus again', 8, 'chorus', 1., g=['C:8,8,8,10 - - - - - - - - - P8 - - - P8 -', 'C:8,8,8,10 - - - - - - - P7 - - - P5 - - -', 'C:3,3,3,5 - - - - - - - - - P3 - - - P3 -', 'C:3,3,3,5 - - - - - - - P5 - - - P7 - - -', 'C:0,0,0,2 - - - - - - - - - P0 - - - P0 -', 'C:0,0,0,2 - - - - - - - 0m . 0m 0m P3 - - -', 'C:10,10,10,12 - - - - - - - - - P10 - - - P10 -', 'C:10,10,10,12 - - - - - - - P8 - - - P7 - - -'], d=[D(k='x.xxx.xxx.xxx.xx', s='........X.......', crash1='x...x...x...x...')] * 7 + [f2], pads=[(i * 32, 32, C, .9) for i, C in enumerate(([50, 57, 61, 66], [45, 57, 64, 71], [42, 57, 61, 68], [52, 59, 64, 68]))],
        lead=[(0, 90, 14, '~/'), (14, 88, 2, ''), (16, 85, 16, '~'), (32, 88, 14, '~'), (46, 85, 2, 'l'), (48, 83, 16, '~'), (64, 85, 8, ''), (72, 88, 8, ''), (80, 92, 16, '~/'), (96, 90, 8, ''), (104, 88, 8, 'l'), (112, 83, 16, '~')], sing=[(0, 14, 54), (16, 14, 56), (32, 14, 52), (48, 14, 47), (64, 8, 49), (72, 8, 52), (80, 14, 56), (96, 8, 54), (104, 8, 52), (112, 14, 52)]),
    Sec('Melt', 4, 'outro', .2, g=['P0 - - - - - - - - - - - - - - -', '- - - - - - - - . . . . . . . .', '.', '.'], clean=[(a + 32, m, d) for a, m, d in clean4[:16]], pads=PD(1, .7), d=[D(k='x...............', crash1='x...............', crash2='x...............'), {}, {}, {}]),
])

# ------------------------------------------------------------------ 3. No Signal: eight strings, drop E, slow, the heaviest one. Thirty-two steps to the bar.
N1 = 'P0 - - - - - - - . . 0m 0m . . 0m . P1/ - - - - - P0 - . . 0m . 0m 0m 0m .'; N2 = 'P0 - - - - - - - . . 0m 0m . . 0m . P6 - - - P5 - - - P1 - - - . . . .'
N3 = 'P0 - - - - - - - . . 0m 0m . . 0m . P1/ - - - - - P0 - . . 0m . 0m . 0m .'; N4 = '0m . . 0m . . 0m . . 0m . . 0m . . . 3:7 - 3:6 - 3:2 - 3:1 - P1 - - - P0 - - -'
W1 = '0m . . . . . 0m . . . . . . . 0m . . . . . 0m . . . . . . . 0m 0m . .'; W2 = '0m . . . . . 0m . . . . . . . . . 0:12 - - - 0:13 - - - . . . . . . . .'
K1 = '0m . . . 0m . . . . . 0m . . . . . . . 0m . 0m . . . . . . . . . 0m 0m'; K2 = '0m . . . 0m . . . . . 0m . . . . . 0m 0m 0m 0m . . 0m . P1/ - - - - - . .'; K4 = '. . 0m 0m 0m . . . 0m 0m 0m . . . . . P0 - - - P1 - - - H5~ - - - - - - -'
Z1 = 'P0 - - - - - . . . . . . 0m 0m 0m 0m . . . . . . . . P1/ - - - P0 - - -'; Z2 = 'P0 - - - - - . . . . . . . . . . 0m 0m 0m 0m 0m 0m 0m 0m . . . . x . x .'
hd = D(k='g', s='................X...............', china='x.......x.......x.......x.......'); hr = D(k='g', s='................X.........g...g.', ride='x...x...x...x...x...x...x...x...'); hh = D(k='g', s='................X...............', hato='x.......x.......x.......x.......')
f3 = D(k='x...x...x...x...................', t1='................xxxx............', t2='....................xxxx........', t3='........................xxxx....', t4='............................xxxx', s='....x...x...x...................')
bl2 = D(k='x.x.x.x.x.x.x.x.x.x.x.x.x.x.x.x.', s='.x.x.x.x.x.x.x.x.x.x.x.x.x.x.x.x', crash1='x.......x.......x.......x.......', ride='x.x.x.x.x.x.x.x.x.x.x.x.x.x.x.x.')
SIGNAL = dict(id='signal', title='No Signal', bpm=70, tune=DROP_E, bass=[28, 35, 40, 45, 50], key='E phrygian', secs=[
    Sec('Searching', 4, 'intro', .15, grid=32, pads=[(0, 64, [40, 47, 52, 53], .8), (64, 60, [40, 48, 52, 55], .8)], seq=[(i * 2, [76, 77, 76, 83, 76, 72, 71, 76][i % 8], .45 * min(1, i / 20), (-1) ** i * .8) for i in range(62)], rise=True, d=[{}, {}, D(t4='x.......x...x...x.......x...x...'), f3], bass=None),
    Sec('Weight', 8, 'riff', .95, grid=32, g=[N1, N2, N3, N4], d=[dict(hd, crash1='x...............................')] + [hd] * 6 + [f3], drops=(0, 128), tight=.8, amp=1.1),
    Sec('Verse', 8, 'verse', .5, grid=32, g=[W1, W2], d=[hr] * 7 + [D(k='g', s='................X...x...x.x.xxxx')], seq=[(i * 4, [64, 65, 64, 71][i % 4], .3, (-1) ** i * .8) for i in range(62)], tight=.8,
        vox=[(0, 'k aw l | m ee', 3.6), (12, 'w e n | i t s', 2.6), (18, 'oh | v er', 5.), (64, 'n oh | b ar z', 5.), (80, 'n oh | r oh d', 5.), (96, 'n oh | s l ee p', 5.), (128, 'k aw l | m ee', 3.6), (140, 'w e n | i t s', 2.6), (146, 'oh | v er', 5.), (192, 'eye | k a n t', 5.), (208, 'h ee r | oo', 8.)]),
    Sec('Climb', 4, 'pre', .7, grid=32, g=[R('4:9 4:9 4:9 4:9', 8), R('4:10 4:10 4:10 4:10', 8), R('4:12 4:12 4:12 4:12', 8), R('4:14 4:14', 14) + ' . . . .'], d=[D(k='x.......x.......x.......x.......', t4='x...x...x...x...x...x...x...x...'), D(k='x.......x.......x.......x.......', t4='x...x...x...x...x...x...x...x...', s='........x...............x.......'), D(k='x...x...x...x...x...x...x...x...', s='....x.......x.......x.......x...', t4='x.x.x.x.x.x.x.x.x.x.x.x.x.x.x.x.'), f2 and D(k='xxxxxxxxxxxxxxxxxxxxxxxxxxxx....', s='x.x.x.x.x.x.x.x.xxxxxxxxxxxx....')], pads=[(0, 32, [40, 52, 59, 64], .8), (32, 32, [41, 53, 60, 65], .8), (64, 32, [43, 55, 62, 67], .8), (96, 28, [45, 57, 64, 69], .9)], rise=True, bass='root0'),
    Sec('Breakdown', 8, 'breakdown', 1., grid=32, g=[K1, K2, K1, K4], d=[hd, hd, hd, hh] * 2, drops=(0, 64, 128, 192), vox=[(0, 'argh', 8.), (96, 'n oh', 8.), (112, 's i g | n u l', 7.), (224, 'n oh', 8.), (240, 's i g | n u l', 7.)], tight=.85, amp=1.1),
    Sec('Nothing', 1, 'silence', 0., grid=32, g=['.'], d=[{}], vox=[(12, 'inhale', 6.), (20, 'n oh', 6.), (26, 's i g | n u l', 4.)], bass=None, hush=True),
    Sec('Collapse', 8, 'breakdown', 1., grid=32, bpm=58, g=[Z1, Z2, Z1, K4], d=[hd] * 7 + [f3], drops=(0, 32, 64, 96, 128, 160, 192, 224), tight=.9, amp=1.15, vox=[(0, 'argh', 9.), (128, 'argh', 9.)]),
    Sec('Everything', 8, 'chorus', 1., grid=32, bpm=58, g=['C:0,0,0,2,5 ' + R('C:0,0,0,2,5', 31), R('C:1,1,1,3', 32), R('C:8,8,8,10', 32), R('C:3,3,3,5', 32)], d=[bl2] * 7 + [f3], bass='root0', pads=[(0, 32, [40, 52, 59, 64, 67], 1.), (32, 32, [41, 53, 60, 65, 69], 1.), (64, 32, [48, 55, 60, 64, 67], 1.), (96, 32, [43, 55, 59, 62, 67], 1.)] * 1 + [(128, 32, [40, 52, 59, 64, 67], 1.), (160, 32, [41, 53, 60, 65, 69], 1.), (192, 32, [48, 55, 60, 64, 67], 1.), (224, 32, [43, 55, 59, 62, 67], 1.)],
        lead=[(0, 76, 24, '~'), (24, 79, 8, ''), (32, 77, 32, '~'), (64, 79, 24, '~'), (88, 83, 8, '/'), (96, 74, 32, '~'), (128, 88, 24, '~/'), (152, 86, 8, 'l'), (160, 84, 32, '~'), (192, 83, 16, '~'), (208, 79, 16, ''), (224, 86, 31, '~/')], sing=[(0, 24, 52), (24, 8, 55), (32, 30, 53), (64, 24, 55), (88, 8, 52), (96, 30, 50), (128, 24, 52), (152, 8, 55), (160, 30, 57), (192, 16, 55), (208, 16, 52), (224, 30, 50)]),
    Sec('Ring out', 3, 'outro', .3, grid=32, bpm=58, g=['P0 ' + R('-', 31), R('-', 32), R('-', 16) + ' . . .'], d=[D(k='x...............................', crash1='x...............................', crash2='x...............................', china='x...............................', t4='x...............................'), {}, {}], drops=(0,), pads=[(0, 80, [40, 47, 52, 59], .8)]),
])

# ------------------------------------------------------------------ the support band, wide and melodic; the opening band, three chords and a hurry; and a tape for the house
s1 = D(k='x.....x.x.......', s='....X.......X...', hatb='x.x.x.x.x.x.x.x.'); s2 = D(k='x..x..x.x..x....', s='....X..g....X...', crash1='x...x...x...x...'); s3 = D(k='x.......x.......', t4='x..x..x.x..x..x.', t2='....x.......x...')
SALT = dict(id='salt', title='Low Tide Hours', bpm=142, tune=STD_D, bass=[26, 33, 38, 43], key='D minor', style='wide', secs=[
    Sec('Swell', 8, 'intro', .3, clean=[(i * 2 + b * 16, m, 6) for b in range(8) for i, m in enumerate([[62, 69, 74, 77, 74, 69, 65, 69], [58, 65, 74, 77, 74, 70, 65, 70], [60, 67, 72, 76, 72, 67, 64, 67], [57, 64, 69, 76, 72, 69, 64, 69]][b % 4])], pads=[(0, 64, [38, 50, 57, 65], .7), (64, 64, [41, 53, 60, 65], .7)], d=[{}] * 4 + [s3] * 4, bass=None),
    Sec('Verse', 16, 'verse', .55, g=['C:0,0,0,2,3 - - - - - - - - - - - - - - -', 'C:8,8,8,7 - - - - - - - - - - - - - - -', 'C:10,10,10,9 - - - - - - - - - - - - - - -', 'C:7,7,7,5 - - - - - - - - - - - - - - -'], d=[s1], sing=[(b * 64 + a, d, m + 5) for b in range(4) for a, d, m in ((0, 12, 45), (12, 4, 48), (16, 14, 46), (32, 8, 43), (40, 8, 45), (48, 14, 45))], amp=.35),
    Sec('Chorus', 16, 'chorus', .95, g=['C:0,0,0,2,3 - - . C:0,0,0,2,3 - - . C:0,0,0,2,3 - - . C:0,0,0,2,3 - - -', 'C:8,8,8,7 - - . C:8,8,8,7 - - . C:8,8,8,7 - - . C:8,8,8,7 - - -', 'C:10,10,10,9 - - . C:10,10,10,9 - - . C:10,10,10,9 - - . C:10,10,10,9 - - -', 'C:7,7,7,5 - - . C:7,7,7,5 - - . C:5,5,5,7 - - . C:3,3,3,5 - - -'], d=[s2] * 15 + [f1], lead=[(b * 64 + a, m, d, '~') for b in range(4) for a, m, d in ((0, 77, 16), (16, 74, 16), (32, 76, 16), (48, 72, 16))], sing=[(b * 64 + a, d, m) for b in range(4) for a, d, m in ((0, 14, 53), (16, 14, 57), (32, 14, 55), (48, 14, 52))], pads=[(b * 64 + a, 16, C, .8) for b in range(4) for a, C in ((0, [38, 57, 62, 65]), (16, [46, 58, 62, 65]), (32, [48, 55, 60, 64]), (48, [45, 57, 60, 64]))], amp=.6),
    Sec('Low tide', 8, 'bridge', .35, clean=[(i * 4 + b * 16, m, 10) for b in range(8) for i, m in enumerate([[62, 69, 77, 74], [58, 65, 74, 70], [60, 67, 76, 72], [57, 64, 72, 69]][b % 4])], d=[{}, {}, s3, s3, s3, s3, s3, f1], pads=[(0, 128, [38, 50, 57, 62], .7)], rise=True, bass='root'),
    Sec('Chorus', 16, 'chorus', 1., g=['C:0,0,0,2,3 - - . C:0,0,0,2,3 - - . C:0,0,0,2,3 - - . C:0,0,0,2,3 - - -', 'C:8,8,8,7 - - . C:8,8,8,7 - - . C:8,8,8,7 - - . C:8,8,8,7 - - -', 'C:10,10,10,9 - - . C:10,10,10,9 - - . C:10,10,10,9 - - . C:10,10,10,9 - - -', 'C:7,7,7,5 - - . C:7,7,7,5 - - . C:5,5,5,7 - - . C:3,3,3,5 - - -'], d=[s2] * 15 + [f1], lead=[(b * 64 + a, m, d, '~') for b in range(4) for a, m, d in ((0, 81, 16), (16, 77, 16), (32, 79, 16), (48, 76, 16))], sing=[(b * 64 + a, d, m) for b in range(4) for a, d, m in ((0, 14, 57), (16, 14, 58), (32, 14, 55), (48, 14, 57))], pads=[(b * 64 + a, 16, C, .9) for b in range(4) for a, C in ((0, [38, 57, 62, 65]), (16, [46, 58, 62, 65]), (32, [48, 55, 60, 64]), (48, [45, 57, 60, 64]))], amp=.6),
    Sec('End', 3, 'outro', .3, g=['C:0,0,0,2,3 - - - - - - - - - - - - - - -', '- - - - - - - - - - - - - - - -', '- - - - . .'], d=[D(k='x...............', crash1='x...............'), {}, {}], amp=.5)])

p1 = D(k='x..x..x.x..x..x.', s='....X.......X...', hatb='x...x...x...x...'); p2 = D(k='x...x...x...x...', s='..x...x...x...x.', crash2='x...x...x...x...'); down = lambda f, m='': ' '.join([f'P{f}{m} .'] * 8)
KIOSK = dict(id='kiosk', title='Dernier métro', bpm=172, tune=[40, 47, 52, 55, 59, 64], bass=[28, 33, 38, 43], key='E minor', style='raw', secs=[
    Sec('Count', 1, 'intro', .2, d=[D(hat='x...x...x...x...')], bass=None),
    Sec('Riff', 8, 'riff', .8, g=['P0 . P0 . P3 . P0 . P5 . P0 . P3 . P2 .', 'P0 . P0 . P3 . P0 . P7 - - - P5 - - -'], d=[p1] * 7 + [f1], amp=.3),
    Sec('Verse', 16, 'verse', .6, g=[down(0, 'm'), down(0, 'm'), down(3, 'm'), down(5, 'm')], d=[p1] * 15 + [f2], sing=[(b * 64 + a, d, m) for b in range(4) for a, d, m in ((0, 3, 52), (4, 3, 52), (8, 6, 55), (16, 3, 52), (20, 10, 50), (32, 3, 55), (36, 3, 55), (40, 6, 57), (48, 14, 55))], amp=.3),
    Sec('Chorus', 16, 'chorus', .95, g=[down(8), down(3), down(0), down(10)], d=[p2] * 15 + [f1], sing=[(b * 64 + a, d, m) for b in range(4) for a, d, m in ((0, 14, 55), (16, 14, 52), (32, 8, 52), (40, 8, 55), (48, 14, 57))], vox=[(b * 64 + 48, 'hey', 5.) for b in range(4)], amp=.3),
    Sec('Verse', 8, 'verse', .65, g=[down(0, 'm'), down(0, 'm'), down(3, 'm'), down(5, 'm')], d=[p1] * 7 + [f2], sing=[(b * 64 + a, d, m) for b in range(2) for a, d, m in ((0, 3, 52), (4, 3, 52), (8, 6, 55), (16, 14, 50), (32, 6, 55), (40, 6, 57), (48, 14, 55))], amp=.3),
    Sec('Chorus', 16, 'chorus', 1., g=[down(8), down(3), down(0), down(10)], d=[p2] * 15 + [f1], sing=[(b * 64 + a, d, m) for b in range(4) for a, d, m in ((0, 14, 55), (16, 14, 52), (32, 8, 52), (40, 8, 55), (48, 14, 57))], vox=[(b * 64 + 48, 'hey', 5.) for b in range(4)], amp=.3),
    Sec('End', 2, 'outro', .4, g=['P0 - - - - - - - - - - - - - - -', '- - - - - - . .'], d=[D(k='x...............', crash1='x...............'), {}], amp=.3)])

t1 = D(k='x.....x...x.....', s='....x..g....x...', hat='x.x.x.xxx.x.x.x.')
TAPE = dict(id='tape', title='House tape', bpm=84, tune=STD_E, bass=[28, 33, 38, 43], key='A minor', style='tape', secs=[
    Sec('Loop', 16, 'house', .3, clean=[(a + b * 16, m, d) for b in range(16) for a, m, d in ([(0, 69, 6), (6, 72, 4), (10, 76, 6)] if b % 4 == 0 else [(2, 74, 6), (8, 72, 8)] if b % 4 == 1 else [(0, 67, 6), (6, 71, 10)] if b % 4 == 2 else [(4, 64, 12)])], d=[t1], pads=[(b * 64 + a, 16, C, .8) for b in range(4) for a, C in ((0, [45, 52, 60, 67]), (16, [41, 53, 57, 64]), (32, [48, 52, 59, 67]), (48, [43, 50, 59, 62]))], bass=['0:5 - - - - - 0:5 - . . 0:5 - 1:7 - - -', '0:1 - - - - - 0:1 - . . 0:1 - 0:3 - - -', '1:3 - - - - - 1:3 - . . 1:3 - 1:2 - - -', '0:3 - - - - - 0:3 - . . 0:3 - 0:4 - - -'])])
ALL = [COLD, GLASS, SIGNAL, SALT, KIOSK, TAPE]
