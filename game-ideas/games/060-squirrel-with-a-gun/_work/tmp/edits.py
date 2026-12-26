import pathlib

BASE = pathlib.Path(r"D:/Omar Games/games/060-squirrel-with-a-gun")
E = []


def e(f, old, new):
    E.append((f, old, new))


f = "00-overview.md"
e(f, "a dance pole and drunken groom at a bachelor party, saloon bottles, and rune magic of the squirrel god Ratatoskr.",
  "a dance pole and a groom passed out at a bachelor party (the bottles are labelled root beer, but players call him drunk), and rune magic of the squirrel god Ratatoskr.")
e(f, "| PlayTracker, December 2026 | about 784,000 players, with its own warning that data disagree | estimate |",
  "| PlayTracker, December 2026 | about 784,000 players, with its own warning that data disagree | estimate |\n| Steam achievement page, 2026-12-25 | 95.4 % of players took the first golden acorn, 39.0 % beat the first boss, 14.3 % the second | counted |")

f = "01-gameplay.md"
e(f, "empties the whole magazine (`010`, `046`) |", "empties the whole magazine (`046`) |")
e(f, "All agents are one man with different hair: a running joke (N490). Kinds seen in play and pictures:",
  "The agents are one man with different hair: a running joke (N490). One exception: a woman agent in the same black suit appears by the pool (`102-woman-agent-at-the-pool.jpg`). Kinds seen in play and pictures:")
e(f, "| 4 | First shots, first takedown (`010-first-pistol-takedown-in-bunker.jpg`) | Shoot, stun, finish |",
  "| 4 | First shots, first takedown; a box on screen shows the two mouse buttons (`093-first-gun-tip-in-bunker.jpg`) | Shoot, stun, finish |")
e(f, "| 12 | Big hall: first gun spawner (SMG), reload rings,", "| 12 | Big hall: first gun spawner (SMG, `094-smg-found-tip.jpg`), reload rings,")
e(f, "20 wedges = 5 wheels.", "20 wedges = 5 wheels. The first wedge explains itself on screen (`095-reload-wedge-tip.jpg`).")
e(f, "Purple light on a surface means \"you can climb here\", also on people's shins", "Purple light on a surface marks a place to climb, also on people's shins")
e(f, "| Bounce | Parasols, inflatable toys and jellies work as trampolines |", "| Bounce | Parasols, inflatable toys and jellyfish work as trampolines |")
e(f, "You drive into his bunker through a tunnel with a race track.",
  "You drive into his bunker through a tunnel with a race track. In the arena he sits on his tank under a red bubble shield (`098-father-arena-tank-shield.jpg`).")
e(f, "throw it into the hatch until he falls.", "throw it into the hatch until he falls (`099-father-in-the-tank-hatch.jpg`).")
e(f, "shoot the last weak points; keep off her blades (guide).",
  "shoot the last weak points; keep off her blades (guide). A burning helicopter against the evening sky: `100-mother-helicopter-burning.jpg`.")
e(f, "According to a player who quotes Steam in February 2026, 58 % of owners had bought the car but only 43 % had beaten Father (N457).",
  "Steam's achievement page (2026-12-25): 95.4 % of players took the first golden acorn, 53.6 % drove a car, 39.0 % beat Father, 25.7 % rode the boat or skis, 14.3 % beat Mother (`03`, section 5).")
e(f, "free camera, tilt, focus, silly filters.", "free camera, tilt, focus, silly filters (controls in `07`, section 4).")

f = "02-content.md"
e(f, "A number before GA means \"you must have that many\", it is not taken away.", "A number before GA is a threshold: you must own that many, and they are not taken away.")
e(f, "cactus and saloon, the tower, the rock of the Doll House.",
  "cactus and saloon, the tower, the rock of the Doll House. In the first street the grey Spicy House and the yellow Cookout house seem to stand face to face (guess from `086-quadcopter-after-the-story.jpg`).")
e(f, "New: everything. Pictures `005` to `016`.", "New: everything. Pictures `005` to `015`, `093` to `095`.")
e(f, "then the tank arena: a blue steel hall with sandbags and red light. New: fighting from the car. Pictures `064` to `067`.",
  "then the tank arena: a round steel hall with sandbags, two watchtowers and red light. New: fighting from the car. Pictures `064`, `066`, `067`, `098`, `099`.")
e(f, " The bottles of the saloon are **not for ours**; a lemonade bar with root beer and pie works the same.",
  " The bottles on the saloon tables carry the same labels as the root beer bottles of the party house (`068`, `074`): a soft drink (our reading).")
