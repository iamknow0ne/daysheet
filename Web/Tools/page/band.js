// The band in the browser, instrument by instrument. A song lies on the server in pieces of ten seconds; a piece holds five little stereo files, and each of their ten sides is one instrument.
// Only the piece that is playing and the next one are unpacked, so a phone can carry it. All pieces are started by the same clock, to the sample; at the seams they fade over each other for a moment.
(() => {
  const SEG = 10, LAP = .1, N = 10, LATE = .06, FADE = .03; let ctx = null, out, wet, echo, ch = [], now = null, said = 0, id = 0, idle = 0, last = 0;
  function room(c) { const l = Math.floor(c.sampleRate * 1.15), b = c.createBuffer(2, l, c.sampleRate); for (let s = 0; s < 2; s++) { const d = b.getChannelData(s); let low = 0; for (let i = 0; i < l; i++) { const x = i / l, k = Math.min(1, .55 * (1 - x) + .06); low += k * ((Math.random() * 2 - 1) - low); d[i] = i < c.sampleRate * .012 ? 0 : low * Math.pow(1 - x, 2.6) * Math.exp(-x * 2.2); } } return b; }
  function build(c) {
    ctx = c; out = c.createGain(); out.gain.value = 1; const lim = c.createDynamicsCompressor(); lim.threshold.value = -7; lim.knee.value = 5; lim.ratio.value = 9; lim.attack.value = .004; lim.release.value = .16; out.connect(lim); lim.connect(c.destination);
    wet = c.createGain(); wet.gain.value = 0; const hall = c.createConvolver(); hall.buffer = room(c); wet.connect(hall); hall.connect(out);
    echo = c.createGain(); echo.gain.value = 0; const d = c.createDelay(1), f = c.createGain(), q = c.createBiquadFilter(); d.delayTime.value = .42; f.gain.value = .5; q.type = 'lowpass'; q.frequency.value = 3200; echo.connect(d); d.connect(q); q.connect(f); f.connect(d); q.connect(out); q.connect(wet);
    ch = []; for (let i = 0; i < N; i++) { const a = c.createGain(), late = c.createDelay(.5), cut = c.createBiquadFilter(), vol = c.createGain(), pan = c.createStereoPanner ? c.createStereoPanner() : null; late.delayTime.value = LATE; cut.type = 'lowpass'; cut.frequency.value = 20000; cut.Q.value = .5; vol.gain.value = 0; a.connect(late); late.connect(cut); cut.connect(vol); if (pan) { vol.connect(pan); pan.connect(out); } else vol.connect(out); if (i !== 9) vol.connect(wet); if (i === 8) vol.connect(echo); ch.push({ a, late, cut, vol, pan, was: [0, 0, 20000, LATE] }); }
  }
  async function piece(s, k) {
    const r = await fetch('band/' + s.id + '/' + String(k).padStart(2, '0') + '.bin?b=' + s.book); if (!r.ok) throw Error('band ' + r.status); const all = await r.arrayBuffer(), h = new Uint32Array(all, 0, 5); let at = 20; const jobs = [];
    for (let i = 0; i < 5; i++) { const part = all.slice(at, at + h[i]); at += h[i]; jobs.push(new Promise((ok, no) => ctx.decodeAudioData(part, ok, no))); } return Promise.all(jobs);
  }
  function lay(s, k, bufs) {      // puts a piece on the clock, or the rest of it when it comes late
    if (now !== s || s.held != null) return; const t = ctx.currentTime + .02, a = s.t0 + k * SEG - FADE / 2, b = a + SEG, end = k + 1 >= s.count; if (t > b) return;
    bufs.forEach((buf, i) => {
      const src = ctx.createBufferSource(), g = ctx.createGain(), sp = ctx.createChannelSplitter(2), long = LAP * 2 + SEG, skip = buf.duration > long + .012 ? 1105 / 48000 : 0; src.buffer = buf; src.connect(g); g.connect(sp); sp.connect(ch[i * 2].a, 0); sp.connect(ch[i * 2 + 1].a, 1);
      const from = Math.max(a, t); src.start(from, LAP - FADE / 2 + skip + (from - a)); g.gain.setValueAtTime(0, from); g.gain.linearRampToValueAtTime(1, from + FADE); if (!end) { g.gain.setValueAtTime(1, Math.max(b, from + FADE)); g.gain.linearRampToValueAtTime(0, Math.max(b, from + FADE) + FADE); src.stop(b + FADE + .05); }
      s.on.push({ src, g, till: b + 1 }); src.onended = () => { try { src.disconnect(); g.disconnect(); sp.disconnect(); } catch (e) {} };
    });
    s.said = 2;
  }
  function look() {
    const s = now; if (!s || s.held != null) return; const at = ctx.currentTime + idle - s.t0, k = Math.max(0, Math.floor(at / SEG)); s.on = s.on.filter(q => q.till > ctx.currentTime); for (const q of Object.keys(s.got)) if (+q < k) delete s.got[q];
    for (const q of [k, k + 1]) { if (q >= s.count || s.asked[q] || q > k && s.asked[k] !== 2 && at > 1) continue; s.asked[q] = 1; piece(s, q).then(b => { s.asked[q] = 2; s.got[q] = b; s.bad = 0; lay(s, q, b); }).catch(e => { s.asked[q] = 0; if (++s.bad > 4 && s.said !== 2) { s.said = -1; console.error(e); } }); }
  }
  function hush(s, sec) { if (!s) return; const t = ctx.currentTime; for (const q of s.on) try { q.g.gain.cancelScheduledValues(t); q.g.gain.setTargetAtTime(0, t, Math.max(.005, sec / 4)); q.src.stop(t + sec + .05); } catch (e) {} s.on = []; }
  // A browser may hold the sound back until the first click, and a phone call takes it away. The song goes on by the wall clock meanwhile, and the sound joins in where it has got to.
  function wall() { const n = performance.now(), d = Math.min(.5, (n - last) / 1000); last = n; if (!ctx) return; if (ctx.state !== 'running') idle += d; else if (idle > .05 && now && now.held == null) { now.t0 -= idle; idle = 0; hush(now, .02); for (const k of Object.keys(now.got)) lay(now, +k, now.got[k]); } else if (!now) idle = 0; }
  setInterval(() => { wall(); if (now) look(); }, 200);
  window.dsBand = {
    book: null,
    play(c, name, at, wait) { const book = this.book && this.book[name]; if (!c || !book) return 0; if (!ctx) build(c); hush(now, .05); now = { n: ++id, id: name, count: book.n, book: book.v, t0: c.currentTime + wait - at, on: [], got: {}, asked: {}, bad: 0, said: 1, held: null }; now.t0 -= LATE; idle = 0; last = performance.now(); look(); return 1; },
    clock() { if (!now) return 0; if (now.held != null) return now.held; wall(); return ctx.currentTime + idle - now.t0 - LATE; },
    state() { return now ? now.said : 0; },
    // forty-four numbers: loudness, side, brightness and lateness of the ten, then the room, the echo and the whole
    set(p) { if (!ctx) return; const t = ctx.currentTime; for (let i = 0; i < N; i++) { const c = ch[i], v = p[i], s = p[10 + i], f = p[20 + i], l = LATE + p[30 + i], w = c.was; if (Math.abs(v - w[0]) > .002 || v === 0 && w[0] !== 0) { c.vol.gain.setTargetAtTime(v, t, .04); w[0] = v; } if (c.pan && Math.abs(s - w[1]) > .01) { c.pan.pan.setTargetAtTime(Math.max(-1, Math.min(1, s)), t, .06); w[1] = s; } if (Math.abs(f - w[2]) > w[2] * .02) { c.cut.frequency.setTargetAtTime(f, t, .06); w[2] = f; } if (Math.abs(l - w[3]) > .002) { c.late.delayTime.setTargetAtTime(Math.max(0, Math.min(.4, l)), t, .12); w[3] = l; } } if (Math.abs(p[40] - said) > .003) { wet.gain.setTargetAtTime(p[40], t, .1); said = p[40]; } echo.gain.setTargetAtTime(p[41], t, p[41] > .1 ? .02 : .1); out.gain.setTargetAtTime(document.hidden ? 0 : p[42], t, .05); },
    pause(on) { const s = now; if (!s) return; if (on && s.held == null) { s.held = this.clock(); hush(s, .05); } else if (!on && s.held != null) { s.t0 = ctx.currentTime + .05 - s.held - LATE; s.held = null; idle = 0; for (const k of Object.keys(s.asked)) if (!s.got[k]) s.asked[k] = 0; for (const k of Object.keys(s.got)) lay(s, +k, s.got[k]); look(); } },
    stop(sec) { hush(now, sec); now = null; },
    parts() { return { ctx, out, ch, wet }; },      // for the tests, which listen in
    now() { return now ? { id: now.id, at: +this.clock().toFixed(2), said: now.said, on: now.on.length, got: Object.keys(now.got), vol: ch.map(c => +c.vol.gain.value.toFixed(2)), cut: Math.round(ch[4].cut.frequency.value), state: ctx.state } : null; }
  };
  document.addEventListener('visibilitychange', () => { if (ctx && document.hidden) out.gain.setTargetAtTime(0, ctx.currentTime, .05); });
})();
