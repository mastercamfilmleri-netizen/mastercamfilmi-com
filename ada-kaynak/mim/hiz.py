import os
# ada-site2 -> ada-son : gorsel boyutlari, kucuk yazi tipi, satir ici css, on yukleme, og/twitter, gorsel haritasi
import re,os,glob,shutil,json
from concurrent.futures import ThreadPoolExecutor
from fontTools import subset
from fontTools.varLib import instancer
from fontTools.ttLib import TTFont
from PIL import Image,ImageOps
S='/tmp/claude-0/s/583914717325/scratchpad/';G=S+'ada-site2/';O=S+'ada-son/';ALAN='https://adacamfilmi.com';GEN=[200,360,480,660,860,1100]
shutil.rmtree(O,ignore_errors=True);shutil.copytree(G,O);shutil.rmtree(O+'assets/img');os.makedirs(O+'assets/img');os.makedirs(O+'assets/paylas')
FX=S+'mim/gorsel2/';os.makedirs(FX,exist_ok=True)
P_=sorted(glob.glob(O+'**/index.html',recursive=True));T_=[open(p).read() for p in P_]
used=sorted({x for t in T_ for x in re.findall(r'assets/img/([\w-]+)\.webp',t)});SZ={n:Image.open(S+'g/'+n+'.webp').size for n in used}
gn=lambda n:[x for x in GEN if x<SZ[n][0]*.93]+([SZ[n][0]] if SZ[n][0]<1100 else [])
def kc(n):
  i=Image.open(S+'g/'+n+'.webp').convert('RGB');w,h=i.size
  for x in gn(n):
    p=FX+f'{n}-{x}.webp'
    if not os.path.exists(p):(i if x==w else i.resize((x,round(h*x/w)),Image.LANCZOS)).save(p,quality=46 if n=='gunesli-cam-cepheli-bina' and x<800 else 60,method=6)
    shutil.copy(p,O+'assets/img/')
  p=FX+n+'.jpg'
  if not os.path.exists(p):ImageOps.fit(i,(1200,630),Image.LANCZOS).save(p,quality=80,optimize=True,progressive=True)
  shutil.copy(p,O+'assets/paylas/')
with ThreadPoolExecutor(8) as e:list(e.map(kc,used))
CH=''.join(sorted(set(''.join(T_)+open(G+'assets/ada.js').read())|set(map(chr,range(32,127)))|set('çğıöşüÇĞİÖŞÜâîû’“”–…')))
css=open(G+'assets/ada.css').read();fc=''
for x,ur in(('latin','U+0-FF,U+131,U+2010-2030'),('latin-ext','U+100-130,U+132-17F,U+20BA')):
  f0=TTFont(S+'mim/'+x+'.woff2');c=[a for a in CH if ord(a) in f0.getBestCmap()]
  if x=='latin-ext':c=[a for a in c if ord(a)>255 and a!='ı']
  o=subset.Options();o.flavor='woff2';o.layout_features=['kern','mark','mkmk','ccmp','locl'];o.hinting=False;s_=subset.Subsetter(o);s_.populate(text=''.join(c));s_.subset(f0);f0=instancer.instantiateVariableFont(f0,{'wght':(400,400,700),'wdth':(100,100,125)});f0.flavor='woff2';f0.save(O+f'assets/font/{x}.woff2')
  if x=='latin' and 'ı' not in c:raise SystemExit('ı latin icinde yok')
  fc+=f"@font-face{{font-family:Archivo;font-weight:400 700;font-stretch:100% 125%;font-display:swap;src:url(@assets/font/{x}.woff2) format('woff2');unicode-range:{ur}}}"
