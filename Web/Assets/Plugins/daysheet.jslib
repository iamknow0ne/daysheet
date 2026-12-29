mergeInto(LibraryManager.library, {
  // asks the page for a packet; the page answers with Packets.Got("name|address") when it has been fetched and unpacked
  DSGet: function (name) { var n = UTF8ToString(name); if (window.dsGet) window.dsGet(n); },
  DSReady: function () { if (window.dsReady) window.dsReady(); },
  DSSay: function (text) { window.dsSaid = UTF8ToString(text); },
  DSTouch: function () { return (window.matchMedia && matchMedia('(pointer: coarse)').matches) || navigator.maxTouchPoints > 1 && !matchMedia('(pointer: fine)').matches ? 1 : 0; },
  DSKeep: function () { if (typeof FS !== 'undefined' && FS.syncfs) FS.syncfs(false, function () {}); },
  DSLeave: function () { if (window.dsLeave) window.dsLeave(); },
  DSType: function (now, hint) { return window.dsType ? window.dsType(UTF8ToString(now), UTF8ToString(hint)) : 0; }
});
