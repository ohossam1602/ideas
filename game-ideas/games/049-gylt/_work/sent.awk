BEGIN{IGNORECASE=1}
{ id=$0; sub(/.*"n": "/,"",id); sub(/".*/,"",id); t=$0; sub(/.*"text": "/,"",t); sub(/", "developer_answer".*/,"",t);
  n=split(t,a,/[.!?]+ /); for(i=1;i<=n;i++) if (tolower(a[i]) ~ pat) { print id ": " substr(a[i],1,330); c++; if(c>=max) exit } }
