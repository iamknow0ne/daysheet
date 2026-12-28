# Draws the icon font. Each icon lives on a 24 grid, y down. Strokes are outlined here, so the font holds plain shapes.
import pathops, math, sys
from pathops import Path, LineCap, LineJoin, PathOp, op
from fontTools.svgLib.path import parse_path
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.pens.transformPen import TransformPen
def P(d):
    p=Path(); parse_path(d,p.getPen(glyphSet=None)); return p
def C(x,y,r): return f'M{x-r} {y}A{r} {r} 0 1 1 {x+r} {y}A{r} {r} 0 1 1 {x-r} {y}Z'
def R(x,y,w,h,r=0):
    if r==0: return f'M{x} {y}H{x+w}V{y+h}H{x}Z'
    return f'M{x+r} {y}H{x+w-r}A{r} {r} 0 0 1 {x+w} {y+r}V{y+h-r}A{r} {r} 0 0 1 {x+w-r} {y+h}H{x+r}A{r} {r} 0 0 1 {x} {y+h-r}V{y+r}A{r} {r} 0 0 1 {x+r} {y}Z'
def S(d,w=1.9,cap='round'):
    p=P(d); p.stroke(w,{'round':LineCap.ROUND_CAP,'butt':LineCap.BUTT_CAP}[cap],LineJoin.ROUND_JOIN,4); p.convertConicsToQuads(0.02); p.simplify(); return p
def F(d): p=P(d); p.convertConicsToQuads(0.02); p.simplify(); return p
def U(*a):
    r=a[0]
    for b in a[1:]: r=op(r,b,PathOp.UNION)
    return r
def D(a,*b):
    for x in b: a=op(a,x,PathOp.DIFFERENCE)
    return a
I={}
# --- apps: filled, cut like the stencils on a flight case (each one has a bridge)
I['messages']=D(F('M4 4H20A2 2 0 0 1 22 6V15A2 2 0 0 1 20 17H11L6 21.5V17H4A2 2 0 0 1 2 15V6A2 2 0 0 1 4 4Z'),F(R(6,8.1,12,1.7)),F(R(6,11.6,7.5,1.7)))
I['sheet']=D(F('M5 2H19A1.5 1.5 0 0 1 20.5 3.5V20.5A1.5 1.5 0 0 1 19 22H5A1.5 1.5 0 0 1 3.5 20.5V3.5A1.5 1.5 0 0 1 5 2Z'),F(R(6.3,5.6,3.4,2)),F(R(11,5.6,6.7,2)),F(R(6.3,10,3.4,2)),F(R(11,10,6.7,2)),F(R(6.3,14.4,3.4,2)),F(R(11,14.4,4.4,2)))
I['map']=D(F('M12 1.8A7.4 7.4 0 0 1 19.4 9.2C19.4 14.4 14.6 18.4 12 22.4C9.4 18.4 4.6 14.4 4.6 9.2A7.4 7.4 0 0 1 12 1.8Z'),F(C(12,9.2,2.9)))
I['calls']=F('M6.2 2.6L9.3 2C9.9 1.9 10.4 2.2 10.6 2.8L12 6.6C12.2 7.1 12 7.6 11.6 7.9L9.6 9.5C10.7 11.7 12.3 13.3 14.5 14.4L16.1 12.4C16.4 12 16.9 11.8 17.4 12L21.2 13.4C21.8 13.6 22.1 14.1 22 14.7L21.4 17.8C21 20 19.4 21.8 17.2 21.6C9.6 20.9 3.1 14.4 2.4 6.8C2.2 4.6 4 3 6.2 2.6Z')
I['bank']=D(F('M3.6 5H20.4A1.8 1.8 0 0 1 22.2 6.8V17.2A1.8 1.8 0 0 1 20.4 19H3.6A1.8 1.8 0 0 1 1.8 17.2V6.8A1.8 1.8 0 0 1 3.6 5Z'),F(R(1,8.2,22,2.6)),F(R(5,14,5,1.8)))
I['photos']=D(F('M3.6 4H20.4A1.8 1.8 0 0 1 22.2 5.8V18.2A1.8 1.8 0 0 1 20.4 20H3.6A1.8 1.8 0 0 1 1.8 18.2V5.8A1.8 1.8 0 0 1 3.6 4Z'),F(C(8,9,1.9)),F('M4.4 17.4L9.2 12.4L12 15.2L16 10.6L19.8 14.8V17.4Z'))
I['music']=U(F(C(6.8,18,3.4)),F(C(17.2,16,3.4)),F('M8.2 5.4L20.6 3V6.8L8.2 9.2Z'),F(R(8.2,5.4,2,12.8)),F(R(18.6,3.4,2,12.8)))
_g=Path()
_g=F(C(12,12,7.6))
for k in range(8):
    a=math.radians(k*45); c,s=math.cos(a),math.sin(a)
    q=[(-1.75,-10.6),(1.75,-10.6),(2.3,-6),(-2.3,-6)]
    _g=U(_g,F('M'+'L'.join(f'{12+x*c-y*s:.3f} {12+x*s+y*c:.3f}' for x,y in q)+'Z'))
