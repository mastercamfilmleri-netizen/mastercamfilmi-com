import shutil,json
S='/tmp/claude-0/s/583914717325/scratchpad/';O=S+'ada-site3/';ALAN='https://adacamfilmi.com'
src=open(S+'mim/ada2.py').read();used=set()
i=src.index("  return f'<img src=\"data:image");j=src.index('\n',i)
src=src[:i]+"  return gor(n,a,w,h)"+src[j:]
src=src[:src.index("open(S+'ada-ana-sayfa.html'")]
src=src.replace("'data:font/woff2;base64,'+base64.b64encode(open(S+'mim/'+sub+'.woff2','rb').read()).decode()","'font/'+sub+'.woff2'")
GEN=[360,560,760,1100]
def gor(n,a,w,h,sz='(max-width:1000px) calc(100vw - 32px), 390px'):
  used.add(n);G=[x for x in GEN if x<w]+[min(w,1400)] if w<=1100 else GEN
  return f'<img src="@assets/img/{n}-{G[min(1,len(G)-1)]}.webp" srcset="'+', '.join(f'@assets/img/{n}-{x}.webp {x}w' for x in G)+f'" sizes="{sz}" alt="{html.escape(a)}" width="{w}" height="{h}" loading="lazy" decoding="async">'
exec(src);exec(open(S+'mim/hizmet.py').read());exec(open(S+'mim/aktar.py').read())
shutil.rmtree(O,ignore_errors=True)
for x in('assets/img','assets/font'):os.makedirs(O+x)
css=re.search('<style>(.*?)</style>',H,re.S)[1]+'''
.cr{display:flex;flex-wrap:wrap;gap:2px 9px;font-size:15px;color:#b4c3cf;margin-bottom:22px}.cr a,.cr span{padding:4px 0}.cr a:hover{color:var(--v)}.he.hz1{padding:56px 0 72px}.hz1 .ph{height:430px}.hz1 h1{font-size:clamp(38px,4.6vw,60px)}
.kn{display:grid;grid-template-columns:repeat(4,1fr);margin:0}.kn div{padding:28px 20px}.kn div+div{border-left:1px solid var(--c)}.kn div:first-child{padding-left:0}.kn dt{font-size:15px;color:var(--g)}.kn dd{margin:3px 0 0;font-size:20px;font-weight:600;line-height:1.3}
.mt{display:grid;grid-template-columns:7fr 4fr;gap:72px;align-items:start}.mt h2{font-size:32px;margin:44px 0 12px}.mt h2:first-child{margin-top:0}.mt p{font-size:18px;line-height:1.75;max-width:64ch}.mt aside{display:grid;gap:16px}.mt aside div{border:1px solid var(--c);border-radius:20px;padding:24px}.mt aside h3{font-size:20px;margin-bottom:8px}.mt aside li{display:grid;grid-template-columns:20px 1fr;gap:10px;padding:9px 0;line-height:1.45}.mt aside .ic{width:18px;height:18px;margin-top:3px;color:var(--a)}.mt aside .no .ic{color:#9a5b13}
.cs{display:grid;grid-template-columns:repeat(3,1fr);gap:18px}.cs li{background:#fff;border:1px solid var(--c);border-radius:20px;padding:26px}.cs p{color:var(--g);margin-top:8px}.cs a{display:inline-block;margin-top:8px;padding:8px 0;font-weight:600;color:var(--a)}.cs.n4{grid-template-columns:repeat(2,1fr)}
.dg{display:grid;grid-template-columns:repeat(3,1fr);gap:12px}.dg a{display:grid;grid-template-columns:84px 1fr;gap:16px;align-items:center;border:1px solid var(--c);border-radius:18px;padding:10px;font-weight:600;line-height:1.3;background:#fff}.dg a:hover{border-color:var(--a);color:var(--a)}.dg img{height:68px;border-radius:11px}.hz h3 a:hover,.bl h3 a:hover{color:var(--a)}
header nav{align-items:center}.sm{position:relative}.sm summary{list-style:none;cursor:pointer;display:flex;align-items:center;gap:8px;padding:10px 0}.sm summary::-webkit-details-marker,.am summary::-webkit-details-marker{display:none}.sm summary:hover,.sm[open] summary{color:var(--a)}.ok{width:12px;height:8px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round;transition:transform .2s}.sm[open] .ok{transform:rotate(180deg)}
.sm ul{position:absolute;top:calc(100% + 14px);right:-22px;width:540px;display:grid;grid-template-columns:1fr 1fr;gap:2px 8px;background:#fff;border:1px solid var(--c);border-radius:20px;padding:14px;box-shadow:0 18px 40px rgba(8,23,41,.16)}.sm li a{display:block;padding:11px 14px;border-radius:11px;line-height:1.3}.sm li a:hover{background:#dcf1f5}.tm a{color:var(--a);font-weight:600}
.mm .am summary{display:flex;justify-content:space-between;align-items:center;width:auto;height:auto;border:0;border-bottom:1px solid var(--c);border-radius:0;padding:14px 0;font-weight:500}.mm .am summary:after{content:"+";font-size:27px;line-height:1;color:var(--a);font-weight:400;width:28px;text-align:center}.mm .am[open] summary:after{content:"\\2013"}.mm .am ul{background:var(--z);border-radius:14px;padding:4px 16px;margin:10px 0}.mm .am li a{display:block;padding:12px 0}.mm .am li:last-child a{border:0}.mm>div{max-height:calc(100dvh - 68px);overflow-y:auto;overscroll-behavior:contain}
.he.sl{padding:52px 0 60px}.sl .w{display:block}.sl h1{font-size:clamp(38px,4.6vw,60px)}.sl p{margin-bottom:0}.gr+.gr{margin-top:60px}.gr>div:first-child{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:baseline;gap:6px 20px;margin-bottom:22px}.gr h2{font-size:30px}.gr>div>a{font-weight:600;color:var(--a);padding:6px 0}.nu{display:grid;grid-template-columns:1fr 1fr;gap:18px}.nu a{display:flex;align-items:center;gap:18px;padding:28px;border-radius:22px;background:var(--k);color:#fff}.nu a+a{background:var(--a)}.nu a:hover b{text-decoration:underline;text-underline-offset:5px}.nu .ic{width:32px;height:32px}.nu b{display:block;font-size:31px;line-height:1.2;letter-spacing:-.02em}.yt{display:inline-block;margin-top:12px;padding:8px 0;font-weight:600;color:var(--a)}footer p a{text-decoration:underline;text-underline-offset:4px;display:inline-block;padding:6px 0}.kr{display:grid;grid-template-columns:repeat(3,1fr);gap:18px}.kr li{border:1px solid var(--c);border-radius:20px;padding:26px}.kr .ic{box-sizing:content-box;padding:11px;border-radius:13px;background:#dcf1f5;color:var(--a);margin-bottom:16px}.kr h2{font-size:20px;letter-spacing:-.01em}.kr p{color:var(--g);margin-top:4px}
@media(max-width:1000px){.he.hz1{padding:26px 0 40px}.he.sl{padding:26px 0 38px}.kr{grid-template-columns:minmax(0,1fr);gap:12px}.nu{grid-template-columns:minmax(0,1fr);gap:12px}.nu a{padding:20px}.nu b{font-size:26px}.gr h2{font-size:25px}.gr+.gr{margin-top:44px}.hz1 .ph{height:270px}.kn{grid-template-columns:1fr 1fr}.kn div{padding:18px 12px 18px 0}.kn div+div{border-left:0}.kn div:nth-child(even){border-left:1px solid var(--c);padding-left:16px}.kn div:nth-child(n+3){border-top:1px solid var(--c)}.kn dd{font-size:17.5px}.mt{grid-template-columns:minmax(0,1fr);gap:34px}.mt h2{font-size:27px;margin-top:34px}.mt p{font-size:17.5px}.cs,.cs.n4,.dg{grid-template-columns:minmax(0,1fr)}.cs{gap:12px}.cs li{padding:22px}.gx figure:nth-child(3):last-child{grid-column:1/-1}.gx figure:nth-child(3):last-child>img{height:200px}}'''
open(O+'assets/ada.css','w').write(css)
js=re.search('<script>(.*?)</script>',H,re.S)[1];open(O+'assets/ada.js','w').write('// WhatsApp numarasi: 905xxxxxxxxx\n'+(js+"\ndocument.addEventListener('click',e=>document.querySelectorAll('.sm[open]').forEach(d=>d.contains(e.target)||(d.open=false)));document.addEventListener('keydown',e=>{if(e.key=='Escape')document.querySelectorAll('.sm[open]').forEach(d=>{d.open=false;d.querySelector('summary').focus()})})").replace("const d=document.querySelector(a.hash+' details')","const d=a.hash&&document.querySelector(a.hash+' details')"))
for x in('latin','latin-ext'):shutil.copy(S+'mim/'+x+'.woff2',O+'assets/font/')
open(O+'assets/ada-simge.svg','w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">'+mark()+'</svg>')
H=re.sub('<style>.*?</style>','<link rel="stylesheet" href="@assets/ada.css">',H,flags=re.S);H=re.sub('<script>.*?</script>','<script src="@assets/ada.js" defer></script>',H,flags=re.S);H=re.sub('<link rel="icon"[^>]*>','<link rel="icon" href="@assets/ada-simge.svg">',H)
fl='<h3>Hizmetler</h3><ul class="f2">'+''.join(f'<li><a href="@{h["s"]}/">{h["t"]}</a></li>' for h in HZ)+'</ul>'
H=re.sub(r'<h3>Hizmetler</h3><ul>.*?</ul>',lambda m:fl,H,flags=re.S)
nav=H[H.index('<nav aria-label="Ana menü">')+27:H.index('</nav>')]
lk=''.join(f'<li><a href="@{h["s"]}/">{h["t"]}</a></li>' for h in HZ)+'<li class="tm"><a href="@hizmetlerimiz/">Tüm hizmetler</a></li>'
ot='<a href="@blog/">Blog</a><a href="@iletisim/">İletişim</a>'
ok_='<svg class="ok" viewBox="0 0 12 8" aria-hidden="true"><path d="M1.5 1.5 6 6l4.500-4.500"/></svg>'.replace('4.500-4.500','4.5-4.5')
H=H.replace(nav,f'<details class="sm"><summary>Hizmetlerimiz{ok_}</summary><ul>{lk}</ul></details>'+ot,1)
i=H.index('<details class="mm">');H=H[:i]+H[i:].replace(nav,f'<details class="am"><summary>Hizmetlerimiz</summary><ul>{lk}</ul></details><a href="@blog/">Blog</a><a href="@iletisim/">İletişim</a>',1).replace('<a href="#teklif">Teklif alın</a></div></details>','</div></details>',1)
assert '</nav><a class="b" href="#teklif">Teklif alın</a>' in H and 'Bazı görseller temsilidir.</p>' in H
H=H.replace('</nav><a class="b" href="#teklif">Teklif alın</a>','</nav>',1).replace('Bazı görseller temsilidir.</p>','Bazı görseller temsilidir.</p><p><a href="@galeri/">Uygulamalar</a> &nbsp; <a href="@sik-sorulan-sorular/">Sık sorulan sorular</a> &nbsp; <a href="@hakkimizda/">Hakkımızda</a></p>',1)
def yaz(p,t,d):
  t=t.replace('@assets',d+'assets').replace('href="@',f'href="{d}') if d else t.replace('href="@"','href="./"').replace('@assets','assets').replace('href="@','href="')
  os.makedirs(O+p,exist_ok=True);open(O+p+'index.html','w').write(t)
