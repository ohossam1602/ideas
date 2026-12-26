# Start here (the GitHub copy)

Read this first, then `game-ideas/CONTINUE-PROMPT.md`. Where the two differ, **this page wins**.

**The job:** the owner has given it to you: finish the manuals, one game at a time. The first is **035 Outlast**; only its last check is missing.

**This copy is smaller on purpose.** It holds every manual, picture, brief, check and tool, but the work folder (`_work`) of the open game only. So these parts of section 5 of `CONTINUE-PROMPT.md` don't hold here:
- the count of 66,126 files: don't count, and don't stop because of it;
- "105 with _work": `setup_new_pc.py` will name 105 folders, 64 with all 13 files and only 1 with `_work`. That is right;
- the list in point 4 shows game 065 as new. It was begun; its work folder comes when it is its turn.
- `tools/state/cache` (saved web pages) is missing. `gm` fetches a page again when it needs it.

**Work folders come and go with the games**
1. Work on the open game only, until it is `done` or `stuck`.
2. Then push everything, tell the owner, and wait: its `_work` is taken out and the next game's is put in.
3. Pull, and go on with that game. Don't start a game whose `_work` isn't here.

The order is section 6 of `CONTINUE-PROMPT.md`: 035, 041, 043, 044, then the rest.

**Setting up (Windows only: the tools run on nothing else)**
```
git config --global core.longpaths true
git clone https://github.com/ohossam1602/game-ideas.git D:\game-ideas
```
Then sections 5 to 8 of `CONTINUE-PROMPT.md`. The project folder is `D:\game-ideas\game-ideas`.

**Saving:** commit and push to `main` after every finished step, and pull before you start. Never force a push. Keep the repository private: the pictures and texts are for study only.
