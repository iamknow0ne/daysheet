cd "$(dirname "$0")"; export UV_CACHE_DIR=/tmp/ds_uv
~/.local/bin/uv pip install -q --python .venv/bin/python numpy pillow scipy opencv-python-headless
nice -n 10 .venv/bin/python fetch.py
