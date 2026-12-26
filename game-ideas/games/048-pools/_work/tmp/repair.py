import re, sys, pathlib

base = pathlib.Path(r"D:\Omar Games\games\048-pools")
files = {}


def load(name):
    if name not in files:
        files[name] = (base / name).read_bytes().decode("utf-8").replace("\r\n", "\n")
    return files[name]


def rep(name, old, new, count=1):
    t = load(name)
    n = t.count(old)
    if n != count:
        raise SystemExit(f"{name}: expected {count} of {old[:70]!r}, found {n}")
    files[name] = t.replace(old, new)


# ---------------- 00
f = "00-overview.md"
rep(f, "no map, no music and no talking;", "no map, no background music and no talking;")

# ---------------- 01
f = "01-gameplay.md"
rep(f, "no riddle in the usual sense, no text, no map, no marks on the screen, no music and no speech (Steam).",
    "no riddle in the usual sense, no task text, no map, no marks on the screen, no background music and no speech (Steam). The little music there is comes from loudspeakers and a few places (file 06).")
rep(f, "| 7 min 19 s | 15 to 30 min |", "| 7 min 9 s | 15 to 30 min |")
rep(f, "| 4 min 20 s | 15 to 40 min |", "| 4 min 23 s | 15 to 40 min |")
rep(f, "(pictures 010, 011; a fast walker is there after 1 min 32 s).",
    "(pictures 010, 011; a fast walker is there 1 min 22 s into the chapter, guide 3242281659).")
rep(f, "| Fear of depth, dark and being swallowed at once |\n",
    "| Fear of depth, dark and being swallowed at once |\n"
    "| Tension | End of the sunken ship in Chapter 0: a loud crash, groaning metal, everything shakes, as if something unseen slams into the hull (TV Tropes) | The one moment that seems to be real danger, although you are still safe |\n")
rep(f, "4. **After chapter 3 no new rule comes** until diving in Chapter 0. New places must carry everything alone, and for four of ten unhappy players they do not (file 09, point 1).",
    "4. **Late rules change what you see, hardly what you do.** A being that flees from you (chapter 4), doors that turn the world (chapter 5) and figures that move while unseen (chapter 6) come after chapter 3; only the swimming of Chapter 0 gives the player something new to do. For four of ten unhappy players walking is too little (file 09, point 1).")

# ---------------- 02
f = "02-content.md"
rep(f, "| Art Connoisseur | 2 | all five rings in one visit, then look at the finished picture near two ducks below the spiral stairs |",
    "| Art Connoisseur | 2 | all five rings before the one-way drop to the spiral stairs, then look at the finished picture near two ducks below. Ring progress is autosaved since 25 April 2025 (Steam news), so the older warning of the guide, that leaving loses the rings, is out of date |")
rep(f, "many players stop here (file 09, point 10)", "some players are stuck here (file 09, point 13)")
rep(f, "| Secrets | seven, more than in any other chapter |\n",
    "| Staged moment | at the end of the sunken ship a loud crash, groaning metal, everything shakes, as if something unseen slams into the hull (tropes) |\n"
    "| Secrets | seven achievements, more than in any other chapter; also a hidden Morse code message that none of them asks for (a comment under the studio's Chapter 0 post on itch.io; file 05) |\n")

# ---------------- 03
f = "03-progression-and-economy.md"
rep(f, "| Find secrets | only the achievement itself; the world gives no other prize | file 02 |",
    "| Find secrets | an achievement; some finds also change what you see: the five rings of chapter 2 become a finished picture on the wall (guide 3234616018), and Crimson Pools and Solace are places only a searcher sees | files 01, 02 |")
rep(f, "| PlayStation 5 | started at 13.99 USD, now 9.99 USD | file 00 |",
    "| PlayStation 5 | started at 13.99 USD; list price now 9.99 USD (on sale 5.99 USD) | PlayStation Store, 2026-12-25 |")
rep(f, "| Sales | first one 20 % off in July 2024, now about 40 % | Steam news 2024-07-22 |",
    "| Sales | 20 % off in July 2024; about 40 % off on 2026-12-25 | Steam news 2024-07-22; Steam shop page |")
rep(f, "Secrets should earn something in the world (a room, a light, a toy), and there must be a cheap reason to return",
    "Let most secrets change the world, as the ring picture does (a room, a light, a toy), and give a cheap reason to return")

# ---------------- 04
f = "04-art-and-look.md"
rep(f, "4. New chapter, new main material: white tile, then black and white, wood, brick, wallpaper, pale stone.",
    "4. White tile carries the first chapters; other materials come as single rooms (a dark wooden hall in chapter 3, a black and white stair maze and one yellow wallpaper room in chapter 4), and brick shapes a chapter only in chapter 5 (file 02). One reviewer counts only three or four wall materials in the whole game (N147).")
