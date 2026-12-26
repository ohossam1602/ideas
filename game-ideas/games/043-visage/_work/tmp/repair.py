import io, sys

ROOT = r'D:\Omar Games\games\043-visage'
EDITS = {}

def e(f, old, new):
    EDITS.setdefault(f, []).append((old, new))

F = '00-overview.md'
e(F, r'''| Camera | First person, field of view fixed at 90 degrees | PCGW |''',
     r'''| Camera | First person; field of view 90 by default with no setting for it in the game, but it can be changed (Universal Unreal Engine 4 Console Unlocker, command `FOV X`, reset on closing; or a line in Engine.ini) | PCGW |''')
e(F, r'''| Languages | 21 text languages listed, voices in English only; Brazilian Portuguese and Latin American Spanish are advertised but really show the European versions | Steam; PCGW; PSX Brasil |''',
     r'''| Languages | 21 text languages listed (Brazilian Portuguese and Latin American Spanish among them), voices in English only. On PlayStation the Portuguese is European, not Brazilian (PSX Brasil). On PC the sources disagree: PCGW calls both "advertised but not available", player P301 says the game is localised into Brazilian Portuguese. Which Spanish appears instead: not found | Steam; PCGW; PSX Brasil; P301 |''')
e(F, r'''| Players | 9 to 15 typical (P345, P621),''', r'''| Players | 9 to 15 typical (P345 says about 9, N834 15),''')
e(F, r'''13 to 40 for everything (P920, N834, P243)''', r'''13 to 40 for everything (P920, P243)''')
e(F, r'''IGN 7.4,''', r'''IGN Italy 7.4,''')
e(F, r'''4. You cannot fight or hide; you can only look, listen, keep the light on, walk away, and die at once if something catches you.''',
     r'''4. You cannot fight or hide; you can only look, listen, keep the light on and walk away. A ghost that hunts you kills you if it catches you (a few scripted catches only carry you on).''')

F = '01-gameplay.md'
e(F, r'''pills act at once, a small gain (patch 1.004) | |''',
     r'''pills act at once. Patch 1.004 (Early Access, 2018) made it a small gain; Adventure Gamers says of the full game that pills bring you back to peak condition | |''')
e(F, r'''2. **Warning:** lamps flicker, music grinds and squeals (PSU), often a sound of their own: two howls for Dolores or George, crying for Lucy (P713). It comes some seconds before the ghost (P551), but not always: in Lucy's maze the music cue is often missing (N497).''',
     r'''2. **Warning:** lamps flicker, music grinds and squeals (PSU), and each ghost has a sound of its own (P551). In Lucy's chapter crying announces Lucy, and you can still run from her; two howls announce the "kidney-ripping demon" that controls her, which then strikes (P713, translated from Chinese; our guess: the doll-masked ghost with the knife fingers). The warning comes some seconds before the ghost (P551), but not always: in Lucy's maze the music cue is often missing (N497).''')
e(F, r'''3. **Hunt:** they walk or limp after you. You can only leave; run until the music dies away (AG). Doors don't stop them (N912).''',
     r'''3. **Hunt:** they walk or limp after you. Mostly you can only run until the music dies away (AG). A door helps only in some cases: shutting it on George in the study makes him vanish (SR, Guide C), and one player shakes Lucy off by running to a lit room and shutting the door (P569, translated). Another says every monster warps through doors and shutting one never helped (N912).''')
e(F, r'''4. **Caught = dead**, always, whatever your sanity was.''',
     r'''4. **Which catches kill:** a hunting ghost that catches you means instant death and a return to the last checkpoint (Wikipedia, JDR); the faceless patients kill on contact (AG, N368); at zero sanity the chapter's ghost appears and kills without a chance to run (AG). Exception: in some scripted encounters they "catch and supposedly kill you" only to move you to the next place (P250).''')
e(F, r'''5. **Nothing to learn by hearing or hiding:** they do not react to noise or crouching; the faceless crowd in the hospital even notices you in the dark because it is scripted (N284).''',
     r'''5. **No hiding places:** you do not dive into lockers or under beds (AG; also N284, N819). Whether ghosts react to noise: not found (Adventure Gamers, the other saved reviews and guides, and a word search of the reviews). Crouching gets you through the hospital crowd (N368, Guide A); that it hides you from other ghosts: not found. One player says the patients see him even in the dark and takes that for scripting (N284).''')
