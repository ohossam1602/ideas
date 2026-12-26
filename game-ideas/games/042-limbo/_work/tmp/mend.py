# One-off repair of the Limbo manual (checks/042-1.md). Every old text must stand exactly once.
import re, sys
from pathlib import Path

FD = Path(r"D:\Omar Games\games\042-limbo")

E = {}

E["00-overview.md"] = [
    ("and nothing else; no text, no map and no number ever appears.",
     "and nothing else; no map and no number appears, and no written word apart from a HOTEL sign on a roof."),
    ("menus only, for the game has no words |", "menus only, for in the game itself there is no word but a HOTEL sign |"),
    ("| Nintendo Switch | 28 Jun 2018 | 10 USD |",
     "| Nintendo Switch | 28 Jun 2018 | 10 USD (search result only); list price today 12.49 USD (Deku Deals, 2026-12-25) |"),
]

E["01-gameplay.md"] = [
    ("With a stick he can walk slowly (needed for the mosquito, chapter 26) |",
     "With a stick he can walk slowly (needed for the mosquito, chapter 26); how this is done with keys or on a touch screen: not found (guides for chapters 23 and 26, controls page, PCGamingWiki, reviews) |"),
    ("Thin boys, a little taller than the hero, with no light in their eyes",
     "Thin boys, up to a third taller than the hero (measured on pictures), with no light in their eyes"),
    ("| 4 to 5 | A rowing boat takes him over a lake by itself |",
     "| 4 to 5 | A small boat with a bare mast takes him over a lake by itself |"),
]

E["02-content.md"] = [
    ("Put a crate under the gap, fill the room, ride up; catch a rising balloon under a hatch and lift a wooden floor with it; two levers move water and a block",
     "Put a crate under the gap, fill the room, ride up (a second crate takes him one level higher); when a balloon pops out of the water, shut the platform under it, roll the balloon beneath the wooden part of the floor above and stand on that part: it carries him up; two levers move water and a block"),
    ("| 29 | Turning room, then a green hill |", "| 29 | Turning room, then a white hill |"),
    ("back over the cog to a lamp, and when you return the hill is gone",
     "back over the cog to a beam of light, and when you return the hill is gone"),
    ("jump on the crate with the raven, hop until its rope tears",
     "jump on the crate with the raven (a boy lies in the other hanging crate), hop until its rope tears"),
    ("Way in: load chapter 26, go down the ladder into the dark cave of egg 5 and on to a hill with ten candles (`093-ten-candles.jpg`).",
     "Way in: load chapter 26, walk left from its start, go down the ladder, then keep to the right through the dark cave of egg 5 to a hill with ten candles (`093-ten-candles.jpg`) (P867, translated; Gamer Guides)."),
    ("8. An egg on a quiet hill.",
     "8. A quiet place with one more egg, not one of the ten and with no achievement of its own; soon after he steps on it the guns of step 9 start (Gamer Guides)."),
    ("| 11 | 24 | falls from a tree after the end, only after a run in one sitting without a single death |",
     "| 11 | 24 | falls from a tree after the end, only after a run in one sitting without a single death |\n\nThe egg for a run without death is not only on the Xbox 360: a player writes that it also works on iOS and PC and is needed for 111%, with no achievement (old forum post, Google Groups; weak source)."),
]

E["03-progression-and-economy.md"] = [
    ("the first 19 chapters bring mostly living or natural things, the last 17 mostly machines.",
     "the first 19 chapters bring mostly living or natural things, chapters 20 to 22 are the town between, and the last 17 (from chapter 23) bring mostly machines."),
    ("| Switch, June 2018 | 10 USD | Gamespace (seen in search results only) |",
     "| Switch, June 2018 | 10 USD | Gamespace (seen in search results only) |\n| Switch, Dec 2026 | 12.49 USD list price; 1.99 USD in a sale to 11 January | Deku Deals |"),
    ("At 15 USD in 2010 the press called it \"a little steep\" for three to five hours (Slant).",
     "Slant (2010) granted that 15 USD for three to five hours \"might seem\u2014might be!\u2014a little steep\", but judged the game so good that it is \"MS points well spent\"."),
    ("Here two of three owners never see the ending, which is the best remembered scene besides the spider.",
     "Here about seven of ten counted players have not finished it (29.6% have the achievement)."),
]

