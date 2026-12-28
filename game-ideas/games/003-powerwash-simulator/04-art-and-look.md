# PowerWash Simulator: art and look

Picture names mean files in `images/`. Colour words are by eye from the pictures, not measured. "Dev Log" = the studio's weekly posts on Steam.

## 1. The look in one paragraph

A friendly toy version of a small North American town: real things in right size, but with simple shapes, thick edges, clean strong colours and little small detail. The surroundings are always clean, bright and quiet. Only one thing in the picture is dirty, and it is very dirty: nearly black, matt, ragged. The jet cuts a sharp window into this darkness and behind it lies a lighter, wet, shining version of the world. So every picture has the same drama: dark against bright, matt against gloss, torn edge against straight object (`001-key-art-washer-van-half-clean-house.jpg`, `023-detached-house-half-washed-driveway.jpg`).

A player put it well: "Clean, good texture quality, great colors, and no overuse of post-processing. It's very easy on the eyes" (P469).

## 2. Shapes and proportions

- **Real proportions, simplified details.** A van looks like a van of the 1970s, but the door gaps are wide, the lamps large, the edges rounded (`003-van-first-job-white-nozzle.jpg`).
- **One strong outline per level.** Design director Dan Chequer asks for a "unique silhouette" and an "iconic, relatable concept" for each job (Pocket Tactics, 2025-11-17). A boot, a pointing hand, a cat truck, a spiral cone, a pyramid can each be drawn with five lines (`030-shoe-house-with-scaffolding.jpg`, `059-ancient-monument-stone-hand.jpg`, `053-monster-truck-clean.jpg`, `041-drill-with-spiral-nose.jpg`).
- **Big plain faces next to small parts.** The Ferris Wheel first had too many thin beams; the team filled its centre with a star to get large washable faces (Dev Log 36, `054-ferris-wheel-sign-lying-down.jpg`).
- **Made for walking.** The mayor's boat is wider than a real one so that you can stand on its sides; the cat figure at the bow has a flat head as a step (Dev Log 30, `050-frolic-boat-on-trailer.jpg`).
- **Repeated modules**: fence panels, steps, tiles, horses. They give rhythm for the eye and series of bells for the ear.

## 3. Colours

| Place | Base when clean | Accent | Sky and light |
|---|---|---|---|
| Home garage | cream walls, grey floor | orange flower pots, blue door, green boxes | soft day through one window (`027-dirt-bike-95-percent.jpg`) |
| Suburb | yellow, red, mint and grey houses, cream pavement | purple and yellow flowers, red mailbox flags | deep blue noon with small clouds (`065-street-of-muckingham.jpg`) |
| Recreation Ground | red, yellow, blue, green rubber floor | purple stegosaurus | bright morning (`026-playground-stegosaurus-slide.jpg`) |
| Fair | red and cream stripes, gold | bulbs, turquoise beams | pink and orange evening, always (`039-carousel-at-sunset-with-button.jpg`, `047-helter-skelter-clean.jpg`) |
| National Park | light wood, fresh green | coloured fence, lanterns | sun between tall trunks (`042-tree-house-mossy.jpg`) |
| Fire station | red brick, white, grey ground | yellow road marks | clear noon (`031-fire-station-dirty.jpg`) |
| Temple | honey wood, turquoise glass, red patterns | gold | cool, cloudy blue-grey (`044-temple-clean.jpg`) |
| Washroom | white and cream tiles, two blues | orange-brown step | dark, warm squares from skylights (`045-washroom-half-clean.jpg`) |
| Subway | cream tiles, blue arches | orange, purple seats | lamps only (`055-subway-platform-zero-percent.jpg`) |
| Desert | orange ground | blue and gold statue, green camper | hot haze (`057-ancient-statue-10-percent.jpg`) |
| Marina | grey-blue hull, red | yellow dock steel | clear, with an ash cloud behind (`060-fishing-boat-in-dry-dock.jpg`) |
| Lost City | sand yellow, white, turquoise | red patterns | teal storm light, black smoke (`062-lost-city-palace-dirty.jpg`, `064-lost-city-murals-clean.jpg`) |