e(F, r'''Advice from players: start with Lucy because the camera explains the rules (N184), or with Rakan if you are easily scared (P302).''',
     r'''Advice from players: although Dolores' start is nearer, go upstairs and take Lucy's chapter first, because without the camera you get there Dolores' chapter is twice as hard (N184, translated from Korean; written in May 2020, when only these two chapters were out). Or start with Rakan if you are easily scared (P302).''')
e(F, r'''| Eye in the portrait | stare for seconds (SR) or poke it out (Guide A, B) |''',
     r'''| Eye in the portrait | stare for seconds (SR) or poke it out (Guide A, B) |
| Do doors stop a hunting ghost? | George in the study, yes (SR, Guide C); Lucy, yes from a lit room (P569); never, they warp through (N912) |
| Is a catch always death? | yes (Wikipedia, JDR); some scripted catches only move you on (P250) |
| How much does a pill give back? | a small gain (patch 1.004, Early Access 2018); back to peak condition (AG, full game) |''')

F = '02-content.md'
e(F, r'''| Phone calls from Rose | 3 found in the sources | texts not found word for word |''',
     r'''| Phone calls from Rose | 3 found in the sources | the first quoted in part (Wikipedia, see table 10); words of the second and third not found |''')
e(F, r'''| note | set clocks''', r'''| note, candle | set clocks''')
e(F, r'''turn portraits, shutters | baby monitor |''', r'''turn portraits, shutters, then put a lit candle on the middle holder (SR) | baby monitor |''')
e(F, r'''| each a small film set | not found as pictures |''',
     r'''| each a small film set | supermarket `100`, one of the Prison corridors `102`; laboratory, factory, canteen, well: not found as pictures |''')
e(F, r'''| black with one light | `086` to `090` |''', r'''| black with one light | `086` to `089`; the white tree is not pictured |''')
e(F, r'''closet between the bedrooms. Pages hang up''', r'''closet between the bedrooms. Two can be found at once; the last two appear only after Rose's second call (SR). Pages hang up''')
e(F, r'''| Hot chocolate | powder, milk, mug, microwave;''', r'''| Hot chocolate | first finish a chapter (PGT; Guide A: only between chapters); powder, milk, mug, microwave;''')
e(F, r'''| Flat 302 | finish all three chapters in one save: key on the bathroom tap,''',
     r'''| Flat 302 | finish all three chapters in one save (PGT, Guide B; Guide A instead fetches the key after picking up the Indifference tape): key on the bathroom tap,''')
e(F, r'''| Television and radio | an old film on the living room set, disturbing news on the radio (Gamefinity) |''',
     r'''| Television and radio | an old film on the living room set, disturbing news on the radio (Gamefinity) |

**Spoken lines on record** (the game's words as the Wikipedia article quotes them; short extracts). Rose's second and third calls are not quoted there; the Screen Rant comic guide only describes them: she rambles about television, then taunts Dwayne and promises a visit.

| Who | Line |
|---|---|
| Radio | "His name is Dwayne Anderson... He killed his whole family." |
| Rose, first call | "I haven't seen you out of the house in about three weeks. Is everything alright?" |
| Lucy's mother | "Why would she do that?! She loved Peaco!" |
| George, recording | "Dolores' symptoms are aggravating." |
| George, same recording | "It feels like treatments are only making things worse." |
| Dolores | "You know when tea time is, and yet you always find a way to be late." |
| Top fridge door | "I heard that the old woman murdered her husband in cold blood!" |
| Recorder, on Rakan Al-Mutawa, 28 | "Follow up of patient #9, on request from Smith Walter." |
| Claire | "Talk to me. You used to be so good to us." |
| Masked man | "The real question isn't who am I, but who are you?!" |''')
e(F, r'''two of three owners change the first bulb, one of five finishes the first chapter,''', r'''seven of ten owners change the first bulb, one of five finishes Lucy's chapter,''')
e(F, r'''- Exact words of Rose's three calls and of the cassettes.''',
     r'''- The words of Rose's second and third call, and the cassettes in full (Wikipedia quotes the first call and single lines, see table 10). Looked in Wikipedia, the saved guides and reviews, and one web search.''')
