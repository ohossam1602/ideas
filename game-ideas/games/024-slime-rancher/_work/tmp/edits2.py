base = "D:/Omar Games/games/024-slime-rancher/"
cache, fails = {}, []

def load(name):
    if name not in cache:
        cache[name] = open(base + name, encoding="utf-8").read()

def sub(name, old, new):
    load(name)
    n = cache[name].count(old)
    if n != 1:
        fails.append((name, n, old[:70]))
        return
    cache[name] = cache[name].replace(old, new)

F = "02-content.md"
load(F)
sec7 = open(base + "_work/tmp/sec7.md", encoding="utf-8").read()
t = cache[F]
a = t.index("## 7. Slime Science")
b = t.index("## 8. Treasure pods")
cache[F] = t[:a] + sec7 + "\n" + t[b:]

sub(F, "### The Glass Desert (one key, two more inside)", "### The Glass Desert (one key and 5 quantum plorts at the portal, two more keys inside)")
sub(F, "prickle pear, silver parsnip, painted hen, one gilded ginger a day (over 60 possible places).", "prickle pear, silver parsnip, painted hen, a new gilded ginger every morning (at most two about; over 60 possible places, TV Tropes).")
sub(F, "later tarrs from rifts and arrows to the exit (069).", "later tarrs from rifts and arrows to the exit (106-glitch-slime-breaks-into-green-shards.jpg, 107-digital-tarrs-and-a-black-rift.jpg, 108-slimeulation-exit-sign-in-the-air.jpg).")
sub(F, "| Viktor's Workshop | 1,060 bug reports | 4 | dark, pond, phase lemon tree, 4 stores of 300 |", "| Viktor's Workshop | 1,060 bug reports | 4 | dark, pond, phase lemon tree, 4 stores of 300 (109-viktors-workshop-from-inside.jpg) |")
sub(F, "(Friday to Sunday in real time, 29 possible places, wants 10 or 30 pieces; sources differ)", "(Friday to Sunday in real time, 29 possible places, wants 10 pieces of any food: wiki, TV Tropes, TheGamer; one older TheGamer text says 30)")
sub(F, "blue pods; 20 built gadgets (35 before 1.4) |", "blue pods; 20 built gadgets (a guide of 2017 says 35) |")
sub(F, "purple pods; 50 built gadgets (100 at launch) |", "purple pods; 50 built gadgets (the same guide of 2017 says 100) |")
sub(F, "Thora West and BOb only trade by the Range Exchange.", "Thora West and BOb only trade by the Range Exchange. There Viktor asks for slimes, Ogden for vegetables, Mochi for plorts and BOb for chickens (JP wiki).")
sub(F, "- **Echoes, ornaments, chimes:** small lights and figures that float where you put them; players draw pictures with them (053).",
    "- **Echoes, ornaments, chimes:** small lights and figures that float where you put them; players draw pictures with them (053-ranch-at-night-with-echo-lights.jpg). Echoes come from the Ruins (and the Echo Net), ornaments from party and December crates, chimes from twinkle slimes.\n- **Two boxes beside the house:** the Decorizer (club rank 13) keeps the decorations, the Chime Changer changes the instrument of the chimes (TheGamer).")
sub(F, "| Wiggly Wonderland | 18 to 30 December | one twinkle slime a day, about 100 sound chimes, new instruments |", "| Wiggly Wonderland | 18 to 30 December | one twinkle slime a day, about 100 sound chimes, new instruments (110-twinkle-slime-of-the-winter-event.jpg) |")
sub(F, "## 13. Achievements (57)\n\n", "## 13. Achievements (57)\n\nThe game lists them in a window of its own (103-achievements-window.jpg).\n\n")

t = cache[F]
a = t.index("## 14. What is missing here")
tail = """## 14. Built and then cut (TV Tropes, from the game's files and developer posts)

| Cut | What it was | Why it matters for a new game |
|---|---|---|
| Meteor slime | coded in full: fell from the sky, pulled things near it into low gravity | dropped because it added nothing new beside the boom slime (pushes) and the dervish slime (pulls) |
| Weather | clouds and rain that hurt tarrs and refilled ponds (ponds were to run dry) | works in the files, never switched on; part 2 got weather |
| Iron Rancher Mode | switches such as hens turning feral at night, a 5 % chance of a tarr at night, exploding plorts, double hunger | the mode became Rush; the switches are still in the files |
| Small saber slimes, a fourth Treasure Cracker | both work in the code | never placed: no spawn points, no fourth kind of pod |

## 15. What is missing here

- All Hobson notes word by word (their number was not found either).
- English names of two fashion pods and two glass sculptures (marked "translated").
- Exact layouts of the Wilds, Nimble Valley and the Slimeulation.
- Looked in: wiki.gg (187 pages, most about part 2), the Japanese wiki, TheGamer, Almar's Guides, GameSkinny, BlueStacks, TV Tropes, Steam guides. Closed to programs: the Fandom wiki, IGN, Neoseeker, StrategyWiki.
"""
cache[F] = t[:a] + tail

