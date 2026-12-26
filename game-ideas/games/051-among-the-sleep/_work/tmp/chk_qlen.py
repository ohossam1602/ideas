import re,glob
for f in sorted(glob.glob('[0-9]*.md')):
    for i,line in enumerate(open(f,encoding='utf-8'),1):
        for m in re.finditer(r'"([^"]+)"|\u201c([^\u201d]+)\u201d',line):
            q=m.group(1) or m.group(2)
            s=[x for x in re.split(r'(?<=[.!?\u3002\uff01\uff1f])\s*(?=[A-Z\u0410-\u042f"\u4e00-\u9fff])',q.strip()) if len(x)>3]
            if len(s)>2: print(f[:2],i,len(s),q[:230])