e(F, r'''- Pictures of the laboratory, the supermarket, the factory, the main menu and the game-over screen''', r'''- Pictures of the laboratory, the factory, the main menu and the game-over screen''')

F = '03-progression-and-economy.md'
e(F, r'''Some advise Lucy first, because you get the camera there and the other chapters are twice as hard without it (N184, Korean);''',
     r'''Some advise Lucy first, because you get the camera there and Dolores' chapter is twice as hard without it (N184, Korean, May 2020, when only these two chapters were out);''')
e(F, r'''So four of five owners never finish a chapter.''',
     r'''So about four of five owners have not finished Lucy's chapter. Steam gives no number for owners who finished no chapter at all; it is at most about 78% if, as PGT says, tapes appear only after a finished chapter (22.1% have found one).''')
e(F, r'''150,000 copies in two years (press release, 2020-10-23).''',
     r'''150,000 copies on PC during Early Access (press release, 2020-10-23; it says "over the year", although Early Access had then run for two).''')
e(F, r'''Extra goals reached: consoles, virtual reality, more characters (75,000), more languages (85,000), a bigger game (110,000).''',
     r'''Extra goals reached: six, says the studio (Bloody Disgusting: half a dozen). The saved studio pages name five: consoles, virtual reality, more characters (CAD 75,000), more languages (85,000), a bigger game (110,000); the sixth: not found.''')
e(F, r'''The store page counts only reviews in the shown language and bought on Steam; that is why Visage shows 85% of 4,107 here and 84% of 11,180 overall.''',
     r'''The column mixes two bases. For Visage, MADiSON, The Mortuary Assistant, Phasmophobia and Layers of Fear the saved store page gives its "English Reviews" figure; for Song of Horror, Infliction and Luto an "All Reviews" figure. So Visage shows 85% of 4,107 here (English) and 84% of 11,180 over all languages and purchase types.''')

F = '04-art-and-look.md'
e(F, r'''- First person, 90 degrees, no change possible (PCGW).''',
     r'''- First person, 90 degrees by default and no setting for it in the game; a console tool or a line in Engine.ini changes it (PCGW).''')
e(F, r'''Rakan's recordings (`075`, `076`)''', r'''Rakan's recordings (`075`)''')
e(F, r'''- **Repetition is the danger:** after 10 hours the same rooms lose their horror (PSU),''',
     r'''- **Repetition is the danger:** after Lucy's chapter the repeated use of the same areas desensitises the player somewhat (PSU),''')

F = '05-story-and-characters.md'
e(F, r'''(Wikipedia, P276, P808); pharma company''', r'''(Wikipedia; P276, posted again as P808); pharma company''')
e(F, r'''Rakan's water (P276, P808); or a demon''', r'''Rakan's water (one player's reading: P276, posted again as P808); or a demon''')

F = '06-sound-and-music.md'
e(F, r'''| Two howls | Dolores or George is near | P713 |''',
     r'''| Two howls | Lucy's chapter: the demon that controls her is about to jump at you (our guess: the doll-masked ghost) | P713 (translated) |''')
e(F, r'''| Crying | Lucy or Dolores | P713 |''',
     r'''| Crying | Lucy is coming and you can still run; Dolores also stands and cries in a nearby room | P713, N227 |''')
e(F, r'''a paranormal event happened, even if you didn't see it. For some the fright turns into "what did I miss?" | P30, N783 |''',
     r'''a paranormal event happened, even if you did not see it: the note plays also when you are not looking (P30). One player who got only the sign and the sound was "left wondering what I missed" (N783) | P30, N783 |''')

F = '07-controls-and-interface.md'
e(F, r'''"L Stand up" (`030`)''', r'''"L Stand up" (prompt in a screenshot of the PSX Brasil review)''')
e(F, r'''a 2020 store picture shows "right mouse = examine, 1 = store" (`027-corridor-crowbar-prompts.jpg`).''',
     r'''a 2020 store picture shows prompts with the right mouse button for "Examine" and key 1 for "Store | Obtain" (`027-corridor-crowbar-prompts.jpg`).''')
