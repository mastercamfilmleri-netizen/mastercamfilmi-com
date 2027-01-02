# Kargo ile gonderim: il listesi sayfasi + il/*.txt makaleleri. kur4 icinden, seo.py'den once calisir.
BOLGE=[('Marmara','Balıkesir Bilecik Bursa Çanakkale Edirne Kırklareli Kocaeli Sakarya Tekirdağ Yalova'),('Ege','Afyonkarahisar Aydın Denizli İzmir Kütahya Manisa Muğla Uşak'),('Akdeniz','Adana Antalya Burdur Hatay Isparta Kahramanmaraş Mersin Osmaniye'),('İç Anadolu','Aksaray Ankara Çankırı Eskişehir Karaman Kayseri Kırıkkale Kırşehir Konya Nevşehir Niğde Sivas Yozgat'),('Karadeniz','Amasya Artvin Bartın Bayburt Bolu Çorum Düzce Giresun Gümüşhane Karabük Kastamonu Ordu Rize Samsun Sinop Tokat Trabzon Zonguldak'),('Doğu Anadolu','Ağrı Ardahan Bingöl Bitlis Elazığ Erzincan Erzurum Hakkari Iğdır Kars Malatya Muş Tunceli Van'),('Güneydoğu Anadolu','Adıyaman Batman Diyarbakır Gaziantep Kilis Mardin Siirt Şanlıurfa Şırnak')]
BOLGE=[(a,b.split()) for a,b in BOLGE];assert sum(len(b) for _,b in BOLGE)==80==len({x for _,b in BOLGE for x in b})
sl_=lambda a:a.translate(str.maketrans('çğıöşüÇĞİÖŞÜI','cgiosucgiosui')).lower()+'-cam-filmi'
IL_=[]
for f in sorted(glob.glob(S+'mim/il/*.txt')):
  x=dict(c=[],q=[],m=[])
  for z in open(f).read().replace("'",'’').split('\n'):
    z=z.strip()
    if not z:continue
    if z[0]=='@':x['a'],_,x['b'],x['g']=z[1:].split('|');x['s']=sl_(x['a'])
    elif z[:2] in('T ','D ','H ','L '):x[z[0]]=z[2:]
    elif z[:2]=='N ':x['n']=z[2:].split('|')
    elif z[:2]=='K ':x['k']=z[2:].split(',')
    elif z[:2]=='C ':x['c'].append(z[2:].split('|'))
    elif z[:2]=='? ':x['q'].append(z[2:].split('|'))
    else:x['m'].append(z)
  assert len(x['D'])<=160 and len(x['T'])<=75 and len(x['c'])==4 and len(x['q'])>=5,(x['a'],len(x['D']),len(x['T']));IL_.append(x)
ILV={x['a']:x for x in IL_}
def ic_link(z,d='@'):
  def f(m):
    h=m[2];return f'<a class="il" href="{d}{h if h[0]=="#" else h+"/"}">{m[1]}</a>'
  return re.sub(r'\[([^\]]+)\]\(([^)]+)\)',f,z)
def govde(x):
  o='';li=0;k=0;b=[]
  for z in x['m']:
    if z[:2]=='- ':
      o+=('' if li else '<ul>')+f'<li>{ic_link(z[2:])}</li>';li=1;continue
    if li:o+='</ul>';li=0
    if z[:2]=='! ':
      g,c=z[2:].split('|');o+=f'<figure class="ar">{im(g,c)}<figcaption>{c}</figcaption></figure>';continue
    m=re.match(r'(#+) (.*)',z)
    if m:
      n=min(len(m[1])+1,4)
      if n==2:k+=1;b.append((f'b{k}',m[2]));o+=f'<h2 id="b{k}">{m[2]}</h2>'
      else:o+=f'<h{n}>{m[2]}</h{n}>'
    else:o+=f'<p>{ic_link(z)}</p>'
  return '<details class="ic1"><summary>Bu sayfada</summary><ul class="f2">'+''.join(f'<li><a href="#{i}">{t}</a></li>' for i,t in b)+'</ul></details>'+o+('</ul>' if li else '')
