# rooms_u.sh [build] step...: one stay in the shared editor, which it always gives back. A step is  make:lille  look:lille[:from:to]  walk:lille  join:lille  or  cs:<C# expression>
{
cd "$(dirname "$0")/../.."; export DS_WHO=Rooms PYTHONDONTWRITEBYTECODE=1; T0=$(date +%s)
say() {
  rm -f Logs/rooms_out.txt; python3 Tools/ds.py cs "string z; try { z = $1; } catch (System.Exception e) { z = \"EXCEPTION \" + e; } System.IO.File.WriteAllText(\"Logs/rooms_out.txt\", z ?? \"null\"); return \"ok\";" 240 > Logs/rooms_say.txt 2>&1
  for i in $(seq 1 240); do [ -f Logs/rooms_out.txt ] && break; grep -qiE "error CS|compilation|does not (exist|contain)" Logs/rooms_say.txt && { echo "NOT RUN: $1 $(head -c 200 Logs/rooms_say.txt)"; return 1; }; sleep 1; done; sleep .3; head -c 3500 Logs/rooms_out.txt; echo; }
# waits for frames that were really drawn: on a busy Mac two seconds can pass without one, and then the renderer still shows what was hidden
frames() { local n0="" v i; for i in $(seq 1 25); do v=$(say "((System.Func<string>)(() => { UnityEditor.EditorApplication.QueuePlayerLoopUpdate(); UnityEditorInternal.InternalEditorUtility.RepaintAllViews(); return UnityEngine.Time.renderedFrameCount.ToString(); }))()" | tr -dc '0-9'); [ -z "$n0" ] && n0=${v:-0}; [ $(( ${v:-0} - n0 )) -ge ${1:-4} ] && return 0; sleep .5; done; echo "only $(( ${v:-0} - n0 )) frames passed"; }
python3 Tools/ds.py hold 5 || exit 3
if [ "$1" = build ]; then shift; say "((System.Func<string>)(() => { foreach (var f in System.IO.Directory.GetFiles(\"Assets/DS/Scripts\", \"*.asmdef\", System.IO.SearchOption.AllDirectories)) UnityEditor.AssetDatabase.ImportAsset(f, UnityEditor.ImportAssetOptions.ForceUpdate); return \"looked at the asmdefs\"; }))()"; python3 Tools/ds.py build || { python3 Tools/ds.py release; exit 1; }; fi
for s in "$@"; do
  [ $(( $(date +%s) - T0 )) -gt 2400 ] && { echo "too long, stopped before $s"; break; }
  k=${s%%:*}; r=${s#*:}; id=${r%%:*}; id=${id%%,*}
  case $k in
    make) say "DS.Ed.RoomsBuild.One(\"$id\")";;
    look) a=0; b=99; [ "$r" != "$id" ] && { q=${r#*:}; a=${q%%:*}; b=${q##*:}; }; say "DS.Ed.RoomsEye.Hide()" || continue; frames 5; say "DS.Ed.RoomsEye.Open(\"$id\")"; frames 4; say "DS.Ed.RoomsEye.Run(\"$id\",$a,$b)"; say "DS.Ed.RoomsEye.Clear()"; sleep 1;;
    walk) say "DS.Ed.RoomsEye.Hide()" || continue; sleep 1; say "DS.Ed.RoomsEye.Open(\"$id\",false)"; say "DS.Ed.RoomsEye.Walk()"; say "DS.Ed.RoomsEye.Clear()";;
    join) say "DS.Ed.RoomsEye.Hide()" | tail -c 260; frames 2; say "DS.Ed.Sites.Join(\"$id\")";;   # somebody's open preview at the same place would block every way
    cost) IFS=, read -r _ A B C D E F <<< "$r"; say "DS.Ed.RoomsEye.Hide()" | tail -c 60; frames 5; say "DS.Ed.RoomsEye.Open(\"$id\")"; frames 4; for q in "\"doors\", 1160" "\"show\", 1290"; do say "DS.Ed.RoomsEye.Cost($q, new UnityEngine.Vector3(${A}f,${B}f,${C}f), new UnityEngine.Vector3(${D}f,${E}f,${F}f))"; done; say "DS.Ed.RoomsEye.Clear()"; sleep 1;;
    cs) say "$r";;
  esac
done
say "DS.Ed.RoomsEye.Shut()"; python3 Tools/ds.py release; echo "released after $(( $(date +%s) - T0 )) s"; exit
}