fc+="@font-face{font-family:Yedek;src:local('Arial');size-adjust:101%}"
css=re.sub(r'@font-face\s*\{.*?\}','',css,flags=re.S);css=re.sub(r'/\*.*?\*/','',css,flags=re.S)
css=css.replace('Archivo,sans-serif','Archivo,Yedek,sans-serif')+EK_CSS if 'EK_CSS' in globals() else css.replace('Archivo,sans-serif','Archivo,Yedek,sans-serif')
c2=re.sub(r'\s+',' ',fc+css);c2=re.sub(r'\s*([{};,])\s*',r'\1',c2);c2=re.sub(r';}','}',c2).strip();os.remove(O+'assets/ada.css')
SM=[];TAR=json.load(open(S+'mim/tarih.json'))
for p,t in zip(P_,T_):
  r=os.path.relpath(p,O)[:-10];d='../' if r else '';u=f'{ALAN}/{r}'
  i=t.index('<main');kes=t.index('</section>',i);kes=t.index('>',t.index('<img',i))+1 if r in('hizmetler/','blog/','uygulamalar/') else kes;ilk=[1]
  def g(m):
    q=m[0];n=re.search(r'img/([\w-]+)\.webp',q)[1];w,h=SZ[n];hero=ilk[0] and m.start()<kes;L=gn(n)
    sz='(max-width:700px) 46vw,84px' if t.rfind('class="dg"',0,m.start())>t.rfind('</section>',0,m.start()) else '(max-width:1000px) calc(100vw - 40px),'+('570px' if hero and r not in('hizmetler/','blog/','uygulamalar/') else '690px' if t[:m.start()].endswith('<figure class="ar">') else '390px')
    if not hero and 'class="bl"' in t[max(0,t.rfind('<section',0,m.start())):m.start()]:sz='(max-width:700px) 80vw,(max-width:1000px) calc(100vw - 40px),390px'
    if '<div class="gx"' in t[max(0,t.rfind('<section',0,m.start())):m.start()]:sz='(max-width:1000px) 46vw,390px'
    if 0:pass
    y=f'<img src="{d}assets/img/{n}-{next((x for x in L if x>=560),L[-1])}.webp" srcset="'+','.join(f'{d}assets/img/{n}-{x}.webp {x}w' for x in L)+f'" sizes="{sz}" alt="{re.search(chr(97)+"lt=.([^"+chr(34)+"]*)",q)[1]}" width="{w}" height="{h}"'
    if hero:ilk[0]=0;ilk.append((n,re.search('srcset="([^"]*)',y)[1],sz));return y+' fetchpriority="high">'
    return y+' loading="lazy" decoding="async">'
  t=re.sub(r'<img [^>]*assets/img/[^>]*>',g,t)
  hi=ilk[1] if len(ilk)>1 else None;og=hi[0] if hi else (re.search(r'assets/img/([\w-]+?)-\d+\.webp',t[i:]) or [0,'temsili-8'])[1]
  pre=f'<link rel="preload" as="image" imagesrcset="{hi[1]}" imagesizes="{hi[2]}" fetchpriority="high">' if hi else ''
  t=re.sub(r'<meta name="robots"[^>]*>|<link rel="canonical"[^>]*>|<meta property="og:[^>]*>','',t)
  ti=re.search('<title>(.*?)</title>',t)[1];ds=re.search('name="description" content="(.*?)"',t)[1];assert 60<len(ds)<=165,(r,len(ds))
  jp=f'{ALAN}/assets/paylas/{og}.jpg';art='"@type": "Article"' in t
  t=re.sub(r'<link rel="stylesheet"[^>]*>',lambda _:'<style>'+c2.replace('@assets',d+'assets')+'</style>',t)
  t=t.replace('</title>',f'</title><link rel="canonical" href="{u}"><meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1">{pre}<link rel="preload" href="{d}assets/font/latin.woff2" as="font" type="font/woff2" crossorigin><meta name="theme-color" content="#081729"><meta property="og:type" content="{"article" if art else "website"}"><meta property="og:locale" content="tr_TR"><meta property="og:site_name" content="Ada Cam Filmi"><meta property="og:title" content="{ti}"><meta property="og:description" content="{ds}"><meta property="og:url" content="{u}"><meta property="og:image" content="{jp}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{ti}"><meta name="twitter:description" content="{ds}"><meta name="twitter:image" content="{jp}">',1)
  wp={"@context":"https://schema.org","@type":"WebPage","url":u,"name":ti.replace('&amp;','&'),"description":ds,"inLanguage":"tr","primaryImageOfPage":{"@type":"ImageObject","url":jp,"width":1200,"height":630}}
  t=t.replace('</head>','<script type="application/ld+json">'+json.dumps(wp,ensure_ascii=False)+'</script></head>',1)
  if art:t=t.replace('"@type": "Article",',f'"@type": "Article", "image": "{jp}", "mainEntityOfPage": "{u}", "publisher": {{"@type": "Organization", "name": "Ada Cam Filmi", "url": "{ALAN}/"}},',1)
  t=t.replace('"@type": "Service",',f'"@type": "Service", "image": "{jp}",',1)
  for x in re.findall(r'<script type="application/ld\+json">(.*?)</script>',t,re.S):json.loads(x)
  open(p,'w').write(t)
  im_=[jp]+[f'{ALAN}/assets/img/{n}-{gn(n)[-1]}.webp' for n in list(dict.fromkeys(re.findall(r'<img src="[^"]*?img/([\w-]+?)-\d+\.webp',t[t.index('<main'):t.index('</main>')])))[:6]]
  SM.append(f'<url><loc>{u}</loc><lastmod>{TAR[r][1]}</lastmod>'+''.join(f'<image:image><image:loc>{x}</image:loc></image:image>' for x in im_)+'</url>')
