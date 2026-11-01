# Ad Soyad: Alp Dinçoğlu
# Öğrenci Numarası: 20253006040
# Tarih: 01.11.2026
# Açıklama: Hafta 6 Laboratuvarı – Görev 3: T.C. Kimlik Numarası Doğrulama

# ---------------------------------------------------------
# 1. GİRDİ
# ---------------------------------------------------------
tc = input("T.C. kimlik no: ").strip()

# ---------------------------------------------------------
# 2. DOĞRULA
# ---------------------------------------------------------
# Biçim denetimi: 11 karakter, tamamı rakam ve ilk hane 0 olamaz
if len(tc) != 11 or not tc.isdigit() or tc[0] == "0":
    print("GEÇERSİZ")
else:
    # ---------------------------------------------------------
    # 3. İŞLE
    # ---------------------------------------------------------
    # 1., 3., 5., 7., 9. haneler (indeks 0, 2, 4, 6, 8) -> T
    # 2., 4., 6., 8. haneler (indeks 1, 3, 5, 7) -> Ç
    T = 0
    C = 0

    for i in range(9):
        rakam = int(tc[i])
        if i % 2 == 0:
            T += rakam
        else:
            C += rakam

    # Kontrol haneleri formülü
    h10 = (7 * T - C) % 10
    h11 = (T + C + h10) % 10

    # 10. ve 11. hanelerin doğruluğunu denetleme
    gecerli_mi = (h10 == int(tc[9])) and (h11 == int(tc[10]))

    # ---------------------------------------------------------
    # 4. ÇIKTI
    # ---------------------------------------------------------
    if gecerli_mi:
        print(f"Tek: {T}  Çift: {C}  10. hane: {h10}  11. hane: {h11}  →  GEÇERLİ")
    else:
        print("GEÇERSİZ")
