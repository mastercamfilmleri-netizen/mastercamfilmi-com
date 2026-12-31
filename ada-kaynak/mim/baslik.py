# uzun basliklar: 4-5 anahtar kelime. sayfa -> (google basligi, H1 devami)
HB={'aynali':('Aynalı Cam Filmi | Ev, Ofis, Bina, Balkon ve Mağaza Camı','ev, ofis, bina, balkon ve mağaza camları için'),
'buzlu':('Buzlu Cam Filmi | Banyo, Ofis, Ev, Kapı ve Klinik Camı','banyo, ofis, ev, kapı ve klinik camları için'),
'kumlama':('Kumlama Cam Filmi | Logo, Yazı, Kapı, Vitrin ve Ofis Camı','logo, yazı, kapı, vitrin ve ofis camları için'),
'dekoratif':('Dekoratif Cam Filmi | Desenli, Şeritli, Baskılı, Ev ve Ofis','desenli, şeritli ve baskılı ev, ofis camları için'),
'ofis':('Ofis Cam Filmi | Plaza, Toplantı Odası, Bölme, Kapı ve Cephe','plaza, toplantı odası, bölme, kapı ve cephe için'),
'isyeri':('İş Yeri Cam Filmi | Mağaza, Vitrin, Klinik, Kafe ve Atölye','mağaza, vitrin, klinik, kafe ve atölye için'),
'balkon':('Balkon Cam Filmi | Cam Balkon, Teras, Kış Bahçesi ve Ev','cam balkon, teras, kış bahçesi ve ev için'),
'ev':('Ev Cam Filmi | Salon, Yatak Odası, Banyo, Mutfak ve Balkon','salon, yatak odası, banyo, mutfak ve balkon için'),
'bina':('Bina Cam Filmi | Plaza, Apartman, Site, Otel ve Dış Cephe','plaza, apartman, site, otel ve dış cephe için'),
'gunes-kontrol':('Güneş Kontrol Cam Filmi | Ev, Ofis, Balkon, Vitrin ve Bina','ev, ofis, balkon, vitrin ve bina camları için'),
'iceriyi-gostermeyen':('İçeriyi Göstermeyen Cam Filmi | Ev, Ofis, Banyo ve Balkon','ev, ofis, banyo, balkon ve kapı camları için')}
IB={}
for z in '''Şişli|Ofis, Plaza, Mağaza, Ev ve Klinik
Kağıthane|Ev, Ofis, Plaza, Balkon ve İş Yeri
Beşiktaş|Ofis, Ev, Plaza, Balkon ve Mağaza
Sarıyer|Villa, Ofis, Plaza, Ev ve Balkon
Beyoğlu|Mağaza, Otel, Ev, Ofis ve Kafe
Fatih|Ev, Otel, Mağaza, Ofis ve Klinik
Bakırköy|Balkon, Ev, Mağaza, Ofis ve Klinik
Arnavutköy|Ev, Villa, Depo, Ofis ve Balkon
Avcılar|Ev, Balkon, Mağaza, Ofis ve Bina
Bağcılar|İş Yeri, Atölye, Ofis, Ev ve Mağaza
Bahçelievler|Ev, Ofis, Balkon, Klinik ve Mağaza
Başakşehir|Balkon, Site, Ofis, Ev ve İş Yeri
Bayrampaşa|İş Yeri, Mağaza, Atölye, Ev ve Ofis
Beylikdüzü|Balkon, Site, Ev, Ofis ve Mağaza
Büyükçekmece|Ev, Villa, Yazlık, Balkon ve Ofis
Çatalca|Ev, Villa, Çiftlik Evi, Depo ve Ofis
Esenler|Ev, İş Yeri, Mağaza, Balkon ve Ofis
Esenyurt|Bina, Plaza, Balkon, Ev ve Depo
Eyüpsultan|Bina, Villa, Ofis, Ev ve Balkon
Gaziosmanpaşa|Ev, Bina, Balkon, Mağaza ve Ofis
Güngören|İş Yeri, Mağaza, Ofis, Ev ve Atölye
Küçükçekmece|Bina, Site, Balkon, Ofis ve Ev
Silivri|Ev, Yazlık, Villa, Fabrika ve Balkon
Sultangazi|Ev, Balkon, Bina, Atölye ve Mağaza
Zeytinburnu|Mağaza, Balkon, Ev, Ofis ve Otel
Adalar|Ev, Köşk, Otel, Pansiyon ve Kafe
Ataşehir|Ofis, Plaza, Balkon, Ev ve Bina
Beykoz|Villa, Ev, Ofis, Balkon ve Restoran
Çekmeköy|Ev, Villa, Site, Balkon ve Ofis
Kadıköy|Ev, Kafe, Ofis, Klinik ve Balkon
Kartal|Bina, Plaza, Balkon, Ofis ve Ev
Maltepe|Balkon, Ev, Site, Ofis ve Klinik
Pendik|Ofis, Ev, Otel, Balkon ve Fabrika
Sancaktepe|Ev, Site, Mağaza, Balkon ve Atölye
Sultanbeyli|İş Yeri, Mağaza, Ev, Ofis ve Bina
Şile|Ev, Yazlık, Pansiyon, Villa ve Kafe
Tuzla|Ofis, Fabrika, Ev, Villa ve Balkon
Ümraniye|İş Yeri, Ofis, Plaza, Ev ve Mağaza
Üsküdar|Ev, Ofis, Balkon, Klinik ve Mağaza'''.split('\n'):
  a,b=z.split('|');k=b.replace('İ','i').replace('I','ı').lower();IB[a]=(f'{a} Cam Filmi | {b} Cam Filmi',k+' camları için')
assert len(IB)==39 and len({b for b,_ in IB.values()})==39
