p='/home/user/gmwork/games/081-it-takes-two/00-overview.md'
s=open(p,encoding='utf-8').read()
def r(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
r('"(Steam, 2026-12-25)" = saved','(Steam, 2026-12-25) = saved')
r('pictures 003, 030, 052 (see `images/`)','pictures 003 (split), 046 (side), 030 (one shared picture)')
r('10 h (P306, P990 all scenes skipped: P963), 11 h','10 h (P306; P963 with all scenes skipped), 11 h')
r('\n(P990 played again after five years and gives no hours for the first run; the 10-hour figure stands for P306 and P963.)\n','')
r('Seven chapters of one to four hours each','Seven chapters of about one to four hours each (estimate from the whole length; P822 needed four hours for the space part alone)')
open(p,'w',encoding='utf-8').write(s)
