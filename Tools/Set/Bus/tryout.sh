#!/bin/sh
cd "$(dirname "$0")/../../.."
python3 Tools/Set/Bus/unity.py build 'DS.Ed.BusEye.Reach()' 'DS.Ed.BusEye.Try("t0",0,0)+DS.Ed.BusEye.Try("t1",1,0)+DS.Ed.BusEye.Try("t2",0,2)+DS.Ed.BusEye.Try("t3",1,3)' 'DS.Ed.BusEye.Views("ce")'
cd Captures; ~/vibecoding/Pave/Tools/.venv/bin/python -c "
from PIL import Image
n=['t0','t1','t2','t3','bus_alley','bus_rear_night']; im=Image.new('RGB',(1840,1557))
for i,f in enumerate(n): im.paste(Image.open(f+'.jpg').resize((920,517)),(i%2*920,i//2*519))
im.save('../Tools/Set/tmp/six2.jpg',quality=88)"
