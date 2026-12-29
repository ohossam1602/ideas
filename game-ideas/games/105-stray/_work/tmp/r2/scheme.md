# Coding scheme, Stray (105), read 2026-12-26 to 2026-12-28
Every review read in full from raw.jsonl; one code per matter raised, whatever the thumb. A code needs the reviewer to say it, not to hint at it. Jokes (meow, cat faces, "I am a cat now") get j and count as nothing.
N1 to N409 were coded in a first sitting whose list of codes was not saved; the meanings below were won back by laying N1 to N60 whole and about 70 further reviews beside their codes. They fitted; single codes were mended.
Reviews without a number (one word or a sign): M1 (negative), MP1 (positive), counted apart.
## Complaints (points of 09)
ju the cat jumps only where a prompt shows, no free jumping or climbing | in things and people hardly react, touching only at fixed places | sk the cat is only a skin, could be any animal or person, one doesn't feel like a cat | bt robots, B-12 and errands push the cat aside, "not a game about a cat" | oc no other cats to meet
li one fixed path, corridor, scripted | hb few open areas, too small, no way back to earlier places
ga hardly any game in it, shallow play, walking simulator (as a reproach) | bo boring, sleepy, dropped out of boredom | rp the same again and again | fe errands, carrying things from A to B | pz puzzles too easy, dull or senseless | ea too easy, no challenge | me abilities brought in once and dropped | gu light weapon (Defluxor): out of place, taken away again, clumsy
sh too short | pr too dear, only in a sale | re no reason to play again | rw collecting brings nothing, tiresome | ac achievements annoying
st story thin, cheap, confused | ch people flat, all say the same line | en ending abrupt, unsatisfying | fa the cat's family isn't shown again | vo no spoken voices, much reading | dw strong start, then downhill, parts don't fit together | lg illogical
lo lost: no map, no marker, things hard to find | sl slow, waiting, following, scenes
zu chases and swarms of Zurks too hard, unfair, tiresome | sn stealth part bad or tiresome | cd the cat's dying or suffering is hard to bear | ho disgusting, frightening (sewer, eyes, holes), no warning | dk gloomy, oppressive
co controls clumsy, mouse and keys, pad needed | cam camera | ms motion sickness, headache | dx fingers, age or handicap: keys too quick | op option missing (skip, difficulty, field of view, keys, speed) | ax pad features missing on PC | ui menus, display | cu no other coats
bu bug, stuck, fell out of the world | cr crash, black screen, won't start | pe stutter, low frame rate, bad optimisation | sa saving: no save by hand, far checkpoints, lost save
hy overrated, praised only for the cat | aw awards undeserved | lk look disliked (fur, cat's face, blur) | so sound or music disliked | tr translation, language missing | po politics | dv makers or publisher | xq other
## Praise (points of 08)
+c the cat: looks, moves, being a cat | +m meow, purr | +k cat's deeds: scratching, knocking down, sleeping, rubbing
+g look, city, light | +a atmosphere, mood | +u music, sound | +s story | +w the world, robot society, ideas | +r robots as people | +i idea, play from a cat's view
+x exploring, climbing around | +z puzzles | +h chases, tension | +t controls easy | +o runs well, also on Deck | +q calm, relaxing
j joke or sound only | 0 nothing usable, praise or blame without a matter
## Added for the rest and the positive reviews
+b B-12, friendship with it | +y moved, wept, bitter-sweet | +e ending good | +l length just right, not stretched | +p worth the price (+$ only in a sale) | +n for the family, children, partner, beginners | +d achievements, collecting, second run fun | +v variety of play, pace | +V small details, love of the makers | +G praise as a whole: best game, masterpiece, 10/10, must play | +L own cat: loved, lost, or reacts to the screen | +f gun or stealth part fun | wm wish for more, longer, a second part or add-on (no reproach) | sx short, said without reproach

## Added later: the parts of the bugs, and the tests
b1 picture in Seamus's flat, cat goes through the wall | b2 fall out of the world in Antvillage | b3 fall out of the world elsewhere | b4 stuck, blocked, a person or task does not go on | b5 light gun or another needed item dead | b6 mouse steering dead in chases, above all "Dead End" | b8 cured by a cap on the frame rate. b1 to b5 stand inside bu; b6 stands inside bu or co.
After the reading every point was tested with word lists in English, Chinese, Russian, Spanish, Portuguese, German, French, Japanese, Korean, Turkish, Polish and Ukrainian (`wt.py`): each review that held the words but not the code was looked at again. About 510 single codes were changed that way or when 08 and 09 were written; the state before is in `codes-neg.before-tests` and `codes-pos.before-tests`. "Too easy" and "short" said without blame count as ea and sh, whatever the thumb; praise of ease counts as +t or +z. A tick in a ready-made list ("Difficulty: Easy") is no complaint and counts as nothing.
Files: `09.tpl` and `08.tpl` are the texts with place-holders, `build.py` fills in figures and quotes and writes 09 and 08, `count.py` writes counts.md, `cmp.py` compares both. After changing a code: count.py, build.py, count.py, cmp.py. A change made by hand in 08 or 09 is lost when build.py runs again, so make it in the .tpl or don't run build.py any more.
