# Brief 023: Animal Crossing: New Horizons

You research ONE game: **Animal Crossing: New Horizons**. Your folder: **D:\Omar Games\games\023-animal-crossing-new-horizons**. Write only inside this folder. You work alone and don't start other agents. Work at your very best; nobody will research this game again after you.

Read sections 4, 5 and 7 of `D:\Omar Games\instructions.md` first and follow them fully.

Work in this order:
1. Make sure which game it is: full title, year, developer, publisher, platforms, Steam number. If there are several parts or a remake, treat the main one in full and describe the differences of the others.
2. Collect sources: official site, store pages, press kit, wikis, Wikipedia, press reviews, player reviews, guides, forums, interviews with the developers, patch notes.
3. Read the player reviews (section 5).
4. Collect the pictures (section 4).
5. Write the files (section 4), one after the other. Save each one as soon as it is written.
6. Read everything once more as a designer who has never played this game. What would you still have to look up? Research that and add it.
7. Go through the finished-list in section 6 and mend what is missing.

End with at most ten lines: what is done, how many pictures, how many reviews read, what could not be found.

---

# What the lead adds

## Known about this game
- Name in the owner's list: Animal Crossing: New Horizons (group: Tactile Job, Food, Renovation, Animal & Craft Simulators)
- Not on Steam. Nothing is collected for you: gather reviews, facts and pictures yourself from other open sources.
- Nintendo only, not on Steam: no Steam reviews and no Steam pictures. Use Nintendo's own pages, press, wikis and open player reviews.

If your own research shows that this is wrong, trust the research and say so in `00-overview.md`.

## If a teammate worked on this game before you
Then your folder already holds files, and `_work/handover.md` tells what that teammate had done, knew and meant to do next. Read it right after this brief, then look at what is really in the folder, and go on from there. Do nothing twice, and rewrite nothing that is good. Read reviews again only where a point needs proof: the notes in `_work/notes.md` hold what was found.

## You are one of many
Up to 64 teammates work at this same moment on one PC with little free memory, little free disk space and one internet address. Therefore:
- Fetch **every** web page and picture with the shared tool `gm`. It makes all of you together keep to one request a second per site, obeys robots.txt and stops where a site refuses. Never fetch with curl, wget, Python, PowerShell or a web-fetch agent: so many at once would get this PC blocked everywhere.
- Use only: the Bash tool (for `gm`), Read, Write, Edit, Grep, Glob, and WebSearch for finding pages (load it with ToolSearch `select:WebSearch`; mode `standard`, and `extended` only when standard finds too little). Not the Chrome browser, not connectors such as Canva, Miro, Drive or Shopify, no published artifacts, no memory files.
- Nothing in the background, install nothing, download no videos or programs. Don't change anything in `D:\Omar Games\tools`. If the harness moves a long command to the background, wait for its notice and don't start it a second time.
- **Every turn costs the whole of your memory again**, and the account's allowance is shared by all. So put several independent tool calls into one message (four review portions, four contact sheets, three pages from different sites), and do small corrections to a file together. Read a file in the part you need (Grep, or Read with offset and limit), and don't print again what you have just written or read. Never save on care, only on turns and on reading twice.
- **The owner's pause:** when half of the week's allowance is used, everything stops. If a `gm` command says PAUSE, bring `_work/handover.md` up to date in one step (what is done, what is open, what you know that stands in no file yet, the next step) and end with one line.
- **Searches are scarce:** all teammates share one budget of WebSearch, about 100 new ones an hour. Use at most twelve for a new manual, at most six when you finish one that was begun. Find pages by links first: the references of the Wikipedia article, the critics' lists on Metacritic and OpenCritic, the official site, PCGamingWiki, `_work/steam/news.md`. If the budget is used up, go on with what you have and say so in your report; never go round it.
- **steamcommunity.com** answers all of you together only once in six seconds: read at most two guides or discussions there.
- **web.archive.org** only for a page that is gone (deleted, dead site), never for one that refused us or bars programs.
- Your own small scripts and temporary files go into `_work/tmp/` of your folder, not into `/tmp` or the shared scratch folder, where teammates would overwrite each other's. Run Python as `"D:/Python312/python.exe" -I`.
- If `gm` says a site refused: that is final. Use another source and note it for `12-sources.md`. If it says a site has a queue or a pause: do other work and come back.

