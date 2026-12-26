#!/bin/bash
# fin.sh NNN "note": for the lead only. A writer has finished: test the form, enter the game as "checking", show the weekly figure.
"D:/Omar Games/tools/gm" check "$1" | tail -3 | cut -c1-900
"D:/Omar Games/tools/gm" progress "$1" checking --note "finished $(date +'%d.%m. %H:%M'), $2; check round 1"
"D:/Python312/python.exe" -I "D:/Omar Games/tools/budget.py" check
