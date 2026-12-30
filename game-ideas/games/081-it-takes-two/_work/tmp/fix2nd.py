import sys
B='/home/user/gmwork/games/081-it-takes-two/'
F={}
def r(f,o,n,c=1):
    if f not in F: F[f]=open(B+f,encoding='utf-8').read()
    k=F[f].count(o)
    if k!=c: print('!!',f,k,'x',o[:90]); return
    F[f]=F[f].replace(o,n)

# 00
r('00-overview.md','| Players | 2, never 1, never 3; on one screen or online | store text; P4 |',
 '| Players | 2, never 1, never 3 by the rules; on one screen or online. A few played both dolls alone with two devices (see `01`, section 10) | store text; P4 |')
# 01
f='01-gameplay.md'
r(f,"| E on the keyboard, Y on the pad (picture 047) | N88, P8 |","| E on the keyboard, Y on the pad (picture 047) | N88, P8; N950 (Y) |")
r(f,"clock on Cody's back in 023, 050 |","clock on Cody's back in 023, 050. P280 calls the two tools a clock and a wrist watch; in 050 May wears a dark case with lit blue figures on her back, so the watch is most likely hers (guess) |")
r(f,"as in the last phase on the rope slide (P185).\n","as in the last phase on the rope slide (P185). Even bosses on flat ground ask for much jumping (P786).\n")
r(f,"not meant; some did it: P164, P295, P402, P656, P680 to the end with two pads; P17, P46, P786, P874 gave up or call it very hard",
 "not meant; some did it: P164, P295 (keyboard with mouse plus a pad) and P402 to the end, P680 (two pads) for the last achievements. P46 and P786 gave up, P874 calls it a bit hard, P17 only lonely. P656 did not play alone, but needed four friends one after the other")
# 02
f='02-content.md'
r(f,"king and queen in the dungeon, Queen Cutie (end)","king and queen in the dungeon (chess figures, title only), Queen Cutie (end)")
r(f,"Named by players: Hopscotch (P753), Pirates Ahoy (N42, N420), The Greatest Show","Named by players: Pillow Fort (P255), Hopscotch (P753), \"ships ahoy\" (N420), The Greatest Show")
r(f,"not described; at the start he throws both into the air (P42)","not described; early in the game the vacuum flings the pair into the air like in a film (P42 does not say whether in the fight or in the suction pipe)")
r(f,"no source names the place) | 001; name: title only |","no source names the place) | 001; name: P255, P328 (\"pillow\" level), guide title |")
r(f,"| Pirates Ahoy | bath castle, barrel boat |","| \"Ships ahoy\" (N420), the pirate part | bath castle, barrel boat |")
r(f,"pairs quarrel about left and right | N42, N181, N188, N420, P759 |","pairs quarrel about left and right | N42, N181, N188, N420, P759; P244 (\"pirate ship\", translated: it can slip through walls, a fault) |")
r(f,"| Prison of the castle | not described; probably where they wake after that death (guess) | break out | – | N47, P280 |",
 "| Prison of the castle | look not described. The pair gets into the castle, is thrown in jail, breaks out and kills the guards in the way, all before Cutie (N126); P280 names the prison only after her | break out | – | N126, P280 |")
r(f,"| **Boss: king and queen** | in the dungeon part (place from the guide's title list, not sure) | – | – | P67; title only |",
 "| **Boss: king and queen** | two chess figures (address of a guide, title only); in the dungeon part (place from the guide's title list, not sure) | – | – | P67; title only |")
r(f,"rolling balls that have to be jumped over (P197; N891 curses a ball near the end, place not named)",
 "a part on rolling balls, where rolling aside kills and only jumping helps (P197; P82 also names jumping on balls and pushing one together; N891 curses a ball near the end; place never named)")
r(f,"- A small enemy of the tower can die in the same second as the players: then the game hangs (P244).",
 "- The clock tower has a small boss (P244; perhaps the clockwork bull, guess); when it dies in the same second as the players, the game hangs.")
r(f,"Snail race (P15, P82, P132; none of them names the place, the garden is a guess).",
 "Snail race, in which each rides on a snail (P231; also P15, P82, P132; none of them names the place, the garden is a guess).")
