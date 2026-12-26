# -*- coding: utf-8 -*-
"""Exact-string mends found in the third audit. Every old text must occur exactly once."""
import sys, pathlib

sys.stdout.reconfigure(encoding="utf-8")
ROOT = pathlib.Path(r"D:\Omar Games\games\035-outlast")

E = {}

E["00-overview.md"] = [
 ('(1,000 negative, 993 positive, written between September 2013 and December 2026).',
  '(1,000 negative, 993 positive, written between September 2013 and December 2026). A code such as N71 or P451 is the number of one of these reviews in `_work/reviews` (N negative, P positive).'),
]

E["01-gameplay.md"] = [
 ('| Underground Lab | valve, power plug, cables, then the main computer |',
  '| Underground Lab | one valve, one box of cables, then the main computer (gamepressure) |'),
 ('film the right scene and the hero writes what he thinks. Missable, no counter in the menu.',
  'film the right scene and the hero writes what he thinks. Missable. The menu lists what you have found (PowerPyx) but not how many there are or what is still missing (a player\'s complaint, N580).'),
 ('| Hard | more damage, faster enemies, fewer batteries (update of 24 Sep 2013) |',
  '| Hard | more damage, faster enemies, fewer batteries (added 24 Sep 2013, Steam news; what changes is from Steam reviews, e.g. N612) |'),
 ('| Insane | Nightmare with one life: no checkpoints, no saving (update of 30 Apr 2014) |',
  '| Insane | Nightmare with one life: no checkpoints, no saving (PC: update of 30 Apr 2014, Steam news; PS4 had it at release, PlayStation LifeStyle, 4 Feb 2014). One Russian player writes that it opens only after the game was finished once (N221, 2016) |'),
 ('No free saving; "Save and Exit" goes back to the last checkpoint (GamesBeat).',
  'No free saving; "Save and Exit" goes back to the last checkpoint (GamesBeat). Save games can be kept in many slots (up to 50 on PS4); PowerPyx tells collectors to start a new one now and then, so that they can go back for a missed paper.'),
 ('In the add-on two hits kill (StopGame).', 'StopGame writes that in the add-on two blows still kill.'),
 ('| Dark corner | nothing to press, free look | only while he has no light on you |',
  '| Dark corner | nothing to press, free look | only while no light falls on you |'),
 ('| Clock | the red time code runs only while the camera is up; at the end it shows your camera time |',
  '| Clock | the red time code runs only while the camera is up and goes on from where it stopped (TV Tropes) |'),
 ('No clock is ever shown; pressure comes only from the hunter', 'No countdown is ever shown; pressure comes only from the hunter'),
]

E["02-content.md"] = [
 ('the second air lock explodes and throws you out of the window, down several floors.\n',
  'the second air lock explodes and throws you out of the window, down several floors.\n- **Small frights (gamepressure):** a man on a chair jumps at you as you pass; an inmate leaves his cell and hits you; another chokes you through the bars; people in cages watch you and do nothing.\n'),
 ('While it is lost nobody attacks (TV Tropes); when you pick it up three men with knives stand behind you.',
  'The sources differ about the way to it: TV Tropes says nobody hostile is about while it is lost, the gamepressure walkthrough has one attacker grab you on the way and then run on. When you pick it up, three men with knives stand behind you (TV Tropes).'),
 ('| Cabinets on rollers | free or block a door |', '| Cabinets | free or block a door |'),
 ('## Achievements\n\n', '## Achievements\n\nThe achievements came to Steam with the update of 30 April 2014 (Steam news), eight months after release.\n\n'),
]

E["03-progression-and-economy.md"] = [
 ('"all the enemies behave exactly the same, regardless of place" (Steam review, negative).',
  '"The enemies behave exactly the same, regardless of place" (N71, negative).'),
 ('All are open from the start; whether Insane must be unlocked was not found.',
  'On PS4 *Insane* was there at release (PlayStation LifeStyle, 4 Feb 2014). Whether it must be unlocked: one Russian player writes that three levels are open on the first play and the fourth opens after it (N221, 2016); no other source read says so either way.'),
 ('- **Normal is generous.** Of the reviews that speak of batteries, more praise the idea than complain about shortage (about 65 good mentions among 993 positive reviews, about 28 complaints among 1,000 negative ones), and many testers never ran out (Gamereactor, God is a Geek, bit-tech).',
  '- **Normal is generous.** About 65 of the 993 positive reviews praise the camera and its batteries, about 28 of the 1,000 negative ones complain about the batteries (too few for some, too many for others), and many testers never ran out (Gamereactor, God is a Geek, bit-tech).'),
 ('- **Nightmare is the real game of saving**, but it was added three weeks later and only few play it.',
  '- **Nightmare is the real game of saving**, but on PC it came three weeks after release (guess: few play it; no count of players per level was found).'),
 ('Whoever has 10 batteries and does not read has no reason to look into side rooms. Several negative reviews say so ("nothing to loot but batteries").',
  'Whoever has 10 batteries and does not read has no reason to look into side rooms: "there is nothing to loot except batteries for your camera" (N407).'),
 ('The long middle (chapters 2 to 4) is where most players of the "always the same" group stop: half of the negative reviews were written before 4.9 hours, a quarter before 2.5 hours (Steam, read 2026-12-25).',
  'Half of the negative reviews were written before 4.9 hours of play, a quarter before 2.5 hours (Steam, read 2026-12-25): many who call it "always the same" judge in the long middle, chapters 2 to 4 (guess).'),
 ('*Pulitzer* asks for all 62 papers and scenes in one single play, without any counter in the menu.',
  '*Pulitzer* asks for all 62 papers and scenes in one single play, while the menu shows what you have found but not what is still missing (PowerPyx; N580).'),
 ('| Sales | the studio says most copies are sold in discount weeks: 116,000 in the first month, 328,000 four months later, at 12 USD on average | postmortem |',
  '| Sales | the studio says most copies are sold in discount weeks: 116,000 after the first month, 328,000 by January 2014, about 600,000 after one year at an average of 12 USD (full price 19.99) | postmortem |'),
 ('- **Prices abroad:** single complaints from Turkey', '- **Prices abroad:** a few complaints from Turkey'),
]