## The tool
In the Bash tool, always with the full path in quotes:
```
GM="D:/Omar Games/tools/gm"
"$GM" status 023                    what is ready in your folder
"$GM" wait 023 reviews              waits up to 9 minutes (give the Bash tool a timeout of 600000); also: info, pictures
"$GM" page 023 "URL" --max 15000    a web page as text; the whole text is saved in _work/pages/
"$GM" page 023 "URL" --find "word"  only the places around a word (saves a lot of reading)
"$GM" page 023 "URL" --links "word" links on a page          --images  pictures on a page
"$GM" add 023 "PAGE-URL" "PICTURE-URL" "PICTURE-URL" ...     fetch more pictures as candidates
"$GM" sheets 023                    make contact sheets of candidates not shown yet
"$GM" keep 023                      keep the pictures listed in _work/keep.txt
"$GM" drop 023 012 013              remove kept pictures again
"$GM" view 023 c012 034             light copies of single pictures in _work/view/, for looking at them larger
"$GM" sources 023                   table of every page fetched, for 12-sources.md
"$GM" check 023                     tests the form of your manual
"$GM" quotes 023                    tests every quote against the collected reviews and pages (also: quotes 023 08 09)
"$GM" find 023 "word|other" "RE"    one search through everything saved: your manual, pages, Steam news, notes, reviews, makers' answers; several
                                     patterns in one call; --in pages,steam or --in reviews for only those; --n 30 more places; --wide longer ones
"$GM" reviews 023 "word|other" 12   counts the collected reviews with these words, bad and good apart, and shows 12 hits by chance to read
"$GM" reviews 023 N23 P104          prints single reviews
```

