# adacamfilmi.com kaynak dosyaları ve kalınan yer

Yayın deposu: `mastercamfilmleri-netizen/Ada` (main). Son yayın: e7e723d.

## Kurma
Betiklerdeki `S=` yolu bu klasörü göstermeli. Yayın deposu `S/uzak/` içine klonlanır.
1. `python3 mim/kur4.py` -> `S/ada-site2/`
2. `python3 mim/hiz.py` -> `S/ada-son/` (yayına hazır)
3. Test: `python3 son.py -v`, `node c5.js`, `node mim/tik3.js ada-son`, `bash lh/hepsi.sh mobil` (8123 portunda `ada-son` sunulur)
4. `ada-son` içeriği `uzak` deposuna kopyalanır, işlenir ve gönderilir.

## Bitti
11 hizmet makalesi (2000+ kelime), uzun başlıklar, meta ve paylaşım görselleri, görsel site haritası, hız, telefon uyumu, 15 yıl bölümü.

## Sürüyor
39 ilçe makalesi en az 2500 kelimeye çıkarılacak: `mim/ilceuzun/*.txt` (`@İlçe` ya da ek için `@+İlçe`, `#` H2, `##` H3, `###` H4).
`mim/ilce_uzun.py` metni sayfaya bağlar; 2500 kelimeye ulaşmayan ilçe kısa hâliyle kalır ve eksik kelime sayısı `kur4.py` çıktısında yazar.
Bitti ve yayında (39): Kağıthane, Şişli, Kadıköy, Beylikdüzü, Beşiktaş, Sarıyer, Beyoğlu, Fatih, Bakırköy, Üsküdar, Ataşehir, Ümraniye, Maltepe, Kartal, Pendik, Tuzla, Bahçelievler, Bağcılar, Küçükçekmece, Başakşehir, Esenyurt, Avcılar, Zeytinburnu, Eyüpsultan, Gaziosmanpaşa, Bayrampaşa, Esenler, Güngören, Sultangazi, Arnavutköy, Büyükçekmece, Çatalca, Silivri, Adalar, Beykoz, Çekmeköy, Sancaktepe, Sultanbeyli, Şile.
39 ilçenin hepsi bitti, kalan ilçe yok.
Yayın: `bash yayinla.sh "mesaj"`.

## Bekleyen
- Yayınlandı (1 Ocak 2027): ana sayfa Google başlığı ve açıklaması, telefonda hizmetler alt alta, 6 blog yazısı 2000+ kelime (`mim/bloguzun/`, `mim/blogs.py`).
- HTTPS sertifikası çıkınca kontrol ve "Enforce HTTPS".

## 2027-01-01: iç link ve SEO denetimi
- `mim/seo.py` (kur4.py sonunda çalışır): ilçelere dengeli link (her ilçe 7-9 kutu linki), okuma önerileri, ana sayfadaki tekrar blog metinlerinin kaldırılması, görsel açıklamaları, FAQPage/ItemList/Blog verisi, yayın ve değişim tarihi.
- `mim/tarih.json`: sitemap `lastmod` kaynağı; yalnızca sayfa metni değişince yenilenir. Silmeyin.
- `denet.py`: iç link ve başlık denetimi.

## 2027-01-01: 4 yeni blog yazısı (YAYINLANDI)
- dukkan-cam-kaplama, mahremiyet-cam-filmi, disaridan-iceriyi-gostermeyen-cam-filmi, isi-yalitimli-cam-filmi. Metinler `mim/bloguzun/4.txt` ve `5.txt`, başlıklar `mim/blogs.py`, kart bilgisi `icerik.py` (REHBER).
- `mim/blogtaslak/`: çift cam ve temizlik yazıları, kullanıcı istemedi, yalnızca taslak.

