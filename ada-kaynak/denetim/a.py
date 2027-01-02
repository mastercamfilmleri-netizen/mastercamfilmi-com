import re,json,collections,urllib.request,concurrent.futures as cf,html,itertools,sys
A='https://adacamfilmi.com/'
class N(urllib.request.HTTPRedirectHandler):
  def redirect_request(*a):return None
op=urllib.request.build_opener(N)
def get(u):
  for _ in range(3):
    try:
      r=op.open(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0 (site-audit)'}),timeout=20);return r.status,dict(r.headers),r.read()
    except urllib.error.HTTPError as e:return e.code,dict(e.headers),e.read()
    except Exception as e:er=e
  return 0,{'err':str(er)},b''
print('--- sunucu')
for u in('http://adacamfilmi.com/','http://www.adacamfilmi.com/','https://www.adacamfilmi.com/',A+'index.html',A+'kagithane-cam-filmi',A+'yok-boyle-sayfa/',A+'robots.txt',A+'sitemap.xml',A+'kargo-ile-gonderim/',A+'favicon.ico',A+'site.webmanifest',A+'llms.txt'):
  s,h,b=get(u);print(s,u,'->',h.get('Location',''),h.get('Content-Type',''),len(b))
print(get(A+'robots.txt')[2].decode())
sm=get(A+'sitemap.xml')[2].decode();L=re.findall('<loc>(.*?)</loc>',sm);print('harita',len(L),len(set(L)),'lastmod',collections.Counter(re.findall('<lastmod>(.*?)</lastmod>',sm)),'image',sm.count('<image:loc>'));print(sm[:500])
import xml.dom.minidom;xml.dom.minidom.parseString(sm)
pg={u:get(u) for u in []}
with cf.ThreadPoolExecutor(12) as e:pg=dict(zip(L,e.map(get,L)))
print('200 olmayan',[u for u,v in pg.items() if v[0]!=200])
T={u:v[2].decode() for u,v in pg.items()};json.dump(T,open('denetim/t.json','w'))
D=collections.defaultdict(list);ti={};de={};gel=collections.Counter();gl=collections.defaultdict(set);dis=collections.Counter();alt=0;imgs=set();anc=collections.defaultdict(set)
from urllib.parse import urljoin,urldefrag
for u,t in T.items():
  g=lambda r:re.findall(r,t,re.S);s=u[len(A):]
  x=g('<title>(.*?)</title>');ti[u]=html.unescape(x[0]);len(x)!=1 and D['title sayisi'].append(s)
  x=g('<meta name="description" content="(.*?)"');de[u]=html.unescape(x[0]) if x else '';len(x)!=1 and D['desc sayisi'].append(s)
  if len(ti[u])>62:D['title>62'].append((s,len(ti[u])))
  if not 110<=len(de[u])<=160:D['desc uzunluk'].append((s,len(de[u])))
  if g('rel="canonical" href="(.*?)"')!=[u]:D['canonical'].append(s)
  if 'noindex' in t:D['noindex'].append(s)
  if len(g('<h1[ >]'))!=1:D['h1'].append(s)
  hs=[int(a) for a in re.findall(r'<h([1-6])[ >]',t)]
  if any(b-a>1 for a,b in zip(hs,hs[1:])):D['baslik atlama'].append(s)
  if '<html lang="tr"' not in t:D['lang'].append(s)
  if 'name="viewport"' not in t:D['viewport'].append(s)
  ids=re.findall(r'\sid="([^"]+)"',t);du=[k for k,v in collections.Counter(ids).items() if v>1]
  if du:D['tekrar id'].append((s,du))
  for i in re.findall('<img[^>]*>',t):
    if 'alt=' not in i:D['alt yok'].append(s)
    if 'width=' not in i:D['olcu yok'].append(s)
    for z in re.findall(r'(?:src|srcset)="([^"]+)"',i):
      for q in z.split(','):imgs.add(urljoin(u,q.strip().split(' ')[0]))
  for og in g('property="og:image" content="(.*?)"'):imgs.add(og)
  if 'http://' in re.sub(r'http://www\.w3\.org|http://schema\.org|http://www\.sitemaps','',t):D['http link'].append(s)
  for a,tx in re.findall(r'<a [^>]*?href="([^"]*)"[^>]*>(.*?)</a>',t,re.S):
    a=html.unescape(a)
    if a.startswith(('tel:','mailto:')):continue
    f,fr=urldefrag(urljoin(u,a))
    if f.startswith(A):
      if f not in T:D['harita disi ic link'].append((s,f))
      elif fr and not re.search(rf'id="{re.escape(fr)}"',T[f]):D['kirik capa'].append((s,a))
      if f!=u:gl[f].add(u)
      tx=re.sub('<[^>]+>','',tx).strip();anc[f].add(tx)
      if not tx and 'aria-label' not in t:D['bos link metni'].append((s,a))
    else:dis[f.split('?')[0]]+=1
  for j in g(r'<script type="application/ld\+json">(.*?)</script>'):
    try:json.loads(j)
    except Exception as e:D['jsonld'].append((s,str(e)))
for n,m in(('title',ti),('desc',de)):
  c=collections.Counter(m.values());D['tekrar '+n]=[k for k,v in c.items() if v>1]
# tiklama derinligi
q={A:0};o=[A];out=collections.defaultdict(set)
for f,S in gl.items():
  for x in S:out[x].add(f)
for x in o:
  for y in out[x]:
    if y not in q:q[y]=q[x]+1;o.append(y)
print('derinlik',collections.Counter(q.values()),'ulasilamayan',[u for u in T if u not in q]);print('en az link alan',sorted((len(gl[u]),u[len(A):]) for u in T)[:12])
for k,v in D.items():
  if v:print(k,len(v),v[:6])
with cf.ThreadPoolExecutor(12) as e:R=list(e.map(lambda i:(i,)+get(i)[:2],sorted(imgs)))
print('gorsel',len(R),'bozuk',[r[:2] for r in R if r[1]!=200][:5],'buyuk',[(r[0][len(A):],int(r[2].get('Content-Length',0))//1024) for r in R if int(r[2].get('Content-Length',0))>200000][:8]);print('dis link',dis)
print('sayfa KB',sorted((len(t.encode())//1024,u[len(A):]) for u,t in T.items())[-4:])
