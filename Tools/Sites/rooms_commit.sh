# rooms_commit.sh "message": commits what belongs to Rooms and nothing of the others (hotels in Art/Sites/Rooms are Grounds').
[ "$(uname)" = Darwin ] || { echo "run this on the Mac: git cannot remove its own locks in the VM"; exit 1; }
cd "$(dirname "$0")/../.."; git add Tools/Sites/rooms* Tools/Sites/signs Assets/DS/Editor/Sites/Rooms*; git add -- Assets/DS/Art/Sites/Rooms ':!Assets/DS/Art/Sites/Rooms/*_hotel*' ':!Assets/DS/Art/Sites/Rooms/*/*_hotel*'
git diff --cached --name-only -- Tools/Sites/rooms\* Tools/Sites/signs Assets/DS/Editor/Sites/Rooms\* Assets/DS/Art/Sites/Rooms | grep -v _hotel > /private/tmp/ds_rooms/files.txt; git commit -q -m "$1" --pathspec-from-file=/private/tmp/ds_rooms/files.txt; git log --oneline | head -1
