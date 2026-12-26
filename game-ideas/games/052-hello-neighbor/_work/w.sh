#!/bin/bash
# reads wiki.gg pages through the shared tool gm and prints them without page furniture
GM="D:/Omar Games/tools/gm"
MAX=${MAX:-6000}
for p in "$@"; do
  echo "=================== $p"
  "$GM" page 052 "https://helloneighbor.wiki.gg/wiki/$p" --max $MAX | sed '1,/Jump to navigation/d' | sed '/^View or edit this template/,$d; /^Retrieved from/,$d; /^Categories:/,$d; /^Load video/d; /^YouTube/d; /^- [0-9.]* .*$/d; /This page is a Stub/d; /^$/d; /Privacy Policy/d'
done
