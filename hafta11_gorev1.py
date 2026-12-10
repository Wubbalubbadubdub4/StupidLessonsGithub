# Ad Soyad: Alp Dinçoğlu
# Öğrenci Numarası: 20253006040
# Tarih: 11.12.2026
# Açıklama: Hafta 11 Laboratuvarı – Görev 1: Matris Araçları


def yazdir(m: list[list[int]]) -> None:
    """Matrisi her sayı 3 karakterlik alanda hizalanacak şekilde ekrana yazdırır (okuyan)."""
    for satir in m:
        print(" ".join(f"{x:3}" for x in satir))


def satir_toplamlari(m: list[list[int]]) -> list[int]:
    """Matristeki her satırın toplamını bir liste olarak döndürür (okuyan)."""
    return [sum(satir) for satir in m]


def sutun_toplamlari(m: list[list[int]]) -> list[int]:
    """Matristeki her sütunun toplamını bir liste olarak döndürür (okuyan)."""
    if not m or not m[0]:
        return []
    satir_sayisi = len(m)
    sutun_sayisi = len(m[0])
    return [sum(m[i][j] for i in range(satir_sayisi)) for j in range(sutun_sayisi)]


def en_buyuk(m: list[list[int]]) -> tuple[int, list[list[int]]]:
    """Matristeki en büyük değeri ve bu değerin tüm [satir, sutun] konumlarını döndürür (okuyan)."""
    if not m or not m[0]:
        raise ValueError("Matris boş olamaz.")

    maks_deger = m[0][0]
    konumlar: list[list[int]] = []

    for i in range(len(m)):
        for j in range(len(m[i])):
            deger = m[i][j]
            if deger > maks_deger:
                maks_deger = deger
                konumlar = [[i, j]]
            elif deger == maks_deger:
                konumlar.append([i, j])

    return (maks_deger, konumlar)


if __name__ == "__main__":
    # PDF örneği (3x4 dikdörtgen matris)
    M = [
        [3, 8, 1, 5],
        [7, 2, 9, 4],
        [4, 6, 5, 0],
    ]
    yazdir(M)
    maks, yerler = en_buyuk(M)
    print(f"Satırlar: {satir_toplamlari(M)}   Sütunlar: {sutun_toplamlari(M)}   En büyük: {maks} → {yerler}")

    # Farklı boyutlu ve birden fazla en büyük değer içeren matris testi (2x3)
    print()
    M2 = [
        [12, 4, 12],
        [5, 1, 8],
    ]
    yazdir(M2)
    maks2, yerler2 = en_buyuk(M2)
    print(f"Satırlar: {satir_toplamlari(M2)}   Sütunlar: {sutun_toplamlari(M2)}   En büyük: {maks2} → {yerler2}")
