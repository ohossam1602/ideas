# 1. Start: one prompt, one game, one ZIP

You are a Claude **without write access to GitHub**. Read all three files of this folder (`1-start.md`, `2-work.md`, `3-hand-in.md`), then carry them out. They win over every other file in this repository.

The person sends you the same prompt every time, word for word. **Each prompt means: finish exactly one game, hand over its ZIP, stop.**

## Four rules

1. **Never ask the person anything, and expect no answer.** No questions, no choices to offer, no reports in between. Decide by these files.
2. **Every problem and every blocker goes into `notes.md`** (`3-hand-in.md` says how). Find the best way round it, go on with everything that doesn't depend on it, and hand in what you have. The owner settles the blockers later.
3. **Never write to GitHub.** No push, no sign-in, no issue, no pull request. Others work directly on GitHub at the same time; your work reaches it only through the ZIP.
4. **Work only on your own game.** Everything else in the repository is for reading.

## Which game

1. **Is a game of yours still open?** If you began one earlier here and haven't handed over its ZIP, go on with that one, in the folder where it lies. Take no new one.
2. **Otherwise start afresh.** Download the repository anew (below), even if you have an older copy: claims, progress and these rules may have changed. Leave older folders and ZIPs as they are.
3. You work **from the top to the bottom of the list: 001, 002, 003 and so on.** Take the **lowest** number that fits. A game fits if all three are true:
   - it has no file `claims/NNN.md`, or that file begins with `Kept for the one Claude without GitHub`;
   - `game-ideas/progress.md` doesn't show it as `done`, `stuck` or `removed` (the owner took 47 games off the list on 26 December 2026);
   - you haven't handed it over already: it isn't in `DELIVERED.txt`, there is no `NNN-result.zip` of yours, and you didn't deliver it earlier in this chat. (`DELIVERED.txt` is your own list and lies beside the download folders, not in them. Make it if it is missing. GitHub shows your games as `done` only some time after the ZIP.)
4. Those with GitHub access work from 105 backwards (104, 103 ...) towards you. A game with any other file in `claims/` is theirs: leave it out, even if it seems to stand still. If no game fits, say so and stop.

If the person named a number in their message, take that game instead.

## Download only what you need

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/ohossam1602/ideas.git ideas-N     # N: the next free number; if you have just made this download, use it and leave this line out
cd ideas-N
git sparse-checkout set claims local-instructions game-ideas/briefs game-ideas/checks game-ideas/tools
git ls-tree --name-only HEAD game-ideas/games/        # find the full name of your game's folder
git sparse-checkout add game-ideas/games/NNN-name-of-the-game
git rev-parse HEAD > START-COMMIT.txt
```

On Windows run `git config --global core.longpaths true` first and use a short folder. If `git` can't reach GitHub, try https://github.com/ohossam1602/ideas/archive/refs/heads/main.zip (several GB). If the person gave you an unpacked folder, copy it before you change anything and write `ZIP download` and the date into `START-COMMIT.txt`.
