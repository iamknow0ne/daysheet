#!/bin/zsh
# job.sh name 'C# 1' 'C# 2' ...  one turn in the shared editor: build if asked first ("build"), run each line, give it back. Output Logs/cast_<name>.log, ends with END
cd "$(dirname $0)/../.."; export DS_WHO=Cast; L=Logs/cast_$1.log; shift; rm -f $L
{ python3 Tools/ds.py hold 10; for c in "$@"; do if [ "$c" = build ]; then python3 Tools/ds.py build 2>&1 | tail -8 | cut -c1-400; elif [ "${c%% *}" = ds ]; then python3 Tools/ds.py ${=c#ds } 2>&1 | tail -8 | cut -c1-600; else python3 Tools/ds.py cs "$c" 400 2>&1 | tail -7 | cut -c1-1500; fi; done; [ -n "$KEEP" ] || python3 Tools/ds.py release; echo END; } > $L 2>&1
