from concurrent.futures import ThreadPoolExecutor
from fontTools import subset
from fontTools.ttLib import TTFont
from fontTools.merge import Merger
import subprocess,glob
FX=S+'mim/gorsel/';os.makedirs(FX,exist_ok=True)
def kc(n):
  i=Image.open(S+'g/'+n+'.webp').convert('RGB');w,h=i.size
  G=[x for x in GEN if x<w]+[min(w,1400)] if w<=1100 else GEN
  for x in G:
    p=FX+f'{n}-{x}.webp'
    if not os.path.exists(p):(i if x==w else i.resize((x,round(h*x/w)),Image.LANCZOS)).save(p,quality=66 if x<800 else 62,method=6)
    shutil.copy(p,O+'assets/img/')
with ThreadPoolExecutor(8) as e:list(e.map(kc,used))
# yazi tipi: yalnizca sitede gecen harfler
P_=[p for p in glob.glob(O+'**/index.html',recursive=True)];T_=''.join(open(p).read() for p in P_)
CH=''.join(sorted(set(T_)|set(chr(c) for c in range(32,127))|set('çğıöşüÇĞİÖŞÜâîû’“”–…')))
ff=re.findall(r'@font-face\{.*?\}|@font-face \{.*?\}',css,re.S)
fc='';PL=''
for x in('latin','latin-ext'):
  f0=TTFont(S+'mim/'+x+'.woff2');c=[a for a in CH if ord(a) in f0.getBestCmap()]
  if x=='latin-ext':c=[a for a in c if ord(a)>255]
  o=subset.Options();o.flavor='woff2';o.layout_features=['kern','mark','mkmk','ccmp','locl'];o.hinting=False;s_=subset.Subsetter(o);s_.populate(text=''.join(c));s_.subset(f0);f0.flavor='woff2';f0.save(O+f'assets/font/{x}.woff2')
  if x=='latin':ur='U+0-FF,U+2010-2030'
  else:ur='U+100-17F,U+20BA'
  fc+=f"@font-face{{font-family:Archivo;font-weight:400 700;font-stretch:100% 125%;font-display:swap;src:url(@assets/font/{x}.woff2) format('woff2');unicode-range:{ur}}}"
fc+="@font-face{font-family:Yedek;src:local('Arial');size-adjust:101%}"
c2=css
for x in ff:c2=c2.replace(x,'')
c2=re.sub(r'/\*.*?\*/','',c2,flags=re.S).replace('Archivo,sans-serif','Archivo,Yedek,sans-serif')
c2+='''.mt article{min-width:0}.mt article>div>table,.tk table{width:100%;border-collapse:collapse;font-size:16.5px}.tk{overflow-x:auto;margin:20px 0;border:1px solid var(--c);border-radius:16px}a.tk{border:0;overflow:visible}.tk th{background:var(--z);text-align:left}.tk td,.tk th{padding:13px 16px;border-bottom:1px solid var(--c);vertical-align:top}.tk tr:last-child td{border:0}.mt article p+p{margin-top:14px}.mt article ul,.mt article ol{margin:14px 0;padding-left:22px;list-style:disc;font-size:18px;line-height:1.7;max-width:64ch}.mt article ol{list-style:decimal}.mt article li{margin:6px 0}.mt article p a,.mt article li a,.fq p a{color:var(--a);text-decoration:underline;text-underline-offset:3px}.mt h2{scroll-margin-top:96px}
.ks{background:var(--z);border-radius:20px;padding:24px;margin-bottom:40px}.ks b{font-size:19px}.ks p{margin-top:6px}.ar{margin:36px 0}.ar img{height:auto;aspect-ratio:16/8;border-radius:20px}.mt .kyn{font-size:15.5px;color:var(--g)}
.gr2{margin:26px 0;border:1px solid var(--c);border-radius:20px;padding:24px}.gr2 figcaption{font-weight:600;font-size:18px}.lej{display:flex;flex-wrap:wrap;gap:4px 8px;align-items:center;margin:10px 0 14px;font-size:15.5px}.lej i{width:14px;height:14px;border-radius:4px}.lej i+i,.lej .k2{margin-left:10px}.k1{background:var(--a)}.k2{background:var(--s)}.br{display:grid;grid-template-columns:150px 1fr;gap:14px;align-items:center;padding:8px 0;font-size:16px}.br b{display:block;height:11px;border-radius:6px}.br b+b{margin-top:5px}.gr2 small{display:block;margin-top:12px;color:var(--g);font-size:14.5px}
.ic1{border:1px solid var(--c);border-radius:20px;padding:20px 24px}.ic1 summary{font-weight:600;font-size:20px;cursor:pointer}.mt aside .ic1 li{display:block;padding:0}.ic1 li a{display:block;padding:7px 0;line-height:1.4}.ic1 li a:hover,.mt aside li a:hover{color:var(--a)}.f2{columns:2;column-gap:28px}.f2 li{break-inside:avoid}footer .w{grid-template-columns:5fr 6fr 4fr!important}.sm ul{width:580px;padding:10px;max-height:calc(100vh - 110px);overflow-y:auto}.sm li a{padding:8px 14px}.gr .hz,.gr .bl{margin-top:0}.s{content-visibility:auto;contain-intrinsic-size:auto 700px}main>.s:nth-child(-n+3),#teklif{content-visibility:visible}
@media(max-width:1000px){footer .w{grid-template-columns:minmax(0,1fr)!important}.br{grid-template-columns:112px 1fr}.tk td,.tk th{padding:11px 12px}.ks{padding:20px}.gr2{padding:18px}.mt article ul,.mt article ol{font-size:17.5px}.f2 li>*{padding:9px 0}.mt aside li a{padding:6px 0;display:inline-block}}'''
def mn(t):
  t=re.sub(r'\s+',' ',t);t=re.sub(r'\s*([{};,])\s*',r'\1',t);return re.sub(r';}','}',t).strip()
