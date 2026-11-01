# Ad Soyad: Alp Dinçoğlu
# Öğrenci Numarası: 20253006040
# Tarih: 01.11.2026
# Açıklama: Hafta 6 Laboratuvarı – Görev 5: Adam Asmaca

# ---------------------------------------------------------
# 1. GİRDİ / BAŞLANGIÇ DURUMU
# ---------------------------------------------------------
gizli_kelime = "KOŞUL"
tahminler = ""
hata_sayisi = 0
maks_hata = 6

# ---------------------------------------------------------
# 2. DOĞRULA VE 3. İŞLE (DÖNGÜ)
# ---------------------------------------------------------
while hata_sayisi < maks_hata:
    # Kelime görünümünü oluşturma (ör. K _ Ş U _)
    gorunum = ""
    kelime_tamamlandi = True

    for harf in gizli_kelime:
        if harf in tahminler:
            gorunum += harf + " "
        else:
            gorunum += "_ "
            kelime_tamamlandi = False

    gorunum = gorunum.strip()

    # Kelime tamamlandıysa oyunu kazanma ve break ile çıkış
    if kelime_tamamlandi:
        print(f"{gorunum}   (hata: {hata_sayisi}/{maks_hata})   Kazandınız!")
        break

    # Mevcut durum çıktısı
    print(f"{gorunum}   (hata: {hata_sayisi}/{maks_hata})")

    girdi = input("Harf: ").strip()

    # Tek harf olmayan girdiyi atla
    if len(girdi) != 1 or not girdi.isalpha():
        print("Lütfen tek bir harf giriniz.")
        continue

    # Türkçe karakter uyumlu büyük harfe dönüştürme ("i" -> "İ", "ı" -> "I")
    if girdi == "i":
        harf_buyuk = "İ"
    elif girdi == "ı":
        harf_buyuk = "I"
    else:
        harf_buyuk = girdi.upper()

    # Daha önce denenmiş harfi continue ile atla
    if harf_buyuk in tahminler:
        print("→   Bu harfi zaten denediniz.")
        continue

    # Yeni harfi tahminlere ekle
    tahminler += harf_buyuk

    # Harf kelimede yoksa hata sayısını artır
    if harf_buyuk not in gizli_kelime:
        hata_sayisi += 1

# 6 hata dolarsa while-else bloğu çalışarak kelimeyi açıklar
else:
    print(f"\nKaybettiniz! {maks_hata} hata hakkınız doldu. Gizli kelime: {gizli_kelime}")