**Rules behind it**
- Two or three main colours for each place plus one accent. The Washroom plan was written down as blue, white, cream with orange accents; its dirt black, dirty yellow and green, so that it differs in hue and in brightness (Dev Log 32).
- The clean colour must be clearly lighter than the dirt. The Forest Cottage was first pale brown and looked the same dirty and clean, so walls and wood were repainted brighter (Dev Log 52). The first castle of the mini golf was too dark (Dev Log 57). The blue of the playground was changed because dirt did not show on it (Dev Log 51).
- Early levels were "much colder in colours"; the rebuilt ones became warmer (Dev Log 50).
- Opposite colours read best (own judgement from the pictures): orange dust on blue stone, green weed on orange paint (`074-submarine-at-the-dock.jpg`), black on pink (`077-dessert-parlour-pink-and-black.jpg`).

## 4. How the dirt is drawn

Dirt is the real main character. It is a second picture on top of each surface, painted by the designers with their own brush tool inside Unity (Dev Log 10).

| Dirt | Colour | Edge and structure | Where |
|---|---|---|---|
| Grime, soot | black to dark olive | cloudy, runs down in stripes from edges, window sills and gutters | walls, roofs (`025-bungalow-with-smoking-volcano.jpg`) |
| Mud | light to red-brown | thick patches with splashes round wheels | vehicles (`037-recreation-vehicle-mud.jpg`) |
| Dust, sand | grey, orange | even, thin, light | statue (`057-ancient-statue-10-percent.jpg`, orange over blue stone), time train (`088-time-train-dirty.jpg`, sand-brown); the grey dust of the Vintage Car is in no kept picture |
| Moss, algae | bright to dark green | soft cushions at the bottom, on north sides and gaps | boot, tree house, `035-grandpa-miller-car-with-moss.jpg` |
| Mould | dark, greenish brown | dots that run together into clouds | washroom (`045-washroom-half-clean.jpg`, wall at the upper left; grime lies beside it, so which spot is which is a guess) |
| Rust | orange-brown | rough, exactly on metal parts, edges, screws | `036-penny-farthing-rusty.jpg` |
| Egg, paint, graffiti | yellow, blue, white, red, green | hard splash shapes, letters, little drawings | `038-mayors-mansion-eggs-and-graffiti.jpg`, `071-paintball-arena-colour-splashes.jpg` |
| Oil | shining, red-brown to black | drops and runs | Stunt Plane, Monster Truck, Steam Locomotive, subway (dirt lists of the wiki); `058-stunt-plane-with-egg-and-paint.jpg`, nose and wheel covers (which dark layer is the oil is a guess) |
| Footprints | lighter than the dirt | cats, boots, big feet | `029-cat-paw-prints-in-the-dirt.jpg` |

**Lessons the team learned**
1. The first dirt was realistic and thin. It looked right and felt weak. The team painted it again, thicker and with more contrast, because realism "doesn't always translate well to great washing satisfaction" (Dev Log 50).
2. The dirt must tell where it comes from: bird droppings under perches, streaks below sills, mud at wheel height. The Frolic Boat "tells" that it was forgotten in a dry dock (Dev Log 30).
3. Put softer dirt over harder dirt, so that one place can surprise twice.
4. Hide something under it: a sign, a painting on the floor (`028-skatepark-20-percent-from-above.jpg`), a face (`075-fire-plane-with-whale-face.jpg`), a joke in the advert posters.
5. Dirty, never disgusting: "properly dirty ... without making it feel too gross" (Dev Log 32). In the Washroom the bowls themselves are fairly clean.
6. Each kind needs its own colour AND its own structure, so that players can choose the nozzle by looking.
7. Leave the very faint rest out: it is invisible work and the root of the biggest complaint (09-1).

## 5. The clean state

