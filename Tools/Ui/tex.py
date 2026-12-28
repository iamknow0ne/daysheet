# Every texture the interface uses, made here from noise and light. No photographs, no borrowed images.
import numpy as np, sys
from PIL import Image, ImageDraw, ImageFilter
from scipy.ndimage import gaussian_filter as gf, map_coordinates
rng=np.random.default_rng(12)
def fbm(h,w,base=4,oct=6,seed=0,gain=.5):
    r=np.random.default_rng(seed); o=np.zeros((h,w)); a=1
    for i in range(oct):
        n=base*2**i; g=r.random((max(2,int(n*h/w))+2,n+2)); 
        y=np.linspace(0,g.shape[0]-1.001,h); x=np.linspace(0,g.shape[1]-1.001,w)
        o+=a*map_coordinates(g,np.meshgrid(y,x,indexing='ij'),order=3,mode='reflect'); a*=gain
    o-=o.min(); return o/o.max()
def light(hf,k,ang=.9):
    gy,gx=np.gradient(hf); return 1+k*(gx*np.cos(ang)+gy*np.sin(ang))
def save(a,n,q=93,mode=None):
    a=np.clip(a,0,255).astype(np.uint8); im=Image.fromarray(a); im.save('tex/'+n,**({'quality':q} if n.endswith('jpg') else {})); print(n,im.size)

def creases(h,w,n,seed,folds=()):
    """Paper that has been folded in four and carried in a back pocket."""
    r=np.random.default_rng(seed); f=np.zeros((h,w)); Y,X=np.mgrid[0:h,0:w].astype(float)
    for _ in range(n):
        a=r.random()*np.pi; c,s=np.cos(a),np.sin(a); d=(X-r.random()*w)*c+(Y-r.random()*h)*s+18*np.sin((Y*c-X*s)/r.uniform(60,220)+r.random()*6)
        along=(Y-r.random()*h)*c-(X-r.random()*w)*s; f+=r.uniform(.2,1)*np.sign(d)*np.minimum(np.abs(d),r.uniform(20,90))*np.exp(-(along/r.uniform(120,420))**2)*np.exp(-np.abs(d)/r.uniform(60,200))*.02
    for ax,p,k in folds:
        d=(Y-p*h if ax=='h' else X-p*w); f+=k*np.exp(-np.abs(d)/14.)
    return f
def paper():
    h,w=1980,1400; f=creases(h,w,46,3,[('h',.497,2.4),('v',.503,-1.8)])+fbm(h,w,3,4,5)*9
    s=gf(light(f,.17),.8); fine=rng.normal(0,1,(h,w)); g=np.clip(s,.8,1.1)*(1+.006*gf(fine,.7)*1.6)
    big=fbm(h,w,2,3,9); g*=.955+.05*big
    col=np.stack([g*238,g*240,g*241],-1)                                        # cheap office paper: cool, not cream
    Y,X=np.mgrid[0:h,0:w]; e=np.minimum(np.minimum(X,w-1-X),np.minimum(Y,h-1-Y)); col*=(1-.10*np.exp(-e/26.))[...,None]
    save(col,'paper.jpg')
def tape():
    """A strip of black cloth tape, torn by hand at both ends."""
    h,w=190,760; Y,X=np.mgrid[0:h,0:w].astype(float); weave=.5+.25*np.sin(X*2*np.pi/3.6)+.25*np.sin(Y*2*np.pi/4.4); 
    wr=creases(h,w,14,8)+fbm(h,w,8,4,21)*5; g=(27+9*weave*fbm(h,w,20,3,4))*np.clip(light(wr,.9,1.2),.55,1.9)+5
    r=np.random.default_rng(5); lt=16+gf(r.normal(0,1,h),1.2)*7+gf(r.normal(0,1,h),9)*22; rt=w-16+gf(r.normal(0,1,h),1.2)*7+gf(r.normal(0,1,h),9)*24
    al=np.clip(X-lt[:,None],0,1)*np.clip(rt[:,None]-X,0,1)*np.clip(Y-2,0,1)*np.clip(h-3-Y,0,1)
    save(np.dstack([g,g,g*1.02,al*255]),'tape.png')
