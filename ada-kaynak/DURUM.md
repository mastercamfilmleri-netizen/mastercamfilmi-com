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
- HAZIR, YAYINLANMADI (kullanıcı onayı bekliyor): ana sayfa Google başlığı ve açıklaması, telefonda hizmetler alt alta, 6 blog yazısı 2000+ kelime (`mim/bloguzun/`, `mim/blogs.py`).
- HTTPS sertifikası çıkınca kontrol ve "Enforce HTTPS".
