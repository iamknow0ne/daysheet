#!/bin/bash
# Joins towns or builds the app without a window.   quiet.sh join home birmingham | quiet.sh app      answers: Logs/quiet.txt
cd "$(dirname "$0")/.."; P="$PWD"; rm -f Logs/quiet.txt
if pgrep -f "MacOS/Unity -projectPath $P( |$)" >/dev/null; then DS_WHO=lead python3 Tools/ds.py down; sleep 5; fi; rm -f Temp/UnityLockfile; [ -d Temp/__Backupscenes ] && mkdir -p tmp/scenes && mv Temp/__Backupscenes tmp/scenes/$(date +%s)
nice /Applications/Unity/Hub/Editor/6000.5.1f1/Unity.app/Contents/MacOS/Unity -batchmode -projectPath "$P" -accept-apiupdate -logFile Logs/quiet.log -executeMethod DS.Ed.Quiet.Go -ds.do "$@"; echo "exit $?"
[ "$1" = app ] && rm -rf Builds/*_BackUpThisFolder_ButDontShipItWithYourGame Builds/*_DoNotShip; cat Logs/quiet.txt 2>/dev/null | cut -c1-900; echo FIN
