#!/bin/bash
# fetch.sh PAGE PAGE ... : loads pages into _work/pages through gm, prints one line each
GM="D:/Omar Games/tools/gm"
for P in "$@"; do
  case "$P" in http*) U="$P";; *) U="https://nookipedia.com/wiki/$P";; esac
  S=$(date +%s)
  OUT=$("$GM" page 023 "$U" --max 1 2>&1)
  F=$(echo "$OUT" | grep -o 'pages[\\/][^]]*\.txt' | tail -1 | sed 's#\\#/#g; s#^pages/##')
  E=$(( $(date +%s) - S ))
  if [ -n "$F" ]; then echo "OK ${E}s $(wc -c < "pages/$F") $F"; else echo "?? ${E}s $U :: $(echo "$OUT" | tr '\n' ' ' | head -c 300)"; fi
done
