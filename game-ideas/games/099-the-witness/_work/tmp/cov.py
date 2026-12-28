import json,re,glob
B='/home/claude/gmwork/games/099-the-witness/'
D={};
for l in open(B+'_work/reviews/raw.jsonl'):
    d=json.loads(l);D[d['n']]=re.sub(r'\s+',' ',d['text']).strip()
nz=lambda s:re.sub(r'\W+','',s)
port=nz(' '.join(open(f,errors='replace').read() for f in glob.glob(B+'_work/reviews/*tive-*.txt')))
tmpf=[f for f in glob.glob(B+'_work/tmp/*.txt') if not re.search(r'/w[np]\d|sample|ids|mine',f)]
tmp=nz(' '.join(open(f,errors='replace').read() for f in tmpf))
smp=nz(' '.join(open(f,errors='replace').read() for f in glob.glob(B+'_work/tmp/w[np][0-9].txt')+glob.glob(B+'_work/tmp/mine*.txt')))
mine='P523 P385 N129 N13 P173 N1 P764 N832 P703 P852 N825 P779 N235 N591 P871 P907 N266 N940 P357 N97 N476 P661 P151 P546 P613 P995 N100 N705 N980 P56 N350 P3 P149 P204 N498 P491 N346 N26 P45 P143 P444 P294 N921 N970 N573 N559 P19 P2 P735 N360 P354 N388 N891 P153 P550 P715 P824 N579 N587 N349 N934 N925 N965 P198 P272 N399 P160 P55 P857 P959 N423 P10 P377 P384 P714 P782'.split()
short=[n for n in D if nz(D[n]) not in port]
w2=[n for n in short if nz(D[n]) in tmp]
w3=[n for n in short if nz(D[n]) in smp or n in mine]
print('shortened',len(short),'whole by writer2',len(w2),'whole by me',len(w3),'union',len(set(w2)|set(w3)))
print('chars all',sum(map(len,D.values())),'read whole or unshortened',sum(len(D[n]) for n in D if n not in short or n in w2 or n in w3))
txt=''.join(open(f,errors='replace').read() for f in glob.glob(B+'[01]*.md'))
c=set(re.findall(r'\b[NP]\d+\b',txt))&set(D)
left=sorted((c&set(short))-set(w2)-set(w3),key=lambda n:(n[0],int(n[1:])))
print('cited',len(c),'cited short not whole',len(left),sum(len(D[n]) for n in left),sum(len(D[n].encode()) for n in left));print(' '.join(left))
