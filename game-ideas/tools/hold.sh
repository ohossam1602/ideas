#!/bin/bash
# For the lead: hold.sh NNN repairing|checking "note"   enters a game whose next step is kept back for the 50 % pause, lists all of them, shows the budget
[ -n "$1" ] && "D:/Omar Games/tools/gm" progress "$1" "$2" --note "$3; KEPT BACK, nobody works on it yet" | cut -c1-110
echo "kept back: $(grep 'KEPT BACK' 'D:/Omar Games/progress.md' | grep '^| [0-9]' | awk -F'|' '{print $2 $5}' | tr -s ' ' | tr '\n' ';')"
"D:/Python312/python.exe" -I "D:/Omar Games/tools/budget.py" repair | cut -c1-200
