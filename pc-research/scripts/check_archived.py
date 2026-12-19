import re, sys, html
sys.stdout.reconfigure(encoding='utf-8')
d = 'D:/claude/baghdadi-letter/raw/fawzan/'
for k in ['yt_soN0', 'yt_LVAN']:
    t = open(d + k + '.html', encoding='utf-8').read()
    print(k, re.findall(r'<title>(.*?)</title>', t)[:1], 'captionTracks' in t)
    print('  ', re.findall(r'\\?"shortDescription\\?":\\?"(.*?)\\?"', t)[:1])
    print('  ', re.findall(r'\\?"(ownerChannelName|publishDate|lengthSeconds)\\?":\\?"(.*?)\\?"', t)[:4])
t = html.unescape(re.sub(r'<[^>]+>', ' ', open(d + 'aj2015.html', encoding='utf-8').read()))
for m in list(re.finditer('الرق جزء من', t))[:2]: print('AJ', re.sub(r'\s+', ' ', t[max(0, m.start()-200):m.end()+300]))
t = html.unescape(re.sub(r'<[^>]+>', ' ', open(d + 'wnd.html', encoding='utf-8').read()))
for m in list(re.finditer('(?i)slavery is (a )?part of', t))[:3]: print('WND', re.sub(r'\s+', ' ', t[max(0, m.start()-150):m.end()+150]))