hd_=H[H.index('<header>'):H.index('<main>')];ft_=H[H.index('<footer'):H.index('</body>')]
# ana sayfa: gorunum ayni, kart basliklari hizmet sayfasina gider
A=H
for a in ANA:
  assert f'<h3>{a[1]}</h3>' in A;A=A.replace(f'<h3>{a[1]}</h3>',f'<h3><a href="@{a[0]}/">{a[1]}</a></h3>',1)
for x in REHBER:
  assert f'<h3>{x["a"]}</h3>' in A;A=A.replace(f'<h3>{x["a"]}</h3>',f'<h3><a href="@{YON[x["s"]]}/#{kimlik(x["m"][0][0])}">{x["a"]}</a></h3>',1)
yaz('',A,'')
up=lambda t:re.sub(r'href="#(hizmetler|uygulamalar|yazilar)"',r'href="@#\1"',t).replace('href="#" aria-label="Ada','href="@" aria-label="Ada')
hd2,ft2=up(hd_),up(ft_)
fo=H[H.index('<section class="s z" id="teklif">'):];fo=fo[:fo.index('</section>')+10]
ADL={**{h['s']:h['t'] for h in HZ},**{s:v[1] for s,v in YB.items()}}
def ilgi(l,s):
  l=[x for x in dict.fromkeys(YON.get(x,x) for x in l) if x in ADL and x!=s][:5]
  return '<div><h3>Bunlara da bakın</h3><ul>'+''.join(f'<li>{ic("ok")}<a href="@{x}/">{ADL[x]}</a></li>' for x in l)+'</ul></div>' if l else ''