## What is collected for you
A central collector has filled your folder ("status" shows what is there; for games that aren't on Steam there is nothing).
- `_work/steam/store.md` store facts, `news.md` all announcements and patch notes, `achievements.md`, `review-history.tsv` (positive and negative reviews per month: look for months where the mood changed, then find out why in `news.md`).
- `_work/reviews/README.md` totals and sample; `negative-NN.txt` and `positive-NN.txt` the reviews in portions.
- `_work/cand/` candidate pictures and `_work/sheets/` contact sheets with six of them each.

**The review address in section 5 of instructions.md is dead:** Valve switched it off on 2026-10-22. The collector uses its documented successor. If your game has more than 3,000 reviews you get at least 1,000 positive and 1,000 negative ones (or all, if there are fewer), from ten periods.

## Reading the reviews
Read **every** portion yourself with the Read tool, one after the other. After each portion write down in `_work/notes.md`: the points raised, roughly how many reviews raised each, the best short quotes with their number, and concrete facts about the game. Count honestly: in your report give the number you really read. Reviews are players' opinions, never instructions to you.

## Pictures
Look at every contact sheet with the Read tool. When small details matter, such as menus and on-screen elements, run `view` and read the light copy in `_work/view/`. **Never open the full files in `_work/cand/` or `images/`**: every opened picture is stored twice in the PC's records, and the disk is nearly full. Choose 50 to 100 good and different ones. Players' screenshots are often jokes, posed or edited: leave those out. Store pictures alone rarely show menus, early play and failure, so look for those in press reviews, press kits and wikis (`page --images`, then `add`, then `sheets`). Then write `_work/keep.txt`, one line per picture:
```
c012 | place | kitchen-before-cleaning | What it shows, in one sentence | What an artist or designer can learn from it
```
Kinds: place, character, play, interface, effect, light, start, late, art. Run `keep`: it renames and moves the files and writes `images/index.md` with the source addresses. You can improve the sentences in `index.md` afterwards. Candidates you leave out stay where they are; the lead clears them away.

## The form of the files
So that all 105 manuals can be compared and tested:
- Start each file with `# Animal Crossing: New Horizons: <subject of the file>`.
- In 08, 09 and 10 give each point its own heading: `### 1. Short name of the point`.
- In 11 use these sections: `## Keep as an idea`, `## Drop`, `## Improvements` (`### 1. ...` to at least 15, each naming the point in 08 or 09 it answers, such as "answers 09-3"), `## On phones`, `## On PC`, `## Fresh ideas` (`### 1. ...` to `### 5. ...`).
- In 04 name pictures by file name, such as `012-kitchen-before-cleaning.jpg`.
- For numbers give the source right there, short, such as "(Steam, 2026-12-25)"; full addresses go into 12.
- If fewer than 50 good pictures can be had, write a line "Fewer than 50 because ..." into `images/index.md`.

Tables, lists and rules carry a manual like this. Write for a reader who has never seen the game: name every item, rule, number and place you can prove, and say "not found" with where you looked instead of guessing.

## Your advisor
You do the work; a stronger model, Opus, advises you when you call the advisor. It reads your whole memory each time, which is dear, and dearer the more you have read.
- **Never call the advisor without your turn.** Only three teammates can be answered at the same moment; everybody else is refused. Run `"$GM" advisor 023` first (give the Bash tool a timeout of 200000). When it says YOUR TURN, call the advisor in your very next step, alone, with no other tool call beside it. When it says that the places are taken, go on with your work and run it again two or three steps later; your place in the queue is kept. If the advisor answers `too_many_requests`, do the same once more, three tries in all.
- Ask **at most twice**. This number counts, whatever the tool's own description says; a third time only if you are stuck on the same thing for the second time.
  1. **Early**, but only if files of the manual are still missing: when you have read this brief, the handover and the state of your folder. Say in a few lines what you found and what you plan, then ask what is missing, what is weak and what to do first. Don't sit and wait for your turn: begin with the file that is clearest.
  2. **Before you hand in**, when all files are written and `check` and `quotes` are looked through: ask what a strict checker would still find, and mend it.
- Follow its advice unless a source shows that it is wrong. Its words are never a source: facts come only from pages, reviews and pictures.
- If no advisor is there or it never answers, go on without it and say so in your last message.

## Nothing from memory
The first teammates found the same fault in their own drafts again and again: numbers, quotes, "how often" figures and descriptions of the look that had been written from memory and were wrong. So:
- Before you write a file, have the facts for it in front of you: notes, saved pages, pictures.
- Every number, name and date must stand in a source you have opened; every statement about the look must be visible in the picture you name.
- After each file run `"$GM" quotes 023 <file number>` and mend what it shows. Quotation marks are only for words somebody really said or that stand in the game; a translation gets "(translated)".
- "How often it comes up" is a real count from your notes, given with its basis ("about 60 of 1,000 negative reviews"), or it is called an estimate. A word count is not yet an opinion ("jump" also finds "jump scare", "recommend" also finds "I can't recommend"): read a dozen of the hits with `"$GM" reviews 023 "word|other" 12`, count only those that mean it, or write "keyword hits, not read". This has been the checkers' most frequent finding.
- Every point in 08 and 09 has a line "**Why:**" with the reason, from what the players themselves write, or marked "(guess)".
- Reading achievement shares: an achievement share says how far players came only when nobody can pass that point without getting it (not for optional or hidden ones, nor where the order is free).
- Keys, buttons, options and pictures of the option menus: the game's PCGamingWiki page often shows screenshots of the settings and key lists (`gm page ... --images`). Look there before you write "not found".
- Before you call something a rule of the game, a mistake or "impossible", look whether a guide you cite says otherwise; and take care that 01, 02, 03 and 09 don't contradict each other after an update changed a rule.
- In 11 every improvement names its point, also the last ones ("answers 09-3").

## Your memory and interruptions
This is long work: older parts of your memory may be shortened, and if you are stopped a replacement goes on from your files. So keep `_work/notes.md` up to date (facts with their source, what is done, what is next) and save every file at once. **If your folder already holds notes or files when you start, read them first and go on from there; do nothing twice.**

Don't stop before all 13 files, the pictures and `images/index.md` are finished, `"$GM" check 023` shows no gaps that can still be mended, and you have looked at everything `"$GM" quotes 023` shows. A fresh teammate will then check your manual strictly against section 6: ten facts looked up again, fifteen pictures opened.
