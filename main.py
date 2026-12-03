import glob,json,os,re
M={'happy':'yay','sad':'sorry','tired':'rest','anxious':'breathe','angry':'vent','excited':'thrilling','lonely':'company','bored':'game'}
W=re.compile(r'[^\W_]+').findall
def N(s):return[w for w in W(s)if w!='I'and w[0].isupper()]
def s(c):
 n=c['name'];m=c['message'];h=c['history']
 u=[x[6:]for x in h if x[:6]=='user: ']
 p=[x[11:]for x in h if x[:11]=='companion: ']
 w={x.lower()for x in W(m)if len(x)>2}
 r=[]
 for l in u:
  if any(len(x)>2 and x.lower()in w for x in W(l)):
   for y in N(l):
    if y not in r:r.append(y)
 t=f"Oh {n}, {M[c['mood']]}"
 if r:t+=f"! I remember {' and '.join(r)}."
 else:t+='!'
 while p and[x.lower()for x in W(t)]==[x.lower()for x in W(p[-1])]:t+=' again'
 e='';b=[]
 for y in N(m):
  if e and len(e)+1+len(y)>90:b.append(e);e=''
  e=e+' '+y if e else y
 if e:b.append(e)
 return{'reply':t,'remember':b[:10]}
I=os.getenv('MAKEFUN_INPUT_DIR')or('/input'if os.path.isdir('/input')else'input')
O=os.getenv('MAKEFUN_OUTPUT_DIR')or('/output'if os.path.isdir('/output')else'output')
os.makedirs(O,exist_ok=True)
for f in sorted(glob.glob(I+'/*.in')):
 d=json.load(open(f,encoding='utf-8'))
 open(O+'/'+os.path.basename(f)[:-3]+'.out','w',encoding='utf-8').write(json.dumps(s(d),ensure_ascii=False)+'\n')
