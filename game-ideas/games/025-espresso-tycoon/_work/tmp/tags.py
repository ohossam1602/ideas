# Hand tags from reading all 212 negative reviews with text (one mark per review per theme)
import json,datetime,re
T={
'R':'4 5 6 7 9 19 21 25 26 27 30 31 32 36 38 39 42 43 45 48 52 53 54 58 60 61 63 64 65 69 70 75 80 84 85 93 99 101 104 106 110 114 116 118 119 120 121 126 127 129 130 135 136 141 142 143 144 147 148 153 156 165 167 169 170 172 179 181 185 186 187 190 199 201 209',
'AI':'26 44 50 62 66 73 76 77 79 80 81 83 86 88 89 90 92 95 96 98 112 119 121 125 135 137 138 145 146 147 155 157 161 168 174 178 189 204 205 207 210',
'V':'26 44 50 54 62 66 76 77 79 80 86 88 89 90 92 96 98 112 119 125 135 145 146 147 189',
'P':'2 3 6 10 15 16 18 20 27 30 39 40 47 50 51 56 57 59 67 71 72 74 76 88 92 97 101 107 108 109 110 115 120 123 124 126 127 131 133 147 148 149 150 151 158 161 166 168 169 180 185 188 191 192 195 196 197 198 200 203 204 206 212',
'G':'6 9 19 21 25 27 31 33 38 45 52 58 60 61 65 82 85 99 105 118 120 135 136 153 154 160 165 172 173 185 209',
'X':'1 4 23 24 29 38 39 49 69 110 135 139 141 178 179 183 185 208',
'PR':'25 30 33 36 48 53 59 60 61 64 72 85 88 111 133 156 165 173 181 185 194 207 209',
'M':'22 25 114 117 154 207',
'C':'5 13 15 28 48 56 59 61 81 82 83 101 103 109 110 133 134 185 190 193 194 199',
'U':'15 25 49 59 88 89 92 135 147 161 162 190',
'S':'8 13 14 18 23 24 29 61 109 118 173 177 178 179 185',
'H':'5 8 13 18 21 24 29 30 35 101 178',
'Q':'109 110 127 156 170 172 185 186',
'T':'13 14 18 23 24 29 49 118 128 172',
'K':'46 61 87 93',
'E':'39 204 208',
'D':'23 49 118 120',
}
rows=[json.loads(l) for l in open('D:/Omar Games/games/025-espresso-tycoon/_work/reviews/raw.jsonl',encoding='utf-8')]
d={r['n']:r for r in rows if (r.get('n') or '').startswith('N')}
S={k:{'N'+x for x in v.split()} for k,v in T.items()}
for k,v in S.items():
    miss=[x for x in v if x not in d]
    assert not miss,(k,miss)
    assert len(v)==len(T[k].split()),('dup',k)
for k,v in sorted(S.items(),key=lambda kv:-len(kv[1])):
    print(k,len(v),'helpful',sum(d[x].get('helpful') or 0 for x in v))
print('texts',len(d),'helpful all',sum(r.get('helpful') or 0 for r in d.values()))
neg=[r for r in rows if r.get('kind') in ('negative','neg') or (r.get('n') or '').startswith('N')]
print('kinds',sorted({str(r.get('kind')) for r in rows}))
print('refunded N-numbered',sum(1 for r in d.values() if r.get('refunded')))
print(rows[0]['date'],type(rows[0]['date']))

print('--- refunds and hours')
allneg=[r for r in rows if r['kind']=='negative']
print('all neg',len(allneg),'refunded',sum(1 for r in allneg if r.get('refunded')))
import statistics
for key in ('hours_then','hours_total'):
    h=[r[key] for r in allneg if r.get(key) is not None]
    print(key,len(h),statistics.median(h))
print('--- months')
from collections import OrderedDict
M=OrderedDict()
for r in sorted(rows,key=lambda r:r['date']):
    M.setdefault(r['date'][:7],[]).append(r)
for m,v in M.items():
    pos=sum(1 for r in v if r['kind']=='positive'); n=len(v)
    negids=[r['n'] for r in v if r['kind']=='negative' and (r.get('n') or '').startswith('N')]
    c={k:sum(1 for x in negids if x in S[k]) for k in ('R','AI','P','G','PR','X','U','M','S','K')}
    top=', '.join('%s %d'%(k,c[k]) for k in sorted(c,key=lambda k:-c[k]) if c[k])
    if m in ('2023-12','2024-05','2024-06','2024-11','2025-03','2025-06','2025-10','2025-12'): print(m,'%d%%'%round(100*pos/n),n,'negtext',len(negids),'|',top)
ids=[r['n'] for r in rows if r['date'].startswith('2026') and r['kind']=='negative' and (r.get('n') or '').startswith('N')]
c={k:sum(1 for x in ids if x in S[k]) for k in ('R','AI','P','G','PR','X','U','M','S','K')}
print('2026',len(ids),sorted(c.items(),key=lambda kv:-kv[1]))
for m in ('2025-03','2025-06'):
    for r in rows:
        if r['date'].startswith(m) and r['kind']=='negative' and (r.get('n') or '').startswith('N'):
            print(m,r['n'],[k for k in S if r['n'] in S[k]],re.sub(r'\s+',' ',r['text'])[:90])
ids=[r['n'] for r in rows if r['date']>='2025' and r['kind']=='negative' and (r.get('n') or '').startswith('N')]
print('2025-26',len(ids),{k:sum(1 for x in ids if x in S[k]) for k in ('R','AI','V','P','G','PR','X')})
import re as _re
for name,p in [('update',r'(?i)update|roadmap|abandon|更新|업데이트|обновлен|アップデート|actualiz|mise à jour|aktualis')]:
    h=[r for r in rows if r['date']>='2025' and r['kind']=='negative' and (r.get('n') or '').startswith('N') and _re.search(p,r.get('text') or '')]
    print(name,[(r['n'],_re.sub(r'\s+',' ',r['text'])[max(0,_re.search(p,_re.sub(r'\s+',' ',r['text'])).start()-40):][:100]) for r in h])