for k,h in enumerate(HZ):
  ad=h['t'];u=f'{ALAN}/{h["s"]}/'
  kn='' if not h['o'] else ''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a,b in zip(['Gündüz gizler','Gece gizler','Dışarısı görünür','Kullanım yeri'],h['o']))
  mt,toc=govde(h['sec'],h['ara'],ad)
  li=lambda l,i:'<ul>'+''.join(f'<li>{ic(i)}<span>{x}</span></li>' for x in l)+'</ul>'
  P['eksi']='<path d="M6 12h12"/>'
  T={x['s']:x['t'] for x in HZ};es={'gunes-kesen-cam-filmi':'gunes-kontrol-cam-filmi','gunes-gecirmeyen-cam-filmi':'gunes-kontrol-cam-filmi','isi-yalitimli-cam-filmi':'gunes-kontrol-cam-filmi'}
  cs=''
  for a,b,l in h['c'][:4]:
    l=es.get(l,l);cs+=f'<li><h3>{a}</h3><p>{b}</p>'+(f'<a href="@{l}/">{T[l]}</a>' if l else '')+'</li>'
  dg=''.join(f'<a href="@{x["s"]}/">{im(x["g"],"")}<span>{x["t"]}</span></a>' for x in [HZ[(HZ.index(h)+n)%len(HZ)] for n in range(1,10)])
  form=re.sub(r'<h2>.*?</h2>',f'<h2>{ad} için teklif alın</h2>',fo)
  form=form.replace(f'<option>{ad}</option>',f'<option selected>{ad}</option>') if f'<option>{ad}</option>' in form else form.replace('<option>Emin değilim</option>',f'<option>Emin değilim</option><option selected>{ad}</option>')
  ld={"@context":"https://schema.org","@graph":[{"@type":"Service","name":ad,"description":h['l'],"areaServed":"İstanbul","url":u,"provider":{"@type":"Organization","name":"Ada Cam Filmi","url":ALAN+"/"}},{"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Ana sayfa","item":ALAN+"/"},{"@type":"ListItem","position":2,"name":ad,"item":u}]}]}
  ds=h['l'] if len(h['l'])<125 else h['l'][:h['l'].index('.')+1]
  t=f'''<!doctype html><html lang="tr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>{h["ti"]} | Ada Cam Filmi</title><meta name="description" content="{html.escape(h["ds"] or ds+" İstanbul için teklif alın.")}"><link rel="canonical" href="{u}"><link rel="icon" href="@assets/ada-simge.svg"><link rel="stylesheet" href="@assets/ada.css"><script type="application/ld+json">{json.dumps(ld,ensure_ascii=False).replace("@","&at;")}</script></head><body>
{hd2}<main><section class="dk he hz1"><div class="w"><div><nav class="cr" aria-label="Sayfa yolu"><a href="@">Ana sayfa</a><span>/</span><a href="@hizmetlerimiz/">Hizmetler</a><span>/</span><span aria-current="page">{h["a"]}</span></nav><h1>{ad.rsplit(" ",1 if h["s"]=="folyo-kaplama" else 2)[0]} <em>{"kaplama" if h["s"]=="folyo-kaplama" else "cam filmi"}</em></h1><p>{h["l"]}</p><div class="cta"><a class="b" href="#teklif">{ic("wa")}Ölçümü gönder</a><a class="b w2" href="tel:+902122940918">{ic("tel")}Hemen ara</a></div></div><div class="ph">{im(h["g"],ad+" örneği").replace(' loading="lazy"','')}</div></div></section>
{f'<div class="z" style="border-bottom:1px solid var(--c)"><div class="w"><dl class="kn">{kn}</dl></div></div>' if kn else ''}
<section class="s"><div class="w mt"><article>{f'<div class="ks"><b>Kısaca</b><p>{h["kis"]}</p></div>' if h["kis"] else ""}{mt}</article><aside>{toc}{f'<div><h3>Uygun olduğu yerler</h3>{li(h["u"],"ok")}</div><div class="no"><h3>Uygun olmadığı durumlar</h3>{li(h["d"],"eksi")}</div>' if h["u"] else ""}{ilgi(h["il"],h["s"])}</aside></div></section>
{f'<section class="s z"><div class="w"><div class="hd"><h2>{h["cb"]}</h2></div><ul class="cs{" n4" if len(h["c"])>3 else ""}">{cs}</ul></div></section>' if h["c"] else ""}
{f'<section class="s"><div class="w"><div class="hd"><h2>{ad} görselleri</h2></div><div class="gx">'+"".join(f"<figure>{im(g,a)}<figcaption>{a}</figcaption></figure>" for g,a in h["ft"])+'</div></div></section>' if h["ft"] else ""}
{form}
<section class="s" id="sorular"><div class="w"><div class="hd"><h2>{ad} hakkında sorular</h2></div><div class="fq">{"".join(f"<details><summary>{a}</summary><p>{b}</p></details>" for a,b in h["q"])}</div></div></section>
<section class="s z"><div class="w"><div class="hd"><h2>Diğer hizmetler</h2></div><div class="dg">{dg}</div></div></section></main>{ft2}</body></html>'''
  yaz(h['s']+'/',t,'../');p=O+h['s']+'/index.html';x=open(p).read().replace('&at;','@');open(p,'w').write(x)
