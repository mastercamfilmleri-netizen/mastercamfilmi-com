from bs4 import BeautifulSoup as BS
MR='/home/user/mastercamfilmi-com/'
exec(open(S+'mim/metin.py').read())
YH['transparan-cam-filmi']=(YH['transparan-cam-filmi'][0],'Transparan Cam Filmi: Şeffaf UV Koruması')+YH['transparan-cam-filmi'][2:]
def _t(k,t):v=list(YB[k]);v[2]=t;YB[k]=tuple(v)
_t('uv-kontrol-cam-filmi','UV Kontrol Cam Filmi: Şeffaf Güneş Koruması');_t('disaridan-gostermeyen-cam-filmi','Dışarıdan Göstermeyen Cam Filmi Gece Gizler mi?');_t('isi-kesen-cam-filmi-modelleri-ve-fiyatlari','Isı Kesen Cam Filmi Modelleri ve Fiyat Etkenleri')
GD={'cam-filmi-3':'cam-filmi-17','m-one-way-vision':'cam-filmi-15','temsili-2':'ada-usta','cam-filmi-21':'cam-filmi-11'}
YOL={'galeri':'galeri','referanslar':'galeri','':''}
DUZ=[('Master Cam Filmi ana sayfa','İlçenize göre randevu'),('Master Cam Filmi modelleri','Motifi camınıza göre ayarlayalım'),('Master Cam Filmi ile gizlilik çözümleri','Gizlilik için doğru filmi seçelim'),('Master Cam Filmi uygulama hizmeti','Kumlama uygulaması için bilgi alın'),('Master Cam Filmi','Ada Cam Filmi'),
("Merkezimiz Kağıthane'de, şubelerimiz Ümraniye ve Beylikdüzü'nde.","Merkezimiz Kağıthane'de, şubelerimiz Kadıköy ve Beylikdüzü'nde."),
("İlçede şubemiz bulunduğu için küçük düzeltmeler uzun süre beklemez.","İlçedeki işleri Kadıköy şubemizle planlıyoruz."),("Ümraniye'de şubemiz var. ","Ümraniye'deki işleri Kadıköy şubemizle planlıyoruz. "),("Ümraniye'deki ekip","Anadolu yakasındaki ekip"),('Şubeyle çalışmanın pratik yanı','Aynı yakada randevu planlamak'),('Şubeniz numune gösteriyor mu?','Numuneleri görebilir miyim?')]
AK={}
def al(s):
  if s in AK:return AK[s]
  h=open(MR+s+'/index.html').read()
  for a,b in DUZ:h=h.replace(a,b)
  d=BS(h,'html.parser');A=d.find('article');gs=[GD.get(x,x) for x in(re.search(r'img/([\w-]+)\.webp',i['src'])[1] for i in d.select('.konu-ust img, article .arafo img'))]
  kis=A.select_one('.kis');kis=kis.find('p').get_text(' ',strip=True) if kis else ''
  il=[a['href'].strip('/') for a in A.select('.ilg a')]
  fq=[(x.summary.get_text(' ',strip=True),''.join(str(p) for p in x.find_all('p')).replace('<p>','',1)[:-4]) for x in A.find_all('details')]
  for x in A.select('.imz,.kis,.ilg,details,script'):x.decompose()
  for x in A.find_all('figure'):
    if x.find('video'):x.decompose()
  for x in A.find_all('h2'):
    if x.a:x.a.unwrap()
    x.string=x.get_text(' ',strip=True)
    if 'sık sorulan' in x.string.lower():x.decompose()
  ara=A.select_one('.arafo')
  if ara:ara.replace_with('[[ARA]]')
  # bolum yazilari
  sec=[];cur=None
  for x in list(A.children):
    if getattr(x,'name',None)=='h2':cur=[x.get_text(),''];sec.append(cur)
    else:
      if cur is None:
        if not str(x).strip():continue
        cur=['Kısa bakış',''];sec.append(cur)
      cur[1]+=str(x)
  AK[s]=dict(g=gs,kis=kis,il=il,fq=fq,sec=[(a,b) for a,b in sec if b.strip()]);return AK[s]
def bag(t,dis=()):
  def f(m):
    p=m[1].strip('/');p=YON.get(p,p)
    return f'href="@{p}/"' if p else 'href="@"'
  return re.sub(r'href="/([^"#]*)(?:#[^"]*)?"',f,t)
