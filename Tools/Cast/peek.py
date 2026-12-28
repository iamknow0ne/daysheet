"""peek.py out.jpg cols size box(u0,v0,du,dv or -) files...   contact sheet"""
import sys; from PIL import Image, ImageDraw
o, c, s, b = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]; F = sys.argv[5:]; im = Image.new('RGB', (c * s, -(-len(F) // c) * s), (90, 90, 90)); d = ImageDraw.Draw(im)
for i, f in enumerate(F):
    a = Image.open(f).convert('RGBA'); w, h = a.size
    if b != '-': q = [float(x) for x in b.split(',')]; a = a.crop((int(q[0] * w), int((1 - q[1] - q[3]) * h), int((q[0] + q[2]) * w), int((1 - q[1]) * h)))
    a.thumbnail((s, s)); im.paste(a, (i % c * s, i // c * s), a); d.text((i % c * s + 4, i // c * s + 4), f.split('/')[-1][:40], fill=(255, 0, 0))
im.save(o, quality=88)
