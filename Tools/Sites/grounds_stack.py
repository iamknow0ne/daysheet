#!/usr/bin/env python3
"""grounds_stack.py out.jpg a.jpg b.jpg ...   contact sheets below each other, 1800 wide. Run with the python that has PIL."""
import sys
from PIL import Image
a = [Image.open(f).convert('RGB') for f in sys.argv[2:]]; W = 1800; a = [i.resize((W, int(i.height * W / i.width)), Image.LANCZOS) for i in a]; o = Image.new('RGB', (W, sum(i.height for i in a))); y = 0
for i in a: o.paste(i, (0, y)); y += i.height
o.save(sys.argv[1], quality=82); print(o.size)
