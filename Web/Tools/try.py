#!/usr/bin/env python3
"""Plays the site in a browser of its own, without a window, and takes pictures of the page (never of the screen):
  Web/Tools/.venv/bin/python Web/Tools/try.py [desk|laptop|phone|tall] step step ...
steps:  ready | world | wait:SECONDS | say:COMMAND (as Tools/drive.sh) | state | shot:NAME | key:KEY | down:KEY | up:KEY | click:X,Y | tap:X,Y | touch:N,X,Y | lift:N | move:X,Y | js:CODE | fps:SECONDS | times | heap
Pictures go to Web/Captures. URL=... another address. BR=webkit Safari's engine. GPU=soft no graphics chip."""
import asyncio, os, sys, time
from playwright.async_api import async_playwright
W = os.path.realpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')); C = W + '/Captures/'; os.makedirs(C, exist_ok=True); a = sys.argv[1:]; mode = a.pop(0) if a and a[0] in ('desk', 'laptop', 'phone', 'tall') else 'desk'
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
        pg.on('console', lambda m: note(m.type + ' ' + m.text.replace('\n', ' < '))); pg.on('pageerror', lambda e: note('PAGEERROR ' + str(e))); pg.on('requestfailed', lambda r: note('FAILED ' + r.url)); pg.on('crash', lambda *_: (note('CRASH'), crashed.__setitem__(0, 1))); await pg.goto(os.environ.get('URL', 'http://127.0.0.1:8930/'))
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
            elif k == 'times': print('   ', await pg.evaluate('JSON.stringify(window.dsTimes)'), flush=True)
            elif k == 'fps': print('   fps', await pg.evaluate("s=>new Promise(ok=>{const t=[];let l=0,e=performance.now()+s*1000;const f=n=>{if(l)t.push(n-l);l=n;n<e?requestAnimationFrame(f):ok((()=>{t.sort((a,b)=>a-b);const m=t.reduce((a,b)=>a+b,0)/t.length;return (1000/m).toFixed(1)+' (middle '+t[t.length>>1].toFixed(1)+' ms, worst twentieth '+t[Math.floor(t.length*.95)].toFixed(1)+' ms)'})())};requestAnimationFrame(f)})", float(v)), flush=True)
            elif k == 'heap': print('   heap MB', await pg.evaluate("(()=>{const m=game.Module;const h=m.HEAPU8||m.HEAP8;return h?Math.round(h.buffer.byteLength/1048576):(performance.memory?'js '+Math.round(performance.memory.usedJSHeapSize/1048576):'?')})()"), flush=True)
        await b.close()
asyncio.run(main())
