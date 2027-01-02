# son SEO adimi: ilce linkleri, okuma onerileri, tekrar temizligi, alt metinleri, yapisal veri, degisim tarihi
import hashlib,datetime;YAY="2026-12-31"
YT_={**{x:"2027-01-02" for x in("guvenlik-cam-filmi","pencere-cam-filmi","gece-iceriyi-gostermeyen-cam-filmi","cift-cama-cam-filmi-yapilir-mi")},**{x:"2027-01-01" for x in("dukkan-cam-kaplama","mahremiyet-cam-filmi","disaridan-iceriyi-gostermeyen-cam-filmi","isi-yalitimli-cam-filmi")}}
oku=lambda s:open(O+(s+'/' if s else '')+'index.html').read()
def yz(s,t):open(O+(s+'/' if s else '')+'index.html','w').write(t)
HZS=[h['s'] for h in HZ];ILK=sorted(ILCE,key=lambda x:(AVR+AND_).index(x['a']));YZ=[r['s'] for r in REHBER];SAY=['']+HZS+EK+[x['s'] for x in ILK]
SAY=list(dict.fromkeys(SAY));AD2={r['s']:r['a'] for r in REHBER}
# 1) ilcelere giden link sayisi dengeli dagitilir
GL={x['a']:sum(x['a'] in y['k'] for y in ILK) for x in ILK}
def sec(n,uy=lambda x:True):
  l=sorted([x['a'] for x in ILK if uy(x)],key=lambda a:(GL[a],(AVR+AND_).index(a)))[:n]
  for a in l:GL[a]+=1
  return l
kutu=lambda b,l,d:f'<div><h3>{b}</h3><ul>'+''.join(f'<li>{ic("ok")}<a href="{d}{u}">{t}</a></li>' for u,t in l)+'</ul></div>'
def yana(t,x):i=t.index('</aside>');return t[:i]+x+t[i:]
hzl=lambda x:[x['f']]+[c[2] for c in x['c']]
for h in HZ:
  k=h['s'][:-10];l=sec(8,lambda x:k in hzl(x));l+=[a for a in (sec(8-len(l),lambda x:x['a'] not in l) if len(l)<8 else [])]
  t=oku(h['s']);t=yana(t,kutu(f'İlçelere göre {h["a"].lower() if h["a"][0] not in "İI" else "i"+h["a"][1:]} cam filmi',[(ILS[a]+'/',a+' cam filmi') for a in l],'../')+kutu('Karar vermeden önce',[('uygulamalar/','Cam filmi uygulama örnekleri'),('sorular/','Sık sorulan sorular'),('#fiyatlar','m² fiyat tablosu'),('iletisim/','Şubeler ve iletişim')],'../'));yz(h['s'],t)
for s in YZ:
  t=oku(s);t=yana(t,kutu('İlçenizde cam filmi',[(ILS[a]+'/',a+' cam filmi') for a in sec(7)],'../')+kutu('İşinize yarayacaklar',[('#fiyatlar','Cam filmi fiyat tablosu'),('#metraj','Metraj hesaplama'),('uygulamalar/','Uygulama örnekleri'),('sorular/','Sık sorulan sorular')],'../'));yz(s,t)
# 2) ilce: konuya uygun uc yazi + komsu ilce adlari metin icinde linklenir
YS={s:0 for s in YZ};ILM=0
for x in ILK:
  l=list(dict.fromkeys(y for k in hzl(x) for y in TERS.get(k,[])+YED.get(k,[])))+YZ;l=sorted(dict.fromkeys(l),key=lambda y:(YS[y],l.index(y)))[:3]
  for y in l:YS[y]+=1
  t=oku(x['s']);t=yana(t,kutu('Okumanız için',[(y+'/',AD2[y]) for y in l],'../')+kutu('Örnekler ve sorular',[('uygulamalar/','Cam filmi uygulama örnekleri'),('sorular/','Sık sorulan sorular')],'../'))
  i=t.index('<article>');j=t.index('</article>',i);a=t[i:j];n=0
  for b in AVR+AND_:
    if b in(x['a'],'Fatih','Adalar','Kartal') or n>=4:continue
    for m in re.finditer(r'(?<![\w>’])'+b+r'(?=(?:’\w+)?[ ,.;?])(?! (?:Mahalle|mahalle|bezi|Cadde|Sultan|Meydan|Sokak|sokak))',a):
      o=a[:m.start()];
      if o.rfind('<p>')>o.rfind('</p>') and o.count('<a ')==o.count('</a>'):
        a=o+f'<a class="il" href="../{ILS[b]}/">{b}</a>'+a[m.end():];n+=1;break
  ks_=[b for b in x['k'] if f'href="../{ILS[b]}/"' not in a][:3];L_=[f'<a class="il" href="../{ILS[b]}/">{b} cam filmi</a>' for b in ks_];n+=len(L_)
  if len(L_)>1:
    li2=', '.join(L_[:-1])+' ve '+L_[-1];no_=ILK.index(x)%4
    a+='<p>'+[f'Eviniz ya da iş yeriniz ilçe sınırına yakınsa {li2} sayfalarını da okuyun.',f'Yakın çevredeki başka bir adres için {li2} yazılarımıza bakabilirsiniz.',f'İkinci bir eviniz ya da şubeniz komşu ilçedeyse {li2} sayfaları işinize yarar.',f'Komşu ilçeler için de ayrı rehber hazırladık: {li2}.'][no_]+'</p>'
  ILM+=n;t=t[:i]+a+t[j:]
  t=t.replace('{"@type": "ListItem", "position": 2, "name": "'+x['a']+' cam filmi"','{"@type": "ListItem", "position": 2, "name": "Hizmet bölgeleri", "item": "'+ALAN+'/#ilceler"}, {"@type": "ListItem", "position": 3, "name": "'+x['a']+' cam filmi"',1);assert 'Hizmet bölgeleri", "item"' in t
  yz(x['s'],t)
