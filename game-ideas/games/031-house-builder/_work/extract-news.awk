/"headline":/ {h=$0; sub(/^[ ]*"headline": "/,"",h); sub(/",?$/,"",h)}
/"body":/ {b=$0; n=0; s=b; imgs=""; while (match(s,/STEAM_CLAN_IMAGE\}[^ \[\]"]+\.(jpg|png|gif|jpeg)/)) {x=substr(s,RSTART+17,RLENGTH-17); if (x !~ /gif$/) {n++; imgs=imgs" "x}; s=substr(s,RSTART+RLENGTH)}; if(n) print h " || " n " ||" imgs}