rep(f, "Coloured light is rare and always means something:", "Coloured light is rare and mostly means something (the red and green rays of the playroom, rule 1, only make it feel wrong):")

# ---------------- 05
f = "05-story-and-characters.md"
rep(f, "There are no words, notes, names or voices. But there is a frame,",
    "There is no dialogue and nobody is named; the few words and voices are small or hidden (a \"lost sheep\" note and a Morse code message in Chapter 0, a whisper). But there is a frame,")
rep(f, "UploadVR, the Steam guide.", "UploadVR, the Steam guide, a comment under the studio's itch.io post on Chapter 0.")
rep(f, "wood and brick replace tiles,", "wood and brick join the tiles,")
rep(f, "a sunken ship, a stone face. On the walls a message: \"Imprison fears in water and waters in pools\", signed \"Aenchitect\" (P493). You find",
    "a sunken ship (at its end something unseen seems to slam into the hull, TV Tropes), a stone face. A secret Morse code message is hidden in this chapter; a player's comment under the studio's itch.io post says it reads \"AENCHITECT\" where \"ARCHITECT\" seems meant. A Steam reviewer opens with \"Imprison fears in water and waters in pools. Aenchitect\" (P493), probably the message itself (guess). Where and how it is sent: not found (saved pages, two web searches). You find")
rep(f, "An iPhone player sums it up: \"And when you're about to leave.. Reality crashes. You've failed. There's no escape.\"",
    "An iPhone player sums it up: \"Reality crashes. You've failed.\"")
rep(f, "(file 08, point 9)", "(file 08, point 10)")

# ---------------- 06
f = "06-sound-and-music.md"
rep(f, "No music plays \"for the player\". Music comes only out of things in the place: a horn on a wall, a loudspeaker in a garden, and it fades when you leave the room (TheGamer). There are no voices except a whisper.",
    "As a rule there is no background music (Steam shop text: \"No background music\"). Music mostly comes out of things in the place, such as a horn on a wall or a loudspeaker in a garden, and fades when you leave the room (TheGamer). It also belongs to a few places and moments: the calm square of Solace in Chapter 0 has peaceful music (TV Tropes), one player heard something like a hymn at some sights (N145, translated), and the soundtrack has pieces for the menu, between chapters and for the end credits. There are no voices except a whisper.")
rep(f, "| Rain and storm behind glass, wind in shafts, ship's metal groaning | Chapter 0 | weather without weather |\n",
    "| Rain and storm behind glass, wind in shafts | Chapter 0 | weather without weather |\n"
    "| A loud crash, groaning metal, everything shakes | end of the sunken ship, Chapter 0 | as if something unseen slams into the hull; the one moment that seems to be real danger (TV Tropes) |\n")

# ---------------- 07
f = "07-controls-and-interface.md"
rep(f, "| Chapter choice | finished chapters by number |\n",
    "| Chapter choice | finished chapters by number |\n"
    "| Pause menu | has at least a level restart (P681; patch note of 19 December 2025) and a way back to the main menu (guide 3234616018); settings can be opened in play, except with some gamepads (PCGamingWiki). Its look and the full list of entries: not found (saved pages, pictures) |\n")
rep(f, "Until May 2024 each chapter began with \"click to start\"; after complaints (N64) the studio removed it and joined the last picture of one chapter to the first of the next.",
    "At first each chapter began with \"click to start\". After a complaint (N64, 6 May 2024) the studio replied that it had removed this screen and added a start animation that goes on from the last one; the reply has no date. The patch note of 14 June 2024 says that the loading screen now skips the play button once chapter 1 is finished.")
rep(f, "| Picture | brightness, field of view 50 to 110, limit of pictures a second,",
    "| Picture | brightness, field of view 50 to 110, view distance (since 30 May 2025), limit of pictures a second,")
rep(f, "There is no tutorial. The first room asks for walking, the second for water, the third for a slide.",
    "There is no tutorial. Chapter 1 teaches by its order: the fall, small bright halls for walking and looking, the first step into water at about minute 2, several openings, a springboard over a pit at about minute 8 and a very long fall at the end (file 01, the first 15 minutes).")

# ---------------- 09
f = "09-what-players-disliked.md"
rep(f, "| 10 | Lost at a hidden passage | 10 (3 %) |", "| 10 | Rough edges in VR | 13 (4 %) |")
rep(f, "- **How often:** 10 of 301, plus about 10 positive ones. Even the studio",
    "- **How often:** about 3 of 301 negative ones (N176, N222, N253) and a few positive ones (P452, P781, P866). Being lost in general is more common: N14, N24, N49, N135, N271 and N277 complain of it without naming a passage. Even the studio")