def stickers(base,h,w,n2,n3):
    """Bands that came through. All invented."""
    from PIL import ImageFont
    F=lambda n,z,ax=None: (lambda q:(q.set_variation_by_axes(ax) if ax else None,q)[1])(ImageFont.truetype(n,z))
    r=np.random.default_rng(17)
    L=[('Saltmarrow','fonts/Bricolage.ttf',[40,75,800],(232,232,226),(24,60,54),470,1930,300,-8,'r'),('KIOSQUE','inst/PrintBig.ttf',None,(26,26,28),(226,190,60),150,2230,560,5,'r'),('Wet Carpet','fonts/Reenie.ttf',None,(240,240,238),(120,30,40),330,1760,760,-14,'o'),
       ('Aire de Repos','inst/PrintBig.ttf',None,(238,240,244),(28,70,150),330,2190,980,3,'r'),('Ninety Ohms','fonts/Schibsted.ttf',[800],(20,20,22),(222,222,216),300,1500,190,11,'o'),('Béton Doux','fonts/Bricolage.ttf',[90,100,300],(60,58,56),(206,204,198),360,1880,1200,-3,'r'),
       ('Sourdine 88','inst/PrintBig.ttf',None,(230,86,60),(18,18,20),300,2390,140,-5,'r'),('Les Voisins','fonts/Aurore.ttf',None,(24,30,80),(230,232,236),330,60,1030,7,'r'),('Trois Fois Merde','inst/PrintBig.ttf',None,(242,242,240),(150,36,84),360,20,420,-6,'r'),('Load Bearing','fonts/Hanken.ttf',[800],(230,230,60),(30,30,32),260,300,1250,4,'r')]
    for t,f,ax,ink,bg,sz,x,y,ang,shape in L:
        z=60; q=F(f,z,ax); bb=q.getbbox(t); tw=bb[2]-bb[0]; z=int(z*sz*.82/tw); q=F(f,z,ax); bb=q.getbbox(t); tw,th=bb[2]-bb[0],bb[3]-bb[1]
        H=int(th*1.75) if shape=='r' else int(sz*.62); im=Image.new('RGBA',(sz,H),(0,0,0,0)); d=ImageDraw.Draw(im)
        (d.rounded_rectangle([0,0,sz-1,H-1],7,fill=bg+(255,)) if shape=='r' else d.ellipse([0,0,sz-1,H-1],fill=bg+(255,))); d.text(((sz-tw)/2-bb[0],(H-th)/2-bb[1]),t,font=q,fill=ink+(255,)); im=im.rotate(ang,expand=True,resample=Image.BICUBIC)
        a=np.array(im,float); hh,ww=a.shape[:2]; x0,y0=max(0,x),max(0,y); x1,y1=min(w,x+ww),min(h,y+hh); a=a[y0-y:y1-y,x0-x:x1-x]; wear=np.clip((n2[y0:y1,x0:x1]*.6+n3[y0:y1,x0:x1]*.5-r.uniform(.30,.42))*7,0,1); al=(a[...,3]/255*wear)[...,None]
        c=a[...,:3]*.30+8; base[y0:y1,x0:x1]=base[y0:y1,x0:x1]*(1-al)+(c*(.75+.4*n3[y0:y1,x0:x1,None]))*al
    return base
