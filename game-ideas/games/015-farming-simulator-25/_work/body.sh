#!/bin/bash
# prints the text of saved official articles without the page frame: bash body.sh MAXCHARS id id id
P="D:/Omar Games/games/015-farming-simulator-25/_work/pages"
max=$1; shift
for n in "$@"; do
 f=$(grep -l "news_id=$n\$" "$P"/*farming-simulator-com-news*.txt | head -1)
 echo "===== $n"
 sed -n '/BUY NOW/,/^Highlights$/p' "$f" | grep -v '^$' | sed '1d;$d' | sed '/^Choose & Pre-Order/,$d' | head -c $max
 echo
done
