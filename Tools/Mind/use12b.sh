#!/bin/bash
# Makes the 12B model that LM Studio already has available to the game under the name day-sheet-12b. Undo: ollama rm day-sheet-12b
F=~/.cache/lm-studio/models/zaakirio/gemma-4-12b-it-uncensored-GGUF/gemma-4-12b-it-uncensored-Q4_K_S.gguf; [ -f "$F" ] || { echo "not there: $F"; exit 1; }
H=$(shasum -a 256 "$F" | cut -d' ' -f1); B=~/.ollama/models/blobs/sha256-$H; [ -f "$B" ] || cp -c "$F" "$B"
sed "s#MODELFILE_PATH#$F#" "$(dirname "$0")/talk12b.modelfile" > /tmp/day-sheet.modelfile; ollama create day-sheet-12b -f /tmp/day-sheet.modelfile
