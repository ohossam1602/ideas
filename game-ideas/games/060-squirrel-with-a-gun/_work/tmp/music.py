import os,json,re
here=os.path.dirname(os.path.abspath(__file__))
rows=[json.loads(l) for l in open(os.path.join(here,'..','reviews','raw.jsonl'),encoding='utf-8') if l.strip()]
pat=re.compile(r"music|musik|musiqu|m[uú]sica|muzyk|muzik|müzi|hudb|soundtrack|sound track|\bost\b|\bsong|\btheme\b|\btunes?\b|banger|jazz|\bbeat\b|audio|sound design|trilha|bande[- ]son|colonna sonora|banda sonora|музык|саундтрек|音乐|音樂|bgm|音效|配乐|配樂|歌|음악|브금|サウンド|曲", re.I)
import collections
hits=[]
for r in rows:
    t=r['text'].replace('\n',' ')
    ms=list(pat.finditer(t))
    if ms: hits.append((r['n'],t,ms))
print('total',len(rows),'hits',len(hits),'neg',sum(1 for h in hits if h[0].startswith('N')),'pos',sum(1 for h in hits if h[0].startswith('P')))
import sys
which=sys.argv[1]; lo=int(sys.argv[2]); hi=int(sys.argv[3]); w=int(sys.argv[4])
sub=[h for h in hits if h[0].startswith(which)]
for n,t,ms in sub[lo:hi]:
    segs=[]; last=-1
    for m in ms[:3]:
        a=max(0,m.start()-w); b=min(len(t),m.end()+w)
        if a<last: a=last
        if b>a: segs.append(t[a:b]); last=b
    print(n,'|',' ~ '.join(segs))
