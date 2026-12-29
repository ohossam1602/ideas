p='tmp/count.py'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
r(r"|\bбаг|багов|",r"|\bбаг(и|ов|а|ом|ами|ах|аный|аная|ану\w+|ов\w+|у|ую|нут\w*)?\b|")
r(r"卡bug|BUG)|\bbug|çök|dondu",r"卡bug|BUG)|\bbug(lar\w*|lı\w*|a|u|ı|dan|da)?\b|çök(me|tü|üy|er)|dondu")
r(r"\bhack|banea","hackers?\\b|banea")
r(r"|(\bsom\b|sons\b|",r"|(\bsom\b|")
r(r"memor(y|ies)|nostalg|childhood|years? (later|ago)|good old|\bremember\b",r"\bmemories\b|good memory|nostalg|childhood|years later|good old")
r(r"(memória|nostalg",r"(boas? memórias?|nostalg")
r(r"|refund|(цен|",r"|(want|wish|get|give|asked?|need)( \w+){0,3} (a |my )?(refund|money back)|(цен|")
r(r"(涨价|退款|不值|太贵|原价|退钱)",r"(涨价|不值|太贵|退钱)")
r(r"D01 swarms':('N',r'",r"D01 swarms':('N',r'overwhelm|relentless|(constant|endless|never.?ending|continu\w+|non-?stop)\w*( \w+){0,4} (attack|raid|enem|cannibal|mutant|wave|fight|harass)|(cannibal|mutant|enem|savage|native)\w*( \w+){0,6} (constantly|every (day|night|few|couple|time|\d+)|non-?stop|over and over|again and again|all the time|nonstop|keep (com|attack|spawn))|(野人|怪)\S{0,15}(骚扰|拆家|围|一波|一群|越来越多|刷新太)|(骚扰|一波)\S{0,8}(野人|怪)|(yamyam|yerli)\w*[^.]{0,30}(sürekli|durmadan|her (gün|gece)|bitm)|(caníbal|canibal)\S*[^.]{0,40}(toda|cada|sempre|siempre|a cada)|(Kannibal|Mutant)\w*[^.]{0,40}(ständig|dauernd|jede[nr]? (Tag|Nacht)|alle)|(식인종|원주민)[^.]{0,20}(계속|매일|끝없)|(каннибал|абориг|туземц|мутант|дикар)\w*[^.]{0,40}(кажд\w+ (день|ноч|\d)|бесконеч|постоянн|без конца)|")
open(p,'w').write(s)
