import re,glob,os,json
D=r'D:\Omar Games\games\023-animal-crossing-new-horizons\_work\pages'
files=sorted(glob.glob(os.path.join(D,'review-kakaku-com-review-k0001090396-*.txt')))
revs={}
for f in files:
    t=open(f,encoding='utf-8').read()
    lines=t.split('\n')
    for i,l in enumerate(lines):
        m=re.match(r'^(\d{4})年(\d+)月(\d+)日 [0-9:]+ \[(\d+-\d+)\]',l.strip())
        if not m: continue
        rid=m.group(4)
        sc={}
        j=i+1
        body=[]
        while j<len(lines) and '参考になった' not in lines[j]:
            s=lines[j].strip()
            mm=re.match(r'^\|\s*(満足度|操作性|グラフィック|サウンド|熱中度|継続性|ゲームバランス)\s*\|\s*(\d)',s)
            if mm: sc[mm.group(1)]=int(mm.group(2))
            elif s and not s.startswith('|'): body.append(s)
            j+=1
        revs[rid]={'date':'%s-%02d-%02d'%(m.group(1),int(m.group(2)),int(m.group(3))),'sc':sc,'text':' '.join(body)}
json.dump(revs,open(r'D:\Omar Games\games\023-animal-crossing-new-horizons\_work\reviews\kakaku.json','w',encoding='utf-8'),ensure_ascii=False)
from collections import Counter
print(len(revs), Counter(r['sc'].get('満足度') for r in revs.values()), sum(len(r['text']) for r in revs.values()))
