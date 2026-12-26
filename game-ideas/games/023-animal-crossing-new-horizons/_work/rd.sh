#!/bin/bash
# rd.sh FILE-PART [heading-regex] [maxchars] [skipchars]: prints a saved page without references/nav boxes (or only matching sections)
F=$(ls -t pages/*"$1"*.txt 2>/dev/null | head -1); H="$2"; N="${3:-24000}"; S="${4:-0}"
[ -z "$F" ] && { echo "no saved page like $1"; exit 1; }
echo "[$(basename "$F") $(wc -c < "$F") bytes; headings: $(grep -c '^#' "$F")]"
awk -v re="$H" '
/^Retrieved from /{exit}
/^\| DLC \|/{exit}
/^\| (Gameplay elements|Special characters|Gameplay|Characters)$/{exit}
/^## (References|External links|Names in other languages|Gallery|Contents)/{skip=1; next}
/^## /{skip=0}
skip{next}
/^Includes data sourced from the Data Spreadsheet/{next}
re==""{print; next}
/^#+ /{ match($0,/^#+/); lvl=RLENGTH; if(on && lvl<=onlvl) on=0; if(!on && $0 ~ re){on=1; onlvl=lvl} }
on{print}
' "$F" | grep -v '^$' | tail -c +$((S+1)) | head -c "$N"
