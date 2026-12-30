#!/usr/bin/env python3
"""Build/web and Build/packets -> Site, the folder GitHub Pages serves. Everything heavy is gzipped (the page unpacks it) and cut below 90 MB a file."""
import html, json, os, re, shutil, subprocess, time, zlib
from concurrent.futures import ThreadPoolExecutor
W = os.path.realpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')); os.chdir(W); S = 'Site'; MOST = 90 << 20; M = '../Assets/DS/'; V = time.strftime('%Y%m%d%H%M')
def pack(a, b):
    """a file, gzipped, in as many parts as it needs; what has not changed since last time is not packed again"""
    Z = 'Build/zip/' + ('phone/' if '/phone/' in b else ''); os.makedirs(Z, exist_ok=True); note = Z + os.path.basename(b) + '.json'; st = os.stat(a); key = [st.st_size, st.st_mtime_ns]
    try:
        j = json.load(open(note))
        if j['key'] == key and all(os.path.exists(Z + n) for n in j['names']): return [shutil.copy(Z + n, os.path.join(os.path.dirname(b), n)) and n for n in j['names']], j['size']
    except (OSError, ValueError, KeyError): pass
    c = zlib.compressobj(9, zlib.DEFLATED, 31); n = k = 0; names = []; out = None; base = os.path.basename(b)
    with open(a, 'rb') as f:
        while True:
            d = f.read(1 << 22); z = c.compress(d) if d else c.flush()
            while z:
                if out is None or n >= MOST:
                    if out: out.close()
                    names.append(base + (f'.{k}' if k else '')); out = open(Z + names[-1], 'wb'); k += 1; n = 0
                p = z[:MOST - n]; out.write(p); n += len(p); z = z[len(p):]
            if not d: break
    out.close(); size = sum(os.path.getsize(Z + q) for q in names); json.dump(dict(key=key, names=names, size=size), open(note, 'w')); return [shutil.copy(Z + q, os.path.join(os.path.dirname(b), q)) and q for q in names], size
