# BLM101_26360859422_SenaCerenKoroglu
# BLM101 - Sanal Donanım Durum Paneli (Bit Maskeleme Konsolu)

## Öğrenci Bilgileri
- **Ad Soyad:** Sena Ceren Köroğlu
- **Öğrenci Numarası:** 26360859422
- **Üniversite / Bölüm:** Bursa Teknik Üniversitesi - Bilgisayar Mühendisliği
- **Ders:** BLM101 Bilgisayar Mühendisliğine Giriş

## Proje Konusu
**3. Proje - Bilgisayar Mimarisi ve Bit Düzeyinde İşlemler (Bit Maskeleme Paneli)**

Bu proje, 8 farklı donanım özelliğinin (Güç, Wi-Fi, Bluetooth, Kamera, Mikrofon, GPS, Hoparlör, Ekran) açık/kapalı durumlarını 8 ayrı değişken yerine **tek bir 8-bitlik tamsayı** (`durum`) içinde saklayan ve bit düzeyinde (**Bitwise**) operatörlerle yöneten bir konsol simülatörüdür.

## Kurulum ve Çalıştırma
- **Gereken Python Sürümü:** `Python 3.13.3` (ekstra harici kütüphane gerektirmez)

- ## Proje ve Algoritma Açıklaması

### Kodun Mimarisi ve Veri Yapısı
- **`durum` Değişkeni:** Başlangıçta `0` değerini alır (`00000000`), yani tüm donanımlar kapalı kabul edilir. Her bit konumu (`0`–`7`) bir cihaza karşılık gelir.
- **`cihazlar` Sözlüğü:** `0` ile `7` arasındaki bit indekslerini donanım isimleriyle eşleştirir (`0: Güç`, `1: Wi-Fi`, `2: Bluetooth`, `3: Kamera`, `4: Mikrofon`, `5: GPS`, `6: Hoparlör`, `7: Ekran`).
- **Hata Yönetimi (`try-except`):** Menü ve cihaz seçimi sırasında sayısal olmayan hatalı girişlerde programın çökmesini engellemek için `ValueError` yakalanır.

### Fonksiyonların Amaçları ve Çalışma Mantığı
- **`cihaz_durumu_gorme()`:** `format(durum, '08b')` ile `durum` değişkenini 8-bitlik ikilik düzene çevirir. `cihazlar` sözlüğü üzerinde dönerek her cihaz için `1 << bit` maskesi üretir ve `durum & maske` kontrolüyle cihazın `AÇIK` veya `KAPALI` olduğunu tablo halinde ekrana yazdırır.
- **Ana Menü Döngüsü (`while True`):** Kullanıcı `5` (Çıkış) seçeneğini girene kadar menüyü ekrana getirir ve seçilen işleme göre şu bit maskeleme işlemlerini uygular:
  1. **Durumları Gör (`1`):** Güncel 8-bitlik ikilik durumu ve tüm cihazları listeler.
  2. **Bir Cihazı Aç (`2`):** `durum = durum | (1 << bit)` (Bitwise **OR**) ifadesiyle diğer bitleri bozmadan yalnızca hedef biti `1` yapar.
  3. **Bir Cihazı Kapat (`3`):** `durum = durum & ~(1 << bit)` (Bitwise **AND** ve **NOT**) ifadesiyle hedef biti `0` yapıp diğer bitleri korur.
  4. **Durumu Tersine Çevir (`4`):** `durum = durum ^ (1 << bit)` (Bitwise **XOR**) ifadesiyle bit `1` ise `0`, `0` ise `1` yapar.

## Depo İçeriği
- `src/` — Python kaynak kodları
- `sunum.pdf` — Chapter 2.1 ve 2.2 teorik konu anlatım sunumu
- `README.md` — Proje dokümantasyonu


