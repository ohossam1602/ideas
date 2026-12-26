import json, sys, re, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
R = {}
with open('D:/Omar Games/games/026-garden-life-a-cozy-simulator/_work/reviews/raw.jsonl', encoding='utf-8') as f:
    for line in f:
        d = json.loads(line)
        R[d['n']] = d
def show(n, w=900, ans=False):
    d = R.get(n)
    if not d:
        print(n, 'NOT FOUND'); return
    t = ' '.join(d['text'].split())
    print(f"{n} [{d['date']} {d['language']} h={d['hours_then']} help={d['helpful']} ref={d['refunded']}] {t[:w]}")
    if ans and d.get('developer_answer'):
        print('   ANSWER:', ' '.join(d['developer_answer'].split())[:600])
if __name__ == '__main__':
    args = sys.argv[1:]
    w = 900
    ans = False
    if args and args[0].startswith('-w'):
        w = int(args.pop(0)[2:])
    if args and args[0] == '-a':
        ans = True; args.pop(0)
    for a in args:
        show(a, w, ans)
