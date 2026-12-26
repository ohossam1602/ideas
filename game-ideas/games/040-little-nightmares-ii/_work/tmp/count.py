import json,re,sys
sys.stdout.reconfigure(encoding="utf-8")
R=[json.loads(l) for l in open('../reviews/raw.jsonl',encoding='utf-8')]
def c(name,pat,show=0):
    p=re.compile(pat,re.I)
    n=[r for r in R if r['kind']=='negative' and p.search(r['text'])]
    q=[r for r in R if r['kind']=='positive' and p.search(r['text'])]
    print(f'{name}: neg {len(n)} pos {len(q)}')
    for r in (n+q)[:show]:
        m=p.search(r['text']); i=m.start(); print('    ',r['n'],r['text'][max(0,i-70):i+110].replace('\n',' '))
c('steam deck',r'steam ?deck|стим ?дек')
c('enhanced edition',r'enhanced|улучшенн|增强版|加强版|強化版')
c('hospital/torch/dummy',r'hospital|flashlight|torch|mannequin|manikin|больниц|фонар|манекен|医院|手电|人偶|假人|模特|krankenhaus|taschenlampe|hôpital|lampe torche|병원|손전등|hastane|fener|lanterna|linterna')
c('weak guidance',r"no (hint|indication|direction|guidance)|not (obvious|clear|explained)|unclear|didn'?t know (what|where|how)|don'?t know (what|where|how)|figure out what|trial and error to find|没有提示|没提示|缺少提示|引导|непонятно|неочевидн|без подсказ|подсказок нет|keine hinweise|unklar|pas d'indication|sem dica|sin pista")
c('gamepad remap',r'(rebind|remap|change|changing|custom\w*) .{0,40}(controller|gamepad|pad) .{0,20}(button|control|key)|(controller|gamepad) .{0,30}(cannot|can\'?t|no way to) .{0,15}(rebind|remap|change)',4)
c('keyboard reset',r'(keybind|key ?bind|binding|key map|settings).{0,60}(reset|revert|not sav|lost|go back|default)',4)
c('gamepad advised',r'(recommend|advis|suggest|need|use|get|play (it )?with) .{0,25}(controller|gamepad)|(手柄)(玩|推荐|建议)|геймпад')
print('---')
c('keyreset2',r'(改键|按键设置|键位).{0,40}(重置|还原|复原|失效|默认|没了|丢)|(重置|还原|复原).{0,20}(键位|按键)|(keys?|controls?|bindings?).{0,50}(reset|revert)|сбрасыва.{0,40}(управлен|настройк|клавиш)|(управлен|клавиш).{0,40}сбрасыва|(tecla|controles).{0,40}(reset|volta)',12)
c('padremap2',r'手柄.{0,20}(改键|不能改|无法改|改不了|按键)|(can\'?t|cannot|no way|unable|doesn\'?t let).{0,30}(remap|rebind|change|customi[sz]e|configure).{0,30}(controls?|buttons?|controller|gamepad)|(remap|rebind).{0,25}(controller|gamepad|pad)|(переназнач|изменить).{0,30}(геймпад|кнопк)|(cannot|can\'?t) (change|remap|rebind) (the )?(controls|buttons|keys)',14)
print('+++')
c('toy/key furnace bug',r'(toy|teddy|bunny|rabbit|玩偶|玩具|熊|兔|игрушк|мишк|spielzeug|peluche|brinquedo|juguete).{0,80}(key|钥匙|ключ|schlüssel|clé|chave|llave|furnace|焚化|炉|печ)|(key|钥匙|ключ).{0,60}(not (appear|spawn|drop)|没有出现|不出现|没掉|не появ)')
c('crank bug',r'(crank|摇柄|摇把|手柄|曲柄|рукоятк|kurbel|manivelle|manivela).{0,60}(miss|not there|disappear|bug|gone|没有|消失|不见|нет|пропал)|(miss|no|disappear|没有|消失|不见).{0,30}(crank|摇柄|摇把|曲柄)')
c('chess bug',r'(chess|rook|queen|king|棋|шахмат|ладь|schach|échecs|xadrez|ajedrez).{0,90}(miss|disappear|invisible|bug|gone|fell|没|消失|不见|пропа|исчез|卡)|(miss|invisible).{0,30}(chess)')
c('lift bug',r'(elevator|lift|电梯|升降|лифт|aufzug|ascenseur).{0,60}(bug|stuck|broke|not (come|work|arriv)|卡|没|застр|не (приех|работ))')
print('###')
c('credits min',r'(credit|片尾|字幕|титр|crédit).{0,80}(\d+ ?(min|分钟|минут))|(\d+ ?(min|分钟|минут)).{0,60}(credit|片尾|字幕|титр)',12)
c('two player wish',r'(co-?op|coop|two player|2 player|双人|联机|合作|вдвоем|кооп)',0)
print('@@@')
c('deck battery',r'(deck|掌机).{0,200}(batter|hour|续航|小时)',8)
