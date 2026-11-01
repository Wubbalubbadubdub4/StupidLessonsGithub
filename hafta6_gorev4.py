# Ad Soyad: Alp Dinçoğlu
# Öğrenci Numarası: 20253006040
# Tarih: 01.11.2026
# Açıklama: Hafta 6 Laboratuvarı – Görev 4: Collatz Kaşifi

# ---------------------------------------------------------
# 1. GİRDİ
# ---------------------------------------------------------
n = int(input("n: "))
ust_sinir = int(input("Üst sınır: "))

# ---------------------------------------------------------
# 2. DOĞRULA
# ---------------------------------------------------------
if n <= 0 or ust_sinir <= 0:
    print("Hata: n ve üst sınır pozitif tam sayı olmalıdır!")
else:
    # ---------------------------------------------------------
    # 3. İŞLE
    # ---------------------------------------------------------
    # (a) Tek bir sayı için Collatz zincirinin incelenmesi
    adim = 0
    en_yuksek = n
    gecici = n

    while gecici > 1:
        # Kural koşullu ifadeyle (ternary / conditional expression) tek satırda yazıldı:
        gecici = gecici // 2 if gecici % 2 == 0 else 3 * gecici + 1
        adim += 1
        if gecici > en_yuksek:
            en_yuksek = gecici

    # ---------------------------------------------------------
    # 4. ÇIKTI - Bölüm (a)
    # ---------------------------------------------------------
    print(f"{n} → 1: {adim} adım, en yüksek değer {en_yuksek}")

    # (b) İç içe döngülerle 1'den üst sınıra kadar en uzun zincirin bulunması
    en_uzun_baslangic = 1
    en_uzun_adim = 0

    for baslangic in range(1, ust_sinir + 1):
        mevcut_sayi = baslangic
        mevcut_adim = 0
        while mevcut_sayi > 1:
            mevcut_sayi = mevcut_sayi // 2 if mevcut_sayi % 2 == 0 else 3 * mevcut_sayi + 1
            mevcut_adim += 1

        if mevcut_adim > en_uzun_adim:
            en_uzun_adim = mevcut_adim
            en_uzun_baslangic = baslangic

    # ---------------------------------------------------------
    # 4. ÇIKTI - Bölüm (b)
    # ---------------------------------------------------------
    print(f"1–{ust_sinir} arasında en uzun zincir: {en_uzun_baslangic} ({en_uzun_adim} adım)")
