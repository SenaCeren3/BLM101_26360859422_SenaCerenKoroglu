durum = 0

cihazlar = {
    0: "Güç",
    1: "Wi-Fi",
    2: "Bluetooth",
    3: "Kamera",
    4: "Mikrofon",
    5: "GPS",
    6: "Hoparlör",
    7: "Ekran"
}  # cihazların isimlerini ve bitlerini tutan sözlük


def cihaz_durumu_gorme():  # cihazların durumlarını gösteren fonksiyon
    print("\n"+"-"*10+"Durum Kontrol Paneli"+"-"*10)

    print(" "*8+"8 bitlik durum:", format(durum, '08b'))
    # durumu 8 bitlik hale çeviriyoruz
    print("-"*40)

    for bit, isim in cihazlar.items():
        maske = 1 << bit

        if durum & maske:
            sonuc = "AÇIK"
        else:

            sonuc = "KAPALI"

        print(f"{bit} - {isim:<12} : {sonuc}")


cihaz_durumu_gorme()


while True:  # uygulamadan çıkış yapılana kadar devam edicek olan döngü

    print("\n"+"-"*16+"İŞLEMLER"+"-"*16)
    print("1-Cihaz durumlarını göster")
    print("2-Bir cihazı aç")
    print("3-Bir cihazı kapat")
    print("4-Bir cihazın durumunu tersine çevir")
    print("5-Çıkış")

    try:
        islem = int(input("\nİşlem Seçiniz: "))
    except ValueError:
        print("Hata: Lütfen 1 ile 5 arasında bir sayı giriniz.")
        continue

    if islem == 1:
        cihaz_durumu_gorme()

    elif islem == 2:  # Bir cihazı açmak için yapılan işlemler
        try:
            bit = int(input(("Cihazlar : \n 0-Güç \n 1-Wi-Fi \n 2-Bluetooth \n 3-Kamera \n 4-Mikrofon \n 5-GPS \n 6-Hoparlör \n 7-Ekran \n Açmak istediğiniz cihazi seçiniz: ")))
        except ValueError:
            print("Hata: Lütfen geçerli bir cihaz numarası giriniz.")
            continue

        if bit in cihazlar:
            durum = durum | (1 << bit)
            print(cihazlar.get(bit), ": Başarı ile açıldı")
            cihaz_durumu_gorme()

        else:
            print("Geçersiz cihaz numarası")

    elif islem == 3:  # Bir cihazı kapatmak için yapılan işlemler
        try:
            bit = int(input(("Cihazlar : \n 0-Güç \n 1-Wi-Fi \n 2-Bluetooth \n 3-Kamera \n 4-Mikrofon \n 5-GPS \n 6-Hoparlör \n 7-Ekran \n Kapatmak istediğiniz cihazi seçiniz: ")))
        except ValueError:
            print("Hata: Lütfen geçerli bir cihaz numarası giriniz.")
            continue

        if bit in cihazlar:
            durum = durum & ~(1 << bit)
            print(cihazlar.get(bit), ": Başarı ile kapatıldı")
            cihaz_durumu_gorme()

        else:
            print("Geçersiz cihaz numarası")

    elif islem == 4:  # Bir cihazın durumunu tersine çevirmek için yapılan işlemler
        try:
            bit = int(input(("Cihazlar : \n 0-Güç \n 1-Wi-Fi \n 2-Bluetooth \n 3-Kamera \n 4-Mikrofon \n 5-GPS \n 6-Hoparlör \n 7-Ekran \n Durumunu değiştirmek istediğiniz cihazi seçiniz: ")))
        except ValueError:
            print("Hata: Lütfen geçerli bir cihaz numarası giriniz.")
            continue

        if bit in cihazlar:
            durum = durum ^ (1 << bit)
            print(cihazlar.get(bit), ": Başarı ile değiştirildi")
            cihaz_durumu_gorme()
        else:
            print("Geçersiz cihaz numarası")
    elif islem == 5:  # uygulamadan çıkma işlemi
        print("Çıkış yapılıyor...")
        break

    else:
        print("Geçersiz sayı girildi.")