def ek(s,title,desc,h1,p,govde,ust='',g='',ld=None,form=fo):
  u=f'{ALAN}/{s}/';ad=h1
  cr='<nav class="cr" aria-label="Sayfa yolu"><a href="@">Ana sayfa</a><span>/</span>'+ust+f'<span aria-current="page">{h1 if not ust else "Yazı"}</span></nav>'
  un=f'<section class="dk he {"hz1" if g else "sl"}"><div class="w"><div>{cr}<h1>{h1}</h1><p>{p}</p></div>'+(f'<div class="ph">{im(g,h1)}</div>' if g else '')+'</div></section>'
  bc={"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Ana sayfa","item":ALAN+"/"},{"@type":"ListItem","position":2,"name":h1,"item":u}]}
  assert len(desc)<=160,(s,len(desc))
  t=f'''<!doctype html><html lang="tr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>{title} | Ada Cam Filmi</title><meta name="description" content="{html.escape(desc)}"><link rel="canonical" href="{u}"><link rel="icon" href="@assets/ada-simge.svg"><link rel="stylesheet" href="@assets/ada.css"><script type="application/ld+json">{json.dumps({"@context":"https://schema.org","@graph":[bc]+(ld or [])},ensure_ascii=False).replace("@","&at;")}</script></head><body>
{hd2}<main>{un}{govde}{form}</main>{ft2}</body></html>'''
  yaz(s+'/',t,'../');p=O+s+'/index.html';x=open(p).read().replace('&at;','@');open(p,'w').write(x);EK.append(s)
