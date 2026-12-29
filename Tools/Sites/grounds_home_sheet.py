"""grounds_home_sheet.py out name name ...   one sheet Captures/zz_home_<out>.jpg out of stills in Captures, two across"""
import sys; from PIL import Image, ImageDraw
n = sys.argv[2:]; W, H = 900, 506; im = Image.new('RGB', (W * 2, H * ((len(n) + 1) // 2)))
for i, q in enumerate(n): im.paste(Image.open('Captures/%s.jpg' % q).convert('RGB').resize((W, H)), (i % 2 * W, i // 2 * H)); ImageDraw.Draw(im).text((i % 2 * W + 6, i // 2 * H + 4), q, fill=(255, 255, 0))
im.save('Captures/zz_home_%s.jpg' % sys.argv[1], quality=88)
