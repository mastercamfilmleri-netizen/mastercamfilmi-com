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
39 ilçe makalesi en az 2500 kelimeye çıkarılacak: `mim/ilceuzun/*.txt` (`@İlçe`, `#` H2, `##` H3, `###` H4).
Yazılan: Kağıthane 1300, Şişli 1142 kelime (ikisi de tamamlanacak). Kalan 37 ilçeye başlanmadı.
Sonra metin `ilce_sayfa.py` içine bağlanacak, test edilip yayınlanacak.

## Bekleyen
- Ana sayfanın Google başlığı ve açıklaması kullanıcıdan gelecek.
- HTTPS sertifikası çıkınca kontrol ve "Enforce HTTPS".
