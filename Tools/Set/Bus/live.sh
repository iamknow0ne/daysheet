#!/bin/sh
# live.sh script.py   runs a script in the visible window and keeps the output readable
cd "$(dirname "$0")/../../.."; python3 Tools/bl.py run "Tools/Set/Bus/$1" 9877 2>&1 | grep -v 'Draw window'
