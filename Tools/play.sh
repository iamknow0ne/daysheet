#!/bin/bash
# The game in the editor without a window: starts in a minute, no build needed.   play.sh up | do 'cmd' ... | film <name> (frames -> Logs/play/<name>.mp4 and a sheet) | down
cd "$(dirname "$0")/.."; P="$PWD"; R="$P/Logs/play"; mkdir -p "$R"
case $1 in
  up) shift; rm -f "$R"/do.txt "$R"/said.txt "$R"/errors.txt "$R"/tour.json* Logs/quiet.txt Temp/UnityLockfile; [ -d Temp/__Backupscenes ] && mkdir -p tmp/scenes && mv Temp/__Backupscenes tmp/scenes/$(date +%s)
      nohup nice /Applications/Unity/Hub/Editor/6000.5.1f1/Unity.app/Contents/MacOS/Unity -batchmode -projectPath "$P" -logFile Logs/play.log -executeMethod DS.Ed.Quiet.Go -ds.quick -ds.remote "$R" -ds.do play "$@" >/dev/null 2>&1 </dev/null & echo $! > "$R/pid"; echo "up $!";;
  down) kill $(cat "$R/pid") 2>/dev/null; echo down;;
  do) shift; rm -f "$R/said.txt"; printf '%s\n' "$@" > "$R/do.new"; mv "$R/do.new" "$R/do.txt"; for i in $(seq 1 ${T:-240}); do [ -f "$R/said.txt" ] && break; kill -0 $(cat "$R/pid") 2>/dev/null || { echo GONE; break; }; sleep .5; done; cat "$R/said.txt" 2>/dev/null || echo "no answer"; [ -f "$R/errors.txt" ] && { echo ERRORS; sort "$R/errors.txt" | uniq -c | sort -rn | head -${E:-14} | cut -c1-260; rm "$R/errors.txt"; };;
  film) n=$2; ffmpeg -y -loglevel error -framerate 30 -i "$R/$n/%04d.jpg" -vf "eq=gamma=${G:-1}" -c:v libx264 -pix_fmt yuv420p -crf 21 "$R/$n.mp4"; ffmpeg -y -loglevel error -framerate 30 -i "$R/$n/%04d.jpg" -vf "eq=gamma=${G:-1},select='not(mod(n,${E:-5}))',scale=${S:-320}:-1,tile=${C:-6}x${L:-8}" -frames:v 1 -q:v 3 "$R/$n.jpg"; ls -la "$R/$n.mp4" "$R/$n.jpg" | cut -c25-140;;
esac
