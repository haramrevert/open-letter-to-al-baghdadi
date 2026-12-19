import re, sys, html, os
sys.stdout.reconfigure(encoding='utf-8')
for n, ks in {'2352': ['جهاد الطلب ثابت بالكتاب والسنة', 'عهد حرم قتالهم', 'إجبار الناس على الدخول في الإسلام'], '10295': ['مرتد', 'بكفره'], '16211': ['حرية الأديان', 'إلا دين الإسلام', 'من لم يكفر المشركين']}.items():
    t = open(f'D:/claude/baghdadi-letter/raw/fawzan/recheck_{n}.html', encoding='utf-8', errors='replace').read()
    t = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', t))); print('==', n, len(t))
    for k in ks:
        i = t.find(k); print('  ', k, '->', t[max(0, i-90):i+110] if i >= 0 else 'NOT FOUND')
