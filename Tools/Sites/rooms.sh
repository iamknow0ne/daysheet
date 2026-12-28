# rooms.sh <id>: builds one house in the visible Blender window on port 9891; pictures land in Captures/rooms
cd "$(dirname "$0")/../.."
for id in "$@"; do python3 Tools/bl.py do "SPEC_ID='$id'; __file__='$PWD/Tools/Sites/rooms.py'; exec(compile(open(__file__).read(), __file__, 'exec'))" 9891 | grep -v "Draw window" ; [ ${PIPESTATUS[0]:-$pipestatus[1]} = 0 ] || { echo "FAILED $id"; exit 1; }; done