E["04-art-and-look.md"] = [
 ('wheelchairs with neck rings', 'wheelchairs with metal rings'),
 ('"There are only two dark greens in the world: Outlast\'s and all others", and the other side:',
  '"There are only two dark greens in the world: Outlast\'s and all others" (translated from Chinese, P451), and the other side:'),
 ('a player in 2026 calls the picture "a bit blurred now".',
  'a Chinese player of 2026 writes that by today\'s standards the picture may look "a bit blurry" (translated, P968).'),
]

E["05-story-and-characters.md"] = [
 ('some reviews find the "mad killers in a madhouse" stale, and others praise',
  'a negative review calls the premise "as cliché as you can have - abandoned asylum" (N217), and others praise'),
]

E["06-sound-and-music.md"] = [
 ('"no different from being startled by an alarm clock" |', '"no different from being startled by an alarm clock" (translated, N19) |'),
]

E["07-controls-and-interface.md"] = [
 ('(`006-pick-up-document-prompt-on-desk.jpg`) appear when something can be used.',
  '(read from the screen in `006-pick-up-document-prompt-on-desk.jpg`) appear when something can be used.'),
 ('- **Collections:** no counter shows what is missing; "you have no way to check your collectible completion anywhere" (Steam review).',
  '- **Collections:** the menu lists what you have found (PowerPyx: left and right on the cross pad) but shows no total and not what is missing; "you have no way to check your collectible completion anywhere" (N580).'),
 ('Single players miss this in the menu (Steam reviews).', 'A few players miss this in the menu (Steam reviews).'),
 ('| Places | 50 on PS4 (PowerPyx) |', '| Save games | up to 50 on PS4 (PowerPyx); each goes back to a checkpoint |'),
]

E["08-what-players-liked.md"] = [
 ('you are the victim all the time, not the hero" (Russian).', 'you are the victim all the time, not the hero" (translated from Russian, P914).'),
 ('looks great, feels tactile" (Russian).', 'looks great, feels tactile" (translated from Russian, P861).'),
 ('Outlast\'s and all others" (Chinese).', 'Outlast\'s and all others" (translated from Chinese, P451).'),
 ('| Staging "at the highest level", many corners with surprises |', '| Staging "at the highest level" (translated), many corners with surprises |'),
 ('| "perhaps the best realisation of a video camera in games" | StopGame |', '| "perhaps the best realisation of a video camera in games" (translated) | StopGame |'),
]

E["09-what-players-disliked.md"] = [
 ('"this door requires a key -> to get this key you need to activate 2 levers ... please repeat the steps above".',
  '"this door requires a key to open ... to get this key you need to activate 2 levers ... please repeat the steps above" (N326).'),
 ('"Really scary only the first half hour, then purely mechanical parkour" (StopGame);',
  '"Really scary only the first half hour, then purely mechanical parkour" (StopGame, translated);'),
 ('- **Press:** "like walking through a haunted house: It\'s scary, but not in a very clever way" (Game Revolution).',
  '- **Press:** playing it felt "similar to walking through a haunted house: It\'s scary, but not in a very clever way" (Game Revolution).'),
 ('always with the same timer" (Russian).', 'always with the same timer" (translated from Russian, N163).'),
 ('"no different from being startled by an alarm clock" (Japanese).', '"no different from being startled by an alarm clock" (translated from Japanese, N19).'),
 ('The studio: "One of those things that needed more love";', 'The studio: "some things needed more love. The ending was one of those things.";'),
 ('Just die and try again" (Japanese).', 'Just die and try again" (translated from Japanese, N32).'),
 ('*Pulitzer*: all 62 things in one play, no counter.', '*Pulitzer*: all 62 things in one play, and no list of what is still missing.'),
]

E["12-sources.md"] = [
 ('names and places of papers and notes, 17 pictures from the PS4 version',
  'names and places of papers and notes; 12 pictures from the PS4 version'),
 ('Most come from GamersDecide (29), Steam (11), the Red Barrels site (18) and StopGame (14: https://stopgame.ru/game/outlast_whistleblower and the review).',
  'Most come from GamersDecide (29), the Red Barrels site (18), StopGame (14: https://stopgame.ru/game/outlast_whistleblower and the review), GamesRadar (12) and Steam (11).'),
 ('totals (138,359 good, 5,107 bad), 1,000 bad and 993 good reviews with text, all read; good and bad reviews per month |',
  'totals (138,359 good, 5,107 bad), 1,000 bad and 993 good reviews with text, all read; good and bad reviews per month. Codes such as N71 (negative) or P451 (positive) in the files are the numbers of these reviews in `_work/reviews` |'),
]

bad = 0
for name, edits in E.items():
    p = ROOT / name
    t = p.read_text("utf-8")
    nl = "\r\n" if "\r\n" in t else "\n"
    t = t.replace("\r\n", "\n")
    done = 0
    for old, new in edits:
        n = t.count(old)
        if n != 1:
            print(f"{name}: found {n}x: {old[:90]!r}")
            bad += 1
            continue
        t = t.replace(old, new)
        done += 1
    p.write_text(t.replace("\n", nl), "utf-8", newline="")
    print(f"{name}: {done}/{len(edits)} mended")
print("problems:", bad)
