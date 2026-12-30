# The web version

The owner wants Day Sheet to be playable in a browser, from GitHub Pages of `iamknow0ne/daysheet` (public). It is the same tour with the same people, stories, phone, day sheet and small games; the picture is lighter and the people talk from written lines instead of the big model.

## Shape
- A second Unity project in `Web/` (6000.5.1f1, **URP**), because HDRP does not run in browsers. `Web/Library`, `Web/Temp`, `Web/Logs`, `Web/Build` stay out of git.
- **One set of scripts.** `Assets/DS/Scripts` gets a `package.json` and `Web/Packages/manifest.json` takes it in as a local package (`file:../../Assets/DS/Scripts`). What needs HDRP stands inside `#if DS_HDRP` (set by `versionDefines` in the asmdefs when the HDRP package is there), its URP counterpart beside it. What a browser cannot do (processes, threads, native libraries, sockets) stands inside `#if !UNITY_WEBGL`. The Mac version must compile and behave exactly as before after every change: `ds.py check` of the part you touched, always.
- **Art is ported by a script, not by hand**, so that every new town follows with one command: read the finished prefabs of the main project (Bus, Street, Venue, Sites, Cast, Show), make URP materials, smaller textures (512, 1024 where the nose goes), welded and reduced meshes, merged by material and room. The mask maps (metallic R, occlusion G, smoothness A) fit URP Lit as they are.
- Towns are loaded one by one (asset bundles), the first screen fast.

## Numbers
First playable screen under 40 MB of download; every file under 95 MB; whole site under 700 MB (GitHub Pages allows 1 GB). 60 fps at 1080p on this Mac in Chrome and Safari, 30 on an ordinary laptop: 400 000 triangles and 250 batches in view, baked light plus few real lamps. Memory under 2 GB.

## What must be right
1. The day works from the bunk to the next morning, in English and French, saved in the browser.
2. Light and mood stay: the dark bus, the warm kitchen, the grey street, the show. Flat white light is a failure. Bake it.
3. The phone, day sheet, diary, talk, character form look the same as on the Mac.
4. Keyboard and mouse, pad, and **touch**: the owner is often on a phone. A stick under the left thumb, look with the right, tap on people and things, a phone button.
5. Typed talk uses `Direct` and the written bank; no key, no server, nothing leaves the browser.
6. Sound starts after the first click. The voice model is too big for a page, so everything written by hand is recorded beforehand (Web/Voice, one small file per line, fetched when it is needed).
7. If the browser cannot run it, a plain sentence says so.

## Learn from what is there
The owner's `ZombieBagarre-web` and `ZombieBagarre-web-publish` (in `~/vibecoding`) solved the same step for another game: read how it is set up, built, compressed and published. **Read only**: it is being worked on right now; never touch, slow or stop its editor, files or processes.
