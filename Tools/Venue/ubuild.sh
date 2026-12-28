# ubuild.sh ['<C# to run afterwards>']: our scripts in, one build of the shared editor, then the C#
cd "$(dirname "$0")/../.."; export DS_WHO=Venue PYTHONDONTWRITEBYTECODE=1
python3 Tools/Venue/vcheck.py put || exit 1
python3 Tools/ds.py hold 10; python3 Tools/ds.py build; r=$?
if [ $r = 0 ] && [ -n "$1" ]; then python3 Tools/ds.py cs "$1" 900; fi
python3 Tools/ds.py release; exit $r
