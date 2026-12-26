# Start here (the GitHub copy)

Read this first, then `game-ideas/CONTINUE-PROMPT.md`. Where the two differ, **this page wins**.

**The job:** the owner has given it to you: finish the manuals. **Up to four people work at the same time, each with their own Claude and each on one game.** Nobody works on two games, and no game has two people.

## The games open now

| Game | What is left |
|---|---|
| 041 Inside | the last check |
| 043 Visage | the last check |
| 044 Madison | the last check |
| 031 House Builder | second repair, then the last check |

Done: 035 Outlast.

## Take a game (before any work)

1. `git pull --rebase`, then look into the folder `claims/`. A game with a file there is taken.
2. If the owner named your game, take that one; otherwise the first free one in the table.
3. Make `claims/NNN.md` (for example `claims/041.md`) with one line: a first name or nickname, and the date. Commit that file alone and push.
4. **If the push is refused,** somebody was faster: `git pull --rebase`. If your game's file now exists from somebody else (or the pull stops with a conflict on it), drop yours with `git rebase --skip` and take the next free game. The game is yours only once your push went through.
5. If all four are taken, stop and tell the owner.

## Save without getting into each other's way

- `git pull --rebase` before each step; commit and push to `main` after each finished step. **Never force a push.**
- Commit **only what belongs to your game**, by name, never with `git add -A` or `git add .`:
  - `game-ideas/games/NNN-…/` (its `_work` too), `game-ideas/checks/NNN-*.md`, `game-ideas/tools/start/NNN.md`, `game-ideas/tools/state/snap/NNN/`, `claims/NNN.md`
  - `game-ideas/progress.md`, and in it only your game's line (`gm progress` also counts the line `**Now:**` again)
- **Never commit** the tools, the briefs or the other files in `tools/state`: the setup writes your own computer's paths into them. If they stand in the way of a pull, use `git pull --rebase --autostash`.
- `progress.md` is the one file that all four change. If a pull stops there with a conflict: keep the others' lines as they are on GitHub, keep your own game's line, and put the numbers in `**Now:**` right by counting the table. Don't touch the rules at its top.
- Don't change `START-HERE.md`, `CONTINUE-PROMPT.md`, `instructions.md`, `games/INDEX.md`, `games/LESSONS.md` or `games/GAPS.md`. Write a suggestion into your last message to the owner instead.

## When your game is `done` or `stuck`

Push everything, tell the owner, and wait. Its `_work` is taken out and the next game's is put in. Don't start a game that isn't in the table above.

## This copy is smaller on purpose

It holds every manual, picture, brief, check and tool, but the work folders (`_work`) of the open games only. So these parts of section 5 of `CONTINUE-PROMPT.md` don't hold here:
- the count of 66,126 files: don't count, and don't stop because of it;
- "105 with _work": `setup_new_pc.py` will name 105 folders, 64 with all 13 files and only 4 with `_work`. That is right;
- the list in point 4: it names every waiting game, 065 as new, and no longer 035. Only the table above counts;
- `tools/state/cache` (saved web pages) is missing. `gm` fetches a page again when it needs it.

"One game at a time" and "one teammate at a time" in `CONTINUE-PROMPT.md` hold for each person.

## Setting up

The tools are made for Windows. (The check of 035 ran on Linux with changed copies of the tools kept outside the repository; that is fine too, if you never commit them.)
```
git config --global core.longpaths true
git clone https://github.com/ohossam1602/ideas.git D:\game-ideas
```
Then sections 5 to 8 of `CONTINUE-PROMPT.md`. The project folder is `D:\game-ideas\game-ideas`.

Keep the repository private: the pictures and texts are for study only.
