#!/bin/sh
# snap.sh "<python list of shots>" [samples]   e.g. snap.sh "[('u1',(0,3.8,0),(3,3.6,0),68,'day')]"
cd "$(dirname "$0")/../../.."; python3 Tools/bl.py do "SHOTS=$1; SIZE=(${2:-40},${3:-1280},${4:-720}); exec(compile(open('$PWD/Tools/Set/Bus/still.py').read(),'still','exec'))" 9877 2>&1 | grep -v 'Draw window'
