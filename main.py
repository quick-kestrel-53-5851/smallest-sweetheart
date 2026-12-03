import os,json,re
M={'happy':'yay','sad':'sorry','tired':'rest','anxious':'breathe','angry':'vent','excited':'thrilling','lonely':'company','bored':'game'}
W=lambda s:re.findall(r'[^\W_]+',s)
I=os.environ.get('MAKEFUN_INPUT_DIR','/input')
O=os.environ.get('MAKEFUN_OUTPUT_DIR','/output')
os.makedirs(O,exist_ok=True)
for f in sorted(os.listdir(I)):
 if f.endswith('.in'):
  d=json.load(open(os.path.join(I,f),encoding='utf-8'))
  m={w.lower() for w in W(d['message']) if len(w)>=3}
  u=[h[6:] for h in d['history'] if h.startswith('user: ')]
  r=[]
  for l in u:
   if any(len(w)>=3 and w.lower() in m for w in W(l)):
    for w in W(l):
     if w[0].isupper() and w!='I' and w not in r:r.append(w)
  n=[w for w in W(d['message']) if w[0].isupper() and w!='I']
  p=d['name']+', '+M[d['mood']]+"! I'm here, always"+(' - I remember '+', '.join(r)+'.' if r else '')
  open(os.path.join(O,f[:-3]+'.out'),'w',encoding='utf-8').write(json.dumps({'reply':p,'remember':[' '.join(n)] if n else []},ensure_ascii=False)+'\n')