e(f, "New: a story told by rooms. Picture `074`.", "New: a story told by rooms. Pictures `074`, `106`, `107`.")
e(f, "**Not for ours:** the dance pole and the drunken groom. Clean idea: a dance mat where the guests lead, and a groom who has fallen asleep in a hammock.",
  "**Not for ours:** the dance pole and the groom who has passed out after his bachelor party (players call him drunk; the bottles beside him say ROOT BEER, `106-wedding-seen-from-the-roof.jpg`). Clean idea: a dance mat where the guests lead, and a groom who has simply overslept in a hammock.")
e(f, "below it a deep basin with jellies and an anchor", "below it a deep basin with jellyfish and an anchor (`104-waterhole-jellyfish.jpg`)")
e(f, "| Jelly Jumping | Waterhole | Jump on every pink jelly until all are yellow |", "| Jelly Jumping | Waterhole | Jump on every pink jellyfish until all are yellow |")
e(f, "pressing all opens the door to the quadcopter.",
  "pressing all opens the door to the quadcopter. A door by the pool carries a row of round lamps (`096`), probably this one with one lamp per button (guess). The zone card asks for 4 golden acorns, 2 wedges, 6 pieces of clothing and 1 filter (`101`).")
e(f, "such as a giant glass eye. New: horror without blood. Pictures `080`, `081`.", "such as a giant glass eye. New: horror without blood. Pictures `080`, `081`, `103`.")
e(f, "| Resident Squirrel | Beat the horde of dolls |", "| Resident Squirrel | Beat the horde of dolls, dozens of upright soft toys (`103-doll-house-toy-horde.jpg`) |")
e(f, "(both by rocket). Pictures `083` to `085`.", "(both by rocket). Pictures `083` to `085`, `100`.")

OLD_TABLE = """| Name | What you must do |
|---|---|
| Top Secret Snack | Eat the first acorn |
| Superhero Landing | Press jump just before the ground |
| Reach For The Sky! / Crime Wave | Hold up 1 / 20 citizens |
| Photogenic / Phone Thief! | Be photographed 15 times / steal a phone |
| John, Loo, and Dunny | Visit three toilets (Fenced Block, Cookout, Yee Haw) |
| I'm an Oil Squirrel | Bomb the outhouse, bathe |
| Joy Ride / Nautical Squirrel / Flying Squirrel | First ride in car / boat / quadcopter |
| Anti-Tank Rodent / Anti-Aircraft Rodent | Beat Father / Mother |
| Rocket Flying Squirrel | Ride an enemy rocket |
| Action Button Hero | All nine takedowns |
| Yippee-Ki-Yay, Mother-Nutter! | Beat 100 agents |
| Close Shave / Shavior | Shave 30 agents / 30 citizens with the quadcopter |
| Street Credits | Hit all 128 names in the credits |
| Platinum Acorn | All others |"""
NEW_TABLE = """The last column is the share of all Steam players who have it, in per cent (Steam achievement page, 2026-12-25).

| Name | What you must do | % of players |
|---|---|---|
| Top Secret Snack | Eat the first acorn | 95.4 |
| Superhero Landing | Press jump just before the ground | 34.8 |
| Reach For The Sky! / Crime Wave | Hold up 1 / 20 citizens | 62.0 / 9.0 |
| Photogenic / Phone Thief! | Be photographed 15 times / steal a phone | 6.7 / 27.7 |
| John, Loo, and Dunny | Visit three toilets (Fenced Block, Cookout, Yee Haw) | 25.3 |
| I'm an Oil Squirrel | Bomb the outhouse, bathe | 15.0 |
| Joy Ride / Nautical Squirrel / Flying Squirrel | First ride in car / boat / quadcopter | 53.6 / 25.7 / 15.1 |
| Anti-Tank Rodent / Anti-Aircraft Rodent | Beat Father / Mother | 39.0 / 14.3 |
| Rocket Flying Squirrel | Ride an enemy rocket | 12.2 |
| Action Button Hero | All nine takedowns | 6.8 |
| Yippee-Ki-Yay, Mother-Nutter! | Beat 100 agents | 31.6 |
| Close Shave / Shavior | Shave 30 agents / 30 citizens with the quadcopter | 6.1 / 5.3 |
| Street Credits | Hit all 128 names in the credits | 7.7 |
| Platinum Acorn | All others | 4.4 |"""
e(f, OLD_TABLE, NEW_TABLE)