EK=[]
B=lambda x,c='':f'<section class="s {c}"><div class="w">{x}</div></section>'
def ks(h):
  t=h['l'];return t[:t.index('.')+1]
ek('hizmetlerimiz','Cam Filmi Hizmetleri','Aynalı, buzlu, kumlama, dekoratif ve güneş kontrol cam filmi. Ofis, balkon, ev, bina ve iş yeri için hizmetlerimizi inceleyin.','Hizmetlerimiz','Film türüne ya da mekâna göre seçin. Her sayfada nerede uygun olduğunu ve olmadığını bulursunuz.',B('<div class="hz">'+''.join(f'<article><div class="i">{im(h["g"],h["t"])}</div><h3><a href="@{h["s"]}/">{h["t"]}</a></h3><p>{ks(h)}</p><p style="padding-bottom:12px"><a href="@{h["s"]}/" style="color:var(--a);font-weight:600">Hizmeti incele</a></p></article>' for h in HZ)+'</div>','z'))
ek('galeri','Cam Filmi Uygulama Örnekleri','Ev, ofis, mağaza ve binalarda güneş kontrol, aynalı, buzlu ve kumlama cam filmi uygulama fotoğrafları.','Uygulamalar','Filmlerin gerçek camlarda nasıl durduğuna bakın. Ton, ışığa ve çekim açısına göre farklı görünebilir.',B(''.join(f'<div class="gr"><div><h2>{b}</h2><a href="@{l}/">Hizmeti incele</a></div><div class="gx">'+''.join(f'<figure>{im(g,a)}<figcaption>{a}</figcaption></figure>' for g,a in fs)+'</div></div>' for b,l,fs in UY)))
bk=lambda l:'<div class="bl">'+''.join(f'<article>{im(r["g"],"")}<h3><a href="@{r["s"]}/">{r["a"]}</a></h3><p>{r["k"]}</p></article>' for r in l)+'</div>'
YZ=[dict(s=s,g=al(s)['g'][0],a=v[1],k=v[4],gr=v[0]) for s,v in YB.items()]
ek('blog','Cam Filmi Blogu ve Seçim Rehberi','Isı, gizlilik, fiyat ve ilçe rehberleri: cam filmi yaptırmadan önce okuyabileceğiniz ayrıntılı yazılar.','Blog','Cam filmi yaptırmadan önce işinize yarayacak ayrıntılı rehberler.',B(''.join(f'<div class="gr"><div><h2>{g}</h2></div>{bk([y for y in YZ if y["gr"]==g])}</div>' for g in dict.fromkeys(y['gr'] for y in YZ))))
fqx=lambda q:'<div class="fq">'+''.join(f'<details><summary>{a}</summary><p>{b}</p></details>' for a,b in q)+'</div>'
for n,y in enumerate(YZ):
  v=YB[y['s']];q=al(y['s']);ara=next((g for g in q['g'][1:] if g!=y['g']),'cam-filmi-13');m,toc=govde(q['sec']+ekle(y['s']),ara,y['a'])
  ay=[x for x in YZ if x['gr']==y['gr'] and x is not y];ay=(ay+[x for x in YZ if x['gr']!=y['gr']])[:3]
  ek(y['s'],v[2],v[3],y['a'],y['k'],B(f'<div class="mt"><article>{'<div class="ks"><b>Kısaca</b><p>'+q["kis"]+'</p></div>' if q["kis"] else ''}{m}</article><aside>{toc}{ilgi(q["il"],y["s"])}</aside></div>')+(B(f'<div class="hd"><h2>{y["a"].rstrip("?")}: sorular</h2></div>'+bag(fqx(q['fq'])),'z') if q['fq'] else '')+B('<div class="hd"><h2>Diğer yazılar</h2></div>'+bk(ay)),'<a href="@blog/">Blog</a><span>/</span>',y['g'],[{"@type":"Article","headline":y['a'],"description":v[3],"image":f"{ALAN}/assets/img/{y['g']}-760.webp","datePublished":"2026-12-31","dateModified":"2026-12-31","inLanguage":"tr","mainEntityOfPage":f"{ALAN}/{y['s']}/","author":{"@type":"Organization","name":"Ada Cam Filmi","url":ALAN+"/"},"publisher":{"@type":"Organization","name":"Ada Cam Filmi"}}])