I['settings']=D(_g,F(C(12,12,3.3)))
I['camera']=D(F('M8.4 4H15.6L17.2 6.6H20.4A1.8 1.8 0 0 1 22.2 8.4V18.2A1.8 1.8 0 0 1 20.4 20H3.6A1.8 1.8 0 0 1 1.8 18.2V8.4A1.8 1.8 0 0 1 3.6 6.6H6.8Z'),D(F(C(12,13,4.6)),F(C(12,13,2.6))))
# --- system: lines
I['back']=S('M15 4.5L7.5 12L15 19.5',2.2)
I['forward']=S('M9 4.5L16.5 12L9 19.5',2.2)
I['down']=S('M4.5 9L12 16.5L19.5 9',2.2)
I['close']=S('M5.5 5.5L18.5 18.5M18.5 5.5L5.5 18.5',2.2)
I['plus']=S('M12 4.5V19.5M4.5 12H19.5',2.2)
I['check']=S('M4.5 12.8L9.8 18L19.5 6.5',2.3)
I['send']=F('M3 20.6L22 12L3 3.4L3 10.2L14 12L3 13.8Z')
I['wifi']=U(S('M2.4 9.4A13.6 13.6 0 0 1 21.6 9.4',2.1),S('M5.9 13.2A8.7 8.7 0 0 1 18.1 13.2',2.1),S('M9.2 16.7A4 4 0 0 1 14.8 16.7',2.1),F(C(12,19.9,1.3)))
_w=I['wifi']
I['wifi_off']=U(D(_w,S('M4 3L20 21',5.2)),S('M4.6 3.6L19.4 20.4',2.0))
I['no_signal']=S('M5 5L19 19M19 5L5 19',2.4)
I['lock']=U(F(R(5,10.5,14,10.5,1.8)),S('M8 11V7.6A4 4 0 0 1 16 7.6V11',2.1,'butt'))
I['bell_off']=U(D(F('M12 2.6A6 6 0 0 1 18 8.6V13.6L20 17H4L6 13.6V8.6A6 6 0 0 1 12 2.6Z'),S('M3 4L21 22',4.8)),D(F('M9.4 18.6H14.6A2.6 2.6 0 0 1 9.4 18.6Z')),S('M3.8 3.6L20.4 20.4',1.9))
I['plane']=F('M21.6 2.4C20.4 1.4 18.8 2 17.8 3L14.6 6.2L4.8 3.4L3 5.2L11 9.8L7.4 13.4L4.2 13L2.8 14.4L7 17L9.6 21.2L11 19.8L10.6 16.6L14.2 13L18.8 21L20.6 19.2L17.8 9.4L21 6.2C22 5.2 22.6 3.6 21.6 2.4Z')
I['play']=F('M6.5 3.8L20 12L6.5 20.2Z')
I['pause']=U(F(R(6,4,4,16)),F(R(14,4,4,16)))
I['next']=U(F('M4 4.4L15 12L4 19.6Z'),F(R(16.6,4.4,3,15.2)))
I['prev']=U(F('M20 4.4L9 12L20 19.6Z'),F(R(4.4,4.4,3,15.2)))
I['mute']=U(D(U(F(R(9,2.4,6,11.6,3))),S('M3 3L21 21',4.6)),D(S('M5.6 11A6.4 6.4 0 0 0 18.4 11M12 17.4V21',1.9),S('M3 3L21 21',4.6)),S('M4 3.4L20 20.6',1.9))
I['speaker']=U(F('M3 9H6.6L12 4.4V19.6L6.6 15H3Z'),S('M15.4 9A4.4 4.4 0 0 1 15.4 15M18.2 6A8.6 8.6 0 0 1 18.2 18',1.9))
I['walk']=U(F(C(13.4,3.6,2)),S('M12.6 7.6L11 13.4L14.4 16.4L15.6 21.4M11 13.4L9.6 17.4L6.6 21M12.4 8.4L8.4 10L7.4 13.2M13.2 9L15.4 11.6L18.4 12.4',2))
I['here']=F('M12 2L20.5 21L12 16.8L3.5 21Z')
I['clock']=U(S(C(12,12,9),1.9),S('M12 6.8V12.4L15.6 14.6',1.9))
I['sync']=U(S('M19.6 9.4A8.2 8.2 0 0 0 4.6 9.8M4.4 14.6A8.2 8.2 0 0 0 19.4 14.2',1.9),F('M20.8 4V10.4H14.6Z'),F('M3.2 20V13.6H9.4Z'))
I['person']=U(F(C(12,7.4,4.2)),F('M3.8 21.4C3.8 16.6 7.4 13.6 12 13.6C16.6 13.6 20.2 16.6 20.2 21.4Z'))
I['group']=U(F(C(8.6,8.2,3.5)),F('M1.6 20C1.6 15.8 4.6 13.2 8.6 13.2C12.6 13.2 15.6 15.8 15.6 20Z'),F(C(16.8,8.8,2.8)),F('M17.2 20H22.4C22.4 16.2 20.2 13.8 16.6 13.6C17.4 15.4 17.4 17.6 17.2 20Z'))
I['torch']=F('M7.6 2.4H16.4V6L14.2 9.6V21.6H9.8V9.6L7.6 6Z')
I['list']=S('M8.6 6H20.6M8.6 12H20.6M8.6 18H20.6M3.6 6H4M3.6 12H4M3.6 18H4',2.1)
I['moon']=F('M20.4 14.6A8.8 8.8 0 1 1 9.4 3.6A7.2 7.2 0 0 0 20.4 14.6Z')
# --- the body: lines, quiet
I['sleep']=U(S('M2.8 10.6C5.2 14.6 8.4 16 12 16C15.6 16 18.8 14.6 21.2 10.6',1.8),S('M6 14.4L4.4 17.2M12 16V19.4M18 14.4L19.6 17.2',1.8))
I['thirst']=U(S('M9.6 2.8H14.4M10 2.8V6.4C10 7.8 7.4 8.6 7.4 11V19.4A1.8 1.8 0 0 0 9.2 21.2H14.8A1.8 1.8 0 0 0 16.6 19.4V11C16.6 8.6 14 7.8 14 6.4V2.8',1.8),F('M8.2 17.2C10 16.4 11 18 12.6 17.6C14 17.4 14.8 16.8 15.8 17.2V20.4H8.2Z'))
I['hunger']=S('M7.4 2.8V21.2M4.4 2.8V7.6A3 3 0 0 0 10.4 7.6V2.8M16.4 21.2V2.8C13.8 4.2 13 8 13.4 13H16.4',1.8)
I['toilet']=U(S(C(9,7.6,4.8),1.8),S(C(9,7.6,1.4),1.6),S('M9 2.8H16A4.6 4.8 0 0 1 20.4 7.6V19.2L18.2 17.8L16.2 19.2L14.2 17.8L13.8 18.2V7.6',1.8))
I['cold']=S('M12 2.4V21.6M3.7 7.2L20.3 16.8M3.7 16.8L20.3 7.2M9.4 3.6L12 6.2L14.6 3.6M9.4 20.4L12 17.8L14.6 20.4M3.4 10.6L7 9.6L6 6M20.6 13.4L17 14.4L18 18M3.4 13.4L7 14.4L6 18M20.6 10.6L17 9.6L18 6',1.5)
I['voice']=U(S('M3.4 9.2C5 6.6 7.4 5.4 9.6 6.6C10.6 7.2 11.4 7.2 12.4 6.6C14.6 5.4 17 6.6 18.6 9.2C16.6 13.6 14 15.4 11 15.4C8 15.4 5.4 13.6 3.4 9.2Z',1.8),S('M3.6 9.4C7 10.4 15 10.4 18.4 9.4',1.6),S('M5 21H7M10 21H12M15 21H17',1.8))
I['hands']=S('M6.4 12.6V6.2A1.5 1.5 0 0 1 9.4 6.2V11M9.4 10.6V4.2A1.5 1.5 0 0 1 12.4 4.2V10.6M12.4 10.6V5A1.5 1.5 0 0 1 15.4 5V11M15.4 11.4V7.4A1.5 1.5 0 0 1 18.4 7.4V15C18.4 19 15.8 21.4 12.4 21.4C9.4 21.4 7.8 20 6.6 17.8L3.8 13.2C3.2 11.8 5 10.8 6 12L7.6 14',1.7)
I['hearing']=U(S('M6.4 9.4A5.8 5.8 0 0 1 18 9.4C18 13.6 14 14 13.6 17.6C13.3 20 11.8 21.4 9.8 21.2C8.2 21 7.2 19.8 7 18.4M9.6 9.6A2.7 2.7 0 0 1 14.8 9.8C14.6 11.8 12 11.8 11.6 14',1.8))
I['back_pain']=S('M12 3V5M9.4 6.6H14.6M9.8 10H14.2M9.4 13.4H14.6M9 16.8H15M12 6.6V21',1.8)
I['shower']=S('M4 21V7.4A4.2 4.2 0 0 1 12 6.4M8 10.4C8 7.8 9.8 6.4 12.2 6.4C14.6 6.4 16.4 7.8 16.4 10.4ZM8.6 13.6L8 15M12.2 13.6V15M15.8 13.6L16.4 15M8 17.8L7.4 19.2M12.2 17.8V19.2M16.4 17.8L17 19.2',1.7)
I['phone']=U(S(R(6.6,2.2,10.8,19.6,2.2),1.8),S('M10.8 19H13.2',1.6))
I['pin_unknown']=S('M8.6 8.6A3.4 3.4 0 1 1 13.6 11.6C12.4 12.4 12 13 12 14.6M12 18.4V18.5',2.2)
# places
I['bed']=S('M3 19V6M3 16H21V19M21 16V12.6A2.6 2.6 0 0 0 18.4 10H10V16M6.4 10.8V11',1.9)
I['food']=I['hunger']
I['stage']=S('M3 20.5H21M5 20.5V15.6H19V20.5M7 3.5V6.4M7 3.5H17V6.4M7 9.2L5.8 12.4M17 9.2L18.2 12.4M12 9V12.4',1.8)
I['bus']=D(F('M4.4 3H19.6A1.8 1.8 0 0 1 21.4 4.8V18.4H19V20.8H16V18.4H8V20.8H5V18.4H2.6V4.8A1.8 1.8 0 0 1 4.4 3Z'),F(R(4.8,5.2,14.4,5.4)),F(C(6.6,15,1.2)),F(C(17.4,15,1.2)))
names=[k for k in I if k!='food']
UPM=1000
fb=FontBuilder(UPM,isTTF=True); order=['.notdef','space']+names; fb.setupGlyphOrder(order)
cmap={32:'space'}; 
for i,n in enumerate(names): cmap[0xE000+i]=n
fb.setupCharacterMap(cmap); g={}; m={}
e=TTGlyphPen(None); g['.notdef']=e.glyph(); m['.notdef']=(1000,0); g['space']=TTGlyphPen(None).glyph(); m['space']=(1000,0)
k=UPM/24
for n in names:
    p=I[n]; p.convertConicsToQuads(0.02); p.simplify(fix_winding=True,keep_starting_points=False)
    t=TTGlyphPen(None); q=Cu2QuPen(t,1.0,reverse_direction=False); tp=TransformPen(q,(k,0,0,-k,0,880)); p.draw(tp); gl=t.glyph(); g[n]=gl
