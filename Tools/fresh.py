#!/usr/bin/env python3
# Test help: the player in the saved test tour slept well and has eaten.   fresh.py
import json,os
p=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../Logs/drive/tour.json'); d=json.load(open(p))
me=[x for k,x in d['w']['people'].items() if k!='$id' and x.get('isPlayer')][0]
print({k:v for k,v in me.items() if k in('needs','need','mood','body','n','act','place')})
for k in ('needs','need','n'):
    if isinstance(me.get(k),list): me[k]=[.1]*len(me[k])
    elif isinstance(me.get(k),dict) and '$values' in me[k]: me[k]['$values']=[.1]*len(me[k]['$values'])
me['mood']=.68; b=me['body']
for k,v in dict(drunk=0,voice=1,hands=1,back=1,ears=1,health=1).items():
    if k in b: b[k]=v
json.dump(d,open(p,'w'),ensure_ascii=False,separators=(',',':'))
