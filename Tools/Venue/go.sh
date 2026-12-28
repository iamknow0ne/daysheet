# go.sh script...: runs our Blender scripts one after another in the open window on port 9878
cd "$(dirname "$0")/../.."
for s in "$@"; do python3 Tools/bl.py run Tools/Venue/$s.py 9878 || { echo "FAILED $s"; exit 1; }; done
