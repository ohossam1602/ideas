exec(open('tmp/chk.py',encoding='utf-8').read())
for i in ['N1066','N136','N203','P31','P756','N436','P691','N529','N328','P466','P974','N1034','P780']:
    t=N[i]['text'].replace('\n',' ')
    hits=list(re.finditer(r'(level|lvl|уровн|seviye|nivel|niveau|Level|레벨|レベル|级|等级)\s*\.?\s*\d+|\d+\s*(級|级|уровн|level|lvl)|\d+\s*(hours|hrs|h\b|часов|ч\b|saat|horas|heures|時間|小时|시간)|day\s*\d+|\d+\s*days?',t,re.I))
    print(i, N[i]['hours_then'], '|', ' ; '.join(t[max(0,m.start()-30):m.end()+30] for m in hits[:4]))