def door():
    """The dressing-room door: black paint, thirty years of tape and boots, one lamp above."""
    h,w=1440,2560; Y,X=np.mgrid[0:h,0:w].astype(float); n1,n2,n3=fbm(h,w,3,6,31),fbm(h,w,24,5,32),fbm(h,w,90,3,33)
    hf=n2*7+n3*3+np.cumsum(rng.normal(0,.12,(h,w)),0)*.12; hf=gf(hf,.9)
    base=np.stack([np.full((h,w),30.),np.full((h,w),31.),np.full((h,w),33.)],-1); base*=(.8+.4*n1)[...,None]
    r=np.random.default_rng(4); sc=Image.new('L',(w,h),0); d=ImageDraw.Draw(sc)
    for _ in range(900):                                                        # boots and cases: short, low, in bunches
        low=r.random()<.8; x,y=r.normal(w*r.choice([.12,.3,.62,.9]),170),h*(1-abs(r.normal(0,.16))) if low else r.random()*h; a=r.normal(.1,.35) if low else r.normal(1.4,.7); L=r.exponential(34)+5; bend=r.normal(0,.5); pts=[]
        for t in np.linspace(0,1,9): pts.append((x+L*t*np.cos(a+bend*t),y+L*t*np.sin(a+bend*t)))
        d.line(pts,fill=int(r.integers(12,130)),width=int(r.integers(1,4)))
    sc=gf(np.array(sc,float),1.0)/255*np.clip((n3-.3)*3,0,1); base+=sc[...,None]*np.array([58,55,50])
    rs=np.zeros((h,w))                                                          # old tape leaves its glue along the edges
    for _ in range(30):
        x,y=r.integers(-60,w),r.integers(0,int(h*.86)); ww,hh=r.integers(90,320),r.integers(44,52)
        if r.random()<.3: ww,hh=hh,ww
        m=np.zeros((h,w)); m[max(0,y):y+hh,max(0,x):x+ww]=1; inn=gf(m,6); rs=np.maximum(rs,m*(1.05-inn)*r.uniform(.4,1.3))
    rs=gf(rs,.8)*np.clip((n2-.36)*3.4,0,1)*(.3+.7*n3); base+=rs[...,None]*np.array([66,63,55])
    base=stickers(base,h,w,n2,n3)
    L=np.clip(light(hf,.34,1.35),.35,2.1); lamp=np.exp(-(((X-w*.40)/(w*.56))**2+((Y-h*.22)/(h*.70))**2)); warm=np.stack([1.32*lamp+.10,1.05*lamp+.10,.78*lamp+.12],-1)
    c=base*L[...,None]*warm*1.8; c+=rng.normal(0,1.6,(h,w,1)); save(c,'door.jpg',90)
def seyes():
    """French school ruling: 8 mm squares, three finer lines between, red margin. 200 px = 25.4 mm on this page (8 mm = 64 px)."""
    h,w=1920,1408; im=Image.new('RGB',(w,h),(244,246,248)); d=ImageDraw.Draw(im); u=64
    for y in range(int(u*2.5),h,16):
        k=(y-int(u*2.5))%u==0; d.line([0,y,w,y],fill=(150,150,205) if k else (205,214,236),width=2 if k else 1)
    x0=u*4
    for x in range(x0%u,w,u): d.line([x,0,x,h],fill=(196,196,226),width=1)
    d.line([x0,0,x0,h],fill=(226,110,130),width=3)
    a=np.array(im,float); f=creases(h,w,12,7)+fbm(h,w,3,4,15)*11; s=np.clip(light(f,.13),.86,1.08); a*=s[...,None]
    Y,X=np.mgrid[0:h,0:w].astype(float); a*=(1-.42*np.exp(-X/60.)-.05*np.exp(-(w-X)/30.))[...,None]                       # the gutter
    a*=(1+.012*rng.normal(0,1,(h,w)))[...,None]; save(a,'seyes.jpg')
    # the page on the left: gutter on the other side, same margin
    b=np.array(im,float)*s[::-1,::-1][...,None]; b*=(1-.42*np.exp(-(w-X)/60.)-.05*np.exp(-X/30.))[...,None]; b*=(1+.012*rng.normal(0,1,(h,w)))[...,None]; save(b,'seyes_left.jpg')
