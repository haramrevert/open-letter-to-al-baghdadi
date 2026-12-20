import sys,re,subprocess,html as H
b,p=sys.argv[1],sys.argv[2]; pat=sys.argv[3] if len(sys.argv)>3 else None; w=int(sys.argv[4]) if len(sys.argv)>4 else 600
h=subprocess.run(['curl','-s','-m','40',f'https://shamela.ws/book/{b}/{p}'],capture_output=True,text=True).stdout
i=h.find('class="nass'); x=h[i:] if i>=0 else h
x=re.sub(r'<script.*?</script>','',x,flags=re.S); x=re.sub(r'</p>|<br ?/?>','\n',x); x=H.unescape(re.sub(r'<[^>]+>','',x))
x=x[:x.find('المكتبة الشاملة الحديثة')] if 'المكتبة الشاملة الحديثة' in x else x
if pat:
  D=re.compile(r'[\u064b-\u0652\u0670]'); y=D.sub('',x)
  for m in re.finditer(pat,y): print('...',y[max(0,m.start()-w):m.end()+w],'...\n')
else: print(x[:6000])