print('ilceye gelen link en az/en cok',min(GL.values()),max(GL.values()),'metin ici ilce linki',ILM)
# 3) ana sayfa: blog metni ikinci kez yazilmaz, yaziya link verilir; eksik ic linkler
t=oku('');i=t.index('id="yazilar"');j=t.index('</section>',i);b=t[i:j]
for r in REHBER:
  k=b.index(f'href="{r["s"]}/"');p=b.index('<details>',k);q=b.index('</details>',p)+10;b=b[:p]+f'<p style="padding-bottom:12px"><a href="{r["s"]}/" style="color:var(--a);font-weight:600" aria-label="Yazının tamamını oku: {r["a"]}">Yazının tamamını oku</a></p>'+b[q:]
def dug(b,u,y):assert b.endswith('</div></div>');return b[:-6]+f'<a class="b tk" href="{u}">{y}</a></div>'
b='</article>'.join(b.split('</article>')[:9])+'</article></div></div></div>'.replace('</div></div></div>','</div></div>') # masaustunde 3 tam sira
t=t[:i]+dug(b,'blog/','Tüm cam filmi yazıları')+t[j:]
for id_,u,y in(('uygulamalar','uygulamalar/','Tüm uygulama örnekleri'),('sorular','sorular/','Tüm soruları gör')):
  i=t.index(f'id="{id_}"');j=t.index('</section>',i);t=t[:i]+dug(t[i:j],u,y)+t[j:]
for a,b in(('<h2>Merak edilenler</h2>','<h2>Cam filmi hakkında merak edilenler</h2>'),('<h2>Camın fotoğrafını gönderin</h2>','<h2>Cam filmi teklifi için fotoğraf gönderin</h2>'),
 ('Aynalı, buzlu, güneş kontrol ve kumlama filmlerden ihtiyacınıza uyanı seçin.</p>','Aynalı, buzlu, içeriyi göstermeyen ve güneş kontrol cam filmi seçeneklerinden size uyanı seçin.</p>')):
  assert t.count(a)==1,a;t=t.replace(a,b)
yz('',t)
# 4) bos alt metinleri fotografin kendi aciklamasiyla dolar
AL={}
for s in SAY:
  for n,a in re.findall(r'<img src="[^"]*img/([\w-]+)\.webp" alt="([^"]+)"',oku(s)):
    if 'örneği' not in a and len(a)>len(AL.get(n,('',0))[0]) and len(a)<60:AL[n]=(a,0)
