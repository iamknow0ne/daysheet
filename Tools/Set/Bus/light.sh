#!/bin/sh
# light.sh   the player's blind, then the light of the bunk deck again, stray texels out of the two others, and the rooms as seen by shiny things
cd "$(dirname "$0")/../../.."; B=/Applications/Blender.app/Contents/MacOS/Blender
[ "$1" = blind ] && $B -b Tools/Set/Bus/bus.blend --python-expr "import os,bpy; G={}; exec(compile(open(os.path.expanduser('~/vibecoding/DaySheet/Tools/Set/Bus/upper.py')).read().split(\"if globals().get('GO'\")[0],'upper','exec'),G); G['shells'](); G['bed'](14, 'in'); bpy.ops.wm.save_mainfile(); print('[blind up]')" 2>&1 | grep -E '^\[|Error|line '
$B -b Tools/Set/Bus/bus.blend -P Tools/Set/Bus/pack.py -- mesh light d1 d0 d2 4096 40 2>&1 | grep --line-buffered -E '^\[|Error|line '
