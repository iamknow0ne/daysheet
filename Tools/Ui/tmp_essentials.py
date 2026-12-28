# TMP essentials, only what is used, inside our own folder. Same ids as the package, so a later import finds them.
import os, shutil
S='/tmp/tmpx'; D='Assets/DS/Art/Ui/TMP'
keep=lambda p: ('/Shaders/' in p and not any(x in p for x in ('shadergraph','Surface','SSD','Bitmap'))) or '/Resources' in p or p.endswith('/Shaders') or p.endswith('TextMesh Pro') or '/Fonts' in p
for d in os.listdir(S):
    f=S+'/'+d+'/pathname'
    if not os.path.exists(f): continue
    p=open(f).read().split('\n')[0].strip()
    if not keep(p): continue
    t=D+p.replace('Assets/TextMesh Pro',''); a=S+'/'+d+'/asset'
    if os.path.exists(a): os.makedirs(os.path.dirname(t),exist_ok=True); shutil.copyfile(a,t)
    else: os.makedirs(t,exist_ok=True)
    shutil.copyfile(S+'/'+d+'/asset.meta',t+'.meta')
