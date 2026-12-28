#!/bin/bash
# check, then one look, only if it compiles.   go.sh 'name=C#' ...
cd "$(dirname $0)/../.."; r=$(DS_WHO=Show python3 Tools/ds.py check Show 2>&1 | cut -c1-240); echo "$r"; case "$r" in *ERRORS*) exit 1;; esac
bash Tools/Show/look.sh noset "$@"
