import re,glob
M={1:1,2:2,3:3,11:4,4:5,5:6,6:7,7:8,8:9,14:10,9:11,10:12,12:13,13:14,15:15,16:16,17:17,18:18}
for f in sorted(glob.glob('[01]*.md')):
    s=open(f,encoding='utf-8').read()
    s=re.sub(r'09-(\d+)(?!\d)',lambda m:'09-%d'%M[int(m[1])],s)
    if f.startswith('09'):
        head,rest=s.split('## The points\n',1)
        L=head.split('\n'); rows=[];idx=[]
        for i,l in enumerate(L):
            m=re.match(r'\| (\d+) \|',l)
            if m: rows.append((M[int(m[1])],re.sub(r'^\| \d+ \|','| %d |'%M[int(m[1])],l))); idx.append(i)
        rows.sort()
        for i,(n,l) in zip(idx,rows): L[i]=l
        head='\n'.join(L).replace('Point 11 joins','Point 4 joins').replace('point 14 joins','point 10 joins')
        body,tail=rest.split('## Updates that made it worse',1)
        parts=re.split(r'(?m)^(?=### \d+\. )',body)
        pre,ps=parts[0],parts[1:]
        out=[]
        for p in ps:
            n=int(re.match(r'### (\d+)',p)[1]); out.append((M[n],re.sub(r'^### \d+','### %d'%M[n],p).rstrip('\n')+'\n\n'))
        out.sort()
        tail=tail.replace('(points 2, 5, 9)','(points 2, 6, 11)').replace('(point 13)','(point 14)').replace('(point 1 and 17)','(points 1 and 17)')
        s=head+'## The points\n'+pre+''.join(p for _,p in out)+'## Updates that made it worse'+tail
    open(f,'w',encoding='utf-8').write(s)
