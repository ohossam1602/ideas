# Squirrel with a Gun: art and look

All pictures are in `images/`. Statements without a source are our own reading of the named pictures.

## 1. The look in one paragraph

A nature film that has gone mad. One photo-real squirrel with thousands of single hairs lives in a clean, bright, slightly empty American suburb made of standard building blocks. Everything has true human size, and the camera sits at knee height, so a kerb is a wall and a pistol is a cannon. Nothing is drawn as a cartoon. The comedy comes from the clash between the serious picture and the silly event.

## 2. Shapes and proportions

| Thing | Proportion | Picture |
|---|---|---|
| Squirrel | About one tenth of a human (GamingBolt). Hanging on an agent's leg it reaches from the knee to the middle of the thigh | `042-squirrel-climbs-agent-scale.jpg` |
| Pistol | As long as the squirrel's body with the head; it hugs the grip like a tree | `059-running-with-the-pistol.jpg` |
| Shotgun, launcher, rifle | Two to four times its length; the animal nearly vanishes behind them | `048-agent-chases-shotgun-squirrel.jpg`, `055-sniper-on-the-roof.jpg` |
| Mine | Wider than the squirrel is tall | `031-fenced-block-bomb-suit-and-mine.jpg` |
| Golden Acorn | Larger than its whole body, and it is swallowed in one gulp | `009-swallowing-the-golden-acorn.jpg` |
| Humans | Normal, slightly stiff heroes of a catalogue; mostly seen from below, so they tower over the camera | `044-crawling-up-an-agent.jpg`, `079-agents-with-coloured-suits.jpg` |

Silhouettes work from far away: round tail + straight gun barrel = the hero in every picture.

## 3. Colour

| Place | Main colours | Accent | Picture |
|---|---|---|---|
| Suburb | Clear mid-blue sky, pale grey road, fresh green lawn, white fences, blue-grey and mustard-yellow houses | Magenta-red hedges as district borders, dark green bins and parasols | `042-squirrel-climbs-agent-scale.jpg`, `059-running-with-the-pistol.jpg` |
| Bunker | Deep blue and black steel | Orange lava, orange reload rings, red targets, cold white light tubes | `011-bunker-lava-room.jpg`, `013-bunker-acorn-and-reload-circle.jpg` |
| Laboratory | White, shiny | Pink energy dome, one red door, red lines | `006-secret-device-under-energy-dome.jpg`, `092-golden-norse-squirrel.jpg` |
| Skate park | Grey concrete, one dirty-yellow giant wall | Splashes of orange, violet, white, green paint | `037-skate-park-giant-ramp.jpg` |
| Saloon | Brown wood, faded green and salmon wallpaper | Red of ties and one villain's suit | `068-yee-haw-saloon.jpg` |
| Water park | Turquoise water, plastic violet, red, green slides | Black pipes of the enemy tower | `077-splash-zone-overview.jpg` |
| Waterhole, under water | Deep blue | Pink jellyfish that turn yellow | `104-waterhole-jellyfish.jpg` |
| Doll House | Night blue, moonlight green | Two warm pumpkin lamps | `080-doll-house-gate-at-night.jpg` |
| Father's arena | Violet-blue steel | The tank stands in burning red light, its weak points glow green | `098-father-arena-tank-shield.jpg`, `099-father-in-the-tank-hatch.jpg` |
| Mother's roof | Orange dusk | Violet shadows | `084-mother-helicopter-repairing.jpg` |
| Big Tree | Dark storm blue | Trunk of cracked gold with turquoise veins | `087-big-tree-broken-houses.jpg` |
| Ratatoskr | Black, mirror floor | Poison green fire, rainbow trails | `090-ratatoskr-rune-attack.jpg`, `091-ratatoskr-arena-green-fire.jpg` |

**Rule to learn:** calm base colours, one loud accent, and every chapter owns a new pair. You can tell from a thumbnail where you are.

