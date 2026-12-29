#!/bin/bash
# Try the site on this Mac:  bash Web/serve.sh [port]   then open http://127.0.0.1:8930
cd "$(dirname "$0")" && exec python3 -I Tools/serve.py Site "${1:-8930}"