- Lighter, more colourful, and above all **more reflecting**. Paint, tiles, glass and metal mirror the sky or window; wood shows warm grain (`049-private-jet-clean.jpg`, `010-aim-mode-on-playground-roundabout.jpg`).
- **Fresh and wet.** Just washed wood is a tone darker, then dries to light within seconds; tiles get a trail of shine (`005-clean-edge-on-fence-panel.jpg`; "wetness effect", Dev Log 2). Small, cheap, very convincing.
- **Machines wake up.** Bulbs glow, neon starts, later vehicles drive or fly away (`040-bulbs-light-up-when-washed.jpg`, `089-time-train-clean-and-flying.jpg`).
- **Rooms get brighter.** In closed places the clean tiles give light back, so the whole room changes (`045-washroom-half-clean.jpg`).

## 6. The jet and its effects

| Element | How it looks | Picture |
|---|---|---|
| Jet | a flat, half see-through fan or a thin white line, bright at the nozzle, fading to the edge; one unbroken stream, not single drops (Dev Log 34) | broad fan `022-challenge-time-limit-back-garden.jpg`, narrow fan `005-clean-edge-on-fence-panel.jpg`, line `004-red-nozzle-line-on-van.jpg` |
| Hit point | a white, foaming spot in the shape of the nozzle: a star for the line, a bar for the fan; it glows a little | star `004-red-nozzle-line-on-van.jpg`, bar `005-clean-edge-on-fence-panel.jpg` |
| Spray | fine mist cloud and a few drops around the hit point, gone in under a second (guess from pictures) | `055-subway-platform-zero-percent.jpg` |
| Dirt leaving | no fade: the edge jumps, ragged like torn paper; with a weak tool the dirt gets thinner in steps | `101-obstacle-course-and-red-war-machine.jpg` (left half), `102-burger-car-and-clean-restaurant.jpg` |
| Triple tip | three thin lines, three white points | `096-gingerbread-cottage-triple-nozzle.jpg`, `097-moon-rocket-triple-nozzle.jpg` |
| Soap | light foam film; in part 1 nearly invisible, in part 2 thick and hanging, which people like far better | nozzle, bottle and the wide dotted ring in `063-palace-dirt-labels-and-soap.jpg`; none of the kept pictures shows the foam itself |
| No | run-off, puddles, wet ground around, splashes on the camera | dry ground right under the jet in `022-challenge-time-limit-back-garden.jpg` |

**The "done" moment** (`006-finished-part-flashes-white.jpg`): the finished part turns pure white for a moment, together with the bell and the money. It works because the whole shape lights up, not a small icon.

**Show dirt** (`008-show-dirt-whole-bungalow.jpg`, `007-show-dirt-last-traces-on-fence.jpg`): one flat, glowing colour over all dirt; seven colours to choose from; duration 0.9 to 5 seconds.

## 7. Light, weather, time

- Each area has one fixed light. Nothing changes during a job: calm, and cheap.
- Outside the sun stands high and shadows are clear and blue. The fair has a constant sunset, the desert heat haze, the Ice Rink and one film car a night (`084-ice-rink-clean.jpg`, `087-time-machine-at-night.jpg`).
- Halls with glass roofs throw hard bright squares on the floor and put the object on a stage (`049-private-jet-clean.jpg`).
- Special mood by light alone: red sky and yellow windows for Halloween (`082-haunted-house-red-sky.jpg`), another planet with a yellow haze (`066-mars-rover-clean.jpg`).
- The volcano in the background is the only weather: smoke first thin and white (`025-bungalow-with-smoking-volcano.jpg`), then a dark plume over the street (`065-street-of-muckingham.jpg`), at the end a black wall with a red glow across the sky (`062-lost-city-palace-dirty.jpg`).
- Too bright spots were a complaint: glare on the boat job hurt eyes (N225); the highlight is hard to see in sunlight (TechRaptor).

## 8. Camera, hands, tools

