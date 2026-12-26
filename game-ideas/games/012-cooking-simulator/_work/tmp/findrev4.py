exec(open('tmp/findrev.py',encoding='utf-8').read().split("f('grats'")[0])
for y in (2019,):
    f('d15',r'15.{0,4}(日|天|day|дн|Tag|gün|jour|día|dni|일)|(day|день|jour|día|dzień) ?15',y,None,6,70)
    f('d18',r'18.{0,4}(日|天|day|дн|Tag|gün|jour|día|dni|일)|(day|день|jour|día|dzień) ?18',y,None,6,70)
f('d20',r'20.{0,4}(日|天|day)|day ?20',2022,None,8,70)
f('h10',r'10.{0,4}(時間|小时|hour|hrs|Std|час|시간)|(five|5).{0,20}(stars?|星).{0,40}(10|ten)',2021,None,12,70)
f('h8',r'\b8 ?(h|hours|Std\.?|Stunden)\b',2023,None,8,70)
