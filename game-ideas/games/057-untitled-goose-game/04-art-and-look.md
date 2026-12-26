# Untitled Goose Game: Art and look

All colour codes below were measured by us in the kept pictures (single spots, 7 x 7 pixels, 2026-12-25). They show the look on the screen with light and shade, not the makers' own palette. Picture names without a path lie in `images/`.

## 1. The look in five sentences

A model village seen from above at a slant, built from simple 3D shapes painted in one flat colour each. No textures, no outlines, no shine, soft weak shadows. Everything is slightly greyed, so the pure white goose with its orange beak is always the brightest thing on the screen. People have no eyes and no mouths: hands, back and head tell the feeling. It looks like a children's picture book cut out of coloured paper (`028-tidy-garden-overview.jpg`, `004-radio-chase-in-the-garden.jpg`).

**Why it looks so:** the first game of the studio was drawn with flat vector shapes in JavaScript. For their first 3D game they kept that and said openly "we don't want to texture things"; the question was how to be interesting with "flat colours, untextured" (GamesRadar preview). PCGamingWiki confirms: no textures in the game. Tools: Unity, Blender, FMOD, Git, one big spreadsheet (Game Developer, 2020-02-17).

## 2. Shapes and proportions

| Thing | How it is built | See |
|---|---|---|
| Goose | Pear-shaped body with a pointed tail, thin long neck, tiny head, one black dot as eye, beak as a small wedge, flat three-pointed feet. No feathers drawn, only the tips of the spread wings are notched | `016-wings-spread-at-the-phone-box.jpg`, `029-messy-garden-with-goose-statue.jpg` |
| Size of the goose | With raised neck it reaches about to an adult's hip; with the neck down it is lower than a table | `042-burly-man-shoos-the-goose.jpg`, `043-knife-under-the-terrace-table.jpg` |
| People | Tall, small head, long thin legs, mitten hands without fingers (thumb only at times), a nose as the only part of the face, sometimes a moustache or glasses. Edges of the body are soft, no hard polygons visible | `035-broken-vase-argument-over-the-fence.jpg` |
| Boy | Same rules, big head, short trousers, huge shoelaces in red that explain the untying joke | `012-sneaking-past-the-boy-with-the-ball.jpg` |
| Objects | A little too big and a little crooked: jam jar with checked lid, radio with large dial, keys as large as a hand. Low number of edges is left visible, a football is almost a polyhedron | `009-keys-behind-the-monument.jpg`, `012-sneaking-past-the-boy-with-the-ball.jpg` |
| Hedges, bushes, trees | Smooth lumps or cones; only the outline is cut into tiny teeth | `040-pub-yard-overview.jpg`, `056-pit-of-stolen-golden-bells.jpg` |
| Grass | One flat colour with a toothed edge towards paths, plus single tufts at walls and posts | `060-two-geese-at-the-screen-edges.jpg` |
| Houses | Brick is a dark red surface with a few lighter bricks scattered over it, never a full pattern; corners carry a different brick layer | `012-sneaking-past-the-boy-with-the-ball.jpg`, `091-final-high-street-from-above.jpg` |
| Paving | Flat slabs in two or three greys with thin darker joints; each garden has its own pattern (crazy paving, chequerboard, square slabs) | `028`, `029`, `032-slipper-theft-over-the-chequered-patio.jpg` |

**Learn:** texture is replaced by *edges*. Teeth on hedges, tufts at the foot of a wall and single loose bricks are enough for the eye to read leaf, grass and stone.

## 3. Colours

### The ground colours (greyed, middle bright)

| Where | Code |
|---|---|
| Grass | #709E7A, in shade #6C9977 |
| Hedge and bush, light / dark | #42704B / #405E43 |
| Water | #86A1CC; puddle #768EB2 |
| Road | #7F8084; paths and slabs #ABA8A3 |
| Brick dark / light | #703F33 / #874A40 |
| Wood of shed and fences | #A38B71 to #917B64 |
| Soil | #6E6254 |
| Sandstone of monument and castle | #CEC7B4 |

### The accents (strong, small)

| Thing | Code |
|---|---|
| Goose | #F3F3F3, nearly the same everywhere, hardly shaded |
| Beak and feet | #FA8832; second goose is redder (`065-key-art-heap-of-objects.jpg`) |
| Bells | #D5A136 to #DD9C2B |
| Cool box | #F2711E |
| Prize rose | #D61F3B |
| Tulip | #E8533E |
| Phone box | #A63B21 to #AA3C23 |
| TV shop | #486577 |
| Yellow crate | #E0B741 |
| Soap | #F1BECB |

### Rules one can read from it

