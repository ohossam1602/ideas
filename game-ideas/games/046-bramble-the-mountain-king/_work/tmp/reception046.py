import glob,re,sys
sys.stdout.reconfigure(encoding='utf-8')
mx=int(sys.argv[1])
for name in sys.argv[2:]:
    fs=glob.glob('pages/en-wikipedia-org-wiki-'+name+'-?????.txt')
    if not fs: print('== ',name,'NO FILE'); continue
    t=open(fs[0],encoding='utf-8').read()
    m=re.search(r'^## (Critical )?[Rr]eception.*$',t,re.M)
    if not m: print('==',name,'no reception section'); continue
    body=t[m.end():]
    e=re.search(r'^## ',body,re.M)
    body=body[:e.start()] if e else body
    lines=[l for l in body.split('\n') if len(l)>160 and not l.startswith('|')]
    out=' '.join(lines)
    out=re.sub(r'\s+',' ',out)
    hits=re.findall(r'[^.]*(?:critici[sz]|prais|however|but |drawback|complain|frustrat|short|repetit|puzzl|control|camera)[^.]*\.',out,re.I)
    print(f"== {name} ({fs[0][6:]})")
    s=''
    for h in hits:
        if len(s)+len(h)>mx: break
        s+=h.strip()+' '
    print(s)