E["04-art-and-look.md"] = [
    ("| Other children | A third taller (guess),", "| Other children | Up to a third taller (measured on the two pictures),"),
    ("a lit letter (`079-cart-cut-by-the-saw.jpg`, `095-secret-level-burning-tyre.jpg`).",
     "a lit letter (`094-secret-level-saw-in-the-dark.jpg`, `095-secret-level-burning-tyre.jpg`, `059-hotel-sign.jpg`)."),
    ("Steam's own pop-ups are the only colour a PC player ever sees (TV Tropes).",
     "Colour shows only in the friend and achievement pop-ups of the console versions; on Steam even the achievement pop-up is black and white, unless a custom Steam skin has colour (TV Tropes)."),
    ("| `031-log-see-saw-chase.jpg`, `030-village-of-the-boys.jpg` |",
     "| `031-log-see-saw-chase.jpg`, `030-village-of-the-boys.jpg`; floating: `032-spider-reaches-over-water.jpg` |"),
    ("wet roofs with sliding tiles (`056-rooftops.jpg`)", "roofs that glint as if wet, with loose boards (`056-rooftops.jpg`)"),
    ("| grid windows, girders, cogs, belts, claws, lamps |", "| square windows, girders, cogs, belts, claws, lamps |"),
    ("DualShockers writes that puzzles \"blend into the environment due to the game's art style\". On small screens and in daylight it gets worse (`097-secret-level-lift.jpg`).",
     "DualShockers writes that \"there are a few instances where puzzles will blend into the environment due to the game's art style\". On a small screen or in daylight it would probably get worse (guess; no review or page read says so)."),
    ("60 pictures a second at most (PCGamingWiki); steady on a Steam Deck (P858).",
     "60 pictures a second by default (PCGamingWiki), but players run it faster too: on a Steam Deck \"it runs at a locked 90FPS\" (P858)."),
    ("**Hanged and drowned children as scenery** (`014-hanged-boy-at-the-cliff.jpg`, `040-bodies-as-stepping-stones.jpg`). Clean way:",
     "**Hanged, caged and drowned children as scenery** (`014-hanged-boy-at-the-cliff.jpg`, `039-hanging-crates-and-raven.jpg`, `040-bodies-as-stepping-stones.jpg`). The makers' own way out is an optional gore filter on the Xbox 360, which also removes or replaces the hanged and dead children (Wikipedia). Clean way for us:"),
]

E["05-story-and-characters.md"] = [
    ("first and only true enemy, chapters 5 to 11", "the great enemy, chapters 5 to 11"),
]

E["07-controls-and-interface.md"] = [
    ("| iPhone, iPad, Android | slide a thumb anywhere (left side works best) | flick up | press and hold with the other thumb; flick down lets go |",
     "| iPhone, iPad, Android | slide a thumb left or right, anywhere on the screen (Game Informer describes an unseen pad on the left) | flick up | press and hold (Game Informer: on the right side; GSMArena: anywhere); flick down: he drops down and grabs the ledge (GSMArena) |"),
    ("- When gravity turns, \"jump\" turns too:",
     "- Walking slowly (needed at the mosquito, chapter 26) is easy with a stick; how it is done with keys or on a touch screen: not found (Gamer Guides chapters 23 and 26, the controls page, PCGamingWiki, the reviews).\n- When gravity turns, \"jump\" turns too:"),
    ("| Pictures per second | fixed to 60 | PCGamingWiki |",
     "| Pictures per second | 60 by default, vertical sync always on; an extra program lifts the cap (PCGamingWiki). Players report higher rates without one: a locked 90 on a Steam Deck (P858), the highest rate of the screen in full screen (P867, translated) | PCGamingWiki; P858, P867 |"),
    ("| Softer deaths | TV Tropes reports an option that cuts to black just before the hit, the sound stays (not on the PC page in `003`); on Switch death animations can be turned off (Vooks 2018) | |",
     "| Softer deaths | optional gore filter on the Xbox 360: the screen goes black instead of showing the death (the sound stays), and hanged and dead children are removed or replaced. TV Tropes describes the cut to black without naming a platform; on Switch death animations can be turned off; nothing of the kind on the PC page (`003-settings-page.jpg`) | Wikipedia; TV Tropes; Vooks 2018 |"),
    ("\"nearly flawless\" for one game maker in the App Store", "\"nearly flawless for what the game is\", says one game maker in the App Store"),
    ("one white screen at the start (N754); very dark (`097-secret-level-lift.jpg`) |", "one white screen at the start (N754) |"),
]

