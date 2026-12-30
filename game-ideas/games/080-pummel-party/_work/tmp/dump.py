import json,re
L=[json.loads(l) for l in open('/home/claude/gmwork/games/080-pummel-party/_work/reviews/raw.jsonl')]
out=[];cur='';i=0
def flush():
    global cur,i
    i+=1;open(f'/home/claude/gmwork/games/080-pummel-party/_work/tmp/full-{i:02d}.txt','w').write(cur);cur=''
for r in L:
    t=re.sub(r'\s*\n\s*',' / ',r['text']).strip()
    s=f"[{r['n']}|{r['date'][2:7]}|{r['hours_then']}h|{r['language'][:3]}{'|REF' if r['refunded'] else ''}] {t}"
    if r['developer_answer']: s+=' <<DEV: '+re.sub(r'\s+',' ',r['developer_answer'])+'>>'
    if len(cur.encode())+len(s.encode())>62000: flush()
    cur+=s+'\n'
flush()
