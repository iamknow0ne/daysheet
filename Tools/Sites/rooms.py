"""Rooms: reads Tools/Sites/specs/<id>.json and builds that house: shell, hall, stage, bars, backstage, lamps, places. Run by rooms.sh in a visible Blender window.
The blocks are in rooms_kit.py (plan, walls, roofs, vaults), rooms_parts.py (new things) and rooms_sets.py (whole corners of rooms); what makes a house itself is in rooms_<id>.py."""
import os, json, time
SITES = os.path.dirname(os.path.abspath(__file__)); T0_ = time.time(); SPEC = json.load(open(SITES + '/specs/%s.json' % SPEC_ID, encoding='utf8'))
for f_ in ('rooms_kit', 'rooms_mats'): __file__ = SITES + '/%s.py' % f_; exec(compile(open(__file__, encoding='utf8').read(), __file__, 'exec'), globals())
begin(SPEC); look()
for f_ in ('rooms_parts', 'rooms_sets', 'rooms_' + SPEC_ID): bring(SITES + '/%s.py' % f_)
print(round(time.time() - T0_), 's')