E["09-what-players-disliked.md"] = [
    ("**Press:** \"startlingly abrupt conclusion\" (Game Informer);",
     "**Press:** Game Informer notes, without complaint, the \"startlingly abrupt conclusion\";"),
    ("**Players:** many write only \"wait for a sale\" (own summary).",
     "**Why:** the price is weighed against one run of a few hours with nothing to bring a player back: \"If this game was a couple of bucks, I'd feel a lot better about it.\" (N666)\n**Players:** many write only to wait for a sale (own summary)."),
    ("**Press:** 15 USD \"a little steep\" (Slant); \"No reason to play more than once\" (Nintendo World Report); 14.99 USD on Vita too much for an old game (GamingBolt).",
     "**Press:** Slant grants that 15 USD \"might seem\u2014might be!\u2014a little steep\", but calls the money well spent; \"No reason to play more than once\" (Nintendo World Report); 14.99 USD on Vita too much for an old game, though the game is still recommended (GamingBolt)."),
    ("- *What helped players:* vertical sync on and 60 frames as limit in the graphics driver (P528, P683); Windows 7 mode for the program (P400); pressing Esc again and again (N764, P867).",
     "- *What helped some players:* vertical sync on and 60 frames as limit in the graphics driver (P528, P683); Windows 7 mode for the program (P400); pressing Esc again and again (N764, P867).\n- *It does not help everybody:* one player set 60 himself and it still froze (P864, translated); others tried such fixes in vain (N725; N764, translated)."),
    ("**Press:** puzzles \"will blend into the environment due to the game's art style\" (DualShockers).",
     "**Why:** usable and unusable things look alike, so a right idea fails for want of seeing the thing: one player took a rope of the background for a usable one (N578, translated).\n**Press:** \"there are a few instances where puzzles will blend into the environment due to the game's art style\" (DualShockers)."),
    ("**How often:** 29 of the 1,041 texts use such words, and 31 of the 997 positive ones.",
     "**How often:** 29 of the 1,041 texts use such words, and 31 of the 997 positive ones (keyword hits, not all read; not every hit is a complaint).\n**Why:** players cannot fit the game to their hands, screen or ears: \"You can't rebind any keys\" (N465); neither resolution nor volume can be set in the menu (N712, translated)."),
    ("**How often:** 2.5%, all from people who wanted everything.",
     "**How often:** 2.5%, all from people who wanted everything.\n**Why:** the extras ask for more exactness than the game and give little back: no hidden scene after the secret level (N526, translated), and the five-deaths achievement \"artificially extended the game more than it needed to\" (N686)."),
    ("**Players:** loud machines that never stop add to the anger in hard places (N490).",
     "**Why:** over hours nothing carries the mood or softens a hard place: \"the lack of music after hours of gaming is really missed\" (P335, a positive review).\n**Players:** loud machines that never stop add to the anger in hard places (N490)."),
    ("**Players:** \"one-second experiments alternating with five-second load times\" (N270).",
     "**Why:** each new try costs the slow part once more, so trying an idea becomes dear: after a death you \"have to wait through the slow moment again\" (N771; also N545).\n**Players:** \"one-second experiments alternating with five-second load times\" (N270)."),
    ("**Players:** the children's deaths have no reason in the story (N360, translated); one felt sick and quit (N357, translated).",
     "**Why:** the victim is a child, and the pictures of it are felt in the body; N546 writes of feeling ill in body and mind (translated).\n**Players:** the children's deaths have no reason in the story (N360, translated); one felt sick and quit (N357, translated)."),
    ("**How often:** a main point for six people; named in about 20 negative and 35 positive reviews (word search).",
     "**How often:** a main point for six people; named in about 20 negative and 35 positive reviews (word search, not all read).\n**Why:** the player's own hand is taken away: \"I always dreaded the moment when I would contract a brainworm and lose control of my character\" (N409); another sees only a way to make the game longer (N405)."),
]