e(F, r'''Many unhappy players never found the setting; fans tell each other about it:''',
     r'''The setting seems easy to miss (guess): fans tell each other about it:''')
e(F, r'''"interact" and "use the thing in the left hand" are the same, so people''',
     r'''touching the world and using the thing in the left hand share it ("(Hold) Use | Interact" in the key list, `044`), so people''')
e(F, r'''(`034`, `036`)''', r'''(`036`)''')
e(F, r'''| "You found a small key.", "... is in the storage room" | short, plain; repeats too often (P389) |''',
     r'''| "You found a small key." (read from `031`); "... is in the storage room" (N227) | short, plain; the storage message repeats over and over (N227, P389) |''')
e(F, r'''"Make sure the bottom VISAGE is invisible."''', r'''"Make sure the bottom VISAGE is invisible." (read from `041`)''')
e(F, r'''| Text languages | 21 listed (Steam). PCGW: Brazilian Portuguese and Latin American Spanish are "advertised but not available", but P301 played in Brazilian Portuguese. Fans''',
     r'''| Text languages | 21 listed (Steam). On PlayStation the Portuguese is European (PSX Brasil). On PC the sources disagree: player P301 reports Brazilian Portuguese, while the wiki calls it and Latin American Spanish "advertised but not available" (PCGW). Which Spanish appears instead: not found. Fans''')
e(F, r'''No field of view setting, grain only removable by mod''',
     r'''No field of view setting in the game (changeable with a console tool or Engine.ini, PCGW), grain only removable by mod''')
e(F, r'''1. Same button for "touch" and "use what I hold".''', r'''1. One button both touches the world and uses what the left hand holds.''')
e(F, r'''ask at the start: "Doors: pull yourself or one press?" and let the player try both on a real door''',
     r'''ask at the start whether doors are pulled by hand or open with one press, and let the player try both on a real door''')

F = '08-what-players-liked.md'
e(F, r'''from ten periods between October 2018 and December 2026, all languages''',
     r'''from ten periods between October 2018 and December 2026 (the most helpful ones of each period, not a random sample), all languages''')
e(F, r'''**How often:** 172 of 997 mention lamps, candles or lighters, not all with praise (keyword count).''',
     r'''**How often:** about 115 of 997 use a word for lamp, candle or lighter, not all with praise (our word count over all languages).''')
e(F, r'''| Varied levels, plenty of content for the price | Wccftech, 7 |''', r'''| Varied level design, lots of content | Wccftech, 7 |''')

F = '09-what-players-disliked.md'
e(F, r'''from ten periods, October 2018 to December 2026.''', r'''from ten periods, October 2018 to December 2026 (the most helpful ones of each period, not a random sample).''')

F = '10-similar-games.md'
e(F, r'''**What stands out:** the five games with 94 to 96% (Outlast, Amnesia, SOMA, Resident Evil 7, Phasmophobia) come from larger or more experienced teams and give clearer goals; Visage and its nearest relatives stay between 80 and 86%. Our guess at the reason: not the house and not the fear, but the missing guidance.''',
     r'''**What stands out:** of the five games with 94 to 96%, four (Outlast, Amnesia, SOMA, Resident Evil 7) come from larger or more experienced teams; the fifth, Phasmophobia, was the first game of a single developer (GamesRadar; Insider Gaming; Best Debut Game at The Game Awards 2020). All five give clearer goals; Visage and its nearest relatives stay between 80 and 86%. Our guess at the reason: not the house, not the fear and not the size of the team, but the missing guidance.''')
e(F, r'''It came out six weeks before the full Visage.''', r'''It came out six weeks before the full Visage, made by one developer (GamesRadar; Insider Gaming).''')
e(F, r'''- **Worth learning:** the genre is still alive in 2025 and players accept quiet, sad stories at 20 USD. We did not find more details on how it plays.''',
     r'''- **How it plays (store page):** first person; you cannot leave your home, and every attempt to escape leads deeper in, along maze-like paths full of secrets; the store tags it walking simulator, exploration and puzzle. Whether anything can chase or be fought: not found.
- **Worth learning:** the genre is still alive in 2025 and players accept quiet, sad stories at 20 USD.''')

