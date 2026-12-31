# ada-site2 -> uzak : noindex kaldirilir, canonical/og eklenir; CNAME, robots.txt, sitemap.xml, 404.html korunur
import re,os,shutil,glob
S='/tmp/claude-0/s/583914717325/scratchpad/';G=S+'ada-site2/';U=S+'uzak-taslak/';B='https://adacamfilmi.com/'
n=0
for f in sorted(glob.glob(G+'**/index.html',recursive=True)):
  r=os.path.relpath(f,G);t=open(f).read();y=open(U+r).read() if os.path.exists(U+r) else '';h=y[:y.index('</head>')] if y else ''
  t=re.sub(r'<meta name="robots" content="noindex[^"]*">','',t)
  if 'rel="canonical"' not in t:t=t.replace('</title>','</title>'+re.search(r'<link rel="canonical"[^>]*>',h)[0],1)
  if 'property="og:' not in t:
    c=re.search(r'rel="canonical" href="([^"]+)"',t)[1];ti=re.search('<title>(.*?)</title>',t)[1];de=re.search(r'name="description" content="([^"]*)"',t)[1];g=re.search(r'assets/img/([^"]+)"',t[t.index('<main'):]);g=g[1] if g else 'temsili-8.webp'
    h=''.join(f'<meta property="og:{a}" content="{b}">' for a,b in(('type','website'),('locale','tr_TR'),('title',ti),('description',de),('url',c),('image',B+'assets/img/'+g)))
  if 'property="og:' not in t:t=t.replace('</head>',''.join(re.findall(r'<meta property="og:[^>]*>',h))+'</head>',1)
  assert t.count('rel="canonical"')==1 and 'noindex' not in t and t.count('og:url')==1,r
  os.makedirs(os.path.dirname(U+r),exist_ok=True);open(U+r,'w').write(t);n+=1
for d,_,l in os.walk(G+'assets'):
  for x in l:
    q=U+os.path.relpath(os.path.join(d,x),G);os.makedirs(os.path.dirname(q),exist_ok=True);shutil.copyfile(os.path.join(d,x),q)
print(n,'sayfa')
m=open(U+'sitemap.xml').read();v=set(re.findall('<loc>(.*?)</loc>',m))
e=[B+os.path.relpath(os.path.dirname(f),G)+'/' for f in sorted(glob.glob(G+'*/index.html'))]
m=m.replace('</urlset>',''.join(f'<url><loc>{u}</loc></url>\n' for u in e if u not in v)+'</urlset>');open(U+'sitemap.xml','w').write(m);print(m.count('<loc>'),'harita')