1. **White belongs to the goose** and to signs of the game (honk lines, bubbles, "?"). Other light things are cream or grey (`043`, `058-groundskeeper-puts-on-the-crown.jpg`).
2. **What can be taken is stronger in colour than what can't.** Cool box, tulip, radio button, walkie-talkies and jam stand out from wood and stone (`004`, `020-walkie-talkie-scare.jpg`). Exceptions such as the red lawn mower fool the player on purpose.
3. **Each person has one pair of colours** and is recognised from behind: groundskeeper green overalls with light blue shirt; shopkeeper purple sleeves under a dark vest; boy blue with red stripe; tidy man wine-red cardigan; artist purple cardigan over a grey-green dress, raspberry cap; burly man blue vest, white sleeves (`042`, `020`, `035`, `012`, `004`, `098-artist-garden-with-washing-line.jpg`).
4. **Each area has a leading colour:** garden brown and green; high street red brick with one blue and one yellow shop; left garden violet-grey with loud pots, right garden dark green with black and white tiles; pub dark brown wood with white rails; woods deep green (`003`, `091`, `028`, `040`, `057`).
5. **Menus leave this world:** pure blue #3C6BD5 with cream paper #FAF7F0 (`074-options-menu.jpg`), the same blue as on the cover (`065`).

## 4. Light, shadow, material

- One soft light from above, always the same hour. Sides turned away are just one step darker. Shadows on the ground are pale, blurred and short (`060`, `004`).
- Dark corners get a wide soft shading where walls meet the ground; it holds the flat colours together (`056`, `057`).
- **No material effects:** metal, glass, leather and cloth differ only by colour and shape. Glass is a light, half-transparent surface (`016`: the boy in the phone box; `012`: the bottle).
- Water is a flat blue surface with a toothed bank and a few lighter spots, no mirror picture (`001-lake-bench-with-picnic-lunch.jpg`, `063-two-geese-on-the-canal-bridge.jpg`).
- Weather: always dry and mild. A leaf now and then floats down in the woods (`057`), nothing else. No rain, night or seasons anywhere in our pictures or sources.

## 5. Camera

- Looks down at a slant with a long lens, so lines that run together hardly do so; the plan of an area stays readable like a map (`040`, `028`).
- The player can't turn it, only zoom in and out. It follows the goose and **leans towards people** near by; with several people it jumps between them, which many disliked (`09-what-players-disliked.md`, point 9). Since version 1.0.5 one can choose "only follow the goose".
- High walls stand almost only at the upper edge of an area; at the lower edge there are fences or nothing, so that nothing hides the goose (`033-washing-line-over-the-fence.jpg` shows the limit: the goose behind a fence is still visible through the gaps).
- On quitting or resetting, the picture closes in a circle round the goose, as at the end of an old cartoon (TV Tropes).

## 6. Animation

| Body | What makes it good |
|---|---|
| Goose walk | Slow, proud waddle; whole body tips from side to side. The makers studied films of the Dutch marching goose troop "Ganzenfanfare" (GamesRadar preview) |
| Neck | Its own life: bends down on a button, stretches to things, turns to people. Head and people look at each other by calculated joints; "that eye contact" was the moment when the game came alive for the team (Vice, 2019-10-16) |
| Run | Neck stretched forward, feet slap; a stolen thing swings in the beak (`038-washing-in-the-garden-pool.jpg`) |
| Fright | Wings up, thing drops, short panic run (as shown in pre-release previews: PC Gamer, GamesRadar) |
| Wings | Hidden and shrunken inside the body, blown up only for flapping (`077-wings-hidden-inside-the-body.jpg`, Kotaku, 2019-11-02): a cheap trick that nobody sees |
| People | Theatre for the last row: arms wide for "what?", hands on hips for "off with you", finger to the head for "where was it?", bending from the hip to pick up (`035`, `042`, `009`) |
| Falls | Sitting down hard with legs in the air, never pain in detail (`020`, `046-task-strip-old-man-fell.jpg`) |

Nothing is stiffly repeated: people have idle habits, and between habit and chase there is always a small reaction, so one can read the change (Game Developer, 2019-10-09).

## 7. Signs and effects

- **Honk:** three short white strokes in front of the beak; through a walkie-talkie they become wavy lines (`020`, `073-task-strip-crossed-out.jpg`).
- **Noise of things:** small white zigzags at the radio (`004`).
- **Thought bubble:** white disc with a slightly uneven edge, one object inside in full colours; a broken vase is shown broken (`009`, `035`).
- **Question mark:** drawn by hand, without a bubble (`035`).
- **Hint of touch:** small rays round a thing that can be grabbed or pulled, for example the sock on the line (`033`).
- **Soap:** trail of simple round bubbles (`034-soap-snatched-with-bubble-trail.jpg`).
- **Stress lines** round both geese when they reach the edge of the shared picture (`060`).
- **Paper strip** with torn edges for a finished job (`073`).
- **Effort:** a row of small white loops beside the beak when the goose pulls hard (`099-castle-breaking-with-two-geese.jpg`).
- **Fright:** a white "!" over a startled person (`064-two-geese-scare-the-boy.jpg`).
- **Tomatoes** burst into a flat red splash that stays on the burly man's clothes; at a glance it reads like blood (players' screenshots, not kept).
- **Destruction in stages:** the model castle first cracks, then shows a brown beam inside, with loose blocks around (`099`).
- **Two players:** a small white triangle over the first goose, a dot over the second (`096-two-geese-markers-and-keys-on-the-high-street.jpg`).

