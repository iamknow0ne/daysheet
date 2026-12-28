# several stills on one page, to look at them in one go:  sheet.py out.jpg a b c ...
import sys,subprocess,os
from PIL import Image
C=os.path.expanduser('~/vibecoding/DaySheet/Captures/'); L=[Image.open(C+n+'.jpg').resize((1100,619)) for n in sys.argv[2:] if os.path.exists(C+n+'.jpg')]; w,h=1100,619; r=(len(L)+1)//2; m=Image.new('RGB',(w*2,h*r))
for i,x in enumerate(L): m.paste(x,((i%2)*w,(i//2)*h))
m.save(C+sys.argv[1],quality=84); print(m.size)
