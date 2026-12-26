#!/bin/bash
# lists quoted sentences in a file that are found neither in the reviews nor in the saved pages (own helper)
cd "$(dirname "$0")"
norm(){ sed "s/’/'/g; s/‘/'/g; s/“/\"/g; s/”/\"/g; s/–/-/g; s/—/-/g; s/…/.../g; s/\\\"/\"/g; s/  */ /g" | tr 'A-Z' 'a-z'; }
if [ ! -s all.norm ]; then cat reviews/raw.jsonl pages/*.txt steam/*.md | norm > all.norm; fi
for f in "$@"; do
  echo "== $f"
  grep -o '"[^"]\{12,\}"' "../$f" | sed 's/^"//; s/"$//; s/[.,!?]*$//' | norm | while IFS= read -r q; do
    ok=1
    # parts between dots of omission are tested one by one
    printf '%s\n' "$q" | sed 's/ *\.\.\. */\n/g' | while IFS= read -r part; do
      part=$(printf '%s' "$part" | sed 's/^ *//; s/ *$//')
      [ ${#part} -lt 6 ] && continue
      grep -q -F -- "$part" all.norm || echo "   NOT FOUND: $part"
    done
  done
done
