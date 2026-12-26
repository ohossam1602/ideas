p='09-what-players-disliked.md'
s=open(p,encoding='utf-8').read()
a='**How often:** few complain (estimate), but about 55 of 999'
assert s.count(a)==1
i=s.index(a); j=s.index('\n',i)
s=s[:j]+'\n**Updates that made it worse:** none named in the negative reviews we read; their complaints about updates are that too little came (online play, more places: N67, N78, N412).'+s[j:]
open(p,'w',encoding='utf-8',newline='\n').write(s)
print('ok')
