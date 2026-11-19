# Ad Soyad: Alp Dinçoğlu
# Öğrenci Numarası: 20253006040
# Tarih: 19.11.2026
# Açıklama: Hafta 8 Laboratuvarı – Bonus Görev: Roma Rakamı ve Onluk Sayı Dönüşümü


def onluktan_roma(sayi: int) -> str:
    """Verilen pozitif onluk tam sayıyı Roma rakamı karşılığına dönüştürür.

    Liste ve sözlük kullanılmadan demetler (tuple) ile uygulanmıştır.
    Örnek: 2026 → MMXXVI, 1994 → MCMXCIV
    """
    if sayi <= 0 or sayi > 3999:
        raise ValueError("Roma rakamına dönüştürülecek sayı 1 ile 3999 arasında olmalıdır.")

    degerler = (1000, 900, 500, 400, 100, 90, 50, 40, 10, 9, 5, 4, 1)
    semboller = ("M", "CM", "D", "CD", "C", "XC", "L", "XL", "X", "IX", "V", "IV", "I")

    sonuc = ""
    kalan_sayi = sayi

    for i in range(len(degerler)):
        d = degerler[i]
        s = semboller[i]
        while kalan_sayi >= d:
            sonuc += s
            kalan_sayi -= d

    return sonuc


def _roma_karakter_degeri(ch: str) -> int:
    """Tek bir Roma rakamı sembolünün sayısal değerini döndürür."""
    if ch == "I":
        return 1
    if ch == "V":
        return 5
    if ch == "X":
        return 10
    if ch == "L":
        return 50
    if ch == "C":
        return 100
    if ch == "D":
        return 500
    if ch == "M":
        return 1000
    return 0


def romadan_onluk(roma: str) -> int:
    """Verilen Roma rakamı dizgesini onluk tam sayıya dönüştürür.

    Örnek: XLII → 42, MMXXVI → 2026, MCMXCIV → 1994
    """
    roma_temiz = roma.upper().strip()
    if not roma_temiz:
        raise ValueError("Roma rakamı dizgesi boş olamaz.")

    toplam = 0
    i = 0
    uzunluk = len(roma_temiz)

    while i < uzunluk:
        simdiki = _roma_karakter_degeri(roma_temiz[i])
        if simdiki == 0:
            raise ValueError(f"Geçersiz Roma rakamı sembolü: '{roma_temiz[i]}'")

        sonraki = _roma_karakter_degeri(roma_temiz[i + 1]) if i + 1 < uzunluk else 0

        # Eğer sonraki değer şimdikinden büyükse çıkarma kuralı uygulanır (ör. IV, IX, XL, XC, CD, CM)
        if simdiki < sonraki:
            toplam += sonraki - simdiki
            i += 2
        else:
            toplam += simdiki
            i += 1

    return toplam


if __name__ == "__main__":
    print(f"2026 → {onluktan_roma(2026)}")
    print(f"1994 → {onluktan_roma(1994)}")
    print(f"XLII → {romadan_onluk('XLII')}")
    print(f"MMXXVI → {romadan_onluk('MMXXVI')}")
    print(f"MCMXCIV → {romadan_onluk('MCMXCIV')}")
