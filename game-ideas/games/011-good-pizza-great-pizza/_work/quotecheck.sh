# lists every quote that stands before a review number and says whether the words are in that review
cd "/d/Omar Games/games/011-good-pizza-great-pizza"
norm() { tr 'A-Z' 'a-z' | sed -e "s/\\\\n/ /g" -e 's/\\"/"/g' -e "s/[’‘]/'/g" -e 's/[“”]/"/g' | tr -s ' ' ; }
for f in 0[0-9]-*.md 1[01]-*.md; do
  grep -o -E '"[^"]{6,300}"[^"()]{0,40}\([PN][0-9]+' "$f" | while IFS= read -r line; do
    q=$(printf '%s' "$line" | sed -E 's/^"([^"]*)".*$/\1/' | norm | sed -e 's/^ *//' -e 's/[ .,!?]*$//')
    n=$(printf '%s' "$line" | grep -o -E '[PN][0-9]+$')
    t=$(grep -a -m1 -E "^$n	" _work/reviews.tsv | cut -f8 | norm)
    case "$t" in *"$q"*) ;; *) lang=$(grep -a -m1 -E "^$n	" _work/reviews.tsv | cut -f6); echo "$f | $n | $lang | $q";; esac
  done
done