YON={'hizmetler':'hizmetlerimiz','uygulamalar':'galeri','referanslar':'galeri','sorular':'sik-sorulan-sorular','cam-filmi-nedir':'cam-filmi-nedir-ne-ise-yarar','esyalar-neden-solar':'cam-filmi-solmayi-nasil-azaltir','aynali-cam-filmi-gece-gosterir-mi':'aynali-cam-filmi-ozellikleri-ve-faydalari','buzlu-cam-ofis-bant-mi-tam-kaplama-mi':'buzlu-cam-filmi','kumlama-logo-icin-dosya-hazirlama':'kumlama-cam-filmi','gunes-kontrol-filminde-ton-secimi':'gunes-kontrol-cam-filmi','cam-filmi-fiyatlari':'isi-kesen-cam-filmi-modelleri-ve-fiyatlari'}
for x in 'atasehir cekmekoy kadikoy maltepe umraniye uskudar'.split():YON[x+'-cam-filmi']=x+'-cam-filmi-cam-filmi-uzmani'
YON['kagithane-cam-filmi']='kagithane-cam-filmi-cam-filmi-modelleri';YON['kartal-cam-filmi']='kartal-cam-filmi-cam-filmi-fiyatlari'
ESKI={x['s']:x for x in REHBER}
def ekle(hedef):return [(a,'<p>'+b+'</p>') for e,h in YON.items() if h==hedef and e in ESKI for a,b in ESKI[e]['m']]
def kimlik(t):
  t=t.lower().replace('i̇','i')
  for a,b in zip('çğıöşüâ','cgiosua'):t=t.replace(a,b)
  return re.sub(r'[^a-z0-9]+','-',t).strip('-')[:60]
def govde(sec,ara,ad):
  gor=set();o='';toc=[];ar=False
  for a,b in sec:
    k=kimlik(a)
    while k in gor:k+='-2'
    gor.add(k);toc.append((k,a));b=b.replace('[[ARA]]',f'<figure class="ar">{im(ara,ad+" uygulama örneği")}</figure>' if ara else '');ar|='class="ar"' in b
    o+=f'<h2 id="{k}">{a}</h2>{b}'
  if ara and not ar:
    p=[m.start() for m in re.finditer('<h2 ',o)];i=p[len(p)//2];o=o[:i]+f'<figure class="ar">{im(ara,ad+" uygulama örneği")}</figure>'+o[i:]
  return bag(re.sub(r'<p>\s*</p>','',o)),'<details class="ic1" open><summary>Bu sayfada</summary><ul>'+''.join(f'<li><a href="#{k}">{a}</a></li>' for k,a in toc)+'</ul></details>'
# --- hizmetler
for h in HZ:
  h['t']=h['a']+' cam filmi';h['kis']='';sec=[]
  if h['s'] not in EK_M:
    k=al(h['s']);h['kis']=k['kis'];sec=list(k['sec']);vq={a for a,_ in h['q']};h['q']=h['q'][:2]+[x for x in k['fq'] if x[0] not in vq];h['ara']=next((g for g in k['g'][::-1] if g!=h['g']),'');h['il']=k['il']
    if h['s']=='ofis-cam-filmi':h['kis']=k['kis']
  else:sec=[(a,'<p>'+b+'</p>') for a,b in EK_M[h['s']]];h['ara']={'is-yeri-cam-filmi':'cam-filmi-11','balkon-cam-filmi':'cam-filmi-17'}[h['s']];h['il']=[]
  ow=[(a,'<p>'+b+'</p>') for a,b in h['m']];h['sec']=(ow+sec if h['s'] in EK_M else sec+ow+ekle(h['s']));h['ti']=f'{h["t"]} | İstanbul';h['ds']=None
SIRA=['aynali-cam-filmi','buzlu-cam-filmi','kumlama-cam-filmi','dekoratif-cam-filmi','desenli-cam-filmi','seritli-cam-filmi','transparan-cam-filmi','gunes-kontrol-cam-filmi','isi-yalitimli-cam-filmi','iceriyi-gostermeyen-cam-filmi','guvenlik-cam-filmi','one-way-vision-cam-filmi','folyo-kaplama','ofis-cam-filmi','is-yeri-cam-filmi','balkon-cam-filmi','ev-cam-filmi','bina-cam-filmi']
for s,(a,ti,ds,l) in YH.items():
  k=al(s);HZ.append(dict(s=s,a=a,t=a if s=='folyo-kaplama' else a+' cam filmi',g=k['g'][0],l=l,o=None,m=[],u=[],d=[],c=[],q=k['fq'],ft=[],kis=k['kis'],sec=k['sec'],ara=next((g for g in k['g'][1:] if g!=k['g'][0]),'cam-filmi-10'),il=k['il'],ti=ti,ds=ds))
HZ.sort(key=lambda h:SIRA.index(h['s']))