r(f,"| Snail race | garden (guess) | – | P15, P82, P132, P231 |","| Snail race | garden (guess) | each rides on a snail (P231) | P15, P82, P132, P231 |")
r(f,"throws the pair into the air at the start (P42); beats with its hoses and spits out grenades;","beats with its hoses and spits out grenades (N566);")
r(f,"N566, P42, P87, N112, N170, P16, P76","N566, P87, N112, N170, P16, P76")
r(f,"| King and queen | 3 | not found: no review in any language describes it |","| King and queen | 3 | they are chess figures (address of a guide, title only); how they fight: not found, no review in any language describes it |")
r(f,"no review in any language describes the fight | it lies wrecked before","no review in any language describes the fight; perhaps it is the \"small boss\" of the clock tower in P244 (guess) | it lies wrecked before")
r(f,"perhaps the test jar (028), which has a button with a flash (guess).","most likely the test jar (028), which has a button with a flash; N238 too calls the jar a \"torture minigame\".")
r(f,"| – | Cody covers the running May with the cymbal (N509, last music part) | N609, P82, P4 |",
 "| – | Cody covers the running May with the cymbal (N509, last music part); a part with \"heavenly instruments\" (P598, translated) is the most atmospheric one for that player, probably here or near (guess, place not said) | N609, P82, P4, P598 |")
# 03
f='03-progression-and-economy.md'
r(f,"no paid extras in the game, no ads inside the game, no season pass, no boxes | store page, news; some players dislike advertisements of the EA launcher (before 2024) |",
 "no paid extras in the game, no season pass, no boxes, no ads for other goods (but one player saw advertisements for another game inside the game in January 2025, N653) | store page, news; N653. Before 2024 one player was annoyed by advertisements of EA's own program on the desktop (N449) |")
# 04
f='04-art-and-look.md'
r(f,"P502: can't be changed)","P502: can't be changed; only N584 says that the sides change all the time)")
r(f,"(N22, N77, N617, N985, P975)","(N44, N77, N617, N985, P833, P975)")
r(f,"magnet (017), clock (050),","magnet (017), clock and her case with lit blue figures (050),")
# 05
f='05-story-and-characters.md'
r(f,"(P67 does not say where; that it belongs here is a guess)","(P67 names no place and prints it directly before the talk at the stage, step 14; that it belongs here is a guess from the theme)")
r(f,"1. After the prison of the castle and a fight with the guards the parents reach the top (N47, N126).","1. After the prison of the castle (N126; P280 names it only after Cutie) and a fight with the guards the parents reach the top (N47, N126).")
r(f,"The players must press a key again and again to drag her to the edge; an ear is torn off (N43, N71, N82, N126).",
 "The players must press a key again and again to drag her to the edge (N82, N88, N944). One ear gets pinned to the ground by a needle and is torn off as they pull on (N71; N293 saw it pinned, N126 and N170 torn off).")