- First person, eye height of an adult; width of view 60 to 100 degrees since December 2021 (before that fixed and narrow, a cause of sickness).
- The washer sits big at the lower right and fills up to a quarter of the picture; with a lance fitted a gloved hand comes into view and the lance reaches far into the picture (`007-show-dirt-last-traces-on-fence.jpg` shows the bare tool). It moves with the aim, bobs when walking and kicks a little when spraying (Dev Log 2).
- Nozzle rings carry the colour code red, yellow, green, white; these real-world colours are used on object, menu and in talk alike.
- The washers tell their class by design: dark tool with a cyan label (`005-clean-edge-on-fence-panel.jpg`), black and red "street" machine (`017-shop-washer-page-with-strength-bars.jpg`), heavy slate block with big raised letters (`049-private-jet-clean.jpg`). The best one is not bigger again but finer: white, chrome and blue (`055-subway-platform-zero-percent.jpg`), modelled on "sleek modern white coloured appliances" such as phones (Dev Log 35).
- Gloves come into view whenever a lance is fitted (`024-detached-house-35-percent.jpg`), so they are the cheapest decoration that the player sees while working.

## 9. Characters

There are nearly none, and this is a style decision and a saving at the same time.

- **The washer**: a slim adult in a one-piece shiny suit, blue unless another colour is bought, with drop sign, belt, tablet at the hip, rubber boots with rolled trousers, blue water tank on the back, hood and a breathing mask with a large mirror visor (`001-key-art-washer-van-half-clean-house.jpg`, `073-aquarium-three-washers.jpg`). No face, sex, age or skin: everybody can be this person. Friends are told apart by full suit colours (`052-six-washers-in-co-op.jpg`). Winter suits, robes of the forge world, a knight or a robot replace the suit in special jobs (`083-ice-rink-washers-in-winter-suits.jpg`).
- **Clients** are only a coloured circle with initials and a voice in text (`013-job-page-overview-with-message.jpg`).
- **Gnomes**: classic garden gnomes, red hat, white beard, always staring at you (`068-gnome-fountain-dirty.jpg`, stone gnomes under grime and moss). The mascot of the game.
- **Cats**: soft, simple, orange or white, asleep on roofs (`022-challenge-time-limit-back-garden.jpg`, on the shed; `001-key-art-washer-van-half-clean-house.jpg`).

## 10. The world around the job

- Always clean, always complete, never washable: the frame must not make you want to clean it. Low houses with two or three colours, round hedges, fir trees as stacked cones, hills in blue haze (`065-street-of-muckingham.jpg`).
- Detail falls with distance: near things have texture, neighbours only shape and colour.
- Things from earlier jobs stay clean in the background; the fair fills up with the rides you washed. The fire truck stands in front of the station you did before (`032-fire-truck-dirty.jpg`).
- Your own blue van is parked somewhere in many outside jobs: a scale and a home.
- Signs are written jokes: number plate FL-M30W on the cat truck, "Police Rules, Fire Drools" in the dirt, subway posters for old and future jobs (`078-subway-train-inside-with-adverts.jpg`). A whole post tells how the interface artist made the subway map and posters (Dev Log 48).

## 11. How they build a level

1. Pick a thing that everybody knows and that is one step stranger than the last ("ramp up in scale and weirdness").
2. Collect real pictures, then "quick colour paintings to see how far I could push colour combinations" (concept artist, 2024).
3. Lay out surfaces for washing: long smooth runs, then nooks, then a shower of small things, such as the cab of the steam engine.
4. Cut the object into parts. More, smaller parts mean more bells: the three playground towers went from one part each to about 20 each (Dev Log 51); the statue's chest was cut into slabs (Dev Log 58).
5. Give simple names that also help to find the part (left, rear, upper).
6. Paint dirt, set the finishing limit for each part, test with every nozzle and washer (Dev Log 60).
7. Hide a gnome, some paw prints, one written joke.
8. Place the fixed camera for the film at the end.

## 12. Guest worlds

Each pack keeps the guest's own style and only lays the same realistic dirt over it. That contrast is funny in itself. Places and layouts of all 41 jobs: `02-content.md`, section 10.

