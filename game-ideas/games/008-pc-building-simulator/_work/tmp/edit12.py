import glob,os
def rep(p,a,b,count=1):
    if len(p)==2: p=glob.glob(p+'-*.md')[0]
    t=open(p,encoding='utf-8',newline='').read()
    assert t.count(a)==count,(p,t.count(a),a[:80]); open(p,'w',encoding='utf-8',newline='').write(t.replace(a,b))
old='099-irratech-open-plan-with-tool-wall.jpg'
new='099-open-plan-suite-part-shape-wall.jpg'
os.rename('images/'+old,'images/'+new)
rep('02'," Work rooms include a loft with a blue slide (`058`) and an open-plan office with standing desks, exercise balls and a wall of coloured part shapes (`099-irratech-open-plan-with-tool-wall.jpg`)."," Work rooms include a loft with a blue slide (`058`).")
rep('02',"| table football, arcade machine, bean bags, pin board | 051, 052 |","| table football, arcade machine, bean bags, pin board, a wall of coloured part shapes, standing desks and exercise balls | 051, 052, 099 |")
rep('04',"patterned bean bag, blue slide; an open-plan room with a black wall of part shapes in purple, pink, orange and yellow | `056`, `057-irratech-bright-workshop.jpg`, `058-irratech-loft-with-slide.jpg`, `099-irratech-open-plan-with-tool-wall.jpg` |","patterned bean bag, blue slide | `056`, `057-irratech-bright-workshop.jpg`, `058-irratech-loft-with-slide.jpg` |")
rep('04',"| pipes, large hall | table football, arcade machine | `051-open-plan-office-wide.jpg`, `052-bean-bags-and-pinboard.jpg` |","| pipes, large hall | table football, arcade machine; a black wall with flat shapes of PC parts in purple, pink, orange and yellow | `051-open-plan-office-wide.jpg`, `052-bean-bags-and-pinboard.jpg`, `"+new+"` |")
ix='images/index.md'
t=open(ix,encoding='utf-8',newline='').read()
i=t.index('| '+old); j=t.index('\n',i)
row=t[i:j]; url=row.split('|')[-2].strip()
t=t[:i]+'| '+new+" | place | The free Open-plan suite in the career game (the same room as 051, seen from the other side): rows of standing desks, big exercise balls, a black wall with flat shapes of PC parts (fans, a graphics card, panels) in purple, pink, orange and yellow, a table football and a round purple rug. | Flat part silhouettes in strong colours turn a plain back wall into a place mark that is cheap to build. | "+url+" |"+t[j:]
open(ix,'w',encoding='utf-8',newline='').write(t)
rep('_work/cand.json','"kept": "'+old+'"','"kept": "'+new+'"')
kt='_work/keep.txt'
t=open(kt,encoding='utf-8',newline='').read()
i=t.index('c166 |'); j=t.index('\n',i) if '\n' in t[i:] else len(t)
t=t[:i]+"c166 | place | open-plan-suite-part-shape-wall | The free Open-plan suite in the career game: standing desks, exercise balls, a wall with flat shapes of PC parts, table football, purple rug. | Flat part silhouettes in strong colours make a cheap place mark."+t[j:]
open(kt,'w',encoding='utf-8',newline='').write(t)
print('ok')