f = "03-progression-and-economy.md"
e(f, "In our pictures players carry about 90 to 760 acorns (`018`, `037`).", "In our pictures the counter runs from 0 at the first gun to 760 (`093`, `037`).")
e(f, "One player quotes Steam's numbers from February 2026: 58 % had the car, 43 % had beaten Father (N457). The first boss is the biggest cliff.",
  "Steam's achievement page (2026-12-25) shows the whole road, as shares of all players: 95.4 % took the first golden acorn, 53.6 % drove the car, 39.0 % beat Father, 25.7 % rode the boat or skis, 15.1 % flew the quadcopter, 14.3 % beat Mother. Almost half never reach the car. Of those who drive it, 27 % never beat Father; of those who beat him, 34 % never ride the boat; of those, 41 % never fly; the last boss then loses only 5 %. So the stretches of collecting before a vehicle lose more players than the fights do (own reading).")

f = "04-art-and-look.md"
e(f, "`043-on-the-agents-head.jpg`", "`044-crawling-up-an-agent.jpg`")
e(f, "| Father's arena | Violet-blue steel | The tank stands in burning red light | `065-father-tank-arena.jpg` |",
  "| Father's arena | Violet-blue steel | The tank stands in burning red light, its weak points glow green | `098-father-arena-tank-shield.jpg`, `099-father-in-the-tank-hatch.jpg` |")
e(f, "| Black pipes of the enemy tower | `077-splash-zone-overview.jpg` |",
  "| Black pipes of the enemy tower | `077-splash-zone-overview.jpg` |\n| Waterhole, under water | Deep blue | Pink jellyfish that turn yellow | `104-waterhole-jellyfish.jpg` |") if False else None
e(f, "`077-splash-zone-overview.jpg` |\n", "`077-splash-zone-overview.jpg` |\n| Waterhole, under water | Deep blue | Pink jellyfish that turn yellow | `104-waterhole-jellyfish.jpg` |\n")
e(f, "- Agents: one male model, black suit,", "- Agents: one male model (a woman agent appears too, `102-woman-agent-at-the-pool.jpg`), black suit,")

f = "05-story-and-characters.md"
e(f, "then throws bombs into its hatch from above (`065` to `067`).", "then throws bombs into its hatch from above (`066`, `067`, `099`).")
e(f, "| **Agents** | One and the same man, black suit, sunglasses;", "| **Agents** | Nearly always one and the same man (a woman agent stands at the pool, `102`), black suit, sunglasses;")
e(f, "| **Father** | Commander in a red-lit tank |", "| **Father** | Balding man with sunglasses, dark suit and tie, in a red-lit tank (`099`) |")
e(f, "| Matrimonious Place | She waits at the altar, he is on the roof. Push him down to her |",
  "| Matrimonious Place | She waits alone under a white pergola, he lies on the roof. Push him down to her (`106`, `107`) |")
e(f, "| Doll House | Rise as a horde; the", "| Doll House | Rise as a horde of soft toys (`103`); the")
e(f, "| Wild bachelor party, dance pole, drunken groom | A wedding where the nervous groom has locked himself on the roof with his speech cards; a dance mat with copied steps |\n| Beer bottles in the saloon | Lemonade bar, sliding glasses to catch |",
  "| Wild bachelor party, dance pole, a groom passed out on the roof (bottles labelled root beer, players call him drunk) | A wedding where the nervous groom has locked himself on the roof with his speech cards; a dance mat with copied steps |")

f = "06-sound-and-music.md"
e(f, "| Father, Mother | \"Take Your Shot\": metal with singing and screaming; \"Babymetal meets early 2000s nu-metal\" | TheSixthAxis, P746 |",
  "| Father, Mother | \"Take Your Shot\": metal with singing and screaming, like \"Babymetal meets early 2000s nu-metal\" | TheSixthAxis |")
e(f, "by their titles \"Rodeo Rumble\" and \"Scary Doll Hoard Fight Theme\"", "titled *Rodeo Rumble* and *Scary Doll Hoard Fight Theme*")

f = "07-controls-and-interface.md"
e(f, "| Reload | Q | not seen; Circle on PlayStation |", "| Reload | Q | B (tip on screen, `095`); Circle on PlayStation |")
e(f, "| You never look away from the hero (`013`, `053`) |",
  "| You never look away from the hero (`013`, `053`, `105`) |\n| Right of the middle | A tip box with one sentence and the button icon: first gun, SMG, first Reload Wedge (`093` to `095`) | Short and well timed in the bunker |")
