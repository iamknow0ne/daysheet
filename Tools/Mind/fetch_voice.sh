#!/bin/bash
# Fetches the voice model (Supertonic 3, OpenRAIL-M, 398 MB, no login) and ONNX Runtime 1.20.1 (MIT). The big files are not in git.
set -e; cd "$(dirname "$0")/../.."; D=Assets/StreamingAssets/Mind/voice; mkdir -p $D Assets/DS/Scripts/Mind/Plugins; B=https://huggingface.co/Supertone/supertonic-3/resolve/main
for f in onnx/duration_predictor.onnx onnx/text_encoder.onnx onnx/vector_estimator.onnx onnx/vocoder.onnx onnx/tts.json onnx/unicode_indexer.json voice_styles/{M,F}{1,2,3,4,5}.json; do [ -s $D/$(basename $f) ] || curl -fL -o $D/$(basename $f) $B/$f; done
P=Assets/DS/Scripts/Mind/Plugins/libonnxruntime.dylib; if [ ! -s $P ]; then T=$(mktemp -d); curl -fsL https://github.com/microsoft/onnxruntime/releases/download/v1.20.1/onnxruntime-osx-arm64-1.20.1.tgz | tar xz -C $T; cp $T/*/lib/libonnxruntime.1.20.1.dylib $P; rm -r $T; fi
