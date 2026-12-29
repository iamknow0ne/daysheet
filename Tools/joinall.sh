#!/bin/bash
# Joins every town of which both halves are there, and says what is wrong with each.   joinall.sh [town ...]
cd "$(dirname $0)/.."; export DS_WHO=${DS_WHO:-lead}; D="python3 -u Tools/ds.py"; L="$*"; [ -n "$L" ] || L=$(for f in Assets/DS/Art/Sites/Rooms/*.prefab; do n=$(basename $f .prefab); [ -f Assets/DS/Art/Sites/Grounds/$n.prefab ] && echo $n; done)
$D hold 10; $D build || { $D release; echo FAILED; exit 1; }
for s in $L; do $D cs "return DS.Ed.Sites.Join(\"$s\");" 170 | cut -c1-900; done; $D release; echo FIN
