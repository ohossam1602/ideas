# Handover, 105 Stray (for the writer of the other eleven files)

## What is done
- All 1,997 numbered reviews (999 N, 998 P) and the two one-word ones (M1, MP1) were read in full, in every language, from `reviews/raw.jsonl`, and coded. Nobody needs to read them again; look a single one up with `tools/gm reviews 105 N23 P104` or by word with `tools/gm reviews 105 "word|other" 12`.
- `08-what-players-liked.md` (25 points) and `09-what-players-disliked.md` (25 points, bug table, smaller complaints, why people stop, by year, by language, not for ours). Every figure agrees with `counts.md` (`tmp/r2/cmp.py`: 176 comparisons, 0 wrong), every quote was found word for word or is marked as translated (`gm quotes 105 08 09`: 0 to look at).
- `counts.md`: every point for N and P, by hours, refunded, by year, by language, and the review numbers of each code. It ends with the cited reviews that lack the code of their point, each with its reason.
- `notes.md`: what players state as facts, in reading order, with review numbers. The groups at the start of each line say which file they are for: 00 overview, 01 play, 02 content, 03 progress and price, 04 look, 05 story, 06 sound, 07 controls and options, 09 bugs, 10 games compared.
- `tmp/r2/scheme.md`: the rules of coding and how the scripts belong together. **08 and 09 are written by `build.py` from `08.tpl` and `09.tpl`.** Correct them by hand if you like, but don't run build.py afterwards, or make the change in the .tpl.

## Status 2026-12-28, evening
All 13 files, 59 pictures and images/index.md are written. Check 1 and its repair are done (29 December): new are the table of places in 04, the album by chapter and the table of events in 06, the table of dangers in 02; shares by hours, year and language stand only in the tables at the end of 08 and 09. What stayed open stands in notes.md under `## Open points and blockers`. The lists below are the first reader's and are kept for reference.

## What was open for the writer
1. The other eleven files, the pictures (candidates lie in `cand/`, none was looked at) and `images/index.md`.
2. In 08 and 09 the last section, `## The press`, holds one line only. Fill it from press reviews; keep press and players apart.
3. Four things in 08 and 09 are players' words or guesses and want a look at a source: the number of the chapter in which the light gun fails (N483 says 5; Doc gives it in or after "Dead End", which N858 calls chapter 7); the names of the prizes (09, point 5); the money for cat charities (08, smaller praise); the bar and the night club (is a drink really offered as something good?).
4. No web page was opened for this part.

## Facts that are sure enough to start from
- Steam (`steam/store.md`, read 2026-12-25): BlueTwelve Studio, Annapurna Interactive, 19 July 2022, 29.99 USD (then 14.99), Metacritic 82, 24 achievements (11 hidden), Windows and Mac, 16 languages, no Ukrainian.
- News (`steam/news.md`): five posts, the last of 5 December 2023. Patch 4 of 10 August 2023 is the last one with changes.
- Order of the places as players tell it (P43 is the best summary, P25 the longest): ruins with the other cats, fall; Dead City with the first chase; a flat with B-12; Slums; Rooftops; Slums again; Dead End; Sewers; Antvillage; Midtown; jail; control room. The names "The Flat", "Rooftops" and the count of 12 need a source.

## Traps: players contradict each other
- **Two chases.** The first one is in Dead City (trophy "Can't Cat-ch Me", P741). The hard one for mouse and keyboard opens "Dead End" much later. Reviews mix them up, and so did my first notes (mended).
- **Difficulty levels:** P431 and P515 speak of them, others say there are none (N324, N411, N427, N460, N649, N756, N927). Treat them as an error.
- **Motion capture of cats:** P732 and P830 say yes, P42 says no (videos of cats, one of them named Oscar). Patch 4 names an Oscar. Find an interview.
- **Save slots:** three (P224) or one (P131, N760).
- **"Known since 2021"** (N772): impossible, the game is of 2022.
- **Is B-12 a human scientist?** Players retell it so (N32, P25). Check with the memories.
- Changing the keys: not possible in 2022 (N96), possible later (N321, N345). No news post says when.

## Questions a designer would still ask, and that the reviews do not answer
**Overview and history**
1. How many copies were sold, and how many players were on Steam at the peak? P378 says about 60,000 at once and 2.5 million in a month; which source?
2. How large was the team? Players say 20 (P881) or 29 (P507).
3. When did work begin, and what was the first project "HK Project" like (2015 or 2016)? Who are the founders?
4. Which engine version? Players say Unreal Engine 4 (P625, P920).
5. On which consoles is it out, on what dates, at what price, and how do those versions differ (Switch: resolution, frame rate)?
6. What did the publisher's crisis of September 2024 mean for the game?
7. Is the film real, who makes it and when does it come (P444)?
8. What is the add-on 2086160 that the store lists?

**Play**
9. Exact rules of the Zurks: how many can cling, how fast does the cat fall, how long does shaking take, what stops them?
10. Exact rules of the Sentinels: size and colours of the light cone, time to notice, sound, number of shots, what a box does.
11. The light gun: where does one get it, when is it taken away, how long until it overheats and cools?
12. Which things can be scratched, pushed, carried or slept on, and how many of each?
13. What does the harness do to the movement? Can the cat fall anywhere?
14. The first 15 minutes, step by step, with what is taught when.
15. How far does B-12's help go when it is called several times?

**Content**
16. The 12 chapters with names, places, tasks, length and what is new in each.
17. All 27 memories: chapter, place and what each one tells.
18. All badges: names, who gives them and for what. How many are there?
19. The 8 sheets of music (9 by N385?) with titles and places; the cans for the vending stall; the 3 flowers in Antvillage; the 3 cameras in Midtown; the 4 notebooks in the Slums.
20. The 11 hidden achievements with their conditions.
21. The names of all people in the streets worth a word (the old woman who knits, the freezing programmer, the barman, the hat robot, the clothes seller, Blazer who betrays the cat: P682 gives that last name, the others are known only by their trade in the reviews).

**Look, sound, story**
22. How were fur, light and wet streets made? Is there a talk or an interview with the art lead?
23. How large are the places really, and how do they join together (map of the Slums and of Midtown)?
24. Who wrote the music (P920: Yann van der Cruyssen), how many pieces are there (P397: 70; P25: 3 h 39 min), and how does it change with the action?
25. How was the robots' language made, and what do the signs say when they are deciphered?
26. What exactly happens in the last scene, and has the studio said what the flickering screen means?
27. Why did the studio leave the family out of the ending?

**Controls and options**
28. Keys on keyboard, Xbox pad, PS pad and Switch, action by action.
29. The complete options menu today, with every switch and value (field of view, auto rotate, motion blur, frame cap, sharpness, scale, HUD, hide cat death, the three toggles).
30. What does the PS5 pad do on the console and what of it on PC?
31. What do the save points look like, and how long is the longest stretch between two?
32. Has the studio ever answered the reports on Seamus's pictures, the dead light gun and the mouse in "Dead End" (Steam forum, Discord)?

**Money and market**
33. How did the price move, and what was the deepest sale before December 2026?
34. Which subscriptions held the game at the start (PlayStation Plus?), and what did that do to its fame?
