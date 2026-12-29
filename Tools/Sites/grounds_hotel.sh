#!/bin/zsh
# hotel.sh arnhem_hotel [prague_hotel]   builds the inside of a hotel in the visible Blender window on port 9892
cd "$(dirname $0)/../.."; python3 Tools/bl.py up 9892 > /dev/null
for s in $@; do python3 Tools/bl.py do "SPEC_ID='$s'; __file__='$PWD/Tools/Sites/grounds_hotel_run.py'; exec(compile(open(__file__).read(), __file__, 'exec'))" 9892 | grep -v "Draw window"; done
