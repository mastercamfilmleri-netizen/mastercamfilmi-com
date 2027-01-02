import json,re,html,collections,itertools
A='https://adacamfilmi.com/';T=json.load(open('denetim/t.json'))
def main(t):
  m=t[t.index('<main'):t.index('</main>')];return m
def tx(s):return re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>',' ',re.sub(r'<(script|style|svg).*?</\1>',' ',s,flags=re.S)))).strip()
P=collections.defaultdict(list);W={}
SH={}
for u,t in T.items():
  s=u[len(A):];m=main(t)
  for p in set(tx(x) for x in re.findall(r'<(?:p|dd|td|li)[ >].*?</(?:p|dd|td|li)>',m,re.S)):
    if len(p.split())>=12:P[p].append(s)
  w=re.findall(r'\w+',' '.join(tx(x) for x in re.findall(r'<p[ >].*?</p>',m,re.S)).lower());W[s]=len(w);SH[s]={tuple(w[i:i+5]) for i in range(len(w)-4)}
print('kisa sayfa',sorted((v,k) for k,v in W.items())[:10])
R=sorted(((len(v),k) for k,v in P.items() if len(v)>1),reverse=True);print('tekrar eden paragraf',len(R))
for n,k in R[:28]:print(n,k[:170])
print('benzerlik');S=[]
for a,b in itertools.combinations(SH,2):
  if SH[a] and SH[b]:S.append((len(SH[a]&SH[b])/min(len(SH[a]),len(SH[b])),a,b))
S.sort(reverse=True);print([(round(x,2),a,b) for x,a,b in S[:12]]);il=[x for x in S if x[0]>.3];print('>%30:',len(il))
import statistics;print('ortanca',round(statistics.median(x[0] for x in S),3))
ty=collections.Counter()
for u,t in T.items():
  for j in re.findall(r'<script type="application/ld\+json">(.*?)</script>',t,re.S):
    d=json.loads(j)
    for x in(d if isinstance(d,list) else d.get('@graph',[d])):ty[x.get('@type') if isinstance(x.get('@type'),str) else str(x.get('@type'))]+=1
print(ty)
for s in('','iletisim/','aynali-cam-filmi/','mugla-cam-filmi/','guvenlik-cam-filmi/'):
  print('\n##',s)
  for j in re.findall(r'<script type="application/ld\+json">(.*?)</script>',T[A+s],re.S):print(j[:1500])
al=collections.Counter(a for t in T.values() for a in set(re.findall(r'alt="([^"]*)"',main(t))));print('\nbos alt',al['']);print(sum(len(a)>125 for a in al))
print('=====BUYUK SAYFA BENZERLIK',[(round(x,2),a,b) for x,a,b in S if min(W[a],W[b])>1000][:8])
