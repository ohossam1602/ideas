# checks "(N299, 24 h, February 2021, 16 helpful" in 08 and 09 against all.json
import json,re
R={r['n']:r for r in json.load(open('all.json'))}; MO='January February March April May June July August September October November December'.split(); k=bad=0
for f in('08-what-players-liked.md','09-what-players-disliked.md'):
    for m in re.finditer(r'\(([NP]\d+), (under 1|[\d,]+) h, (\w+) (\d{4})((?:, [^()]*)?)\)',open('../../../'+f).read()):
        r=R[m[1]]; h=r['hours_then'] if r.get('hours_then') is not None else r['hours_total']; hs='under 1' if h<0.95 else f'{int(h+0.5):,}'; d=r['date']
        w=[]; k+=1
        if hs!=m[2]: w.append(f'hours {h}')
        if (MO[int(d[5:7])-1],d[:4])!=(m[3],m[4]): w.append(d[:10])
        x=re.search(r'([\d,]+) helpful',m[5]); x=int(x[1].replace(',','')) if x else None
        if (x or 0)!=r['helpful'] and not(x is None and r['helpful']<8): w.append(f'helpful {r["helpful"]}')
        if ('translated' in m[5])!=(r['language']!='english'): w.append(r['language'])
        if w: bad+=1; print(f[:2],m[0],w)
print('metas',k,'bad',bad)