def night():
    """The phone's wallpaper: a motorway through a wet bus window, five in the morning."""
    h,w=1560,720; Y,X=np.mgrid[0:h,0:w].astype(float); a=np.zeros((h,w,3)); a+=np.stack([10+16*np.exp(-((Y-h*.52)/210)**2),13+15*np.exp(-((Y-h*.52)/210)**2),20+16*np.exp(-((Y-h*.5)/260)**2)],-1)
    r=np.random.default_rng(41); 
    def bokeh(x,y,rad,c,k):
        dd=np.hypot(X-x,Y-y); m=np.clip(rad-dd,0,1.6)/1.6; ring=.62+.38*np.clip((dd-rad*.72)/(rad*.28),0,1); a[:]+=(m*ring*k)[...,None]*np.array(c)
    for i in range(15): t=i/15; bokeh(60+t*620+r.normal(0,8),h*.50-150*(1-t)**1.6-20+r.normal(0,5),46*(1-t)**1.1+9,(255,168,84),.34+.2*r.random())
    for i in range(20): bokeh(r.uniform(300,700),h*.545+r.normal(0,34),r.uniform(8,26),(240,40,30),.28+.2*r.random())
    for i in range(13): bokeh(r.uniform(20,330),h*.56+r.normal(0,30),r.uniform(12,34),(225,232,255),.24+.2*r.random())
    for i in range(6): bokeh(r.uniform(420,700),h*.44+r.normal(0,30),r.uniform(12,22),(70,150,255),.24)
    a=gf(a,(1.6,1.6,0)); src=a.copy()                                          # drops on the glass: each shows the scene upside down
    for _ in range(520):
        x,y,rad=r.uniform(0,w),r.uniform(0,h),abs(r.normal(0,5))+1.6
        if r.random()<.05: rad*=2.4
        x0,x1,y0,y1=int(max(0,x-rad-2)),int(min(w,x+rad+3)),int(max(0,y-rad*1.2-2)),int(min(h,y+rad*1.2+3)); xs,ys=X[y0:y1,x0:x1],Y[y0:y1,x0:x1]; q=np.hypot(xs-x,(ys-y)/1.12)/rad; m=np.clip((1-q)*rad,0,1)
        if m.size==0: continue
        sx=np.clip(x-(xs-x)*14,0,w-1).astype(int); sy=np.clip(h*.52-(ys-y)*20,0,h-1).astype(int); inside=src[sy,sx]*(1.15-.6*q[...,None])+8; a[y0:y1,x0:x1]=a[y0:y1,x0:x1]*(1-m[...,None]*.9)+inside*m[...,None]*.9
    for _ in range(9):                                                          # tracks where drops have run
        x=r.uniform(0,w); y=r.uniform(0,h*.6); L=r.uniform(120,460); px=x+gf(r.normal(0,1,h),24)*20; m=np.exp(-((X-px[:,None])/3.2)**2)*np.clip((Y-y)/40,0,1)*np.clip((y+L-Y)/20,0,1); a=a*(1-.35*m[...,None])+m[...,None]*7
    a+=r.normal(0,2.2,(h,w,1)); save(a,'night.jpg',92)
def lam():
    """Light on a laminated pass: scratches and one soft reflection, white with alpha."""
    h,w=1200,800; Y,X=np.mgrid[0:h,0:w].astype(float); g=np.exp(-((X*.8+Y*.5-520)/120)**2)*.16+np.exp(-((X*.8+Y*.5-800)/40)**2)*.07; im=Image.new('L',(w,h),0); d=ImageDraw.Draw(im); r=np.random.default_rng(3)
    for _ in range(130):
        x,y=r.uniform(0,w),r.uniform(0,h); a=r.uniform(0,6.3); L=r.uniform(20,220); d.line([x,y,x+L*np.cos(a),y+L*np.sin(a)],fill=int(r.uniform(14,60)),width=1)
    al=g*255+gf(np.array(im,float),.6)*(.25+g*3); save(np.dstack([np.full((h,w),255.)]*3+[al]),'gloss.png')
def soft():
    n=256; Y,X=np.mgrid[0:n,0:n].astype(float); q=np.clip(1-np.hypot(X-127.5,Y-127.5)/127.5,0,1); a=(q*q*(3-2*q)); save(np.dstack([np.full((n,n),255.)]*3+[a*255]),'soft.png')
    # vignette: clear in the middle, black at the edge
    q=np.hypot((X-127.5)/127.5,(Y-127.5)/127.5); a=np.clip((q-.42)/.95,0,1)**1.7; save(np.dstack([np.full((n,n),255.)]*3+[a*255]),'edge.png')
    # an eyelid: solid, with a soft curved rim and a few lashes of shadow
    h,w=512,1024; Y,X=np.mgrid[0:h,0:w].astype(float); rim=h*.52+((X-w/2)/(w/2))**2*h*.28; a=np.clip((rim-Y)/(h*.20)+.5,0,1); a=a*a*(3-2*a); save(np.dstack([np.zeros((h,w))]*3+[a*255]),'lid.png')
