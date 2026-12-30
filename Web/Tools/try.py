#!/usr/bin/env python3
"""Plays the site in a browser of its own, without a window, and takes pictures of the page (never of the screen):
  Web/Tools/.venv/bin/python Web/Tools/try.py [desk|laptop|phone|tall] step step ...
steps:  ready | world | wait:SECONDS | say:COMMAND (as Tools/drive.sh) | state | shot:NAME | key:KEY | down:KEY | up:KEY | click:X,Y | tap:X,Y | touch:N,X,Y | lift:N | move:X,Y | js:CODE | fps:SECONDS | times | heap:WORD | reload
Pictures go to Web/Captures. URL=... another address. BR=webkit Safari's engine. GPU=soft no graphics chip."""
import asyncio, os, sys, time
from playwright.async_api import async_playwright
W = os.path.realpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')); C = W + '/Captures/'; os.makedirs(C, exist_ok=True); a = sys.argv[1:]; mode = a.pop(0) if a and a[0] in ('desk', 'laptop', 'phone', 'tall') else 'desk'
# counts what the page holds: Unity's own memory, pictures and corners on the graphics chip
COUNT = r'''(()=>{ const mem=[],G=WebAssembly.Memory; WebAssembly.Memory=function(o){ const m=new G(o); mem.push(m); return m; }; WebAssembly.Memory.prototype=G.prototype; const grab=r=>{ for(const e of Object.values((r.instance||r).exports||{})) if(e instanceof G) mem.push(e); return r; }; const I=WebAssembly.instantiate; WebAssembly.instantiate=async function(...a){ return grab(await I.apply(this,a)); }; const J=WebAssembly.instantiateStreaming; if(J) WebAssembly.instantiateStreaming=async function(...a){ return grab(await J.apply(this,a)); };
const P=WebGL2RenderingContext.prototype,S=new Map(),B=new Map(); let ts=0,bs=0,peak=0; const cur=(g,t)=>g.getParameter({3553:32873,32879:32874,35866:35869,34067:34068}[t>=34069&&t<=34074?34067:t]); const bpp=f=>({33321:1,33323:2,33325:2,34842:8,34836:16,33189:2,33190:4,35056:4,36012:4,33776:.5,33777:.5,33778:1,33779:1,35916:.5,35917:.5,35918:1,35919:1,36492:1,36493:1,37808:1,37812:.45,37815:.25,37840:1,37844:.45,37847:.25}[f]??4); const put=(M,k,v)=>{ const o=M.get(k)||0; M.set(k,v); peak=Math.max(peak,ts+bs+v-o); return v-o; }; const w=(n,f)=>{ const o=P[n]; P[n]=function(...a){ f(this,a); return o.apply(this,a); }; };
w('texStorage2D',(g,[t,l,f,x,y])=>{ let s=0; for(let i=0;i<l;i++) s+=Math.max(1,x>>i)*Math.max(1,y>>i); ts+=put(S,cur(g,t),s*bpp(f)*(t==34067?6:1)); }); w('texStorage3D',(g,[t,l,f,x,y,z])=>{ let s=0; for(let i=0;i<l;i++) s+=Math.max(1,x>>i)*Math.max(1,y>>i)*z; ts+=put(S,cur(g,t),s*bpp(f)); }); w('texImage2D',(g,a)=>{ if(a[1]==0&&a.length>=9) ts+=put(S,cur(g,a[0]),a[3]*a[4]*bpp(a[2])); }); w('compressedTexImage2D',(g,a)=>{ const k=cur(g,a[0]),n=a[6]&&a[6].byteLength||a[6]||0; ts+=put(S,k,(a[1]==0?0:S.get(k)||0)+n); }); w('deleteTexture',(g,[t])=>{ if(t&&S.has(t)){ ts-=S.get(t); S.delete(t); } });
w('bufferData',(g,a)=>{ const k=g.getParameter({34962:34964,34963:34965,35345:35368,35982:35983,36662:36662,36663:36663,35051:35053,35052:35055}[a[0]]); bs+=put(B,k,typeof a[1]=='number'?a[1]:(a.length>3&&a[4]?a[4]*(a[1].BYTES_PER_ELEMENT||1):a[1]?.byteLength||0)); }); w('deleteBuffer',(g,[t])=>{ if(t&&B.has(t)){ bs-=B.get(t); B.delete(t); } });
window.kept=()=>{ const M=x=>Math.round(x/1048576); return `unity ${M(Math.max(0,...mem.map(m=>m.buffer.byteLength)))} MB, pictures ${M(ts)}, corners ${M(bs)}, graphics peak ${M(peak)}, page ${M((performance.memory||{}).usedJSHeapSize||0)}`; }; })();'''
SIZE = dict(desk=(1920, 1080), laptop=(1440, 810), phone=(844, 390), tall=(390, 844))[mode]
async def main():
    async with async_playwright() as p:
        kit = os.environ.get('BR') == 'webkit'; b = await (p.webkit.launch(headless=True) if kit else p.chromium.launch(channel=os.environ.get('CH', 'chromium'), headless=True, args=['--use-angle=metal', '--enable-gpu', '--ignore-gpu-blocklist', '--mute-audio', '--autoplay-policy=no-user-gesture-required', *(['--disable-frame-rate-limit', '--disable-gpu-vsync'] if os.environ.get('FREE') else [])]))
        o = dict(viewport=dict(width=SIZE[0], height=SIZE[1])); hand = mode in ('phone', 'tall')
        if hand: o.update(device_scale_factor=3, is_mobile=not kit, has_touch=True, user_agent='Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.0 Mobile/15E148 Safari/604.1')
        x = await b.new_context(locale=os.environ.get('LANGUE', 'en-GB'), **o); pg = await x.new_page(); t0 = time.time(); seen = {}; fingers = {}; crashed = [0]
        def note(s):
            if any(w in s for w in ('memorysetup', 'Physics::Module', 'EXT_', 'GL_')): return
            k = s[:80]; seen[k] = seen.get(k, 0) + 1
            if seen[k] < 3: print(f'{time.time() - t0:6.1f} {s[:700]}', flush=True)
        pg.on('console', lambda m: note(m.type + ' ' + m.text.replace('\n', ' < '))); pg.on('pageerror', lambda e: note('PAGEERROR ' + str(e))); pg.on('requestfailed', lambda r: note('FAILED ' + r.url)); pg.on('crash', lambda *_: (note('CRASH'), crashed.__setitem__(0, 1))); await pg.add_init_script(open(os.environ['INIT']).read()) if os.environ.get('INIT') else None; await pg.add_init_script(COUNT); await pg.goto(os.environ.get('URL', 'http://127.0.0.1:8930/'), wait_until='domcontentloaded', timeout=120000)
        async def say(t): await pg.evaluate("t=>{window.dsSaid='';game.SendMessage('ask','Say',t)}", t)
        async def answer(sec=60):
            for _ in range(int(sec * 5)):
                r = await pg.evaluate('window.dsSaid||""')
                if r: return r
                await asyncio.sleep(.2)
            return '(no answer)'
        async def touch(kind):
            if 'cdp' not in fingers: fingers['cdp'] = await x.new_cdp_session(pg)
            await fingers['cdp'].send('Input.dispatchTouchEvent', dict(type=kind, touchPoints=[dict(x=q[0], y=q[1], id=int(i)) for i, q in fingers.items() if i != 'cdp']))
        for s in a or ['ready', 'shot:title']:
            if crashed[0]: break
            k, _, v = s.partition(':')
            if k == 'ready':
                for _ in range(1200):
                    if crashed[0] or await pg.evaluate("document.querySelector('#load').classList.contains('off')"): note('READY'); break
                    if await pg.evaluate("document.querySelector('#sheet').classList.contains('stop')"): note('STOPPED: ' + await pg.evaluate("document.querySelector('#note').textContent")); break
                    await asyncio.sleep(.25)
                else: note('NOT READY')
            elif k == 'world':
                for _ in range(600):
                    await say('state'); r = await answer(5)
                    if 'ready True' in r: note('WORLD ' + r); break
                    await asyncio.sleep(1)
                else: note('NO WORLD')
            elif k == 'wait': await asyncio.sleep(float(v))
            elif k == 'say': await say(v); print('  ', v, '->', (await answer(90)).strip()[:1500], flush=True)
            elif k == 'state': await say('state'); print('  ', await answer(5), flush=True)
            elif k == 'shot': await pg.screenshot(path=C + v + '.jpg', type='jpeg', quality=88, scale='css'); print('   ->', C + v + '.jpg', flush=True)
            elif k == 'key': await pg.keyboard.press(v, delay=90)
            elif k == 'down': await pg.keyboard.down(v)
            elif k == 'up': await pg.keyboard.up(v)
            elif k == 'text': await pg.keyboard.type(v, delay=40)
            elif k == 'move': await pg.mouse.move(*map(float, v.split(',')))
            elif k == 'click': X, Y = map(float, v.split(',')); await pg.mouse.move(X, Y); await asyncio.sleep(.15); await pg.mouse.down(); await asyncio.sleep(.09); await pg.mouse.up()
            elif k == 'tap': X, Y = map(float, v.split(',')); fingers['9'] = [X, Y]; await touch('touchStart'); await asyncio.sleep(.09); fingers.pop('9'); await touch('touchEnd')
            elif k == 'touch': n, X, Y = v.split(','); new = n not in fingers; fingers[n] = [float(X), float(Y)]; await touch('touchStart' if new else 'touchMove')
            elif k == 'lift': fingers.pop(v, None); await touch('touchEnd')
            elif k == 'js': print('   js', await pg.evaluate(v), flush=True)
            elif k == 'reload': await pg.reload(); seen.clear()
            elif k == 'times': print('   ', await pg.evaluate('JSON.stringify(window.dsTimes)'), flush=True)
            elif k == 'fps': print('   fps', await pg.evaluate("s=>new Promise(ok=>{const t=[];let l=0,e=performance.now()+s*1000;const f=n=>{if(l)t.push(n-l);l=n;n<e?requestAnimationFrame(f):ok((()=>{t.sort((a,b)=>a-b);const m=t.reduce((a,b)=>a+b,0)/t.length;return (1000/m).toFixed(1)+' (middle '+t[t.length>>1].toFixed(1)+' ms, worst twentieth '+t[Math.floor(t.length*.95)].toFixed(1)+' ms)'})())};requestAnimationFrame(f)})", float(v)), flush=True)
            elif k == 'heap': print('    MEMORY', v, await pg.evaluate('kept()'), flush=True)
        await b.close()
asyncio.run(main())
