# 3. Hand in

## Pack the result

Make a folder `NNN-result` with exactly this in it, in the same places as in the repository:

```
NNN-result/
  RESULT.md
  notes.md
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

**`notes.md`** (at the top of the ZIP; not the manual's own `_work/notes.md`) holds every problem and blocker, or the one line `No blockers.` For each one:
- what went wrong, in which step, and the exact message or page address
- what you did instead
- what is still open because of it, and what would settle it

Write it while you work, not at the end from memory.

Only text and pictures go in (`.md`, `.txt`, `.json`, `.jsonl`, `.tsv`, `.jpg`, `.png`): no programs, no changed tools, no links to other files, no passwords or keys, and no name, e-mail or folder path of the person.

## Look it over before you hand it in

1. All 13 files (`00-…` to `12-…`) are there, and `images/index.md`.
2. Every picture named in `images/index.md` is in `images/`, and no picture is missing from the list.
3. The last check report says PASS, or `RESULT.md` says clearly what is open.
4. Pack the folder as `NNN-result.zip`, unpack it once somewhere else, and compare the number of files.
5. Give the person the ZIP as a download, with one line and nothing more: the game, its state, "send this file to the owner".
6. Write the number into `DELIVERED.txt`, then **stop**. The next prompt starts the next game.

If you can't finish, pack what is there in the same way with the state `unfinished`. Half a result with a clear `RESULT.md` and `notes.md` can be used; a lost one can't.
