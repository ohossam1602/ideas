#!/bin/bash
# prints forum topics without user names; args = topic ids
GM="D:/Omar Games/tools/gm"; W="D:/Omar Games/games/029-zoo-simulator/_work/scripts"
for t in "$@"; do
  s=$(date +%s)
  "$GM" page 029 "https://steamcommunity.com/app/2129220/discussions/0/$t" --max 16000 2>&1 | "D:/Python312/python.exe" -I "$W/forumclean.py"
  echo "=== [$t] $(( $(date +%s)-s )) s"
done
