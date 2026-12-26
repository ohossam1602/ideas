import re,os,glob
have=set(os.listdir('images'))
nums={f[:3] for f in have if f.endswith('.jpg')}
bad=[]
for p in glob.glob('[0-9][0-9]-*.md'):
    for i,line in enumerate(open(p,encoding='utf-8'),1):
        for m in re.finditer(r'\b(\d{3}-[a-z0-9\-]+\.jpg)',line):
            if m.group(1) not in have: bad.append((p,i,m.group(1)))
        for m in re.finditer(r'`(\d{3})`|[Pp]ictures? (\d{3})(?: (?:and|to) (\d{3}))?|(?<=`, `)(\d{3})(?=`)',line):
            for g in m.groups():
                if g and g not in nums: bad.append((p,i,'picture '+g))
print(bad if bad else 'no dead references')
