#!/bin/bash
# Puts Web/Site on GitHub Pages: https://iamknow0ne.github.io/daysheet/     pages.sh "what is new"
# The branch gh-pages keeps no history of old builds: each one is 300 MB. Goes up in two portions, GitHub hangs up on big ones.
cd "$(dirname "$0")/.."; set -e; URL=https://github.com/iamknow0ne/daysheet.git; export GIT_INDEX_FILE="$PWD/.git/pages.index"; export GIT_WORK_TREE="$PWD/Web/Site"; export GIT_DIR="$PWD/.git"
[ -f Web/Site/files.json ] && [ -f Web/Site/game/daysheet.wasm.gz ] || { echo "no site"; exit 1; }
big=$(find Web/Site -size +95M); [ -z "$big" ] || { echo "too big: $big"; exit 1; }
rm -f "$GIT_INDEX_FILE"; cd Web/Site; last=""
for part in "packets/[a-c]*" "packets/[d-r]*" "packets/s*" "phone/[a-c]*" "phone/[d-r]*" "phone/s*" "."; do git add -f -- $part 2>/dev/null || true; t=$(git write-tree); new=$(git commit-tree $t ${last:+-p $last} -m "$1"); git -c http.postBuffer=524288000 push -q -f "$URL" $new:refs/uploads/pages; last=$new; echo "up: $(git ls-files | wc -l) files"; done
git push -q -f "$URL" $last:refs/heads/gh-pages      # only now, in one stroke: nobody meets half a site
echo ONLINE