E["10-similar-games.md"] = [
    ("| Another World | 1991 | Eric Chahi | | the ancestor |", "| Another World | 1991 | Eric Chahi | 53 to 80 (later editions) | the ancestor |"),
    ("| Oddworld: Abe's Oddysee | 1997 | Oddworld Inhabitants | |", "| Oddworld: Abe's Oddysee | 1997 | Oddworld Inhabitants | 85 |"),
    ("| Toby: The Secret Mine | 2015 | Lukas Navratil | |", "| Toby: The Secret Mine | 2015 | Lukas Navratil | not found (one review: 7 of 10) |"),
    ("| Reanimal | 2026 | Tarsier | |", "| Reanimal | 2026 | Tarsier | 80 to 83 |"),
    ("\"mechanically clumsy, but artistically sound\" (GamesRadar)", "\"At times mechanically clumsy, but artistically sound\" (GamesRadar)"),
    ("**Better:** a boy with a plan (find his dog), many kinds of shadow monsters, half an hour of film scenes.\n**Worse:** hard, stiff, half an hour of film scenes; six years of work.",
     "**Better:** a boy with a plan (find his dog), many kinds of shadow monsters, half an hour of film scenes that tell the story.\n**Worse:** hard and stiff; six years in the making, and for Next Generation the play \"isn't anything revolutionary, or even that interesting\" (quoted by Wikipedia)."),
]

E["11-how-ours-could-be-better.md"] = [
    ("So the game can be sold for 12 and up, and nobody has to stop because he feels ill.",
     "So the game can be sold for 12 and up, and nobody has to stop because he feels ill. Limbo itself has only a half answer: an optional gore filter on the Xbox 360 blacks out the deaths and removes or replaces the hanged and dead children (Wikipedia). If anything hard stays in ours, such a switch belongs on every platform and is offered at the first start."),
]

E["12-sources.md"] = [
    ("| https://store.steampowered.com/app/48000/ | price, platforms, languages, system needs, access features, tagline (`_work/steam/store.md`) |",
     "| https://store.steampowered.com/app/48000/ | price, platforms, languages, system needs, access features, tagline (`_work/steam/store.md`) |\n| https://www.dekudeals.com/items/limbo | Switch: list price and sale price |\n| Gamespace, seen only in a web search result (page not opened, address not kept) | Switch price of 10 USD |"),
    ("| https://mcvuk.com/development-news/heard-about-limbo/ , https://mcvuk.com/?p=68239 | sound: old machines, big curve |",
     "| https://mcvuk.com/development-news/heard-about-limbo/ | sound: old machines, big curve |"),
]