ek('hakkimizda','Hakkımızda: Kağıthane Merkezli Cam Filmi Firması','Ada Cam Filmi, Kağıthane merkezi, Kadıköy ve Beylikdüzü şubeleriyle İstanbul’da ev, ofis ve bina camlarına film uygular.','Hakkımızda','Kağıthane merkezimiz, Kadıköy ve Beylikdüzü şubelerimizle İstanbul’da cam filmi uyguluyoruz.',B('<div class="mt"><article><h2>Nasıl çalışıyoruz?</h2><p>Önce camı görürüz. Türünü, yönünü ve kenarını kontrol etmeden film önermeyiz. Tonu masada değil, sizin camınızda ve sizin ışığınızda denemenizi isteriz.</p><h2>Neyi söylemeyiz?</h2><p>Aynalı filmin gece de gizleyeceğini, güvenlik filminin camı kırılmaz yapacağını ya da faturanızın belli bir oranda düşeceğini söylemeyiz. Camınız uygun değilse bunu baştan belirtiriz.</p><h2>Kimlerle çalışıyoruz?</h2><p>Tek banyo camı olan ev sahibi de, kat kat cephesi olan bina yöneticisi de aynı soruyla başlar: Bu camda sizi rahatsız eden ne?</p></article><aside><div><h3>Bize ulaşın</h3><ul><li>'+ic('tel')+'<a href="tel:+902122940918">0212 294 09 18</a></li><li>'+ic('wa')+'<a href="https://wa.me/905398303887">0539 830 38 87</a></li><li>'+ic('ok')+'<a href="@iletisim/">Adres ve şubeler</a></li></ul></div></aside></div>'))
fqs=lambda q:'<div class="fq">'+''.join(f'<details><summary>{a}</summary><p>{b}</p></details>' for a,b in q)+'</div>'
sg=[('Genel','',SSS)]+[(h['t'],h['s'],h['q'][:2]) for h in HZ]
ek('sik-sorulan-sorular','Cam Filmi Sık Sorulan Sorular','Cam filmi gece gösterir mi, çift cama uygulanır mı, sökülür mü, fiyatı neye göre değişir? Kısa cevaplar.','Sık sorulan sorular','Cevabını bulamadığınız soruyu camın fotoğrafıyla birlikte yazın.',B(''.join(f'<div class="gr"><div><h2>{b}</h2>'+(f'<a href="@{l}/">Hizmeti incele</a>' if l else '')+f'</div>{fqs(q)}</div>' for b,l,q in sg)))
ISL={"@type":"LocalBusiness","@id":ALAN+"/#firma","name":"Ada Cam Filmi","url":ALAN+"/","telephone":"+902122940918","address":{"@type":"PostalAddress","streetAddress":"Hamidiye Mahallesi, Çetinkaya Sokak No: 4/8","addressLocality":"Kağıthane","addressRegion":"İstanbul","addressCountry":"TR"},"areaServed":"İstanbul","openingHoursSpecification":{"@type":"OpeningHoursSpecification","dayOfWeek":["Monday","Tuesday","Wednesday","Thursday","Friday"],"opens":"08:00","closes":"18:00"}}
P['yer']='<path d="M12 21s7-6.200 7-11.500a7 7 0 0 0-14 0C5 14.800 12 21 12 21z"/><circle cx="12" cy="9.500" r="2.500"/>'.replace('200 ','2 ').replace('500','5').replace('800 ','8 ')
YT='https://www.google.com/maps/dir/?api=1&amp;destination=Hamidiye+Mahallesi+%C3%87etinkaya+Sokak+No%3A4%2F8+Ka%C4%9F%C4%B1thane+%C4%B0stanbul'
ara='<a class="b" href="tel:+902122940918">'+ic("tel")+'0212 294 09 18</a>'
sb=lambda t,x,alt:f'<li>{ic("yer")}<h2>{t}</h2><p>{x}</p>{alt}</li>'
wl=lambda t:f'<a class="yt" href="https://wa.me/905398303887?text=Merhaba%2C%20{t}%20%C5%9Fubesi%20i%C3%A7in%20yaz%C4%B1yorum.">Şubeye yazın</a>'
ek('iletisim','İletişim: Kağıthane, Kadıköy, Beylikdüzü','Ada Cam Filmi Kağıthane merkez, Kadıköy ve Beylikdüzü şubeleri. Telefon 0212 294 09 18, WhatsApp 0539 830 38 87.','İletişim','Kağıthane merkezimiz, Kadıköy ve Beylikdüzü şubelerimizle İstanbul genelinde çalışıyoruz.',
 B(f'''<div class="nu"><a href="tel:+902122940918">{ic("tel")}<span>Telefon<b>0212 294 09 18</b></span></a><a href="https://wa.me/905398303887">{ic("wa")}<span>Cep ve WhatsApp<b>0539 830 38 87</b></span></a></div>
<div class="hd" style="margin-top:64px"><h2>Şubelerimiz</h2></div><ul class="kr">'''+sb('Kağıthane merkez','Hamidiye Mahallesi, Çetinkaya Sokak No: 4/8, Kağıthane / İstanbul',f'<a class="yt" href="{YT}" target="_blank" rel="noopener">Yol tarifi al</a>')+sb('Kadıköy şubesi','Kadıköy / İstanbul. Gelmeden önce arayın.',wl('Kad%C4%B1k%C3%B6y'))+sb('Beylikdüzü şubesi','Beylikdüzü / İstanbul. Gelmeden önce arayın.',wl('Beylikd%C3%BCz%C3%BC'))+'</ul><p style="margin-top:26px;font-size:18px"><b>Çalışma saatleri:</b> Pazartesi - Cuma, 08.00 - 18.00</p>')
 +B('<div class="hd"><h2>Mesajınıza bunları ekleyin</h2></div><ul class="cs"><li><h3>Fotoğraf</h3><p>Camın içeriden ve dışarıdan birer fotoğrafı.</p></li><li><h3>Ölçü ve adet</h3><p>Her camın eni ve boyu. Yaklaşık ölçü de yeterlidir.</p></li><li><h3>Kat ve ilçe</h3><p>Bulunduğunuz kat, ilçe ve camda eski film olup olmadığı.</p></li></ul>','z'),ld=[ISL],form=fo.replace('class="s z"','class="s"'))
_a=open(O+'index.html').read();open(O+'index.html','w').write(_a.replace('</head>','<script type="application/ld+json">'+json.dumps({"@context":"https://schema.org",**ISL},ensure_ascii=False)+'</script></head>',1))
exec(open(S+'mim/bitir.py').read())
