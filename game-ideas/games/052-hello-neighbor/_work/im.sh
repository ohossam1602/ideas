#!/bin/bash
# lists the picture file names on wiki.gg pages (one page after the other, through gm)
GM="D:/Omar Games/tools/gm"
for p in "$@"; do
  echo "=================== $p"
  "$GM" page 052 "https://helloneighbor.wiki.gg/wiki/$p" --images --max 40000 | grep -o 'wiki/File:.*' | sed 's/wiki\/File://' | sort -u | tr '\n' '|' ; echo
done
