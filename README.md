# Day Sheet

One day on tour, from the bunk to bus call, and then the next. You play a musician; everybody else on the tour has a life of their own.

**In the browser: https://iamknow0ne.github.io/daysheet/** (a computer with a graphics chip, a big phone at most; about 200 MB, so not on a train). It plays the same tour with simpler pictures: written lines instead of a model, and only the first towns have a place of their own; later ones borrow La Maroquinerie.

The full version is for the Mac: Unity 6000.5.1f1 with HDRP. The route is whole: 27 shows in 26 rooms, from Paris round Europe and back to Paris, six days off, then eight days at home, one field in June, and October. The towns, the people and their stories are here, the built app is not (3.5 GB). The rooms are invented, apart from what a venue publishes about itself; so are the bands, the people and the brands.

**Play:** build it (below), then open `Builds/Day Sheet.app`. The people think with a model on this Mac: the Gemma 4 12B from LM Studio's folder, run by the game itself with the program inside Ollama's app (about 9 GB of memory while you play). If that file or Ollama is gone, the game takes a smaller model from Ollama, and without any model they still talk, from written lines.

| | Keyboard and mouse (by position: on AZERTY it is ZQSD) | Pad |
|---|---|---|
| Walk, look | W A S D, mouse | sticks |
| Use, sit, talk to someone | E or click | A |
| Say hello while passing | G | Y |
| Phone | Tab or P | up |
| First person / over the shoulder | V | right stick click |
| Walk faster, duck | Shift, C | left stick click, RB |
| Let time go by | T | LB |
| Back, get up | Q or right click | B |
| Pause, settings, save and leave | Esc | Start |

In a conversation: 1 to 4 for an answer, or type your own words and press Return.
The tour saves itself at every new room.

**Build it again:** first unpack the few files that are too big for GitHub (`find Assets -name "*.asset.gz" -exec gunzip -k {} +`), then `bash Tools/app.sh` (or, without a window, `bash Tools/quiet.sh app`). **The website:** `bash Web/build.sh`, then `bash Tools/pages.sh "what is new"`. **Drive the built app for a test:** `bash Tools/drive.sh up`, then `do 'go stage 21:21' 'shot name'`.
How a venue is made: `docs/SITES.md`. Sources and licences: `docs/CREDITS.md`.
