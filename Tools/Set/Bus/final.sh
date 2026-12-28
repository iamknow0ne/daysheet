#!/bin/sh
# final.sh   the whole bus from the saved shapes to stills: trace the light, build, walkability, contact sheet, commit of the scripts
cd "$(dirname "$0")/../../.."; sh Tools/Set/Bus/light.sh blind
python3 Tools/Set/Bus/unity.py build 'DS.Ed.BusBuild.All()' 'DS.Ed.Stage.Set()' 'DS.Ed.BusEye.Views("ab")' 'DS.Ed.BusEye.Views("cde")' 'DS.Ed.BusEye.Views("gi")'
cd Captures; ~/vibecoding/Pave/Tools/.venv/bin/python -c "
from PIL import Image
n=['bus_bunk','bus_bunk_open','bus_alley','bus_down','bus_rear_night','bus_outside']; im=Image.new('RGB',(1840,1557))
for i,f in enumerate(n): im.paste(Image.open(f+'.jpg').resize((920,517)),(i%2*920,i//2*519))
im.save('../Tools/Set/tmp/six.jpg',quality=88)"; cd ..
git add Assets/DS/Scripts/Set/Bus Assets/DS/Scripts/Set/Street Assets/DS/Editor/Set Assets/DS/Art/Set/BusShader Assets/DS/Resources/Set/StreetRain.shader Assets/DS/Resources/Set/Bus.prefab Assets/DS/Resources/Set/Street.prefab Tools/Set/Bus/*.py Tools/Set/Bus/*.sh Tools/Set/Bus/*.json Tools/Set/Bus/cloth && git commit -q -m "Bus: nightliner, rue Boyer, daylight" -- Assets/DS/Scripts/Set/Bus Assets/DS/Scripts/Set/Street Assets/DS/Editor/Set Assets/DS/Art/Set/BusShader Assets/DS/Resources/Set/StreetRain.shader Assets/DS/Resources/Set/Bus.prefab Assets/DS/Resources/Set/Street.prefab Tools/Set/Bus && git log --oneline -1
