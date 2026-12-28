#!/bin/zsh
# Fetches the few CC0 surfaces (Poly Haven) that only the grounds need. grounds_tex.py packs them.
cd "$(dirname $0)/tmp"; mkdir -p raw
for i in church_bricks_02 brick_wall_10 roof_09 herringbone_pavement cobblestone_square concrete_pavement_02 gravel_floor_02 leafy_grass bark_platanus container_side; do
  curl -s -m 60 -A ds-game "https://api.polyhaven.com/files/$i" -o raw/$i.json
  python3 - $i <<'P' | while read n u; do [ -f raw/$n ] || curl -s -m 120 -A ds-game "$u" -o raw/$n; done
import json, sys
i = sys.argv[1]; d = json.load(open('raw/%s.json' % i)); k = next(x for x in d if x.lower().startswith(('diff', 'col')))
print(i + '_d.jpg', d[k]['2k']['jpg']['url']); print(i + '_n.jpg', d['nor_gl']['2k']['jpg']['url']); print(i + '_a.jpg', d['arm']['2k']['jpg']['url'])
if 'Displacement' in d: print(i + '_h.png', d['Displacement']['1k']['png']['url'])
P
done; ls -la raw | wc -l