## 2027-01-01: düşük kaliteli görseller değişti (YAYINLANDI)
- Yalnızca zayıf/düşük çözünürlüklü görseller Pexels fotoğraflarıyla değişti (ücretsiz ticari kullanım). Kaynak adresleri: `g/kaynak.json`.
- İyi olan görsellere ve Uygulamalar sayfasındaki gerçek iş fotoğraflarına dokunulmadı; üç bulanık iş fotoğrafı ile bir düşük çözünürlüklü kapı fotoğrafı galeriden çıkarıldı.
- Kullanıcı isteğiyle dükkan cam kaplama ve mahremiyet yazılarının görselleri ayrıca yenilendi (cam-cepheli-dukkan, genis-camli-yatak-odasi).
- Kullanıcı isteğiyle ana sayfanın ilk görseli, balkon, iş yeri ve kumlama görselleri yenilendi. Kullanıcı görselleri onaylayınca haber verecek; sonra Google/paylaşım görselleri (LocalBusiness image dahil) aynı görsellere çevrilecek. Hedef: bütün sayfalar hız 100.
- Kullanıcı diğer görselleri onayladı. İlk görsel güneşli binaya, aynalı görseli ayna gibi yansıtan binaya çevrildi; Google/paylaşım görselleri eşitlendi. hiz.py yeni boylar: 200/360/480/660/860/1100. gz.py: gzip veren yerel ölçüm sunucusu.
- Aynalı görseli kullanıcı isteğiyle bulutları yansıtan modern plazaya çevrildi (aynali-cam-filmi-plaza).
- Aynalı görseli 'yapay durdu' denince doğal renkli gerçek plaza fotoğrafına çevrildi (aynali-cam-filmi-is-merkezi).
- Aynalı görseli kullanıcının gönderdiği görselle değişti (aynali-cam-filmi-uygulamasi).
- Hız: yazı tipi yalnızca kullanılan kalınlık/genişlik aralığına indirildi (53 KB -> 34 KB, hiz.py), ana görsel hafifletildi. Ana sayfa mobil 100. Lighthouse'u tek tek çalıştırın; paralel ölçüm 98-99 gösterebilir.
- Google Search Console doğrulama dosyası (google72cfa6d64d70bbd7.html) kökte; hiz.py yazar. Silinirse doğrulama düşer. HTTPS Cloudflare üzerinden açık (SSL modu Full).

## 2027-01-01: Kargo ile gönderim (TASLAK, YAYINDA DEĞİL)
- Kullanıcı: menüde "Kargo ile Gönderim", tıklanınca bütün iller, her il için uzun SEO makalesi ve iç link. Fiyatları sonra kendisi verecek; film kargo fiyatı YAZILMADI. Önce tasarım onayı.
- `mim/kargo.py` il listesi sayfası (kargo-ile-gonderim) ve il sayfalarını kurar; `mim/il/<il>.txt` varsa il otomatik linklenir. En az 2000 kelime kontrolü var. İstanbul #ilceler'e gider.
- Bütün iller yazılmadan yayinla.sh çalıştırmayın (il listesinde linksiz iller kalır).
- Kullanıcı: "İstanbul'u çıkar, 80 il olarak aynı mantıkta hazırla hepsini." Başlık "<İl> Cam Filmi | Aynalı, Buzlu, ..." (il aramasından trafik), sayfa üstünde kargo ile gönderim + fiyat tablosu. Fiyatlar kullanıcıdan gelecek: kargo.py KFIYAT / KNOT; boşken "Fiyat sor" çıkar.
- Her il en az 2500 kelime, H2-H4, 3 görsel, 10+ iç link, başka illerle ortak cümle yok: `python3 ilkontrol.py`. Kalan iller: BOLGE listesinde olup mim/il/ içinde dosyası olmayanlar.
- Fiyatlar geldi: kargo.py KTUR (m² + rulo). İl ve kargo sayfalarında metraj hesaplama var, sonuç "Kargo ile almak istiyorum" ile WhatsApp'a gidiyor (denetim: kmt.js). Sorulacak: 300 TL ve 10.000 TL'ye KDV dahil mi, kargo ücretini kim öder, 8.000 TL rulonun ölçüsü.
- Yazılan 9 il: İzmir, Bursa, Denizli, Ankara, Antalya, Konya, Adana, Mersin, Kocaeli. Kalan 71.
- Kargo ücretini müşteri öder (kullanıcı söyledi, tabloya ve sorulara yazıldı).
- YAYIN İZNİ: Kullanıcı bu iş için "hazırladıktan sonra direkt yayınla ve bana haber ver" dedi. 80 il bitip testler geçince yayınla, canlıyı kontrol et, haber ver, üç fiyat sorusunu (KDV, rulo ölçüleri) hatırlat.
- Yazılanlara eklendi: Gaziantep, Eskişehir, Samsun (12 il). Kalan 68.
- 1 Ocak 2027: Kullanıcı gruplar halinde yayına onay verdi ("Tabii yayınlayabilirsin, sorun değil."). İlk grup 12 il yayınlandı. Sonraki gruplar (10-15 il) testler geçince aynı şekilde yayınlanır, her gruptan sonra haber verilir.
- 2. grup yazılıyor: Kayseri, Trabzon (henüz yayında değil).
- Montaj: İstanbul dışındaki illerde de montaj var (kullanıcı söyledi). İl sayfası üstünde 'Montaj hizmetimiz de mevcuttur' butonu, fiyat bölümünde #montaj kutusu. Yeni il metinlerinde bunu böyle yaz. Kayseri, Trabzon, Sakarya da bu yayına girdi (15 il yayında).
- 'Montaj hizmetimiz de mevcuttur' butonu doğrudan telefonla arama açar (tel: 0212 294 09 18), kullanıcı istedi.
- Montaj butonu cep numarasını arar (0539 830 38 87), kullanıcı istedi.
- Fiyat tablosunda yalnız 6 film: aynalı, güneş kontrol, buzlu, kumlama, içeriyi göstermeyen, balkon (kullanıcı seçti). Metraj tablonun hemen altında, butonu "WhatsApp'a aktar"; "Hızlı teklif" bölümü onun altında.
- Google simgesi: simge/ klasörü (favicon.ico, 48-512 PNG), hiz.py bütün sayfalara ekler.
- Balıkesir ve Manisa taslakları mim/il içinde, 2500 kelimeye tamamlanacak; yayında değil.
- Hızlı teklif il sayfalarından ve kargo sayfasından kaldırıldı, yalnız metraj hesaplama kaldı (kullanıcı kararı bana bıraktı).

