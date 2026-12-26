exec(open('chk_snip.py',encoding='utf-8').read().split("show('N60'")[0])
def s(n,pat,w=90,k=1):
    t=rv[n]['text']; c=0
    for m in re.finditer(pat,t,re.I):
        print('==',n,'..',t[max(0,m.start()-w):m.end()+w].replace('\n',' ')); c+=1
        if c>=k: break
    if not c:
        a=rv[n].get('developer_answer') or ''
        m=re.search(pat,a,re.I)
        if m: print('==',n,'ANSWER..',a[max(0,m.start()-w):m.end()+w].replace('\n',' '))
        else: print('==',n,'NO MATCH',len(t),len(a))
s('P642',r'feeder|automat|кормушк|авто')
s('P290',r'13|office')
s('P897',r'full|vet food|ulcer|voll|сыт|корм')
s('P882',r'mission|quest|story')
s('N327',r'DLC|cure|clinic|treat')
s('P474',r'20|30|lag')
s('P21',r'planed|planned|scope')
s('N464',r'stor(y|ies)|story|histor|three|3|five|5')
s('P499',r'perfect days')
s('P700',r'lost|passed|died|comfort|pet|умер')
s('P809',r'lost|passed|died|comfort|pet|умер')
s('P630',r'сладк|sweet|спасти|приют|умер|собак')
s('P736',r'parents|children|kids|pet')
s('N163',r'crocodile|krokodyl|croco|鳄|крокодил')
s('P297',r'music|podcast|stream')
s('P834',r'podcast|music|musik|hud')
s('P611',r'tablet|notif')
s('P490',r'pop|tutorial|appear|window')
s('P197',r'save|interval|sauvegard|存档|保存')
s('P904',r'167|save')
s('N288',r'DLC|save')
s('P550',r'reset|posicion|posición|cargar|guardar')
s('P863',r'code|letter|english|английск|код')
s('N286',r'中文|字|乱码|框')
s('P40',r'中文|乱码|□|框')
s('P986',r'clinic|DLC|klinik|whole|complete|целост|完整')
s('N505',r'camera|scanner|aparat|skaner')
s('P21',r'people|employee|visitor')
