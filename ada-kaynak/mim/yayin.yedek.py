# ada-site2 -> uzak : noindex kaldirilir, canonical/og eklenir; CNAME, robots.txt, sitemap.xml, 404.html korunur
import re,os,shutil,glob
S='/tmp/claude-0/s/583914717325/scratchpad/';G=S+'ada-site2/';U=S+'uzak/';B='https://adacamfilmi.com/'
n=0
for f in sorted(glob.glob(G+'**/index.html',recursive=True)):
  r=os.path.relpath(f,G);t=open(f).read();y=open(U+r).read();h=y[:y.index('</head>')]
  t=re.sub(r'<meta name="robots" content="noindex[^"]*">','',t)
  if 'rel="canonical"' not in t:t=t.replace('</title>','</title>'+re.search(r'<link rel="canonical"[^>]*>',h)[0],1)
  if 'property="og:' not in t:t=t.replace('</head>',''.join(re.findall(r'<meta property="og:[^>]*>',h))+'</head>',1)
  assert t.count('rel="canonical"')==1 and 'noindex' not in t and t.count('og:url')==1,r
  open(U+r,'w').write(t);n+=1
for d,_,l in os.walk(G+'assets'):
  for x in l:
    q=U+os.path.relpath(os.path.join(d,x),G);os.makedirs(os.path.dirname(q),exist_ok=True);shutil.copyfile(os.path.join(d,x),q)
print(n,'sayfa')
