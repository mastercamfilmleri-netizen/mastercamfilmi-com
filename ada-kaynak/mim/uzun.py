# uzun hizmet makaleleri: uzun/*.txt -> h['uz'] = [(seviye, baslik, [paragraflar])]
UZ={}
import glob
for f in sorted(glob.glob(S+'mim/uzun/*.txt')):
  for b in open(f).read().split('@')[1:]:
    n,t=b.split('\n',1);l=UZ.setdefault(n.strip('+ '),[])
    for z in t.split('\n'):
      z=z.strip().replace("'",'’')
      if not z:continue
      k=len(z)-len(z.lstrip('#'))
      if k:l.append([k+1,z[k:].strip(),[]])
      else:l[-1][2].append(z)
ARA={'aynali':[('temsili-5','Camları dışarıyı yansıtan modern ev'),('temsili-3','Yüksek cam cephelerde yansıma')],'buzlu':[('mat-camli-surme-kapi','Mat camlı sürme kapılar'),('mavi-banyo-buzlu-cam','Banyoda buzlu camlı pencere')],'kumlama':[('cam-filmi-8','Toplantı odasında mat bant'),('mat-camli-surme-kapi','Mat camlı sürme kapılar')],'dekoratif':[('renkli-vitray-cam','Renkli vitray görünümlü cam'),('buzlu-desenli-toplanti-odasi','Toplantı odasında geometrik desenli cam')],'ofis':[('cam-filmi-16','Bölme camında buzlu ve şeritli film'),('temsili-4','Gün ışığı alan cam cephe')],'isyeri':[('cam-filmi-11','Mağaza camında aynalı film'),('magaza-vitrini','Aydınlatılmış mağaza vitrini')],'balkon':[('temsili-6','Bahçeye açılan geniş camlar'),('cam-korkuluklu-balkonlar','Cam korkuluklu apartman balkonları')],'ev':[('temsili-5','Camları dışarıyı yansıtan modern ev'),('banyo-buzlu-pencere','Banyoda buzlu camlı pencere')],'bina':[('temsili-8','Güneşi yansıtan cam cepheli bina'),('cam-filmi-7','Eğimli cam cephede güneş kontrol filmi')],'gunes-kontrol':[('cam-filmi-solmayi-nasil-azaltir','Güneş alan salon'),('farkli-ton-cephe-camlari','Farklı tonlarda görünen cephe camları')],'iceriyi-gostermeyen':[('temsili-8','Güneşi yansıtan cam cephe'),('mat-camli-surme-kapi','Mat camlı sürme kapılar')]}
AC={'aynali':'Aynalı cam filmi gündüz içeriyi gizler, manzarayı korur. Çeşitleri, gece görünümü, uygulaması ve 500 TL + KDV’den başlayan fiyatları.',
'buzlu':'Buzlu cam filmi gece gündüz gizlilik sağlar, ışığı kesmez. Banyo ve ofis için tam kaplama, bant ölçüsü, bakım ve m² fiyatı.',
'kumlama':'Kumlama cam filmi ile kapı ve vitrine logo, yazı ve şerit. Dosya hazırlığı, tasarım örnekleri, uygulama ve fiyat bilgisi.',
'dekoratif':'Dekoratif cam filmi çeşitleri: şeritli, desenli, vitray ve özel baskı. Ev ve ofis için desen seçimi, uygulama ve fiyatlar.',
'ofis':'Ofis cam filmi ile ekran parlamasını azaltın, toplantı odasında gizlilik sağlayın. Film seçimi, uygulama planı ve m² fiyatı.',
'isyeri':'İş yeri cam filmi: vitrin, kapı ve bölme camı için gizlilik, logo ve güneş kontrolü. Mesleğe göre öneriler ve fiyatlar.',
'balkon':'Balkon cam filmi ile cam balkonda sıcağı ve karşıdan bakışı azaltın. Katlanır panelde uygulama, yöne göre seçim ve fiyatlar.',
'ev':'Ev cam filmi: salon, yatak odası, mutfak ve banyo için hangi film uygun? Güneş, gizlilik, uygulama günü ve m² fiyatı.',
'bina':'Bina cam filmi ile cephede güneş kontrolü ve düzenli görünüm. Yönetim kararı, örnek cephe, toplu uygulama planı ve fiyat.',
'gunes-kontrol':'Güneş kontrol cam filmi sıcağı, parlamayı ve UV ışınlarını azaltır. Ton seçimi, cephe yönü, cam uyumu ve m² fiyatları.',
'iceriyi-gostermeyen':'İçeriyi göstermeyen cam filmi: gündüz aynalı, gece buzlu. Oda oda doğru seçim, gece testi, uygulama ve m² fiyatları.'}
def uzun(h):
  s=h['s'][:-10];o='';son=2;h2=0;n2=sum(k==2 for k,_,_ in UZ[s]);yer_={max(2,n2//4):0,n2*3//5:1};kel=0
  for k,b,ps in UZ[s]:
    k=min(k,son+1)
    if k==2:
      if h2 in yer_:
        g,a=ARA[s][yer_[h2]];o+=f'<figure class="ar">{im(g,h["a"]+" cam filmi: "+a)}<figcaption>{a}</figcaption></figure>'
      h2+=1
    son=k;ID=f' id="b{h2}"' if k==2 else '';o+=f'<h{k}{ID}>{b}</h{k}>'+''.join(f'<p>{p}</p>' for p in ps);kel+=len(b.split())+sum(len(p.split()) for p in ps)
  print(s,kel,'kelime');assert kel>=2000 and len(AC[s])<=160,(s,kel,len(AC[s]));return icindekiler([b for k,b,_ in UZ[s] if k==2])+o
def icindekiler(l):return '<details class="icd"><summary>İçindekiler</summary><ol>'+''.join(f'<li><a href="#b{i+1}">{b}</a></li>' for i,b in enumerate(l))+'</ol></details>'
