/^   "gid":/ {g=$2; gsub(/[^0-9]/,"",g)}
/"headline":/ {h=$0; sub(/^[ ]*"headline": "/,"",h); sub(/",?$/,"",h)}
/"posttime":/ {t=$2; gsub(/[^0-9]/,"",t)}
/"body":/ {b=$0; n=0; s=b; imgs=""; while (match(s,/STEAM_CLAN_IMAGE\}[^ \[\]"]+\.(jpg|png|gif|jpeg)/)) {x=substr(s,RSTART+17,RLENGTH-17); if (x !~ /gif$/) {n++; imgs=imgs" "x}; s=substr(s,RSTART+RLENGTH)}; if(n) print g "\t" h "\t" n "\t" imgs}
