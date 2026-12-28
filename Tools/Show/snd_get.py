# The recordings the rooms and small sounds are cut from: Freesound clips that their authors released as CC0 (checked list of the FSD50K set).
import json,os,shutil,subprocess
from concurrent.futures import ThreadPoolExecutor
H=os.path.dirname(os.path.abspath(__file__)); O=H+'/dl/fs'; C=json.load(open('/Users/hostin/vibecoding/Gloamreach/Tools/dl/snd/cc0.json'))
U='''379384 191388 413566 432996 419783 392257 404975 389712 215685 54909 263523 263527 336648 88771 93110 244947 260122 414297 174229 363712 406428 406438 406443 419969 372548 241701 151845 260123 260121 260124 267250 340928 340931 340932 340934 335585 17123 128017
346684 346685 346689 267246 267247 267248 81194 397434 397435 360620 182825 62375 62378 124022 220817 333421 333420 333418 400590 397010 429149 424793 274349 360702 161340 274510 196091 277024 354037 119145 238393 238950 421519 365655 404438 389447 416944 421800 397252
413272 413274 388490 48980 398919 402464 428347 406197 334683 379373 392258 392259 409230 388477 388478 393454 393455 393456 393457 393458 391777 396429 432775 153290 333450 410783 244797 214848 214850 376862 377500 426355 369839 83704 369720 71234 256211 386404 406883 389687 405043 386202 386203 386204 386206 386208 386209 113524
398981 398982 398983 398984 416288 404477 424384 133448 320139 428569 245194 245200 412036 418860 398412 425245 249931 32903 430627 399624 399627 432380 422652 399641 138058 138060 138052 366111 431902 405114 405112 421134 204468 232567 404472 265754 388509 399089 381375 420469 202636'''.split()
D=['/Users/hostin/vibecoding/Gloamreach/Tools/dl/snd/wav/','/Users/hostin/vibecoding/ZombieBagarre-work/Face/Tools/dl/snd/wav/']
def get(i):
    p=f'{O}/{i}.wav'
    if os.path.exists(p) and os.path.getsize(p)>1000: return 0
    for d in D:
        if os.path.exists(d+i+'.wav'): shutil.copy(d+i+'.wav',p); return 0
    if i not in C: print('not in list',i); return 1
    r=subprocess.run(['curl','-sLf','--retry','4','-o',p+'.t',f"https://huggingface.co/datasets/Fhrozen/FSD50k/resolve/main/clips/{C[i]['set']}/{i}.wav"]).returncode
    if r==0: os.rename(p+'.t',p)
    else: print('failed',i)
    return r
with ThreadPoolExecutor(8) as ex: print('failed',sum(1 for r in ex.map(get,sorted(set(U))) if r))
json.dump({i:C[i] for i in U if i in C},open(O+'/titles.json','w')); subprocess.run(['tar','cf',H+'/dl/fs.tar','-C',H+'/dl','fs'],env=dict(os.environ,COPYFILE_DISABLE='1')); print('done')
