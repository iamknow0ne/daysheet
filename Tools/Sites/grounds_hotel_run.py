"""Runs the Rooms builder's kit for a hotel: SPEC_ID set by hotel.sh. Writes Art/Sites/Rooms/Mesh/<id>.*, from which RoomsBuild makes the prefab of the inside."""
import os, json, time
SITES = os.path.expanduser('~/vibecoding/DaySheet/Tools/Sites'); T0_ = time.time(); SPEC = json.load(open(SITES + '/specs/%s.json' % SPEC_ID, encoding='utf8')); SPEC.setdefault('stage', {})
for f_ in ('rooms_kit', 'rooms_mats'): __file__ = SITES + '/%s.py' % f_; exec(compile(open(__file__, encoding='utf8').read(), __file__, 'exec'), globals())
begin(SPEC); look()
for f_ in ('rooms_parts', 'rooms_sets', 'grounds_home_in' if SPEC_ID == 'home' else 'grounds_hotel_in'): bring(SITES + '/%s.py' % f_)
print(round(time.time() - T0_), 's')