e(f, "(`018`, `019`, `023` to `025`)", "(`018`, `019`, `023`, `024`)")
e(f, "face filters. Works even in paused film scenes (P244).",
  "face filters. Works even in paused film scenes (P244). On a pad the left stick moves, the right stick turns, LT goes down, RT up, RB captures, holding B leaves, a press on the left stick changes the mode, and the D-pad rolls the camera and zooms (`096`). The game keeps a gallery with a counter, arrows, DELETE and BACK (`097`).")
e(f, "and by hint lines in boss fights (\"shoot the treads!\").",
  "and by hint lines in boss fights (\"shoot the treads!\"). The boxes are short: \"You've found a Submachine Gun (SMG)! Shoot fast and fly high!\" (`094`), or \"This wedge adds MAX RELOAD ENERGY\" with the button to hold (`095`).")

f = "08-what-players-liked.md"
e(f, "about 30 others say \"yes, but in a sale\".", "about 30 others say yes, but only in a sale.")

f = "09-what-players-disliked.md"
e(f, "### 4. \"I bought a shooter and got a platformer\"", "### 4. Sold as a shooter, played as a platformer")
e(f, "about 63, +30 \"only in a sale\".", "about 63, +30 who would pay only in a sale.")
e(f, "### 12. \"What am I supposed to do?\"", "### 12. No idea what to do next")
e(f, "about 58, +11. Only 43 % of the owners had beaten him by February 2026, says a player quoting Steam (N457).",
  "about 58, +11. On 2026-12-25 only 39.0 % of all Steam players had beaten him, although 53.6 % had driven the car that leads to him (Steam achievement page).")
e(f, "## Why people stopped, in order\n\n",
  "## Why people stopped, in order\n\nSteam's own numbers first (achievement page, 2026-12-25): 46 % of players never drive the car, and only 14.3 % beat Mother (`03`, section 5). The reasons given in the reviews:\n\n")

f = "10-similar-games.md"
e(f, "- **Worth learning:** \"Who lives here and what do they use this object for?\" is the question that fills a room. SWAG's houses lack it.",
  "- **Worth learning:** every room should answer who lives here and what they use each object for. SWAG's houses do not.")

f = "11-how-ours-could-be-better.md"
e(f, "Store text for ours: \"jump, puzzle and prank game\".", "Store text for ours: a jump, puzzle and prank game.")
e(f, "The door says \"big trouble inside, go in?\"", "The door warns of big trouble inside and asks before you enter.")
e(f, "\"Third barbecue this week flies over the church hall.\"", "*Third barbecue this week flies over the church hall.*")
e(f, "- Party with dance pole, drink and beer bottles, runes and gods:", "- Party with dance pole and a passed-out groom, runes and gods:")
e(f, "Second pad joins at any time. See fresh idea 5.",
  "Second pad joins at any time. See fresh idea 5.\n\n### 23. The next toy before patience runs out (answers 09-2, 09-16)\nOn Steam the stretches of collecting before each vehicle lose more players than the bosses do (`03`, section 5). Put something new to ride or use within 30 minutes of the last one, and show on screen how many pieces are still missing.")

f = "12-sources.md"
e(f, "| https://store.steampowered.com/app/3715570/ | Free Pride add-on |",
  "| https://steamcommunity.com/achievements/2067050 | The 20 achievements and the share of all players who have each |\n| https://store.steampowered.com/app/3715570/ | Free Pride add-on |")
e(f, "Pictures: the address of each one stands in `images/index.md`.",
  "Pictures: the address of each one stands in `images/index.md`; some are players' screenshots from steamcommunity.com, made with the game's screen capture or photo mode.")

f = "images/index.md"
e(f, "a second agent stands on the pavement.", "a second agent crouches on the pavement.")
e(f, "a beer bottle and sleeping guests with Z signs.", "a root beer bottle and sleeping guests with Z signs.")

texts, bad = {}, 0
for f, old, new in E:
    p = BASE / f
    if f not in texts:
        texts[f] = p.read_bytes().decode("utf-8")
    t = texts[f]
    nl = "\r\n" if "\r\n" in t else "\n"
    old, new = old.replace("\n", nl), new.replace("\n", nl)
    n = t.count(old)
    if n != 1:
        bad += 1
        print("NOT DONE", f, "count", n, "|", old[:90])
        continue
    texts[f] = t.replace(old, new)
for f, t in texts.items():
    (BASE / f).write_bytes(t.encode("utf-8"))
print(len(E) - bad, "edits done,", bad, "not done")