c2=mn(fc+c2);os.remove(O+'assets/ada.css') if os.path.exists(O+'assets/ada.css') else 0
yk=0
for p in P_:
  t=open(p).read();d='' if p==O+'index.html' else '../'
  t=t.replace('class="gr"><figcaption','class="gr2"><figcaption').replace('No: 4, Kağıthane','No: 4/8, Kağıthane')
  t=t.replace('<meta name="robots" content="noindex">','')
  # ilk gorsel: oncelikli
  m=re.search(r'<img [^>]*>',t[t.index('<main>'):])
  yol='' if d=='' else os.path.relpath(p,O)[:-10];u=ALAN+'/'+yol
  pre=''
  if m:
    ust=t[t.index('<main>'):].index(m[0])<t[t.index('<main>'):].index('</section>')
    y=m[0].replace(' loading="lazy" decoding="async"',' fetchpriority="high"').replace('calc(100vw - 32px), 390px','calc(100vw - 32px), '+('560px' if ust else '390px'));t=t.replace(m[0],y,1)
    pre=f'<link rel="preload" as="image" imagesrcset="{re.search("srcset=.([^\"]*)",y)[1]}" imagesizes="{re.search("sizes=.([^\"]*)",y)[1]}" fetchpriority="high">'
    og=re.search(r'img/([\w-]+?)-\d+\.webp',y)[1]
  else:og='temsili-8'
  w0=Image.open(S+'g/'+og+'.webp').size[0];gg=max(x for x in GEN+[w0] if os.path.exists(O+f'assets/img/{og}-{x}.webp')) if any(os.path.exists(O+f'assets/img/{og}-{x}.webp') for x in GEN) else 760
  ti=re.search('<title>(.*?)</title>',t)[1];ds=re.search('name="description" content="(.*?)"',t)[1]
  hd=f'<style>{c2.replace("@assets",d+"assets")}</style>'
  t=re.sub(r'<link rel="stylesheet"[^>]*>',lambda _:hd,t)
  can='' if 'rel="canonical"' in t else f'<link rel="canonical" href="{u}">'
  t=t.replace('</title>',f'</title>{can}{pre}<link rel="preload" href="{d}assets/font/latin.woff2" as="font" type="font/woff2" crossorigin><meta name="theme-color" content="#081729"><meta property="og:type" content="{"article" if '"@type": "Article"' in t else "website"}"><meta property="og:locale" content="tr_TR"><meta property="og:site_name" content="Ada Cam Filmi"><meta property="og:title" content="{ti}"><meta property="og:description" content="{ds}"><meta property="og:url" content="{u}"><meta property="og:image" content="{ALAN}/assets/img/{og}-{gg}.webp"><meta name="twitter:card" content="summary_large_image">',1)
  open(p,'w').write(t)
SM=''
for p in sorted(P_):
  t=open(p).read();r_=os.path.relpath(p,O)[:-10];g=list(dict.fromkeys(re.findall(r'<img src="[^"]*?assets/img/([\w-]+\.webp)"',t[t.index('<main>'):t.index('</main>')])))[:6]
  SM+=f'<url><loc>{ALAN}/{r_}</loc><lastmod>2026-12-31</lastmod>'+''.join(f'<image:image><image:loc>{ALAN}/assets/img/{x}</image:loc></image:image>' for x in g)+'</url>\n'
open(O+'sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n'+SM+'</urlset>\n')
for e,h in YON.items():
  assert os.path.exists(O+h+'/index.html') and not os.path.exists(O+e),(e,h);os.makedirs(O+e)
  open(O+e+'/index.html','w').write(f'<!doctype html><html lang="tr"><head><meta charset="utf-8"><title>Yönlendiriliyor</title><link rel="canonical" href="{ALAN}/{h}/"><meta http-equiv="refresh" content="0;url=../{h}/"></head><body><a href="../{h}/">Sayfaya git</a></body></html>')
for x in('404.html','.nojekyll'):shutil.copy(S+'yayin/'+x,O)
BOT=[('Google','Googlebot'),('Google Gorseller','Googlebot-Image'),('Bing','Bingbot'),('Yahoo','Slurp'),('Yandex','YandexBot'),('Yandex Gorseller','YandexImages'),('Apple (Safari, Siri, Spotlight)','Applebot'),('DuckDuckGo','DuckDuckBot'),('Diger tum botlar','*')]
open(O+'robots.txt','w').write('# Ada Cam Filmi - https://adacamfilmi.com\n\n'+''.join(f'# {a}\nUser-agent: {b}\nAllow: /\n\n' for a,b in BOT)+f'Sitemap: {ALAN}/sitemap.xml\n')
open(O+'CNAME','w').write('adacamfilmi.com')
print(len(P_),'sayfa',len(YON),'yonlendirme; css',len(c2),'font',[os.path.getsize(p) for p in glob.glob(O+'assets/font/*')])
