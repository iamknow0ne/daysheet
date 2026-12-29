# Web version: where it stands

Kept by the builder "Web". Brief: `docs/WEB.md`. Last change: 29 Dec 2026, 02:10.

## How to try it
`bash Web/serve.sh`, then http://127.0.0.1:8930 (one is running). The site itself is the folder `Web/Site`; nothing else is needed on GitHub Pages.
Without a person: `bash Web/Tools/days.sh desk 3` signs the form and lives three days in a row in a headless Chrome, says what the memory does (`Web/Logs/try.txt`) and leaves pictures in `Web/Captures`. Single steps: see the head of `Web/Tools/try.py`.

## The three points that stood before publishing
1. **Out of memory: gone.** Three days in a row, Paris, Lille, Ghent, with the road between them, "Close it, and sleep" each time.

   | the game's own memory (limit 2048 MB) | before | now |
   |---|---|---|
   | title | 256 | 256 |
   | world built | 627 | 531 |
   | awake, everybody sewn | 1726 | 921 |
   | show, first day | 1726 | 1018 |
   | second morning | 2019, then dead | 1018 |
   | third evening | - | 1018 (the peak) |

   On the graphics chip: peak 1292 MB before, 872 to 1016 now.
   Where it went, and what was done: a person took 35 MB, now about 9 (corners packed, nothing kept that scripts could read, the same scratch arrays for everybody, a kit of 51 MB instead of 116); packets stayed in memory after unpacking (337 MB), now their wrapping is thrown away; the old town is thrown out before the next is unpacked; the bodies of yesterday's house crew were never taken away when the place stayed the same (fixed in `Lives.Bury`, also for the Mac).
2. **Light on people: the same measure as the rooms.** They were lit by the sun indoors (a whole number got lost on the way to the browser's shader language). Seen: restaurant, hall at soundcheck and at doors, corridor, dressing room, both decks of the bus, street, Lille's canteen and hall. The eye now measures the finished picture like the Mac's does, faces and posters included, instead of guessing.
3. **"Somebody came to get you":** the copy had all 42 spots, 8 zones and 151 colliders of the bus, but the thinning had torn holes into walls and ceilings, so one saw the bunks through them. Now surfaces may move by a millimetre and not more. Seen at 01:52: on your feet in the front lounge, whole room, nobody inside you.
