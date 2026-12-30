import sys
F={}
def rd(f):
    if f not in F: F[f]=open(f,encoding='utf-8').read()
    return F[f]
def rep(f,a,b,n=1):
    s=rd(f)
    if s.count(a)!=n: print('PROBLEM',f,s.count(a),a[:90]); return
    F[f]=s.replace(a,b)
# ---- 00
f='00-overview.md'
rep(f,"then live from own units and from what others share |","then live from own units, from what others share and from mods |")
# ---- 01
f='01-gameplay.md'
rep(f,"| Some levels allow only certain groups or units; some allow all | N106, P94, P553 |",
"""| Some levels and campaigns allow only certain groups or units, or a single unit; others allow all | limited: N106, P94, N653, P70, N511, N945; all open: P553, N558, N394, N672 |
| Own units in the campaigns: players disagree. In 2024 and 2026 one can put own units into an own group, add this group to the bar and play the campaigns again with it; a patch of December 2021 mended that groups could not be added during campaigns. In May 2022 and November 2023 two players say it doesn't work in most levels (guess: levels with a fixed choice of groups shut them out) | works: P668, P873, N888, P906, news 2021-12-13; doesn't: P402, P595 |""")
rep(f,"| Holding the right mouse button clears all units | news 2022-11-11 |",
"""| Holding the right mouse button clears all units | news 2022-11-11 |
| The battle starts with the start button or with the key that also ends it (Tab) | P223; news 2019-11-20; N5, N755 |""")
rep(f,"| Friends can be hit | swordsmen standing close hurt each other; a review asks for a switch to stop it |","| Friends can be hit | swordsmen standing close hurt each other; two reviews ask for a switch to stop it |")
rep(f,"news 2019-05-20, 2019-07-22; P76","news 2019-05-20, 2019-07-22, 2019-08-07, 2019-10-31; P76")
rep(f,"| Dead units get crosses for eyes | you see at once who still lives | P349, P705 |",
"""| Dead units get crosses for eyes | you see at once who still lives | P349, P705 |
| Units can fall through the ground (a fault) | the last enemy lies under the map, nobody can reach him, and the level must be started again; in a campaign without defeat everything is lost | N383, N550, N698, N719, P873 |

Spells, potions and gods among these rules are **not for ours**; the clean replacement for each stands in 02.""")
rep(f,"What players do with it:","""Limits: not every unit has an attack or a special move of its own to press (news 2019-05-20). P402 (May 2022) found that it "doesn't work for about half the units", because their mechanics fail in the player's hand, and that the game doesn't say so. Hits often don't count (N798), shots fall short (N921).

What players do with it:""")
rep(f,"- Hold one good fighter in front with healers behind (P705).","""- Hold one good fighter in front with healers behind (P705).
- Hide: on the Renaissance map put one unit on the roof beside the water, take it over and keep still; the enemies die by themselves (P197, translated).""")
rep(f,"There is no choice of difficulty; no review or news post names one. How hard it is depends on the level and on chance.",
"There is no switch for difficulty in the reviews or news. P15 and P44 speak in April 2019 of \"three different difficulties\"; most likely they mean the first three campaigns, The Introduction, The Adventure and The Challenge (guess). How hard it is depends on the level and on chance.")
rep(f,"A \"Blind Mode\" rule exists (news 2021-10-22); how it hides the armies was not found.",
"A \"Blind Mode\" exists as a rule that either player can switch on; changes of the battle settings must be accepted by the other (news 2021-10-22). How it hides the armies was not found, and the complaints about open building go on after it (N762, N924).")
rep(f,"- No own units, even with friends","""- Joining: the host opens a battle and invites over Steam. For some the invitation ends in "creation failed" or a broken connection (N468, N893, translated); N458 missed a button to add a friend. P366 lists Steam's Remote Play Together, so a friend can also join the local mode from afar (the last part is a guess).
- No own units, even with friends""")
rep(f,"There is no playing together against the computer; several players wish for it (N533, P154).",
"""There is no playing together against the computer; N485, N533, P65 and P154 wish for it.

**Twitch:** version 1.0 brought a link to the streaming service Twitch, on PC only (news 2020-07-08, 2021-04-01). What viewers can do with it: not found.""")
# ---- 02
f='02-content.md'
rep(f,"""About 110 units are named below, so at least 30 are missing by name.

A star (*) means: the unit is proven, but its group is our guess from the picture, the period or the patch in which it came.""",
"""110 units are named or described below, so 29 are missing.

A star (*) means: the unit is proven, but its group is our guess from the picture, the period or the patch in which it came. This holds for the tables "Secret" and "Good and Evil" too.""")
rep(f,"| Map Creator | make an own map | news 2022-11-03 |","""| Map Creator | make an own map | news 2022-11-03 |
| Twitch integration | came with 1.0, PC only; what it does: not found | news 2020-07-08, 2021-04-01 |""")
rep(f,"100 gold by P393 | news 2020-08-28; P393 |","100 gold by P393 | news 2020-08-24, 2020-08-28; P393 |")
rep(f,"| Good | Divine Arbiter (shoots beams; could not be hurt while shooting until a patch), Chronomancer (time), a fighter with a shining broad glaive (translated from Chinese) |",
"| Good | Divine Arbiter * (shoots beams; could not be hurt while shooting until a patch), Chronomancer * (time), a fighter with a shining broad glaive * (translated from Chinese) |")
rep(f,"| Evil | Tempest Lich (makes a storm), Void Monarch (3,000 gold, grows into a new form after eight attacks), Shadow or Void Walker (jumps through space), a fighter with the infernal whip |",
"| Evil | Void Monarch (\"evil faction\", N252; 3,000 gold, grows into a new form after eight attacks), Tempest Lich * (makes a storm), Shadow or Void Walker * (jumps through space), a fighter with the infernal whip * |")
rep(f,"""P389 counts 54, P817 counts 55. A search title of a guide says 27 (older, search 2026-12-30). Proven names:""",
"""P389 counts 54, P817 counts 55. A search title of a guide says 27 (older, search 2026-12-30). They stand together under one tab, but each follows one of the groups: the Cheerleader is a tribal unit, the Shouter a viking (P144). The found units; without a star are those that a source calls secret:""")
for a in ["Ballooner","Artemis","Shogun","Sensei","Taekwondo","Teacher","Fan Bearer","Jester","Red Jade","Cavalry","Blackbeard","Clams","Mace Spinner","Six-shooter unit","Ice Giant","Tree Giant","Present Elf","Banshee"]:
    rep(f,f"\n| {a} |",f"\n| {a} * |")
