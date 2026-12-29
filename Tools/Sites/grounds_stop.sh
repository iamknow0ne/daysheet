#!/bin/zsh
# stops the chain that grounds_go.py started (its number is in /tmp/gu.pid), but only between two turns, never while we hold the editor
cd "$(dirname $0)/../.."; Q=$(cat /tmp/gu.pid 2>/dev/null); ps -o command= -p ${Q:-0} | grep -q grounds_u.sh || { echo nothing runs; exit 0; }
for i in $(seq 1 28); do grep -q '"who": "Grounds"' Temp_hold.json || { C=$(pgrep -P $Q); kill $Q; sleep .2; [ -n "$C" ] && kill $C 2>/dev/null; sleep 1; DS_WHO=Grounds python3 Tools/ds.py release | tail -1; echo stopped; exit 0; }; sleep 5; done; echo "still holding"; exit 1
