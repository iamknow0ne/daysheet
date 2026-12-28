#!/bin/zsh
# bg.sh name command...   runs it quietly in the background; output in Logs/cast_<name>.log, last line "END <status>"
cd "$(dirname $0)/../.."; L=Logs/cast_$1.log; shift; (nohup nice "$@" > $L 2>&1; echo "END $?" >> $L) > /dev/null 2>&1 &!
