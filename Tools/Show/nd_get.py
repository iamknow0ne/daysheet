# Fetches the chosen drum hits under readable names: piece_mic.art.vel.rr.flac ; and plain DI strings (Karoryfer, CC0) for bass and for measuring.
import os,json,subprocess,urllib.parse
from concurrent.futures import ThreadPoolExecutor
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'nd_index.py')).read().split("bad=0")[0].replace('__file__','"'+os.path.abspath(__file__)+'"'))
O=H+'/dl/kit'; os.makedirs(O,exist_ok=True); base='https://raw.githubusercontent.com/sfzinstruments/WilkinsonAudio.NakedDrums/master/'
W=[]
def want(g,art,vels,rr,skip=0):
    for v in vels:
        for i,f in enumerate(idx[g]['$'+art][v][skip:skip+rr]): W.append((base+urllib.parse.quote(have[f]),f'{O}/{g}.{art}.{v}.{i}.flac')) if f in have else print('no',f)
for m in('in','sub','oh','cr','fr'): want('kick_'+m,'center',('40','50'),8)
print([idx['snare_top1']['$center']['50'][i] for i in(0,9,10,19)])
B=0 if 'Black' in idx['snare_top1']['$center']['50'][0] else 10
for m in('top1','bot','oh','cr','fr'): want('snare_'+m,'center',('10','20','40','50'),8,B)
want('snare_top1','sidestick',('50',),3); want('snare_oh','sidestick',('50',),3)
for t in(1,2,4,5):
    for m in('di','oh','fr'): want(f'tom{t}_{m}','center',('20','30'),6)
for c in('crash1','crash2'):
    for m in('oh','ch','fr'): want(f'{c}_{m}','edge',('20','30'),5); want(f'{c}_{m}','choke',('10',),2)
for c in('china1','china2'):
    for m in('oh','ch','fr'): want(f'{c}_{m}','edge',('20','30'),5)
for m in('oh','ch'): want(f'splash1_{m}','edge',('30',),4)
for m in('oh','di'): want(f'ride_{m}','bow',('20','30'),6); want(f'ride_{m}','bell',('10',),8)
for m in('oh','di'):
    for a in('tight','half','open'): want(f'hats_{m}',a,('20','30'),8)
    want(f'hats_{m}','pedal',('10',),4)
K='https://raw.githubusercontent.com/sfzinstruments/karoryfer.black-and-blue-basses/main/Samples/'; os.makedirs(H+'/dl/di',exist_ok=True)
for x in json.load(open('/tmp/ds_tree_karoryfer.black-and-blue-basses.json'))['tree']:
    p=x['path']; n=os.path.basename(p)
    if p.endswith('.wav') and (('fake_det/' in p and '_ff_' in n) or ('babyblue/reg' in p and '_ff_' in n and re.search(r'_(b1|c2|db2|d2|eb2|e2|f2|gb2|g2|ab2|a2|bb2|b2|c3|db3|d3|eb3|e3)_',n)) or re.search(r'darkblack_(b1|e2|a2)_(f|ff)_rr1',n) or re.search(r'darkblack_(b1|e2)_stac',n)): W.append((K+p.split('Samples/')[1],H+'/dl/di/'+n))
G='https://raw.githubusercontent.com/sfzinstruments/karoryfer.black-and-green-guitars/main/Samples/'
for g in('green','black'):
    for n in('stac/staccato_e3_rr1','stac/staccato_e3_rr2','stac/staccato_a3_rr1','stac/staccato_e4_rr1','ord/twang_e3_f_rr1','ord/twang_e3_f_rr2','ord/twang_a3_f_rr1','ord/twang_e4_f_rr1','ord/twang_e5_f_rr1'): W.append((f'{G}{g}/{n}.wav',f'{H}/dl/di/{g}_{os.path.basename(n)}.wav'))
def get(w):
    u,o=w
    if os.path.exists(o) and os.path.getsize(o)>500: return 0
    r=subprocess.run(['curl','-sLf','--retry','4','-o',o+'.t',u]).returncode
    if r==0: os.rename(o+'.t',o)
    else: print('fail',u)
    return r
with ThreadPoolExecutor(12) as ex: R_=list(ex.map(get,W))
print(len(W),'failed',sum(1 for r in R_ if r)); subprocess.run(f'du -sh {O} {H}/dl/di; cat "{H}/dl/nd/LICENSE" | head -5',shell=True)