## 4. Light, time, weather

- The town has one endless late morning: hard sun, crisp blue-tinted shadows, a few soft clouds. The long shadow of the squirrel draws its silhouette on the road.
- Insides are lit by sun patches on the floor (`029-cookout-bathroom.jpg`) or by beams through nailed-up windows (`081-doll-house-giant-eye.jpg`).
- Time of day belongs to places, not to a clock: night at the Doll House, dusk at Mother's fight, storm at the Big Tree.
- Unreal's "Lumen" gives moving light; the makers wanted it for dark, closed rooms and moving objects (Unreal Engine interview). It can be switched off (P874).
- Weak point: in full sun the picture is pale; "the light exposure is quite intense and whitewashes everything" (P185).

## 5. Materials and detail

- **Best:** fur, whiskers, wet nose, blued steel, wooden grips with a real pattern (`003-fur-zones-and-first-clothes.jpg`), the revolver in the saloon.
- **Good:** peeling paint, roof tiles, cracked gold, water.
- **Plain:** lawns, roads and house walls seen from a few centimetres. Grass blades are long and few. Marketplace pieces were built for a camera two metres up; the maker had to sharpen them, and their invisible outlines are off by some centimetres, so that small feet sink into the ground (80.lv).
- **Fur:** strands, not flat cards. The tail is a "bottlebrush" (Unreal Engine interview): hair straight out of the skin with a little noise. Coats are cut into zones (head, chest, hips, legs, ear tufts) that are switched off under clothes, so nothing pokes through. The zones are shown in false colours in `003-fur-zones-and-first-clothes.jpg`.

## 6. Camera

- Close third person behind the animal, 10 to 30 cm above the ground (guess from pictures), free to turn.
- Aiming moves the animal to the side and leaves the target free; the sniper scope is a black mask with a round window (`056-sniper-scope.jpg`).
- Takedowns are little films: tilted horizon, wide lens near the face, slow motion (`045-unarmed-face-scratch-takedown.jpg`, `046-pistol-takedown.jpg`, `070-six-shooter-takedown-cowboy.jpg`).
- Strong depth blur makes the world look like a miniature (`031-fenced-block-bomb-suit-and-mine.jpg`). It can now be switched off, because it made people sick.
- In the menu the camera jumps to a new angle with every entry, an idea from "Twisted Metal Black" (Steam news, 2022-12-28).
- Problems: walls push the camera into the fur, looking steeply up is blocked, it moves in jerks (see 09).

## 7. The squirrel

- Grey squirrel, white belly, dark brown hands with long fingers, black round eyes without white. Realistic, so the face has almost no expression; feeling comes from pose, tail and shriek (`058-red-squirrel-shriek.jpg`).
- **Movement is studied from films of real animals.** It "bounds": both front paws, then both hind paws. Turning bends the whole back. Climbing and swimming follow nature. The makers wanted owners of squirrels to believe it (Unreal Engine interview).
- **With a gun nature ends.** Each weapon has its own way to be carried, run with and to kick back: hugging the pistol, running half hidden under the shotgun, leaning on the rifle.
- **Clothes change behaviour.** With a trench coat it walks upright like a detective of the 1930s (TheXboxHub).
- **Costume rule:** either a human object used wrongly (wedding ring = crown, watch = belt, house = hat) or a job in miniature (bomb disposal, diver, cowboy, ninja). See `027-yellow-dress-and-top-hat.jpg`, `060-acorn-cap-in-the-tree.jpg`, `063-outfit-menu-bomb-suit.jpg`.

## 8. People