rep(f, "- **How often:** about 7 negative and 7 positive reviews.",
    "- **How often:** 1 of 301 negative ones clearly (N254); two more are about the water for other reasons (N90 objects to the swimming, N300 falls out of the world in VR). About 4 positive ones (P498, P785, P830, P981).")
rep(f, "- **How often:** about 20 of 301 negative ones and 17 positive ones, mostly in the first weeks.",
    "- **How often:** about 13 of 301 negative ones (N148, N149, N152, N181, N188, N189, N211, N235, N268, N272, N273, N279, N300) and 17 positive ones, spread over two years: from the beta of November 2024 to December 2026.")
rep(f, "In May 2024 the studio took out the \"click to start\" menu between chapters and let each start go on from the last end picture; its own answer says that this \"does not completely resolve the issue\".",
    "In an undated reply to N64 the studio says it took out the \"click to start\" menu between chapters and let each start go on from the last end picture, and that this \"does not completely resolve the issue\". The patch note of 14 June 2024 says that the loading screen skips the play button after chapter 1.")
rep(f, "But none of the 9 texts complains about it: they say too little to do or not worth the money |",
    "None of the 9 texts first written that month complains about it (they say too little to do or not worth the money), but an older one was rewritten to do so (N213, below) |")
rep(f, "| April 2025 | 98 % | the opposite: the free Chapter 0 lifted the mood |\n",
    "| April 2025 | 98 % | the opposite: the free Chapter 0 lifted the mood |\n"
    "| September 2025 | one text of its own | N214 (Polish): after updates no level would start any more, only an error (translated) |\n"
    "| Rewritten reviews | keep their first month | so the months above miss them. N90 (May 2024) turned negative over the Chapter 0 beta: \"The new beta is trash\". N213 (September 2025, apparently rewritten after 19 December 2025, as it points to the old version kept as a beta) now says \"Graphics removed DLSS removed Nice reflections removed\" above an earlier \"AMAZING IN VR 11/10\" |\n")
rep(f, "3. In chapter 4: lost at the hidden passage.",
    "3. In the middle chapters: lost, at the hidden passage of chapter 4 or among rooms that look alike.")
rep(f, "4. After chapter 6: they do not notice that Chapter 0 is the best part and open only now.",
    "4. After chapter 6: many never finish Chapter 0 (its achievement: 13.7 %, against 35.5 % for chapter 6), although some reviewers call it the best part (P583, P639, P641).")

# swap point 10 (hidden passage) and point 13 (VR)
t = load(f)
a0 = t.index("### 10. Lost at a hidden passage (chapter 4)")
a1 = t.index("### 11. Chapter 0")
b0 = t.index("### 13. Rough edges in VR")
b1 = t.index("### 14. Flickering")
hidden = t[a0:a1].replace("### 10. ", "### 13. ", 1)
vr = t[b0:b1].replace("### 13. ", "### 10. ", 1)
files[f] = t[:a0] + vr + t[a1:b0] + hidden + t[b1:]

# ---------------- 10
f = "10-similar-games.md"
rep(f, "- **Worth learning:** POOLS players ask for a map editor again and again (own reading of the reviews, see file 09, point 15).",
    "- **Worth learning:** a builder is a cheap source of new rooms, but only a few POOLS players ask for one: three of the 1,300 Steam reviews read want a map editor or Workshop (P19, P292, P493; see file 09, point 15).")
rep(f, "Platform 8 (follow-up of The Exit 8); INFRA, Paratopic, Museum of Monoliths, Kairo, LIMINAL WATERS, Hotel 188, Poolscape, Liminal Shift; VRChat worlds such as \"Organism\" (Steam reviews and nodal.gg, 2026-12-25).",
    "Kairo, Liminal Shift; VRChat worlds such as \"Organism\" (Steam reviews, 2026-12-25).\n\n## nodal.gg's similar games\n\nNo player review read names these; nodal.gg lists them as similar, \"based on shared tags and player behavior\" (2026-12-25): Platform 8 (follow-up of The Exit 8), INFRA, Paratopic, Museum of Monoliths, LIMINAL WATERS, Hotel 188, Poolscape.")

# ---------------- 12
f = "12-sources.md"
rep(f, "| diving, light, Chapter 0 |", "| diving, light, Chapter 0; a comment on the hidden Morse code message |")
rep(f, "| both endings, suburb, city, blue lights |", "| both endings, suburb, city, blue lights, the crash in the sunken ship, music at Solace |")

# ---------------- 08: one order by size
f = "08-what-players-liked.md"
rep(f, "something bangs far away. No music plays.", "something bangs far away. There is no background music; the little there is comes from loudspeakers and a few places (file 06).")
rep(f, "**Why it works:** scale. A hall ten storeys high or a hole without a floor only shows its size in a headset.",
    "**Why it works:** scale. Halls as high as a two-storey house (file 04) and holes without a floor show their size best in a headset (our reading).")
