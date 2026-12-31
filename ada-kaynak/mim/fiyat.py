# m2 fiyatlari: kullanici soyledikce doldurulur, ornek 'buzlu-cam-filmi':'850 TL'. Bos olan satirda "Fiyat al" cikar.
FIYAT={}
TABAN='500 TL + KDV'  # kullanici: tum hizmetlerde m2 fiyati 500 TL'den baslar
NOT_='Fiyatlara KDV dahil değildir.'  # ornek: 'Fiyatlar m2 icindir, KDV dahil degildir.'
FT_=[('Film türüne göre',[('aynali-cam-filmi','Gündüz gizlilik, ısı azaltma','Seri, renk ve kat'),('buzlu-cam-filmi','Gece gündüz gizlilik','Tam kaplama ya da bant'),('kumlama-cam-filmi','Logo, yazı ve şerit','Kesimin ayrıntısı'),('dekoratif-cam-filmi','Desen ve özel baskı','Hazır desen ya da özel baskı'),('gunes-kontrol-cam-filmi','Isı ve parlama azaltma','Seri ve cam tipi'),('iceriyi-gostermeyen-cam-filmi','Dışarıdan görünmeme','Aynalı ya da buzlu seçim')]),
('Mekâna göre',[('ofis-cam-filmi','Bölme ve dış cam','Cam sayısı ve çalışma saati'),('isyeri-cam-filmi','Vitrin, kapı ve bölme','Vitrin boyu ve logo'),('balkon-cam-filmi','Cam balkon ve teras','Panel sayısı'),('ev-cam-filmi','Salon, yatak odası, banyo','Cam ölçüsü ve adedi'),('bina-cam-filmi','Cephe ve ortak alan','Toplam alan ve erişim')])]
