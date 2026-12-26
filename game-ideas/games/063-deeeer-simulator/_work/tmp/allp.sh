# all.sh "regex" -> every bad hit, gathered over several random samples
GM="D:/Omar Games/tools/gm"
for i in 1 2 3 4 5; do "$GM" reviews 063 "$1" 300 2>&1 | grep -E "^ +P[0-9]+ \("; done | sed -E 's/^ +(P[0-9]+) \([^)]*\): /\1 /' | sort -u -k1,1 | sort -t N -k2 -n
