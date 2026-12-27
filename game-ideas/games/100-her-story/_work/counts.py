"""counts.py            table of all counts: point, hits among the 697 English bad and 500 English good reviews
counts.py KEY SIDE N W  prints N hits by chance (seed 7) of one side (N or P), W characters round the word
counts.py all           counts over all languages (other games named, learning English, translation), with review numbers"""
import json,os,re,sys,random
R=[json.loads(l) for l in open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'reviews','raw.jsonl'),encoding='utf-8')]
R=[x for x in R if x.get('n')]; E=[x for x in R if x['language']=='english']
K={
'9-1':r"\b(with)?in (the first |about |under |less than |only |like )?(a few|a couple( of)?|\d+|five|ten|fifteen|twenty|thirty)(-\d+)? (min|search|clip|video|quer)\w*|(\d+|five|ten|fifteen|twenty|thirty|few) (min\w*|clips|videos|searches) in\b|(too|very|so|way|really|pretty|rather) (early|quick(ly)?|fast|soon)\b",
'9-1b':r"\bblank\b",
'9-2':r"\bbor(ing|ed|es?|edom)\b|repetit\w*|repetative|tedi(ous|um)|monoton\w*|\bdull\b|\bchore\b|\bgrind\w*|\bslog\b",
'9-3':r"(no|any|real|proper|satisfying|unsatisfying|disappointing|abrupt|clear|definitive|actual) (ending|conclusion|resolution|closure|payoff|end)\b|anti-?clima\w*|\bclosure\b|never (tells|confirms|know)",
'9-4':r"delete session|session data|(delet|wip|eras|reset)\w*[^.]{0,60}(progress|game|save|everything|data)|(progress|save|everything)[^.]{0,40}(delet|wip|eras|reset)\w*",
'9-5':r"\b(sorting|to sort|sort (the|your|my|them|by|clips|videos)|re-?arrang\w*|re-?order\w*|swap\w*|dragging|to drag|organi[sz]\w*)|user session|session (list|data|videos)|(saved|stored) (clips|videos)|(clip|video) (list|bar)|(remove|delete|clear) [^.]{0,20}(clips|videos)",
'9-6':r"(not|n't|n’t|hardly|barely|isnt|isn t) (really |even |actually |exactly |much of |necessarily )*(a |an |really a )?(real |actual |video ?|proper )?(game|gameplay)\b|no (real |actual )?game ?play|\bnot a game\b|lack of game ?play",
'9-7':r"random(ly)? (word|term|key|guess|typ|search)\w*|(typ|guess|search|try)ing [^.]{0,30}(random|common|every|any) [^.]{0,12}word\w*|filler|(one|two|three|1|2|3|few)[- ]?(-?\d )?second(s)?( long)?( clip| video)?",
'9-8':r"(first|only|limit\w*|max\w*|just|top|to|show\w*|see|up to) (the )?(first |to )?(five|5)\b( (result|clip|video|entr|hit|at a time)\w*)?",
'9-9':r"codec|(video|clip|movie)s? (do ?n.t|does ?n.t|won.t|wouldn.t|would not|did ?n.t|not|weren.t|never|refuse\w*|fail\w*) (to )?(play|load|work|run|show)\w*|crash\w*|black screen|(does|do|did|will|would|could|can)( not|n.t|nt) (even )?(run|launch|start|work)\b|unplayable|\bmac(os|book)?\b|\blags?\b|freez\w*|no audio|no video",
'9-10':r"clich\w*|predictab\w*|ridiculous\w*|unbelievab\w*|implausib\w*|far-?fetched|unoriginal|\btrope\w*|contrived|soap opera|\bsilly\b|absurd\w*|convoluted",
'9-11':r"\bact(ing|ress(es)?|or|ors)\b|performance\w*|seifert",
'9-16':r"over-?(rated|hyped|praised)|\bhype\w*|(so many|all the|won|win\w*|critical|great|positive|rave) (\w+ )?(awards?|praise|reviews?|acclaim)|\bawards?\b",
'9-16b':r"too short|\bshort\b|price\w*|\bworth (it|the|\$|£|\d)|full price|re-?play\w*|expensive|overpriced|on sale",
'8-2':r"\b(unique\w*|original(ity)?|innovat\w*|novel|different|fresh|refreshing|never (seen|played|experienced))\b",
'8-3':r"(own|any|different|every|random|non-?linear|unique) (pace|order|way|path|speed|terms)\b|non-?linear\w*|out of order|each (player|person)|every (player|person|playthrough)|no two",
'8-4':r"detective\w*|sleuth\w*|investigat\w*",
'8-5':r"\b(my|your|a|with) (wife|husband|girlfriend|boyfriend|gf|bf|partner|spouse|so|friends?|brother|sister|mom|mum|dad|family|son|daughter|fianc\w*|significant other|roommate|flatmate)\b|co-?op\b|together with|(play\w*|with) (it )?(with )?(someone|somebody|others|another person)",
'8-6':r"pen (and|&|n) ?(a )?(pad|paper|note)\w*|pencil|note-?(book|pad)s?|(tak|took|writ|wrote|jot)\w* (\w+ ){0,3}notes?\b|\bnotes\b",
'8-7':r"\btwist\w*|surpris\w*|re-?contextuali\w*|foreshadow\w*|\ba-?ha\b|subtle",
'8-8':r"(one|two|a single|single|1|2) (sitting|session|evening|go|night|day)s?\b|addict\w*|hooked|(couldn|could not|couldnt|can)['’]?t? (stop|put)|glued|all night|until \d|engross\w*|gripp\w*",
'8-9':r"interpret\w*|theor(y|ies|i[sz]e|i[sz]ing)|ambigu\w*|open[- ]ended|open to|(your|own) (own )?conclusions?|debat\w*",
'8-10':r"retro|nostalg\w*|\bcrt\b|(old|90.?s|windows|1990.?s) (\w+ )?(computer|pc|desktop|interface|os|monitor|machine)s?|atmospher\w*|scan ?lines?|\bglare\b",
'8-11':r"music\w*|sound\w*|soundtrack|audio|\bsongs?\b|piano",
'8-12a':r"\bshort\b|\blength\b|\b\d+(\.\d+)?( ?- ?\d+(\.\d+)?)? ?(hours?|hrs?)\b",
'8-12b':r"price\w*|\bsale\b|\bworth\b|\bcheap\w*|expensive|\$ ?\d|£ ?\d|bucks|dollars?",
'8-13':r"who you (are|really are)|\bsarah\b|who (is|am i|i was) (playing|you)|(your|player.?s?|own) (identity|role|character)|who (the player|i) (is|was|am)|\bdaughter\b",
}
def hits(s,k):
    p=re.compile(K[k],re.I); return [(x,m) for x in E if x['n'][0]==s for m in [p.search(x['text'])] if m]
