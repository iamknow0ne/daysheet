mergeInto(LibraryManager.library, {
  // asks the page for a packet; the page answers with Packets.Got("name|address") when it has been fetched and unpacked
  DSGet: function (name) { var n = UTF8ToString(name); if (window.dsGet) window.dsGet(n); },
  DSReady: function () { if (window.dsReady) window.dsReady(); },
  DSList: function () { var s = window.dsList ? window.dsList() : '', n = lengthBytesUTF8(s) + 1, p = _malloc(n); stringToUTF8(s, p, n); return p; },
  // from the page's shelf into the files the game can open. They stay in the browser's memory, not in the game's
  DSLay: function (name) { var n = UTF8ToString(name), say = function (t) { window.game.SendMessage('Packets', 'Laid', t); }; window.dsBlob(n).then(function (b) { return b.arrayBuffer(); }).then(function (a) { if (!FS.analyzePath('/packets').exists) FS.mkdir('/packets'); FS.writeFile('/packets/' + n, new Uint8Array(a), { canOwn: true }); say(n); }).catch(function (e) { console.error('packet', n, e); say(''); }); },
  DSForget: function (name) { if (window.dsForget) window.dsForget(UTF8ToString(name)); },
  DSSay: function (text) { window.dsSaid = UTF8ToString(text); },
  DSTouch: function () { return (window.matchMedia && matchMedia('(pointer: coarse)').matches) || navigator.maxTouchPoints > 1 && !matchMedia('(pointer: fine)').matches ? 1 : 0; },
  DSKeep: function () { if (typeof FS !== 'undefined' && FS.syncfs) FS.syncfs(false, function () {}); },
  DSLeave: function () { if (window.dsLeave) window.dsLeave(); },
  DSType: function (now, hint) { return window.dsType ? window.dsType(UTF8ToString(now), UTF8ToString(hint)) : 0; },
  // the band, played by the page (Tools/page/band.js) on the game's own sound clock
  DSBandPlay__deps: ['$WEBAudio'],
  DSBandPlay: function (song, at, wait) { try { return window.dsBand ? window.dsBand.play(WEBAudio.audioContext, UTF8ToString(song), at, wait) : 0; } catch (e) { console.error('band', e); return 0; } },
  DSBandClock: function () { return window.dsBand ? window.dsBand.clock() : 0; },
  DSBandState: function () { return window.dsBand ? window.dsBand.state() : -1; },
  DSBandSet: function (p) { if (window.dsBand) window.dsBand.set(HEAPF32.subarray(p >> 2, (p >> 2) + 44)); },
  DSBandPause: function (on) { if (window.dsBand) window.dsBand.pause(!!on); },
  DSBandStop: function (s) { if (window.dsBand) window.dsBand.stop(s); }
});