rep(f,"| Raptor, Raptor Rider |","| Raptor *, Raptor Rider * |")
rep(f,"| many arrows at once, 5,500 gold | news 2019-04-24 |","| many arrows at once, 5,500 gold. The name of a goddess: **not for ours**, instead a huntress with a bundle of arrows | news 2019-04-24 |")
rep(f,"| bow or axe figure of the north (what exactly: not found) | news 2019-08-07 |","| bow or axe figure of the north (what exactly: not found). The name of a god: **not for ours**, instead a ski hunter | news 2019-08-07, 2019-11-22 |")
rep(f,"| quick crossbow, walks backwards | news 2019-08-07 |","| quick crossbow, walks backwards | news 2019-08-07, 2019-11-22 |")
rep(f,"its group is a guess |","its group is a guess |")
rep(f,"""Hidden parts: P817 found three hidden maps, each with its campaign; P322 found three maps and two campaigns. Which ones they mean is not said; Legacy, Good and Evil fit (guess), because P450 lists these as "unlockable".""",
"""**Hidden parts.** What the reviews say, put side by side:

| Who | What he found |
|---|---|
| P322 (2021) | three hidden maps, "with them two new campaigns" (translated); later, when all hidden units on the Legacy page were found, one more campaign |
| P817 (2025) | three hidden maps, which brought new campaigns with them; he counts three |
| P148 (2021) | "2-3 hidden maps" and two new groups with the update of April 2021 |
| P799 (2025) | a hidden map that one opens; he forgot how |
| N231 (2021) | a snow globe that opens an extra map |
| P578 (2023) | 11 campaigns, two of them secret |
| P450 (2022) | Legacy, Good, Evil and Secret are "unlockable" |

It fits together like this (guess): the three hidden maps are the winter farm, Good and Evil; the two campaigns that come with them are Good and Evil; Legacy opens through its 16 units. Which object opens Good and which Evil: not found.""")
rep(f,"among them Tesla, Stasis, Plasma Shot and Pulse Cannon","among them Tesla, Stasis, Plasma Shot and Pulse Cannon")
rep(f,"body (wobbler, halfling size, skeleton and others)","body (wobbler, halfling size, skeleton, one called Stiffy and others)")
rep(f,"picture `015-unit-creator-base.jpg`; P384, P926 |","picture `015-unit-creator-base.jpg`; news 2021-02-12; P384, P926 |")
rep(f,"## BUG DLC\n","""### Mods from outside the game

Besides the workshop there are mods that change the game itself. They don't come from the makers.

| Point | What players say |
|---|---|
| Way in | extra programs must be installed first; P817 (2025) names BepInExPack, SLMACore and TGCore. N441 calls this very inconvenient, N819 too hard, N698 gave up |
| What they add | new weapons and mechanics (N441); P817 recommends AnimalKingdom, HiddenUnits (with an Egyptian map) and Holiday |
| The makers' view | not punished; P223 says that they support it (2020, translated) |
| Danger | own units built with parts of a mod break or vanish when the mod is gone (N796, P661); many faults come with them (P661) |
| How alive | very active at the end of 2025 (P859); for N765 the game lives only on mods now, P875 played 200 more hours with them (both translated) |

## BUG DLC
""")
rep(f,"Eleven \"bugs\" to switch on, a joke of 1 April 2020 (news 2020-04-01).","Eleven \"bugs\" to switch on, a joke of 1 April 2020 (news 2020-04-01). How: load the add-on, start a battle, press Esc and open the fifth page of the settings (P128, translated). Achievements still count while the developer tools are on (P662), and N698 used what he calls the game's own cheats, probably these tools (guess), to get past a level.")
rep(f,"## Old things that are gone\n\nThe closed alpha","""## The Hero Unit, planned and never built

One special unit for each battle that you steer for as long as it lives. You would dress it with all parts of the Unit Creator, choose among a few hero weapons, and strike from the left, right, above or below, with more freedom of movement than in the usual taking over (news 2020-02-27). In June 2020 the makers put it off until after the release, because they wanted to do more with it (news 2020-06-10); in March 2022 they gave it up, since new features were no longer possible in the tangled project (news 2022-03-14). N8, N110 and N800 miss it. The idea is free for a studio that builds steering first and the battle around it.

## Old things that are gone, and what can still be had

The makers gave out the closed alpha (with the neon group) and the pre-alpha of 2016 again in March 2018 (news 2018-03-13). In July 2026 they say that the pre-alpha and the open alpha can still be loaded from their own site (news 2026-07-10). A build of 2017 with the older body system 2.0 lies in their free collection Landfall Archives (news 2023-03-31; P799). N14, N42 and N143 advise to take the free alpha instead of the game.

The closed alpha""")
rep(f,"and politicians as units (P60, P728). Players still ask for them in 2025 (N814, P910).",
"""and politicians as units (P60, P728). Also gone:

| Thing | Source |
|---|---|
| the peasant, almost free, who only rubs against people until they die; crowds of him won many maps | N42, P60 |
| swordsmen and musketeers with lasers (closed alpha) | P110 (translated) |
| a finished science fiction group | N28 |
| a future cannon | N440 (translated) |
| a mirror shield, and hands that carry off a mammoth with balloons (shown in films) | N8 |
| a map with a pyramid and a hole into which even the Dark Peasant fell | P728 (translated) |

Players still ask for the old units in 2025 (N814, P910).""")
# ---- 03
f='03-progression-and-economy.md'
rep(f,"| Own unit | the maker sets the price | P223 |","| Own unit | the maker sets the price, however low. A godlike unit for 30 points beats every campaign, so the achievements for no defeat lose their worth | P223; P873; in the same sense N888 |")
rep(f,"| Good, Evil | also counted as \"unlockable\" | P450; how: not found |","| Good, Evil | also counted as \"unlockable\" (P450): find their hidden maps, the campaigns come with them (P322, P817; that these maps are Good and Evil is a guess). Which object opens them: not found | P322, P450, P817 |")
rep(f,"| Other | other platforms, a phone version, plush toys and clothes (news 2022-04-15, 2023-07-07) |","| Other | other platforms, a phone version ported and published by XD (news 2022-07-23), plush toys and clothes (news 2022-04-15, 2023-07-07), a boxed collector's edition for Switch with booklet and trading cards, 4,000 copies (news 2023-07-07) |")
rep(f,"- The price rose with 1.0 while many felt no difference (N94, N939).","- The price rose with 1.0; N94, N111, N939 and P252 name it, two of them because they saw nothing new for it (N94, N111).")
rep(f,"- Gold that is left over could count:","- Own figures with free prices belong in the sandbox. Where they enter a riddle level, the level is no riddle any more (P873): let them in, but mark such a win differently.\n- Gold that is left over could count:")
# ---- 05
f='05-story-and-characters.md'
rep(f,"**Not for ours:** Zeus and Thor (gods),","**Not for ours:** Zeus, Thor, Artemis and Ullr (gods),")
# ---- 07
f='07-controls-and-interface.md'
rep(f,"| Tab, then 1 to 5 | with BUG DLC | developer tools | P128 |","| Tab, then 1 to 5 | with BUG DLC | developer tools | P128 |\n| Ctrl with left click | Unit Creator (guess) | a fault: the screen turns green and stays so | N965 (translated) |")
rep(f,"| Phone | based on the full game, one price, online play, own content promised | P705; news 2025-06-24, 2025-08-07 |",
"""| Phone ("TABS Pocket Edition") | ported and published by XD, planned as a pay-once edition with as much of the Steam version as possible (news 2022-07-23); online play; own content was promised for the start (news 2025-06-24). In China 18 yuan, far fewer functions than on PC, effects "two different worlds"; its player-against-player circle is the one part of the community he calls unfriendly (P968, August 2026, translated). N781 on the other hand finds that it beats the PC version throughout (March 2025, translated) | news 2022-07-23, 2025-06-24, 2025-08-07; P705, P968, N781 |
| Xbox, controller on PC | since a patch of August 2023 the keyboard no longer steers both players in local play | news 2023-08-22 |""")
rep(f,"| Workshop | filters and tags | P389 |","| Workshop | filters and tags; mods from outside need extra programs (see 02) | P389, P817 |")
rep(f,"4. No fast forward for the slow end of a battle (N18, N854).","4. No fast forward for the slow end of a battle (N18, N854; only P157 says otherwise, see 01).")
rep(f,"## What to take over","7. Leaving a unit you steer with F jumps into the next one (N713, translated).\n8. Leaving the settings can freeze the game (N692, N868, N905; 2024 to 2026).\n\n## What to take over")
# ---- 10
f='10-similar-games.md'
rep(f,"| Age of War | small browser game | N807 |","| Age of War | small browser game | N807 |\n| Epic Fantasy Battle Simulator (P581 writes only EFBS; the full name is a guess) | giant armies, realistic | P581 |")
# ---- 11
f='11-how-ours-could-be-better.md'
rep(f,"| Spells, liches, wizards, healing chants, gods as fighters, potions | **not for ours**;","| Spells, liches, wizards, healing chants, gods as fighters, potions (N407 lost interest because the game became \"too fantasy with too much magic\") | **not for ours**;")
rep(f,"| Tobacco, saloon and playing-card signs,","| Tobacco and saloon signs (picture `005-wild-west-duel.jpg`), the ace of spades on helmets (picture `012-player-made-soldiers-in-snow.jpg`),")
rep(f,"**not for ours**; a tea house, a hat shop, and","**not for ours**; a tea house, a hat shop, a clover leaf on the helmet, and")
rep(f,"After each change of a figure all levels are tested anew.","After each change of a figure all levels are tested anew. Own figures may join, but such a win gets its own sign, because free prices break every riddle (P873).")
rep(f,"## On phones","""### 20. Steering that is worth it

Answers 09-13 and 09-12. One hero for each battle who stays in the player's hand as long as he stands, made for steering: strikes from four sides, sure feet, hits that count. The makers of TABS planned such a Hero Unit and gave it up (see 02). Figures that can't be steered show it before you choose them.

### 21. No wall of legal text

Answers 09-21. Three plain sentences at the start, no consent for data that the game doesn't need, and a promise that what was bought stays playable without a net.

## On phones""")
for k,v in F.items(): open(k,'w',encoding='utf-8').write(v)
