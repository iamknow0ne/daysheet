#!/bin/sh
# clean.sh   mends the traced light that is on disk, builds, takes the stills, commits the scripts
cd "$(dirname "$0")/../../.."; /Applications/Blender.app/Contents/MacOS/Blender -b Tools/Set/Bus/bus.blend -P Tools/Set/Bus/pack.py -- light clean0 clean1 clean2 4096 40 2>&1 | grep --line-buffered -E '^\[|Error|line '
python3 Tools/Set/Bus/unity.py build 'DS.Ed.BusBuild.All()' 'DS.Ed.Stage.Set()' 'DS.Ed.BusEye.Views("ab")' 'DS.Ed.BusEye.Views("cdeg")'
cd Captures; ~/vibecoding/Pave/Tools/.venv/bin/python -c "
from PIL import Image
n=['bus_bunk','bus_bunk_open','bus_alley','bus_down','bus_rear_night','street_night']; im=Image.new('RGB',(1840,1557))
for i,f in enumerate(n): im.paste(Image.open(f+'.jpg').resize((920,517)),(i%2*920,i//2*519))
im.save('../Tools/Set/tmp/six3.jpg',quality=88)"; cd ..
W="Assets/DS/Scripts/Set/Bus Assets/DS/Scripts/Set/Street Assets/DS/Editor/Set Assets/DS/Art/Set/BusShader Assets/DS/Resources/Set/Bus.prefab Assets/DS/Resources/Set/Street.prefab Tools/Set/Bus"; git add $W; git commit -q -m "Bus: colours, floors, mended light, walkable stairs" -- $W; git log --oneline -1
