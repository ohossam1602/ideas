import sys, os
sys.stdout.reconfigure(encoding="utf-8")
B = r"D:/Omar Games/games/055-neighbours-from-hell/"

def rep(name, old, new, count=1):
    p = B + name
    t = open(p, encoding="utf-8", newline="").read()
    if t.count(old) != count:
        print("NOT", name, t.count(old), old[:70]); return
    open(p, "w", encoding="utf-8", newline="").write(t.replace(old, new)); print("ok", name, old[:40])

f00, f01, f02, f03 = "00-overview.md", "01-gameplay.md", "02-content.md", "03-progression-and-economy.md"
f04, f05, f06, f07 = "04-art-and-look.md", "05-story-and-characters.md", "06-sound-and-music.md", "07-controls-and-interface.md"
f08, f09, f10, f11 = "08-what-players-liked.md", "09-what-players-disliked.md", "10-similar-games.md", "11-how-ours-could-be-better.md"

rep(f00, "The lead's facts are right. One thing to add: the remaster is not", "The remaster is not")
rep(f00, "composers Wolfgang Tockner and Robbie Ost |",
    "composers Wolfgang Tockner and Robbie Ost. A credits listing adds Noah Falstein (design consulting) and Erik Simon (head of development) (search summary of MobyGames, page not opened) |")

rep(f01, "what the hell is some casino doing in the medicine cabinet?!", "what the hell is a casino doing in the medicine cabinet?!")
rep(f09, "a player complained of \"a casino in the medicine cabinet?!\" (RC63, translated).",
    "a player asked \"what the hell is a casino doing in the medicine cabinet?!\" (RC63, translated).")

rep(f02, "8+10+8+9) | 92 coins",
    "8+10+8+9; seen on screen for every part 1 episode except 4 and 5, which come from the guides) | 92 coins")
rep(f02, "- **Find:** saw (chest), laxative (medicine box), toilet roll (holder), egg.\n",
    "- **Find:** saw (chest), laxative (medicine box), toilet roll (holder), egg; a WorthPlaying reviewer also takes soap (by the sink) and a marker (chest).\n")
rep(f02, "antenna; egg. Both guides describe these five actions, but the counter shows 0/6 and, at full marks, 6/6 (`100-episode-title-card.jpg`, `108-full-marks-with-broken-armchair.jpg`); the sixth is probably the missing toilet paper itself (guess: a WorthPlaying reviewer writes that the neighbour is upset to find it gone).",
    "antenna; egg; and one more. Both guides give these five actions, but the counter shows 0/6 and, at full marks, 6/6 (`100-episode-title-card.jpg`, `108-full-marks-with-broken-armchair.jpg`). The WorthPlaying reviewer also lays soap on the bathroom floor, draws on the mother's portrait and sees the neighbour upset that the paper roll is gone; which of these three the counter counts is not settled (guess: the soap or the portrait).")
rep(f02, "- **Remaster:** four seasons (the house in two, the holiday in two) and a final episode. Laundry Day, One Little Piggy and Night Of The Hunter came back with patch 1.0.5; the training missions did not. Some pranks changed: candles became fireworks, a sandal can land on the grill, the first episode has no showering woman.\n",
    "- **Remaster:** four seasons, the house mostly in 1 and 2 and the holiday in 3 and 4 (GameSpew), and a final episode. Laundry Day, One Little Piggy and Night Of The Hunter came back with patch 1.0.5; the training missions did not. Some pranks changed: candles became fireworks, a sandal can land on the grill, the first episode has no showering woman.\n")
rep(f02, "- **Console version:** 24 episodes and 2 bonus ones, house levels with the mother as a guest, different pranks. Names of the levels: not found (RetroAchievements, MobyGames and GameSpot refused).",
    "- **Console version:** 24 episodes and 2 bonus ones, house levels with the mother as a guest, different pranks. GameCube standard mode: season 1 has 26 pranks (20 needed), season 2 34, season 3 40 (search summary of RetroAchievements, page not opened). Level names: only Peeping, Do It Yourself, Barbecue, Finale and PicnicBoat (search summary of speedrun.com, page not opened); RetroAchievements, MobyGames and GameSpot refused.")
rep(f02, "- **Phone versions of the originals:** 14 episodes each (App Store).\n",
    "- **Phone versions of the originals:** 14 episodes each (App Store).\n\n"
    "**The remaster's seasons at launch** (25 episodes; from a player's Chinese Steam guide of 16 October 2020, titles matched to the English names by us; inside a season the order is free):\n\n"
    "| Season | Episodes |\n|---|---|\n"
    "| 1 | First Trick, TV Afternoon, Birthday Surprises, Bath Time, The Old Spoilsport, The Apple Pie |\n"
    "| 2 | Fitness Frenzy, Do It Yourself, All Aboard, Barbecue Time, A Sunny Morning, Art For Mum's Sake |\n"
    "| 3 | Covert Advance, The Cabin Is Occupied, For Whom The Gong Sounds, Mummy's Darling, Every Shot A Hit, Ping-Pong Fucius |\n"
    "| 4 | Above The Clouds, Burning With Ambition, The Enlightenment, Eat And Be Eaten, Action!, Neighbour Over Board! |\n"
    "| Final | Don't Panic! |\n\n"
    "Where patch 1.0.5 put the three returned episodes: not found.\n")
