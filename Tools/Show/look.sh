#!/bin/bash
# The lead's turn: take in changes, put the set together, start a tour without menus, look around.   turn.sh [noset] 'name=C#' ...
cd "$(dirname $0)/../.."; export DS_WHO=Show; D="python3 -u Tools/ds.py"
$D hold 10; $D stop; sleep 1; $D build || { $D release; echo FAILED; exit 1; }
if [ "$1" = noset ]; then shift; else $D cs 'return DS.Ed.Stage.Set();' 170; fi
[ -n "$GEAR" ] && $D cs 'return DS.Ed.ShowBuild.All();' 170; $D cs 'PlayerPrefs.SetInt("ds.quick",1); return 1;'; $D play 14; $D cs 'AudioListener.volume=.12f; return 1;'; for s in "$@"; do $D shot "${s%%=*}" "${s#*=}" 3; done
$D cs 'PlayerPrefs.SetInt("ds.quick",0); return 1;'; $D stop; $D release; echo DONE
