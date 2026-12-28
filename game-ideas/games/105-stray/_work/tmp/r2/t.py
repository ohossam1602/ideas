import json,re
R={r['n']:r for r in json.load(open('all.json'))}; C={}
for f in('codes-neg.tsv','codes-pos.tsv'):
    for l in open(f): n,c=l.rstrip('\n').split('\t'); C[n]=set(c.split())
def t(k,codes,d):
    b=[n for n in C if n[0]==k and C[n]&set(codes.split())]
    print(k,codes,len(b),{a:sum(bool(re.search(x,R[n]['text'],re.I)) for n in b) for a,x in d.items()})
deeds=dict(scratch=r'scratch|царап|точить|抓|爪|긁|griff|aranh|arañ|arranh|rasc|kratz|drap|引っ掻|爪とぎ|tırma',knock=r'knock|push(ing|ed)? .{0,25}off|drop|скид|сброс|рон|推|打翻|打碎|弄倒|떨어|renvers|derrub|tirar|umwerf|runter|zrzuc|落と',sleep=r'sleep|nap\b|naps|napp|spat|сп(а|и)ть|поспа|睡|잠|dorm|schlaf|spa[ćl]|寝|uyu',rub=r'rub|nuzzl|тере|тёр|потере|蹭|비비|frott|esfreg|frot|schmus|すり')
t('P','+k',deeds); t('P','+k +c +m +V',deeds); t('N','+k',deeds)
t('N','zu sn',dict(deadend='dead end|sackgasse|死胡同',shaking='shak|стрях|甩'))
t('P','+q',dict(after_work='after (a )?(long|hard|work)|stress|стресс|работ|压力|工作'))
t('N','lo',dict(map=r'\bmap\b|карт|地图|地圖|マップ|mapa|carte|karte',marker='marker|waypoint|指引|маркер|引导|任务'))
t('N','ga',dict(ws=r'walking sim|симулятор ходьбы|步行模拟|走路模拟|бродилк'))
t('P','+L',dict(gone=r'pass(ed)? away|died|lost|умер|去世|离开|死|murió|morreu|gestorben|perd|mort'))
t('P','+c',{}); t('P','wm',dict(sequel=r'sequel|stray 2|part 2|second part|вторая|втор|продолж|续|2代|第二|continua|secuela|suite',dlc=r'dlc|expansion|add-?on|длс|дополн'))
print('-----')
nm={'Momo':r'\bmomo|Момо|莫莫','Clementine':r'cl[eé]mentin|Клементин|克莱曼汀|克莱门|克萊','Doc':r'\bdoc\b|Док\b|博士|도크','Seamus':r'seamus|Шеймус|Симус|谢默斯|西莫|希默','Zbaltazar':r'z?balta[zs]ar|Бальта|巴尔塔|巴爾','Morusque':r'morusque|Морус|莫鲁|guitar|гитар|吉他','Elliot':r'elliot|Эллиот|埃利|艾略','Grandma':r'grandma|abuel|бабушк|奶奶|granny|vov[óo]','B-12':r'b-?12','Neco':r'\bneco\b','Midtown':r'midtown|中城|Мидтаун|Средн','Slums':r'slum|贫民窟|貧民窟|Трущоб|favela|スラム','Antvillage':r'ant ?village|蚁|蟻|Муравей','sewer':r'sewer|канализ|下水|esgoto|alcantar','deck':r'steam ?deck|стимдек|стим дек|дек[еа]?\b','dreamachine':'x{9}'}
for k in 'PN': print(k,{a:sum(bool(re.search(x,R[n]['text'],re.I)) for n in C if n[0]==k) for a,x in nm.items()})
t('P','+o',dict(deck=nm['deck'])); t('P','+t',dict(pad=r'controller|gamepad|геймпад|手柄|mando|controle|コントローラ|pad\b',kb=r'keyboard|mouse|клав|键盘|键鼠|teclado'))
t('P','+m',dict(purr='purr|мурл|мурч|呼噜|咕噜|schnurr|ronron|ゴロゴロ',button='button|кнопк|键|bot[aã]o|bot[oó]n|taste|touche'))
t('P','+a',dict(cyber='cyber|кибер|赛博|サイバー|ciber'));t('P','+g',dict(cyber='cyber|кибер|赛博|サイバー|ciber',neon='neon|неон|霓虹|ネオン',kowloon='kowloon|коулун|九龙|九龍',ani='animat|анимац|动画|动作'))
t('P','+L',dict(gone=r"pass(ed)? away|died|lost my|passing|loss|умер|не стало|потерял|去世|走了|死|murió|murio|fallecid|morreu|faleceu|gestorben|verlor|décéd|mort|perd[ií]|deuil|kaybett|öld|죽|떠|亡"))
