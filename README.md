# Day Sheet

One day on tour, from the bunk to bus call, and then the next. You play a musician; everybody else on the tour has a life of their own.

The Mac version is made in Unity 6000.5.1f1 with HDRP; the towns, the people and their stories are here, the built app is not (4 GB). First venue: La Maroquinerie, Paris; more towns of the route are being added.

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

**Build it again:** first unpack the few files that are too big for GitHub (`find Assets -name "*.asset.gz" -exec gunzip -k {} +`), then `bash Tools/app.sh`. **Drive the built app for a test:** `bash Tools/drive.sh up`, then `do 'go stage 21:21' 'shot name'`.
How a venue is made: `docs/SITES.md`. Sources and licences: `docs/CREDITS.md`.
