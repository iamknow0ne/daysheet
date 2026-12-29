# Sites: the other places of the tour

La Maroquinerie stays as it is (`Resources/Set/Street` + `Venue`). Every other day of the tour gets a **site**: one prefab `Assets/DS/Resources/Sites/<id>.prefab`, loaded at five in the morning while the player sleeps. Read `docs/BRIEF.md` first: its rules hold here too (visible Blender window, one shared Unity window with a fair queue, no full-screen captures, CC0 only, never touch the owner's other projects, judge by looking).

## The frame, the same for every site
Metres. X along the road, Z away from it, Y up. **The bus never moves**: x -23..-9, z -4.75..-2.05, its front to -X, doors on its +Z side (the front one at x about -21, the middle one at about -15). The bus prefab is added by the game, never by a site.
- Road: z -7.5..-2, y = -0.12. Pavement in front of the plot: z -2..0, y = 0. Pavement and houses across the road: z < -7.5.
- The plot: x -30..36, z 0..62. In it, by the spec: `building` (one or two rectangles) and `yard` (a rectangle that touches z = 0: this is where trucks and cases go in).
- **The stage always looks to -Z**, with the audience between it and the road. No mirrored or turned halls; variety comes from size, height, shape, material, light and where the other rooms are.
- Floors at y = 0 unless the spec says `floor` (a cellar: -3.2; a raised ballroom: +0.8 with a ramp).

## Who builds what
| Builder | Gives | In folders |
|---|---|---|
| **Rooms** | the building: outer walls on every side you can see, roof, sign, doors, hall, stage, trusses, bars, foyer, toilets, stairs, all backstage rooms, catering, their lamps, props, spots and zones | `Tools/Sites/rooms*`, `Editor/Sites/Rooms*`, `Art/Sites/Rooms` |
| **Grounds** | everything outside the walls: road, pavements, neighbours, yard, fences, trees, tram wires, water, skyline, bicycles, bins, the café or bakery, the queue line, and the **hotels** for days off (whole) | `Tools/Sites/grounds*`, `Editor/Sites/Grounds*`, `Art/Sites/Grounds` |
| **Lead** | `Core/Site.cs`, loading and changing sites, nav mesh, show, crowd, light layers, the bus, the app | `Scripts/Play`, `Editor/Play` |

Each builder saves its half as a prefab: `Assets/DS/Art/Sites/Rooms/<id>.prefab` and `Assets/DS/Art/Sites/Grounds/<id>.prefab`. The lead's `DS.Ed.Sites.Join("<id>")` puts both under one root with the `Site` component, bakes the nav mesh and saves `Resources/Sites/<id>.prefab` and `<id>_nav.asset`. Rooms fills the numbers of `Site` that belong to the building by leaving a component `Site` on the root of its own prefab (front, width, depth, head, crowd, crowdDoor, indoor, sights, echo); Grounds leaves `queue` as empties named `queue_0`, `queue_1`... under a node `Queue`.

## The spec
`Tools/Sites/specs/<id>.json`, one per site, written by the lead, both builders read it; you may add keys of your own, never change `building`, `yard` or `doors` without telling the lead. `building`: rectangles [x0, x1, z0, z1] with `h` (height of the walls). `doors`: `public` (where the audience goes in, on z = 0 or on the yard), `load` (cases, on the yard, near the stage), `backstage` (people): each [x, z, side] with side = the outward direction, `-z`, `+x` or `-x`. `true` holds what research has verified, with the source: respect it. `look` is what it should feel like.

## Places
Every place id below must have spots (component `Spot`) and one zone (component `Zone`), or the people of the simulation have nowhere to go. Numbers are the least; copy poses and `only` words from `Resources/Set/Venue.prefab`.
- Rooms: `stage` (5 play spots `play soundcheck` + one of `vocals lead rhythm bass drums` at front + (0,0,1), (2.55,0,1.45), (-2.6,0,1.45), (-3.2,0,3.2), (0,0,4); 6 work spots `build check_rig`), `wings` 5, `mons` 2 (one work `monitors`), `pit` 20, `tiers` 15 (the back or the sides of the audience), `foh` 3 (work `mix`, `lights`), `hallbar` 6 (2 work behind it `bar`), `bar` 4 and `resto` 14 (catering: seats and a buffet; may be one room), `kitchen` 2, `merch` 4 (1 work `sell`), `corridor` 6, `dressing` 9 (sofas), `dressing2` 6, `office` 3, `shower` 1 for each shower, `wc_back` 2, `wc_public` 5, `stairs` 5 (or the ramp or the passage between yard and stage), `box` 2 (ticket desk), `door` 4 (security at the public door).
- Grounds: `street` 8, `court` 14 (the yard: smokers, load-in work), `queue` 34, `corner` 6, `bakery` 3. Hotels: `hotel_lobby`, `hotel_room`, `bistro`, `street`, `sight` (ask `Route.OffPlaces` in `Scripts/Sim/Route.cs` for the exact ids and tags).

## Numbers that matter
- Player and crew: doors at least .86 clear, corridors 1.2, ceilings 2.3, steps up to .33, ramps up to 30 degrees. Colliders on everything you cannot walk through; none on small loose things. Nav: radius .22.
- The stage must hold our backline: at least 8.2 wide and 5.6 deep, even when the real one is smaller. Two trusses along X with nodes named `Rig` in the middle of each, `head` metres above the stage: the front one .5 behind the edge, the back one 4.6 behind it. PA is part of the building.
- Light: circuits as in `House.Level`, `VenueLights` on the root of the Rooms prefab with lamps, glows, airs, sights. Render layers as in `VenueBuild` (`Daylight.HallWalls` inside, `Daylight.Outside` under the sky). Never a dark room by accident: look at each room in `work`, `doors` and `show`, by day and by night.
- Budget for one whole site at 2560 x 1440: 6 ms on the graphics chip, under 60 MB of new files on disk. **Reuse** meshes, materials and textures of La Maroquinerie, the bus and Rue Boyer wherever it makes sense; new textures only where a place needs its own face (three or four a site). The disk is nearly full: at most 1.5 GB for each builder in all.
- One material for one thing: share across sites. Static, combined meshes for walls and houses; GPU instancing for repeated things.

## What makes a place
Nobody should ever think "the same club with other walls". For each site decide first, in one sentence, what a musician would remember a year later (the swan, the smell of the slaughterhouse, the chandelier over the mosh pit), build that best, and give it: its own way in, its own ceiling, its own backstage, its own stupid detail (a broken lock with a note on it, a shower you reach through the kitchen). Signs in the language of the country. Venue names as on the owner's list, in lettering of our own, never the real logo. Everything not under `true` is our invention: do not claim otherwise anywhere.

## Order of the second leg
The game starts in Paris on day 3, so Hamburg and Cologne are never visited and need nothing. After Solothurn, in this order: dresden, prague, vienna, budapest, lindau, milan, marseille, toulouse, bordeaux, southampton, birmingham, manchester, esch, karlsruhe, stuttgart, nancy, then `field` (the festival). Hotels and day rooms (Grounds, whole): prague_hotel, munich_hotel, marseille_hotel, ghent_hotel, caen_hotel. Until a town has a building of its own it borrows one that comes close (`Scripts/Play/Sites.cs`), so each finished town counts by itself: finish one, join it, look at it, commit, next. If the disk goes below 15 GB free, stop and say so.
