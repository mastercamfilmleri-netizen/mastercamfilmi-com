exec(open(S+'mim/ilce_uzun.py').read())
HS={h['s'][:-10]:h for h in HZ}
li_=lambda l:'<ul>'+''.join(f'<li>{ic("ok")}<a href="@{u}">{t}</a></li>' for u,t in l)+'</ul>'
say_=0
for no,x in enumerate(sorted(ILCE,key=lambda x:(AVR+AND_).index(x['a']))):
  a=x['a'];ad=a+' cam filmi';u=f'{ALAN}/{x["s"]}/'
  hz=list(dict.fromkeys([x['f']]+[c[2] for c in x['c']]))
  hav=[]
  for s in hz:
    for g in HS[s]['ft']:
      if g[0] not in [z[0] for z in hav]:hav.append(g)
  k=no%len(hav);hav=hav[k:]+hav[:k];hero=(HS[hz[no%len(hz)]]['g'],HS[hz[no%len(hz)]]['a']+' cam filmi örneği');ft=hav[:3]
  mt=uzun_ilce(x,ft)
  mt,n=iclink(mt,None,'@',18,KLX);say_+=n
  kn=''.join(f'<div><dt>{p}</dt><dd>{q}</dd></div>' for p,q in zip(['Yaka','Yapılar','Sık görülen istek','m² fiyatı'],[x['y']+' Yakası',x['n'][0],x['n'][1],TABAN+'’den başlar']))
  cs=''.join(f'<li><h3>{p}</h3><p>{q}</p><a href="@{l}-cam-filmi/">{HS[l]["a"]} cam filmi</a></li>' for p,q,l in x['c'])
  dg=''.join(f'<a href="@{h["s"]}/">{im(h["g"],"")}<span>{h["a"]} cam filmi</span></a>' for h in HZ)
  form=re.sub(r'<h2>.*?</h2>',f'<h2>{ad} için teklif alın</h2>',fo,count=1).replace('name="ilce"',f'name="ilce" value="{a}"',1)
  ld={"@context":"https://schema.org","@graph":[{"@type":"Service","name":ad,"serviceType":"Cam filmi uygulaması","description":x['l'],"areaServed":{"@type":"AdministrativeArea","name":a+", İstanbul"},"url":u,"provider":{"@type":"LocalBusiness","@id":ALAN+"/#firma","name":"Ada Cam Filmi","url":ALAN+"/","telephone":"+902122940918"}},{"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Ana sayfa","item":ALAN+"/"},{"@type":"ListItem","position":2,"name":ad,"item":u}]},{"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":c}} for q,c in x['q']]}]}
  t=f'''<!doctype html><html lang="tr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>{IB[a][0]}</title><meta name="description" content="{html.escape(x["d"])}"><link rel="canonical" href="{u}"><link rel="icon" href="@assets/ada-simge.svg"><link rel="stylesheet" href="@assets/ada.css"><script type="application/ld+json">{json.dumps(ld,ensure_ascii=False).replace("@","&at;")}</script></head><body>
{hd2}<main><section class="dk he hz1"><div class="w"><div><nav class="cr" aria-label="Sayfa yolu"><a href="@">Ana sayfa</a><span>/</span><a href="@#ilceler">Hizmet bölgeleri</a><span>/</span><span aria-current="page">{a}</span></nav><h1>{a} <em>cam filmi</em>: {IB[a][1]}</h1><p>{x["l"]}</p><div class="cta"><a class="b" href="#teklif">{ic("wa")}Ölçümü gönder</a><a class="b w2" href="tel:+902122940918">{ic("tel")}Hemen ara</a></div></div><div class="ph">{im(hero[0],hero[1]).replace(' loading="lazy"','')}</div></div></section>
<div class="z" style="border-bottom:1px solid var(--c)"><div class="w"><dl class="kn">{kn}</dl></div></div>
<section class="s"><div class="w mt"><article>{mt}</article><aside><div><h3>{a} için uygun filmler</h3>{li_([(s+"-cam-filmi/",HS[s]["a"]+" cam filmi") for s in hz])}</div><div><h3>Fiyat ve metraj</h3>{li_([("#fiyatlar","Cam filmi fiyat tablosu"),("#metraj","Metraj hesaplama")])}</div><div><h3>Yakın ilçeler</h3>{li_([(ILS[z]+"/",z+" cam filmi") for z in x["k"]])}</div></aside></div></section>
<section class="s z"><div class="w"><div class="hd"><h2>{a}: hangi cama hangi film?</h2></div><ul class="cs n4">{cs}</ul></div></section>
<section class="s"><div class="w"><div class="hd"><h2>Cam filmi uygulama örnekleri</h2><p>Fotoğraflar film türlerini gösterir, ilçeye özel çekim değildir.</p></div><div class="gx">{"".join(f"<figure>{im(g,c)}<figcaption>{c}</figcaption></figure>" for g,c in ft)}</div></div></section>
{form}
<section class="s" id="sorular"><div class="w"><div class="hd"><h2>{ad} hakkında sorular</h2></div><div class="fq">{"".join(f"<details><summary>{q}</summary><p>{c}</p></details>" for q,c in x["q"])}</div></div></section>
<section class="s z"><div class="w"><div class="hd"><h2>Cam filmi hizmetlerimiz</h2></div><div class="dg">{dg}</div></div></section></main>{ft2}</body></html>'''
  yaz(x['s']+'/',t,'../');p=O+x['s']+'/index.html';y=open(p).read().replace('&at;','@');open(p,'w').write(y)
print('ilce',len(ILCE),'metin ici link',say_)
print('eksik (kisa haliyle kalir)',EKS)
