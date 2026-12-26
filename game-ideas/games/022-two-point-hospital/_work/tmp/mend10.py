import io, sys

f = sys.argv[1] + '/_work/tmp/make12.py'
t = io.open(f, encoding='utf-8', newline='').read()
R = []


def r(old, new):
    R.append((old, new))


r(' ("segmentnext", "guide", "pages gone (410); star goals only from the search engine\'s extracts"),',
  ' ("web.archive.org/web/2022/https://segmentnext.com", "guide", "archived copy of a gone guide page: star goals"),\n'
  ' ("web.archive.org/web/2019/https://segmentnext.com", "guide", "archived copy of a gone guide page: star goals"),\n'
  ' ("web.archive.org/cdx", "guide", "list of the archived copies of the gone guide pages"),\n'
  ' ("segmentnext", "guide", "page gone (410); the archived copy was read where one was found"),')
r('SN = SegmentNext star goals seen only as search-engine extracts (the pages are gone)',
  'SN = SegmentNext star goals (the pages are gone; read in their archived copies at web.archive.org)')
r('| SegmentNext level pages (gone); TrueAchievements, Epic, PSNProfiles, GameFAQs, Neoseeker and ldby09 (refused) | a complete list of star goals per hospital; the goals in file 02 come from search extracts, guides and pictures, and many add-on levels are "not found" |',
  '| TrueAchievements, Epic, PSNProfiles, GameFAQs, Neoseeker and ldby09 (refused); SegmentNext has no pages for the packs from Close Encounters on | the star goals of the packs from Close Encounters on, except two single stars read off pictures |')
r('Web searches were used only to find pages. Where a figure comes from a search engine\'s extract of a page that could not be opened (SegmentNext, and the doubtful third star of Grockle Bay), the files say so.',
  'Web searches were used only to find pages.')

for old, new in R:
    n = t.count(old)
    if n != 1:
        print('NOT APPLIED', n, old[:80])
        continue
    t = t.replace(old, new)

# a failed archive fetch gave nothing
old = '        if sub in url:\n            got[g].append((url, date, answer, what))\n'
new = ('        if sub in url:\n'
       '            if url.startswith("https://web.archive.org") and answer != "OK":\n'
       '                what = "nothing (the archive answered with an error)"\n'
       '            got[g].append((url, date, answer, what))\n')
if '\r\n' in t:
    old, new = old.replace('\n', '\r\n'), new.replace('\n', '\r\n')
if t.count(old) == 1:
    t = t.replace(old, new)
else:
    print('NOT APPLIED loop', t.count(old))
io.open(f, 'w', encoding='utf-8', newline='').write(t)
print('done')
