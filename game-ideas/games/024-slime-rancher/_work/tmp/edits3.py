base = "D:/Omar Games/games/024-slime-rancher/"
cache, fails = {}, []

def sub(name, old, new):
    if name not in cache:
        cache[name] = open(base + name, encoding="utf-8").read()
    if cache[name].count(old) != 1:
        fails.append((name, cache[name].count(old), old[:70]))
        return
    cache[name] = cache[name].replace(old, new)

A = "01-gameplay.md"
sub(A, "350 health with the club.", "350 health with the club (JP wiki).")
sub(A, "One day is 24 real minutes: one second is one game minute.", "One day is 24 real minutes: one second is one game minute (TV Tropes; CGMagazine).")
sub(A, "After buying the Lab (10,000 NB)", "After buying the Lab (10,000 NB, TheGamer)")
sub(A, "work 12 game hours a turn, \"dance\" when full, break after a few turns; at most 6 of each kind per zone. Then you walk there and pick up the results.",
       "work 12 game hours a turn (22 before patch 1.0.1), \"dance\" when full and break after a few turns; a higher tier runs more turns (TheGamer). At most 6 of each kind can stand in the whole world (N914). Then you walk there and pick up the results.")
sub(A, "(about 143 of 996)", "(about 143 of 996, own count)")
sub(A, "(250 NB each)", "(250 NB each, JP wiki)")
sub(A, "new diets, 22 NB per plort.", "new diets, 22 NB per plort (JP wiki).")
sub(A, "flees at once, cannot be caught; each hit gives a gold plort", "flees at once, fits no slot (it can only be held at the nozzle, TheGamer); each hit gives a gold plort")
sub(A, "fed with meat it bursts into money (100 to 300 NB, rising with each hit)", "fed with meat it bursts into money (100 to 300 NB, rising with each hit; TheGamer)")
sub(A, "you pick one of two ranchers' requests, for example 5 hen hens and 2 stony hens, and have 24 hours.",
       "you pick one of two ranchers' requests, for example 5 hen hens and 2 stony hens. New offers come at 12:00 (TV Tropes); the machine counts down the time left, 25:15 at 10:44 in picture 060, that is until noon of the next day.")
sub(A, "each finished noon request gives 6 gilded gingers and 12 more minutes, up to noon of day 5.",
       "each finished noon request gives 6 gilded gingers and 12 more real minutes (half a game day), up to noon of day 5; a knock-out costs 10 % of the money and one minute (gameplay.tips, 2018).")

B = "03-progression-and-economy.md"
sub(B, "lucky slimes 100 to 300 NB a hit, gold slimes 300 a plort, quicksilver plorts 20 NB each through Mochi, crates and pods.",
       "lucky slimes 100 to 300 NB a hit (TheGamer), gold plorts 300 NB at the start price (JP wiki), quicksilver plorts 20 NB each through Mochi (JP wiki), crates and pods.")
sub(B, "- New prices at 0:00. The more of one kind you sold, the lower it goes.",
       "- New prices at 0:00. The more of one kind you sold, the lower it goes; after a big sale the price stays low for some days and then climbs back (Steam guide).")
sub(B, "| Range Exchange | noon to noon | crate; every trader also opens his land after a trade |",
       "| Range Exchange | new offers at noon, the taken one counts down | crate; Ogden, Mochi and Viktor also open their own land |")
sub(B, "| December event | one slime a day, real time | ornaments, instruments |", "| December event | one slime a day, real time | chimes, instruments |")
sub(B, "every noon request adds time.", "every noon request adds 12 real minutes (gameplay.tips, 2018).")

C = "09-what-players-disliked.md"
sub(C, "in early access 20 dollars for too little (about 60 of the first 125 negative reviews; \"Big on cute, small on content.\", N76).",
       "in early access 20 dollars bought too little (\"Big on cute, small on content.\", N76).")
sub(C, "- **How often:** about 60 of the first 125 negative reviews name too little content for the price; over all 998, about 45 name the price and about 8 the advertising (counted by word, rough).",
       "- **How often:** about 60 of the first 125 negative reviews say there is too little in it (early access). A price word stands in about 45 of all 998, 20 of them in those first 125, and advertising in about 8 (counted by word, rough).")

D = "02-content.md"
sub(D, "They work 12 game hours a turn and break after a few turns (01, section 10).",
       "They work 12 game hours a turn (patch 1.0.1) and break after a few turns; a higher tier runs more turns (TheGamer). At most 6 of each kind can stand in the whole world (N914). More in 01, section 10.")
sub(D, "| Advanced Drone | two jobs | 460 bug reports |", "| Advanced Drone | two jobs | 360 bug reports (one JP wiki table says 460) |")
sub(D, "and BOb for chickens (JP wiki).", "and BOb for chickens (JP wiki); what Thora asks for is left blank there.\n\nSmall trades and big steps: JP wiki (pages on places and ranch buildings) and Almar's Guides (Range Exchange).")
sub(D, "| coded in full: fell from the sky, pulled things near it into low gravity | dropped because it added nothing new beside the boom slime (pushes) and the dervish slime (pulls) |",
       "| coded in full: fell from the sky like a meteor, drew things in and gave them low gravity for about 10 seconds | cut: it did not work well and was much like the dervish slime (the developer's reason) |")
sub(D, "- Exact layouts of the Wilds, Nimble Valley and the Slimeulation.",
       "- Exact layouts of the Wilds, Nimble Valley and the Slimeulation.\n- How many turns each extractor runs before it breaks, and the chances of the rare materials.")

E = "05-story-and-characters.md"
sub(E, "Casey took home one of the last things left in Beatrix's closed plant shop:", "Casey took home one of the only things left in Beatrix's old shop:")

F = "00-overview.md"
sub(F, "10 million units on Steam, over 20 million players for both parts together", "10 million units of the first game, over 20 million players for the whole series")
sub(F, "| Steam players | 98 % positive (157,580 up, 3,209 down) |", "| Steam players | 98 % positive (157,580 up, 3,209 down in Steam's review totals; its chart by month adds to 153,416 and 3,400) |")

for name, text in cache.items():
    open(base + name, "w", encoding="utf-8").write(text)
print("written", sorted(cache))
print("fails", fails)