- Agents: one male model, black suit, white shirt, tie, pilot sunglasses, brown shoes (a woman in a black suit at the pool, `102-woman-in-black-suit-at-the-pool.jpg`, may be a female agent or a citizen under the Sunglasses filter, guess). Only hair, trim and suit colour change (`079-agents-with-coloured-suits.jpg`). The sameness is a joke and saves work.
- Citizens: few models in plain clothes. Their only acting is posture: clasped hands, raised phone, hands up (`039-citizen-takes-a-photo.jpg`, `040-hold-up-with-tip.jpg`).
- Bodies are loose dolls when hit. No blood, no wounds, no broken limbs. Sparks and acorns fly instead.
- Critics: "dead eyes", like stock models (Worthplaying); like "a cheap copy of Blender" (The Outerhaven).

## 9. How places are built

1. **Kit houses**, one strong idea each: lava room, chilli wallpaper, gym, saloon. The idea is told by one texture and three props.
2. **Edges as roads:** fence tops, wires, gutters, hedges and shelves form a second map for a small climber. Added boards and tiles in the material of the house look half natural (`020-spicy-house-roof-steps.jpg`).
3. **Landmarks over the hedge:** cactus, tower, rock (`036-shotgun-on-the-toy-car.jpg`).
4. **Marks instead of signs:** white arrows on ramps, acorns in rows, purple light on things to climb.
5. **Emptiness:** wide lawns and half-furnished rooms. Good for car and explosions, poor for curiosity.
6. **Late zones leave reality:** floating platforms, roofs in a storm, a mirror lake.

## 10. Effects

| Effect | Look | Picture |
|---|---|---|
| Golden Acorn | White halo, long horizontal blue flare | `013-bunker-acorn-and-reload-circle.jpg` |
| Explosion | Thick yellow-orange fire, round white sparks, grey smoke, acorns in the air | `049-slow-time-grenade-blast.jpg`, `073-gridiron-explosion.jpg` |
| Slow time (guess: read from one uncaptioned picture; no source names a tint) | Violet and orange rim, smoke trail hanging in the air | `049-slow-time-grenade-blast.jpg` |
| Active reload | Whole gun glows red (guess) | `050-fire-beside-the-yellow-house.jpg` |
| For sale | Hexagon cage of light, green-violet hologram, floating price | `086-quadcopter-after-the-story.jpg` |
| Dropped gun | Thin blue beam and white ring | `022-garment-case-spicy-house.jpg` |
| Landing | Star of cracks, ring of dust | `061-superhero-landing.jpg` |
| Shaving | Hair falls in black tufts | `083-quadcopter-shaves-an-agent.jpg` |

## 11. Technical quality

| Platform | What testers and players report |
|---|---|
| PC | Heavy for its look. A 3080 Ti "howls" at high settings (GamingTrend); a player with an RTX 5090 still sees drops (P644); a 1080 Ti gives 30 to 60 frames (P43). Lumen and "Fur Strands" cost most. No DLSS or FSR; resolution is one bar with three steps |
| Steam Deck | About 40 frames at 1280 x 800, two hours of battery, no graphics menu (Worthplaying); double image behind the squirrel (GamingTrend) |
| Xbox Series X | Clear drops at times (TheXboxHub) |
| Switch 2 | Mostly smooth, slower in some rooms (GamerHub) |

Also seen: textures and objects that appear late, bodies that shake or sink into walls, agents who freeze with spread arms (P702).

## 12. What looks dated or cheap today

- Human faces and cloth; no eye contact.
- Menus: plain white text without background, "placeholder" (Worthplaying). See `062-outfit-menu.jpg`.
- The free neighbourhood kit is recognised by many: "Most of the assets look like Store-bought assets, MINUS THE SQUIRREL" (P33).
- Hard, equal sunlight in every street.
- Mixed text styles: bold title letters, plain menu font, fancy price font.

## 13. What an artist should take along

1. Spend the detail budget on the one thing that is always in the middle of the picture.
2. Keep the world serious; let only the event be silly.
3. Give each chapter one colour pair and one landmark.
4. Build an upper road from normal things.
5. Decide early how fur and clothes share the body.
6. Avoid the shop-kit look: change at least roof, fence and plant shapes, and put one personal object into every room.
