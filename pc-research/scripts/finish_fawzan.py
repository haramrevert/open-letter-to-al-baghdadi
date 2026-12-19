"""Fill gaps from copies fetched earlier today, add YouTube audio to the log, rewrite index.txt."""
import json, os, shutil, sys, time, glob
sys.stdout.reconfigure(encoding='utf-8')
B = 'D:/claude/baghdadi-letter/'; O = B + 'sources/fawzan/'; log = json.load(open(O + 'log.json', encoding='utf-8'))
st = lambda p: time.strftime('%Y-%m-%d %H:%M:%S', time.localtime(os.path.getmtime(p)))
for name, src in {'secondhand/www-aljazeera-net_20260126025602.html': 'aj2015.html', 'secondhand/albawabhnews_live.html': 'bawaba.html'}.items():
    s = B + 'raw/fawzan/' + src
    if log[name]['status'] != 'saved' and os.path.exists(s):
        shutil.copy2(s, O + name); log[name].update(status='saved', bytes=os.path.getsize(s), at=st(s))
for p in glob.glob(O + 'audio/youtube_*.m4a'):
    v = os.path.basename(p)[8:19]; log['audio/' + os.path.basename(p)] = {'url': 'https://www.youtube.com/watch?v=' + v, 'status': 'saved', 'bytes': os.path.getsize(p), 'at': st(p)}
json.dump(log, open(O + 'log.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
with open(O + 'index.txt', 'w', encoding='utf-8-sig') as f:
    for k, v in log.items(): f.write(f"{k}\n  {v['url']}\n  {v['status']} | {v.get('bytes', 0)} bytes | retrieved {v.get('at', '-')} (local time)\n")
print(len(log), 'entries;', [(k, v['status']) for k, v in log.items() if v['status'] != 'saved'])
