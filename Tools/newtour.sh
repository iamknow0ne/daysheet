#!/bin/bash
# A fresh test tour in the built app, form filled in.   newtour.sh
cd "$(dirname $0)/.."; [ -f Logs/drive/pid ] && kill $(cat Logs/drive/pid) 2>/dev/null; sleep 1; bash Tools/drive.sh up; for i in $(seq 1 20); do sleep 4; T=20 bash Tools/drive.sh do read | grep -q 'buttons: 0 06:' && break; done; T=300 bash Tools/drive.sh do 'tap English' 'wait 1' 'tapn 0' 'wait 3' 'type 0 Test Person' 'type 1 Tess' 'tap Next page' 'wait 1' 'tap Next page' 'wait 1' 'tap Next page' 'wait 1' 'tap Sign it' 'wait 12' 'tapn 0' 'wait 1' where
