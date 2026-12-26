#!/bin/bash
# rep.sh NNN "note": for the lead only, right before a repair starts. Keeps a copy of the manual's text (for `gm changes`), enters the game as "repairing", shows the budget.
D="$(ls -d "D:/Omar Games/games/$1-"* | head -1)"; S="D:/Omar Games/tools/state/snap/$1"
mkdir -p "$S" && rm -f "$S"/*.md && cp "$D"/[01][0-9]-*.md "$S/" && cp "$D/images/index.md" "$S/images_index.md" && touch "$S" && echo "copy kept: $(ls "$S" | wc -l) files"
"D:/Omar Games/tools/gm" progress "$1" repairing --note "$2"
"D:/Python312/python.exe" -I "D:/Omar Games/tools/budget.py" repair | tail -1
