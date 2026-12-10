# Ad Soyad: Alp Dinçoğlu
# Öğrenci Numarası: 20253006040
# Tarih: 11.12.2026
# Açıklama: Hafta 11 Laboratuvarı – Görev 5: Conway'in Hayat Oyunu


def tahta_olustur(
    satir: int = 8,
    sutun: int = 8,
    canlilar: list[tuple[int, int]] | None = None,
) -> list[list[int]]:
    """Belirtilen boyutlarda 0'lardan oluşan tahta oluşturup başlangıç canlılarını yerleştirir."""
    tahta = [[0] * sutun for _ in range(satir)]
    if canlilar is not None:
        for i, j in canlilar:
            if 0 <= i < satir and 0 <= j < sutun:
                tahta[i][j] = 1
    return tahta


def komsu_say(t: list[list[int]], i: int, j: int) -> int:
    """(i, j) hücresinin 8 komşusundaki canlı (1) hücre sayısını kenar sarmadan sayar (okuyan)."""
    satir_sayisi = len(t)
    sutun_sayisi = len(t[0]) if satir_sayisi > 0 else 0
    toplam = 0

    for di in (-1, 0, 1):
        for dj in (-1, 0, 1):
            if di == 0 and dj == 0:
                continue
            ni = i + di
            nj = j + dj
            if 0 <= ni < satir_sayisi and 0 <= nj < sutun_sayisi:
                toplam += t[ni][nj]

    return toplam


def sonraki_nesil(t: list[list[int]]) -> list[list[int]]:
    """Mevcut tahtayı değiştirmeden kurallara göre bir sonraki nesil matrisini döndürür (okuyan)."""
    if not t or not t[0]:
        return []

    satir_sayisi = len(t)
    sutun_sayisi = len(t[0])
    yeni = [[0] * sutun_sayisi for _ in range(satir_sayisi)]

    for i in range(satir_sayisi):
        for j in range(sutun_sayisi):
            k = komsu_say(t, i, j)
            if t[i][j] == 1:
                yeni[i][j] = 1 if (k == 2 or k == 3) else 0
            else:
                yeni[i][j] = 1 if k == 3 else 0

    return yeni


def canli_konumlar(t: list[list[int]]) -> list[tuple[int, int]]:
    """Tahtadaki canlı hücrelerin (satır, sütun) konumlarını listeler (okuyan)."""
    return [(i, j) for i in range(len(t)) for j in range(len(t[i])) if t[i][j] == 1]


def tahta_ciz(t: list[list[int]]) -> None:
    """Tahtayı canlı hücreler için '■', ölü hücreler için '·' simgeleriyle çizer (okuyan)."""
    for satir in t:
        print(" ".join("■" if hucre == 1 else "·" for hucre in satir))


if __name__ == "__main__":
    # PDF örneği: 8x8 tahtada planör (glider)
    baslangic = [(0, 1), (1, 2), (2, 0), (2, 1), (2, 2)]
    tahta = tahta_olustur(8, 8, baslangic)

    print("Başlangıç (Nesil 0):")
    tahta_ciz(tahta)
    print(f"Başlangıç canlılar: {canli_konumlar(tahta)}")

    mevcut = tahta
    for _ in range(4):
        mevcut = sonraki_nesil(mevcut)

    print("\n4 nesil sonra:")
    tahta_ciz(mevcut)
    print(f"4 nesil sonra: {canli_konumlar(mevcut)}")
    print(f"Eski tahta korundu mu: {canli_konumlar(tahta) == baslangic}")

    # Farklı boyut testi: 5x5 tahtada blinker (periyot 2)
    blinker_konum = [(2, 1), (2, 2), (2, 3)]
    blinker = tahta_olustur(5, 5, blinker_konum)
    blinker_1 = sonraki_nesil(blinker)
    blinker_2 = sonraki_nesil(blinker_1)
    print(f"\n5x5 Blinker 1. nesil: {canli_konumlar(blinker_1)}")
    print(f"5x5 Blinker 2. nesil başlangıca eşit mi: {canli_konumlar(blinker_2) == blinker_konum}")
