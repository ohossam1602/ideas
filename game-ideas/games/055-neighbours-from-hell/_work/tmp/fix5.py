import sys
sys.stdout.reconfigure(encoding="utf-8")
p = r"D:/Omar Games/games/055-neighbours-from-hell/_work/tmp/mk12.py"
t = open(p, encoding="utf-8", newline="").read()
start = t.index("# Steam review calls for the remaster")
end = t.index('out.append("## Known only from a search result')
new = '''# Steam review calls (Valve's documented interface)
api = [r for r in okrows if "IUserReviewsService" in r[0]]
if api:
    out.append("## Steam review interface")
    out.append("")
    out.append("| Address | What came from it |")
    out.append("|---|---|")
    for url, date, status in api:
        u = urllib.parse.unquote(url)
        if '"num_per_page":1,' in u:
            what = "Review totals (originals)" if '"appid":260750' in u else "Review totals (remaster)"
        elif '"review_type":2' in u:
            what = "Remaster negative reviews, one page of up to 100 (all 266 were fetched over three pages)"
        elif '"review_type":1' in u:
            what = "Remaster positive reviews, the newest 100"
        else:
            what = "Remaster most helpful English reviews, 100"
        out.append("| %s | %s |" % (W(url), what))
    out.append("")

'''
t = t[:start] + new + t[end:]
open(p, "w", encoding="utf-8", newline="").write(t)
print("done")
