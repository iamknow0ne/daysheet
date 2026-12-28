#!/bin/zsh
# do.sh build | do.sh cs '<C#>' [s]   my turn in the shared editor, then give it back at once
cd "$(dirname $0)/../.."; export DS_WHO=Cast
if [ "$1" = build ]; then python3 Tools/ds.py hold 10; python3 Tools/ds.py build; else python3 Tools/ds.py hold 8; python3 Tools/ds.py cs "$2" ${3:-600}; fi
python3 Tools/ds.py release
