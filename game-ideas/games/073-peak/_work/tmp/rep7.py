p="/home/claude/gmwork/checks/073-2.md"
t=open(p,encoding="utf-8").read().rstrip("\n")
assert "## Repaired" not in t
t+="""

## Repaired

31 December 2026, second repair. Every gap and row was looked up in the whole reviews, the news or the pictures first. All 16 rows are right and in; no web search used.

1. Gate between levels: 01 (Campfires, time pressure, the five levels, what goes wrong at the end), 00 (sentence 4) and 09-3. The reviews show it mostly at the volcano (N528 and N676 call it an "air wall"); N517 only sees the fog clear after the first level, and is cited for no more than that.
2. Revival: Checkpoint Flag in the table of 01, with N491 (nearly worthless, the fog is there first), also in 09-16; "no statue" instead of "nobody can be revived"; 09-8 no longer says that only the campfire revives.
3. 02 has new sections "Suitcases" and "Clothes and emotes" and a row for the compass; pointers from 01, 03 and 04. The clothes were read again from 15 pictures. Found besides: the "antlers" of 04 stand in no picture; they are curled horns (006), and the picture numbers there were incomplete.
4. Scoutmaster: whom he takes, high jumps, climbing walls since 8 September 2025, the hint of P645 marked as a guess.
5. 09-9 tells the makers' four patches in their own words.
6. Rain, fruit and hives, tick, date of the nest eggs, frog, backpack button, lone wolf badge, 103 hours (00 and 03): all in. All other news dates cited in the 13 files were tested against the list of saved news: all exist.

Small things: grandmother's ashes (marked as perhaps a joke), N71 and the date of the helmet, captions of 007, 014 and 031 (also in keep.txt), edited reviews P342 and N287 in 12, walking through lava while unhurtable: all mended.
Not to be found in the saved material: which badge gives which piece (except Bing Bong), all emotes, other contents of the Climber Luggage, what the compass points at, whether effigy, book, dagger, amulet or flag work after the last campfire.
"""
open(p,"w",encoding="utf-8",newline="\n").write(t)
n="_work/notes.md"
s=open(n,encoding="utf-8").read()
a="- Picture 045 was dropped because it probably shows a mod. New pictures could not be fetched.\n"
assert s.count(a)==1
s=s.replace(a,a+"- Not found either (second repair): which badge gives which piece of clothing (except Bing Bong), the full list of clothes and emotes, other contents of the Climber Luggage, what the compass points at, whether effigy, book, dagger, amulet or flag work after the last campfire.\n")
b="## Review notes neg 1-2"
assert s.count(b)==1
s=s.replace(b,"""## Second repair, 31 December 2026
- The 6 gaps, 16 rows and small things of `checks/073-2.md` looked up and mended; no web search. New in 02: "Suitcases", "Clothes and emotes", compass. New in 01: the fog wall as gate, the Checkpoint Flag as a way back, the Scoutmaster's behaviour. Clothes read from pictures 006, 007, 010, 023, 025, 027 to 032, 034, 036, 047, 050.

"""+b)
open(n,"w",encoding="utf-8",newline="\n").write(s)
