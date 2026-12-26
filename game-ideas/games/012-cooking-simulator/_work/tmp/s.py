import sys, json, re
sys.stdout.reconfigure(encoding='utf-8')
P=r"D:/Omar Games/games/012-cooking-simulator/_work/reviews/raw.jsonl"
rows=[json.loads(l) for l in open(P,encoding='utf-8') if l.strip()]
def main():
    # usage: s.py [N|P|A] regex [ctx] [max]
    kind=sys.argv[1]; rx=re.compile(sys.argv[2],re.I|re.S); ctx=int(sys.argv[3]) if len(sys.argv)>3 else 120; mx=int(sys.argv[4]) if len(sys.argv)>4 else 40
    n=0
    for r in rows:
        num=str(r.get('n'))
        if kind!='A' and not num.startswith(kind): continue
        t=r.get('text') or r.get('review') or ''
        m=rx.search(t)
        if m:
            n+=1
            if n<=mx:
                a=max(0,m.start()-ctx); b=min(len(t),m.end()+ctx)
                print(f"[{num} {r.get('date','')} {r.get('hours_then','')}h {r.get('language','')} h{r.get('helpful','')}] ..."+t[a:b].replace('\n',' ')+"...")
    print("COUNT",kind,sys.argv[2],n)
main()
