"""rooms_sheet.py <prefix> [columns] [from] [to]: puts Captures/rooms/<prefix>_0.jpg ... on one sheet, <prefix>.jpg"""
import glob, os, re, sys
from PIL import Image
C = os.path.dirname(os.path.abspath(__file__)) + '/../../Captures/rooms/'; p = sys.argv[1]; n = int(sys.argv[2]) if len(sys.argv) > 2 else 3; a = int(sys.argv[3]) if len(sys.argv) > 3 else 0; b = int(sys.argv[4]) if len(sys.argv) > 4 else 99
f = sorted([(int(m.group(1)), x) for x in glob.glob(C + p + '_*.jpg') for m in [re.search(r'_(\d+)\.jpg$', x)] if m]); f = [x for i, x in f if a <= i <= b]; W = 1800 // n; ims = [Image.open(x) for x in f]; H = int(W * ims[0].height / ims[0].width); s = Image.new('RGB', (W * n, H * -(-len(f) // n)))
for i, im in enumerate(ims): s.paste(im.resize((W, H), Image.LANCZOS), (i % n * W, i // n * H))
s.save(C + p + '.jpg', quality=82); print(len(f), s.size)