S = "05-story-and-characters.md"
sub(S, "**Thread B: Casey's mails** (read in the house; they arrive with time played, CGMagazine).",
    "**Thread B: Casey's mails** (read in the house; they arrive with time played, CGMagazine, often a few days after a new area is found, Steam guide).")
a_old_start = "| Mail | What it tells |"
a_old_end = "**Theme:**"
load(S)
t = cache[S]
a = t.index(a_old_start)
b = t.index(a_old_end)
new = """| Mail (title in the game) | What it tells |
|---|---|
| Rise and shine! (day 1) | "What's it like to sleep for a whole year?" Good wishes, many questions |
| My pet cactus | Casey took home one of the last things left in Beatrix's closed plant shop: "You know I kill every plant I touch, but I promise you this one will last." |
| The death hike | a memory: Beatrix with pack and gear, Casey in normal clothes and ready to collapse after five miles |
| Re: the... VAN | the old tour van, which once caught fire as they drove it: "It died like a viking." |
| New Year's Eve | lost in the city, a coffee shop that had become a taco place, tacos in the rain on a roof; Casey wanted to say something, but Beatrix told first about Africa |
| Coming home | "The year we both came home, do you think it ever could have worked?" Her little garden shop, Casey's try at writing music |
| Re: London | Casey was offered a tour (TheGamer) |
| Re: Life is different now | "what we each have now is what we wanted all along" |
| Another tour (the last) | one more tour is coming up: "maybe I'll catch you somewhere out there in the crowd." |

Titles come from pictures of the mail window on TheGamer, the texts from those pictures, wiki.gg (Beatrix) and TV Tropes. Mails of the neighbours and of the 7Zee firm stand in the same list.

**Ending.** One or two days after the last note the last mail arrives. When you have read it and step out of the house, the song and the drawn credits start (Steam guide; P845): from the cactus beside Casey's guitar out into space, past a 7Zee ship to the Range, where Beatrix stands with a pink slime (P780; pictures 100-credits-casey-with-guitar-and-cactus.jpg, 095-credits-tabby-shooting-star.jpg, 096-credits-beatrix-on-a-cliff.jpg). So one story chooses love, the other chooses the journey, and the game says both are right. Around 14 to 15 hours (P328, CGMagazine).

**After the end** the ranch goes on. Hobson writes once more and opens three hidden vaults (059-starmail-from-hobson.jpg, 088-vault-with-gold-plorts.jpg).

"""
cache[S] = t[:a] + new + t[b:]

sub(S, "- **Looks:** not shown in his notes; a green hologram text with \"- H\" below (010-first-hobson-note-and-slimepedia-card.jpg).",
    "- **Looks:** not shown in his notes; a green hologram text with \"- H\" below (010-first-hobson-note-and-slimepedia-card.jpg). He appears in person only at the end of part 2 (TV Tropes).")
sub(S, "- **Looks:** no portrait in any source we read; the studio leaves man or woman open (TheGamer).",
    "- **Looks:** seen only once, from behind, in the end credits: short dark violet hair, a red hooded jacket, a guitar, the cactus beside (100-credits-casey-with-guitar-and-cactus.jpg). The studio leaves man or woman open (TheGamer).")
sub(S, "All are flat portraits on a screen. They ask for goods; three of them later open their own land.",
    "All are flat portraits on a screen; when one talks, the portrait stands large at the left (101-talk-window-with-bob.jpg). They ask for goods: Viktor for slimes, Ogden for vegetables, Mochi for plorts, BOb for chickens (JP wiki). Three of them later open their own land.")
sub(S, "cook and farmer; lost his post as head of a ready-meal firm because he cared for what people ate (TV Tropes) |",
    "cook and farmer; was forced out of the food firm he headed after he tried to sabotage it, disgusted by what it made (TV Tropes) |")
sub(S, "inventor in an underwater lab, always \"coming up with new ways to optimize\" (Steam, 2019-05-09); his copy of the Range is \"a work-in-progress version anyway\" |",
    "inventor in an underwater lab (109-viktors-workshop-from-inside.jpg), always \"coming up with new ways to optimize\" (Steam, 2019-05-09); his copy of the Range is \"a work-in-progress version anyway\". In the second step there, BOb breaks into his call with pictures of chickens (JP wiki) |")