def pen():
    """Marks made by hand on a form: a loop round the answer, a cross, a highlighter. White, coloured in the game."""
    r=np.random.default_rng(8)
    def loop(w,h,n,seed,wide=5.2):
        r=np.random.default_rng(seed); K=4; im=Image.new('L',(w*K,h*K),0); d=ImageDraw.Draw(im); a0=-2.3+r.normal(0,.2); T=np.linspace(0,1,400); a=a0+T*(2*np.pi+.75); gx=1-T*.045+gf(r.normal(0,1,400),60)*.16; gy=1-T*.10+gf(r.normal(0,1,400),60)*.2; x=(w/2+(w/2-9)*np.sign(np.cos(a))*np.abs(np.cos(a))**.82*gx)*K; y=(h/2+(h/2-9)*np.sin(a)*gy)*K; pr=np.clip(1+gf(r.normal(0,1,400),14)*1.6,.5,1.5)
        for i in range(399): q=wide*K*pr[i]/2; d.line([x[i],y[i],x[i+1],y[i+1]],fill=255,width=int(2*q)); d.ellipse([x[i]-q,y[i]-q,x[i]+q,y[i]+q],fill=255)
        al=np.array(im.resize((w,h),Image.LANCZOS),float); al*=.82+.18*np.random.default_rng(seed).random((h,w)); save(np.dstack([np.full((h,w),255.)]*3+[al]),n)
    loop(160,150,'loop1.png',3,5); loop(330,140,'loop2.png',4,5); loop(560,130,'loop4.png',9,5)
    w,h=640,96; Y,X=np.mgrid[0:h,0:w].astype(float); edge=lambda s:gf(np.random.default_rng(s).normal(0,1,w),26)*16; t=10+edge(1); b=h-11+edge(2); a=np.clip(Y-t,0,1)*np.clip(b-Y,0,1); l=8+gf(r.normal(0,1,h),5)*14; q=w-10+gf(r.normal(0,1,h),5)*14; a*=np.clip(X-l[:,None],0,1)*np.clip(q[:,None]-X,0,1); a*=.80+.16*fbm(h,w,3,2,6)+.12*np.exp(-np.abs(Y-b)/3)+.10*np.exp(-np.abs(X-q[:,None])/7); save(np.dstack([np.full((h,w),255.)]*3+[np.clip(a,0,1)*255]),'mark.png')
def crack():
    """The corner that met a pavement in Leipzig."""
    r=np.random.default_rng(22); K=3; n=260; im=Image.new('L',(n*K,n*K),0); d=ImageDraw.Draw(im); o=(n*K*.985,n*K*.02)
    ends=[]
    for a in np.linspace(1.72,3.02,9)+r.normal(0,.05,9):
        x,y=o; L=r.uniform(.35,.95)*n*K; q=a; pts=[(x,y)]
        for k in range(9): q=a+r.normal(0,.11); x+=np.cos(q)*L/9; y+=np.sin(q)*L/9; pts.append((x,y))
        ends.append(pts); 
        for k in range(9): d.line([pts[k],pts[k+1]],fill=int(235*(1-k/10)),width=max(1,int(4-k*.36)))
    for ring in (2,4): 
        for p,q in zip(ends,ends[1:]):
            if r.random()<.75: d.line([p[ring],q[min(9,ring+r.integers(0,2))]],fill=120,width=2)
    al=np.array(im.resize((n,n),Image.LANCZOS),float); save(np.dstack([np.full((n,n),255.)]*3+[al*.8]),'crack.png')
which=sys.argv[1:] or ['paper','tape','door','seyes','night','lam','soft','pen','crack']
for f in which: globals()[f]()
