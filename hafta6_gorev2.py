# Ad Soyad: Alp Dinçoğlu
# Öğrenci Numarası: 20253006040
# Tarih: 01.11.2026
# Açıklama: Hafta 6 Laboratuvarı – Görev 2: Metin Analizörü

# ---------------------------------------------------------
# 1. GİRDİ
# ---------------------------------------------------------
cumle = input("Cümle: ")

# ---------------------------------------------------------
# 2. DOĞRULA
# ---------------------------------------------------------
if len(cumle.strip()) == 0:
    print("Hata: Boş bir metin girdiniz!")
else:
    # ---------------------------------------------------------
    # 3. İŞLE
    # ---------------------------------------------------------
    harf_sayisi = 0
    sesli_sayisi = 0
    sessiz_sayisi = 0
    rakam_sayisi = 0
    kelime_sayisi = 0

    # Kelime sayımı için durum bayrağı (flag)
    kelimede_mi = False

    # Palindrom kontrolü için sadece harfleri toplayacağımız karakter dizisi
    harfler_kucuk = ""

    sesliler = "aeıioöuü"

    # Tek bir for döngüsü ile tüm analizlerin yapılması
    for karakter in cumle:
        # Kelime sayacı: Boşluk dışı karaktere girildiğinde kelime sayısını 1 artırır
        if not karakter.isspace() and not kelimede_mi:
            kelime_sayisi += 1
            kelimede_mi = True
        elif karakter.isspace():
            kelimede_mi = False

        # Harf analizi
        if karakter.isalpha():
            harf_sayisi += 1

            # Türkçe karakterlere uyumlu küçük harfe dönüştürme
            if karakter == "I":
                kucuk = "ı"
            elif karakter == "İ":
                kucuk = "i"
            else:
                kucuk = karakter.lower()

            harfler_kucuk += kucuk

            if kucuk in sesliler:
                sesli_sayisi += 1
            else:
                sessiz_sayisi += 1

        # Rakam analizi
        elif karakter.isdigit():
            rakam_sayisi += 1

    # Cümlenin ters çevrilmesi
    ters_cumle = cumle[::-1]

    # Palindrom kontrolü: Yalnızca harflerin küçük hâli tersten okunuşuyla aynı mı?
    palindrom_mu = (harfler_kucuk == harfler_kucuk[::-1]) and (len(harfler_kucuk) > 0)

    # ---------------------------------------------------------
    # 4. ÇIKTI
    # ---------------------------------------------------------
    print(f"Harf: {harf_sayisi}  Sesli: {sesli_sayisi}  Sessiz: {sessiz_sayisi}  Rakam: {rakam_sayisi}  Kelime: {kelime_sayisi}")
    print(f"Ters: {ters_cumle}")
    if palindrom_mu:
        print("Palindrom")
    else:
        print("Palindrom Değil")