open(O+'sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n'+'\n'.join(SM)+'\n</urlset>\n')
for e,h in {'is-yeri-cam-filmi':'isyeri-cam-filmi'}.items():
  assert os.path.exists(O+h);os.makedirs(O+e);open(O+e+'/index.html','w').write(f'<!doctype html><html lang="tr"><head><meta charset="utf-8"><title>İş yeri cam filmi | Ada Cam Filmi</title><link rel="canonical" href="{ALAN}/{h}/"><meta http-equiv="refresh" content="0;url=../{h}/"></head><body><a href="../{h}/">İş yeri cam filmi sayfasına git</a></body></html>')
for x in('CNAME','robots.txt','404.html','.nojekyll'):shutil.copy(S+'uzak/'+x,O)
open(O+'google72cfa6d64d70bbd7.html','w').write('google-site-verification: google72cfa6d64d70bbd7.html')  # Search Console dogrulama, silmeyin
print(len(P_),'sayfa; css',len(c2),'font',[os.path.getsize(x) for x in glob.glob(O+'assets/font/*')])

# --- arama sonucu simgesi: favicon.ico, kare PNG'ler ve logo verisi
import glob as _g,re as _r,shutil as _s,json as _j
_O=next(d for d in ('../ada-son/',) if os.path.isdir(d))
for _f in _g.glob('../simge/*.*'):_s.copy(_f,_O+('favicon.ico' if _f.endswith('.ico') else 'assets/'+os.path.basename(_f)))
for _f in _g.glob(_O+'**/*.html',recursive=True):
  _t=open(_f).read()
  if 'simge-96.png' in _t:continue
  _m=_r.search(r'<link rel="icon" href="([^"]*)ada-simge\.svg">',_t)
  if not _m:
    if _f.endswith('404.html'):open(_f,'w').write(_t.replace('</title>','</title><link rel="icon" href="/favicon.ico" sizes="48x48"><link rel="icon" type="image/png" href="/assets/simge-96.png" sizes="96x96">',1))
    continue
  _a=_m.group(1)
  _t=_t.replace(_m.group(0),f'<link rel="icon" href="{_a[:-7]}favicon.ico" sizes="48x48"><link rel="icon" type="image/png" href="{_a}simge-96.png" sizes="96x96"><link rel="icon" type="image/png" href="{_a}simge-192.png" sizes="192x192"><link rel="icon" type="image/svg+xml" href="{_a}ada-simge.svg"><link rel="apple-touch-icon" href="{_a}apple-touch-icon.png">',1)
  _t=_r.sub(r'("logo": ?"[^"]*?)ada-simge\.svg"',r'\1simge-512.png"',_t)
  open(_f,'w').write(_t)
# eski betigin onbellekte kalmamasi icin surum eki
import hashlib as _h,glob as _g
_v=_h.md5(open(S+'ada-son/assets/ada.js','rb').read()).hexdigest()[:8]
for _p in _g.glob(S+'ada-son/**/*.html',recursive=True):
  _t=open(_p).read();_y=re.sub(r'(assets/ada\.js)(\?v=\w+)?"',r'\1?v='+_v+'"',_t)
  if _y!=_t:open(_p,'w').write(_y)
print('betik surumu',_v)

# eski kargo adresi yeni adrese gider
os.makedirs(O+'kargo-ile-gonderim',exist_ok=True)
open(O+'kargo-ile-gonderim/index.html','w').write('<!doctype html><html lang="tr"><head><meta charset="utf-8"><title>Montaj ve Kargo ile Gönderim | Ada Cam Filmi</title><link rel="canonical" href="https://adacamfilmi.com/montaj-ve-kargo-ile-gonderim/"><meta http-equiv="refresh" content="0;url=/montaj-ve-kargo-ile-gonderim/"><script>location.replace("/montaj-ve-kargo-ile-gonderim/"+location.hash)</script></head><body><a href="/montaj-ve-kargo-ile-gonderim/">Montaj ve kargo ile gönderim</a></body></html>')
# sabit hat yalniz iletisim sayfasinda gorunur, diger her yerde cep (kullanici istedi)
def _cep(t):return t.replace('+902122940918','+905398303887').replace('0212 294 09 18','0539 830 38 87')
for _f in _g.glob(O+'**/*.html',recursive=True):
    _t=open(_f).read()
    if _f.endswith('iletisim/index.html'):
        _k=_t.rindex('<footer');_y=_t[:_k]+_cep(_t[_k:])
    else:_y=_cep(_t)
    if _y!=_t:open(_f,'w').write(_y)