rep(f, "One long Chinese review (P706) says it frees you from the fear of missing the right way.",
    "One long Chinese review (P706) says the player need not fear missing another branch, because every strand reaches the end.")
rep(f, "\"It's fine. Everything's fine. You're fine.\" (P198 about the duck, 54 helpful votes).",
    "\"Everything's fine. You're fine.\" (P198 about the duck, 54 helpful votes).")
rep(f, "the other seventeen are strange sights off the main way. All names are riddles.",
    "the other seventeen are strange sights off the main way, and their names are riddles.")

t = load(f)
start = t.index("### 1. Fear without a monster")
end = t.index("---\n\n## From the press")
head, body, tail = t[:start], t[start:end], t[end:]
blocks = {}
for b in re.split(r"(?m)^(?=### )", body):
    if b.strip():
        blocks[int(re.match(r"### (\d+)\. ", b).group(1))] = b.rstrip("\n") + "\n\n"
assert sorted(blocks) == list(range(1, 18)), sorted(blocks)
blocks[0] = (
    "### 6. Players want more of it\n\n"
    "- **What exactly:** more levels or chapters, a paid add-on or a second part; some ask for a mode that makes new rooms on its own.\n"
    "- **How often:** about 120 of 999 (also file 09, point 15).\n"
    "- **Why it works:** people like the place more than the route, and one walk is short, so they wish to stay longer (our reading).\n"
    "- **Quotes:** \"We need MORE POOLS or POOLS 2 !\" (P30). \"Absolutely love this experience and would definitely pay for a sequel.\" (P608, 20 helpful votes).\n"
    "- **For a new game:** plan free areas after release, or a mode for a second visit, before the first version ships.\n\n"
)
# new number: old number (0 = the new section)
order = [1, 2, 3, 4, 5, 0, 12, 11, 10, 9, 14, 13, 6, 16, 8, 15, 7, 17]
body_new = "".join(re.sub(r"^### \d+\. ", f"### {i}. ", blocks[old], count=1) for i, old in enumerate(order, 1))
table_start = head.index("| Rank | Point |")
table_end = head.index("\n\n---", table_start)
table = "\n".join([
    "| Rank | Point | About how many of 999 |",
    "|---|---|---|",
    "| 1 | Fear and tension without any monster | 460 (46 %) speak of the mood, 340 to 360 (about 35 %) say \"no monsters, no jump scares\" as praise |",
    "| 2 | Light, water and tiles look real | 340 (34 %) |",
    "| 3 | Sound and echo | 250 (25 %) |",
    "| 4 | It relaxes | 180 to 190 (19 %) |",
    "| 5 | Feels like a dream or childhood memory | 115 to 125 (12 %) |",
    "| 6 | Players want more of it | 120 (12 %) |",
    "| 7 | VR | 70 (7 %) |",
    "| 8 | Feels like a museum or work of art | 45 to 70 (up to 7 %) |",
    "| 9 | Small signs that you are not alone | 60 (6 %), part of point 1 |",
    "| 10 | Rubber ducks | 40 to 67 (up to 7 %) |",
    "| 11 | Slides, chairs, sauna | 50 (5 %) |",
    "| 12 | Chapter 0 is the best part | 45 (5 %) |",
    "| 13 | Every path leads on | 40 (4 %) |",
    "| 14 | Secrets and achievements | 40 (4 %) |",
    "| 15 | Rooms in which walls become floors | 30 (3 %) |",
    "| 16 | Settings for every eye and stomach | 25 (3 %) |",
    "| 17 | The rewind makes the abyss safe | 20 (2 %) |",
    "| 18 | An honest shop text | seldom named |",
])
head = head[:table_start] + table + head[table_end:]
files[f] = head + body_new + tail

# ---------------- 11: cross-references
f = "11-how-ours-could-be-better.md"
rep(f, "most common place to get stuck (09-10)", "a known place to get stuck (09-10)")
map08 = {old: new for new, old in enumerate(order, 1) if old}
map09 = {10: 13, 13: 10}
lines = load(f).split("\n")
for i, line in enumerate(lines):
    if '"08-6" means' in line:
        continue
    line = re.sub(r"\b08-(\d+)\b", lambda m: f"08-{map08[int(m.group(1))]}", line)
    line = re.sub(r"\b09-(\d+)\b", lambda m: f"09-{map09.get(int(m.group(1)), int(m.group(1)))}", line)
    lines[i] = line
files[f] = "\n".join(lines)

# ---------------- write
for name, text in files.items():
    (base / name).write_bytes(text.replace("\n", "\r\n").encode("utf-8"))
print("written:", ", ".join(sorted(files)))