P['usta']='<path d="M14.500 6.500a4 4 0 0 0-5.300 5L3.500 17.200a2 2 0 0 0 3 3l5.700-5.700a4 4 0 0 0 5-5.300L14.700 11.700l-2.400-2.400z"/>';P['ara']='<circle cx="11" cy="11" r="6.5"/><path d="m16 16 4.5 4.5"/>';P['kutu']='<path d="M3 7.5 12 3l9 4.5v9L12 21l-9-4.5z"/><path d="M3 7.5 12 12l9-4.5M12 12v9"/>';P['cet']='<path d="M3 16 16 3l5 5L8 21z"/><path d="m7 12 2 2m1-5 2 2m1-5 2 2"/>';P['kam']='<path d="M2 6h12v10H2zM14 9h4l4 4v3h-8z"/><circle cx="6.5" cy="17.5" r="2"/><circle cx="17.5" cy="17.5" r="2"/>'
ADM=[('cet','Ölçü ve fotoğraf','Camın enini, boyunu ve fotoğrafını WhatsApp’tan gönderin.'),('ok','Film seçimi','Şikâyetinize uyan filmi ve tonu birlikte seçelim.'),('kam','Kargo','Siparişiniz adresinize kargoyla gönderilsin.')]
adm='<ol class="ka">'+''.join(f'<li>{ic(i)}<div><h3>{n+1}. {a}</h3><p>{b}</p></div></li>' for n,(i,a,b) in enumerate(ADM))+'</ol>'
_y='<label>İlçe<input name="ilce" required placeholder="Örneğin Kadıköy"></label>';assert _y in fo;KF=fo.replace(_y,'<label>İl ve ilçe<input name="ilce" required placeholder="Örneğin İzmir, Bornova"></label>')
def kform(ad,il=''):return re.sub(r'<h2>.*?</h2>',f'<h2>{ad}</h2>',KF,count=1).replace('name="ilce"','name="ilce"'+(f' value="{il}"' if il else ''),1)
def say(s,ti,de,ld,ic_):
  t=f'''<!doctype html><html lang="tr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>{ti}</title><meta name="description" content="{html.escape(de)}"><link rel="canonical" href="{ALAN}/{s}/"><link rel="icon" href="@assets/ada-simge.svg"><link rel="stylesheet" href="@assets/ada.css"><script type="application/ld+json">{json.dumps({"@context":"https://schema.org","@graph":ld},ensure_ascii=False).replace("@","&at;")}</script></head><body>
{hd2}<main>{ic_}</main>{ft2}</body></html>'''
  yaz(s+'/',t,'../');p=O+s+'/index.html';y=open(p).read().replace('&at;','@');open(p,'w').write(y);EK.append(s)
