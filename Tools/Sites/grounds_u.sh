#!/bin/zsh
# grounds_u.sh "build a b" "look a xyz 640" ...   several turns in the shared editor, one after another; words go to /tmp/gu.log
cd "$(dirname $0)/../.."; for q in "$@"; do python3 Tools/Sites/grounds_unity.py ${=q}; done; echo ALLDONE
