"""Contact sheet of pictures: sheet.py out.jpg cell cols files..."""
import sys, os
from PIL import Image, ImageDraw
out, cell, cols = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); fs = sys.argv[4:]
W = Image.new('RGB', (cell * cols, (int(cell * 9 / 16) + 14) * -(-len(fs) // cols)), (40, 40, 40)); d = ImageDraw.Draw(W)
for i, f in enumerate(fs):
    im = Image.open(f); im = im.convert('RGBA'); bg = Image.new('RGBA', im.size, (120, 120, 120, 255)); bg.alpha_composite(im); im = bg.convert('RGB'); im.thumbnail((cell, cell)); x, y = i % cols * cell, i // cols * (int(cell * 9 / 16) + 14); W.paste(im, (x, y)); d.text((x + 2, y + int(cell * 9 / 16)), os.path.basename(f)[:26], fill=(255, 255, 255))
W.save(out, quality=82)
