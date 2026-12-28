#!/bin/sh
# all.sh script.py ...   several scripts one after another in the visible window. Materials are made again so new settings show.
cd "$(dirname "$0")/../../.."; python3 Tools/bl.py do 'import bpy; [bpy.data.materials.remove(m) for m in list(bpy.data.materials)]; ONLY_ = []' 9877
for f in "$@"; do echo "== $f"; Tools/Set/Bus/live.sh $f; done