F = '11-how-ours-could-be-better.md'
e(F, r'''("Who winds the clock?")''', r'''(for example: who winds the clock)''')
e(F, r'''The first door in the game asks: "Pull it yourself, or one press?" The player''',
     r'''The first door in the game asks whether the player wants to pull it himself or open it with one press. The player''')
e(F, r'''one "hour of the night" = 6 to 10 minutes''', r'''one night hour of the story = 6 to 10 minutes of play''')
e(F, r'''He can call: "There is somebody standing in the kitchen behind you."''', r'''He can call and say that somebody is standing in the kitchen behind the first player.''')
e(F, r'''slippers beside the bed''', r'''a window opened each morning''')

F = '12-sources.md'
e(F, r'''| Steam news | official announcements of app 594330 (27 posts, saved in `_work/steam/news.md`, which names the address) |''',
     r'''| Steam news | https://store.steampowered.com/news/app/594330/ (official announcements, 27 posts, saved in `_work/steam/news.md`) |''')
e(F, r'''https://steamcommunity.com/stats/594330/achievements''', r'''https://steamcommunity.com/achievements/594330''')
e(F, r'''| Steam review history | saved in `_work/steam/review-history.tsv` |''',
     r'''| Steam review history | https://store.steampowered.com/app/594330/ (saved in `_work/steam/review-history.tsv`) |''')
e(F, r'''MADiSON, Phasmophobia, The Mortuary Assistant, Layers of Fear, Song of Horror, Infliction and Luto.''',
     r'''MADiSON, Phasmophobia, The Mortuary Assistant, Layers of Fear, Song of Horror, Infliction and Luto.

Team of Phasmophobia at release (one developer): https://www.gamesradar.com/au/phasmophobia-dev-expands-team-as-more-content-rolls-out and https://insider-gaming.com/phasmophobia-dev-launches-game-publishing-label/''')
e(F, r'''The 99 pictures come from 37 addresses. Each one is named with its picture in `images/index.md`: Steam store, studio site, PCGamingWiki, reviews, Screen Rant guides and a Steam guide (floor plans).''',
     r'''The 100 pictures come from 42 addresses: the Steam store page, the studio site, PCGamingWiki, ten press reviews and articles, ten Screen Rant guides, a ProGameTalk guide, a Steam guide (floor plans) and 17 single Steam community pages. Each one is named with its picture in `images/index.md`.''')
e(F, r'''(N247, N365 against N699)''', r'''(N12, N365 against N699)''')
e(F, r'''- Pictures of the main menu, the game-over screen, the laboratory, the supermarket and the factory.''',
     r'''- Pictures of the main menu, the game-over screen, the laboratory and the factory.
- The words of Rose's second and third phone call, and the cassettes in full (Wikipedia, guides, reviews, one web search).
- Whether ghosts react to noise or crouching (reviews, guides, press).''')
e(F, r'''| When the tapes appear | after the first finished chapter (PGT); after all three (Guide A) |''',
     r'''| When the tapes appear | after the first finished chapter (PGT); after all three (Guide A); "during and after each chapter" (SR) |
| Portuguese and Spanish texts | Brazilian and Latin American "advertised but not available" (PCGW); Brazilian Portuguese on PC (P301); European Portuguese on PlayStation (PSX Brasil) |''')

bad = 0
for f, lst in EDITS.items():
    p = ROOT + '\\' + f
    t = io.open(p, encoding='utf-8', newline='').read()
    for old, new in lst:
        if '\r\n' in t:
            old = old.replace('\n', '\r\n'); new = new.replace('\n', '\r\n')
        c = t.count(old)
        if c == 1:
            t = t.replace(old, new)
        else:
            bad += 1
            print('NOT APPLIED (%d hits) %s :: %s' % (c, f, old[:110]))
    io.open(p, 'w', encoding='utf-8', newline='').write(t)
    print(f, 'edits', len(lst))
print('failed', bad)
