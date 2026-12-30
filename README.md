# Day Sheet

One day on tour, from the bunk to bus call, and then the next. You choose who you are on it; everybody else has a life of their own.

**In the browser: https://iamknow0ne.github.io/daysheet/** (a computer with a graphics chip, a big phone at most; about 200 MB, so not on a train). It plays the same tour with simpler pictures: written and recorded talks instead of a model, and only the first towns have a place of their own; later ones borrow La Maroquinerie.

The full version is for the Mac: Unity 6000.5.1f1 with HDRP. The route is whole: 27 shows in 26 rooms, from Paris round Europe and back to Paris, six days off, then eight days at home, one field in June, and October. The towns, the people and their stories are here, the built app is not (3.5 GB). The rooms are invented, apart from what a venue publishes about itself; so are the bands, the people and the brands.

**Who you can be.** Five in the band: vocals, two guitars, bass, drums. Ten who make it possible, each with their own wake-up time, their own lines on the day sheet, their own work to do by hand, their own trouble, and a crew chat the singers are not in:

| | The work you do with your hands |
|---|---|
| Sound, front of house | the load-in, ring the empty room out, the soundcheck line by line, the mix of the whole show: find what rings, stay under the limit, echo on the last word |
| Sound, monitors | ring the wedges out, then read faces and hands from the side of the stage, give each of them what they ask for in their ears |
| Lights | focus five lamps, then play the looks and the hits by hand, on the turn of the song |
| Backline, roadie | cases down the stairs, the line check ("nothing on five": find what is dead), the changeover with a torch, side of stage with a spare of everything |
| Stage manager | twenty-five minutes, nine jobs, six people; then call the start of the show on the headset |
| Tour manager | the load-in, the guest list (twelve places, everybody knows somebody), the settlement with the promoter, the head count on the bus |
| Promoter | the box office window and the guest list, the settlement from the other side of the table |
| Catering | lunch and dinner for nineteen, and the list of what each of them can't eat |
| Merch | counting the piles in, the table, the queue, the sums, the cash box at the end |
| Driver | sleep by day, once round the bus with a torch (what you miss, you hear forty kilometres later), then the night drive: lane, wind, lorries, coffee, the law on rest |

**Play:** build it (below), then open `Builds/Day Sheet.app`. The people think with a model on this Mac, run by the game itself with the program inside Ollama's app: the biggest `.gguf` in `~/Library/Application Support/iamknow0ne/Day Sheet/minds` (made for Gemma 4 26B A4B, `google/gemma-4-26B-A4B-it-qat-q4_0-gguf`, 14.4 GB; it needs a Mac with 48 GB or more), otherwise the Gemma 4 12B from LM Studio's folder, otherwise a smaller one from Ollama. Without any model they tell the talks that were written for them (`Resources/Mind/talks*.txt`).

They speak with the voices inside the game (Supertonic 3, on the processor), mixed by hand for each of the 29 people of the first day. A second set that acts more, Ming 3.0 (0.5B, `mlx-community/Ming-3.0-tts-0.5B-8bit`, 1.6 GB), is there for whoever prefers it: `"newVoices": true` in `mind.json`; `Tools/Voice/serve.py` runs it and `Tools/Voice/design.py` made its cast. The browser cannot speak by itself, so every written line is recorded: `Tools/quiet.sh record`, then `Tools/Voice/bake.py`, which has a machine listen to each take and does the unclear ones again.

Who somebody is stands in `Resources/Mind/souls.txt`: what they want, what they love, what they think of the others, what happened to them once, how they sound.

| | Keyboard and mouse (by position: on AZERTY it is ZQSD) | Pad |
|---|---|---|
| Walk, look | W A S D, mouse | sticks |
| Use, sit, talk to someone | E or click | A |
| Start your own work, where it is done | F | X |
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
