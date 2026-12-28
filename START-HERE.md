# Start here (the GitHub copy)

Read this first, then `game-ideas/CONTINUE-PROMPT.md`. Where the two differ, **this page wins**.

**No access to a GitHub account?** Then `START-HERE-NO-GITHUB.md` is your page, not this one.

**The job:** the owner has given it to you: finish the manuals. **Up to four people work at the same time, each with their own Claude and each on one game.** Nobody works on two games, and no game has two people.

## The games

**Every game's work folder (`_work`) is here now.** With GitHub access you work **from the bottom to the top: 105, 104, 103 and so on.** Always take the highest number that is free. Several Claudes without GitHub work on the games kept for them in `claims/`; those are not free, so leave them out. If only those are left, tell the owner so and stop. This order replaces section 6 of `CONTINUE-PROMPT.md` and every older order.

Games from 065 on aren't written yet: their first step is writing, from what is collected in `_work`.

`game-ideas/progress.md` shows which games are `done` or `stuck`: nobody takes those, although they have no file in `claims/`. `claims/` shows which are being worked on now.

**On 26 December 2026 the owner took 47 games off the list** (top of `game-ideas/games.md`; state `removed` in `progress.md`, a file "Removed from the list ..." in `claims/`). Nobody takes them; leave those files where they are. If you are in the middle of one, finish the step in hand, push, delete your claim and take the next free game.

## Take a game (before any work)

1. `git pull --rebase`, then look into the folder `claims/`. A game with a file there is taken, also when the file says "Kept for …": those are worked on by people without GitHub, whose results come in later. Never touch them.
2. If the owner named your game, take that one; otherwise the **highest number** that has no file in `claims/` and isn't `done`, `stuck` or `removed`.
3. Make `claims/NNN.md` (for example `claims/041.md`) with one line: a first name or nickname, and the date. Commit that file alone and push.
4. **If the push is refused,** somebody was faster: `git pull --rebase`. If your game's file now exists from somebody else (or the pull stops with a conflict on it), drop yours with `git rebase --skip` and take the next free game. The game is yours only once your push went through.

## Save without getting into each other's way

- `git pull --rebase` before each step; commit and push to `main` after each finished step. **Never force a push.**
- Commit **only what belongs to your game**, by name, never with `git add -A` or `git add .`:
  - `game-ideas/games/NNN-…/` (its `_work` too), `game-ideas/checks/NNN-*.md`, `game-ideas/tools/start/NNN.md`, `game-ideas/tools/state/snap/NNN/`, `claims/NNN.md`
  - `game-ideas/progress.md`, and in it only your game's line (`gm progress` also counts the line `**Now:**` again)
- **Never commit** the tools, the briefs or the other files in `tools/state`: the setup writes your own computer's paths into them. If they stand in the way of a pull, use `git pull --rebase --autostash`.
- `progress.md` is the one file that all four change. If a pull stops there with a conflict: keep the others' lines as they are on GitHub, keep your own game's line, and put the numbers in `**Now:**` right by counting the table. Don't touch the rules at its top.
- Don't change `START-HERE.md`, `CONTINUE-PROMPT.md`, `instructions.md`, `games/INDEX.md`, `games/LESSONS.md` or `games/GAPS.md`. Write a suggestion into your last message to the owner instead.

## When your game is `done` or `stuck`

Push everything and tell the owner in one line. Then read this page again and take the next free game, from the bottom up. Leave the `_work` folder where it is, but **delete your file in `claims/`** in the same push that sets the state in `progress.md`: `claims/` shows only games that are being worked on.

**A finished game is finished, even with open points.** Write them into its `_work/notes.md` and go on. Nobody takes up a `done` or `stuck` game again before all games still on the list are through; then the owner says when the open points are looked at.

## What is different from the old PC

Only `tools/state/cache` (saved copies of web pages for the tool) and empty lock files are missing. So in section 5 of `CONTINUE-PROMPT.md`:
- don't count the files, and don't stop because of the number;
- the list in point 4 no longer holds exactly, because games have been finished since.

"One game at a time" and "one teammate at a time" in `CONTINUE-PROMPT.md` hold for each person.

## Setting up

**For the person:** give your Claude access to `https://github.com/ohossam1602/ideas` and write: **Read START-HERE.md completely and carry it out.**

**For Claude**
- `setup_new_pc.py` runs on Windows only; elsewhere copy the tools to a folder outside the repository, put the paths right there, and never commit them (035 was checked that way).
- If web pages can't be opened there, a last check works from the saved pages, as with 035; say so in the report. A repair that needs a page you can't open: write down which one, and tell the owner.
- Then sections 5, 6 and 8 of `CONTINUE-PROMPT.md`.

The pictures and texts are for study only: never in a game, a store page or anywhere else.
