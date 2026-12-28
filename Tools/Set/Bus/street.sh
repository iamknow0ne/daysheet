#!/bin/sh
# street.sh   builds the street in the visible window and writes it for Unity
cd "$(dirname "$0")/../../.."; ~/vibecoding/Pave/Tools/.venv/bin/python Tools/Set/Bus/mats.py >/dev/null; python3 Tools/bl.py do 'import bpy; [bpy.data.materials.remove(m) for m in list(bpy.data.materials)]' 9877
Tools/Set/Bus/live.sh street.py | tail -3; python3 Tools/bl.py do 'import bpy; bpy.ops.wm.save_as_mainfile(filepath="'$PWD'/Tools/Set/Bus/street.blend", copy=True)' 9877 | tail -1
/Applications/Blender.app/Contents/MacOS/Blender -b Tools/Set/Bus/street.blend -P Tools/Set/Bus/pack.py -- street 2>&1 | egrep 'busmesh|Error|line '
