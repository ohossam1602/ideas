# rep FILE OLD NEW : exact replacement on one line, prints how many were changed
rep(){ O="$2" N="$3" awk 'BEGIN{o=ENVIRON["O"];n=ENVIRON["N"];c=0}{out="";s=$0;while((i=index(s,o))>0){out=out substr(s,1,i-1) n;s=substr(s,i+length(o));c++}print out s}END{print c" changed" > "/dev/stderr"}' "$1" > _work/o.tmp && mv _work/o.tmp "$1"; }
