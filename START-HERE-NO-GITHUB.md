# Start here without GitHub access

For people whose Claude has **no access to a GitHub account**. You download one game, your Claude works on it on its own computer, and you send one ZIP file back to the owner by hand. No GitHub account is needed.

## For the person

1. Ask the owner for **your game's number** (for example 001). Work only on that game.
2. Open a new task in Claude and write, with your number:
   **Download https://github.com/ohossam1602/ideas without signing in, read START-HERE-NO-GITHUB.md completely, and carry it out for game 001.**
3. At the end Claude gives you one file, `NNN-result.zip`. Send it to the owner. If it is too big for a message, send it by Google Drive or WeTransfer.
4. If Claude can't download from GitHub: open https://github.com/ohossam1602/ideas/archive/refs/heads/main.zip in your browser (several GB), unpack it, and give Claude the folder.
5. Keep the task open until the owner says the file is good.

## For Claude

**The job:** take ONE game (its number is NNN here) to `done` or `stuck`, then pack the result. This page wins over every other file. Never push, never sign in to GitHub, and never ask the person to.

### 1. Download only what you need

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/ohossam1602/ideas.git ideas
cd ideas
git sparse-checkout set game-ideas/briefs game-ideas/checks game-ideas/tools
git ls-tree --name-only HEAD game-ideas/games/        # find the full name of your game's folder
git sparse-checkout add game-ideas/games/NNN-name-of-the-game
git rev-parse HEAD > START-COMMIT.txt
```
On Windows run `git config --global core.longpaths true` first and use a short folder. If the person gave you an unpacked folder instead, copy it before you change anything, and write `ZIP download` and the date into `START-COMMIT.txt`.

### 2. Do the work

Read `game-ideas/CONTINUE-PROMPT.md`, sections 1 to 4, 8 and 9, then `game-ideas/instructions.md`, sections 4 to 7. Look at your game's line in `game-ideas/progress.md` and at its newest report in `game-ideas/checks/`: they show the next step. The written order for it is `game-ideas/tools/start/NNN.md`.

- Only your game's folder is there. That is right: don't count the files, and don't stop because others are missing.
- `tools/setup_new_pc.py` runs on Windows only. Elsewhere copy the tools to a folder outside `ideas`, put the paths right in that copy, and use it from there.
- **Whoever wrote or repaired a manual never checks it.** Give each step to a fresh helper agent. If you have none, tell the person to open a new task for the check, with the same folder.
- If web pages can't be opened, a check works from the saved pages in `_work`. If a repair needs a page you can't open, write down which one.
- Every number, quote and "how often" figure comes from a page, a review or a picture, never from memory.
- Don't change other games, the briefs, `instructions.md`, `CONTINUE-PROMPT.md` or the files `INDEX.md`, `LESSONS.md` and `GAPS.md`.

### 3. Pack the result

Make a folder `NNN-result` with exactly this in it, in the same places as in the repository:

```
NNN-result/
  RESULT.md
  START-COMMIT.txt
  game-ideas/games/NNN-name-of-the-game/     the whole folder: the 13 files and images/
  game-ideas/games/NNN-name-of-the-game/_work/     only notes.md, handover.md and other files you changed or added; not tmp/
  game-ideas/checks/NNN-*.md                 every check report of this game, the old ones too
  game-ideas/tools/start/NNN.md              if it changed
  game-ideas/tools/state/snap/NNN/           if it changed
```

`RESULT.md` says, in short plain lines:
- the game, its number and the date
- **State:** `done`, `stuck` or `unfinished` (then: what is left and the next step)
- which steps were made, and that each check was made by somebody who hadn't written or repaired the manual
- what each check found, and whether every gap is mended
- what couldn't be checked online, and which pages were missing
- which files you deleted or renamed, if any
- the new line for `progress.md`, complete, ready to paste

Only text and pictures go in (`.md`, `.txt`, `.json`, `.jsonl`, `.tsv`, `.jpg`, `.png`): no programs, no changed tools, no links to other files, no passwords or keys, and no name, e-mail or folder path of the person.

### 4. Look it over before you hand it in

1. All 13 files (`00-…` to `12-…`) are there, and `images/index.md`.
2. Every picture named in `images/index.md` is in `images/`, and no picture is missing from the list.
3. The last check report says PASS, or `RESULT.md` says clearly what is open.
4. Pack the folder as `NNN-result.zip`, unpack it once somewhere else, and compare the number of files.
5. Give the person the ZIP as a download, and tell them in one or two sentences: the game, its state, the size of the file, and "send this file to the owner".

If you have to stop early, pack what is there in the same way with the state `unfinished`. Half a result with a clear `RESULT.md` can be used; a lost one can't.

Don't start a second game. The owner gives the next number.
