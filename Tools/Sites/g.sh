#!/bin/zsh
# g.sh lille [ghent ...]   builds the grounds of these sites in the visible Blender window on port 9892 (opens it if need be)
cd "$(dirname $0)/../.."; python3 Tools/bl.py up 9892 > /dev/null
for s in $@; do python3 Tools/bl.py do "SITE='$s'; exec(compile(open('$PWD/Tools/Sites/grounds.py').read(), 'grounds', 'exec'))" 9892; done