# firma semasinda telefon her sayfada ayni; sabit hat iletisim sayfasinda gorunur metin olarak kalir
_p=O+'iletisim/index.html';_t=open(_p).read();_t=_t.replace('"telephone": "+902122940918"','"telephone": "+905398303887"');open(_p,'w').write(_t)
for _f in _g.glob(O+'**/index.html',recursive=True):
    _t=open(_f).read();_y=_t
    # yayinci logosu
    _y=_y.replace('"publisher": {"@type": "Organization", "name": "Ada Cam Filmi", "url"','"publisher": {"@type": "Organization", "name": "Ada Cam Filmi", "logo": {"@type": "ImageObject", "url": "https://adacamfilmi.com/assets/simge-512.png", "width": 512, "height": 512}, "url"')
    # gorunen yol ile sema ayni olsun: Ana sayfa / Hizmetler / ...
    _m=re.search(r'"position": 2, "name": "([^"]+)", "item": "([^"]+)"\}\]',_y)
    if _m and '<a href="../hizmetler/">Hizmetler</a>' in _y[_y.find('aria-label="Sayfa yolu"'):][:400]:
        _y=_y.replace(_m[0],'"position": 2, "name": "Hizmetler", "item": "https://adacamfilmi.com/hizmetler/"}, {"@type": "ListItem", "position": 3, "name": "'+_m[1]+'", "item": "'+_m[2]+'"}]',1)
    if _y!=_t:open(_f,'w').write(_y)
# 404: ziyaretciyi siteye geri dondur
_t=open(O+'404.html').read()
if '/hizmetler/' not in _t:
    _t=_t.replace('a{color:#74dcec}','a{color:#74dcec}ul{margin:6px 0 0;padding:0;list-style:none;display:flex;flex-wrap:wrap;gap:10px}li a{display:block;padding:10px 16px;border:1px solid #2c4358;border-radius:99px;text-decoration:none}').replace('</body>','<ul>'+''.join(f'<li><a href="{a}">{b}</a></li>' for a,b in(('/','Ana sayfa'),('/hizmetler/','Hizmetler'),('/#fiyatlar','Fiyatlar'),('/#ilceler','Hizmet bölgeleri'),('/montaj-ve-kargo-ile-gonderim/','Montaj ve kargo'),('/blog/','Blog'),('/iletisim/','İletişim')))+'</ul></body>')
    open(O+'404.html','w').write(_t)
# alt bolum gorunmeye yaklasinca cizilir (ilk cizim hafifler); logo etiketi gorunen yaziyla ayni
for _f in _g.glob(O+'**/index.html',recursive=True):
    _t=open(_f).read()
    if '</style>' in _t and '<footer' in _t and 'footer{content-visibility' not in _t:
        _t=_t.replace('</style>','footer{content-visibility:auto;contain-intrinsic-size:auto 900px}</style>',1).replace('<span><b>ADA</b>Cam Filmi</span>','<span><b>ADA</b> Cam Filmi</span>').replace('aria-label="Ada Cam Filmi ana sayfa"','aria-label="ADA Cam Filmi ana sayfa"')
        open(_f,'w').write(_t)
# ana sayfa: ekran altindaki bolumler yaklasinca cizilir. Capa atlamasi kaymasin diye ilk tiklamada, adreste # varken ve geri donuste kapatilir.
_p=O+'index.html';_t=open(_p).read()
if 'html:not(.v)' not in _t:
    _t=_t.replace('</style>','html:not(.v) main>section:nth-of-type(n+3){content-visibility:auto;contain-intrinsic-size:auto 900px}</style>',1)
    _t=_t.replace('</head>',"<script>(d=>{const v=()=>d.classList.add('v'),n=performance.getEntriesByType('navigation')[0];if(location.hash||n&&n.type=='back_forward')v();addEventListener('click',v,{capture:true,once:true});addEventListener('hashchange',v,{once:true})})(document.documentElement)</script></head>",1)
    open(_p,'w').write(_t)
# kart linklerinin dokunma alani en az 24px
for _f in _g.glob(O+'**/index.html',recursive=True):
    _t=open(_f).read();_y=_t.replace('style="color:var(--a);font-weight:600"','style="color:var(--a);font-weight:600;display:inline-block;padding:5px 0"')
    if _y!=_t:open(_f,'w').write(_y)