# ---- captions: number -> (what it shows, what can be learned or None to keep)
CAP = {
 "008": ("Key picture of the spider above the boy, who lies on his back on a sheet of web, lit from behind.", None),
 "011": ("The boy takes hold of a small wheeled crate under a wooden frame in chapter 2 (the guide has him pull it out and climb on it).",
         "Hands and body close on the handle: the pose alone says \"you can grab this\"."),
 "012": ("The boy rides a small boat with a bare mast on a wide, still lake in chapter 2, a chain and the shore behind him.", None),
 "018": ("The boy is in mid-air, leaping at a hanging rope high among the trees, a broken branch at the right (chapter 4).", None),
 "020": ("Two steps of the spider puzzle side by side: the leg strikes, and the boy bends to push the fallen bear trap towards the spider (chapter 5).", None),
 "022": ("The boy hangs wrapped in web, a plain white bundle without a face (chapter 5).", None),
 "023": (None, "A weakened hero makes easy ground hard again without any new rule."),
 "025": ("The spider hangs under the roof of the web cave and already has a thread on the boy, who is not yet wrapped (chapter 5; same slope as 021 and 022).",
         "The light behind them frames both bodies; everything outside it may stay black."),
 "029": ("A burning tyre is tipped from a rock towards the boy; one of the other boys stands on a frame above (chapter 9).", None),
 "031": ("The boy stands on the raised end of a log that see-saws on a rock over the water; the spider's leg reaches for the other end (chapter 11).", None),
 "034": ("The whole spider on open ground, one leg reaching down just past the boy (chapter 11).", None),
 "039": ("Two hanging cage-like crates: a raven sits on one, a boy lies slumped in the other (chapter 12).",
         "A living bird and a caged child hang side by side: a quiet jumping passage gets a story without a word."),
 "041": ("A huge crushing block hangs over a hole with a body in it; the body dropped there sets the trap off (chapter 13).", None),
 "043": ("Three other boys face the boy, two of them with blowpipes at their mouths; behind him lies a body with two darts in it (chapter 14).", None),
 "048": ("The hanging block with pale mouths and dripping threads; the boy stands below to the right.", None),
 "050": ("The boy hangs on the chain of a broken pipe on stilts that spouts water, in the rain (chapter 17).", None),
 "053": ("In the water rooms the boy pushes a sliding platform with a balloon resting on it; a ladder leads to the floor above (chapter 18).", None),
 "056": ("The boy jumps from one roof to the next, chimneys behind and loose boards at the left (chapter 20).", None),
 "062": ("The boy with the slug on his head runs towards a floor button; further along, a claw holds the crate that the button will drop (chapter 23).", None),
 "069": ("Two tall, bright windows behind a stair of black blocks that the boy climbs (chapter 27).",
         "Cold square windows replace the soft trunks of the forest: same light, new world. Players find this half less moving (09-7)."),
 "071": ("The boy pushes a cog against the teeth of a far larger one; this sets the whole room turning (chapter 28).", None),
 "079": ("Almost black: the boy's eyes, the toothed edge of a saw and dark splinters against the steady beam of the mine cart's headlight (chapter 31; the saw tears up the platform he stands on).",
         "The player's own light shows the danger as black shapes against the beam: one lamp does all the telling."),
 "080": ("A room turns while its one lamp swings; sparks jump from the floor far to the left (chapter 32).", None),
 "085": ("A big block is held up against the ceiling at the left; the box with the magnet sign stands under the platform, wired to it (chapter 35).", None),
 "095": ("Secret level: a burning tyre rolls down a dark passage just ahead of the boy and is the only light (the guide says to run after it).",
         "Danger as lantern: the light runs ahead, so the player must keep up with it or run blind."),
 "097": ("End of the secret level: a lit lift cage, a box with arrows up and down, and a ladder below with small white specks on it; the boy cannot be made out.",
         "After a long black passage one lit cage says \"way out\"."),
}

bad = []
new_text = {}
for name, pairs in E.items():
    p = FD / name
    t = p.read_text("utf-8")
    for old, new in pairs:
        n = t.count(old)
        if n != 1:
            bad.append(f"{name}: found {n} times: {old[:80]}")
            continue
        t = t.replace(old, new)
    new_text[p] = t

# index.md
ix = FD / "images" / "index.md"
lines = ix.read_text("utf-8").split("\n")
done = set()
shows = {}
for i, ln in enumerate(lines):
    m = re.match(r"\| (\d{3})-([^ |]+)\.jpg \|", ln)
    if not m or m[1] not in CAP:
        continue
    c = ln.split(" | ")
    if len(c) != 5:
        bad.append(f"index.md: odd row {m[1]} ({len(c)} parts)")
        continue
    s, l = CAP[m[1]]
    if s: c[2] = s
    if l: c[3] = l
    lines[i] = " | ".join(c)
    done.add(m[1])
    shows[m[2]] = (c[2], c[3])
for k in CAP:
    if k not in done: bad.append(f"index.md: no row {k}")
new_text[ix] = "\n".join(lines)

# keep.txt follows index.md
kt = FD / "_work" / "keep.txt"
kl = kt.read_text("utf-8").split("\n")
synced = set()
for i, ln in enumerate(kl):
    f = ln.split(" | ")
    if len(f) == 5 and f[2] in shows:
        f[3], f[4] = shows[f[2]]
        kl[i] = " | ".join(f)
        synced.add(f[2])
for k in shows:
    if k not in synced: bad.append(f"keep.txt: no line for {k}")
new_text[kt] = "\n".join(kl)

if bad:
    print("NOTHING WRITTEN:")
    print("\n".join(bad))
    sys.exit(1)
for p, t in new_text.items():
    p.write_text(t, "utf-8", newline="\n")
print("written:", len(new_text), "files;", len(done), "captions")
