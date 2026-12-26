import re,json,sys
sys.stdout.reconfigure(encoding='utf-8')
rv=[json.loads(l) for l in open('D:/Omar Games/games/028-animal-shelter-simulator/_work/reviews/raw.jsonl',encoding='utf-8')]
pos=[d for d in rv if d['kind']=='positive']
cute=r'cute|cutie|adorabl|adorable|sweet|lovely|precious|милы|милот|мил[оа]|прелест|очаров|可爱|可愛|萌|かわい|可愛い|귀여|귀엽|süß|süss|niedlich|knuffig|putzig|mignon|chou\b|tiern|lind[oa]s?\b|bonit|hermos|fofo|fofin|fofinh|fofur|fofis|słodk|urocz|tatlı|sevimli|roztomil|cute|carin|dolci|schattig|söt|gulli|söpö|aranyos|cuki|милі|น่ารัก|dễ thương|ya cute'
r=re.compile(cute,re.I)
h=[d for d in pos if r.search(d['text'])]
love=r'love (the )?animals|love (dogs|cats|horses)|animal lover|liebe tiere|tierlieb|люблю животных|喜欢动物|喜歡動物|動物好き|동물.{0,6}(좋아|사랑)|amante de los animales|j.aime les animaux|amo (os )?animais|kocham zwierz'
r2=re.compile(love,re.I)
h2=[d for d in pos if r.search(d['text']) or r2.search(d['text'])]
print(len(pos),len(h),len(h2))
import random
random.seed(7)
non=[d for d in pos if not (r.search(d['text']) or r2.search(d['text']))]
print('non',len(non))
for d in random.sample(non,40):
    print(d['n'],d['language'][:3],d['text'][:200].replace('\n',' '))
