#!/bin/bash
# Stills of a finished place.   look.sh <site> "name minute rain house x y z x y z; ..."      DS_WHO=<part>
cd "$(dirname $0)/.."; export DS_WHO=${DS_WHO:-lead}; D="python3 -u Tools/ds.py"; $D hold 6; $D cs "return DS.Ed.Sites.Open(\"$1\");" 120; sleep 1; $D cs "return DS.Ed.Sites.Stills(\"$2\");" 170; $D cs 'return DS.Ed.Sites.Shut();'; $D release; echo FIN
