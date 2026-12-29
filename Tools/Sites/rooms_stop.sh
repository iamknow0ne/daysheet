# rooms_stop.sh: takes back my own queue (and nothing else): the running rooms_q.sh, its children, and my hold if there is one.
cd "$(dirname "$0")/../.."; kids() { for c in $(pgrep -P $1); do kids $c; echo $c; done; }
for p in $(pgrep -f "bash Tools/Sites/rooms_q.sh"); do l="$(kids $p) $p"; kill $p; for c in $l; do kill $c 2>/dev/null; done; done; sleep 1
python3 -c "import json,sys;sys.exit(json.load(open('Temp_hold.json')).get('who')!='Rooms')" && DS_WHO=Rooms python3 Tools/ds.py release; echo stopped
