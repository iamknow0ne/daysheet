#!/bin/bash
# The lead's turn: take in changes, put the set together, start a tour without menus, look around.   turn.sh [noset] 'name=C#' ...
cd "$(dirname $0)/.."; export DS_WHO=lead; D="python3 -u Tools/ds.py"
for k in $(seq 1 30); do $D check > Logs/lead_check.txt 2>&1 && $D hold 10 && $D stop && sleep 1 && $D build && ok=1 && break; $D release; sleep 20; done; [ "$ok" ] || { echo FAILED; exit 1; }
if [ "$1" = noset ]; then shift; else $D cs 'return DS.Ed.Stage.Set();' 170; fi
$D cs 'PlayerPrefs.SetInt("ds.quick",1); return 1;'; $D play 14; for s in "$@"; do $D shot "${s%%=*}" "${s#*=}" 3; done
$D cs 'PlayerPrefs.SetInt("ds.quick",0); return 1;'; $D stop; $D release; echo DONE
