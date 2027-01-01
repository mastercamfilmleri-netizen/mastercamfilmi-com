import re,glob,os,collections
O='/tmp/claude-0/s/583914717325/scratchpad/ada-son/';P=glob.glob(O+'**/*.html',recursive=True);T={p:open(p).read() for p in P};br=0;n=0;ti=collections.Counter();de=collections.Counter();out=[]
for p,t in T.items():
  if '404' in p or '/google' in p:continue
  if 'http-equiv="refresh"' in t:continue
  ti[re.search('<title>(.*?)</title>',t)[1]]+=1;de[re.search('description" content="(.*?)"',t)[1]]+=1
  assert len(re.findall('<h1',t))==1,p
  H=[int(x) for x in re.findall(r'<h([1-6])',t[t.index('<main'):t.index('</main>')])]
  for a,b in zip(H,H[1:]):
    if b>a+1:out.append((os.path.relpath(p,O),a,b));break
  L=re.findall(r'(?:href|src)="([^"]+)"',t)+[x.split()[0] for s in re.findall(r'srcset="([^"]+)"',t) for x in s.split(',')]
  for l in L:
    if re.match(r'(https?:|tel:|mailto:|data:)',l):continue
    n+=1;f,_,h=l.partition('#');f=f.split('?')[0];q=os.path.normpath(os.path.join(os.path.dirname(p),f)) if f else p
    if os.path.isdir(q):q+='/index.html'
    if not os.path.exists(q) or (h and f'id="{h}"' not in T.get(q,'')):br+=1;print('KIRIK',p[len(O):],l)
  for x in re.findall(r'(?:https://adacamfilmi.com/)(assets/[^"]+)',t):assert os.path.exists(O+x),x
  if p[len(O):].split('/')[0] in [os.path.dirname(x[len(O):]) for x in glob.glob(O+'*-cam-filmi/index.html')][:]:
    a=re.search('<article>(.*?)</article>',t,re.S)
    if a and '-v' in os.sys.argv:print(p[len(O):-11],len(re.sub('<[^>]+>',' ',a[1]).split()),'kelime',a[1].count('class="il"'),'ic link')
print(len(T),'dosya',n,'baglanti',br,'kirik; tekrar baslik',[x for x,c in ti.items() if c>1],'aciklama',[x for x,c in de.items() if c>1],'uzun',max(map(len,ti)),'baslik atlama',out[:5],len(out))
