#!/bin/bash
# prints saved wiki pages without furniture: p.sh MAX name name ...
M=$1; shift
cd "/d/Omar Games/games/052-hello-neighbor/_work/pages"
for n in "$@"; do
  f=$(ls helloneighbor-wiki-gg-wiki-$n-?????.txt 2>/dev/null | head -1)
  echo "######## $n ($f)"
  sed -e '/^View or edit this template/,$d' -e '/^Retrieved from/,$d' "$f" | sed -e '1,/Jump to navigation/d' | grep -v '^\s*$' | grep -v -i 'youtube' | grep -v '^Load video' | head -c $M
  echo
done
