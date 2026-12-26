#!/bin/sh
# usage: quotes.sh file.md  -> lists quoted strings (3 words or more) that are NOT found word for word in the corpus
for f in "$@"; do
  sed -e "s/[’‘]/'/g" -e 's/[“”]/"/g' "$f" | grep -o '"[^"]*"' | sed -e 's/^"//' -e 's/"$//' | awk 'NF>=3' | sort -u | while IFS= read -r q; do
    k=$(printf '%s' "$q" | tr 'A-Z' 'a-z' | sed -e 's/[.,!?;:]*$//')
    if ! grep -q -F -- "$k" _work/check/corpus.txt; then printf '%s: NOT FOUND: %s\n' "$f" "$q"; fi
  done
done
