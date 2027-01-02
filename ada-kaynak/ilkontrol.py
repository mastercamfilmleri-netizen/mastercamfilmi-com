# il makaleleri hizli denetim: kelime, baslik, uzunluk, gecersiz link/gorsel, sayfalar arasi tekrar cumle
import glob,re,os,collections
S='/tmp/claude-0/s/583914717325/scratchpad/';R=collections.defaultdict(set);n=0;K=open(S+'mim/kargo.py').read()
SL=set(os.listdir(S+'ada-son'))|{'montaj-ve-kargo-ile-gonderim'}
for f in sorted(glob.glob(S+'mim/il/*.txt')):
  t=open(f).read();a=os.path.basename(f)[:-4];H=[];G=[];gov=[];n+=1
  for z in t.split('\n'):
    m=re.match(r'([@TDHLNKC?!]) (.*)|@(.*)',z)
    if z[:1]=='@':
      p=z[1:].split('|');g=p[3]
      if p[0] not in K:H.append('il adi?')
      G.append(g);continue
    if m and m[1]=='!':gov.append(m[2].split('|')[1]);G.append(m[2].split('|')[0]);continue
    if m:
      if m[1]=='T' and not 45<=len(m[2])<=75:H.append(f'T{len(m[2])}')
      if m[1]=='D' and not 110<=len(m[2])<=160:H.append(f'D{len(m[2])}')
      continue
    gov.append(re.sub(r'^#+ |^- ','',z))
  for g in G:
    if not os.path.exists(S+f'g/{g}.webp'):H.append('gorsel '+g)
  L=re.findall(r'\]\(([^)]+)\)',t)
  for l in L:
    if l[0]!='#' and l not in SL:H.append('link '+l)
  x=re.sub(r'\[([^\]]+)\]\([^)]+\)',r'\1',' '.join(gov));w=len(x.split())
  for c in re.split(r'(?<=[.?!])\s+',x):
    if len(c.split())>=7:R[c.strip()].add(a)
  o=0
  for h in re.findall('^(#+) ',t,re.M):
    v={1:1,2:2}.get(len(h),3)
    if v>o+1:H.append('baslik atlama')
    o=v
  C=len(re.findall('^C ',t,re.M));Q=len(re.findall(r'^\? ',t,re.M))
  if C!=4:H.append(f'C{C}')
  if Q<5:H.append(f'?{Q}')
  if len(re.findall('^! ',t,re.M))<3:H.append('gorsel<3')
  if len(L)<10:H.append(f'link{len(L)}')
  if w<2500:H.append(f'KISA {w}')
  print(a,w,'link',len(L),' '.join(H))
T=[(c,s) for c,s in R.items() if len(s)>1];print(n,'il; tekrar cumle',len(T));[print('  ',sorted(s),c[:110]) for c,s in T[:8]]
