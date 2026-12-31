# uzun ilce makaleleri: ilceuzun/*.txt; kisa giris (x['m']) + uzun metin birlikte sayilir
UZI={};EKS=[]
for f in sorted(glob.glob(S+'mim/ilceuzun/*.txt')):
  for b in open(f).read().split('@')[1:]:
    n,t=b.split('\n',1);l=UZI.setdefault(n.strip('+ '),[])
    for z in t.split('\n'):
      z=z.strip().replace("'",'’')
      if not z:continue
      k=len(z)-len(z.lstrip('#'))
      if k:l.append([k+1,z[k:].strip(),[]])
      else:l[-1][2].append(z)
assert set(UZI)<=set(ILS),set(UZI)-set(ILS)
def uzun_ilce(x,ft,kisa=0):
  a=x['a'];L=[[2,b,p.split('</p><p>')] for b,p in x['m']]+([] if kisa else UZI.get(a,[]))
  # merak edilenler ve kapanis en sona
  sona=[];ana=[];bl=[]
  for z in L:
    if z[0]==2:bl.append([z])
    else:bl[-1].append(z)
  for b in bl:(sona if 'merak edilenler' in b[0][1] else ana).append(b)
  h={}
  for b in sona:
    if h:h['b']+=b[1:]
    else:h['b']=b
  bl=ana+([h['b']] if h else [])
  kel=sum(len(z[1].split())+sum(len(p.split()) for p in z[2]) for b in bl for z in b)
  tamam=kel>=2500
  if a in UZI and not tamam and not kisa:EKS.append((a,2500-kel));return uzun_ilce(x,ft,1)
  bas=[b[0][1] for b in bl];assert len(set(bas))==len(bas),(a,'ayni baslik')
  o='';son=2;yer={max(2,len(bl)//4):0,len(bl)*3//5:1} if tamam else {}
  for i,b in enumerate(bl):
    if i in yer:
      g,c=ft[yer[i]][:2];o+=f'<figure class="ar">{im(g,a+" cam filmi: "+c)}<figcaption>{c}</figcaption></figure>'
    son=2
    for k,t,ps in b:
      k=min(k,son+1);son=k;o+=f'<h{k}'+(f' id="b{i+1}"' if k==2 else '')+f'>{t}</h{k}>'+''.join(f'<p>{p}</p>' for p in ps)
  if tamam:print(a,kel,'kelime')
  return (icindekiler(bas) if tamam else '')+o
