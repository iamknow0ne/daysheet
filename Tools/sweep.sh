#!/bin/bash
# Walks a test tour through towns and takes five pictures of each.   sweep.sh town [town ...]      Logs/drive/w_<town>_<n>.jpg
cd "$(dirname $0)/.."; bash Tools/drive.sh up keep >/dev/null; for i in $(seq 1 25); do sleep 3; T=20 bash Tools/drive.sh do read | grep -q 'buttons: 0 06:' && break; done; T=100 bash Tools/drive.sh do 'tapn 0' 'wait 10' > /dev/null
for s in "$@"; do T=160 bash Tools/drive.sh do "site $s" 'wait 3' 'go court' 'wait 2' "shot w_${s}_1" 'go resto' 'wait 2' "shot w_${s}_2" 'go pit' 'look 0 -3' 'wait 2' "shot w_${s}_3" 'go stage' 'look 180 2' 'wait 2' "shot w_${s}_4" 'go dressing' 'wait 2' "shot w_${s}_5" count where | grep -v shot | cut -c1-230; done; bash Tools/drive.sh down; echo FIN