if __name__ == '__main__':
    shutil.rmtree(S, ignore_errors=True); [os.makedirs(S + d) for d in ('/game', '/packets', '/phone', '/page', '/licences')]; open(S + '/.nojekyll', 'w').close(); src = 'Build/web/Build'; j = {'first': 0, 'packets': {}, 'phone': {}, 'sizes': {}}; jobs = []
    for f in sorted(os.listdir(src)):
        e = f.split('.', 1)[1]; k = {'data': 'data', 'wasm': 'code', 'framework.js': 'framework', 'loader.js': 'loader'}.get(e)
        if k: jobs.append((k, f'{src}/{f}', f'{S}/game/daysheet.{e}.gz'))
    for f in sorted(os.listdir('Build/packets')):
        if '.' not in f and f != 'packets': jobs.append(('packet ' + f, 'Build/packets/' + f, f'{S}/packets/{f}.gz'))
    for f in sorted(os.listdir('Build/phone')) if os.path.isdir('Build/phone') else []:
        if '.' not in f and f != 'phone': jobs.append(('phone ' + f, 'Build/phone/' + f, f'{S}/phone/{f}.gz'))
    with ThreadPoolExecutor(4) as ex: done = list(ex.map(lambda q: pack(q[1], q[2]), jobs))
    for (k, a, b), (names, size) in zip(jobs, done):
        d = os.path.basename(os.path.dirname(b)); l = [d + '/' + n for n in names]; print(f'{k:16s} {os.path.getsize(a) / 1e6:7.1f} -> {size / 1e6:6.1f} MB')
        if k.startswith('packet '): j['packets'][k[7:]] = l; j['sizes'][k[7:]] = size
        elif k.startswith('phone '): j['phone'][k[6:]] = l
        else: j[k] = l; j['first'] += size
    json.dump(j, open(S + '/files.json', 'w')); print(f'first picture after {j["first"] / 1e6:.1f} MB, form with people after {(j["first"] + j["sizes"].get("cast", 0) + j["sizes"].get("wear", 0)) / 1e6:.1f} MB, Paris playable after {(j["first"] + sum(j["sizes"].get(n, 0) for n in ("cast", "wear", "stuff", "sound", "bus", "show", "paris"))) / 1e6:.1f} MB')
    subprocess.run([os.sys.executable, 'Tools/band.py'], check=True); shutil.copytree('Build/band', S + '/band', ignore=shutil.ignore_patterns('note.json')); shutil.copy('Tools/page/band.js', S + '/page/band.js')
    if os.path.isdir('Voice'): shutil.copytree('Voice', S + '/voice', ignore=shutil.ignore_patterns('_*', '.*'))         # what people say in their written talks, one file a line: Tools/Voice/bake.py
    open(S + '/index.html', 'w').write(open('Assets/WebGLTemplates/DaySheet/index.html').read().replace("V='0'", f"V='{V}'"))
    from fontTools import subset
    F = M + 'Art/Ui/Fonts/'; fonts = json.load(open('Tools/page/fonts.json'))
    for name, file in fonts.items():
        o = subset.Options(); o.flavor = 'woff2'; o.layout_features = ['kern', 'liga']; q = subset.load_font(F + file, o); s = subset.Subsetter(o); s.populate(unicodes=[*range(32, 383), 0x2013, 0x2014, 0x2018, 0x2019, 0x201c, 0x201d, 0x2026, 0x2713]); s.subset(q); subset.save_font(q, f'{S}/page/{name}.woff2', o)
    lic = sorted(f for f in os.listdir(F) if f.startswith('OFL')); [shutil.copy(F + f, S + '/licences/') for f in lic]
    from PIL import Image, ImageDraw, ImageFont
    im = Image.new('RGB', (512, 512), '#1b1a18'); d = ImageDraw.Draw(im); d.polygon([(86, 60), (420, 48), (434, 458), (98, 468)], fill='#efece3'); f = ImageFont.truetype(F + fonts['strong'], 150); d.text((112, 84), 'DAY', font=f, fill='#191816'); d.text((112, 208), 'SHEET'[:3], font=f, fill='#191816'); [d.line([(114, y), (404, y - 5)], fill='#191816', width=6) for y in (380, 412)]; im.resize((256, 256), Image.LANCZOS).save(S + '/page/icon.png')
    json.dump(dict(name='Day Sheet', short_name='Day Sheet', start_url='./', display='standalone', orientation='any', background_color='#1b1a18', theme_color='#1b1a18', icons=[dict(src='page/icon.png', sizes='256x256', type='image/png')]), open(S + '/manifest.json', 'w'))
    # credits: everything docs/CREDITS.md says, as a page
    def line(t): t = html.escape(t); t = re.sub(r'(https?://[^\s,;)]+[^\s,;).])', r'<a href="\1">\1</a>', t); return re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', re.sub(r'`(.+?)`', r'\1', t))
    out = []; li = False
    for l in open('../docs/CREDITS.md', encoding='utf8').read().split('\n'):
        b = l.startswith(('- ', '* '))
        if li and not b: out.append('</ul>'); li = False
        if l.startswith('#'): out.append('<h2>%s</h2>' % line(l.lstrip('# ')))
        elif b: out += ([] if li else ['<ul>']) + ['<li>%s</li>' % line(l[2:])]; li = True
        elif l.strip(): out.append('<p>%s</p>' % line(l))
    if li: out.append('</ul>')
    open(S + '/credits.html', 'w', encoding='utf8').write(open('Tools/page/credits.html', encoding='utf8').read().replace('{{ALL}}', '\n'.join(out) + '\n<h2>Letters</h2><p>Under the SIL Open Font Licence: ' + ', '.join(f'<a href="licences/{f}">{f[4:-4]}</a>' for f in lic) + '.</p>'))
    big = [f for r, _, q in os.walk(S) for f in q if os.path.getsize(os.path.join(r, f)) > 95e6]; print('site', subprocess.run(['du', '-sh', S], capture_output=True, text=True).stdout.split()[0], 'version', V, '| too big: ' + str(big) if big else '| every file under 95 MB')
