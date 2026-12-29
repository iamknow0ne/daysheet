"""Which haircut is which: name in the game -> (asset, body it is fitted on: 1 man, 0 woman, options)."""
import numpy as np
soft = lambda x, a, b: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))

def lifted(V):
    """The fringe swept up out of the eyes."""
    V = V.copy(); y = V[:, 1]; k = soft(V[:, 2], .055, .095) * soft(-np.abs(V[:, 0]), -.075, -.055); up = np.where(y < .800, .800 - (.800 - y) * .55, y); V[:, 1] = y * (1 - k) + up * k; return V

STYLES = {
    'h_short':      ('culturalibre_hair_02', 1., dict()),
    'h_messy':      ('short02', 1., dict(contrast=1.15)),
    'h_fade':       ('short01', 1., dict()),
    'h_short_f':    ('short03', 0., dict(shape=lifted)),
    'h_grey_short': ('short04', 1., dict()),
    'h_curly':      ('ringlets', 1., dict(own=dict(), under='short01')),
    'h_curls':      ('ringlets', 0., dict(own=dict(L=(.24, .20), n=300, grav=.8, thick=.02, lift=(.6, .4), radius=.012, pitch=.036, width=.020, seed=9), under='short01')),
    'h_long':       ('culturalibre_hair_01', 0., dict()),
    'h_long_m':     ('long01', 1., dict()),
    'h_bob':        ('toigo_blunt_bob_with_bangs', 0., dict()),
    'h_bob2':       ('toigo_blunt_bob', 0., dict()),
    'h_undercut':   ('bob01', 0., dict()),
    'h_ponytail':   ('ponytail01', 0., dict()),
    'h_bun':        ('rehmanpolanski_hair_bun_brown', 0., dict()),
    'h_braid':      ('elvs_unkempt_french_braid', 0., dict()),
    'h_locs':       ('elvs_braided_rows', 1., dict()),
}
