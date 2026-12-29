#!/bin/bash
# Puts the present state on GitHub as one clean step after the last one. The daily history stays here.   publish.sh "what is new"
# Left out: working notes, scratch files, Blender's backup copies. Put in: the bus and street art, which the daily history leaves out.
cd "$(dirname $0)/.."; set -e; WORDS="$1"; URL=https://github.com/iamknow0ne/daysheet.git; export GIT_INDEX_FILE="$PWD/.git/publish.index"
rm -f "$GIT_INDEX_FILE"; git read-tree HEAD; git add -A -- Assets/DS Packages ProjectSettings Assets/Settings README.md docs 2>/dev/null
git rm -rq --cached --ignore-unmatch -- docs/BRIEF.md ':(glob)Tools/**/tmp/**' ':(glob)**/*.blend1' ':(glob)**/__pycache__/**' ':(glob)Tools/**/dl/**' >/dev/null
# GitHub takes no file above 100 MB: those go in packed. `gunzip -k` them before opening the project.
git ls-files -s | awk '{print $2}' | sort -u | git cat-file --batch-check='%(objectsize) %(objectname)' | awk '$1>99000000{print $2}' | while read o; do git ls-files -s | grep $o | cut -f2 | while IFS= read -r f; do z=$(gzip -9nc "$f" | git hash-object -w --stdin); echo "packed $f, $(($(git cat-file -s $z)/1000000)) MB"; git rm -q --cached -- "$f"; git update-index --add --cacheinfo 100644,$z,"$f.gz"; done; done
tree=$(git write-tree); echo "ready, $(git ls-files | wc -l) files"
# In steps of some hundred megabytes: GitHub hangs up on one big push.
step() { local last=$(git rev-parse -q --verify refs/published || true) new; new=$(git commit-tree $1 ${last:+-p $last} -m "$2"); git push -q "$URL" $new:refs/heads/main && git update-ref refs/published $new && echo "pushed $(git rev-parse --short $new) $2"; }
if [ -z "$(git rev-parse -q --verify refs/published || true)" ]; then
  export GIT_INDEX_FILE="$PWD/.git/publish.part"; rm -f "$GIT_INDEX_FILE"; n=0; sum=0
  git ls-tree -r -l $tree | while IFS=$'\t' read -r meta path; do set -- $meta; printf '%s %s 0\t%s\n' $1 $3 "$path" >> .git/publish.list.$n; sum=$((sum+$4)); [ $sum -gt 500000000 ] && { n=$((n+1)); sum=0; }; true; done
  for l in $(ls .git/publish.list.* | sort -t. -k4 -n); do git update-index --index-info < $l; t=$(git write-tree); [ $t = $tree ] || step $t "Day Sheet, part $(( ${l##*.} + 1 ))"; done
fi
# The same for a later push with much in it: what changed goes up in portions, the last step makes the tree complete.
if [ -n "$(git rev-parse -q --verify refs/published || true)" ]; then
  export GIT_INDEX_FILE="$PWD/.git/publish.part"; rm -f "$GIT_INDEX_FILE" .git/publish.new.*; git read-tree refs/published; sum=0; n=0
  while IFS=$'\t' read -r meta path; do set -- $meta; [ "$2" = 000000 ] && continue; z=$(git cat-file -s $4); printf '%s %s 0\t%s\n' $2 $4 "$path" >> .git/publish.new.$n; sum=$((sum+z)); [ $sum -gt 400000000 ] && { n=$((n+1)); sum=0; }; true; done < <(git diff-tree -r --no-renames refs/published $tree)
  if [ $n -gt 0 ]; then for k in $(seq 0 $((n-1))); do git update-index --add --index-info < .git/publish.new.$k; t=$(git write-tree); step $t "$WORDS (part $((k+1)))"; done; fi
fi
step $tree "$WORDS"; echo PUSHED