fb.setupGlyf(g)
for n in names: gl=g[n]; m[n]=(1000,gl.xMin if gl.numberOfContours else 0)
fb.setupHorizontalMetrics(m); fb.setupHorizontalHeader(ascent=880,descent=-120); fb.setupNameTable({'familyName':'DS Signs','styleName':'Regular'}); fb.setupOS2(sTypoAscender=880,sTypoDescender=-120,usWinAscent=880,usWinDescent=120); fb.setupPost(); fb.save('inst/Signs.ttf')
open('icons.txt','w').write('\n'.join(f'{n} {0xE000+i:04X}' for i,n in enumerate(names)))
print(len(names))
from PIL import Image,ImageDraw,ImageFont
im=Image.new('RGB',(1320,760),'#101214'); d=ImageDraw.Draw(im); F1=ImageFont.truetype('inst/Signs.ttf',80); F2=ImageFont.truetype('inst/Os.ttf',14); F3=ImageFont.truetype('inst/Signs.ttf',24)
for i,n in enumerate(names):
    x=20+(i%12)*108; y=12+(i//12)*148; d.text((x,y),chr(0xE000+i),font=F1,fill='#f2f3f1'); d.text((x,y+92),n,font=F2,fill='#8a8f94'); d.text((x+70,y+104),chr(0xE000+i),font=F3,fill='#f2f3f1')
im.save('/tmp/icons.png')
