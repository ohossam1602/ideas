import sys,re
sys.stdout.reconfigure(encoding='utf-8')
skip=re.compile(r'^(Guides|Last update|Download Guide|Table of Contents|Rate It|You are not permitted|Copyright|February \d|###? Little Nightmares|- (Overview|Guide|Review|Little Nightmares)|Little Nightmares 2:|ADDRESS|READ ON|\s*$|Share|Tweet|10$|Some of the coverage|\| (Developer|Publisher|Platform|Genre|Release)|Gaming|[A-Z][a-z]+ [A-Z][a-z]+..(January|February))')
for f in sys.argv[1:]:
    lines=open(f,encoding='utf-8').read().split('\n')
    print('=== '+f.split('/')[-1][:80])
    seen=False
    out=[]
    for l in lines:
        if l.startswith('## ') or l.startswith('- ['): pass
        if skip.search(l): continue
        out.append(l)
    print('\n'.join(out))
