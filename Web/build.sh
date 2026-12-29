#!/bin/bash
# Makes the site: Web/Site. Run Tools/port.py first when art has changed.
#   bash Web/build.sh            packets and page
#   bash Web/build.sh page       only the page (scripts have changed)
#   bash Web/build.sh packets    only the packets (art has changed)
#   bash Web/build.sh phone      the packets once more for phones (their graphics chips read other pictures)
#   bash Web/build.sh all        everything
#   bash Web/build.sh pack       nothing new from Unity, only put the site together again
cd "$(dirname "$0")" || exit 1; [ -d Tools/.venv ] || { /opt/homebrew/bin/python3 -m venv Tools/.venv && Tools/.venv/bin/pip -q install pillow fonttools brotli numpy meshoptimizer playwright==1.66.1; } || exit 1
case "$1" in page) o="-ds.pageonly";; packets) o="-ds.packetsonly";; phone) o="-ds.phone";; all) bash build.sh phone || exit 1; o="";; pack) o="none";; *) o="";; esac; [ "$2" = dev ] && o="$o -ds.dev"
if [ "$o" != none ]; then Tools/.venv/bin/python -c "import sys; sys.path.insert(0, 'Tools'); import port; sys.exit(port.unity('DS.WebEd.BuildWeb.Run', *'$o'.split(), log='build'))" || exit 1; fi
exec Tools/.venv/bin/python Tools/pack.py
