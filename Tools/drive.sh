#!/bin/bash
# Drives the built app without the editor.   drive.sh up | down | do 'cmd' 'cmd' ...      pictures and answers land in Logs/drive/
cd "$(dirname $0)/.."; R="$PWD/Logs/drive"; mkdir -p "$R"
case $1 in
  up) rm -f "$R"/do.txt "$R"/said.txt "$R"/errors.txt; [ "$2" = keep ] || rm -f "$R"/tour.json*; caffeinate -u -t 1 & open -n "Builds/Day Sheet.app" --args -screen-fullscreen 0 -screen-width ${W:-1920} -screen-height ${H:-1080} -ds.remote "$R" $X
      for i in $(seq 1 90); do p=$(pgrep -nf "Day Sheet.app/Contents/MacOS/Day Sheet.*ds.remote"); [ -n "$p" ] && break; sleep .5; done; echo $p > "$R/pid"; echo "up $p";;
  down) kill $(cat "$R/pid"); echo down;;
  do) shift; rm -f "$R/said.txt"; printf '%s\n' "$@" > "$R/do.new"; mv "$R/do.new" "$R/do.txt"; for i in $(seq 1 ${T:-240}); do [ -f "$R/said.txt" ] && break; sleep .5; done; cat "$R/said.txt" 2>/dev/null || echo "no answer"; [ -f "$R/errors.txt" ] && { echo ERRORS; sort "$R/errors.txt" | uniq -c | sort -rn | head -12 | cut -c1-260; rm "$R/errors.txt"; };;
esac
