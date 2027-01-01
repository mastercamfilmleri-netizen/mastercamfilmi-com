import re,glob,os,html,json,collections as C
from urllib.parse import urljoin,urlparse
O='/tmp/claude-0/s/583914717325/scratchpad/ada-son/';P={}
for p in glob.glob(O+'**/index.html',recursive=True):
  t=open(p).read()
  if 'http-equiv="refresh"' in t:continue
  P['/'+os.path.relpath(p,O)[:-10]]=t
tx=lambda x:re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>',' ',x))).strip()
gel=C.defaultdict(C.Counter);ic=C.defaultdict(set);anc=C.defaultdict(C.Counter);cik={};hep=C.defaultdict(set);dis=C.Counter();bos=C.Counter()
ILC=[u for u in P if u.endswith('-cam-filmi/') and u.strip('/')[:-10] not in 'aynali buzlu kumlama dekoratif ofis isyeri balkon ev bina gunes-kontrol iceriyi-gostermeyen'.split()]
for u,t in P.items():
  m=t[t.index('<main'):t.index('</main>')];n=0
  for a,x in re.findall(r'<a\b([^>]*)>(.*?)</a>',t,re.S):
    h=re.search('href="([^"]*)"',a)[1]
    y=urlparse(urljoin('http://x'+u,html.unescape(h)))
    if y.netloc!='x':dis[y.netloc or y.scheme]+=1;continue
    hep[y.path].add(u)
    if not tx(x) and 'aria-label' not in a:bos[u]+=1
  for a,x in re.findall(r'<a\b([^>]*)>(.*?)</a>',m,re.S):
    y=urlparse(urljoin('http://x'+u,re.search('href="([^"]*)"',a)[1]))
    if y.netloc=='x' and y.path!=u:gel[y.path][u]+=1;anc[y.path][tx(x).lower()]+=1;n+=1
    if y.netloc=='x' and 'class="il"' in a:ic[y.path].add(u)
  cik[u]=n
print('sayfa',len(P),'dis',dict(dis),'bos link',dict(bos))
print('\n== baslik/H')
for u,t in sorted(P.items()):
  m=t[t.index('<main'):t.index('</main>')];H=re.findall(r'<h([1-6])[^>]*>(.*?)</h\1>',m,re.S);c=C.Counter(k for k,_ in H)
  ti=tx(re.search('<title>(.*?)</title>',t)[1]);d=html.unescape(re.search('name="description" content="(.*?)"',t)[1])
  h2=[tx(x) for k,x in H if k=='2'];kw=sum('film' in x.lower() for x in h2)
  print(u,'t',len(ti),'d',len(d),'H',dict(c),'h2film',kw,'/',len(h2),'gelen',len(gel[u]),'metinici',len(ic[u]),'cikan',cik[u],'img',m.count('<img'),'altsiz',len(re.findall('alt=""',m)),'ld',sorted(set(re.findall(r'"@type": "(\w+)"',t)))if u not in ILC[1:] else '')
print('\n== ana sayfa basliklari')
m=P['/'];m=m[m.index('<main'):m.index('</main>')]
for k,x in re.findall(r'<h([1-6])[^>]*>(.*?)</h\1>',m,re.S):print('  '*int(k),'H'+k,tx(x))
print('\n== anchor');[print(u,anc[u].most_common(6)) for u in P if u not in ILC];[print(u,anc[u].most_common(6)) for u in ILC[:3]]
# benzer paragraf
pr=C.defaultdict(set)
for u,t in P.items():
  for x in re.findall(r'<p>(.*?)</p>',t[t.index('<main'):t.index('</main>')],re.S):
    x=tx(x)
    if len(x)>80:pr[x].add(u)
print('\n== 2+ sayfada ayni paragraf',sum(len(v)>1 for v in pr.values()));[print(len(v),x[:110]) for x,v in sorted(pr.items(),key=lambda z:-len(z[1]))[:12] if len(v)>1]
print('H2 tekrar');hh=C.Counter(tx(x) for t in P.values() for x in re.findall(r'<h2[^>]*>(.*?)</h2>',t,re.S));print([z for z in hh.most_common(14)])
