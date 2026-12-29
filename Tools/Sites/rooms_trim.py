"""rooms_trim.py few|more id...: shortens a site's list of pictures to what is asked for at the end: doors and show (more: two by day as well)."""
import json, os, sys
R = os.path.dirname(os.path.abspath(__file__)) + '/../../Captures/rooms/'
for i in sys.argv[2:]:
    p = R + i + '_looks.json'; d = json.load(open(p)); L = d if isinstance(d, list) else d['looks']; hall = L[0]; doors = [x for x in L if x['state'] == 'doors']; show = [x for x in L if x['state'] == 'show'][:1]; work = [x for x in L if x['state'] == 'work' and x is not hall]
    n = 3 if sys.argv[1] == 'few' else 7; k = [doors[round(j * (len(doors) - 1) / max(1, n - 1))] for j in range(n)] if len(doors) > n else doors; same = lambda x, s, m: dict(x, state=s, minute=m)
    out = k + show + [same(hall, 'show', 1290)] + ([hall] + work[-1:] if sys.argv[1] == 'more' else [])
    json.dump(out if isinstance(d, list) else dict(d, looks=out), open(p, 'w')); print(i, len(L), '->', len(out))
