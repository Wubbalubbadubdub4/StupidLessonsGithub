# Ad Soyad: Alp Dinçoğlu
# Öğrenci Numarası: 20253006040
# Tarih: 01.11.2026
# Açıklama: Hafta 6 Laboratuvarı – Bonus Görev: Luhn Algoritması ile Kontrol Hanesi Bulma

# ---------------------------------------------------------
# 1. GİRDİ
# ---------------------------------------------------------
numara_15 = "453914880343646"

# ---------------------------------------------------------
# 2. DOĞRULA
# ---------------------------------------------------------
if len(numara_15) != 15 or not numara_15.isdigit():
    print("Hata: Numara tam olarak 15 haneli ve rakamlardan oluşmalıdır!")
else:
    # ---------------------------------------------------------
    # 3. İŞLE
    # ---------------------------------------------------------
    # 0–9 arası rakamları sırayla deneyip ilk geçerli olanda break ile çıkış
    bulunan_hane = -1
    tam_numara = ""

    for hane in range(10):
        aday_numara = numara_15 + str(hane)
        toplam = 0

        # Sağdan sola doğru Luhn algoritmasının uygulanması
        for i in range(len(aday_numara)):
            # Sağdan uzaklık indeksi (en sağdaki kontrol hanesi 0. indeks)
            sagdan_konum = (len(aday_numara) - 1) - i
            basamak = int(aday_numara[i])

            # Sağdan tek konumdaki (1, 3, 5...) rakamlar 2 ile çarpılır
            if sagdan_konum % 2 == 1:
                basamak *= 2
                if basamak > 9:
                    basamak -= 9

            toplam += basamak

        # Toplam 10'a tam bölünüyorsa geçerli kontrol hanesi bulunmuştur
        if toplam % 10 == 0:
            bulunan_hane = hane
            tam_numara = aday_numara
            break

    # ---------------------------------------------------------
    # 4. ÇIKTI
    # ---------------------------------------------------------
    if bulunan_hane != -1:
        print(f"15 haneli numara: {numara_15}")
        print(f"Geçerli kontrol hanesi: {bulunan_hane}")
        print(f"Tam geçerli numara: {tam_numara}")
    else:
        print("Geçerli bir kontrol hanesi bulunamadı.")