All signs are white and drawn with the same slightly shaky pen, so that they form a second layer above the painted world.

## 8. How the village was found

Jake Strasser, who did the level design for the Melbourne studio, had never been to England (4Gamer report on his GDC 2021 talk "Google Maps, Not Greyboxes"). The search, step by step:

1. A plain map that only listed the needed parts: houses, pub, church, park, garden, shops (`084-early-layout-maps.jpg`).
2. Search for "village green with pond", which led to **Thaxted** in Essex: broad pavement with an open-air stall. First street model after it: too flat, a row of houses (`085-first-street-model.jpg`, `086-second-street-model.jpg`).
3. **Orford** in Suffolk, Pump Street: a crooked corner with small green, garage and brick houses. The street became deep and closed (`090-drawing-enclosure-and-depth.jpg`, `091-final-high-street-from-above.jpg`). Colours changed from Thaxted's pastel to Orford's brick.
4. Things one can't invent were taken from Street View: fruit stand, plant trolley, garage (`087-fruit-stand-game-and-photo.jpg`, `088-plant-trolley-game-and-photo.jpg`, `092-garage-game-and-photo.jpg`). **The garage is only in the game because one stood there**, and it became the place of one of the best jokes.
5. The pub after a real inn with a view of a castle (`093-first-pub-version.jpg`, `094-final-pub-and-real-inn.jpg`).
6. British friends corrected details, for example a wire fence that looked foreign to them (`079-early-garden-with-wire-fence.jpg`).

Three aims for every place: uniqueness, credibility, nuance. Result: "a world with life in it, not an idealised one" (4Gamer, our translation).

**Ways between the areas** borrow the idea of a door that opens from one side only from *Dark Souls* (same talk).

## 9. How single places are dressed

| Place | Story told by things |
|---|---|
| Garden | Straight beds in wooden frames, tools beside their work, boots, flask, cool box: a man who loves order and breaks (`004`) |
| Shop | Every ware has its box with price card; toilet rolls as a pyramid; cable to the till across the pavement (`020`) |
| Artist's garden | Hedgehog weather vane, fish in clothes, windmill, bath tub, old tyres and drums as flower pots: joy in junk (`033`, `035`) |
| Tidy garden | Hedges like boxes, tea at a white table, bat at its place, one rose in its trough with a board: pride (`028`) |
| Pub | White rails, cone trees at equal distance, one grumpy man in the arch: a fortress with flowers (`042`) |
| Model village | Same houses with smaller windows and painted figures on round bases; real flowers beside them look like trees (`053-model-village-overview.jpg`) |
| Goose's home | No straight line at all, big round stones, dark green, violet flowers, mushrooms (`057`) |

## 10. Menus and writing

Lists look like a page of a school exercise book: cream with blue lines and a red margin, joined-up handwriting; the later lists are on squared paper with punched holes, the very last one torn off (`066-to-do-list-garden.jpg`, `071-to-do-list-as-well.jpg`, `072-to-do-list-finally.jpg`). Options are printed on endless computer paper with holes at the edge (`074`). Logo: red triangle warning sign with a black goose, next to road-sign lettering (`028`).

## 11. Performance

| Point | Fact | Source |
|---|---|---|
| Size | 830 MB on Steam, zip 361 MB on itch.io | Steam, itch.io, 2026-12-25 |
| Minimum PC | Core i5-6600 or Ryzen 3 1300, 8 GB memory | PCGamingWiki |
| Picture rate | Not above that of the screen; very wide screens show more of the world | PCGamingWiki |
| Trouble | Old bug: at high picture rates things drifted out of people's hands (fixed in 1.0.2) | goose.game/history |
| Exact rates on consoles | not found (looked in PCGamingWiki, press reviews, patch notes) | |

## 12. What looks dated or weak

- Flat low-poly 3D was "kind of everywhere" for a while, as one of the makers said in 2018 (GamesRadar preview); without the careful colours it would look like many cheap games. One unhappy player says exactly this: without its shading it "would look like one of those generic 1 dollar indie games" (N593). Most unhappy players praise the look all the same.
- Close up (zoomed in) the edges show, for example on jars, flower pots and feet (`033-washing-line-over-the-fence.jpg`; our impression).
- One light and one weather for the whole game. PC Gamer found after about six hours that the village gets repetitive (2019-09-23).
- Different heights (terrace and yard at the pub) are not easy to judge from the fixed slant (our impression from `040-pub-yard-overview.jpg`).
- Purple vase in most pictures, pale blue in one (`035`): the reason was not found.

## 13. What to take as an idea, not as a copy

One hero colour that nothing else may have; faces without mouths; edges instead of textures; signs drawn in one pen; places taken from real streets, not from other games; one funny object per person that explains him. Our own world needs another country, another hero, another cover sign: the white goose, the warning triangle, the handwriting page and this village belong to the makers.