| Pack | Shapes and colours | Light | Pictures |
|---|---|---|---|
| Tomb Raider | red brick, pale stone battlements, plain light wood; the game's normal style | clear noon | `101-obstacle-course-and-red-war-machine.jpg` (left) |
| Midgar | a dark brown bar with neon signs; a hall in blue-green with one red machine | lamps and neon only | `085-seventh-heaven-bar-dark.jpg`, `101-obstacle-course-and-red-war-machine.jpg` (right) |
| SpongeBob | dark outlines, flat strong colours, hand-painted surfaces, big flower shapes in the "sky" | turquoise water; orange evening at the Patty Wagon | `086-cartoon-street-under-water.jpg`, `102-burger-car-and-clean-restaurant.jpg` |
| Back to the Future | realistic, close to the main game: wet asphalt, silver car, black and red engine | misty night, then clear day | `087-time-machine-at-night.jpg`, `088-time-train-dirty.jpg`, `089-time-train-clean-and-flying.jpg` |
| Warhammer 40,000 | church-like iron hall with pipes; the machine nearly black until it is washed | dim copper glow, candles | `090-giant-walker-dirty.jpg`, `091-giant-walker-clean.jpg` |
| Alice | bent lines, all things too big, pink, orange and violet against each other | green or yellow sky; turquoise with pink clouds over the Queen's garden (store picture) | `092-message-pop-up-in-the-mushroom-wood.jpg`, `093-giant-tea-party.jpg`, `103-rabbit-house-with-clock-wall.jpg` |
| Shrek | soft fairy-tale wood, crooked brown huts, the town of Duloc in white and blue (store picture); glitter in pink and turquoise as the dirt | sun between trees | `094-swamp-with-glitter-dirt.jpg`, `095-swamp-clean.jpg`, `096-gingerbread-cottage-triple-nozzle.jpg` |
| Wallace & Gromit | brick terraces, flower wallpaper, round brass machines; some dirt shows fingerprints as in clay (TV Tropes) | clear day | `097-moon-rocket-triple-nozzle.jpg`, `104-inventor-garden-with-kennel.jpg` |

## 13. Interface look

Dark blue boxes with a dot pattern and rounded corners, brighter blue for buttons, white condensed capitals, orange only for soap, shop and warnings; the lightning in the drop cuts through cards as a diagonal line. Menus live on a real white tablet in the hand (`002-main-menu-four-modes.jpg`, `014-job-details-list-with-values.jpg`).

## 14. Technical quality

| Point | Fact |
|---|---|
| Small needs | from GeForce GTX 760 and 4 GB memory; 6 GB disk (Steam) |
| Frame rate | up to 240 pictures a second (PCGamingWiki) |
| Costly parts | the wetness effect, the picture size, automatic saving; all can be lowered or switched off (FAQ) |
| Steam Deck | runs well; "verified" by the FAQ |
| Switch | runs well, small text at the limit (Siliconera) |
| VR | on Quest 2: nearly no shadows, coarse textures, bushes that flash up in the distance, slow in the largest jobs (UploadVR, 2023-11-06) |
| Known faults | crash when looking into the sun at launch on Xbox (Kotaku), HDR broken since 1.1 (PCGamingWiki), stutter while saving |

## 15. What looks dated today

- Water without any behaviour: no run-off, no puddles, no drying ground.
- A still world: no people, no change of daylight, nothing passes by while you work.
- Simple shadows and plain texture on distant houses; "not a technical showcase" (Gameblog, 6/10).
- One and the same black dirt on many different things: "why is everything black and burnt" (N709), "a dirty object should look visibly dirty" (N161).
- Highlight colour equal to the object colour (white on white, orange on orange).

## 16. For our artists: a short work sheet

1. Test each object in three tones of grey: dirty dark, surroundings middle, clean light. If this does not read, colour will not help.
2. The cut edge is the most looked-at thing in the game. Give it the most work.
3. The whole part must light up when done.
4. Two dirt kinds per object with different colour and structure, never two dark ones.
5. Something must appear that nobody expected.
6. The frame stays clean and calm.
7. Let clean things start to live: light, turn, flow, drive.