A={'Telling Lies':r'telling lies','Immortality':r'immortality','Obra Dinn':r'obra ?dinn|奥伯拉丁|オブラ','Roottrees':r'roott?rees','Golden Idol':r'golden idol','Contradiction':r'contradiction[ :.-]+(spot|\bor unheard|instead|\.)|game called contradiction|get contradiction','Unheard':r'\bunheard\b|疑案追声','Hypnospace':r'hypnospace','Analogue':r'analogue','Lost Phone':r'lost phone','Simulacra':r'simulacra','Orwell':r'orwell','Gone Home':r'gone home','Shattered Memories':r'shattered memories','Silent Hill':r'silent hill|寂静岭','L.A. Noire':r'l\.? ?a\.? ?noire?','Dear Esther':r'dear esther','Memento':r'memento|мементо|メメント|记忆碎片','Emily is Away':r'emily is away','Lain':r'\blain\b','Aisle':r'\baisle\b','Device 6':r'device ?6','Dekker':r'dekker','Stories Untold':r'stories untold','Monkeys':r'feed the monkeys','TR-49':r'tr-?49'}
A['Lain']=r'experiments lain'
A['Roottrees']=r'roott?rees|鲁特里'
A['learning English']=r"听力|练.{0,6}(英语|英文)|(英语|英文).{0,6}(练|学习|水平.{0,4}提)|学(英语|英文)|(learn|improv|practi[cs])\w* (\w+ ){0,3}english|リスニング|英語の?勉強|учить английск|подтянуть.{0,15}англ|английск\w+ (\w+ )?(подтян|учи)|aprender ingl|practicar.{0,12}ingl|영어 ?(공부|듣기)|inglês.{0,20}(praticar|treinar)|(praticar|treinar).{0,20}inglês|ingilizce.{0,25}geli"
A['translation']=r"traduc|traduz|tradu[çz]|перевод|локализ|русск(ого|ий) язык|субтитр|中文|汉化|漢化|자막|한글|한국어|übersetz|deutsche|sous-titre|en français|español|portugu|legenda|altyazı|Türkçe|Turkish|napis|po polsku|translat|locali[sz]"
if sys.argv[1:]==['all']:
    for k,p in A.items():
        h=[x['n'] for x in R if re.search(p,x['text'],re.I)]; print(k,len(h),'bad',sum(n[0]=='N' for n in h),' '.join(h))
    sys.exit()
if len(sys.argv)==1:
    for k in K: print(k,'bad',len(hits('N',k)),'good',len(hits('P',k)))
    sys.exit()
k,s,n,w=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]); h=hits(s,k)
print('###',k,s,len(h),'hits'); random.seed(7)
if len(h)>n: h=random.sample(h,n)
for x,m in h: print(x['n']+':',x['text'][max(0,m.start()-w):m.end()+w].replace('\n',' '))