rep(f02, "Nothing known is missing for part 1 and 2 on PC. Missing: names and pranks of the console levels, the DS level list, the exact number of pranks needed in 22 of the 28 remaster levels.",
    "Open for part 1 on PC: which action is the sixth counted trick of TV Afternoon, and on-screen counts for episodes 4 and 5. Missing for the other versions: most names and all pranks of the console levels, the DS level list, the exact number of pranks needed in 22 of the 28 remaster levels.")
rep(f02, "\"super fish food\", a lullaby music box", "super fish food, a lullaby music box")

rep(f03, "not found; reviews speak of a few dollars or \"50 cents\" in a sale", "not found; one player calls it pennies in a sale (P300, translated)")

rep(f05, "- **Name:** on PC only \"the neighbour\". A press text of April 2003 called him Joe (WorthPlaying), while TV Tropes gives that name to Woody's TV producer friend; the console version calls him Mr. Rottweiler.",
    "- **Name:** the walkthroughs call him simply the neighbour. A press text of April 2003 called him Joe (WorthPlaying), while TV Tropes gives that name to Woody's TV producer friend. The console version and the remaster call him Mr. Rottweiler, a name that a Ukrainian fan translation of part 1 uses too (`110-hint-bubble-for-an-item.jpg`).")
rep(f05, "Players from China: \"insult\" (N48, RB59, RB88 in short)", "Players from China took the speech as an insult (N48, RB59, RB88)")

rep(f06, "added \"sneak music switching\" and different variants. That a patch no", "added \"sneak music toggling\" and more background music variations. That a patch no") if False else None
rep(f06, "brought back \"sneak music switching\" and different variants.", "brought back more background music variations and \"sneak music toggling\".")
rep(f06, "the curses are \"very refined\", jokes a Russian player,", "the curses are very refined, jokes a Russian player,")
rep(f06, "gets \"10 of 10\" from a Russian player (P213).", "gets \"10 of 10\" (translated) from a Russian player (P213).")
rep(f06, "and a switch \"audience off\".", "and a switch that turns the audience off.")
rep(f06, "a very small \"plop\" get the same laugh.", "a very small plop get the same laugh.")

rep(f07, "button \"four arrows\"", "button with four arrows")
rep(f07, "rating, and \"+3 %\" when a bonus comes", "rating, and +3 % when a bonus comes")
rep(f07, "N66 calls it \"too large\".", "N66 calls it \"too large\" (translated).")
rep(f07, "lives beside Woody's face, \"WOODY KAMERA\".", "lives beside Woody's face, \"WOODY KAMERA\" (`050-china-beach-wrong.jpg`).") if False else None

rep(f08, "a soft laugh says \"trap set\", a loud one \"it worked\".", "a soft laugh says that the trap is set, a loud one that it worked.")
rep(f08, "(codes R, RB, RC = negative, RP, RH = positive)",
    "(codes R, RB, RC = negative, RP = positive, RH = the 100 most helpful English ones, 86 positive and 14 negative)")
rep(f09, "jokes about \"rednecks\" and China", "jokes about rednecks and China")

rep(f10, "\"Our judgement\" lines are the writer's own comparison and are not from a source.",
    "Lines marked Our judgement are the writer's own comparison and are not from a source.")
rep(f10, "choose a small \"toolbox\" before a level", "choose a small toolbox before a level")
rep(f10, "(Wikipedia pages and Metacritic read 2026-12-25, Steam US store 2026-12-25; English review ratings)",
    "(Wikipedia pages, Metacritic, the Steam US store and the App Store, read 2026-12-25; Steam review ratings as the store pages showed them)")
rep(f10, "- **Scary Teacher 3D** (mobile prank game): not checked.\n",
    "- **Scary Teacher 3D** (GenITeam, phones; its store text calls it a game of 2017): you scare a cruel teacher who has moved in next door with pranks and freed pets, inside a time limit and without being caught, in a house of 15 rooms. Free with purchases and subscriptions from 4.99 USD a week; 4.6 of 5 from about 477,000 US ratings, rated 13+ (App Store, 2026-12-25). Our judgement: the closest mobile heir of the idea, and a warning about weekly subscriptions.\n")

rep(f11, "\"answers 09-3\" means the improvement answers point 3 of file 09.", "`answers 09-3` means the improvement answers point 3 of file 09.")
rep(f11, "the viewer rating stored for each level. Answers 09-10;", "the viewer rating stored for each level. Answers 09-6;")
rep("images/index.md", "five red rockets stand behind him.", "a cluster of red rockets with yellow stars stands behind him.")
