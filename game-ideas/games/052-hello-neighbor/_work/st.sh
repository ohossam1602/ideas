#!/bin/bash
# prints only the useful lines of Steam store pages read through gm: st.sh APPID ...
GM="D:/Omar Games/tools/gm"
for a in "$@"; do
  echo "=================== $a"
  "$GM" page 052 "https://store.steampowered.com/app/$a/" --max 300 > /tmp/st_$a.txt 2>&1
  f=$(ls -t pages/store-steampowered-com-app-$a-*.txt 2>/dev/null | head -1)
  if [ -z "$f" ]; then head -5 /tmp/st_$a.txt; continue; fi
  grep -m1 '^# ' "$f"
  grep -m1 -A2 '^Developer' "$f" | tr '\n' ' '; echo
  grep -m3 'of the .* user reviews' "$f"
  grep -m1 -A2 '^Released' "$f" | tr '\n' ' '; echo
  grep -m2 'USD' "$f"
  sed -n '/^## About This Game/,/^## System Requirements/p' "$f" | grep -v '^$' | cut -c1-600 | head -${L:-9}
done