AL.setdefault('enerji-tasaruufu-icin-cam-filmi',('Güneş alan pencerenin önünde duran kişi',0));AL.setdefault('gunes-kontrol-cam-film',('Güneş alan cam cepheli salon',0))
YG={'aynali-cam-filmi-uygulamasi': 'Bahçeyi ayna gibi yansıtan aynalı cam filmi uygulaması', 'buzlu-serit-ofis-bolme': 'Ofis bölmesinde buzlu şeritli cam', 'gunes-alan-cam-cephe': 'Güneş alan geniş cam cephe', 'aynali-camli-apartman': 'Gökyüzünü yansıtan apartman camları', 'cam-balkon-manzarali': 'Manzaraya açılan camlı balkon', 'cam-bolmeli-toplanti-odasi': 'Cam bölmeli modern toplantı odası', 'desenli-kumlama-toplanti-odasi': 'Toplantı odasında desenli kumlama cam', 'gunesli-cam-cepheli-bina': 'Güneş ışığı vuran cam cepheli bina', 'desenli-toplanti-odasi-cami': 'Geometrik desenli toplantı odası camı', 'guzellik-salonu-is-yeri': 'Modern güzellik salonu, iş yeri', 'gunes-alan-salon': 'Güneş alan geniş camlı salon', 'cam-cepheli-bina': 'Çok katlı cam cepheli bina', 'cam-temizligi-cekcek': 'Çekçekle cam yüzeyi hazırlama', 'buzlu-desenli-toplanti-odasi': 'Buzlu desenli camla ayrılmış toplantı odası', 'gunesli-oturma-odasi': 'Güneş alan oturma odası', 'gece-isikli-ev-penceresi': 'Gece ışığı yanan evin dışarıdan görünümü', 'cam-kapida-yazi': 'Cam girişte showroom yazısı', 'farkli-ton-cephe-camlari': 'Farklı tonlarda cephe camları', 'cam-cepheli-dukkan': 'Cam cepheli, ışıklı dükkân', 'genis-camli-yatak-odasi': 'Geniş camlı, manzaralı yatak odası', 'yansitan-camli-ev': 'Camları bahçeyi yansıtan ev', 'gun-batimi-cam-kule': 'Gün batımında güneş alan cam kule'}
for k_,v_ in YG.items():AL[k_]=(v_,0)
bosal=0
for s in SAY:
  def f(m):
    global bosal
    a=AL.get(m[2],('',))[0];bosal+=not a;return m[1]+m[2]+'.webp" alt="'+a+'"'
  yz(s,re.sub(r'(<img src="[^"]*img/)([\w-]+)\.webp" alt="(?:[^"]*örneği)?"',f,oku(s)))
# kart yazisiyla ayni olan aciklama farklilastirilir
for s in SAY:yz(s,re.sub(r'alt="([^"]+)"([^>]*>(?:</div>)?<(?:span|h3)>(?:<a [^>]*>)?)([^<]+)<',lambda m:(f'alt="{m[1]} uygulaması fotoğrafı"' if m[1].lower().strip()==m[3].lower().strip() else f'alt="{m[1]}"')+m[2]+m[3]+'<',oku(s)))
print('aciklamasiz gorsel',bosal)
# 5) yapisal veri
def ldek(s,o):yz(s,oku(s).replace('</head>','<script type="application/ld+json">'+json.dumps({"@context":"https://schema.org",**o},ensure_ascii=False)+'</script></head>',1))
lst=lambda l:[{"@type":"ListItem","position":i+1,"name":n,"url":f'{ALAN}/{u}/'} for i,(u,n) in enumerate(l)]
ldek('hizmetler',{"@type":"ItemList","name":"Cam filmi hizmetleri","itemListElement":lst([(h['s'],h['a']+' cam filmi') for h in HZ])})
ldek('blog',{"@type":"Blog","name":"Ada Cam Filmi blogu","url":ALAN+"/blog/","inLanguage":"tr","blogPost":[{"@type":"BlogPosting","headline":BB[y][1],"url":f'{ALAN}/{y}/'} for y in YZ]})
q=re.findall(r'<details><summary>(.*?)</summary>(.*?)</details>',oku('sorular')[oku('sorular').index('<main'):],re.S);tm=lambda z:re.sub('<[^>]+>','',z).strip()
ldek('sorular',{"@type":"FAQPage","mainEntity":[{"@type":"Question","name":tm(a),"acceptedAnswer":{"@type":"Answer","text":tm(b)}} for a,b in {tm(a):(a,b) for a,b in q}.values()]})
# 6) degisim tarihi: yalnizca govde metni degisince yenilenir
TF=S+'mim/tarih.json';TR=json.load(open(TF)) if os.path.exists(TF) else {};bg=datetime.date.today().isoformat()
for s in SAY:
  t=oku(s);k=hashlib.md5((re.search('<title>.*?</title>',t)[0]+t[t.index('<main'):t.index('</main>')]).encode()).hexdigest();r=s+'/' if s else ''
  if TR.get(r,[''])[0]!=k:TR[r]=[k,bg]
  t=t.replace('"@type": "Article",',f'"@type": "Article", "datePublished": "{YT_.get(s,YAY)}", "dateModified": "{TR[r][1]}",',1)
  t=t.replace('"@type": "LocalBusiness", "@id": "'+ALAN+'/#firma", "name": "Ada Cam Filmi",','"@type": "LocalBusiness", "@id": "'+ALAN+'/#firma", "name": "Ada Cam Filmi", "image": "'+ALAN+'/assets/paylas/gunesli-cam-cepheli-bina.jpg", "logo": "'+ALAN+'/assets/ada-simge.svg",')
  yz(s,t)
json.dump(TR,open(TF,'w'),indent=0,sort_keys=True)
