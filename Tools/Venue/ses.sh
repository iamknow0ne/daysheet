# ses.sh [nobuild] a.cs ...: one stay in the shared editor; always gives it back. Results also land in Logs/venue_out.txt, for work longer than the bridge waits.
cd "$(dirname "$0")/../.."; export DS_WHO=Venue PYTHONDONTWRITEBYTECODE=1
python3 Tools/ds.py hold 10 || exit 3
if [ "$1" = nobuild ]; then shift; else python3 Tools/ds.py build || { python3 Tools/ds.py release; exit 1; }; fi
for f in "$@"; do echo "== $f"; rm -f Logs/venue_out.txt; python3 Tools/ds.py cs "System.Func<string> go = () => { $(cat Tools/Venue/$f) }; string zz; try { zz = go(); } catch (System.Exception ex9) { zz = \"EXCEPTION \" + ex9; } System.IO.File.WriteAllText(\"Logs/venue_out.txt\", zz ?? \"null\"); return \"ok\";" 900 | head -c 900
for i in $(seq 1 280); do [ -f Logs/venue_out.txt ] && break; sleep 1; done; head -c 5000 Logs/venue_out.txt; echo; done
python3 Tools/ds.py release; echo released
