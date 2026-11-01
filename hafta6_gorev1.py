# Ad Soyad: Alp Dinçoğlu
# Öğrenci Numarası: 20253006040
# Tarih: 01.11.2026
# Açıklama: Hafta 6 Laboratuvarı – Görev 1: Üçgen Analizörü

import math

# ---------------------------------------------------------
# 1. GİRDİ
# ---------------------------------------------------------
a = float(input("a: "))
b = float(input("b: "))
c = float(input("c: "))

# ---------------------------------------------------------
# 2. DOĞRULA
# ---------------------------------------------------------
# Kenarlar pozitif olmalı ve üçgen eşitsizliğini sağlamalıdır
if a <= 0 or b <= 0 or c <= 0:
    print("Hata: Kenar uzunlukları pozitif olmalıdır!")
elif (a + b <= c) or (a + c <= b) or (b + c <= a):
    print("Hata: Verilen kenarlar üçgen eşitsizliğini sağlamıyor!")
else:
    # ---------------------------------------------------------
    # 3. İŞLE
    # ---------------------------------------------------------
    # Kenarlarına göre üçgen türü belirleme
    if a == b == c:
        kenar_turu = "Eşkenar"
    elif a == b or b == c or a == c:
        kenar_turu = "İkizkenar"
    else:
        kenar_turu = "Çeşitkenar"

    # En uzun kenarı (a_max) ve diğer iki kenarı (k1, k2) tespit etme
    if a >= b and a >= c:
        en_uzun = a
        k1 = b
        k2 = c
    elif b >= a and b >= c:
        en_uzun = b
        k1 = a
        k2 = c
    else:
        en_uzun = c
        k1 = a
        k2 = b

    # Çevre ve Heron formülü ile alan hesabı
    cevre = a + b + c
    u = cevre / 2.0
    alan = math.sqrt(u * (u - a) * (u - b) * (u - c))

    # Kosinüs teoremi ile en büyük açının bulunması: cos(alpha) = (b^2 + c^2 - a^2) / (2 * b * c)
    cos_alpha = (k1**2 + k2**2 - en_uzun**2) / (2.0 * k1 * k2)
    # Kayan nokta hassasiyet hatalarını önlemek için [-1.0, 1.0] aralığına kırpma
    cos_alpha = max(-1.0, min(1.0, cos_alpha))
    en_buyuk_aci = math.degrees(math.acos(cos_alpha))

    # Açıya göre üçgen türü belirleme (dik açı için math.isclose kullanımı)
    if math.isclose(en_buyuk_aci, 90.0):
        aci_turu = "Dik açılı"
    elif en_buyuk_aci < 90.0:
        aci_turu = "Dar açılı"
    else:
        aci_turu = "Geniş açılı"

    # ---------------------------------------------------------
    # 4. ÇIKTI
    # ---------------------------------------------------------
    print(f"Tür: {kenar_turu}, {aci_turu}")
    print(f"Çevre: {cevre:.2f}  Alan: {alan:.2f}  En büyük açı: {en_buyuk_aci:.2f}°")
