#!/bin/zsh
# grounds_commit.sh "message"    commits what belongs to Grounds, nothing else, and pushes nothing
cd "$(dirname $0)/../.."; setopt nullglob
P=(Tools/Sites/grounds* Tools/Sites/g.sh Tools/Sites/specs/*_hotel.json Assets/DS/Art/Sites/Grounds Assets/DS/Editor/Sites/Grounds* Assets/DS/Scripts/Set/Street/{Spinner,Drifter,Passer}.cs* Assets/DS/Art/Sites/Rooms/*_hotel* Assets/DS/Art/Sites/Rooms/Mesh/*_hotel* Assets/DS/Art/Sites/Rooms/Air/*_hotel*)
git add $P && git commit -q -m "$1" -- $P; git log --oneline -1 | cat
