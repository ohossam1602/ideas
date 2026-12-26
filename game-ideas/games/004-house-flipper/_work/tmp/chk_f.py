import re,sys
sys.stdout.reconfigure(encoding="utf-8")
for f in ('08-what-players-liked.md','09-what-players-disliked.md'):
    print('==',f)
    head=None; fields=[]
    def out():
        if head: print(head[:70],'::',fields)
    for line in open(f,encoding='utf-8'):
        s=line.rstrip('\n')
        if s.startswith('#'):
            out(); head=s; fields=[]; continue
        m=re.match(r'^\s*-?\s*\*\*([^*]+?)\*\*',s)
        if m: fields.append(m.group(1).strip().rstrip('.:'))
        if '"' in s: 
            if 'Q' not in fields: fields.append('Q')
    out()