sub(S, "- **Cheerful cruelty:** chicks can fall into the incinerator, and the game answers with an achievement called \"You... Monster!\".",
    "- **Cheerful cruelty:** chicks can fall into the incinerator, and the game answers with an achievement called \"You... Monster!\".\n- **Letters from the firm:** the 7Zee mail about the style pack says the pods lie about because a transport exploded (fire plorts had been stored beside boom plorts); at the top rank 7Zee gives to a charity that makes known that otters exist (TV Tropes).\n- **Broken-off lines:** the hunter entry ends in \"aaaahhhhHHHH!\", the boom entry breaks off at \"expl-\" (TV Tropes).")

L = "08-what-players-liked.md"
sub(L, "- **How often:** 136 name the music; only about five complain.\n", "- **How often:** 136 name the music; only about five complain.\n- **Why:** every small act has its answer in sound, so chores feel good (P142), and the music stays calm under it (P2).\n")
sub(L, "- **How often:** about 20 say it outright; many more mean it in point 2.", "- **Why:** a mistake costs a load and a day at most, so people dare to try things, and tired people can rest (P167).\n- **How often:** about 20 say it outright; many more mean it in point 2.")
sub(L, "- **How often:** about 40 speak of children, parents or a first game. \"My mom never played a video game in her life\" (P361).\n", "- **How often:** about 40 speak of children, parents or a first game. \"My mom never played a video game in her life\" (P361).\n- **Why:** two buttons and big faces, so a child can do the same jobs as the parent, and Casual mode takes the fright away (P215).\n")
sub(L, "- **How often:** about 70, nearly all from 2016 to 2020. \"One of the absolute best $20 values on Steam\" (P160).\n", "- **How often:** about 70, nearly all from 2016 to 2020. \"One of the absolute best $20 values on Steam\" (P160).\n- **Why:** one payment bought years of new content, and nothing in the game asks for more money (Fextralife).\n")
sub(L, "- **How often:** about 20.\n- **For a new game:** simple shapes", "- **How often:** about 20.\n- **Why:** simple shapes, flat colours and soft textures ask little of the machine (P410, P443).\n- **For a new game:** simple shapes")

D = "09-what-players-disliked.md"
sub(D, "- **How often:** 106, spread over all years.", "- **Why it hurts:** a ranch is many hours of small work; one broken save takes all of it, and hundreds of bouncing bodies weigh on old machines (04, section 10).\n- **How often:** 106, spread over all years.")
sub(D, "- **How often:** about 15.\n- **For a new game:** free fences", "- **How often:** about 15.\n- **Why:** the ranch is the one place players make their own, and fixed plots decide its shape for them (N382, N480).\n- **For a new game:** free fences")
sub(D, "- **How often:** more than 20.\n- **For a new game:** at least a handful", "- **How often:** more than 20.\n- **Why:** all trade and story run through machines and mail, so a world full of animals still feels empty (N162, N844).\n- **For a new game:** at least a handful")
sub(D, "- **How often:** about 20. \"tedious work with more tedious work as rewards\" (N368).\n", "- **How often:** about 20. \"tedious work with more tedious work as rewards\" (N368).\n- **Why:** the key to a reward comes long after the reward was seen, so it is stale when it opens (N126, N147).\n")
sub(D, "- **How often:** about 12. \"I should not be punished for exploring in a game that wants me to explore.\" (P988)\n", "- **How often:** about 12. \"I should not be punished for exploring in a game that wants me to explore.\" (P988)\n- **Why:** everywhere else the game forgives; this one rule does not, so it feels like a mistake of the game.\n")
sub(D, "An advertisement for part 2 at every start, once even on the space bar (N351, N742).\n", "An advertisement for part 2 at every start, once even on the space bar (N351, N742; 102-title-screen-1-4-4-with-part-2-advert.jpg).\n- **How often:** about 60 of the first 125 negative reviews name too little content for the price; over all 998, about 45 name the price and about 8 the advertising (counted by word, rough).\n- **Why:** a game that is already paid for is expected not to sell anything more, and a price that rises where wages are low feels unfair.\n")
sub(D, "- **How often:** about 10.\n- **For a new game:** each new part", "- **How often:** about 10.\n- **Why:** each part came with its own update and its own pay, and leaves the ranch loop as it was (N196, N914).\n- **For a new game:** each new part")

for name, text in cache.items():
    open(base + name, "w", encoding="utf-8").write(text)
print("files written", sorted(cache))
print("FAILS", fails)
