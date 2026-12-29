for n in "$@"; do grep -hP "^$n\t" tmp/r2/codes-*.tsv | grep -v memory | head -1; done
