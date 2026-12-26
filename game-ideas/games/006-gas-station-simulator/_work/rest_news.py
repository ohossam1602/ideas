import re,json,glob
news=open('steam/news.md',encoding='utf-8').read()
i=news.index('## Texts (long ones shortened)')
parts=re.split(r'\n### (?=\d{4}-\d\d-\d\d  )',news[i:])[1:]
known={}
for p in parts:
    h,_,b=p.partition('\n'); known[h[12:].strip()]=b
out=[]
for f in sorted(glob.glob('pages/store-steampowered-com-events-ajax*.txt')):
    t=open(f,encoding='utf-8').read()
    a=t.index('{'); 
    try: d=json.loads(t[a:])
    except Exception as e:
        print(f,e); continue
    for ev in d['events']:
        b=ev['announcement_body']; head=b['headline'].strip(); body=b['body']
        body=re.sub(r'\[/?(b|i|u|h\d|list|olist|url[^\]]*|strike|noparse|p|c|quote[^\]]*|table|tr|td|th)\]','',body)
        body=re.sub(r'\[\*\]','- ',body); body=re.sub(r'\[/\*\]','',body); body=re.sub(r'\[img[^\]]*\](.*?\[/img\])?','',body); body=re.sub(r'\[previewyoutube[^\]]*\].*?\[/previewyoutube\]','',body)
        k=known.get(head,'')
        # find the point where known text ends
        tail=re.sub(r'\s+',' ',k)[-60:-5].strip()
        flat=re.sub(r'[ \t]+',' ',body)
        flat2=re.sub(r'\s+',' ',body)
        j=flat2.find(tail)
        rest=flat2[j:] if j>=0 else flat2[3000:]
        out.append((b['posttime'],head,rest))
out.sort()
open('news_rest.txt','w',encoding='utf-8',newline='\n').write('\n\n'.join(f'### {h}\n{r}' for _,h,r in out))
print(len(out),sum(len(r) for _,_,r in out))