## 1 Ocak 2027 gece - ikinci il grubu
- 25 il yayında. Yeni: Balıkesir, Manisa, Aydın, Muğla, Hatay, Diyarbakır, Şanlıurfa, Malatya, Erzurum, Tekirdağ. Kalan 55 il.
- Düzeltildi: "Hızlı teklif" formu il sayfalarından kalkınca ada.js duruyordu; il ve kargo sayfalarında metraj hesabı, il araması çalışmıyordu. Betik artık formu olmayan sayfada devam ediyor.
- hesap.js bütün sayfalarda hesaplayıcıyı ve WhatsApp mesajını dener; yayinla.sh bu test geçmeden yayınlamaz. ada.js bağlantısında sürüm eki var.

## Üçüncü il grubu
- 35 il yayında. Yeni: Çanakkale, Edirne, Kırklareli, Yalova, Bolu, Düzce, Zonguldak, Ordu, Rize, Kahramanmaraş. Kalan 45 il.

## Dördüncü il grubu
- 45 il yayında. Yeni: Afyonkarahisar, Kütahya, Uşak, Isparta, Burdur, Bilecik, Giresun, Artvin, Osmaniye, Mardin. Kalan 35 il.

## Beşinci il grubu
- 55 il yayında. Yeni: Nevşehir, Aksaray, Niğde, Kırşehir, Kırıkkale, Yozgat, Kastamonu, Sinop, Karaman, Çankırı. Kalan 25 il.

## Altıncı il grubu
- 67 il yayında. Yeni: Sivas, Amasya, Tokat, Çorum, Karabük, Bartın, Gümüşhane, Bayburt, Erzincan, Elazığ, Van, Adıyaman. Kalan 13 il.

## Yedinci (son) il grubu
- İstanbul hariç 80 ilin tamamı yayında. Yeni: Ağrı, Ardahan, Batman, Bingöl, Bitlis, Hakkari, Iğdır, Kars, Kilis, Muş, Siirt, Şırnak, Tunceli. Kalan il yok.
- Kullanıcıdan beklenen: 300 TL ve 10.000 TL için KDV, rulo ölçüsüne göre 10.000 TL, 8.000 TL'lik ruloların ölçüsü (kargo.py KTUR/KNOT).