bcr=lambda l:{"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"item":ALAN+'/'+u} for i,(n,u) in enumerate([('Ana sayfa','')]+l)]}
faq=lambda q:{"@type":"FAQPage","mainEntity":[{"@type":"Question","name":a,"acceptedAnswer":{"@type":"Answer","text":b}} for a,b in q]}
fqs2=lambda q:'<div class="fq">'+''.join(f'<details><summary>{a}</summary><p>{b}</p></details>' for a,b in q)+'</div>'
# Kargo ile film satis fiyatlari (kullanici 1 Ocak 2027'de soyledi). Uygulama haric.
# (sayfa, aciklama, m2 fiyati, rulo fiyati)
KD=' <i>+ KDV</i>'
KTUR=[('aynali','Rulo: 152 cm x 30 m, 45 m²','350 TL'+KD,'10.000 TL'+KD),('gunes-kontrol','Isıyı ve parlamayı azaltır','350 TL'+KD,'10.000 TL'+KD),
('buzlu','Rulo: 122, 137 ve 152 cm; 30 ve 50 m','300 TL'+KD,'9.000 TL'+KD),('kumlama','Rulo: 122, 137 ve 152 cm; 30 ve 50 m','350 TL'+KD,'9.000 TL'+KD),
('iceriyi-gostermeyen','Mahremiyet için','350 TL'+KD,'10.000 TL'+KD),('balkon','Katlanır ve sürme camlar','350 TL'+KD,'8.000 TL'+KD)]
KNOT='Fiyatlar film satış fiyatıdır, montaj dahil değildir. Kargo ücreti alıcıya aittir.'
from urllib.parse import quote
def kfy(a):
  sr=lambda s,n,m,r:f'<tr><th scope="row"><a href="@{s}-cam-filmi/">{HS[s]["a"]} cam filmi</a><small>{n}</small></th><td><b>{m}</b></td><td><b>{r}</b></td></tr>'
  return f'''<section class="s" id="kargo-fiyat"><div class="w kf"><div><h2>{a+" için" if a else "Türkiye geneli"} montaj, kargo ile gönderim ve fiyatlar</h2>{adm}<div class="mj" id="montaj">{ic("usta")}<div><h3>{a+" için montaj" if a else "81 ilde montaj"} hizmetimiz de var</h3><p>İsterseniz filmi kargolayalım, isterseniz ekibimiz gelip uygulasın. Montaj fiyatı ve uygun gün için bize yazın.</p><a href="https://wa.me/905398303887?text={quote("Merhaba, "+(a+" için " if a else "")+"cam filmi montajı hakkında bilgi almak istiyorum.")}">{ic("wa")}Montaj fiyatı sor</a></div></div></div><div class="kf2"><div class="kt"><table><thead><tr><th scope="col">Film türü</th><th scope="col">m²</th><th scope="col">Rulo</th></tr></thead><tbody>{"".join(sr(*x) for x in KTUR)}</tbody></table></div><p>{KNOT}</p>{kmt(a)}</div></div></section>'''
def kmt(a):
  t=METRAJ
  def d(x,y):
    nonlocal t
    assert x in t,x;t=t.replace(x,y,1)
  k=t.index('<div class="mh">');t='<div class="kh2" id="metraj"><h3>Ölçünüzü yazın, siparişinizi oluşturun</h3><p>Filmi seçin, camın enini ve boyunu yazın. Gereken metrekare hemen çıkar. WhatsApp açılınca camın fotoğrafını da ekleyebilirsiniz.</p>'+t[k:].replace('</div></section>','</div>')
  d('<div class="mg">','<div class="mg"><label class="mf">Film türü<select data-m="film"><option value="">Kararsızım</option>'+''.join(f'<option>{HS[x[0]]["a"]} cam filmi</option>' for x in KTUR)+'</select></label>')
  d('<div class="mk"',f'<div class="mk" data-il="{a}"')
  d('<a class="b" hidden href="#teklif">','<a class="b" href="https://wa.me/905398303887?text='+quote('Merhaba, '+(a+' için ' if a else '')+'kargo ile cam filmi almak istiyorum.')+'">');d('Bu metrajla teklif al','WhatsApp’a aktar')
  d('Desen yönü ve yerinde kesim sonucu değiştirebilir, kesin ölçü uygulamadan önce alınır.','Desen yönü sonucu değiştirebilir, kesin ölçüyü siparişten önce sizinle kontrol ederiz.')
  return t
# --- il listesi
ilb=lambda a:f'<li data-i="{a}">'+(f'<a href="@{sl_(a)}/">{a}</a>' if a in ILV else f'<span>{a}</span>')+'</li>'
HQ=[('Kargo ücretini kim öder?','Kargo ücretini alıcı öder. Tablodaki fiyatlar yalnız filmin satış fiyatıdır.'),('Hangi illere cam filmi gönderiyorsunuz?','İstanbul dışındaki 80 ilin hepsine kargoyla gönderiyoruz. İstanbul’da yerinde uygulama yapıyoruz.'),('Diğer illerde montaj yapıyor musunuz?','Evet. İstanbul dışındaki illerde de montaj hizmetimiz var. İlinizi, cam ölçülerini ve katı yazın; montaj fiyatını ve uygun günü bildirelim.'),('Sipariş için ne göndermeliyim?','Her camın enini, boyunu ve adedini yazın. İçeriden ve dışarıdan birer fotoğraf ekleyin. Sizi rahatsız eden konuyu tek cümleyle anlatın.'),('Filmi kendim uygulayabilir miyim?','Küçük ve düz camlarda dikkatli bir kişi uygulayabilir. Büyük camda iki kişi çalışın. Yüksek ya da dışarıdan ulaşılan camlar için bizden montaj isteyin.'),('Hangi film türleri gönderiliyor?','Aynalı, buzlu, kumlama, dekoratif, güneş kontrol ve içeriyi göstermeyen film seçenekleri için bize yazabilirsiniz.')]
TUR=['aynali','buzlu','kumlama','dekoratif','gunes-kontrol','iceriyi-gostermeyen']
hub=f'''<section class="dk he sl kh"><div class="w"><nav class="cr" aria-label="Sayfa yolu"><a href="@">Ana sayfa</a><span>/</span><span aria-current="page">Montaj ve kargo ile gönderim</span></nav><h1>Montaj ve kargo ile <em>cam filmi</em> gönderimi</h1><p>İlinizi seçin. Filmi adresinize gönderelim ya da montajını da biz yapalım.</p><label class="ia">{ic('ara')}<span class="gz">İl ara</span><input id="ilara" type="search" placeholder="İl adı yazın, örneğin İzmir" autocomplete="off"></label></div></section>
<section class="s" id="iller"><div class="w"><h2 class="gz">Cam filmi gönderdiğimiz iller</h2><div class="kb">'''+''.join(f'<div class="bg"><h3>{b}<small>{len(l)} il</small></h3><ul>{"".join(ilb(a) for a in l)}</ul></div>' for b,l in BOLGE)+f'''</div><p class="ist">İstanbul’da mısınız? Filmi ekibimiz yerinde uygular. <a class="il" href="@#ilceler">İstanbul ilçelerine bakın</a></p><p id="ilyok" hidden>Bu adla bir il bulunamadı. Yazımı kontrol edin.</p></div></section>
{kfy('')}
<section class="s"><div class="w"><div class="hd"><h2>Kargoyla gönderdiğimiz cam filmi türleri</h2></div><div class="dg">{"".join(f'<a href="@{h["s"]}/">{im(h["g"],"")}<span>{h["a"]} cam filmi</span></a>' for h in HZ if h["s"][:-10] in TUR)}</div></div></section>
<section class="s" id="sorular"><div class="w"><div class="hd"><h2>Montaj ve kargo ile gönderim hakkında sorular</h2></div>{fqs2(HQ)}</div></section>'''
say('montaj-ve-kargo-ile-gonderim','Cam Filmi Montaj ve Kargo ile Gönderim | Aynalı, Buzlu, Güneş Kontrol','Türkiye’de 80 ile cam filmi montajı ve kargo ile gönderim. İlinizi seçin; aynalı, buzlu, kumlama, güneş kontrol filmi fiyatlarına ve metraja bakın.',[bcr([('Montaj ve kargo ile gönderim','montaj-ve-kargo-ile-gonderim/')]),faq(HQ),{"@type":"ItemList","name":"Cam filmi gönderilen iller","itemListElement":[{"@type":"ListItem","position":i+1,"name":x['a']+' cam filmi',"url":f'{ALAN}/{x["s"]}/'} for i,x in enumerate(IL_)]}],hub)
# --- il sayfalari
for x in IL_:
  a=x['a'];ad=a+' cam filmi'
  hz=list(dict.fromkeys(c[2] for c in x['c']));ft=[]
  for s in hz+TUR:
    g=HS[s]['ft'][0]
    if g[0] not in [z[0] for z in ft] and len(ft)<3:ft.append(g)
  kn=''.join(f'<div><dt>{p}</dt><dd>{q}</dd></div>' for p,q in zip(['Hizmet','Bölge','Camda öne çıkan','Sık seçilen film'],['Kargo ve montaj',x['b'],x['n'][0],x['n'][1]]))
  cs=''.join(f'<li><h3>{p}</h3><p>{q}</p><a href="@{l}-cam-filmi/">{HS[l]["a"]} cam filmi</a></li>' for p,q,l in x['c'])
  km=[(sl_(k)+'/',k+' cam filmi') for k in x['k'] if k in ILV]
  ld=[{"@type":"Service","name":ad,"serviceType":"Cam filmi kargo ile gönderim ve montaj","description":x['L'],"areaServed":{"@type":"AdministrativeArea","name":a},"hasOfferCatalog":{"@type":"OfferCatalog","name":a+" cam filmi hizmetleri","itemListElement":[{"@type":"Offer","itemOffered":{"@type":"Service","name":a+" "+z}} for z in("cam filmi montajı","kargo ile cam filmi gönderimi")]},"url":f'{ALAN}/{x["s"]}/',"provider":{"@type":"LocalBusiness","@id":ALAN+"/#firma","name":"Ada Cam Filmi","url":ALAN+"/","telephone":"+902122940918"}},bcr([('Montaj ve kargo ile gönderim','montaj-ve-kargo-ile-gonderim/'),(ad,x['s']+'/')]),faq(x['q'])]
  say(x['s'],x['T'],x['D'],ld,f'''<section class="dk he hz1"><div class="w"><div><nav class="cr" aria-label="Sayfa yolu"><a href="@">Ana sayfa</a><span>/</span><a href="@montaj-ve-kargo-ile-gonderim/">Montaj ve kargo ile gönderim</a><span>/</span><span aria-current="page">{a}</span></nav><h1>{a} <em>cam filmi</em>: {x["H"]}</h1><p>{x["L"]}</p><p class="kr2">{ic("kam")}<span><b>{a} için montaj ve kargo ile gönderim</b>Filminiz adresinize gelir ya da ekibimiz takar.</span></p><div class="cta"><a class="b" href="#metraj">{ic("wa")}Ölçümü gönder</a><a class="b w2" href="#kargo-fiyat">Kargo fiyatları</a><a class="b mn" href="tel:+905398303887" aria-label="Montaj hizmetimiz de mevcuttur, telefonla ara">{ic("usta")}Montaj hizmetimiz de mevcuttur</a></div></div><div class="ph">{im(x["g"],ad+" örneği").replace(' loading="lazy"','')}</div></div></section>
<div class="z" style="border-bottom:1px solid var(--c)"><div class="w"><dl class="kn">{kn}</dl></div></div>
{kfy(a)}
<section class="s"><div class="w mt"><article>{govde(x)}</article><aside><div><h3>{a} için uygun filmler</h3>{li_([(s+"-cam-filmi/",HS[s]["a"]+" cam filmi") for s in hz])}</div><div><h3>Diğer cam filmi hizmetleri</h3>{li_([(h["s"]+"/",h["a"]+" cam filmi") for h in HZ if h["s"][:-10] not in hz])}</div><div><h3>Fiyat ve metraj</h3>{li_([("montaj-ve-kargo-ile-gonderim/#kargo-fiyat","Kargo fiyatları"),("sorular/","Sık sorulan sorular")])}</div><div><h3>{"Yakın iller" if km else "Diğer iller"}</h3>{li_(km+[("montaj-ve-kargo-ile-gonderim/","80 ilin tamamı")])}</div></aside></div></section>
<section class="s z"><div class="w"><div class="hd"><h2>{a}: hangi cama hangi film?</h2></div><ul class="cs n4">{cs}</ul></div></section>
<section class="s"><div class="w"><div class="hd"><h2>Cam filmi örnekleri</h2><p>Fotoğraflar film türlerini gösterir, ile özel çekim değildir.</p></div><div class="gx">{"".join(f"<figure>{im(g,c)}<figcaption>{c}</figcaption></figure>" for g,c in ft)}</div></div></section>
<section class="s" id="sorular"><div class="w"><div class="hd"><h2>{ad} hakkında sorular</h2></div>{fqs2(x["q"])}</div></section>
<section class="s z" id="bolge"><div class="w"><div class="kb"><div class="bg"><h2 style="font-size:clamp(24px,3vw,30px);line-height:1.2">{x["b"]} Bölgesi’nde cam filmi</h2><ul>{"".join(f'<li><a href="@{y["s"]}/">{y["a"]} cam filmi</a></li>' for y in IL_ if y["b"]==x["b"] and y["s"]!=x["s"])}</ul></div></div></div></section>''')
  gv=govde(x);gv=gv[gv.index('</details>'):];w=len(re.sub('<[^>]+>',' ',gv).split());print('il',a,w,'kelime','link',gv.count('class="il"'),'h2-h4',[gv.count(f'<h{q}') for q in(2,3,4)],'gorsel',gv.count('<img'),'' if w>=2500 else 'KISA')

for n in used:
  if not os.path.exists(O+'assets/img/'+n+'.webp'):shutil.copy(S+'g/'+n+'.webp',O+'assets/img/')
