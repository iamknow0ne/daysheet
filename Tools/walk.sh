#!/bin/bash
# Walks the player from room to room and reports where they got stuck.   walk.sh "bus_front street court"
cd "$(dirname $0)/.."; export DS_WHO=lead; D="python3 -u Tools/ds.py"
for k in $(seq 1 30); do $D check > Logs/lead_check.txt 2>&1 && $D hold 10 && $D stop && sleep 1 && $D build && ok=1 && break; $D release; sleep 20; done; [ "$ok" ] || { echo FAILED; exit 1; }
[ "$2" = set ] && $D cs 'return DS.Ed.Stage.Set();' 170
$D cs 'PlayerPrefs.SetInt("ds.quick",1); return 1;'; $D play 12; $D cs "return DS.BenchWalk.Go(\"$1\");"
for i in $(seq 1 60); do sleep 5; r=$($D cs 'return DS.BenchWalk.busy+"|"+DS.BenchWalk.log;' | head -1); case "$r" in False*) break;; esac; done; echo "$r"
$D shot walk_end 'return DS.Tour.world.Clock+" "+DS.Tour.me.place;' 1; $D cs 'PlayerPrefs.SetInt("ds.quick",0); return 1;'; $D stop; $D release; echo DONE