## 2 Ocak 2027 - kargo fiyatları (kullanıcı söyledi)
- m²: aynalı, güneş kontrol, kumlama, içeriyi göstermeyen, balkon 350 TL; buzlu 300 TL. Rulo: aynalı, güneş kontrol, içeriyi göstermeyen 10.000 TL; buzlu, kumlama 9.000 TL; balkon 8.000 TL (değişmedi). Önceki açık fiyat sorularının yerine geçer. KDV yazıları eskisi gibi bırakıldı, kullanıcıdan teyit bekleniyor.
- Kullanıcı bütün fiyatlara + KDV yazılmasını istedi, yapıldı (m² ve rulo, 6 film).
- Kargo bölümünün adı "Montaj ve Kargo ile Gönderim", adresi /montaj-ve-kargo-ile-gonderim/ oldu. Eski /kargo-ile-gonderim/ yönlendiriyor (hiz.py sonu).
- Mobil menüde "Montaj ve Kargo ile Gönderim" artık + ile açılır, 80 il bölge bölge listelenir (kullanıcı istedi). Masaüstünde düz link.
- İl sayfalarının altına aynı bölgedeki iller (#bolge) eklendi; iç link güçlendirme.
- Ana sayfa üst butonları "Ücretsiz keşif talebi" ve "10 yıl garanti" (yanıp söner) yayında. Kullanıcı 10 yıl garantinin bütün filmlerde geçerli olduğunu söyledi.
- "Ücretsiz keşif talebi" ve "10 yıl garanti" butonları ana sayfa, 11 hizmet ve 39 ilçe sayfasında; ikisi de cep numarasını arar.
- Sabit hat (0212) yalnız iletişim sayfasında görünür. Hemen ara, alt bilgi ve diğer her yer cep (hiz.py sonundaki _cep). WhatsApp aynı.
- Ana sayfa hızlı teklif alanında "Amerikan cam filmleri, 10 yıl garantili": 3M, LLumar, SunTek, Madico (yazıyla; bayilik belgesi olmadığı için logo yok). Yalnız ana sayfada, kullanıcı böyle istedi.
- Marka kutuları altın sarısı (kullanıcı dikkat çekici renk istedi). "Numar" = LLumar, kullanıcı doğruladı.
- Ana sayfa: markalar hızlı tekliften çıktı, hizmet düğmeleri ile hızlı teklif arasında ayrı şerit (.amr). Metraj hesaplama ile "Cam filmi ne işe yarar?" yer değiştirdi.
- Hız ölçümü testlerden hemen sonra yapılırsa 98-99 çıkabiliyor; 15 sn bekleyip ölç. content-visibility denendi, menü bağlantılarını kaydırdığı için kullanılmadı.
- Marka şeridinde orijinal logolar var (kaynak: ada-kaynak/logo/son, derlerken S/logo/son). Kullanıcıya bayilik belgesi olmadan şikâyet riski anlatıldı, logoları istedi.
- 2 Ocak 2027: 4 yeni yazı: guvenlik-cam-filmi, pencere-cam-filmi, gece-iceriyi-gostermeyen-cam-filmi, cift-cama-cam-filmi-yapilir-mi (2.105-2.217 kelime). Metinler mim/bloguzun/6-9 ve 99.txt. Güvenlik yazısında filmin kurşun geçirmez yapmadığı açık yazılır (kullanıcı onayladı). Görseller Pexels: 33530412, 15521643, 11013502. Kalan taslak: cam filmi temizliği.
- 2 Ocak 2027 SEO denetimi: hizmetler/uygulamalar/blog/iletişim sayfalarına rehber metni (kur4.py RH_H, RH_U, RH_B), firma şemasında tek telefon (cep) ve Türkiye hizmet alanı, hizmet sayfalarında Hizmetler kırıntısı, yazılarda yayıncı logosu ve gerçek yayın tarihi (seo.py YT_; yeni yazı eklenince buraya tarih yaz), 404 sayfasına linkler, kısa meta açıklamalar uzatıldı. Ana sayfada alt bölümler content-visibility ile sonradan çizilir (hiz.py sonu; ilk tıklamada kapanır, çapalar capa2.js ile test edildi). Denetim betikleri: denetim/a.py (canlı tarama), b.py (benzerlik, şema).
