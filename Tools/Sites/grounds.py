"""Grounds: everything outside the walls of one venue of the tour. Runs inside the visible Blender window:
  python3 Tools/bl.py up 9892
  python3 Tools/bl.py do "SITE='lille'; exec(compile(open('/Users/hostin/vibecoding/DaySheet/Tools/Sites/grounds.py').read(), 'grounds', 'exec'))" 9892
grounds_<id>.py knows the place; grounds_houses.py, grounds_things.py and grounds_city.py know how such things are made; grounds_kit.py writes Assets/DS/Art/Sites/Grounds/Mesh. Then in Unity: DS.Ed.GroundsBuild.All("lille")."""
import importlib, os, sys, time
sys.path.insert(0, os.path.expanduser('~/vibecoding/DaySheet/Tools/Sites')); sys.dont_write_bytecode = True; t0 = time.time()
import grounds_kit; importlib.reload(grounds_kit)
for q in ('grounds_houses', 'grounds_things', 'grounds_city', 'grounds_town', 'grounds_' + SITE.split('_')[-1 if SITE.endswith('_hotel') else 0]): m = importlib.import_module(q); importlib.reload(m)
grounds_kit.begin(SITE); bpy = grounds_kit.bpy; m.build(SITE) if m.build.__code__.co_argcount else m.build(); grounds_kit.finish(); print(round(time.time() - t0), 's')
