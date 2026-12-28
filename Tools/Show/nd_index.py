# Naked Drums (Wilkinson Audio, CC BY 4.0): reads the sfz map and fetches the hits the set needs.
import os,re,json,sys,subprocess
from concurrent.futures import ThreadPoolExecutor
H=os.path.dirname(os.path.abspath(__file__)); R=H+'/dl/nd/Wilkinson Audio/Naked Drums'; D=R+'/Data'
ALL=[x['path'] for x in json.load(open('/tmp/ds_tree_WilkinsonAudio.NakedDrums.json'))['tree'] if x['path'].endswith('.flac')]; have={p.rsplit('/',1)[1]:p for p in ALL}
idx={}
def walk(f,env,label):
    for l in open(f,errors='replace'):
        l=l.strip()
        m=re.match(r'#define\s+(\$\w+)\s+(\S+)',l)
        if m: env[m[1]]=m[2]; continue
        m=re.match(r'#include\s+"\.\./Data/(.+)"',l)
        if m: walk(D+'/'+m[1],env,label); continue
        m=re.match(r'group_label=(.*)',l)
        if m: label[0]=m[1].strip()
        if 'sample=' in l:
            s=l[l.index('sample=')+7:].split(' volume')[0].strip(); s=s.split(' ')[0] if ' ' in s and '$' not in s.split(' ',1)[1] else s
            for k in sorted(env,key=len,reverse=True): s=s.replace(k,env[k])
            v=re.search(r'region_label=(\$\w+)',l); vel=env.get(v[1],'?') if v else '?'
            idx.setdefault(label[1],{}).setdefault(label[0],{}).setdefault(vel,[]).append(s)
for g in sorted(os.listdir(D+'/group')): walk(D+'/group/'+g,{'$ext':'flac'},['?',g[:-4]])
bad=0
for g,a in idx.items():
    print(g,{k:{v:len(s) for v,s in x.items()} for k,x in a.items()}); bad+=sum(1 for x in a.values() for s in x.values() for f in s if f not in have)
print('missing',bad); json.dump(idx,open(H+'/dl/nd_index.json','w'))
