#!/bin/bash
# np.sh PAGE [heading-regex] [maxchars] [skipchars]: reads a Nookipedia page (or any URL) through gm; prints matching sections (default whole page), without references and nav boxes
GM="D:/Omar Games/tools/gm"
P="$1"; H="$2"; N="${3:-26000}"; S="${4:-0}"
case "$P" in http*) U="$P";; *) U="https://nookipedia.com/wiki/$P";; esac
OUT=$("$GM" page 023 "$U" --max 1 2>&1)
F=$(echo "$OUT" | grep -o 'pages[\\/][^]]*\.txt' | tail -1 | sed 's#\\#/#g; s#^pages/##')
if [ -z "$F" ]; then echo "$OUT" | head -c 3000; exit 1; fi
F="/d/Omar Games/games/023-animal-crossing-new-horizons/_work/pages/$F"
echo "[file: $(basename "$F")  size: $(wc -c < "$F")]"
awk -v re="$H" '
/^Retrieved from /{exit}
/^\| DLC \|/{exit}
/^## (References|External links|Names in other languages)/{skip=1; next}
/^## /{skip=0}
skip{next}
re==""{print; next}
/^#+ /{ match($0,/^#+/); lvl=RLENGTH; if(on && lvl<=onlvl) on=0; if(!on && $0 ~ re){on=1; onlvl=lvl} }
on{print}
' "$F" | grep -v '^$' | tail -c +$((S+1)) | head -c "$N"
