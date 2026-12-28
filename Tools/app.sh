#!/bin/bash
# Puts the set together and builds the Mac app.   app.sh
cd "$(dirname $0)/.."; export DS_WHO=lead; D="python3 -u Tools/ds.py"
for k in $(seq 1 40); do $D check > Logs/lead_check.txt 2>&1 && $D hold 10 && $D stop && sleep 1 && $D build && ok=1 && break; $D release; sleep 20; done; [ "$ok" ] || { echo FAILED; exit 1; }
$D cs 'return DS.Ed.Stage.Set();' 170; $D cs 'return DS.Ed.Build.Later();'
for i in $(seq 1 240); do [ -f Logs/build.txt ] && break; python3 - <<'P'
import json,time
p='Temp_hold.json'; j=json.load(open(p)); j.update(who='lead',until=time.time()+300,used=time.time()); json.dump(j,open(p,'w'))
P
[ $i = 12 ] && [ -z "$(find Logs/ds_editor.log -mmin -1)" ] && $D cs 'return DS.Ed.Build.Later();'      # again: the editor sometimes sleeps through the first call
sleep 5; done; cat Logs/build.txt; echo; $D release; ls -la Builds; du -sh "Builds/Day Sheet.app"; echo DONE
