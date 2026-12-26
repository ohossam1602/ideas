# all reviews with words about the look, with context of each hit (rating forms left out by hand afterwards)
import json,io,re,sys
sys.stdout.reconfigure(encoding='utf-8')
rx=re.compile(r"graphic|art ?style|visual|cartoon|\bugly\b|aesthetic|low[- ]poly|character models|textures?\b|look(s|ing)? (cheap|ugly|goofy|funny|stupid|great|good|nice|bad|like (shit|crap|ass|roblox))|roblox|gr[aá]fico|gr[aá]fica|graphisme|grafik|stil\b|графи|графон|стил|визуал|画面|画风|グラフ|그래픽|oprawa",re.I)
n=0
for l in io.open('D:/Omar Games/games/002-schedule-i/_work/reviews/raw.jsonl',encoding='utf-8'):
    r=json.loads(l); t=r['text'].replace('\n',' / ')
    m=list(rx.finditer(t))
    if not m: continue
    n+=1
    parts=[];last=-1
    for x in m[:4]:
        a=max(0,x.start()-70); b=min(len(t),x.end()+80)
        if a<last: a=last
        if b>a: parts.append(t[a:b]); last=b
    print(f"{r['n']} h{r['helpful']} {r['language'][:3]} | "+' ... '.join(parts))
print('COUNT',n)
