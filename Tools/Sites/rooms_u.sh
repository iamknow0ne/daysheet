# rooms_u.sh [build] step...: one stay in the shared editor, which it always gives back. A step is  make:lille  look:lille[:from:to]  walk:lille  join:lille  or  cs:<C# expression>
cd "$(dirname "$0")/../.."; export DS_WHO=Rooms PYTHONDONTWRITEBYTECODE=1
say() { rm -f Logs/rooms_out.txt; python3 Tools/ds.py cs "string z; try { z = $1; } catch (System.Exception e) { z = \"EXCEPTION \" + e; } System.IO.File.WriteAllText(\"Logs/rooms_out.txt\", z ?? \"null\"); return \"ok\";" 900 > /dev/null; for i in $(seq 1 900); do [ -f Logs/rooms_out.txt ] && break; sleep 1; done; sleep .3; head -c 3500 Logs/rooms_out.txt; echo; }
python3 Tools/ds.py hold 10 || exit 3
if [ "$1" = build ]; then shift; python3 Tools/ds.py build || { python3 Tools/ds.py release; exit 1; }; fi
for s in "$@"; do
  k=${s%%:*}; r=${s#*:}; id=${r%%:*}
  case $k in
    make) say "DS.Ed.RoomsBuild.One(\"$id\")";;
    look) a=0; b=99; [ "$r" != "$id" ] && { q=${r#*:}; a=${q%%:*}; b=${q##*:}; }; say "DS.Ed.RoomsEye.Open(\"$id\")"; sleep 1; say "DS.Ed.RoomsEye.Run(\"$id\",$a,$b)"; say "DS.Ed.RoomsEye.Shut()";;
    walk) say "DS.Ed.RoomsEye.Open(\"$id\",false)"; say "DS.Ed.RoomsEye.Walk()"; say "DS.Ed.RoomsEye.Shut()";;
    join) say "DS.Ed.Sites.Join(\"$id\")";;
    cs) say "$r";;
  esac
done
python3 Tools/ds.py release; echo released