r(f,"(N103, N677, N774)","(N103, P677, N774)")
# 06
f='06-sound-and-music.md'
r(f,"contain a word for music or sound (keyword hits; about 90 of the 110 places were read)","contain a common word for music (\"music\", \"soundtrack\" and their forms in other languages; keyword hits; about 90 of the 110 places were read; with BGM, OST and \"trilha sonora\" it would be 107 and 17)")
r(f,"- Composers: not found in the saved sources.","- Composers: not found in the saved sources. One search result names Kristofer Eng and Gustaf Grefberg with the title \"Unfreezing a Town with Story and Transitions\" (blog.audiokinetic.com, title only). That it is about the snow town of this game and that the two wrote its music is a guess.")
r(f,"(N262, N266, P281, P290; before 2024)","(N262, N266, P281; all November 2022)")
# 07
f='07-controls-and-interface.md'
r(f,"Y at the rocket on the tower (047) | N43, N88, P8 |","Y at the rocket on the tower (047) and in the elephant scene (N950) | N43, N88, P8, N950 |")
r(f,"| verified; needs two pads for two at one Deck | Steam news 2024-05-29; P655, N454 |","| verified since 29 May 2024; plays well with the Deck's own controls (P655); two at one Deck probably need two pads (guess). In December 2023, before that, two Decks got no common game running (N454) | Steam news 2024-05-29; P655, N454 |")
r(f,"May left, Cody right (P502, N489).","May left, Cody right (P502, N489; only N584 says that the sides change all the time).")
r(f,"N22, N77, N985, P833, P975","N44, N77, N617, N985, P833, P975")
r(f,"| Safe mode for spiders and insects | phobia | N150, N607, N956, N957, P391 |","| Safe mode for spiders and insects, for clusters of holes and deep water | phobia | N22 (holes, the deep), N607 (worms, holes, the deep), N150, N956, N957, P391 |")
# 09
f='09-what-players-disliked.md'
r(f,"(N103, N677); it comes","(N103, P677); it comes")
r(f,"the divided and swaying picture; realistic insects.","the divided and swaying picture; realistic insects; for a few also clusters of holes and deep water (N22, N607).")
r(f,"| Prologue, after the toolbox | crash | N116, N5 |","| Boss fight of the prologue (N116); after the toolbox (N5, N689) | crash again and again | N116, N5, N689 |")
r(f,"bridge shakes and doesn't rise; tower enemy dies together with the players | N560, P244 |","bridge shakes and doesn't rise (N560) | N560 |\n| Clock tower | the small boss of the tower dies in the same second as the players, then nothing goes on | P244 |")
r(f,"| King and queen | a player who died","| King and queen (chess figures, title only) | a player who died")
# 10
f='10-similar-games.md'
r(f,"named most often as the only equal (P94, P187, P237, P542, P584) and as the better one (N58, N811, N953, N973).","named as its equal (P94, P187, P237, P542; P584 beside A Way Out and We Were Here) and as the better one (N58, N811, N973).")
r(f,"one can also play alone by changing the figure (P125, P416, P968).","one can also play alone (P125), by changing the figure (P968, from a list in that review made with ChatGPT). P416 names it as alike.")
r(f,"for each figure (N643, N760, P968).","for each figure (N643, N760; also in the ChatGPT list in P968).")
r(f,"friends, laughter (P70, P968).","friends, laughter (P70; also in the ChatGPT list in P968).")
r(f,"yes (general knowledge) | yes (P968) |","yes (general knowledge) | yes (P125) |")
# 12
f='12-sources.md'
r(f,"Eighteen web searches were made (twelve while writing, three in the check, three in the first repair)","Twenty-one web searches were made (twelve while writing, six in the two checks, three in the first repair)")
r(f,"| Joy is a flower boss |","| Joy is a flower boss |\n| https://twinfinite.net/guides/it-takes-two-chess-king-queen-boss-beat/ (seen in check 2) | king and queen are a chess boss |\n| blog.audiokinetic.com (address not kept; seen in check 2) | \"Unfreezing a Town with Story and Transitions\", Kristofer Eng and Gustaf Grefberg: probably about the sound of the snow town (guess) |")
r(f,"| Team size, composers, voice actors |","| Team size, composers (two names as a guess in `06`), voice actors |")
r(f,"| P831 as a source |","| When the prison comes | N126 before Cutie, P280 after her | both told, `02` chapter 3 |\n| Sides of the screen | N584: they change all the time | May left, Cody right (all split pictures, P502) |\n| Ads inside the game | N653 saw some for another game in January 2025; nobody else says so | told as one voice, `03` section 5 |\n| P831 as a source |")
# pictures
for f in ('images/index.md','_work/keep.txt'):
    r(f,'Minigame in the shed (title in Portuguese "Esmaga-Cody")','Minigame, probably in the shed (guess; title in Portuguese "Esmaga-Cody")')
    r(f,'Cody with a round clock on his back and May look at it. (The word "stone" in the file name is an older mistake.)','Cody with a round clock on his back and May with a dark case with lit blue figures on hers look at it.')
    r(f,'(N22, P975)','(N44, N617, P975)')
    r(f,'May carries nothing, Cody has a round device on his back.','May has a dark case strapped to her back, Cody a round device.')
r('_work/keep.txt','| broken-stone-bull |','| broken-brass-bull |')
for f,t in F.items(): open(B+f,'w',encoding='utf-8').write(t)
print('files',len(F))
